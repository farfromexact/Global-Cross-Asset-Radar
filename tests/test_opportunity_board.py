"""Offline regression for v29 score sheets. No data, account or network access."""
from pathlib import Path
from types import SimpleNamespace
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import gpt_publish as gp


INTRO = '# 跨市场样例\n研究 v29，收件规则 v29\n'
HEADER = ('| 方向 | 总分 | 逻辑25 | 赔率25 | 催化20 | 价与波15 | 技术15 | 预期持有 | 阶段 | 工具 | 亏损封顶 |\n'
          '|---|---|---|---|---|---|---|---|---|---|---|\n')
ROW = '| X1 反弹失败 | 现53/条68 | 20/20 | 5/17 | 13/13 | 8/9 | 7/9 | 2日 | 待触发 | Q1 空1 | 否 |\n'
TAG = '【X1｜触发反弹后跌破110；撤销先触及115】'
NOTE = '- X1｜Q1=100点×200@2025-01-02 15:00收盘｜非商品/中｜条件价=109点｜' + TAG
SECOND = '| C1 近月走强 | 条66 | 20 | 15 | 13 | 10 | 8 | 2日 | 待触发 | M1 多1；M2 空1 | 否 |\n'
DETAIL = ('- C1｜M1=700元/吨×5@2025-01-02 15:00收盘；M2=665元/吨×5@2025-01-02 15:00收盘'
          '｜商品2层/中｜条件价=30元/吨｜【C1｜触发月差回至30；撤销跌破25】')
WATCH = '| Z1 外盘重开 | 未评 | 18 | — | 13 | — | — | 3日 | 受限 | W1 多1 | 待核 |\n'
MISSING = '- Z1｜缺价｜非商品/低｜未评分（缺重开报价）｜【Z1｜触发重开后复核两腿；撤销事件落地】'
EMPTY = INTRO + '## 统一机会榜\n本期空榜。缺可比报价，待复核双边报价。\n## 最终行动\nA. 继续空仓。'


def report(rows=ROW, notes=NOTE, tag=TAG, action='继续空仓，关注【X1】。'):
    return (INTRO + '## 1. 结论\n' + tag + '\n## 4. 统一机会榜\n' + HEADER + rows +
            '\n' + notes + '\n\n## 10. 最终行动\nA. ' + action + '\n')


def bundle(global_body, commodities=EMPTY):
    return ('<!-- radar:global -->\n' + global_body + '\n<!-- radar:commodities -->\n' +
            commodities + '\n<!-- radar:free -->\n独立发现。\n<!-- radar:china_equity -->\n市场观察。\n').encode()


def alternative():
    return report(SECOND, DETAIL, DETAIL[DETAIL.index('【'):], '继续空仓，关注【C1】。')


