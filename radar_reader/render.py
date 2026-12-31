"""Convert a single local report to reader HTML, with no executable report markup."""
from __future__ import annotations

import base64
import csv
from io import StringIO
from pathlib import Path
import re
from urllib.parse import quote, urljoin, urlsplit

from markdown_it import MarkdownIt
from mdit_py_plugins.footnote import footnote_plugin

from .archive import LEGACY, MAIN, RADARS, TITLE, Report

REPO = "https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/main/"


def markdown(text: str, url: str) -> str:
    md = MarkdownIt("commonmark", {"html": False}).enable(["table", "strikethrough"]).use(footnote_plugin)
    env = {}
    tokens = md.parse(text, env)
    for block in tokens:
        for token in block.children or []:
            # Remote images should not be requested merely by opening a report.
            if token.type == "image":
                token.type = "text"
                token.content = token.content or "图片"
            if token.type != "link_open":
                continue
            href = token.attrGet("href") or ""
            if href.startswith("#"):
                continue
            try:
                resolved = urljoin(url, href)
                valid = urlsplit(resolved).scheme.lower() in ("http", "https")
            except ValueError:
                valid = False
            token.attrSet("href", resolved if valid else "#")
            token.attrSet("target", "_blank")
            token.attrSet("rel", "noopener noreferrer")
    rendered = md.renderer.render(tokens, md.options, env)
    # Recognize only the exact, attribute-free disclosures in the early MAD
    # archive. Their contents have already been escaped by MarkdownIt.
    rendered = re.sub(r"<p>&lt;details&gt;\s*&lt;summary&gt;([^<\n]*)&lt;/summary&gt;</p>",
                      r"<details><summary>\1</summary>", rendered)
    rendered = rendered.replace("<p>&lt;/details&gt;</p>", "</details>")
    return re.sub(r"&lt;br\s*/?&gt;", "<br>", rendered, flags=re.I)


def split_preamble(text: str, tag: str) -> tuple[str, str]:
    """Keep provenance accessible without making long commit IDs the opening paragraph."""
    text = text.strip()
    details = []
    if text.startswith("---\n") and "\n---\n" in text[4:]:
        front, text = text[4:].split("\n---\n", 1)
        details.append(front)
    if tag in RADARS:
        lines = text.strip().splitlines()
        while lines and ("北京时间" in lines[0] or lines[0].startswith("交易日 ")):
            details.append(lines.pop(0))
        text = "\n".join(lines).strip()
    h = TITLE.match(text.lstrip())
    if h:
        details.append(h[1])
        text = text.lstrip()[h.end():].strip()
    if tag in LEGACY:
        intro, divider, chapters = text.partition("\n## ")
        if divider and re.search(r"生成时间|生成时点|实际生成|数据截点|信息截点|信息截止|运行时间|prompt_version", intro):
            details.append(intro.strip())
            text = "## " + chapters
    if tag in MAIN:
        while "\n\n" in text:
            paragraph, rest = text.split("\n\n", 1)
            if len(paragraph) > 650 or not re.match(
                r"^(?:\**(?:北京时间(?:信息)?截点|交易日 |本文保留|本篇保留|研究截点|信息截点)|- run_id)", paragraph
            ):
                break
            details.append(paragraph)
            text = rest.lstrip()
    return "\n\n".join(details), text


def attachment(root: Path, p: Path) -> bytes:
    if p.is_file() and p.resolve().is_relative_to(root):
        return p.read_bytes()
    return b""


def document(root: Path, report: Report) -> dict:
    path = root / report.path
    if not path.resolve().is_relative_to(root):
        raise ValueError("Report is outside the archive")
    raw = path.read_bytes()
    url = REPO + quote(report.path, safe="/")
    text = raw.decode("utf-8-sig").replace("\r\n", "\n")
    details, body = split_preamble(text, report.tag)
    payload = {
        "html": markdown(body, url),
        "details": markdown(details, url) if details else "",
        "url": url,
        "download": base64.b64encode(raw).decode("ascii"),
    }
    if report.tag == "martin_luk":
        chart = root / report.path.replace("/reports/", "/charts/")
        svg = attachment(root, chart.with_suffix(".svg"))
        watch = attachment(root, path.with_suffix(".csv"))
        if svg:
            payload["chart"] = base64.b64encode(svg).decode("ascii")
        if watch:
            payload["csv"] = base64.b64encode(watch).decode("ascii")
            payload["stocks"] = list(csv.DictReader(StringIO(watch.decode("utf-8-sig"))))
    return payload
