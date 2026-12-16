# A 股收盘 Radar｜多了 503 亿元成交，通信和电子之外却少了 374 亿元

交易日 2026-12-16｜北京时间信息截点 2026-12-16 16:48｜[China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/manifest.json) 提交 `89e0396b6ea253b31b4e0da8c57d34f92b0d01c0`，16:33:20 已发布。以下均为 Wind 当日收盘与同版历史数据，金额单位为人民币。

## 市场判断

**继续空仓。先看通信和电子以外的股票能否同时在上涨家数和上涨股成交额上占到多数。** 比较[12 月 15 日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-15/part-3d6f669c840ced57e432.parquet)与[16 日逐股成交](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-16/part-cb7d044bc2b736580bb7.parquet)，全 A 成交增加 502.80 亿元，通信和电子合计增加 876.65 亿元，其余股票反而减少 373.85 亿元。沪深 300 微涨与多数股票走弱可以同时成立。

未来一至五个交易日，基准判断是宽基震荡、个股分化，对行情扩散持保留态度，确信度中等。创业板指内部确有相当广度，直接押注全市场下跌也缺乏依据。现货能确认成交集中，[当日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/etf_flow/trade_date=2026-12-16/part-2538384fa1ea5f81d1b0.parquet) 的 35 只样本尚无可确认净申赎，[逐股融资与市场两融](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/margin_financing/trade_date=2026-12-16/part-075e4805b221539576e8.parquet) 仍待披露。仅凭成交增加，无法确认增量资金入场。

## 市场内部发生了什么

[指数收盘及相对前收涨幅](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/index_daily/trade_date=2026-12-16/part-12b29378ba150f550e55.parquet)于 16:30:45 前取得，7 个指数均有价格，换手率仅 4 个有效。[广度](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/market_breadth/trade_date=2026-12-16/part-2cc7ad7fcbd3d4a799e7.parquet)取各组可交易、有正成交额和有效收益的股票，上市样本 5,582 只，6 只停牌。上涨股成交占比按收涨股票全天成交额除以同组有效成交额计算，买卖双方共同贡献成交。

| 样本 | 收盘点位及日涨跌 | 上涨家数／有效家数 | 个股收益中位数 | 上涨股成交占比 |
|---|---:|---:|---:|---:|
| 全 A | 成交 14,107.79 亿元 | 1,513／5,576 | −0.84% | 52.39% |
| 上证 50 | 2,777.63（−0.01%） | 24／50 | −0.03% | 51.61% |
| 沪深 300 | 3,995.20（+0.10%） | 121／300 | −0.28% | 58.62% |
| 中证 500 | 6,562.12（+0.08%） | 175／499 | −0.49% | 57.62% |
| 中证 1000 | 6,192.54（−0.05%） | 374／1,000 | −0.45% | 55.82% |
| 创业板指 | 2,359.21（+1.29%） | 63／99 | +0.47% | 79.08% |

全 A 另有 3,944 家下跌、119 家平盘。和[前一日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/market_breadth/trade_date=2026-12-15/part-2793adad609d462d0ce0.parquet)相比，上涨家数占比从 38.49% 降至 27.13%，上涨股成交占比却从 50.30% 升至 52.39%。两天分别计算收涨股票，合计成交多了 546.67 亿元，其中 504.38 亿元来自通信和电子，占增量 92.26%。每天按当日涨跌重新划组，这个比例衡量成交分布，不能当成行业资金净流入。20 日线上方仍有 68.77%（5,546 只有效），低于前日 74.40%（5,547 只有效），反弹参与度在收缩。

[申万一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/sector_rotation/trade_date=2026-12-16/part-c580f60742147b7e1ec4.parquet) 31 个中仅 8 个收涨，通信涨 2.69%、电子涨 0.54%，商贸零售跌 2.19%、美容护理跌 2.94%。仅通信、电子、煤炭三个行业的上涨家数过半。一级、二级合计 156 行仅 118 行有换手率，判断只用一级的完整涨跌数据。

**数据仓全量筛选，本轮核对原始行值。** [筛选记录](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_stock_candidates.json)中，8 份明细共 5,582 个唯一代码，涨跌平与广度相符，最新行情字段取得于 16:31:30。有效收益中 5,576 只可按总市值五分位比较，5,216 只同时有申万一级对照。要求日成交至少 1 亿元、12 月 10 日至 16 日五日收益及相对此前五日均额的倍数可算，剩 2,373 只。单日同时高出行业及市值组中位数至少 5 个百分点有 123 只，同时落后至少 5 个百分点有 61 只。

