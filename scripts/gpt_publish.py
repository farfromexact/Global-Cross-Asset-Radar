"""Archive a full Radar run, a three-report submission or a standalone China equity report.

The same file is deployed to the report repository. No model, scheduler, data
collector, or research-quality certification is involved.
"""
import argparse
import base64
from datetime import datetime, timezone, timedelta
from decimal import Decimal
import hashlib
from html import escape
from io import BytesIO
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile
import unicodedata
from urllib.parse import urlsplit

REPOSITORY = 'farfromexact/Global-Cross-Asset-Radar'
REMOTE = 'https://github.com/' + REPOSITORY + '.git'
DOMAINS = ('global', 'commodities', 'free')
EXAMPLE_BODIES = {'global': '全球报告全文', 'commodities': '商品报告全文', 'free': 'Free Report 全文',
                  'china_equity': 'A 股报告全文'}
FORMAT = 'radar_text_archive_v1'
EQUITY_FORMAT = 'radar_china_equity_text_v1'
FULL_FORMAT = 'radar_four_reports_text_v1'
ALL_DOMAINS = (*DOMAINS, 'china_equity')
FORMAT_DOMAINS = {FORMAT: DOMAINS, EQUITY_FORMAT: ('china_equity',), FULL_FORMAT: ALL_DOMAINS}
BJT = timezone(timedelta(hours=8))
MARKER = re.compile(r'^<!-- radar:([a-z][a-z0-9_-]*) -->(?:\r?\n|\Z)', re.M)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def utc(value):
    stamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
    require(stamp.tzinfo is not None, 'Timestamp needs a timezone')
    return stamp.astimezone(timezone.utc)


