# A 股收盘 Radar｜沪深 300 抗跌，强势能走出上证 50 吗？

交易日 2026 年 12 月 18 日｜信息截点 北京时间 2026 年 12 月 18 日 18:38｜[China-Equity-Engine · Wind 收盘版](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_manifest.json) `d58f861bab227e6ed94448fbb331cb0598d5e5f8`

## 市场判断

**继续空仓，等下次收盘看上证 50 之外的大盘股能否跟上。** [今天](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)上证 50 涨 0.37%，沪深 300 跌 0.05%，中证 1000 跌 1.18%。沪深 300 的上涨家数从[昨天的 109 家](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/market_breadth/trade_date=2026-12-17/part-9cfa4687869a92f1a5ce.parquet)增至[今天的 132 家](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/market_breadth/trade_date=2026-12-18/part-90eabf6e21ea12990f29.parquet)，上涨股成交额占比却从 52.99% 降到 36.75%。主要拖累来自[电子和通信中成交活跃的股票](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)。

未来一至五个交易日，沪深 300 可能比中证 1000 抗跌，确信度偏低。换回调样前名单，当日强弱不变。可从[上周五收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)算起，沪深 300 直到[今天 14:35](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/analysis/index_intraday_5m/trade_date=2026-12-18/part-bad498affecba5883102.parquet)才反超。[ETF](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/etf_flow/trade_date=2026-12-18/part-89734062d5085bf002ce.parquet) 和[融资](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/margin_financing/trade_date=2026-12-18/part-2de2627feaac6efe4fe2.parquet)均未确认当天有增量买盘。

## 市场内部发生了什么

[指数](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)和[广度](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/market_breadth/trade_date=2026-12-18/part-90eabf6e21ea12990f29.parquet)分别于 18:03:30、18:03:43 前取得。日涨跌对前收，五日对 12 月 11 日收盘。成交额占比的分母只计正常交易、有成交且收益有效的股票。

| 范围 | 收盘点位 | 当日 | 五日 | 上涨／有效 | 个股日收益中位数 | 上涨股成交额占比 |
|---|---:|---:|---:|---:|---:|---:|
| 上证 50 | 2,782.57 | +0.37% | −0.61% | 32/50 | +0.29% | 59.85% |
| 沪深 300 | 3,990.70 | −0.05% | +0.02% | 132/300 | −0.13% | 36.75% |
| 中证 500 | 6,477.87 | −0.89% | −0.14% | 148/499 | −0.62% | 23.33% |
| 中证 1000 | 6,130.16 | −1.18% | −0.09% | 238/1,000 | −1.00% | 24.85% |
| 全 A | — | — | — | 1,631/5,578 | −0.66% | 33.77% |

全 A 成交 13,563.78 亿元，比[昨天](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/market_breadth/trade_date=2026-12-17/part-9cfa4687869a92f1a5ce.parquet)少 0.30%，[上涨股成交占比](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/market_breadth/trade_date=2026-12-18/part-90eabf6e21ea12990f29.parquet)从 52.46% 降到 33.77%。站上 20 日均线的比例也从 69.62% 降至 59.10%（样本 5,546、5,548 家）。[31 个申万一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/sector_rotation/trade_date=2026-12-18/part-0acd43a16efa5fa31fa9.parquet)有 22 个收跌，仅 5 个行业过半数个股上涨。交通运输涨 0.99%，86/125 家上涨。通信、汽车、机械设备分别跌 1.72%、1.58%、1.48%，周涨幅仍有 3.81%、2.09%、0.65%。即使剔除这三个跌幅最大的行业及成交额最大的电子，[有行业分类的其余股票](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)也仅 1,266/3,767 家上涨。