各取成交最大者。[中际旭创 300308.SZ](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/stock_rows/03.csv#L383) 涨 6.41%，较通信和同市值组分别领先 6.14、6.80 个百分点，五日分别领先 10.12、9.09 个百分点。[常山北明 000158.SZ](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/stock_rows/01.csv#L59) 跌 10.02%，较计算机和同市值组分别落后 9.89、9.63 个百分点，五日分别落后 17.96、20.17 个百分点。两者同属最大市值组，方向相反，单靠大市值标签无法解释今天的强弱。这两条价格异常均不足以支持直接持股。

## 最值得分辨的两种解释

**成交集中延续，还是活跃股正在带动扩散？** 后者最强的证据来自创业板指。去掉通信与电子后仍有 38／66 只收涨，上涨股成交占 68.98%。但再去掉电力设备，上涨家数降至 21／46。全 A 更脆弱，单去通信或单去电子，上涨股成交占比就分别降到 49.56% 和 49.30%。两者都去掉后，只有 1,150／4,959 只收涨，上涨股成交 4,237.62／9,409.54 亿元，占 45.04%。这一口径保留 360 只行业缺失股，再将其剔除，比例仍只有 44.99%。

**换名单不会颠倒今天的强弱，换行业范围却会。** [市值交集](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_screen.json)显示，市值前 300 与沪深 300 重合 260 只，市值最小 1,000 只与中证 1000 的交集为零。后者不能用最小市值组 136／997 的上涨家数替代。[12 月 11 日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)至[14 日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)，沪深 300 与中证 1000 分别换入、换出各 30 和 100 只，16 日名单与 14 日一致。固定[16 日行情和交易过滤](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-16/part-cb7d044bc2b736580bb7.parquet)，按代码重算如下。

| 样本 | 沪深 300 上涨／有效 | 上涨股成交占比 | 中证 1000 上涨／有效 | 上涨股成交占比 |
|---|---:|---:|---:|---:|
| 旧名单 | 115／300 | 57.96% | 367／1,000 | 56.65% |
| 共同留样 | 107／270 | 58.87% | 327／900 | 55.99% |
| 新名单 | 121／300 | 58.62% | 374／1,000 | 55.82% |
| 新名单剔除通信、电子 | 82／235 | 47.79% | 271／848 | 52.38% |

剔除两行业后，沪深 300 上涨股成交占比从领先 2.80 个百分点转为落后 4.59 个百分点，上涨家数占比仍领先。中证 1000 剩余样本再按成交额从大到小依次剔除，去掉前两只尚有 50.12%，去掉前三只就只剩 49.11%（906.29／1,845.36 亿元）。这种优势很难推广到整个指数。[中证 1000 减沪深 300 的累计收益差](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/analysis/style_relative_performance/trade_date=2026-12-16/part-488608ff7e492565eee4.parquet)当日为 −0.15 个百分点，五日、二十日仍为 +1.27、+2.02 个百分点。换成[12 月 3 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/index_daily/trade_date=2026-12-03/part-4c52e9a00d3a994ca764.parquet)至今则为 −0.36 个百分点。拿单日相对强弱下注风格延续，两边都缺少稳健支持。

**前一日的资金证据也有分歧。** [12 月 15 日 ETF 数据](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/etf_flow/trade_date=2026-12-15/part-71205832ff2929116aa0.parquet)于 16 日 16:30 补核份额与单位净值。与[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/etf_flow/trade_date=2026-12-14/part-db31da3ca039c8f306c7.parquet)逐只比对份额差，乘以 15 日单位净值，35 只均无折算事件标记。以下每组 5 只，金额为估算净申赎，单位亿元。集中度按单只绝对额除以组内绝对额之和。

| 跟踪指数 | 净申赎 | 贡献绝对额最大产品及有符号金额 | 集中度 | 剔除后净额 |
|---|---:|---:|---:|---:|
| 上证 50 | −0.54 | 510100 −0.49 | 90.5% | −0.05 |
| 沪深 300 | +5.24 | 510300 +4.94 | 82.4% | +0.30 |
| 中证 A500 | −4.67 | 563360 −3.37 | 71.3% | −1.29 |
| 科创 50 | +24.36 | 588080 +27.17 | 89.9% | −2.81 |
| 中证 1000 | +24.61 | 560010 +21.34 | 83.8% | +3.26 |
| 中证 500 | +25.83 | 159922 +15.29 | 59.2% | +10.54 |
| 创业板指 | +2.49 | 159915 +0.87 | 34.9% | +1.62 |

全部样本估计净申购 77.32 亿元，去掉贡献最大的 588080 后仍有 50.15 亿元，科创 50 组则转为净赎回。[15 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/margin_financing/trade_date=2026-12-15/part-fed9c4137fbc09a9859d.parquet)中 3,896 只有余额，合计 20,650.36 亿元。[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)和[15 日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-15/part-3d6f669c840ced57e432.parquet)共同可比的 3,896 只余额减少 6.23 亿元，融资买入减偿还约 −6.23 亿元。直接减两日汇总会多算 2,410.28 万元，恰是 688130.SH 前一日有值、当日缺值的影响。独立 EDB 行 M0075992 的市场两融余额为 22,310.65 亿元。16 日逐股融资可核 0／3,896，市场总额也未出，不能把昨天 ETF 申购推作今天的承接。

**近月减仓主要与移仓相容。** 按[15 日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/futures_basis_spread/trade_date=2026-12-15/part-385597aad28f6bdf0532.parquet)和[16 日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/futures_basis_spread/trade_date=2026-12-16/part-1f9125acdd74dec4acd3.parquet)同合约持仓相减，IH、IF、IC、IM 分别对应上证 50、沪深 300、中证 500、中证 1000。以下依次为 2612、2701、2703、2706，基差为期货收盘减现货收盘。

| 品种 | 各月收盘点数 | 各月基差点数 | 各月持仓变化（手） | 合计变化（手） |
|---|---|---|---|---:|
| IH | 2770.2／2751.6／2705.0／2657.6 | −7.43／−26.03／−72.63／−120.03 | −6420／+2011／+3536／−371 | −1244 |
| IF | 3996.0／3962.0／3906.6／3819.2 | +0.80／−33.20／−88.60／−176.00 | −18398／+8618／+8796／+3777 | +2793 |
| IC | 6575.0／6514.8／6409.6／6230.4 | +12.88／−47.32／−152.52／−331.72 | −20892／+10506／+10671／+2965 | +3250 |
| IM | 6201.4／6149.4／6042.4／5864.4 | +8.86／−43.14／−150.14／−328.14 | −27657／+17651／+15933／+1474 | +7401 |

IM2612 升水从 3.79 点扩大到 8.86 点，单看近月容易解释成空头回补。[16 日会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/cffex_member_positions/trade_date=2026-12-16/part-aa332bb8a125e5dae78e.parquet)于 16:32:22 前取得，每合约多空各 20 席，IM2612 两榜分别减少 19,260 和 22,745 手，其余三个月空榜合计增加 32,529 手。不同月份上榜席位会变，无法配对认定同一账户移仓，更不能推断空头整体撤退。IM2701 已贴水 43.14 点，若其贴水收窄 20 点而现货仅跌 15 点，期货反涨 5 点。即使看对现货偏弱，做空也可能亏损。

[2027 年 1 月 15 日到期的 MO](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/analysis/option_expiries/trade_date=2026-12-16/part-5717846b590e5dd2af58.parquet)仍给下行保护更高的隐含波动率。[16 日 Wind 逐腿](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/options_surface/trade_date=2026-12-16/part-988ec39f1cb6b1edae63.parquet)中，54 份合约有 52 份有效 IV，按现货最近有效配对执行价 6200，认购认沽均值为 30.01%。6500 认购与 5800 认沽的 Delta 为 +0.2747、−0.2549，两翼均在 25Δ 上下 0.05 内。认购减认沽为 29.56% − 32.29% = −2.73 个百分点。[15 日同两腿](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/options_surface/trade_date=2026-12-15/part-b27ffb77d0539c84b7fd.parquet) Delta 为 +0.2811、−0.2613，差为 −3.27 个百分点。保护溢价收窄，未印证恐慌加剧。此处只比较同月固定腿，未用期权推断现货方向。

## 下一次怎么验证

按[上交所 2025 年 12 月 22 日公布的休市安排](https://www.sse.com.cn/disclosure/dealinstruc/closed/c/c_20251222_10802510.shtml)，下一次观察是 **12 月 17 日收盘**。沿用当日有效全 A，剔除申万一级通信和电子，保留未分类股票。主看上涨家数占比，辅看上涨股成交占比。固定今天的分母，过半需至少 2,480 只上涨，比今天多 1,330 只，上涨股成交还需多于当前约 467.15 亿元。明日按实际分母重算，成交额差额不等于需要流入的资金。

两个比例都超过 50% 才重新评估扩散，连续两个收盘保持才撤销集中判断。阈值取简单多数，第二天用于排除一日反弹。[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)两项已达 69.63%、63.76%，[15 日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-15/part-3d6f669c840ced57e432.parquet)即退到 35.86%、42.88%。若只有一项改善、样本不全或次日回落，维持空仓。这是验证条件，未给出可复制的入场优势，收盘确认后也无法回到该收盘价成交。
