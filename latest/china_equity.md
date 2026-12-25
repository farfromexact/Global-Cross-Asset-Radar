# A 股收盘 Radar｜周四反弹的股票，周五有多少守住了涨幅？

交易日 2026-12-25｜北京时间信息截点 2026-12-26 07:21｜Wind 收盘及同批派生数据，[权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json) `829da495c419dbd1eb55c688723b79f736f6e917`。

## 市场判断

**继续空仓。周一只考虑反弹失败后短空一手中证 1000 股指期货 2027 年 1 月合约 IM2701。** 未来 24 小时是周末，没有成交窗口。最容易错过的是周一直接破低。以[周五收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet) 5904.8 点为参照，空到周五低点 5883.4，扣 3 点成本仅余 3,680 元。若反弹至[周四收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet) 6019，按同一退出口径要亏 23,440 元。我愿意放弃这段下跌，等反弹尝试收复周四开盘价 5985 却未站稳，再按文末条件决定。先破前低就取消。

未来一至五个交易日倾向震荡偏弱，对整体弱势有中等把握，对小盘持续跑输的把握较低。周四上涨的中证 1000 成分股，周五有近三分之二连周四的涨幅也全部交回。但按成交额重算，最弱的股票群会变。周五现货普跌、期指增仓可以确认，融资盘被动卖出和机构赎回 ETF 均未证实。

## 市场内部发生了什么

[周五指数收盘及区间收益](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-25/part-aaeb32b1aa31691f9796.parquet)与[广度](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-25/part-dfd280a3da56dd1c4cc1.parquet)均按当日有效样本。上涨股成交占比是上涨股成交额除以同组有效总成交额。

| 指数 | 收盘点位 | 1 日 / 5 日 / 20 日收益 | 上涨家数 / 有效家数 | 上涨股成交占比 |
|---|---:|---:|---:|---:|
| 上证50 | 2751.70 | −0.27% / −1.11% / −2.93% | 21/50 | 42.00% |
| 沪深300 | 3902.84 | −0.68% / −2.20% / −3.94% | 109/300 | 31.33% |
| 中证500 | 6317.77 | −1.46% / −2.47% / +0.07% | 153/500 | 27.92% |
| 中证1000 | 5930.48 | −2.21% / −3.26% / −0.88% | 198/1000 | 26.36% |

全 A 上涨 735、下跌 4,788、平盘 54 家，收益中位数 −3.21%。成交 12,349.95 亿元，比[周四](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-24/part-d5434910042db23b2ee1.parquet)多 2.42%，上涨股成交占比却从 64.12% 降到 24.50%。创 20 日收盘低点的股票由 979/5550 增至 2759/5551。中证 1000 相对沪深 300 一日落后 1.53 个百分点、五日落后 1.06 个百分点，二十日仍领先 3.07 个百分点。短线反弹失败的证据强于长期风格逆转。

**同一批股票能否守住反弹？** 将[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-24/part-f296029ef7f5a8928fbc.parquet)和[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)有成交且收益有效的股票按代码配对。对周四上涨者连乘两日收益，严格低于周三收盘等价水平才算完全回吐，剔除浮点误差。金额分母固定为这批周四上涨者的周五成交额。

| 样本 | 全部回吐家数 | 家数占比 | 成交额占比 | 各组剔除成交前三名后金额占比 |
|---|---:|---:|---:|---:|
| 全 A | 2152/2943 | 73.12% | 55.12% | — |
| 沪深300 | 67/143 | 46.85% | 56.83% | 50.63% |
| 中证1000 | 381/588 | 64.80% | 48.42% | 51.42% |

千指弱在家数，沪深 300 弱在最活跃的几只。剔除各组三只，金额排序就再度翻转。按各自周四上涨组剔除周五成交额前 1%（向上取整，分别剔 2、6 只），回吐金额占比仍为 52.02% 和 53.79%。**这组证据足以让我偏空，但不足以让我同时买 IF 对冲。** 沪深 300 自身也有集中下跌的风险。

