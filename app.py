"""Run locally with: streamlit run app.py"""
from pathlib import Path

import streamlit as st

from radar_reader.archive import Archive, GROUP, GROUPS, LEGACY, MAIN, NAMES, files
from radar_reader.render import document

ROOT = Path(__file__).resolve().parent
UI = ROOT / "radar_reader"
st.set_page_config(page_title="跨资产雷达 · 研究档案", page_icon="📖", layout="wide", initial_sidebar_state="collapsed")


@st.cache_data(ttl=3, show_spinner=False)
def inventory():
    return files(ROOT)


@st.cache_resource(max_entries=2, show_spinner=False)
def load(snapshot):
    return Archive(ROOT, snapshot)


@st.cache_data(max_entries=24, show_spinner=False)
def read(report):
    return document(ROOT, report)


def navigate():
    # Only IDs in the archive index can be opened, never client-provided paths.
    state = st.session_state.desk.get("view") or {}
    if isinstance(state, dict):
        st.session_state.requested = str(state.get("id", ""))
        st.session_state.search = str(state.get("q", ""))[:120].strip()


def list_item(r, excerpt=""):
    summary = r.title
    if r.tag in LEGACY or r.tag in ("degen", "relic2") or r.title.startswith("20"):
        summary = r.lead or r.title
    return dict(id=r.id, label=NAMES[r.tag], stamp=r.stamp, title=r.title if excerpt else summary,
                snippet=excerpt, copies=len(archive.versions[r.tag, r.sha]))


st.html("""<style>
[data-testid="stHeader"], [data-testid="stDecoration"], #MainMenu, footer {display:none!important}
[data-testid="stMainBlockContainer"] {max-width:none;padding:0!important}
[data-testid="stMain"] {overflow:hidden}
[data-testid="stVerticalBlock"] {gap:0!important}
</style>""")
archive = load(inventory())
if not archive.unique:
    st.warning("没有找到已归档的 Markdown 报告。请检查 reports 和 standalone 目录。")
    st.stop()

requested = st.session_state.get("requested", st.query_params.get("report", ""))
current = archive.by_id.get(requested, archive.latest.get("global", archive.unique[0]))
query = st.session_state.get("search", "")
if requested and st.query_params.get("report") != current.id:
    st.query_params["report"] = current.id

group = GROUP[current.tag]
libraries = []
for name, channels in GROUPS.items():
    latest = {tag: archive.latest[tag].id for tag in channels if tag in archive.latest}
    if latest:
        libraries.append(dict(name=name, latest=latest))

channels = []
for tag, label in GROUPS[group].items():
    if tag not in archive.latest:
        continue
    sibling = archive.counterpart(current, tag)
    target = current if current.tag == tag else (sibling or archive.latest[tag])
    channels.append(dict(id=target.id, label=label, active=current.tag == tag,
                         fallback=not sibling and (tag in MAIN or tag in LEGACY)))

series = archive.series[current.tag]
copies = archive.versions[current.tag, current.sha]
items = [list_item(current if r.sha == current.sha else r) for r in series]
older, newer = archive.previous_next(current)
try:
    article = read(current)
except (OSError, UnicodeError, ValueError):
    inventory.clear()
    st.error("归档文件正在更新或不可读取，请刷新后重试。")
    st.stop()

reader = st.components.v2.component(
    "radar_reader",
    html=(UI / "reader.html").read_text(encoding="utf-8"),
    css=(UI / "reader.css").read_text(encoding="utf-8"),
    js=(UI / "reader.js").read_text(encoding="utf-8"),
)
reader(
    key="desk", on_view_change=navigate,
    data=dict(
        group=group, libraries=libraries, channels=channels, total=len(archive.unique),
        items=items, older=older, newer=newer, latest=archive.latest[current.tag].id,
        current=dict(id=current.id, tag=current.tag, stamp=current.stamp, title=current.title,
                     label=NAMES[current.tag], cutoff=current.cutoff, trade=current.trade_day,
                     versions=[dict(id=r.id, stamp=r.stamp) for r in copies]),
        article=article, query=query, results=[list_item(r, s) for r, s in archive.search(query)] if query else [],
        first_visit=not requested, skipped=len(archive.warnings),
    ),
)