def iso(value):
    return value.astimezone(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')


def parse_submission(raw):
    require(len(raw) <= 4_000_000, 'Submission exceeds 4 MB')
    text = raw.decode('utf-8-sig')
    require('\x00' not in text, 'NUL byte in report')
    markers = list(MARKER.finditer(text))
    require(tuple(m[1] for m in markers) in FORMAT_DOMAINS.values(),
            'Expected global, commodities, free and optionally china_equity in order, or china_equity alone')
    require(not text[:markers[0].start()].strip(), 'Unexpected content before first report')
    reports = {}
    for i, match in enumerate(markers):
        end = markers[i + 1].start() if i + 1 < len(markers) else len(text)
        body = text[match.end():end]
        domain = match.group(1)
        stripped = body.strip()
        require(stripped, 'Empty report: ' + domain)
        require(stripped not in EXAMPLE_BODIES.values(), 'Unfilled delivery example: ' + domain)
        reports[domain] = body
    return reports


SCORE_DIMENSIONS = ('逻辑', '赔率|凸性', '催化', '价格|期限|波动', '拥挤|技术')
SCORE_LIMITS = (25, 25, 20, 15, 15)
NUMBER = r'-?\d{1,3}(?:\.\d{1,3})?'
SCORE_VECTOR = re.compile(rf'(?<![\d./+])({NUMBER}(?:\s*[/+]\s*{NUMBER}){{4}})(?:\s*=\s*({NUMBER})(?:\s*/\s*100)?)?(?![\d.]|\s*[/+])')
EMPTY_RANK = re.compile(r'空榜|(?:无|没有)(?:合格|合适|可入榜的)?(?:候选|机会)|no[ -]trade', re.I)
RANK_REF = re.compile(r'榜\s*(?:第|#)?\s*([0-9]+|[一二三四五六七八九十]+)')
WAIT = re.compile(r'^(?:本期|当前|今日|本轮|暂时|暂|继续|保持|维持|先)*'
                  r'(?:无(?!条件)|没有|空仓|观望|等|待|不(?:开仓|新增|新开|交易|建仓|加仓|动)|no[ -]trade)', re.I)
FENCED_OR_COMMENT = re.compile(r'^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?(?:^ {0,3}\1[ \t]*$|\Z)|<!--.*?(?:-->|\Z)', re.M | re.S)
EXPECTED_CHAPTERS = {'global': 10, 'commodities': 11}
FULL_PROSE_THRESHOLD = 1500
COMBINED_H1 = re.compile(r'(?m)^ {0,3}# [1-4](?:\.(?!\d)|[、)\s])')
BATCH_TAIL = re.compile(r'(?m)^ {0,3}#{1,3}[ \t]+本批次')
WORKFLOW_HEADING = re.compile(
    r'(?mi)^ {0,3}#{1,6}[ \t]+(?:[\d.、)\s]+|[一二三四五六七八九十]+[、.\s]+)?'
    r'(?:Research Director|Research Plan|独立研究计划|研究计划(?:\s*[与和｜|:：]|$)|'
    r'Evidence Ledger|证据账本|Quantitative Audit(?:or)?|独立数值审计|数值审计|'
    r'Adversarial Review(?:er)?|反方审查|反方审稿|反方挑战)(?:\s|$|[｜|:：（(])'
)
NON_INSTRUMENT_CANDIDATE = re.compile(r'(?:不是|非)可执行标的|无单一(?:证券|可交易)?标的')
INLINE_SOURCE_LINK = re.compile(r'\[[^\]\n]+\]\(https?://[^\s)]+\)')
CUTOFF_DECLARATION = re.compile(r'截点|截止时间|information cutoff', re.I)
UNTRACKED_QA_PATH = re.compile(r'(?<![A-Za-z0-9_])qa/gpt/')


def visible_markdown(body):
    text = FENCED_OR_COMMENT.sub('', body.replace('\r\n', '\n'))
    # A full-width bar is content, even in a Chinese table cell.
    text = '｜'.join(unicodedata.normalize('NFKC', piece) for piece in text.split('｜'))
    return text.replace('**', '').replace('`', '')


def report_section(text, title, *, include_title=False):
    start = None
    level = 0
    for heading in re.finditer(r'^ {0,3}(#{1,6})[ \t]+([^\n]+)', text, re.M):
        depth = len(heading[1])
        if start is not None and depth <= level:
            return text[start:heading.start()].strip()
        if start is None and re.search(title, heading[2], re.I):
            start, level = heading.start() if include_title else heading.end(), depth
    return text[start:].strip() if start is not None else ''


def ranking_tables(section):
    def cells(line):
        return [cell.strip() for cell in re.split(r'(?<!\\)\|', line.strip().strip('|'))]

    def is_separator(line):
        return '|' in line and all(re.fullmatch(r':?-{3,}:?', cell) for cell in cells(line))

    tables = []
    lines = section.splitlines()
    i = 1
    while i < len(lines):
        if '|' in lines[i - 1] and is_separator(lines[i]):
            headers = cells(lines[i - 1])
            rows = []
            j = i + 1
            while j < len(lines) and '|' in lines[j]:
                if j + 1 < len(lines) and is_separator(lines[j + 1]):
                    break
                if len(rows) <= 5:
                    rows.append(cells(lines[j]))
                j += 1
            tables.append((headers, rows))
            i = j + 1
        else:
            i += 1
    return tables


def ranking_table(section):
    tables = ranking_tables(section)
    return tables[0] if tables else ([], [])


def score_issue(headers, row):
    score_cells = [cell for title, cell in zip(headers, row)
                   if re.search(r'评分|分数|五项|五维|分项|总分|得分|逻辑|score', title, re.I)]
    dimensions = [next((i for i, title in enumerate(headers) if re.match(rf'(?:{name})', title)), None)
                  for name in SCORE_DIMENSIONS]
    parts, totals = [], []
    if None not in dimensions and len(set(dimensions)) == 5:
        for i, limit in zip(dimensions, SCORE_LIMITS):
            match = re.fullmatch(rf'({NUMBER})(?:\s*/\s*{limit})?(?:\s*分)?', row[i])
            if match:
                parts.append(Decimal(match[1]))
    else:
        for cell in score_cells:
            vector = SCORE_VECTOR.search(cell)
            if vector:
                parts = [Decimal(n) for n in re.split(r'\s*[/+]\s*', vector[1])]
                if vector[2] is not None:
                    totals.append(Decimal(vector[2]))
                break
        if not parts:
            labelled = ' '.join(score_cells)
            for name in SCORE_DIMENSIONS:
                match = re.search(rf'(?:{name})\s*[:=]?\s*({NUMBER})(?![\d.])', labelled)
                if match:
                    parts.append(Decimal(match[1]))
    for title, cell in zip(headers, row):
        total = re.search(rf'(?:总分|total score)\s*[:=]?\s*({NUMBER})(?![\d.])', cell, re.I)
        if not total and re.search(r'总分|合计|total', title, re.I) and not SCORE_VECTOR.match(cell):
            total = re.match(rf'({NUMBER})(?![\d.])', cell)
        if total:
            totals.append(Decimal(total[1]))
    claimed_score = any(re.search(r'^-?\d+(?:\.\d+)?\s*(?:分|$|[,(;])|^\d+(?:\s*[/+]\s*\d+){2,}'
                                  r'|(?:总分|得分|total)\s*[:=]?\s*-?\d', cell, re.I) for cell in score_cells)
    unscored = any(re.search(r'(?:暂不|不予|未|不)(?:评分|打分|赋总分)|总分留空', cell) for cell in score_cells)
    if totals or ((parts or claimed_score) and not unscored):
        if len(parts) != 5 or not totals:
            return '写全五项分数及总分，例如 19/12/15/8/8=62'
        if any(not 0 <= value <= limit for value, limit in zip(parts, SCORE_LIMITS)):
            return '五项分数须在各自的 25/25/20/15/15 上限内'
        if any(total != sum(parts) for total in totals):
            return '总分须等于五项得分之和'
    else:
        notes = [cell for title, cell in zip(headers, row)
                 if re.search(r'原因|理由|依据|判断|状态|结论|吸引力|行动', title)]
        for note in score_cells + notes:
            note = re.sub(r'(?:暂不|不予|未|不)?评分|(?:继续|条件)?观察|等待|待定|不追|暂缓|不交易|N/?A', '', note, flags=re.I)
            if score_cells and re.search(r'[A-Za-z\u4e00-\u9fff]', note):
                break
        else:
            return '给出五项评分和总分，或说明留空总分的具体原因'
    return ''


def justified_empty_rank(section):
    if not EMPTY_RANK.search(section):
        return False
    body = section.partition('\n')[2]
    followup = re.search(r'(?:下一(?:步|验证(?:点|条件)?|次)|等待|复核|待|若)\s*:?\s*(\w[^。\n]*)', body)
    if not followup:
        return False
    reason = EMPTY_RANK.sub('', body[:followup.start()])
    reason = re.sub(r'本期|本轮|本次|当前|今日|原因|理由|因为|所以', '', reason)
    return bool(re.search(r'[A-Za-z\u4e00-\u9fff]', reason))


def structure_issues(domain, body):
    text = visible_markdown(body)
    issues = []
    if COMBINED_H1.search(text):
        issues.append('单篇标题勿带 # 1/# 2 等合稿序号，请各自独立成篇')
    if BATCH_TAIL.search(text):
        issues.append('删除跨篇共用的“本批次…”章节，各篇边界写在本篇内')
    if WORKFLOW_HEADING.search(text):
        issues.append('研究计划、证据账本、数值审计与反方审查属内部工序，勿作为正文标题输出')
    if UNTRACKED_QA_PATH.search(text):
        issues.append('勿在正文引用未纳管的 qa/gpt/ 路径，质量审查记录仅保留在工作区')
    if not re.search(r'(?m)^ {0,3}## 1(?:\.(?!\d)|[、)\s])', text) and re.search(r'(?m)^ {0,3}## [1-4]\.1\b', text):
        issues.append('勿使用 ## 1.1 / ## 2.1 等合稿分节号，请按单篇章节独立编号')
    if domain in EXPECTED_CHAPTERS:
        expected = EXPECTED_CHAPTERS[domain]
        chapters = [int(n) for n in re.findall(r'(?m)^ {0,3}## (\d+)(?:\.(?!\d)|[、)\s])', text)]
        if not chapters:
            chapters = [int(n) for n in re.findall(r'(?m)^ {0,3}### (\d+)(?:\.(?!\d)|[、)\s])', text)]
        if (len(chapters) >= 5 or len(text) >= FULL_PROSE_THRESHOLD) and chapters != list(range(1, expected + 1)):
            issues.append(f'须完整保留 1—{expected} 章顺序结构')
    if len(text) >= FULL_PROSE_THRESHOLD:
        if not CUTOFF_DECLARATION.search(text):
            issues.append('单篇开头须独立写明北京时间信息截点')
        if not INLINE_SOURCE_LINK.search(text):
            issues.append('核心事实须就近附可点击的 Markdown 原始来源链接 [说明](https://...)')
    return issues


def decision_issues(body, *, board=False):
    # Inspect visible Markdown only. Archive the original bytes, including its formatting.
    text = visible_markdown(body)
    rank = report_section(text, r'机会(?:排行)?榜|机会排[名序]|opportunit(?:y|ies) rank', include_title=True)
    if not rank:
        rank = report_section(text, EMPTY_RANK.pattern, include_title=True)
    actions = report_section(text, r'最终行动|final actions?')
    tables = ranking_tables(rank)
    headers, rows = tables[0] if tables else ([], [])
    issues, names = [], set()
    if len(tables) > 1:
        issues.append('统一机会榜只保留一张候选比较表，删除重复旧表')
    if rows:
        if len(rows) > 5:
            issues.append('机会榜最多列五个候选')
        for n, row in enumerate(rows[:5], 1):
            if len(row) != len(headers):
                issues.append(f'机会榜第{n}行的列数与表头不符')
                continue
            if NON_INSTRUMENT_CANDIDATE.search(' '.join(row)):
                issues.append(f'机会榜第{n}行：候选须为具体可交易工具或合约，勿填抽象宏观变量')
            candidates = [cell for title, cell in zip(headers, row)
                          if re.search(r'候选|工具|合约|方案|主题|表达|品种|标的|机会', title)
                          or (board and title == '方向')]
            row_names = set()
            if board and row[0]:
                row_names.add(row[0].split()[0])
            for cell in candidates or row[:1]:
                label = re.sub(r'^\d+[.、):\s]+', '', cell).strip()
                if re.search(r'[A-Za-z\u4e00-\u9fff]|\d{6}', label):
                    row_names.add(label)
                    row_names.update(re.findall(r'[A-Z]{1,8}\d{3,4}|(?<![A-Za-z])[A-Z]{2,6}(?![A-Za-z])'
                                                r'|[\u4e00-\u9fff]{2,6}\d{2,4}|(?<!\d)\d{6}(?!\d)', label))
            if not row_names:
                issues.append(f'机会榜第{n}行缺候选名或工具')
            names.update(row_names)
            if not board:  # Compact rows are checked with their price basis in board_record.
                issue = score_issue(headers, row)
                if issue:
                    issues.append(f'机会榜第{n}行：{issue}')
    elif not justified_empty_rank(rank):
        issues.append('补统一机会榜的候选比较表，或写明空榜原因和下一验证条件')

    if not actions:
        issues.append('补最终行动，写清现在做还是等以及改判条件')
    elif rows or EMPTY_RANK.search(rank):
        codes = {name for name in names if name.isascii() and name.isalnum()}
        labels = names - codes

        def linked(line):
            return ('榜首' in line or RANK_REF.search(line) or
                    codes.intersection(re.findall(r'[A-Za-z0-9]+', line)) or any(name in line for name in labels))

        positions = {str(i) for i in range(1, min(5, len(rows)) + 1)} | set('一二三四五'[:len(rows)])
        if set(RANK_REF.findall(actions)) - positions or ('榜首' in actions and not rows):
            issues.append('最终行动引用了榜外序号')
        elif rows and not linked(actions):
            issues.append('在最终行动中用候选名、合约或榜内序号对应机会榜')
        else:
            decisions = re.findall(r'(?m)^[ \t]*(?:[-*] )?([AB])[.、):][ \t]*([^\n]+)', actions)
            for slot, line in decisions or [('A', actions.splitlines()[0])]:
                decision = line.split(':', 1)[-1].strip()
                if not rows and slot == 'A' and not WAIT.match(decision):
                    issues.append('空榜时最终行动应明确等待或没有新交易')
                elif rows and decisions and not WAIT.match(decision) and not linked(decision):
                    issues.append(('当前新交易' if slot == 'A' else '条件候选') + '须对应榜内候选')
    return issues


# The table is the record. A reference reuses the exact decision without another attachment.
V26_FILE = re.compile(r'[-_]v26[-_.]', re.I)
V26_MARK = re.compile(r'(?:规则\s*v26|on_demand_\d{4}-\d\d-\d\d_v26)\b', re.I)
PLAN_COLUMNS = ('方案号', '工具与方向', '参考价及时点', '持有期', '五项评分', '证据可信度', '执行状态', '触发与撤销')
PLAN_ID = r'[A-Z]{1,8}[0-9]{1,8}'
PLAN_TAG = re.compile(rf'【({PLAN_ID})(?:｜([^【】\n]+))?】')
LEVELS = ('低', '中', '较高', '高')
INSTRUMENT = r'[A-Za-z0-9][A-Za-z0-9._:/-]{0,63}'
LEG = re.compile(rf'({INSTRUMENT})\s*(多|空)\s*(\d+(?:\.\d+)?)')
QUOTE = re.compile(rf'({INSTRUMENT})=(-?\d+(?:\.\d+)?)([^×@;,\d.][^×@;]*)×(\d+(?:\.\d+)?)'
                   r'@(\d{4}-\d\d-\d\d)(\d\d:\d\d)?([^\d;].*)')


def link_issues(body, strict):
    # Never fetch arbitrary inbox links in CI. Support literal parentheses inside a URL.
    links = re.compile(r'\]\(\s*<?(https?://(?:[^\s()<>]|\([^\s()<>]*\))*)', re.I)
    for match in links.finditer(FENCED_OR_COMMENT.sub('', body)):
        url = match[1]
        try:
            parsed = urlsplit(url)
            host = (parsed.hostname or '').lower().rstrip('.')
            if ('.' not in host or host.endswith('.invalid') or parsed.username is not None
                    or parsed.port == 0 or re.search(r'%(?![\da-fA-F]{2})', url)):
                raise ValueError
        except ValueError:
            return ['来源链接格式无效，请从原件复制直达地址']
        if strict and (host == 'vertexaisearch.cloud.google.com' or '/grounding-api-redirect/' in parsed.path):
            return ['请将搜索跳转链接换成已核原件直达地址']
    return []


def plan_legs(tools, quotes, unscored):
    legs = []
    for leg in tools.split(';'):
        match = LEG.fullmatch(leg.strip())
        require(match and Decimal(match[3]) > 0, '逐腿写代码、多或空和正数量')
        legs.append((match[1].upper(), match[2], Decimal(match[3])))
    if unscored and quotes == '缺价':
        return tuple(legs), ()
    values = []
    for item in quotes.split(';'):
        match = QUOTE.fullmatch(re.sub(r'\s+', '', item))
        require(match and Decimal(match[4]) > 0, '逐腿写代码=价格单位×乘数@日期时间口径')
        code, price, unit, multiplier, day, clock, basis = match.groups()
        datetime.fromisoformat(day + ('T' + clock if clock else ''))
        values.append((code.upper(), Decimal(price), unit, Decimal(multiplier), day, clock, basis))
    require([v[0] for v in values] == [leg[0] for leg in legs], '报价腿与工具代码、次序不符')
    return tuple(legs), tuple(values)


def plan_record(row, domain):
    key, tools, quotes, horizon, score, confidence, state, trigger = (row[name] for name in PLAN_COLUMNS)
    require(re.fullmatch(PLAN_ID, key) and horizon, '缺有效方案号或持有期')
    require(state in ('可行动', '待触发', '受限', '放弃'), '执行状态须为可行动、待触发、受限或放弃')
    vector = SCORE_VECTOR.fullmatch(score)
    if vector and vector[2]:
        points = tuple(Decimal(v) for v in re.split(r'\s*[/+]\s*', vector[1]))
    else:
        require(re.fullmatch(r'未评分\([^)]+\)', score) and state in ('受限', '放弃'),
                '五项评分须给分项与合计，或未评分(具体原因)并受限或放弃')
        points = None
    evidence = re.fullmatch(r'(?:商品([0-5])层|非商品)/(低|中|较高|高)(/夜盘待核)?', confidence)
    require(evidence and (evidence[1] or domain != 'commodities'), '证据可信度须写商品层数和档位或非商品/档位')
    if evidence[1]:
        count = int(evidence[1])
        require(count or not points, '零层支持不得赋方向总分')
        require(LEVELS.index(evidence[2]) <= (0 if count < 2 else 1 if count == 2 else 3),
                '商品可信度超过独立支持层数上限')
    if evidence[3]:
        require(evidence[1] and evidence[2] != '高' and state in ('受限', '放弃'), '夜盘待核须限制可信度及执行')
    tag = PLAN_TAG.fullmatch(trigger)
    require(tag and tag[1] == key and re.fullmatch(r'触发[^;]+;撤销.+', tag[2] or ''),
            '按本行方案号写【方案号｜触发条件；撤销条件】')
    legs, values = plan_legs(tools, quotes, points is None)
    return dict(工具与方向=legs, 参考价及时点=values, 持有期=horizon, 五项评分=points,
                证据可信度=confidence, 执行状态=state, 触发与撤销=tag[2])


# The reader-facing board is stored as supplied. Join the short rows to their
# price/trigger notes in memory, reusing the v26 quote, evidence and action checks.
V29_FILE = re.compile(r'[-_]v29[-_.]', re.I)
V29_MARK = re.compile(r'收件规则\s*v29\b', re.I)
BOARD_COLUMNS = ('方向', '总分', '逻辑25', '赔率25', '催化20', '价与波15', '技术15',
                 '预期持有', '阶段', '工具', '亏损封顶')
BOARD_NOTE = re.compile(rf'^ *[-*] +({PLAN_ID}) *｜(.+)$', re.M)


def board_notes(rank):
    notes = {}
    for key, fields in BOARD_NOTE.findall(rank):
        require(key not in notes, f'{key} 重复报价说明')
        parts = [v.strip() for v in fields.split('｜', 3)]
        require(len(parts) == 4 and all(parts), f'{key} 写报价、可信度、评分基准和触发撤销')
        notes[key] = parts
    return notes


def board_scores(total, fields, basis, state):
    """A slash pairs reference and conditional scores in that order, never two tools."""
    if total in ('未评', '未评分'):
        require(re.fullmatch(r'未评分\([^)]+\)', basis), '未评分须说明具体原因')
        partial = []
        for cell, cap in zip(fields, SCORE_LIMITS):
            if cell in ('—', '-'):
                partial.append(None)
            else:
                require(re.fullmatch(NUMBER, cell) and 0 <= Decimal(cell) <= cap, '未评的单项越界或格式错误')
                partial.append(Decimal(cell))
        return basis, tuple(partial)

    match = re.fullmatch(rf'(?:现({NUMBER})(?:\s*/\s*条({NUMBER}))?|条({NUMBER}))', total)
    require(match, '总分须写现分、条分、现分/条分或未评')
    spot, paired, conditional_only = match.groups()
    conditional = paired or conditional_only
    totals = [s for s in (spot, conditional) if s is not None]
    if conditional:
        require(re.fullmatch(r'条件价=.+', basis) and re.search(r'\d', basis), '条件分须有明确条件价')
        require(spot is not None or state != '可行动', '仅条件分不可支持现在行动')
    else:
        require(basis == '现价', '现分须对应现价')
    columns = [re.split(r'\s*/\s*', cell) for cell in fields]
    require(all(len(pair) == len(totals) for pair in columns), '分项与现/条总分数量不一致')
    vectors = []
    for values, claimed in zip(zip(*columns), totals, strict=True):
        require(all(re.fullmatch(NUMBER, s) for s in values), '五项得分须为数字')
        points = tuple(Decimal(n) for n in values)
        require(all(0 <= n <= cap for n, cap in zip(points, SCORE_LIMITS)), '五项得分超上限或为负')
        require(sum(points) == Decimal(claimed), '现价与条件价须分别核对五项之和')
        vectors.append('/'.join(values) + '=' + claimed)
    return vectors[0], tuple(vectors[1:])


def board_record(cells, notes, domain):
    direction, total, *fields, horizon, state, tools, capped = cells
    match = re.fullmatch(rf'({PLAN_ID})\s+\S.*', direction)
    require(match, '方向列须含方案号及观点')
    key = match[1]
    require(key in notes, f'{key} 缺对应报价说明或方案号重复')
    quotes, confidence, basis, trigger = notes.pop(key)
    require(capped in ('是', '否', '待核'), '亏损封顶须写是、否或待核')
    require(state != '可行动' or capped != '待核', '可行动方案须明确损失边界')
    score, other = board_scores(total, fields, basis, state)
    row = dict(zip(PLAN_COLUMNS, (key, tools, quotes, horizon, score, confidence, state, trigger)))
    record = plan_record(row, domain)
    record.update(评分基准=basis, 补充分项=other, 亏损封顶=capped)
    return key, record


def plan_issues(reports, *, board=False):
    issues, plans, prices, multipliers, scenarios = [], {}, {}, {}, {}
    for domain in ('global', 'commodities'):
        if domain not in reports:
            continue
        text = visible_markdown(reports[domain])
        marker = V29_MARK if board else V26_MARK
        if not marker.search(text[:1500]):
            issues.append(f'{domain} 开头注明收件规则 v29' if board else f'{domain} 开头注明规则 v26')
        rank = report_section(text, r'机会(?:排行)?榜|机会排[名序]', include_title=True)
        headers, rows = ranking_table(rank)
        if board:
            actions = report_section(text, r'最终行动')
            action_lines = re.findall(r'(?m)^[ \t]*(?:[-*] )?A[.、)][ \t]*([^\n]*)', actions)
            if len(action_lines) != 1 or not action_lines[0].strip():
                issues.append(f'{domain} 最终行动只写一个 A 行')
            if not rows and (headers or BOARD_NOTE.search(rank) or PLAN_TAG.search(text)):
                issues.append(f'{domain} 空榜不列空表、方案号或报价说明')
        if not rows:
            if not justified_empty_rank(rank):
                issues.append(f'{domain} 补统一机会榜或本期空榜说明')
            continue
        if board:
            if tuple(headers) != BOARD_COLUMNS:
                issues.append(f'{domain} v29 表头应为 ' + '、'.join(BOARD_COLUMNS))
                continue
            try:
                notes = board_notes(rank)
            except ValueError as error:
                issues.append(f'{domain} {error}')
                continue
        elif any(headers.count(name) != 1 for name in PLAN_COLUMNS):
            issues.append(f'{domain} 机会榜缺列或重复列，须含 ' + '、'.join(PLAN_COLUMNS))
            continue
        local = {}
        for i, cells in enumerate(rows[:5], 1):
            if len(cells) != len(headers):
                continue  # decision_issues reports this row
            try:
                if board:
                    key, record = board_record(cells, notes, domain)
                else:
                    row = dict(zip(headers, cells))
                    key = row['方案号']
                    record = plan_record(row, domain)
                require(key not in local, '同篇方案号重复')
            except ValueError as error:
                issues.append(f'{domain} 榜{i} {error}')
                continue
            local[key] = record
            previous = plans.setdefault(key, record)
            for field, value in record.items():
                if previous[field] != value:
                    issues.append(f'{key} 跨篇{field}不一致')
            for code, price, unit, multiplier, day, clock, basis in record['参考价及时点']:
                if multipliers.setdefault((code, unit), multiplier) != multiplier:
                    issues.append(f'{code} 同报价单位乘数不一致')
                if prices.setdefault((code, day, clock, basis), (price, unit)) != (price, unit):
                    issues.append(f'{code} 同时点同口径参考价或单位不一致')
            scenario = (record['工具与方向'], record['持有期'])
            other = scenarios.setdefault(scenario, key)
            if other != key and not re.search(rf'异案【{key}】[^。\n]+', rank):
                issues.append(f'{key} 与 {other} 同工具方向配比和期限，复用方案号或在榜后写异案【{key}】及理由')
        if board and notes:
            issues.append(f'{domain} 报价说明没有对应方案 ' + '、'.join(notes))
        if not local:
            continue
        for tag in PLAN_TAG.finditer(text):
            if tag[1] not in local:
                issues.append(f'{domain} 引用了榜外方案 {tag[1]}')
            elif tag[2] is not None and tag[2] != local[tag[1]]['触发与撤销']:
                issues.append(f'{domain} {tag[1]} 触发与撤销不一致')
        summary = report_section(text, r'^1[.、)\s].*结论')
        actions = report_section(text, r'最终行动')
        summary_ids = {tag[1] for tag in PLAN_TAG.finditer(summary) if tag[2] and tag[1] in local}
        if not summary_ids:
            issues.append(f'{domain} 首章结论须复制重点方案的完整触发与撤销')
        if not any(tag[1] in local for tag in PLAN_TAG.finditer(actions)):
            issues.append(f'{domain} 最终行动须引用本篇【方案号】')
        action = re.search(r'(?m)^\s*(?:[-*] )?A[.、)]\s*(?:现在做什么\s*:\s*)?([^\n]+)', actions)
        if not action:
            issues.append(f'{domain} 缺最终行动 A 行')
        elif board and WAIT.match(action[1]) and not any(t[1] in local for t in PLAN_TAG.finditer(action[1])):
            issues.append(f'{domain} A 行空仓须回指最可能错过的方案')
        elif not WAIT.match(action[1]):
            ids = [tag[1] for tag in PLAN_TAG.finditer(action[1])]
            if len(ids) != 1 or local.get(ids[0], {}).get('执行状态') != '可行动':
                issues.append(f'{domain} A 行开仓只能选一项榜内可行动方案')
            elif ids[0] not in summary_ids:
                issues.append(f'{domain} A 行开仓须与首章结论对应')
            else:
                legs = local[ids[0]]['工具与方向']
                side = re.match(r'(做多|做空|买入|卖空)', action[1])
                if len(legs) == 1 and side and (side[1] in ('做多', '买入')) != (legs[0][1] == '多'):
                    issues.append(f'{domain} A 行开仓方向与方案不一致')
    return issues


def comparable_legacy_issues(reports):
    """Only compare unambiguous, single-leg, timestamped v25 rows. Do not infer triggers from prose."""
    seen = {}
    issues = []
    for domain in ('global', 'commodities'):
        text = visible_markdown(reports.get(domain, ''))
        headers, rows = ranking_table(report_section(text, r'统一机会榜'))
        for cells in rows:
            row = dict(zip(headers, cells))
            tool = next((v for k, v in row.items() if k.startswith(('具体工具', '具体合约'))), '')
            quote = re.sub(r'[,\s]', '', row.get('参考价及时点', ''))
            term = re.sub(r'\s+', '', row.get('持有期', '').split('(')[0])
            codes = re.findall(r'\b(?:SHFE|DCE|CZCE|INE|GFEX|CFFEX):[A-Z]+\d{3,4}\b', tool)
            sides = re.findall(r'做[多空]', tool)
            lot = re.search(r'(\d+)\s*(吨|桶|克|千克|元)\s*/\s*(手|点)', tool)
            price = re.match(r'(\d+(?:\.\d+)?)([^()]+)\(([^();]*?\d\d-\d\d\d\d:\d\d)', quote)
            vector = next((SCORE_VECTOR.match(v) for k, v in row.items() if '五项' in k), None)
            if not (len(codes) == len(sides) == 1 and price and term and lot and vector and vector[2]):
                continue
            key = (codes[0], sides[0], term, price[3])
            value = dict(乘数=lot.groups(), 参考价=(Decimal(price[1]), price[2]),
                         五项评分=tuple(Decimal(v) for v in re.split(r'\s*[/+]\s*', vector[1])))
            prev = seen.setdefault(key, value)
            issues.extend(f'{key[0]} 同方案{field}不一致' for field in value if value[field] != prev[field])
    return issues


def check_submission(raw, *, v26=False, v29=False):
    reports = parse_submission(raw)
    board = v29 or any(V29_MARK.search(body[:1500]) or
                       re.search(r'(?m)^\s*\|?\s*方向\s*\|\s*总分\s*\|\s*逻辑25\s*\|', body)
                       for name, body in reports.items() if name in EXPECTED_CHAPTERS)
    strict = board or v26 or any(V26_MARK.search(body[:1500]) or ('方案号' in body and '证据可信度' in body)
                                  for body in reports.values())
    issues = []
    for domain, body in reports.items():
        domain_issues = structure_issues(domain, body)
        domain_issues.extend(link_issues(body, strict))
        if domain in ('global', 'commodities'):
            domain_issues.extend(decision_issues(body, board=board))
        issues.extend(f'{domain}：{issue}' for issue in domain_issues)
    issues.extend(plan_issues(reports, board=board) if strict else comparable_legacy_issues(reports))
    require(not issues, '请补正后重提。' + '。'.join(issues))
    return reports


def receipt_path(path):
    require(re.fullmatch(r'inbox/gpt/[A-Za-z0-9][A-Za-z0-9._-]*\.md', path), 'Invalid inbox filename')
    return 'receipts/gpt/' + PurePosixPath(path).stem + '.json'


class GitError(ValueError):
    def __init__(self, message, *, retryable=True):
        super().__init__(message)
        self.retryable = retryable


def git_failure(operation, result):
    # Only fixed labels leave the process. Credential helpers can write secrets to stderr.
    stderr = result.stderr.lower()
    categories = (
        ('protected branch', False, (b'protected branch', b'gh006', b'gh013')),
        ('authentication or permission denied', False, (b'authentication failed', b'could not read username',
                                                       b'error: 401', b'error: 403', b'permission denied')),
        ('remote branch changed', True, (b'non-fast-forward', b'fetch first', b'cannot lock ref')),
        ('network failure', True, (b'could not resolve host', b'failed to connect', b'connection reset',
                                   b'connection timed out')),
    )
    for label, retryable, markers in categories:
        if any(marker in stderr for marker in markers):
            return GitError(f'git {operation} failed (exit {result.returncode}, {label})', retryable=retryable)
    return GitError(f'git {operation} failed (exit {result.returncode})')


class GitStore:
    def __init__(self, directory, remote=REMOTE, branch='main'):
        self.root = Path(directory)
        self.root.mkdir(parents=True, exist_ok=True)
        self.branch = branch
        self.git('clone', '--quiet', '--no-local', '--single-branch', '--no-tags', '--branch', branch,
                 '--config', 'core.autocrlf=false', '--config', 'user.name=Radar archive tool',
                 '--config', 'user.email=radar-archive@users.noreply.github.com', '--', remote, '.')

    def git(self, *args, stdin=None):
        env = dict(os.environ, GIT_TERMINAL_PROMPT='0')
        token = env.get('RADAR_ARCHIVE_TOKEN')
        if token:
            count = int(env.get('GIT_CONFIG_COUNT', '0'))
            env.update({'GIT_CONFIG_COUNT': str(count + 1),
                        'GIT_CONFIG_KEY_' + str(count): 'http.https://github.com/.extraheader',
                        'GIT_CONFIG_VALUE_' + str(count): 'AUTHORIZATION: basic ' +
                            base64.b64encode(('x-access-token:' + token).encode()).decode()})
        try:
            result = subprocess.run(['git', '-C', str(self.root), *args], input=stdin,
                                    capture_output=True, timeout=120, env=env)
        except subprocess.TimeoutExpired:
            raise GitError(f'git {args[0]} timed out after 120s') from None
        if result.returncode:
            raise git_failure(args[0], result)
        return result.stdout

    def checked_path(self, path):
        target = (self.root / path).resolve()
        require(target.is_relative_to(self.root.resolve()), 'Path outside archive')
        require(not (self.root / path).is_symlink(), 'Archive file must not be a symlink')
        return target

    def read(self, path):
        target = self.checked_path(path)
        return target.read_bytes() if target.is_file() else None

    def source(self, path):
        detail = self.git('log', '-1', '--format=%H%x09%cI', '--', path).decode().strip()
        commit, _, stamp = detail.partition('\t')
        require(re.fullmatch(r'[a-f0-9]{40}', commit), 'Missing submission commit')
        return {'path': path, 'commit': commit, 'submitted_at_utc': iso(utc(stamp))}

    def push_submissions(self, before, after):
        require(all(re.fullmatch(r'[0-9a-f]{40}', ref) for ref in (before, after)) and after != '0' * 40,
                'Expected the before and after commit IDs of a branch push')
        if before == '0' * 40:
            before = self.git('hash-object', '-w', '-t', 'tree', '--stdin', stdin=b'').decode().strip()

        def changed(start, end, *filters):
            raw = self.git('diff', '--no-renames', '--name-only', '-z', *filters, start, end,
                           '--', ':(top,glob)inbox/gpt/*.md')
            return set(raw.decode('utf-8', errors='backslashreplace').split('\0')[:-1])

        paths = changed(before, after, '--diff-filter=AMT')
        # A queued run can see a newer checkout. Never credit newer bytes to this push.
        superseded = paths & changed(after, 'HEAD') if paths else set()
        return paths - superseded, superseded

    def historical_receipt(self, path):
        # Older failed receipts did not retain their original archived identity.
        commits = self.git('log', '--no-renames', '--diff-filter=AM', '--format=%H', '--', path).splitlines()
        for commit in commits:
            previous = json.loads(self.git('show', commit.decode('ascii') + ':' + path))
            if previous.get('status') == 'archived':
                return previous
        return None

    def commit(self, changes, message):
        for path, raw in changes.items():
            target = self.checked_path(path)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)
        self.git('add', '--', *changes)
        if self.git('diff', '--cached', '--name-only').strip():
            self.git('commit', '-q', '-m', message)
            self.git('push', 'origin', 'HEAD:refs/heads/' + self.branch)
        commit = self.git('rev-parse', 'HEAD').decode().strip()
        self.git('fetch', 'origin', self.branch)
        self.git('merge-base', '--is-ancestor', commit, 'FETCH_HEAD')
        requests = ''.join(f'{commit}:{path}\n' for path in changes).encode('utf-8')
        blobs = BytesIO(self.git('cat-file', '--batch', stdin=requests))
        for path, expected in changes.items():
            # Each response has an object header, the exact blob bytes, and one delimiter.
            header = blobs.readline().split()
            if (len(header) != 3 or header[1] != b'blob' or header[2] != str(len(expected)).encode()
                    or blobs.read(len(expected)) != expected or blobs.read(1) != b'\n'):
                # The push may already have succeeded. Reload the checkout and its index together.
                raise GitError('Remote readback mismatch: ' + path)
        if blobs.read(1):
            raise GitError('Unexpected trailing Git readback data')
        return commit