市值最小的 1,000 家与中证 1000 成分交集为零，前者仅 33/996 家上涨。市值最大的 300 家和沪深 300 也只重合 257 家。拿微盘股的跌幅预测 IM，容易高估下行空间。

为排除调样影响，固定周五逐股收益、成交额和交易过滤，以[12 月 11 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)及[12 月 14 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)的成分标记重算。新名单与 25 日相同。每格为上涨家数/有效家数及上涨股成交占比。

| 指数 | 旧名单 | 共同留样 | 新名单 | 新入 / 剔除 |
|---|---:|---:|---:|---:|
| 上证50 | 24/50，48.42% | 21/45，47.52% | 21/50，42.00% | 5/5 |
| 沪深300 | 122/300，35.68% | 109/270，35.29% | 109/300，31.33% | 30/30 |
| 中证500 | 141/500，23.25% | 140/450，28.63% | 153/500，27.92% | 50/50 |
| 中证1000 | 196/1000，25.64% | 184/900，25.98% | 198/1000，26.36% | 100/100 |

沪深 300 新入 30 家无一上涨，剔除组有 13 家上涨。换回旧名单，大盘相对千指优势反而扩大。中证 500 对 1000 的上涨股成交占比却由旧名单落后 2.39 个百分点翻为新名单领先 1.56 个百分点，二者强弱难凭这一项下结论。

**数据仓全量筛选，本轮核对原始行值。** [筛选及八份明细索引](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_stock_candidates.json)共 5,585 个不重复代码，行情最晚取得于 25 日 16:09:52。剔除 8 家停牌后 5,577 家有成交、有效收益及正市值，另有 363 家缺行业，双组可比 5,214 家。要求 21—25 日五日收益及此前五个交易日成交均值均可算、当日成交至少 1 亿元，剩 2,279 家。当日同时高于或低于申万一级及市值五分位中位数至少 5 个百分点的各有 130、139 家。两端成交额最大的线索如下。

