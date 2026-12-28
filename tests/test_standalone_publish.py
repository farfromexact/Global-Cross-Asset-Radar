"""Exercise standalone publication against a local bare remote, never the live archive."""
from contextlib import redirect_stdout, redirect_stderr
from datetime import date, timedelta
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import gpt_publish as gpt
import standalone_publish as pub
import martin_luk as luk


WATCH = 'wind_code,基线简称,形态,突破日\n'


def screening(rows='', day='2025-01-01', stamp='2025-01-01 12:00'):
    return (f"Martin Luk 选股｜北京时间 {stamp}\n交易日 {day}｜股票仓 {'a' * 40}\n\n"
            f"研究定稿。\n\n```csv\n{WATCH}{rows}```\n").encode()


def chart_data(info, stocks):
    end = date.fromisoformat(info['trade_date'])
    days = [(end - timedelta(days=i)).isoformat() for i in reversed(range(100))]
    bar = dict(open=10, close=11, high=12, low=9, volume=100, amt=1080, adjfactor=1)
    return days, {s['wind_code']: [bar] * 100 for s in stocks}


def inbox(prompt, key='20250101-1200-abc12345'):
    return f'standalone/{prompt}/inbox/{key}.md'


def report(prompt, date='2025-01-01 12:00', body='离线样本。\n'):
    return f'{pub.TITLES[prompt]}｜北京时间 {date}\n\n{body}'.encode()


def read(store, name):
    return json.loads(store.read(name))


def git(*args):
    # Pass the environment explicitly, as GitStore does. On Windows restoring a
    # mocked environment can otherwise drop empty Git configuration values.
    subprocess.run(['git', *map(str, args)], check=True, capture_output=True, env=dict(os.environ))