def read_json(store, path, default=None):
    raw = store.read(path)
    return json.loads(raw) if raw is not None else default


class RunIndex:
    """Index for a single checkout. Advance it only after the final commit succeeds."""

    def __init__(self, store):
        self.path = 'manifests/runs.json'
        self.document = read_json(store, self.path,
                                  {'schema_version': 'radar_runs_v2', 'archive_mode': 'production', 'runs': []})
        require(isinstance(self.document, dict) and
                self.document.get('schema_version') in ('radar_runs_v1', 'radar_runs_v2') and
                self.document.get('archive_mode') == 'production' and isinstance(self.document.get('runs'), list),
                'Invalid run index')
        self.by_id = {}
        self.by_hash = {}
        self.latest_by_domain = {}
        for row in self.document['runs']:
            require(row['run_id'] not in self.by_id, 'Duplicate run_id in existing index')
            if row.get('archive_format') is None:
                # Structured archives predate Free Report. Use their actual report set when available.
                legacy = read_json(store, row['manifest']['path'], {})
                self.remember(row, domains=legacy.get('reports', DOMAINS))
            else:
                self.remember(row)

    def remember(self, row, *, domains=None):
        self.by_id[row['run_id']] = row
        if row.get('submission_sha256'):
            self.by_hash.setdefault(row['submission_sha256'], row)
        if domains is None:
            domains = FORMAT_DOMAINS[row['archive_format']]
        for domain in domains:
            previous = self.latest_by_domain.get(domain)
            if previous is None or order(row) > order(previous):
                self.latest_by_domain[domain] = row