- [电科网安 002268.SZ，第 90 行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/02.csv#L90)涨 5.16%，高于计算机和最高市值组中位数 8.00、6.21 个百分点，五日仍领先 5.89、4.91 个百分点。成交额仅为此前五日均值的 1.00 倍，不能据此推断行业普遍增量买盘。
- [瑞芯微 603893.SH，第 245 行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/07.csv#L245)跌 10.00%，落后电子和最高市值组 5.26、8.95 个百分点，五日对电子的差距却仅 0.34 个百分点。单日异常显著，延长到一周更接近行业整体回撤。两条线索均不足以单独支持个股新仓。

## 最值得分辨的两种解释

**第一种解释是卖压广泛，金融权重减轻了指数跌幅。第二种是科技集中回调，活跃股尚有承接。** 前者更能解释全市场，后者能解释为什么做空 IM 的回报可能低于直觉。

[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/sector_rotation/trade_date=2026-12-25/part-7ed6f3ef07e242d88909.parquet)31 个行业收益均有效，26 跌 5 涨，家电微涨 0.00048% 计入上涨。电子跌 3.89%、通信跌 3.51%，银行和非银分别涨 0.75%、0.82%。剔除电子和通信后，行业可识别的全 A 仍仅 681/4596 家上涨。反过来，剔除银行与非银，[沪深 300 和中证 1000](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)分别有 70/254、184/972 家上涨，上涨股成交占比却为 21.61% 和 25.83%。失去金融支撑后，大盘成交额优势消失。行业换手率本批未取得。

[12 月 25 日四个月份](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)相对[前日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)的持仓增量如下，单位为手。[基差](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_basis_spread/trade_date=2026-12-25/part-33d4c579ff0fb71ad3d6.parquet)为期货收盘减现货收盘，单位为点。

| 品种 | 2701 / 2702 / 2703 / 2706 持仓变化 | 合计 | 2701 / 2703 基差 |
|---|---:|---:|---:|
| IH | −19 / +173 / +2862 / −10 | +3006 | −9.70 / −45.30 |
| IF | +2282 / +956 / +4433 / +1166 | +8837 | −17.84 / −65.84 |
| IC | +2343 / +659 / +5099 / +2202 | +10303 | −29.97 / −136.17 |
| IM | +5235 / +1678 / +18956 / +4713 | +30582 | −25.68 / −123.28 |

IM 四个月全增，单纯月间移仓无法解释合计增加。IM2701 贴水却从[前日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-24/part-fbeaa4e0ae6144c75a5a.parquet) 45.37 点缩至 25.68 点。IM2703 [当日多空各前 20 席位](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cffex_member_positions/trade_date=2026-12-25/part-c374cf10bc90ae0325c0.parquet)按各自榜单增减列相加，多头增 15,763 手、空头增 15,300 手。[前一日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cffex_member_positions/trade_date=2026-12-24/part-a72fc7d5fdda89351c4d.parquet)分别减 12,240、13,073 手。名单可以变化，席位可同时上两榜，无法断定机构单边开空。

更直接的反证在尾盘。从 13:45 到收盘，[IM2701](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-25/part-337153f51bf937f0df36.parquet)增仓 6,515 手、涨 20.4 点，[现货](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/index_intraday_5m/trade_date=2026-12-25/part-7c7194665e4eab4fbf37.parquet)只涨 8.14 点，约 60% 的期货涨幅来自贴水收窄。若下一次现货下跌 20 点、贴水恰好再收窄 20 点，期货空头毛收益为零。

[1 月 15 日到期期权](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet)按最接近现货的有效配对行权价取 Wind 年化 IV 均值，HO 2750、IO 3900、MO 5900 分别为 10.61%、14.71%、30.19%。[MO 当日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)该期限有 54/54 个有效 IV，6200 购和 5600 沽的 Delta 为 +0.2549、−0.2392，购减沽为 28.62% − 33.67% = −5.05 个百分点。与[周四](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-24/part-555ec03de6923816fb59.parquet)固定 5900 的购沽均值 30.235% 比较，周五略降。若改用[周四滚动平值](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-24/part-e0d90cd892d4c4433033.parquet) 6100 的 28.59%，则看似上升 1.60 个百分点。下行保险较贵，同一执行价并未同步升波，不为短空假设买入深度虚值认沽。

**资金只核到周四。** [周五 35 只 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-25/part-e11449a5a1e5eea1a860.parquet)截至 16:11 未确认当日份额与净值。[摘要](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json)中前一日可用数为零，与同版明细覆盖 35 只不一致。用[23 日份额](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-23/part-6d2c8c6874ca4e734798.parquet)和[24 日份额](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-24/part-51948924956957e9fdd5.parquet)按 24 日减 23 日，乘 24 日每份净值逐只复算，35/35 与明细吻合，24 日原件于 25 日 16:08 补核。折算字段及事件标记空，未见复权净值与净值之比跳变。下表仅作 24 日估算，每组 5 只，金额单位亿元，集中度为最大单只绝对额占组内绝对额之和。

| 跟踪指数 | 净申赎 | 最大单只及净额 | 集中度 | 剔除后净额 |
|---|---:|---:|---:|---:|
| 上证50 | −0.71 | 510050，−1.25 | 68.0% | +0.54 |
| 沪深300 | +31.45 | 510300，+29.39 | 89.6% | +2.05 |
| 中证500 | −8.76 | 510500，−7.12 | 77.9% | −1.64 |
| 中证1000 | +11.59 | 159845，+28.18 | 62.1% | −16.59 |
| 中证A500 | −3.75 | 563360，−1.80 | 35.2% | −1.95 |
| 科创50 | +62.89 | 588080，+75.06 | 86.0% | −12.17 |
| 创业板指 | −1.21 | 159948，−1.07 | 35.9% | −0.14 |

千指与科创 50 的申购都依赖单只产品。[24 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-24/part-cd1031951364772e5f2c.parquet)3,898 家余额 20,451.83 亿元，同样本减少 13.97 亿元，买入减偿还 −14.01 亿元。独立 EDB 两融总余额 22,137.35 亿元，范围不同。[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-25/part-4ffa9f0c5898de86e011.parquet)逐股融资有效 0 家，且无当日 EDB 总额，不能把周五下跌归因于杠杆资金退出。

## 下一次怎么验证

**下一收盘只问一个问题。周四上涨、周五完全回吐的 381 家中证 1000 成分股，有多少能收复周三收盘水平？** 固定原名单，按三日有效收益连乘。12 月 28 日收盘后若至少 191 家回到起点之上，调回中性。若至少 191 家仍在起点下方，维持偏弱。缺失或恰在起点的股票足以改变多数归属时保留判断。过半是本期检验标准。辅助看恢复者占这 381 家周五成交额是否也过半。若仅成交额先恢复，放弃小盘普遍领跌的延伸判断。两者都是收盘观察，早盘首笔独立按价格判断。

依据[中金所休市安排，中信期货 2025-12-17 转载](https://www.citicsf.com/e-futures/content/000509/819778)及[合约表](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf#page=1)，12 月 28 日周一 09:30 开始连续交易，IM 每点 200 元，每跳 0.2 点。以下日内条件尚未触发，不加仓。

【I1｜触发12月28日09:30后IM2701先成交至5985或以上，含触价当根在内首根收回5985下方的5分钟线完成后，下一根内按5970至5984.8可卖价试空一手；撤销成交前触及5883.4或以下、6019或以上、确认后下一根结束仍未成交或至11:30未成交，任一即撤】

5985 是周四反弹日开盘价。按交易所时钟划分，最晚有效确认 11:25。允许开在 5985 以上，出现合格收盘后才取报价，撤销优先，缺先后记录不算触发，下一根内若未回到区间就不追。成交后在 5883.4 买回，触及 6019 先止损，最迟 14:55 退出，三者取先。回到周四收盘说明反弹已经收复周五跌幅，短空逻辑失效。

按[九期量化 25 日 23:43 费率快照](https://hq.9qihuo.com/shouxufei/heyue/IM)开仓加平今约 301 元，再预留约 299 元滑点等，往返合计 3 点。以不利端 5970 成交，净保本 5967。到目标赚 16,720 元，若时间退出价等于[周三收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet) 5954.4，赚 2,520 元，先止损亏 10,400 元。净盈亏比 1.61，忽略时间退出时两状态保本胜率 38.35%。若仅横盘则损失 600 元。贴水收窄使期货有韧性，基准只按部分回落估算。若结果只有 5954.4 和 6019 两种，前者至少要占 80.50% 才保本。这是限价研究，尚无统计胜率。

5970 下限来自主观要求的净盈亏比至少 1.5。成本提高至 5 点，最低入场价为 5969.76，按最小跳动向上取整 5969.8，保守取 5970。若在[周五均价](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-25/part-337153f51bf937f0df36.parquet) 5955.8 下方一跳就卖，沿用 6019 止损，成本 3 点时净盈亏比仅 1.04。若改把止损压到 5972，风险看似降低，实际只距这笔入场 16.4 点，小于周五上午 24 根五分钟线 20.4 点的振幅中位数。[周三](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-23/part-e91f20fca7ef7c2f7290.parquet)均价 6031.17，[周四](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-24/part-77a1f18a0d4a4fe16bef.parquet)10:45 那根最高 6033.6、收 6030.8，下一根却冲到 6077.8。五分钟收回也会失效。若没有反弹就从周五收盘追空，目标须下移至 5726 才达到 1.5，缺乏把破低后再跌 157.4 点当作基准的证据。换成更活跃的 IM2703，按周五 5807.2、低点 5779.2、周四收盘 5916.2 测算，净赚 5,000 元对净亏 22,400 元，同样不宜追空。

5970 名义金额 119.4 万元，按 12% 和 20% 两档占用假设分别为 14.33 万、23.88 万元。若跳回周五高点 6077 才能离场，净亏 22,000 元。以周五结算 5909.6 为基数，按标准 10% 限幅、第二天以上一涨停价结算为压力假设，连续一、两个涨停无法平仓时，损失约 10.67 万、23.67 万元，可能追加保证金。实际费率、限幅、保证金及可成交深度须在开仓前核实，无法核实或总成本超过 5 点时不参与。
