"""Read a text-only Martin Luk submission and draw its watchlist from pinned public bars."""
import csv
from datetime import date
from html import escape
from io import BytesIO, StringIO
import json
import math
import os
import re
import subprocess
import tempfile

from gpt_publish import digest, require

ENGINE = 'https://github.com/farfromexact/China-Equity-Engine.git'
BASE = 'wind_market_pack_20261201/parquet/'
META = re.compile(r'交易日 (\d{4}-\d{2}-\d{2})｜股票仓 ([0-9a-f]{40})')
CSV = re.compile(r'^```csv\n(.+?)^```[ \t]*$', re.M | re.S)


def parse(text, cutoff):
    _, metadata, body = text.replace('\r\n', '\n').split('\n', 2)
    match = META.fullmatch(metadata)
    require(match, 'Expected second line: 交易日 YYYY-MM-DD｜股票仓 <40-char commit>')
    day, ref = match.groups()
    require(date.fromisoformat(day) <= cutoff.date(), 'Trading day after research cutoff')
    blocks = CSV.findall(body)
    require(len(blocks) == 1 and CSV.sub('', body).strip(), 'Expected report and exactly one fenced csv watchlist')
    try:
        rows = list(csv.reader(StringIO(blocks[0]), strict=True))
    except csv.Error as exc:
        raise ValueError('Malformed Martin Luk CSV') from exc
    require(rows, 'Missing watchlist header')
    fields = rows[0]
    require({'wind_code', '基线简称', '形态', '突破日'}.issubset(fields)
            and len(set(fields)) == len(fields) and all(fields), 'Missing or duplicate watchlist fields')
    seen, stocks = set(), []
    for i, cells in enumerate(rows):
        require(len(cells) == len(fields), 'Inconsistent watchlist columns')
        for cell in cells:
            require(not re.search(r'[\x00-\x1f]', cell) and
                    (not cell.lstrip().startswith(('=', '+', '-', '@')) or
                     re.fullmatch(r'[+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?', cell)), 'Invalid watchlist cell')
        if i == 0:
            continue
        row = dict(zip(fields, cells))
        code, kind, anchor = row['wind_code'], row['形态'], row['突破日']
        require(re.fullmatch(r'[0-9]{6}\.(SH|SZ|BJ)', code) and code not in seen, 'Invalid or duplicate ticker')
        require(kind in ('A', 'B', 'AB', 'C', 'AC', 'BC', 'ABC'), 'Invalid setup')
        require(('A' in kind) == bool(anchor), 'Provide a breakout date for A only')
        if anchor:
            require(date.fromisoformat(anchor) < date.fromisoformat(day), 'Invalid breakout date')
        seen.add(code)
        stocks.append(row)
    info = {'trade_date': day, 'equity_commit': ref, 'candidate_count': len(stocks)}
    return info, stocks, blocks[0].encode('utf-8-sig')


def history(read, day, codes):
    # Import only for the first publication of a nonempty screen. Rechecks are offline.
    try:
        import pyarrow.parquet as pq
    except ImportError as exc:
        raise ValueError('Chart rendering needs PyArrow') from exc

    def table(raw, meta, columns=None):
        require(digest(raw) == meta['sha256'] and len(raw) == meta.get('bytes', len(raw)),
                'Equity partition checksum mismatch')
        return pq.ParquetFile(BytesIO(raw)).read(columns=columns)

    manifest = json.loads(read('data/manifest.json'))
    inventory = json.loads(read(BASE + 'manifest.json'))['inventory']
    sources = {str(r['source_date']): (BASE, r) for r in
               table(read(BASE + 'partitions.parquet'), inventory).to_pylist() if r['module'] == 'stock_daily'}
    sources.update({d: ('data/', r) for d, r in manifest['modules']['stock_daily'].items()})
    days = sorted(d for d in set(sources) | set(manifest['calendar']) if d <= day)[-100:]
    require(len(days) == 100 and days[-1] == day, 'Expected 100 sessions ending on the submitted trade date')
    series = {code: [] for code in codes}
    for d in days:
        prefix, meta = sources[d]
        require(meta.get('status', 'complete') == 'complete' and
                re.fullmatch(r'stock_daily/trade_date=' + re.escape(d) + r'/[\w.-]+\.parquet', meta['path']),
                'Missing or invalid stock partition')
        frame = table(read(prefix + meta['path']), meta, [
            'date', 'wind_code', 'open', 'high', 'low', 'close', 'adjfactor', 'amt', 'volume'])
        tickers = frame['wind_code'].to_pylist()
        require(len(tickers) == len(set(tickers)) == meta['rows'] and None not in tickers
                and {str(x) for x in frame['date'].unique().to_pylist()} == {d}, 'Bad daily keys or row count')
        indices = [i for i, code in enumerate(tickers) if code in series]
        subset = frame.take(indices).to_pylist() if indices else []
        by_code = {r['wind_code']: r for r in subset}
        for code, rows in series.items():
            rows.append(by_code.get(code))
    return days, series


