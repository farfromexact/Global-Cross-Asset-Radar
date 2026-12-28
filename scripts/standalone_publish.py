"""Archive individual Radar reports. Never open the four-report queue or its index."""
import argparse
from datetime import datetime, timedelta
import json
import os
from pathlib import Path
import re
import sys
import tempfile

from gpt_publish import (BJT, REPOSITORY, GitError, GitStore, digest, encode, read_json,
                         receipt_history, require, utc)
import martin_luk


TITLES = {
    'relic1': 'Radar Relic 1',
    'relic1a': 'Radar Relic 1A · 期货优先',
    'relic2': 'Radar Relic 2',
    'mad': 'MAD',
    'degen': 'DEGEN',
    'martin_luk': 'Martin Luk 选股',
}
ROUTES = '|'.join(map(re.escape, TITLES))
INBOX = re.compile(r'standalone/(' + ROUTES + r')/inbox/([a-z0-9][a-z0-9_-]{0,63})\.md')
GLOB = ':(top,glob)standalone/*/inbox/*.md'
HEADER = re.compile(r'^(?:# +)?(' + '|'.join(map(re.escape, TITLES.values()))
                    + r')\s*[｜|]\s*北京时间 +(\d{4}-\d{2}-\d{2} \d{2}:\d{2})[ \t\r]*$', re.M)
WEB = f'https://github.com/{REPOSITORY}/blob/main/'


def identify(path):
    match = INBOX.fullmatch(path)
    require(match, f'Expected standalone/<{ROUTES}>/inbox/<id>.md')
    return match.groups()


def parse(prompt, raw):
    require(0 < len(raw) <= 4_000_000 and b'\0' not in raw, 'Invalid Markdown size or NUL byte')
    text = raw.decode('utf-8-sig')
    first, _, body = text.partition('\n')
    header = HEADER.fullmatch(first)
    require(header and header[1] == TITLES[prompt], f'Expected {TITLES[prompt]}｜北京时间 YYYY-MM-DD HH:mm')
    require(body.strip() and not HEADER.search(body) and '<!-- radar:' not in body,
            'Expected one nonempty standalone report')
    cutoff = datetime.strptime(header[2], '%Y-%m-%d %H:%M').replace(tzinfo=BJT)
    return text, cutoff


def listing(prompt, rows):
    if prompt == 'martin_luk':
        lines = ['# Martin Luk 选股', '',
                 '[最新一期](latest/) · [历史报告与名单](reports/) · [K 线图](charts/) · [索引](index.json) · [回执](receipts/)', '',
                 '| 研究截点（北京） | 行情日 | 候选数 | 报告 | 名单 | K 线 | 首次归档 |', '|---|---|---:|---|---|---|---|']
        for r in rows:
            stem = r['stem']
            lines.append(f"| {r['cutoff_bjt'][:16].replace('T', ' ')} | {r['trade_date']} | {r['candidate_count']} "
                         f"| [正文]({stem}.md) · [JSON]({stem}.json) | [CSV]({stem}.csv) "
                         f"| [图]({r['chart_url']}) | [回执](receipts/{r['id']}.json) |")
        return encode_lines(lines)
    lines = [f'# {prompt.upper()} 独立报告', '']
    if not rows:
        return encode_lines(lines + ['尚无归档。首份报告通过回读后，这里会列出最新一期和全部历史。'])
    lines += ['[最新正文](latest.md) · [最新 JSON](latest.json) · [全部记录](index.json)', '',
              '| 研究截点（北京） | 正文 | JSON | 首次归档 |', '|---|---|---|---|']
    for row in rows:
        stem = row['stem']
        lines.append(f"| {row['cutoff_bjt'][:16].replace('T', ' ')} | [阅读]({stem}.md) "
                     f"| [JSON]({stem}.json) | [回执](receipts/{row['id']}.json) |")
    return encode_lines(lines)


def encode_lines(lines):
    return ('\n'.join(lines) + '\n').encode()


def commit(store, root, files, message):
    # A symlink in a parent directory could otherwise redirect writes into the main archive.
    for name in files:
        require(name.startswith(root + '/') and store.checked_path(name) == store.root.resolve() / name,
                'Invalid standalone destination')
    return store.commit(files, message)


