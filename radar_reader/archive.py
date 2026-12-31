"""Read the published archives without rewriting files or trusting paths from the UI."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re

BEIJING = timezone(timedelta(hours=8))
MAIN = {"global": "全球", "commodities": "商品", "free": "Free Report", "china_equity": "A 股"}
RADARS = {"relic1": "RELIC1", "relic1a": "RELIC1A", "relic2": "RELIC2",
          "mad": "MAD", "degen": "DEGEN", "martin_luk": "Martin Luk"}
LEGACY = {"morning": "全球晨报", "evening": "全球晚报",
          "commodities_morning": "商品晨报", "commodities_evening": "商品晚报"}
GROUPS = {"主报告": MAIN, "独立雷达": RADARS, "历史晨晚报": LEGACY}
NAMES = MAIN | RADARS | LEGACY
GROUP = {k: g for g, names in GROUPS.items() for k in names}
BATCH = re.compile(r"^(\d{8}T\d{6})\+0800_[a-zA-Z0-9_-]+$")
OLD = re.compile(r"^(\d{4}-\d\d-\d\d)_(\w+)$")
TITLE = re.compile(r"^#\s+(.+)$", re.MULTILINE)
DATE = r"(20\d{2})\s*[-年/.]\s*(\d{1,2})\s*[-月/.]\s*(\d{1,2})\s*日?"
CLOCK = re.compile(DATE + r"[\sT]*(\d{1,2})[:：](\d\d)")
TRADE = re.compile(r"(?:交易日|行情日)\s*[为至是：: ]*\s*" + DATE)
MD_LINK = re.compile(r"!?\[([^\]]*)\]\((?:[^()\n]|\([^()\n]*\))*\)")


def json_file(path: Path, fallback):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return fallback


def files(root: Path) -> tuple:
    """Only final Markdown and the small indexes that affect the reader."""
    paths = [root / "latest/run.json", root / "manifests/runs.json", root / "manifests/reports.json"]
    for pattern in ("reports/????/??/*.md", "reports/????/??/??/*/*.md",
                    "standalone/*/index.json", "standalone/*/history/????/??/*.md",
                    "standalone/martin_luk/reports/????/??/*.md"):
        paths.extend(root.glob(pattern))
    snapshot = []
    for p in sorted(paths):
        try:
            if not p.resolve().is_relative_to(root):
                continue
            s = p.stat()
            snapshot.append((p.relative_to(root).as_posix(), s.st_mtime_ns, s.st_size))
        except OSError:  # A pull can replace a file between glob and stat.
            continue
    return tuple(snapshot)


def plain(md: str) -> str:
    md = MD_LINK.sub(r"\1", md)
    return " ".join(re.sub(r"[\x60*#|]|<br\s*/?>", " ", md, flags=re.I).split())


def cutoff(text: str) -> str:
    # Prefer explicit research timestamps. A Git submission is not a cutoff.
    for line in text[:1200].splitlines()[:18]:
        line = line.replace("*", "").replace("\x60", "")
        marker = re.search(r"截点|截止|截至时间|信息时点|as.of", line, re.I)
        if not marker:
            continue
        m = CLOCK.search(line, marker.end())
        if not m and ("北京" in line or "BJT" in line):
            m = CLOCK.search(line[:marker.start()])
        if not m or ("UTC" in line[:m.start()] and "北京" not in line[:m.start()]):
            continue
        try:
            return datetime(*map(int, m.groups())).strftime("%Y-%m-%d %H:%M")
        except ValueError:
            continue
    return ""


def title_for(tag: str, text: str, day: str) -> str:
    h1 = TITLE.search(text[:1800])
    title = plain(h1[1]) if h1 else ""
    if tag in LEGACY:
        return f"{NAMES[tag]} · {day}"
    if tag in MAIN:
        title = re.sub(r"^.{0,32}?(?:Radar|雷达|Free Report)\s*[｜|:：—·-]+\s*", "", title, flags=re.I)
    if not title:
        h = re.search(r"^#{2,3} +(.+)$", text, re.M)
        title = plain(h[1]) if h else NAMES[tag]
        if tag == "relic2":
            title = "全球机会排行榜"
        if tag == "degen":
            title = "九宫格与机会排行榜"
    return title


def short_lead(text: str, tag: str) -> str:
    """Use the first conclusion, not a timestamp or a commit, for generic titles."""
    if tag in ("relic1", "relic1a", "relic2"):
        first = re.search(r"^\|\s*1\s*\|([^|\n]+)", text, re.M)
        if first:
            return "首位 · " + plain(first[1])[:72]
    if tag == "degen":
        first = re.search(r"^\|\s*①[^\n]+", text, re.M)
        if first:
            return plain(first[0])[:80]
    section = re.search(r"^#{2,3} [^\n]*(?:一句话|结论|市场判断|执行摘要|Executive Summary|决策摘要)[^\n]*$", text, re.M | re.I)
    if section:
        text = text[section.end():]
    for line in text.splitlines()[:60]:
        if line.startswith(("#", "!", "---", ">")) or re.search(
            "截点|生成时间|信息截止|数据截至|^交易日|^北京时间|^版本|^本文保留|^run_id|^报告日期", line
        ):
            continue
        if line.startswith("|") and not re.match(r"\|\s*1\s*\|", line):
            continue
        s = plain(line).strip(" -")
        if re.search(r"[a-f0-9]{24}|commit|北京时间|prompt|\.json|^时段|^中国市场会话|^版别|^数据版本", s, re.I):
            continue
        if len(s) >= 12 and not re.match(r"[a-z_]+:", s):
            return s[:88]
    return ""


@dataclass(frozen=True)
class Report:
    id: str
    tag: str
    path: str
    batch: str
    stamp: str
    title: str
    lead: str
    sha: str
    cutoff: str
    trade_day: str
    submitted: str

    @property
    def month(self):
        return self.stamp[:7]

    @property
    def day(self):
        return self.stamp[:10]


def _sources(root, snapshot):
    # runs.json is also used for the first, structured batches. Some older
    # articles exist on disk but were never added to the top-level manifests.
    runs = json_file(root / "manifests/runs.json", {}).get("runs", [])
    times = {}
    for r in runs:
        value = r.get("information_cutoff_utc")
        if value:
            try:
                dt = datetime.fromisoformat(value).astimezone(BEIJING)
                times[r["run_id"]] = dt.strftime("%Y-%m-%d %H:%M")
            except (ValueError, KeyError):
                pass
    old = {r["markdown_path"]: r for r in json_file(root / "manifests/reports.json", {}).get("reports", [])
           if r.get("markdown_path")}
    indexes = {}
    for rel, *_ in snapshot:
        p = Path(rel)
        if p.name == "index.json" and p.parts[1] in RADARS:
            for row in json_file(root / p, []):
                if row.get("stem"):
                    indexes[f"{p.parent}/{row['stem']}.md"] = row

    for rel, *_ in snapshot:
        p = Path(rel)
        if p.suffix != ".md":
            continue
        try:
            if p.parts[0] == "standalone" and p.parts[1] in RADARS:
                info = indexes.get(rel, {})
                if info.get("cutoff_bjt"):
                    dt = datetime.fromisoformat(info["cutoff_bjt"]).astimezone(BEIJING)
                else:
                    dt = datetime.strptime(p.stem[:13], "%Y%m%d-%H%M")
                stamp = dt.strftime("%Y-%m-%d %H:%M")
                yield rel, p.parts[1], p.stem, stamp, stamp, info
            elif len(p.parts) == 6 and p.stem in MAIN and (match := BATCH.match(p.parent.name)):
                # Older single A-share submissions can share a directory with
                # a different run_id. The directory identifies the reading set.
                batch = p.parent.name
                dt = datetime.strptime(match[1], "%Y%m%dT%H%M%S")
                yield rel, p.stem, batch, dt.strftime("%Y-%m-%d %H:%M:%S"), times.get(batch, ""), {}
            elif len(p.parts) == 4 and (match := OLD.match(p.stem)) and match[2] in LEGACY:
                info = old.get(rel, {})
                day = match[1]
                datetime.fromisoformat(day)
                yield rel, match[2], day, day, "", info
        except (ValueError, TypeError):
            continue


class Archive:
    """An immutable index shared by sessions. State such as a query stays per reader."""
    def __init__(self, root: Path, snapshot: tuple):
        found = []
        self.search_text = {}
        self.warnings = []
        for rel, tag, batch, stamp, known_cutoff, info in _sources(root, snapshot):
            try:
                raw = (root / rel).read_bytes()
                text = raw.decode("utf-8-sig").strip()
                if not text:
                    raise ValueError("empty")
            except (OSError, ValueError):
                self.warnings.append(rel)
                continue
            digest = hashlib.sha256(raw).hexdigest()
            item_id = tag + "-" + hashlib.sha256(rel.encode()).hexdigest()[:16]
            title = title_for(tag, text, stamp[:10])
            trade = info.get("trade_date", "")
            if not trade and tag in ("china_equity", "martin_luk") and (m := TRADE.search(text[:400].replace("*", ""))):
                trade = f"{m[1]}-{int(m[2]):02}-{int(m[3]):02}"
            found.append(Report(item_id, tag, rel, batch, stamp, title, short_lead(text, tag), digest,
                                known_cutoff or cutoff(text), trade, info.get("submitted_at_utc", "")))
            if digest not in self.search_text:
                self.search_text[digest] = plain(text)
        found.sort(key=lambda r: (r.stamp, r.submitted, r.batch), reverse=True)
        self.by_id = {r.id: r for r in found}
        self.batches = {(r.tag, r.batch): r for r in found}
        self.series = defaultdict(list)
        self.versions = defaultdict(list)
        self.unique = []
        for r in found:
            copies = self.versions[r.tag, r.sha]
            if not copies:
                self.unique.append(r)
                self.series[r.tag].append(r)
            copies.append(r)
        self.lower = {sha: s.lower() for sha, s in self.search_text.items()}
        self.latest = {k: items[0] for k, items in self.series.items()}
        pointers = json_file(root / "latest/run.json", {})
        for tag, batch in pointers.get("report_runs", {}).items():
            if item := self.batches.get((tag, batch)):
                self.latest[tag] = item
            elif tag in MAIN:
                expected = pointers.get("reports", {}).get(tag, {}).get("markdown", {}).get("sha256")
                if item := next((r for r in found if r.tag == tag and r.sha == expected), None):
                    self.latest[tag] = item

    def counterpart(self, current: Report, tag: str) -> Report | None:
        if tag in RADARS:
            return None
        return self.batches.get((tag, current.batch))

    def previous_next(self, current: Report):
        series = self.series[current.tag]
        i = series.index(self.versions[current.tag, current.sha][0])
        return (series[i+1].id if i+1 < len(series) else "",
                series[i-1].id if i else "")

    def search(self, query: str):
        """Literal case-insensitive search on the visible prose, newest titles first."""
        needle = query.lower()
        by_title, by_text = [], []
        for r in self.unique:
            at = self.lower[r.sha].find(needle)
            title_hit = needle in r.title.lower()
            if at < 0 and not title_hit:
                continue
            start = max(0, at - 24)
            excerpt = self.search_text[r.sha][start:start + len(query) + 50]
            (by_title if title_hit else by_text).append((r, ("…" if start else "") + excerpt))
        return by_title + by_text