def receipt_history(store, name):
    current = read_json(store, name)
    if current is None:
        return None, None
    require(isinstance(current, dict), 'Invalid submission receipt')
    if current.get('status') == 'archived':
        return current, current
    require(current.get('status') == 'failed', 'Unexpected submission receipt status')
    archived = current['archived_receipt'] if 'archived_receipt' in current else store.historical_receipt(name)
    require(archived is None or (isinstance(archived, dict) and archived.get('status') == 'archived'),
            'Invalid prior archive receipt')
    return current, archived


def check_archived(store, manifest_ref, archive_format):
    raw = store.read(manifest_ref['path'])
    require(raw is not None and digest(raw) == manifest_ref['sha256'], 'Archived manifest mismatch')
    manifest = json.loads(raw)
    domains = FORMAT_DOMAINS[archive_format]
    require(manifest['archive_format'] == archive_format and manifest['archive_status'] == 'verified'
            and set(manifest['reports']) == set(domains),
            'Archive is not complete')
    for domain in domains:
        for kind in ('markdown', 'json'):
            ref = manifest['reports'][domain][kind]
            data = store.read(ref['path'])
            require(data is not None and digest(data) == ref['sha256'], 'Archived report mismatch: ' + ref['path'])
    return manifest


def order(record):
    # New entries are ordered by submission, not an invented research cutoff.
    stamp = record.get('submitted_at_utc') or record.get('started_at_utc')
    return utc(stamp), record['run_id']