def snapshot(info, stocks):
    # Fetch objects from the fixed data repository only. Never check out or run its code.
    ref = info['equity_commit']
    require(re.fullmatch('[0-9a-f]{40}', ref), 'Invalid equity commit')
    with tempfile.TemporaryDirectory(prefix='martin-prices-') as root:
        env = dict(os.environ, GIT_TERMINAL_PROMPT='0')
        env.pop('RADAR_ARCHIVE_TOKEN', None)

        def git(*args):
            try:
                return subprocess.run(['git', '-C', root, *args], capture_output=True, check=True,
                                      timeout=180, env=env).stdout
            except (OSError, subprocess.SubprocessError) as exc:
                raise ValueError('Cannot read pinned China-Equity-Engine snapshot') from exc

        git('init', '--bare', '-q')
        git('fetch', '--no-tags', '-q', '--depth=1', ENGINE, ref)
        return history(lambda name: git('cat-file', 'blob', ref + ':' + name), info['trade_date'],
                       [s['wind_code'] for s in stocks])


def prices(days, rows, stock):
    """Use the same T-adjusted prices and 100-session EMA seed as screen.py."""
    def positive(v):
        return v is not None and math.isfinite(v) and v > 0

    anchor = stock['突破日']
    require(not anchor or anchor in days[-11:-1], 'Breakout outside the 10-session window')
    require(rows[-1] and positive(rows[-1]['adjfactor']) and positive(rows[-1]['close']),
            'Missing ticker or closing price on trade date')
    last = rows[-1]['adjfactor']
    bars, ema = [], {}
    turnover = shares = 0
    valid_cost = True
    for d, r in zip(days, rows):
        if not r or not positive(r['adjfactor']) or not positive(r['close']):
            require('A' not in stock['形态'] and 'B' not in stock['形态'], 'Missing A/B price history')
            bars.append({})
            ema.clear()
            continue
        scale = r['adjfactor'] / last
        bar = {k: r[k] * scale for k in ('open', 'high', 'low', 'close') if positive(r.get(k))}
        c = bar['close']
        for span in (9, 21, 50):
            alpha = 2 / (span + 1)
            ema[span] = (1 - alpha) * ema[span] + alpha * c if span in ema else c
        bar.update(ema)
        if anchor and d >= anchor:
            valid_cost = valid_cost and positive(r.get('volume')) and positive(r.get('amt'))
            if valid_cost:
                turnover += r['amt']
                shares += r['volume'] / scale
                bar['AVWAP'] = turnover / shares
        bars.append(bar)
    levels = {}
    if anchor:
        i = days.index(anchor)
        levels['前高'] = max(b['high'] for b in bars[i-20:i])
    if 'B' in stock['形态']:
        levels['箱顶'] = max(b['high'] for b in bars[-7:])
        levels['箱底'] = min(b['low'] for b in bars[-7:])
    return bars[-22:], levels


LINES = {9: '#155ecc', 21: '#b86406', 50: '#597681', 'AVWAP': '#9339ab'}


def label(x, y, text, size=14, color='#183849', bold=False):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
            f'font-weight="{600 if bold else 400}">{escape(str(text))}</text>')