**为什么上涨家数和金额背离？** [17 日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-17/part-3ff0da1d27a2beb9998b.parquet)和[18 日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)上证 50 成分全部在沪深 300 内。剔除这 50 只，余下 250 只上涨家数由 89 增至 100，上涨股成交占比从 57.43% 降至 27.89%。昨天上涨、今天转平或下跌的 66 只占这组昨日成交额的 50.39%，反向转涨的 77 只仅占 18.76%。固定昨日成交权重，今日上涨股占比更低，只有 25.81%。

再剔除沪深 300 昨日成交最大的两个行业电子、通信。余下 197 只的上涨股成交占比从 31.42% **升至 33.70%**。中证 1000 去掉相同行业，余下 848 只的比例仍从 48.70% **降至 24.73%**。沪深 300 的弱点集中，中证 1000 的疲软更普遍。前组也只有 82 家上涨，距离普涨还远。

**逐股线索。** 数据仓全量筛选，本轮核对原始行值。[筛选表及八份 CSV 索引](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_stock_candidates.json)截至 18:04:13，5,583 个代码无重复，剔除 5 家停牌后，1,631 涨、3,727 跌、220 平，与全 A 广度吻合。市值齐全，缺行业 361 家，双组可比 5,217 家。12 月 14—18 日收益连乘可算 5,574 家，今日成交额对前五个交易日均值可算 5,573 家。要求两项齐备、双组可比且当日成交至少 1 亿元，剩 2,433 家。单日相对申万一级和总市值五分位两组中位数同时偏离至少 5 个百分点，向上 122 家，向下 82 家。