def verify_receipt(store, index, receipt):
    manifest = check_archived(store, receipt['manifest'], receipt['archive_format'])
    row = index.by_id.get(receipt['run_id'])
    require(row is not None and row['manifest'] == receipt['manifest'], 'Published receipt missing from run index')
    require(manifest['run_id'] == receipt['run_id'] and
            manifest['submission_sha256'] == receipt['submission_sha256'] == row['submission_sha256'],
            'Published receipt does not match the archived submission')


def make_receipt(manifest, manifest_ref, source_hash):
    archive_format = manifest['archive_format']
    verified = {EQUITY_FORMAT: 'two', FORMAT: 'six', FULL_FORMAT: 'eight'}
    return {'status': 'archived', 'archive_format': archive_format, 'run_id': manifest['run_id'],
            'submission_sha256': source_hash, 'manifest': manifest_ref,
            'verification': verified[archive_format] + '_report_files_read_back',
            'research_quality': 'not_certified_by_archive_tool',
            'reports': {d: 'https://github.com/' + REPOSITORY + '/blob/main/' +
                        manifest['reports'][d]['markdown']['path'] for d in FORMAT_DOMAINS[archive_format]}}


def archive_directory(store, index, path, archive_format, run_id, submitted):
    base = 'reports/' + submitted.astimezone(BJT).strftime('%Y/%m/%d/') + run_id
    # Older prompts split one research run into two files sharing an exact identifier.
    prefixes = {FORMAT: ('radar-', 'china-equity-', EQUITY_FORMAT),
                EQUITY_FORMAT: ('china-equity-', 'radar-', FORMAT)}
    if archive_format in prefixes:
        prefix, other_prefix, other_format = prefixes[archive_format]
        name = PurePosixPath(path).name
        if name.startswith(prefix):
            other = 'inbox/gpt/' + other_prefix + name[len(prefix):]
            receipt = read_json(store, receipt_path(other))
            if receipt and receipt.get('status') == 'archived' and receipt['archive_format'] == other_format:
                row = index.by_id[receipt['run_id']]
                require(row['manifest'] == receipt['manifest'], 'Paired receipt missing from run index')
                manifest = check_archived(store, row['manifest'], other_format)
                if manifest['source']['path'] == other:
                    return str(PurePosixPath(row['manifest']['path']).parent)
    return base