class BoardTests(unittest.TestCase):
    def test_one_two_five_and_empty(self):
        for count in (0, 1, 2, 5, 6):
            records = [(ROW.replace('X1', 'X'+str(i)).replace('Q1', 'Q'+str(i)),
                        NOTE.replace('X1', 'X'+str(i)).replace('Q1', 'Q'+str(i)))
                       for i in range(1, count + 1)]
            body = report(''.join(r for r, n in records), '\n'.join(n for r, n in records)) if count else EMPTY
            if count > 5:
                with self.assertRaisesRegex(ValueError, '最多列五'):
                    gp.check_submission(bundle(body))
            else:
                self.assertEqual(gp.check_submission(bundle(body))['global'], body + '\n')

    def test_two_bases_checked_independently(self):
        for old, new in (('53', '52'), ('68', '69'), ('5/17', '17/5'), ('20/20', '20'),
                         ('20/20', '20/26'), ('5/17', '5/11'), ('13/13', '13/-1'),
                         ('现53/条68', '条68/现53'), ('条件价=109点', '现价'), ('条件价=109点', '条件价=待定')):
            with self.subTest(change=new), self.assertRaises(ValueError):
                gp.check_submission(bundle(report().replace(old, new)))

    def test_notes_bound_to_id_not_row_order(self):
        data = bundle(report(ROW + SECOND, DETAIL + '\n' + NOTE), alternative())
        self.assertEqual(gp.check_submission(data)['global'], report(ROW + SECOND, DETAIL + '\n' + NOTE) + '\n')
        for notes in ('', NOTE + '\n' + NOTE, NOTE.replace('- X1', '- Z1'), NOTE + '\n' + DETAIL,
                      NOTE.replace('109点｜', '109点'), NOTE.replace('115', '120'), NOTE.replace('Q1=', 'Q2=')):
            with self.subTest(notes=notes), self.assertRaises(ValueError):
                gp.check_submission(bundle(report(notes=notes)))

    def test_same_plan_across_reports_compares_both_price_bases_and_cap(self):
        for old, new in (('30元', '31元'), ('条66 | 20', '条67 | 21'), ('| 否 |', '| 是 |'),
                         ('商品2层/中', '商品2层/高'), ('M2=665', 'M2=663'), ('M2 空1', 'M2 多1')):
            with self.subTest(change=new), self.assertRaises(ValueError):
                gp.check_submission(bundle(report(ROW + SECOND, NOTE + '\n' + DETAIL),
                                           alternative().replace(old, new)))
        commodity = report().replace('非商品/中', '商品2层/中')
        gp.check_submission(bundle(commodity, commodity))
        for old, new in (('现53', '现54'), ('条68', '条69')):
            delta = ('5/17', '6/17' if old.startswith('现') else '5/18')
            with self.assertRaisesRegex(ValueError, '跨篇'):
                gp.check_submission(bundle(commodity, commodity.replace(old, new).replace(*delta)))

    def test_unpriced_can_remain_visible_without_fabricating_points(self):
        body = report(ROW + WATCH, NOTE + '\n' + MISSING)
        gp.check_submission(bundle(body))
        for old, new in (('受限', '可行动'), ('未评分（缺重开报价）', '现价'), ('18 | —', '26 | —'),
                         ('未评 |', '现31 |'), ('— | 13', '0/0 | 13')):
            with self.subTest(change=new), self.assertRaises(ValueError):
                gp.check_submission(bundle(body.replace(old, new)))

    def test_only_one_live_action_and_no_use_of_a_conditional_only_score(self):
        active = report(ROW.replace('现53/条68 | 20/20 | 5/17 | 13/13 | 8/9 | 7/9',
                                    '现53 | 20 | 5 | 13 | 8 | 7').replace('待触发', '可行动'),
                        NOTE.replace('条件价=109点', '现价'), action='做空【X1】。')
        gp.check_submission(bundle(active))
        for body in (active.replace('做空', '做多'), active.replace('| 否 |', '| 待核 |'),
                     report().replace('关注【X1】。', '等反弹。\nB. 观察【X1】。'),
                     active.replace('可行动', '待触发'), active + 'A. 做空【X1】。\n',
                     alternative().replace('待触发', '可行动').replace('继续空仓，关注', '做多'),
                     active.replace('做空【X1】', '做空【X1】及【X1】'),
                     EMPTY.replace('继续空仓', '做多'), EMPTY + '\n' + NOTE):
            with self.subTest(action=body[-70:]), self.assertRaises(ValueError):
                gp.check_submission(bundle(body))

    def test_headers_markers_and_notes_cannot_silently_downgrade(self):
        for body in (report().replace('亏损封顶', '其他'), report().replace('收件规则 v29', '旧格式'),
                     report().replace('逻辑25', '赔率25'), report().replace(HEADER, HEADER + ROW + '\n' + HEADER),
                     report().replace('X1 反弹失败', '反弹失败')):
            with self.subTest(header=body[:80]), self.assertRaises(ValueError):
                gp.check_submission(bundle(body))
        with self.assertRaisesRegex(ValueError, 'v29'):
            gp.check_submission(bundle(EMPTY, EMPTY).replace('收件规则 v29'.encode(), b''), v29=True)

    def test_round_trip_keeps_the_original_board_and_old_receipt(self):
        raw = bundle(report(ROW + SECOND + WATCH, NOTE + '\n' + DETAIL + '\n' + MISSING), alternative())
        path = 'inbox/gpt/radar-offline-v29.md'
        files = {path: raw}
        store = SimpleNamespace(read=files.get, commit=lambda changes, message: files.update(changes))
        source = {'path': path, 'commit': 'a' * 40, 'submitted_at_utc': '2025-01-02T08:02:00Z'}
        result = gp.publish(store, path, source=source)
        self.assertEqual(result['submission_sha256'], gp.digest(raw))
        self.assertEqual(result['status'], 'archived')
        for domain, body in gp.parse_submission(raw).items():
            self.assertEqual(files[f'latest/{domain}.md'], body.encode())
            self.assertEqual(gp.read_json(store, f'latest/{domain}.json')['markdown'], body)
        self.assertEqual(gp.publish(store, path, source=source), result)