def publish(store, path):
    prompt, key = identify(path)
    root = f'standalone/{prompt}'
    receipt_name = f'{root}/receipts/{key}.json'
    current, archived = receipt_history(store, receipt_name)
    raw = store.read(path)
    require(raw is not None, 'Missing submission')
    sha = digest(raw)
    if archived:
        require(archived['submission_sha256'] == sha, 'Published inbox file changed; use a new filename')
    text, cutoff = parse(prompt, raw)
    run = cutoff.strftime('%Y%m%d-%H%M-') + sha[:24]
    screen = prompt == 'martin_luk'
    folder = cutoff.strftime('%Y/%m/') + run
    stem = ('reports/' if screen else 'history/') + folder
    md_name, json_name = f'{root}/{stem}.md', f'{root}/{stem}.json'
    index_name = f'{root}/index.json'
    rows = read_json(store, index_name, [])
    require(isinstance(rows, list), 'Invalid standalone index')
    existing = next((row for row in rows if row['submission_sha256'] == sha), None)
    if not archived:
        source = store.source(path)
        require(cutoff <= utc(source['submitted_at_utc']) + timedelta(minutes=5), 'Future research cutoff')
    history, extra = {}, {}
    if screen:
        info, stocks, csv = martin_luk.parse(text, cutoff)
        csv_name, chart_name = f'{root}/{stem}.csv', f'{root}/charts/{folder}.svg'
        # A replay verifies the original chart without fetching data or rendering it again.
        chart = store.read(chart_name) if existing else martin_luk.render(info, stocks)
        require(chart, 'Missing archived chart')
        extra = {**info, 'watchlist_url': WEB + csv_name, 'watchlist_sha256': digest(csv),
                 'chart_url': WEB + chart_name, 'chart_sha256': digest(chart)}
        history.update({csv_name: csv, chart_name: chart})
    report = encode({'schema_version': 'radar_standalone_v1', 'prompt': prompt, 'run_id': run,
                     'cutoff_bjt': cutoff.isoformat(), 'submission_sha256': sha, 'markdown': text,
                     'research_quality': 'not_certified_by_archive_tool', **extra})
    history.update({md_name: raw, json_name: report})
    if archived:
        require(existing and archived['run_id'] == run and archived['prompt'] == prompt
                and archived['source']['path'] == path and archived['json_sha256'] == digest(report)
                and all(archived.get(k) == v for k, v in extra.items())
                and archived['markdown_url'] == WEB + md_name and archived['json_url'] == WEB + json_name,
                'Archived receipt and index disagree')
    if existing:
        require(existing['stem'] == stem and existing['cutoff_bjt'] == cutoff.isoformat()
                and existing['json_sha256'] == digest(report)
                and all(existing.get(k) == v for k, v in extra.items())
                and all(store.read(name) == data for name, data in history.items()),
                'Archived report mismatch')
        if archived:
            if current != archived:
                commit(store, root, {receipt_name: encode(archived)}, 'Restore standalone archive receipt')
            return archived

    changes = {}
    if not existing:
        latest = f'{root}/latest/report' if screen else f'{root}/latest'
        require(rows or (store.read(latest + '.md') is None and store.read(latest + '.json') is None),
                'Missing standalone index for an existing latest report')
        # A retry may see the first push without its receipt. Only accept identical bytes.
        for name, data in history.items():
            require(store.read(name) in (None, data), 'Immutable history conflict')
        commit(store, root, history, f'Store {prompt} report for Git readback')
        row = {'id': key, 'stem': stem, 'submitted_at_utc': source['submitted_at_utc'],
               'cutoff_bjt': cutoff.isoformat(), 'submission_sha256': sha, 'json_sha256': digest(report), **extra}
        rows.append(row)
        rows.sort(key=lambda r: (r['cutoff_bjt'], r['submitted_at_utc'], r['id']), reverse=True)
        changes[index_name] = encode(rows)
        changes[f'{root}/README.md'] = listing(prompt, rows)
        if rows[0] == row:
            changes[latest + '.md'] = raw
            changes[latest + '.json'] = report
            if screen:
                changes[f'{root}/latest/watchlist.csv'] = csv
                changes[f'{root}/latest/chart.svg'] = chart
                changes[f'{root}/latest/README.md'] = encode_lines([
                    f"# Martin Luk 选股 · {info['trade_date']} · {len(stocks)} 只候选", '',
                    f"研究截点（北京时间）{cutoff:%Y-%m-%d %H:%M}", '',
                    f'[正文](report.md) · [名单](watchlist.csv) · [JSON](report.json) · [回执](../receipts/{key}.json) · [历史](../)', '',
                    '![本期 K 线](chart.svg)'])
    receipt = {'status': 'archived', 'prompt': prompt, 'run_id': run, 'source': source,
               'cutoff_bjt': cutoff.isoformat(), 'submission_sha256': sha, 'json_sha256': digest(report),
               'markdown_url': WEB + md_name, 'json_url': WEB + json_name,
               'verification': 'report_csv_chart_read_back' if screen else 'two_report_files_read_back',
               'research_quality': 'not_certified_by_archive_tool', **extra}
    changes[receipt_name] = encode(receipt)
    commit(store, root, changes, f'Publish verified {prompt} archive receipt')
    return receipt