def latest_changes(store, index, entry, reports, files):
    latest = read_json(store, 'latest/run.json', {})
    if latest:
        latest_row = index.by_id.get(latest['run_id'])
        require(latest_row is not None and latest_row['manifest'] == latest['manifest'],
                'Latest and index disagree; preserve them for repair')
    updated = {}
    refs = dict(latest.get('reports', {}))
    origins = dict(latest.get('report_runs', {d: latest.get('run_id') for d in refs}))
    for domain, pair in reports.items():
        previous = index.latest_by_domain.get(domain)
        if previous is not None and order(previous) > order(entry):
            continue
        refs[domain] = {}
        origins[domain] = entry['run_id']
        for kind, ref in pair.items():
            filename = PurePosixPath(ref['path']).name
            target = 'latest/' + filename
            updated[target] = files[filename]
            refs[domain][kind] = {**ref, 'path': target}
    if updated:
        newest = entry if not latest or order(entry) >= order(latest) else latest
        pointer = {k: newest[k] for k in ('run_id', 'manifest')}
        pointer['submitted_at_utc'] = iso(order(newest)[0])
        updated['latest/run.json'] = encode({**pointer, 'schema_version': 'radar_latest_v2',
            'archive_mode': 'production', 'reports': refs, 'report_runs': origins})
    return updated


