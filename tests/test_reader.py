"""Read-only archive and Markdown reader regression tests."""
from base64 import b64decode
from importlib.util import find_spec
import json
from pathlib import Path
import tempfile
import unittest

from radar_reader.archive import Archive, files

B1 = "20261204T084600+0800_aaaa"
B2 = "20261204T163100+0800_bbbb"
B3 = "20261204T174100+0800_cccc"
BODY = "# 全球跨资产 Radar｜市场观察\n\n北京时间信息截点 2026-12-04 08:27\n\n## 1. 结论\n\n关注沪铜与 AVAH。\n"


class ReaderTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def write(self, name, data):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")
        return p

    def build(self):
        return Archive(self.root, files(self.root))

    def test_group_by_archive_folder_and_preserve_duplicate_batch_links(self):
        for batch, text in [(B1, BODY), (B2, BODY), (B3, BODY+"修订")]:
            self.write(f"reports/2026/12/04/{batch}/global.md", text)
        self.write(f"reports/2026/12/04/{B1}/china_equity.md",
                   "# A 股收盘 Radar｜风格\n\n交易日 2026-12-03｜北京时间信息截点 2026-12-04 08:27\n\n## 判断\n\n摘录")
        self.write("latest/run.json", {"report_runs": {"global": B2, "china_equity": "separate-id"}})
        data = self.build()
        self.assertEqual(len(data.by_id), 4)
        self.assertEqual(len(data.unique), 3)
        self.assertEqual(data.latest["global"].batch, B2)
        new, old = data.series["global"]
        self.assertEqual(data.previous_next(new), (old.id, ""))
        self.assertEqual(data.previous_next(old), ("", new.id))
        self.assertIsNone(data.counterpart(old, "china_equity"))
        first = data.versions[old.tag, old.sha][1]
        self.assertEqual(data.previous_next(first), data.previous_next(old))
        equity = data.counterpart(first, "china_equity")
        self.assertEqual(equity.trade_day, "2026-12-03")
        self.assertEqual(equity.cutoff, "2026-12-04 08:27")
        self.assertEqual(len(data.search("沪铜")), 2)
        self.assertEqual(len(data.search("avah")), 2)
        self.assertFalse(data.search(".*"))

    def test_legacy_recovery_and_isolation_of_non_archive_paths(self):
        self.write("reports/2026/11/2026-11-11_morning.md", BODY)
        self.write("reports/2026/11/2026-11-11_evening.md", BODY + "晚报")
        for f in ["latest/global.md", "inbox/gpt/radar-x.md", "experiments/relic/by-date/test.md",
                  "reports/README.md", "reports/2026/11/11/INDEX.md", "standalone/mad/inbox/test.md"]:
            self.write(f, "不应收录")
        data = self.build()
        self.assertEqual(len(data.unique), 2)
        self.assertEqual(data.counterpart(data.latest["morning"], "evening"), data.latest["evening"])
        self.assertEqual(data.search("不应收录"), [])

    def test_standalone_cutoff_over_upload_and_snapshot_invalidation(self):
        stem = "history/2026/12/20261230-1145-abc"
        self.write("standalone/mad/index.json", [{"stem":stem,"cutoff_bjt":"2026-12-30T11:45:00+08:00",
                                                "submitted_at_utc":"2026-12-31T08:45:00Z"}])
        path = self.write(f"standalone/mad/{stem}.md","MAD｜北京时间 2026-12-30 11:45\n\n# 午间报告\n\n### 观察\n\n正文")
        snapshot = files(self.root)
        r = self.build().latest["mad"]
        self.assertEqual((r.cutoff, r.title), ("2026-12-30 11:45", "午间报告"))
        path.write_text("修订", encoding="utf-8")
        self.assertNotEqual(snapshot, files(self.root))

    def test_missing_cutoff_not_filled_with_archive_time(self):
        self.write(f"reports/2026/12/04/{B1}/free.md", "# Free Report｜其他\n\n正文")
        self.assertFalse(self.build().latest["free"].cutoff)

    @unittest.skipUnless(find_spec("markdown_it") and find_spec("mdit_py_plugins"), "optional reader dependencies")
    def test_full_document_safe_links_tables_and_martin_attachments(self):
        from radar_reader.render import document
        md = BODY + '\n[参考](https://example.org)\n\n| A | B |\n|---|---|\n|1|2|\n\n<script>alert(1)</script>\n'
        self.write(f"reports/2026/12/04/{B1}/global.md", md)
        stem = "standalone/martin_luk/reports/2026/12/20261230-1145-abc"
        self.write(stem+".md", "Martin Luk 选股｜北京时间 2026-12-30 11:45\n\n# 清单\n\n## 选股\n\n观察")
        self.write(stem+".csv", "wind_code,基线简称\n000001.SZ,示例\n")
        self.write(stem.replace("/reports/", "/charts/")+".svg", '<svg></svg>')
        data = self.build()
        result = document(self.root, data.latest["global"])
        self.assertEqual(b64decode(result["download"]).decode(), md)
        self.assertNotIn("<script>", result["html"])
        self.assertIn("<table>", result["html"])
        self.assertIn('rel="noopener noreferrer"', result["html"])
        martin = document(self.root, data.latest["martin_luk"])
        self.assertEqual(martin["stocks"][0]["wind_code"], "000001.SZ")
        self.assertEqual(b64decode(martin["chart"]), b"<svg></svg>")