def panel(days, rows, stock, x, y):
    bars, levels = prices(days, rows, stock)
    values = [v for b in bars for v in b.values()] + list(levels.values())
    require(values and all(math.isfinite(v) for v in values), 'Invalid chart prices')
    bottom, top = min(values), max(values)
    def pos(v):
        return round(268 - 185 * (v - bottom) / (top - bottom or 1), 1)

    name = stock['基线简称'][:12]
    title = f"{stock['wind_code']}   {name}   ·   {stock['形态']}"
    elements = [f'<g transform="translate({x} {y})">', '<rect width="620" height="356" rx="10" fill="white"/>',
                label(20, 31, title, 18, bold=True), label(475, 31, f"收盘  {bars[-1]['close']:.2f}", 16, bold=True)]
    for i, (key, color) in enumerate(LINES.items()):
        value = bars[-1].get(key)
        value = f'{value:.2f}' if value else ('缺量' if stock['突破日'] else '无锚点')
        elements.append(label(20 + 145*i, 59, f'{"EMA" if isinstance(key, int) else ""}{key}  {value}', 14, color, True))
    for i in range(5):
        value = bottom + (top-bottom) * i/4
        yy = pos(value)
        elements.extend([label(12, yy+4, f'{value:.2f}', 12, '#527086'),
                         f'<path d="M72 {yy}H600" stroke="#e3ebef"/>'])
    for v in levels.values():
        elements.append(f'<path d="M72 {pos(v)}H600" stroke="#697e8d" stroke-dasharray="4 4"/>')
    missing = 0
    for i, b in enumerate(bars):
        xx = 84 + i*24
        if i in (0, 7, 14, 21):
            elements.append(label(xx-17, 293, days[i-22][5:], 12, '#527086'))
        if not {'open', 'high', 'low', 'close'} <= b.keys():
            missing += 1
            continue
        color = '#cc4442' if b['close'] >= b['open'] else '#17806b'
        op, cl = pos(b['open']), pos(b['close'])
        elements.append(f'<path d="M{xx} {pos(b["high"])}V{pos(b["low"])}" stroke="{color}" stroke-width="1.5"/>'
                        f'<rect x="{xx-6}" y="{min(op,cl)}" width="12" height="{max(1,round(abs(cl-op),1))}" fill="{color}"/>')
    for key, color in LINES.items():
        line = ''.join(('L' if i and key in bars[i-1] else 'M') + f'{84+i*24} {pos(b[key])}'
                       for i, b in enumerate(bars) if key in b)
        if line:
            elements.append(f'<path d="{line}" stroke="{color}" stroke-width="2.1" fill="none"/>')
    detail = [f'{k} {v:.2f}' for k, v in levels.items()]
    if stock['突破日']:
        detail.append('突破日 ' + stock['突破日'])
    if 'C' in stock['形态']:
        detail.append('事件另核分时')
    if missing:
        detail.append(f'{missing} 日缺 K 线')
    elements.extend([label(20, 331, '   ·   '.join(detail), 14, '#466678'), '</g>'])
    return ''.join(elements)


def render(info, stocks):
    count = len(stocks)
    width = 652 if count < 2 else 1288
    height = 104 + ((count + 1) // 2)*372 if count else 156
    items = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
             f'viewBox="0 0 {width} {height}" font-family="Arial, Microsoft YaHei, sans-serif">',
             '<rect width="100%" height="100%" fill="#eff4f7"/>',
             label(20, 38, f"Martin Luk   /   {info['trade_date']}   ·   {count} 只候选", 23, bold=True)]
    if count:
        days, series = snapshot(info, stocks)
        items.append(label(20, 70, f'日线   {days[-22]} 至 {days[-1]}    /    红涨绿跌    /    期末复权，单位元    /    虚线为关键位'))
        items.extend(panel(days, series[s['wind_code']], s, 16 + 636*(i % 2), 92 + 372*(i // 2))
                     for i, s in enumerate(stocks))
    else:
        items.append(label(20, 100, '本期观察名单为空，无个股 K 线。筛选范围与数据缺口见正文。', 16))
    return ('\n'.join(items) + '\n</svg>\n').encode()