def publish(store, path, *, index=None, source=None):
    receipt_name = receipt_path(path)
    raw = store.read(path)
    require(raw is not None, 'Submission not found')
    content_hash = digest(raw)
    current, archived = receipt_history(store, receipt_name)
    if archived is not None:
        require(archived['submission_sha256'] == content_hash, 'Published inbox file changed; use a new filename')
    if index is None:
        index = RunIndex(store)
    if archived is not None:
        verify_receipt(store, index, archived)
        if current != archived:
            store.commit({receipt_name: encode(archived)}, 'Restore GPT receipt after successful archive recheck')
        return archived

    row = index.by_hash.get(content_hash)
    if row is not None:
        manifest = check_archived(store, row['manifest'], row['archive_format'])
        receipt = make_receipt(manifest, row['manifest'], content_hash)
        store.commit({receipt_name: encode(receipt)}, 'Record identical GPT submission receipt')
        return receipt

    if V29_FILE.search(path):
        bodies = check_submission(raw, v29=True)
    else:
        bodies = check_submission(raw, v26=True) if V26_FILE.search(path) else check_submission(raw)
    archive_format = next(key for key, domains in FORMAT_DOMAINS.items() if tuple(bodies) == domains)
    if source is None:
        source = store.source(path)
    submitted = utc(source['submitted_at_utc'])
    require(submitted <= datetime.now(timezone.utc) + timedelta(minutes=5), 'Submission timestamp is in the future')
    run_id = submitted.astimezone(BJT).strftime('%Y%m%dT%H%M%S+0800_') + content_hash[:32]
    base = archive_directory(store, index, path, archive_format, run_id, submitted)
    manifest = {'archive_format': archive_format, 'run_id': run_id, 'archive_mode': 'production',
                'submitted_at_utc': source['submitted_at_utc'], 'source': source,
                'submission_sha256': content_hash, 'archive_status': 'prepared',
                'research_provenance': {'information_cutoff_utc': None, 'registry_commit': None,
                    'data_versions': None, 'note': 'Research dates and citations remain in the original Markdown; not inferred from upload time.'},
                'research_quality': 'not_certified_by_archive_tool', 'reports': {}}
    files = {}
    for domain, markdown in bodies.items():
        content = {'schema_version': 'radar_text_report_v1', 'domain': domain, 'run_id': run_id,
                   'submitted_at_utc': source['submitted_at_utc'], 'markdown': markdown,
                   'research_provenance': manifest['research_provenance']}
        files[domain + '.md'] = markdown.encode('utf-8')
        files[domain + '.json'] = encode(content)
        manifest['reports'][domain] = {kind: {'path': base + '/' + domain + '.' + ext,
            'sha256': digest(files[domain + '.' + ext])} for kind, ext in (('markdown', 'md'), ('json', 'json'))}
    stage = {base + '/' + name: data for name, data in files.items()}
    manifest_path = base + ('/china_equity_manifest.json' if archive_format == EQUITY_FORMAT else '/run_manifest.json')
    stage[manifest_path] = encode(manifest)
    for name, data in stage.items():
        existing = store.read(name)
        require(existing is None or existing == data, 'Immutable archive conflict: ' + name)
    store.commit(stage, 'Store GPT report bytes for archive readback')
    manifest.update(archive_status='verified', archived_at_utc=iso(datetime.now(timezone.utc)))
    manifest_raw = encode(manifest)
    manifest_ref = {'path': manifest_path, 'sha256': digest(manifest_raw)}
    entry = {key: manifest[key] for key in ('run_id', 'submitted_at_utc', 'archived_at_utc', 'submission_sha256')}
    entry.update(manifest=manifest_ref, batch_status='complete', archive_format=archive_format)
    require(run_id not in index.by_id, 'Conflicting run_id')
    rows = index.document['runs']
    next_index = {**index.document, 'schema_version': 'radar_runs_v2', 'runs': [*rows, entry]}
    latest = latest_changes(store, index, entry, manifest['reports'], files)
    receipt = make_receipt(manifest, manifest_ref, content_hash)
    receipt['latest_promoted'] = bool(latest)
    changes = {**latest, manifest_path: manifest_raw, index.path: encode(next_index), receipt_name: encode(receipt)}
    store.commit(changes, 'Publish verified GPT reports and preserve archive history')
    index.document = next_index
    index.remember(entry)
    return receipt


def record_failure(store, path, error):
    failure = {'status': 'failed', 'submission': path, 'error': str(error)}
    try:
        name = receipt_path(path)
        previous, archived = receipt_history(store, name)
    except GitError:
        raise
    except (ValueError, KeyError):
        # No valid receipt path or readable prior state. Keep the original bytes for repair.
        return failure
    record = {**failure, 'archived_receipt': archived}
    if previous != record:
        store.commit({name: encode(record)}, 'Record GPT submission failure and retain its archive reference')
    return failure


def process_inbox(store, *, submissions=None):
    names = store.git('ls-files', '-z', '--', 'inbox/gpt/*.md').decode('utf-8', errors='backslashreplace')
    paths = names.split('\0')[:-1]
    errors, receipts, sources = [], [], []
    # Scan all pending files so a superseded queued workflow cannot lose a submission.
    for path in paths:
        try:
            receipt_path(path)
            sources.append(store.source(path))
        except GitError:
            raise
        except (ValueError, KeyError) as exc:
            errors.append(record_failure(store, path, exc))
    if sources:
        index = RunIndex(store)
        for source in sorted(sources, key=lambda s: (s['submitted_at_utc'], s['path'])):
            path = source['path']
            try:
                receipt = publish(store, path, index=index, source=source)
                if submissions is None:
                    receipts.append(receipt)
                elif path in submissions:
                    receipts.append({'submission': path, **receipt})
            except GitError:
                raise
            except (ValueError, KeyError) as exc:
                errors.append(record_failure(store, path, exc))
    if submissions is None:
        return {'receipts': receipts, 'errors': errors}
    current_errors = [row for row in errors if row['submission'] in submissions]
    current_errors.extend({'status': 'failed', 'submission': path, 'error': 'Submission not found'}
                          for path in sorted(submissions.difference(paths)))
    return {'receipts': receipts, 'errors': current_errors,
            'other_errors': [row for row in errors if row['submission'] not in submissions]}


def reconcile_superseded(store, after, paths, result):
    index = RunIndex(store)
    for path in sorted(paths):
        try:
            _, receipt = receipt_history(store, receipt_path(path))
            if not receipt or digest(store.git('cat-file', 'blob', f'{after}:{path}')) != receipt['submission_sha256']:
                result.setdefault('superseded', []).append(path)
                continue
            verify_receipt(store, index, receipt)
            result['receipts'].append({'submission': path, **receipt, 'archived_before_replacement': True})
        except GitError:
            raise
        except (ValueError, KeyError) as exc:
            result['errors'].append({'status': 'failed', 'submission': path, 'error': str(exc)})


def write_job_summary(result):
    target = os.environ.get('GITHUB_STEP_SUMMARY')
    if not target:
        return
    scoped = 'other_errors' in result
    title = '本次收件' if scoped else '全队列复核'
    lines = [f'## {title}', '', f"已归档 {len(result['receipts'])} 份，失败 {len(result['errors'])} 份。"]
    if scoped and result['receipts']:
        lines.append('')
        for receipt in result['receipts']:
            path = receipt['submission']
            root = f'https://github.com/{REPOSITORY}/blob/main/'
            label = '原稿已归档，随后同名改稿' if receipt.get('archived_before_replacement') else '已归档'
            lines.append(f"- {label} [{path}]({root}{receipt_path(path)}) · [该版归档清单]({root}{receipt['manifest']['path']})")
    for title, rows in (('收件错误', result['errors']), ('其他收件待处理', result.get('other_errors', []))):
        if rows:
            lines += ['', f'### {title}（{len(rows)}）', '', '<ul>']
            for row in rows:
                lines.append(f"<li><code>{escape(row['submission'])}</code> — {escape(row['error'])}</li>")
            lines.append('</ul>')
    if result.get('superseded'):
        lines += ['', '### 推送后已被后续提交改写或移除', '', '<ul>']
        lines.extend(f'<li><code>{escape(path)}</code></li>' for path in result['superseded'])
        lines.append('</ul>')
    with Path(target).open('a', encoding='utf-8') as stream:
        stream.write('\n'.join(lines) + '\n')