def record_failure(store, path, exc):
    failure = {'status': 'failed', 'submission': path, 'error': str(exc)}
    try:
        prompt, key = identify(path)
        root = f'standalone/{prompt}'
        name = f'{root}/receipts/{key}.json'
        current, archived = receipt_history(store, name)
        record = {**failure, 'archived_receipt': archived}
        if current != record:
            commit(store, root, {name: encode(record)}, 'Record standalone submission failure')
    except GitError:
        raise
    except (ValueError, KeyError, TypeError):
        # An invalid path or damaged receipt must never become a write target.
        pass
    return failure


def paths(raw):
    return set(raw.decode('utf-8', errors='backslashreplace').split('\0')[:-1])


def process_inbox(store, push_range=None):
    # Actions can coalesce pending jobs. Drain all queues, but report this push separately.
    pending = paths(store.git('ls-files', '-z', '--', GLOB))
    focus = pending
    if push_range:
        before, after = push_range
        require(all(re.fullmatch(r'[a-f0-9]{40}', ref) for ref in push_range), 'Invalid push range')
        if before == '0' * 40:
            before = store.git('hash-object', '-w', '-t', 'tree', '--stdin', stdin=b'').decode().strip()
        focus = paths(store.git('diff', '--no-renames', '--diff-filter=AMT', '--name-only', '-z',
                                before, after, '--', GLOB))
    result = {'receipts': [], 'errors': [], 'other_errors': []}
    for path in sorted(pending | focus):
        try:
            # Recheck history on explicit audits. Ordinary pushes only need other pending or changed files.
            if path not in focus:
                prompt, key = identify(path)
                prior = read_json(store, f'standalone/{prompt}/receipts/{key}.json')
                if (isinstance(prior, dict) and prior.get('status') == 'archived'
                        and prior.get('submission_sha256') == digest(store.read(path))):
                    continue
            receipt = publish(store, path)
        except GitError:
            raise
        except (ValueError, KeyError, TypeError) as exc:
            failure = record_failure(store, path, exc)
            result['errors' if path in focus else 'other_errors'].append(failure)
            continue
        if path in focus:
            if push_range and digest(store.git('cat-file', 'blob', f'{after}:{path}')) != receipt['submission_sha256']:
                result['errors'].append({'submission': path, 'error': 'Superseded before archival'})
            else:
                result['receipts'].append(receipt)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--publish', action='store_true', required=True)
    parser.add_argument('--push-range', nargs=2, metavar=('BEFORE', 'AFTER'))
    args = parser.parse_args()
    for attempt in range(3):
        try:
            with tempfile.TemporaryDirectory(prefix='radar-standalone-') as directory:
                result = process_inbox(GitStore(directory), args.push_range)
            print(json.dumps(result, indent=2, ensure_ascii=False))
            if summary := os.environ.get('GITHUB_STEP_SUMMARY'):
                with open(summary, 'a', encoding='utf-8') as out:
                    print(f"本次归档 {len(result['receipts'])} 份，失败 {len(result['errors'])} 份。"
                          f"其他待处理 {len(result['other_errors'])} 份。", file=out)
                    for item in result['receipts']:
                        print(f"- [{item['prompt']} · {item['cutoff_bjt']}]({item['markdown_url']})", file=out)
            return int(bool(result['errors']))
        except GitError as exc:
            if not exc.retryable or attempt == 2:
                raise
            print(f'{exc}. Retrying from a fresh checkout.', file=sys.stderr)


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as exc:
        raise SystemExit('Standalone archive failed: ' + str(exc))