两个方向各取成交额最大者。[688347.SH](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/08.csv#L20) 收 190.30 元，涨 4.84%，比电子和最大市值组分别高 6.30、5.40 个百分点，五日却低 5.51、4.88 个百分点。[002086.SZ](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/01.csv#L616) 收 6.20 元，跌 8.28%，比农林牧渔和市值第四组低 7.90、7.32 个百分点，五日仍高 6.68、4.39 个百分点。两者成交额各为前五日均值的 1.19、0.97 倍。向上 122 家中仅 10 家五日同时落后两组，向下 82 家中仅 25 家五日仍双双领先。这两只恰是其中的少数，不能当作行业延续信号，均不据此开仓。

## 最值得分辨的两种解释

**大盘股开始持续领跑，还是交割日尾盘放大了单日防御？** 更倾向后者。日内优势出现得早，周内优势却很薄。

**换名单。** [按代码取交集](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json)，总市值前 300 只与沪深 300 重合 259 只，末 1,000 只与中证 1000 重合为零。用[调样前 11 日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[调样后 14 日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)的成分标记，固定[18 日行情](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)重算。各格依次列上涨家数／有效家数、上涨股成交额占比。中证 500 留样股中 1 家停牌。

| 指数 | 各调入、剔除 | 旧名单 | 共同留样 | 新名单 |
|---|---:|---:|---:|---:|
| 上证 50 | 5 | 33/50，65.18% | 30/45，65.07% | 32/50，59.85% |
| 沪深 300 | 30 | 135/300，37.46% | 122/270，37.33% | 132/300，36.75% |
| 中证 500 | 50 | 148/499，25.08% | 134/449，24.17% | 148/499，23.33% |
| 中证 1000 | 100 | 245/1,000，25.45% | 223/900，26.35% | 238/1,000，24.85% |

三种名单下，沪深 300 的两项占比都高于中证 1000。再去掉上证 50，限双方各至少 10 只的 13 个共同一级行业（199 对 705 只，行业等权，以减少小样本干扰）。沪深 300 余股当日上涨率在 12 个行业占优，平均领先 11.23 个百分点。改看[五日累计收益为正的占比](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_stock_candidates.json)，只剩 5 个行业占优，平均落后 2.62 个百分点。上证 50 单日最强，五日却在四个指数中垫底。

**换时点。** [每个指数 48 根五分钟线](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/analysis/index_intraday_5m/trade_date=2026-12-18/part-bad498affecba5883102.parquet)于 18:05:01 前取得。对[昨日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/index_daily/trade_date=2026-12-17/part-05744a7f42301cf2842c.parquet)，沪深 300 在 11:30 已领先中证 1000 约 0.35 个百分点，14:30 领先 0.815 个百分点，收盘领先 1.13 个百分点。相对[上周五收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)，14:30 还落后 0.200 个百分点，14:35 首次领先，收盘只剩 0.117 个百分点。固定沪深 300 在 3,990.6961 点，中证 1000 涨到约 6,137.36 点（+0.12%），本周差距就消失。再从 [11 月 20 日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/wind_market_pack_20261201/parquet/index_daily/trade_date=2026-11-20/part-00000.parquet)起算，[二十日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/analysis/style_relative_performance/trade_date=2026-12-18/part-3736a5069c620cc57353.parquet)仍是中证 1000 领先 7.61 个百分点。

**1 月期指价差的周内变化，九成出在最后半小时。** 对照[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_daily/trade_date=2026-12-11/part-c33289464c7aefec38fb.parquet)、[17 日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_daily/trade_date=2026-12-17/part-a7c6d05d2c7bb42df15d.parquet)与[18 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)，用各一手 IF2701 和 IM2701 的价格变化按每点 300、200 元相减。[14:30 至 15:00](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_intraday_5m/trade_date=2026-12-18/part-46e02a724ee17450ea1f.parquet)，IF 从 3,952.6 到 3,965.8，IM 从 6,085.6 到 6,091.0，差额增加 3,960 − 1,080 = 2,880 元。它占当日 16,540 元的 17%，却占本周 3,180 元的 91%。同期同乘数现货差额增加 3,807 元，基差抵消 927 元。换成 2703，末半小时期指差额增加 4,580 元，基差反而贡献 773 元。各一手名义金额不等，期指五分钟线于 18:04:49 前取得，收盘价仅供分解，不能证明同步成交。

按上证 50、沪深 300、中证 500、中证 1000 顺序，IH、IF、IC、IM 的 [2701 收盘减现货](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_basis_spread/trade_date=2026-12-18/part-6c67a65a29957c9e32b0.parquet)为 −15.97、−24.90、−49.47、−39.16 点，[日变动](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_basis_spread/trade_date=2026-12-17/part-5a64a36afd7ffdefe472.parquet)为 +4.66、+4.45、−12.85、−5.72 点。2612 交割后持仓归零，2701、2703、2706 增仓合计只抵消到期减少量的 54%、51%、77%、85%，四个合约合计持仓分别减少 10,306、21,078、9,141、11,427 手。[当日多空各前 20 名会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/cffex_member_positions/trade_date=2026-12-18/part-36ccc58b9391d7d9ef4c.parquet)中，IF2703 多头增量减空头增量为 −1,745 手，IM2703 为 +785 手。多空都在增仓，席位变化无法证明资金转向大盘或空头集中回补。

**为什么不追价差？** 按相同乘数折算，本周现货差额仅增 1,434 元。若未来一周两指数重复本周点数变化，而 1 月基差只退回昨天水平，就会抵消 2,477 元，期指差额反而减少 1,043 元，尚未计费用。方向看对也可能亏损。

[2027 年 1 月 15 日到期的 Wind 期权](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/analysis/option_expiries/trade_date=2026-12-18/part-57ff0ce18e876b4a1a1e.parquet)，按最接近现货的有效购沽配对取 IV 均值，HO 2800、IO 4000、MO 6100 分别为 11.58%、15.53%、29.10%。HO 有效 IV 31/32 且缺合格认购翼，IC 没有同标的股指期权。MO 固定 6500 购、5800 沽，[17 日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/options_surface/trade_date=2026-12-17/part-171e1493729d1cf6af5e.parquet)至[18 日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/options_surface/trade_date=2026-12-18/part-3d7d84f580851501962b.parquet)实际 Delta 从 +0.2763、−0.2406 变为 +0.2170、−0.2755，绝对值均在 0.25±0.05 内。认购减认沽 IV 从 −3.12 收窄到 −2.80 个百分点。认沽仍较贵，固定两腿未见恐慌加剧。期指日线、会员榜与所列期权分别于 18:04:25、18:05:29、18:05:51 前取得。

**申赎和融资只确认到 17 日。** [18 日的 35 只 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/etf_flow/trade_date=2026-12-18/part-89734062d5085bf002ce.parquet) 截至 18:05:36 份额与净值均与前日相同，尚不能确认是当日净值。按[17 日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/etf_flow/trade_date=2026-12-17/part-21839b79c0d6e5a8f786.parquet)减[16 日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/etf_flow/trade_date=2026-12-16/part-69e6c14fff3a363e11b5.parquet)的份额变化乘 17 日单位净值估算，17 日数据于 18 日 18:02:53 前补齐。无事件标记，折算字段为空，复权净值与单位净值之比两日稳定。以下每组 5 只，单位亿元，最大贡献按绝对值选，集中度分母为各只估算额绝对值之和。

| 跟踪指数 | 估算净申赎 | 最大贡献及金额 | 集中度 | 剔除后 |
|---|---:|---:|---:|---:|
| 上证 50 | −0.71 | 510050 −0.90 | 81.0% | +0.19 |
| 沪深 300 | +27.09 | 510300 +27.87 | 96.5% | −0.77 |
| 中证 500 | +2.53 | 512500 +5.66 | 60.0% | −3.13 |
| 中证 1000 | −6.80 | 512100 −8.25 | 85.0% | +1.45 |
| 中证 A500 | −4.20 | 159352 −1.33 | 31.6% | −2.87 |
| 科创 50 | +38.04 | 588080 +33.18 | 87.2% | +4.86 |
| 创业板指 | +0.74 | 159915 +0.83 | 56.5% | −0.10 |

沪深 300 和中证 1000 样本各去掉一只，净申赎方向就同时翻转。[17 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/margin_financing/trade_date=2026-12-17/part-f8c091039a2843dbfdb5.parquet)在 18 日 18:03:06 前补齐。与[16 日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/margin_financing/trade_date=2026-12-16/part-0f9dd210b1fa3bfdccdc.parquet)按代码匹配 3,896 家（沪 1,681、深 1,859、北 356），融资余额 20,676.84 亿元，增加 30.10 亿元，买入减偿还也约 30.10 亿元，两数差 13 元。独立 EDB M0075992 行的市场两融余额为 22,328.88 亿元。[18 日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/margin_financing/trade_date=2026-12-18/part-2de2627feaac6efe4fe2.parquet)逐股融资余额匹配 0 家，独立 EDB 行也未见，不能由前一天的余额变化推断当天资金进出。

## 下一次怎么验证

按[上交所 2025 年 12 月 22 日公布的休市安排](https://www.sse.com.cn/disclosure/announcement/general/c/c_20251222_10802507.shtml)，下一次在 **12 月 21 日收盘后比较两组上涨股成交额占比**。固定 [18 日名单和行业](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)，沪深 300 去掉上证 50，再从两组同时去掉电子和通信，沿用当日交易和收益过滤条件。

若 197 只这组不再领先 848 只那组，就撤回相对抗跌判断。若仍领先，且本组上涨股的成交额和家数都过半，才改判大盘强势开始扩散。仍领先但任一项不过半，维持防御判断。数据不齐则暂缓判断，继续空仓。

为什么还要看家数？以今天成交额固定不变、82 只上涨股全部续涨为例，上涨股成交额 419.84 亿，距总额 1,245.87 亿元的一半差 203.09 亿元。只需持平或下跌股中成交额最大的 7 只转涨，金额占比就到 50.35%，却仅 89/197 家上涨。要让家数也过半，至少要有 17 只转涨。两项都过半是本期验证条件，下次按实际有效样本与成交额重算，仅更新判断，不预设按收盘价成交。