def smoke_test():
    """Exercise actual Git writes/readback against a disposable local bare remote."""
    with tempfile.TemporaryDirectory(prefix='radar-archive-test-') as directory:
        root = Path(directory).resolve()
        require(root.is_relative_to(Path(tempfile.gettempdir()).resolve()), 'Unexpected temporary test path')
        remote, seed = root / 'remote.git', root / 'seed'
        def git(*args):
            subprocess.run(['git', *map(str, args)], check=True, capture_output=True)
        git('init', '--bare', remote)
        git('init', '-b', 'main', seed)
        git('-C', seed, 'config', 'user.name', 'Archive synthetic test')
        git('-C', seed, 'config', 'user.email', 'test@example.invalid')
        source = seed / 'inbox/gpt/synthetic.md'
        source.parent.mkdir(parents=True)
        examples = (
            '## 统一机会榜\n|候选|评分|\n|---|---|\n|样本甲|12/10/8/5/5=40|\n## 最终行动\n榜1等待报价。\n',
            '## 统一机会榜\n空榜，因缺报价。待取得双边报价再评估。\n## 最终行动\n等待报价。\n',
            '离线样本。\n',
            '四篇同批的收盘观察。\n',
        )
        source.write_bytes(''.join(f'<!-- radar:{d} -->\n{body}' for d, body in zip(ALL_DOMAINS, examples)).encode())
        equity_source = source.with_name('china-equity-synthetic.md')
        equity_body = '## 市场判断\n合成收盘观察。\n'
        equity_source.write_bytes(('<!-- radar:china_equity -->\n' + equity_body).encode())
        git('-C', seed, 'add', '--', 'inbox/gpt')
        git('-C', seed, 'commit', '-m', 'Synthetic inbox only')
        git('-C', seed, 'remote', 'add', 'origin', remote)
        git('-C', seed, 'push', 'origin', 'main')
        store = GitStore(root / 'publisher', str(remote))
        initial = store.git('rev-parse', 'HEAD').decode().strip()
        require(store.push_submissions('0' * 40, initial) == (
            {'inbox/gpt/' + source.name, 'inbox/gpt/' + equity_source.name}, set()), 'Incomplete initial branch push')
        first = process_inbox(store)
        require(not first['errors'] and len(first['receipts']) == 2, 'Synthetic publication failed')
        again = GitStore(root / 'retry', str(remote))
        second = process_inbox(again)
        require(first == second, 'Retry changed the receipt')
        require(len(read_json(again, 'manifests/runs.json')['runs']) == 2, 'Retry duplicated batch')
        pointer = read_json(again, 'latest/run.json')
        require(set(pointer['reports']) == set(ALL_DOMAINS), 'Missing latest report')
        full = read_json(again, receipt_path('inbox/gpt/' + source.name))
        full_manifest = check_archived(again, full['manifest'], FULL_FORMAT)
        folder = PurePosixPath(full['manifest']['path']).parent
        require(all(PurePosixPath(ref['path']).parent == folder for pair in full_manifest['reports'].values()
                    for ref in pair.values()), 'Full batch spans multiple directories')
        equity_receipt = read_json(again, receipt_path('inbox/gpt/' + equity_source.name))
        equity_manifest = check_archived(again, equity_receipt['manifest'], EQUITY_FORMAT)
        archived_path = equity_manifest['reports']['china_equity']['markdown']['path']
        require(again.read(archived_path) == equity_body.encode(), 'Standalone Markdown changed')
        for refs in pointer['reports'].values():
            for ref in refs.values():
                require(digest(again.read(ref['path'])) == ref['sha256'], 'Latest readback mismatch')

        original = 'inbox/gpt/' + source.name
        revision = 'inbox/gpt/synthetic-v2.md'
        base = again.git('rev-parse', 'HEAD').decode().strip()
        changed = again.commit({original: again.read(original) + b'\n'}, 'Edit archived inbox under the same name')
        posted = again.commit({revision: source.read_bytes() + b'\nRevision.\n'}, 'Submit a new revision')
        require(again.push_submissions(base, posted) == ({original, revision}, set()), 'Incomplete multi-commit push')
        focus, superseded = again.push_submissions(changed, posted)
        require(focus == {revision} and not superseded, 'Wrong submissions for push')
        result = process_inbox(again, submissions=focus)
        require(not result['errors'] and [row['submission'] for row in result['receipts']] == [revision]
                and [row['submission'] for row in result['other_errors']] == [original],
                'A previous rejected edit hid the current archive')
        again.commit({revision: source.read_bytes()}, 'Replace the revision after its push')
        require(again.push_submissions(changed, posted) == (set(), {revision}), 'Wrong receipt for superseded push')
        later = process_inbox(again, submissions=set())
        reconcile_superseded(again, posted, {revision}, later)
        require(not later['errors'] and later['receipts'][0]['archived_before_replacement']
                and later['receipts'][0]['run_id'] == result['receipts'][0]['run_id'],
                'Lost verified receipt for the original push')
    return {'test': 'passed', 'scope': 'disposable_local_git_remote', 'production_reports_written': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', type=Path, help='Check a new submission locally, without publishing')
    version = parser.add_mutually_exclusive_group()
    version.add_argument('--v26', action='store_true', help='Require at least v26 checks')
    version.add_argument('--v29', action='store_true', help='Require the compact score board with --check')
    parser.add_argument('--publish-inbox', action='store_true')
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument('--push-range', nargs=2, metavar=('BEFORE', 'AFTER'),
                       help='Report the submissions added or modified by this push')
    scope.add_argument('--submission', help='Report one inbox file while processing the queue')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if (args.v26 or args.v29) and not args.check:
        parser.error('--v26 or --v29 requires --check')
    if args.push_range or args.submission is not None:
        require(args.publish_inbox and not args.check and not args.self_test, 'Submission scope requires --publish-inbox')
    if args.submission is not None:
        receipt_path(args.submission)
    if args.self_test:
        print(json.dumps(smoke_test()))
        return 0
    if args.check:
        strict = args.v26 or bool(V26_FILE.search(args.check.name))
        board = args.v29 or bool(V29_FILE.search(args.check.name))
        reports = check_submission(args.check.read_bytes(), v26=strict, v29=board)
        print(json.dumps({'valid': True, 'characters': {d: len(t) for d, t in reports.items()}}, ensure_ascii=False))
        return 0
    require(args.publish_inbox, 'Choose --check FILE or --publish-inbox')
    for attempt in range(3):
        try:
            with tempfile.TemporaryDirectory(prefix='radar-publish-') as directory:
                require(Path(directory).resolve().is_relative_to(Path(tempfile.gettempdir()).resolve()),
                        'Unexpected temporary publisher path')
                store = GitStore(directory)
                submissions = {args.submission} if args.submission is not None else None
                superseded = set()
                if args.push_range:
                    submissions, superseded = store.push_submissions(*args.push_range)
                result = process_inbox(store, submissions=submissions)
                if superseded:
                    reconcile_superseded(store, args.push_range[1], superseded, result)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            write_job_summary(result)
            return int(bool(result['errors'] or result.get('superseded')))
        except GitError as exc:
            message = f'Attempt {attempt + 1}/3: {exc}'
            if not exc.retryable or attempt == 2:
                raise GitError(message, retryable=exc.retryable) from None
            print(message + '. Retrying from a fresh checkout.', file=sys.stderr)


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as exc:
        raise SystemExit('Archive failed: ' + str(exc))