class StandaloneTests(unittest.TestCase):
    def test_only_one_correctly_routed_report(self):
        self.assertEqual(set(pub.TITLES), {'relic1', 'relic1a', 'relic2', 'mad', 'degen', 'martin_luk'})
        workflow = (ROOT / '.github/workflows/archive-standalone.yml').read_text(encoding='utf-8')
        self.assertNotIn('inbox/gpt/', workflow)
        for prompt in pub.TITLES:
            self.assertIn(inbox(prompt, '*'), workflow)
            self.assertEqual(pub.identify(inbox(prompt, 'demo')), (prompt, 'demo'))
            data = report(prompt)
            self.assertEqual(pub.parse(prompt, data)[0].encode(), data)
            with self.assertRaises(ValueError):
                gpt.parse_submission(data)
            with self.assertRaises(ValueError):
                gpt.receipt_path(inbox(prompt))
        for path in ['inbox/gpt/radar-1.md', inbox('global'), inbox('../mad'), inbox('mad', '../id'),
                     inbox('mad', 'sub/file'), inbox('degen', 'x y'), inbox('relic'), inbox('relic1', 'A' * 100)]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                pub.identify(path)
        for raw in [b'', b'\xff', report('relic1a'), report('relic2'), report('relic1', body='  '),
                    report('relic1', '2025-02-29 12:00'), report('relic1', body='<!-- radar:global -->'),
                    report('relic1') + report('degen'), report('relic1') + b'\0']:
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                pub.parse('relic1', raw)
        with self.assertRaises(ValueError):
            pub.parse('relic1a', report('relic1'))

    def test_retries_reclone_on_git_conflict_only(self):
        ok = {'receipts': [], 'errors': [], 'other_errors': []}
        with patch.object(sys, 'argv', ['archive', '--publish']), patch.object(pub, 'GitStore') as clone, \
                patch.object(os, 'environ', {}), redirect_stdout(StringIO()), redirect_stderr(StringIO()), \
                patch.object(pub, 'process_inbox', side_effect=[gpt.GitError('conflict'), ok]):
            self.assertEqual(pub.main(), 0)
            self.assertEqual(clone.call_count, 2)
            self.assertNotEqual(*[call.args[0] for call in clone.call_args_list])

    def test_screening_contract_and_adjusted_chart(self):
        pick = '600000.SH,样本&A,A,2024-12-31\n'
        for raw in (screening('x/y,z,B,\n'), screening(pick * 2), screening('600000.SH,=1+1,B,\n'),
                    screening('600000.SH,样本,A,\n'), screening('600000.SH,样本,A,2025-01-01\n'),
                    screening(day='2025-01-02'), screening().replace(b'a'*40, b'main'), report('martin_luk')):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                luk.parse(*pub.parse('martin_luk', raw))
        info, stocks, _ = luk.parse(*pub.parse('martin_luk', screening(pick+'000001.SZ,股票,B,\n')))
        days, series = chart_data(info, stocks)
        values = series['600000.SH']
        values[-2] = dict(values[-1], adjfactor=.5, open=20, close=22, high=24, low=18, amt=2160)
        bars, levels = luk.prices(days, values, stocks[0])
        self.assertEqual(levels['前高'], 12)
        self.assertAlmostEqual(bars[-1][50], 11)
        self.assertAlmostEqual(bars[-1]['AVWAP'], 10.8)
        with patch.object(luk, 'snapshot', return_value=(days, series)):
            chart = luk.render(info, stocks)
        ElementTree.fromstring(chart)
        for word in ('样本&amp;A', '箱顶', 'EMA9', 'EMA21', 'EMA50', 'AVWAP  10.80'):
            self.assertIn(word, chart.decode())

    @unittest.skipUnless(os.environ.get('CHECK_PINNED_EQUITY') == '1', 'Manual read-only price check')
    def test_public_snapshot_chart(self):
        raw = screening('300229.SZ,拓尔思,A,2026-12-21\n', '2026-12-25', '2026-12-25 16:30')
        raw = raw.replace(b'a'*40, b'829da495c419dbd1eb55c688723b79f736f6e917')
        info, stocks, _ = luk.parse(*pub.parse('martin_luk', raw))
        chart = luk.render(info, stocks)
        ElementTree.fromstring(chart)
        for word in ('收盘  13.40', '前高 13.38', 'EMA9  13.31', 'AVWAP  13.80'):
            self.assertIn(word, chart.decode())

    def test_screening_publication(self):
        root = 'standalone/martin_luk'
        path = inbox('martin_luk', 'first')
        raw = screening('600000.SH,样本,A,2024-12-31\n')
        with tempfile.TemporaryDirectory() as tmp:
            remote = Path(tmp) / 'bare'
            git('init', '-q', '--bare', '-b', 'main', remote)
            seed = Path(tmp) / 'seed'
            git('init', '-q', '-b', 'main', seed)
            git('-C', seed, '-c', 'user.name=Test', '-c', 'user.email=test@example.invalid',
                'commit', '--allow-empty', '-qm', 'Seed')
            git('-C', seed, 'push', '-q', remote, 'main')
            store = gpt.GitStore(Path(tmp) / 'archive', str(remote))
            before = store.git('rev-parse', 'HEAD').decode().strip()
            first = store.commit({path: raw}, 'Submit')
            with patch.object(luk, 'snapshot', side_effect=chart_data):
                result = pub.process_inbox(store, (before, first))
            self.assertFalse(result['errors'])
            receipt = result['receipts'][0]
            self.assertEqual(receipt['source']['commit'], first)
            self.assertEqual(receipt['candidate_count'], 1)
            for name, field in [('report.md', 'markdown'), ('report.json', 'json'),
                                ('watchlist.csv', 'watchlist'), ('chart.svg', 'chart')]:
                historical = receipt[field + '_url'].removeprefix(pub.WEB)
                self.assertTrue(historical.startswith(root + ('/charts/' if field == 'chart' else '/reports/')))
                self.assertEqual(store.read(historical), store.read(root + '/latest/' + name))
            self.assertIn('600000.SH', store.read(root + '/latest/watchlist.csv').decode())
            with patch.object(luk, 'snapshot', side_effect=AssertionError('Unexpected data access')):
                self.assertEqual(pub.process_inbox(store)['receipts'], [receipt])
                self.assertEqual(pub.process_inbox(store)['errors'], [])
                later = store.commit({inbox('martin_luk', 'empty'): screening(stamp='2025-01-01 13:00'),
                                      inbox('martin_luk', 'duplicate'): raw}, 'New empty report')
                self.assertFalse(pub.process_inbox(store, (first, later))['errors'])
                older = store.commit({inbox('martin_luk', 'older'): screening(stamp='2025-01-01 11:00')}, 'Backfill')
                self.assertFalse(pub.process_inbox(store, (later, older))['errors'])
            self.assertEqual(len(read(store, root + '/index.json')), 3)
            self.assertEqual(store.read(root + '/latest/watchlist.csv').decode('utf-8-sig'), WATCH)
            self.assertNotIn(b'600000.SH', store.read(root + '/latest/chart.svg'))
            self.assertEqual(read(store, root + '/latest/report.json')['candidate_count'], 0)
            last = store.read(root + '/latest/README.md')
            bad = store.commit({inbox('martin_luk', 'bad'): screening('600001.SH,数据缺失,B,\n',
                                stamp='2025-01-01 15:00')}, 'Unavailable inputs')
            with patch.object(luk, 'snapshot', side_effect=ValueError('Unavailable')):
                self.assertTrue(pub.process_inbox(store, (older, bad))['errors'])
            self.assertEqual(read(store, root + '/receipts/bad.json')['status'], 'failed')
            self.assertEqual(store.read(root + '/latest/README.md'), last)
            store.commit({receipt['chart_url'].removeprefix(pub.WEB): b'broken'}, 'Damaged chart')
            with self.assertRaisesRegex(ValueError, 'disagree'):
                pub.publish(store, path)
            self.assertEqual(store.git('diff', '--name-only', before, 'HEAD', '--', '.',
                                       ':(exclude)standalone/martin_luk/**'), b'')

    def test_round_trip_with_four_report_archive(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            remote = root / 'remote.git'
            git('init', '-q', '--bare', '-b', 'main', remote)
            seed = root / 'seed'
            git('init', '-q', '-b', 'main', seed)
            standard = seed / 'inbox/gpt/four.md'
            standard.parent.mkdir(parents=True)
            board = '## 统一机会榜\n空榜，因缺报价。待取得双边报价再评估。\n## 最终行动\n等待报价。\n'
            standard.write_bytes(''.join(f'<!-- radar:{d} -->\n{body}' for d, body in
                                         zip(gpt.ALL_DOMAINS, (board, board, '离线样本。\n', '收盘观察。\n'))).encode())
            git('-C', seed, 'add', '.')
            git('-C', seed, '-c', 'user.name=Test', '-c', 'user.email=test@example.invalid',
                'commit', '-qm', 'Seed standard submission')
            git('-C', seed, 'push', '-q', remote, 'main')
            store = gpt.GitStore(root / 'publisher', str(remote))
            original = gpt.process_inbox(store)
            self.assertFalse(original['errors'])
            self.assertEqual(set(original['receipts'][0]['reports']), set(gpt.ALL_DOMAINS))
            before = store.git('rev-parse', 'HEAD').decode().strip()

            # A queued job may be replaced by another push. Both batches must be drained.
            group = {inbox(p): report(p) for p in ('relic1', 'relic1a', 'relic2')}
            first = store.commit({**group, inbox('martin_luk'): screening()}, 'Submit RELIC variants and empty screen')
            second = store.commit({inbox(p): report(p) for p in ('mad', 'degen')}, 'Submit two more')
            result = pub.process_inbox(store, (first, second))
            self.assertFalse(result['errors'] or result['other_errors'])
            self.assertEqual({r['prompt'] for r in result['receipts']}, {'mad', 'degen'})
            for prompt in pub.TITLES:
                base = f'standalone/{prompt}'
                rows = read(store, base + '/index.json')
                self.assertEqual(len(rows), 1)
                row = rows[0]
                receipt = read(store, f"{base}/receipts/{row['id']}.json")
                self.assertEqual(receipt['status'], 'archived')
                self.assertEqual(receipt['source']['path'], inbox(prompt))
                self.assertIn(row['stem'], store.read(base + '/README.md').decode())
                if prompt == 'martin_luk':
                    self.assertEqual(store.read(base + '/latest/report.md'), screening())
                    continue
                for ext, kind, hash_key in [('md', 'markdown_url', 'submission_sha256'),
                                            ('json', 'json_url', 'json_sha256')]:
                    name = f"{base}/{row['stem']}.{ext}"
                    self.assertEqual(receipt[kind], pub.WEB + name)
                    self.assertEqual(store.read(name), store.read(f'{base}/latest.{ext}'))
                    self.assertEqual(gpt.digest(store.read(name)), receipt[hash_key])
                self.assertEqual(store.read(base + '/latest.md'), report(prompt))
                self.assertEqual(read(store, base + '/latest.json')['markdown'].encode(), report(prompt))
            saved = store.git('rev-parse', 'HEAD')
            self.assertEqual(len(pub.process_inbox(store)['receipts']), len(pub.TITLES))
            self.assertEqual(store.git('rev-parse', 'HEAD'), saved)

            # Replays, an older cutoff and one bad channel cannot replace another latest.
            later = report('mad', '2025-01-02 10:00', '新一期，个人记录照录。\r\n')
            bad = inbox('relic1', 'wrong')
            third = store.commit({inbox('mad', 'later'): later, bad: report('relic1a')}, 'One bad submission')
            mixed = pub.process_inbox(store, (second, third))
            self.assertEqual([r['submission'] for r in mixed['errors']], [bad])
            self.assertEqual([r['prompt'] for r in mixed['receipts']], ['mad'])
            fourth = store.commit({inbox('mad', 'alias'): later, inbox('mad', 'backfill'): report('mad', '2024-12-20 10:00')},
                                  'Resubmit and backfill')
            resubmitted = pub.process_inbox(store, (third, fourth))
            self.assertFalse(resubmitted['errors'])
            self.assertEqual([r['submission'] for r in resubmitted['other_errors']], [bad])
            self.assertEqual(len(read(store, 'standalone/mad/index.json')), 3)
            self.assertEqual(store.read('standalone/mad/latest.md'), later)
            self.assertEqual(store.read('standalone/degen/latest.md'), report('degen'))
            self.assertEqual(read(store, 'standalone/mad/receipts/alias.json')['run_id'],
                             read(store, 'standalone/mad/receipts/later.json')['run_id'])

            # A same-name edit retains the original receipt and leaves published files alone.
            name = 'standalone/mad/receipts/later.json'
            accepted = read(store, name)
            changed = store.commit({inbox('mad', 'later'): report('relic1a')}, 'Invalid replacement')
            rejected = pub.process_inbox(store, (fourth, changed))
            self.assertIn('new filename', rejected['errors'][0]['error'])
            self.assertEqual(read(store, name)['archived_receipt'], accepted)
            self.assertEqual(store.read('standalone/mad/latest.md'), later)
            restored = store.commit({inbox('mad', 'later'): later}, 'Restore original')
            self.assertFalse(pub.process_inbox(store, (changed, restored))['errors'])
            self.assertEqual(read(store, name), accepted)
            self.assertTrue(pub.process_inbox(store, (fourth, changed))['errors'])

            # Fresh readback includes every commit, with the old publisher still idempotent.
            again = gpt.GitStore(root / 'readback', str(remote))
            self.assertEqual(gpt.process_inbox(again), original)
            self.assertEqual(again.git('diff', '--name-only', before, 'HEAD', '--', '.', ':(exclude)standalone/**'), b'')
            self.assertEqual(again.read('standalone/mad/latest.md'), later)
            self.assertEqual(read(again, name), accepted)
            for prompt in ('relic1', 'relic1a', 'relic2'):
                self.assertEqual(again.read(f'standalone/{prompt}/latest.md'), report(prompt))

            # A damaged history file must not be silently replaced on audit.
            damaged = accepted['markdown_url'].removeprefix(pub.WEB)
            again.commit({damaged: b'damaged'}, 'Simulate a damaged history file')
            failures = pub.process_inbox(again)['errors']
            self.assertTrue(any(row['submission'] == inbox('mad', 'later') for row in failures))
            self.assertEqual(again.read(damaged), b'damaged')
            self.assertEqual(read(again, name)['archived_receipt'], accepted)
            self.assertEqual(again.read('standalone/mad/latest.md'), later)


if __name__ == '__main__':
    unittest.main()
