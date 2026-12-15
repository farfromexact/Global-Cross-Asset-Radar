# A 股收盘 Radar｜中小盘赢了全天，开盘后是谁在接？

交易日 2026-12-14｜北京时间信息截点 2026-12-15 07:39。China-Equity-Engine 提交 9e8d064b1cacb3febd322cbdfa11f2059f8c2c14，China-Commodities-Engine 提交 fc1fcf413fd30e74c89f8d3f04248661b12daa00。均为 Wind 行情，重合项只算一次。

## 1. 市场判断

**继续空仓，等 15 日收盘看中证 500、1000 的共同留样能否在开盘后一起赢过沪深 300。** 14 日全 A 有 [3,743／5,578 只上涨](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)，但按[个股开收及全天成交额](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)重算，收高于开的股票只占成交额 46.90%。同一口径中，500 和 1000 的留样分别占 46.33% 和 47.47%，300 达 59.17%。这里比较的是股票分组，不知道一天中多少金额成交在开盘价以上。

未来 1–5 个交易日，较有把握的是修复已经扩散，较没把握的是成交活跃的中小盘能持续领涨。基准判断为中小盘相对偏强、内部轮动，确信度中低。最接近的反例是电子与计算机集体拖累，拿掉它们，其余股票的日内承接其实过半。资金端只确认到[11 日 ETF 样本](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)净申购，14 日仍有披露缺口，不能把周一上涨归因为机构加仓。

## 2. 市场内部发生了什么

[14 日指数日线](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)取收盘相对前收，5 日从 7 日收算，20 日从 11 月 16 日收算。期指用[12 月合约](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)收盘减现货，括号为[基差率](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-14/part-477e9274c59dc36b9afa.parquet)。现货收盘值于 16:02 取得，期指至 16:03，逐股相关列最晚 16:03:02，期权至 16:04:32，见[分项取得时间](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_screen.json)。下表单位为点、%。

| 现货 | 收盘 | 日／5日／20日 | 开至收 | 期货收盘 | 基差点（%） |
|---|---:|---:|---:|---:|---:|
| 上证50 | 2795.67 | −0.14／−0.94／+1.05 | +0.06 | IH2612 2787.8 | −7.87（−0.28） |
| 沪深300 | 3998.25 | +0.21／+0.10／+0.46 | +0.13 | IF2612 3989.8 | −8.45（−0.21） |
| 中证500 | 6522.50 | +0.55／+2.64／+3.58 | +0.005 | IC2612 6513.0 | −9.50（−0.15） |
| 中证1000 | 6173.74 | +0.62／+3.24／+0.15 | −0.19 | IM2612 6167.6 | −6.14（−0.10） |

[11 日广度](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-11/part-28aa17c408dab3471f7b.parquet)到[14 日同表 ALL_A](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)，上涨家数从 2,925／5,579 升至 3,743／5,578，后者另有 1,673 跌、162 平，中位数从 +0.17% 升到 +0.67%。站上 20 日均线从 66.03%（5,549 只可算）升到 75.55%（5,547 只）。同时成交额从 1.725 万亿降至 1.499 万亿元，涨停／跌停从 61／12 变 52／16。扩散最清晰，放量和极端强度没有跟上。

**涨幅的起点很重要。** 中证 1000 从 6135.91 高开至 6185.61，收在 6173.74。把观察起点从[7 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-07/part-d1939f77696f206d52d0.parquet)推后到[8 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-08/part-0eda4559c0fb8e432a75.parquet)，1000 相对 500 的涨幅差从 +0.599 个百分点变成 −0.008，1000 相对 300 尚余 +0.367。若从[3 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-03/part-4c52e9a00d3a994ca764.parquet)起算，1000 分别落后 500、300 约 1.16、0.73 个百分点。五日领先不能单独确定下一腿做 IM。

**成分变化甚至会换掉冠军。** [12 月 12 日证券时报的调样报道](https://www.stcn.com/article/detail/4378478.html)只用来定位日期。按[11 日旧成分标记](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14 日新标记](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)按代码交叉，全部套用 14 日同一笔有效收益和金额。每格依次列上涨家数／有效家数、上涨股票全天成交额／组内有效总额（亿元）和占比。停牌、无有效收益或无正成交额剔除，平盘留在分母。500 留样中 301611.SZ 停牌。

| 指数 | 旧名单 | 共同留样 | 新名单 |
|---|---|---|---|
| 50 | 27/50，460/1046，43.94% | 24/45，431/984，43.86% | 24/50，431/1124，38.40% |
| 300 | 201/300，2337/3707，63.06% | 182/270，2216/3505，63.23% | 189/300，2313/4046，57.15% |
| 500 | 340/499，1585/2791，56.79% | 326/449，1390/2103，66.12% | 352/499，1607/2544，63.16% |
| 1000 | 698/1000，1779/2858，62.23% | 638/900，1569/2431，64.53% | 658/1000，1659/2820，58.84% |

按原值算占比，金额取整。按同一写法拆出新入和剔除，50 为 0/5、0/140、0% 对 3/5、28/63、45.18%。300 为 7/30、96/541、17.80% 对 19/30、121/202、60.04%。500 为 26/50、217/441、49.09% 对 14/50、195/688、28.28%。1000 为 20/100、90/388、23.19% 对 60/100、210/427、49.15%。

因此 500 减 1000 的上涨家数占比差从 −1.66 经 +1.72 到 +4.74 个百分点，上涨股成交占比差从 **−5.44 经 +1.58 到 +4.33**。500 移出了大额弱股，1000 纳入了弱股。共同成分仍支持 500 略胜，领先规模被调样放大。若参照开盘，三份名单的成交占比差分别为 −5.65、−1.14、+0.68 个百分点，两边三次均未过半。固定留样再换成 11 日金额作权重，46.33% 对 47.47% 变成 42.29% 对 41.85%。**稳定的是开盘后两组大额股票都弱，名次不稳定。** 按[市值交集](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_screen.json)查，市值前 300 与沪深 300 重合 260 只，最小 1000 与中证 1000 重合 0 只，后者不能代替微盘篮子。

[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/sector_rotation/trade_date=2026-12-14/part-366c3ffa78a8c7e61db8.parquet)当天 26/31 上涨，5 日 30/31 上涨，汽车 +2.27%，银行 −0.67%，电子 −0.65%，计算机 −0.08%。数据仓全量筛选，本轮核对原始行值。[筛选正文](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_stock_candidates.json)与 8 个 CSV 共 5,582 个唯一代码，剔除 4 家停牌后 5,578，缺一级行业 361，行业和市值同时可比 5,217。要求单日成交至少 1 亿元、8–14 日五个日收益可连乘、相对 7–11 日五日均额可算，余 2,642。相对本行业及市值五分位单日同时跑赢或跑输至少 5 个百分点有 131／66 家，各看成交最大者。

[常山北明 000158 第 59 行](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/01.csv#L59)涨 5.71%，[华胜天成 600410 第 421 行](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/05.csv#L421)跌 7.34%，同属计算机和最高市值组，对照组中位数 −0.284%、+0.576%，前者分别超 +5.99、+5.13 个百分点，后者 −7.06、−7.92。五日各 +6.16%、−17.59%，成交为前五日均值 1.12、0.88 倍。两只股票当天成交合计约 202 亿元，指数近乎不动掩盖了个股剧烈分化，不能据此认定算力板块整体获增量资金。

## 3. 最值得分辨的两种解释

第一种解释是高开后承接不足。前收到收盘，上涨股占全市场成交额 59.58%。换成开到收，仍有 2,900／5,578 只上涨，金额占比却跌了 12.68 个百分点。第二种解释是少数高成交行业扭曲了信号。[个股行业、开盘、收盘及金额](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)显示，电子与计算机合计 829 只、4,532 亿元，占全天 30.23%，仅 174 只收高于开，占这两行业成交额 21.02%。剔除后其余 4,749 只有 58.12% 的金额落在收高于开的股票上，再去掉行业缺失者为 58.37%。这足以推翻全面撤退的说法。

但同样剔除这两行业及缺行业者，留样 500、1000 的开收上涨股金额占比为 63.95%（375 只）、55.59%（748 只），仍低于 300 的 72.68%（220 只）。因此保留修复判断，撤回直接偏好某一小盘期指的判断。

**钱从哪里来，证据止于哪一天？** [10 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-10/part-c1f342987e91011d44f7.parquet)与[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)同代码基金份额差按份乘 11 日单位净值，35/35 可用，未标折算事件，12 日 10:37 取得。估算净申购 204.13 亿元，560010 贡献 55.38 亿元、占全样本绝对额 26.77%，剔除后 148.75 亿元。各指数五只样本，下面按亿元列净额、最大单只、该只占组内绝对额及其余四只。

| 跟踪指数 | 合计 | 最大单只 | 集中度 | 其余净额 |
|---|---:|---|---:|---:|
| 50 | +0.80 | 510050 +0.75 | 93.53% | +0.05 |
| 300 | +14.24 | 510300 +13.35 | 93.74% | +0.89 |
| 500 | +16.19 | 510500 +14.42 | 89.08% | +1.77 |
| 1000 | +57.46 | 560010 +55.38 | 96.39% | +2.07 |
| 中证A500 | +22.14 | 159338 +10.27 | 45.99% | +11.87 |
| 科创50 | +38.26 | 588080 +26.40 | 65.33% | +11.86 |
| 创业板 | +55.04 | 159915 +54.76 | 98.76% | +0.28 |

剔最大后 1000 对 500 只多约 0.31 亿。[14 日 35 只](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-14/part-0106a326a19b34bb879b.parquet)的份额净值均沿用，标记等待披露，有效 0/35。不能把成交额或沿用值当申赎。

[11 日融资分区](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-11/part-3142659cbf4148f23de3.parquet)与[10 日逐股](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet)、[11 日逐股](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)匹配 3,896 家，融资余额 20,617.31 亿，下降 68.942277 亿元。买入 1,199.69 亿减偿还 1,268.63 亿，未舍入值与余额差相差 73 元。独立 EDB_M0075992 行的市场两融余额 22,267.59 亿于 14 日 16:02 补录，含融券、覆盖不同。[14 日逐股](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)与[融资汇总](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-14/part-e0bbf447bc34f5ebca22.parquet)可比 0/3,896，亦未见同日 EDB 行。11 日的 ETF 净申购和融资收缩能并存。

**移仓能解释多少？** [同合约收盘及持仓日变动](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)与[11 日基数](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-11/part-c33289464c7aefec38fb.parquet)、[商品仓同会话](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/index_derivatives/part-001.json)核对，16 份收盘、结算、成交、持仓一致。按 2612／2701／2703／2706 顺序，单位手。

| 合约 | 12 月 | 1 月 | 3 月 | 6 月 | 合计 |
|---|---:|---:|---:|---:|---:|
| IH | −6295 | +1464 | +2132 | +512 | −2187 |
| IF | −14573 | +4239 | +5824 | +2912 | −1598 |
| IC | −14653 | +4828 | +4496 | +5137 | −192 |
| IM | −29814 | +13323 | +9295 | +4904 | −2292 |

IC 远月增加抵近月减少 98.7%，IM 为 92.3%，只能说明规模相容。按[11 日基差](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-11/part-dbad8ec53d1eb997200f.parquet)，IM2612 从 +6.69 转 −6.14，IC2612 从 +0.92 转 −9.50。[11 日 IM2612 多空各前 20 席](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cffex_member_positions/trade_date=2026-12-11/part-477282881eeae894a320.parquet)持 159,424／169,344 手，分别减 18,551／23,730，交集 16 席净变动 +6,231，12 日 10:37 取得。[本批清单](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/manifest.json)未给 14 日同榜。无法据总持仓或上次席位判定周一空头回补。

**期权看剩余波动，避免把年化时钟当成需求。** [Wind 到期表](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/option_expiries/trade_date=2026-12-14/part-ded9488186ebe96f5fc4.parquet)按最近现货配对取均值，12 月 18 日／1 月 15 日上证50 HO 为 10.81%／12.25%，沪深300 IO 为 14.50%／16.87%，中证1000 MO 为 28.62%／30.16%。IC 无同标的股指期权。近月 MO 的 6,300 购、6,000 沽 Delta 为 +0.2846、−0.2378，两翼均在 0.05 内，购减沽 −1.10 个波动率点，HO、IO 两翼不齐。

[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-11/part-1c182eae40b79bd4e0b0.parquet)到[14 日合约](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-14/part-5a0d81ad0dc14f59da17.parquet)，固定 MO2612 的 6,200 购沽收盘 85.2＋140.6 → 73.6＋110.2，标的涨 37.83 点，认购一手却损失 1,160 元毛市值。Wind 固定档均值 31.275%→28.62%（11 日固定腿于 12 日 10:37 取得）。用[11 日远期和取样](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/index_history/part-046.json)、[14 日模型与固定腿](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/index_derivatives/part-003.json)及[模型口径](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/index_derivatives/part-005.json)，Black-76 固定利率 1.5%，远期 6143.93→6162.94，按自然日 7→4 天反解却是 32.46%→35.14%。换为 IV×√剩余年数，约 4.50%→3.68%。若对 Wind 试用 5/242→4/242 也得相近结果，不能据此认定供应商算法。跨式跌 42 点与剩余波幅收缩一致，年化方向不足以支持买波动。

## 4. 下一次怎么验证

**主观察只有一个。** 12 月 15 日收盘后，在上述 11 日与 14 日共同名单内，继续按当日有效成交额计算收高于开的股票占比。500 与 1000 都过 50% 且都高于 300，才把判断从相对修复上调为中小盘盘中也有承接。两者都不过半且落后 300 便取消风格延续假设。结果混合，维持空仓。半数是金额多数线，双组胜出为本期防止样本选择的条件，无历史胜率含义。

辅助只看剔除电子、计算机后排序能否保留，以及更新后的 ETF 剔最大单只是否仍同向。若广度改善完全由两行业反弹贡献，只认可行业修复。若资金仍未更新，只登记价格变化。

[中金所休市通知转刊](https://news.bjd.com.cn/2025/12/17/11469627.shtml)与[12 月到期提示](https://www.ciccwmf.cn/ywdt/93658.jhtml)显示，15 日 09:30 可连续交易，18 日为当月最后交易日，交割看最后两小时均价。15 日收盘才知道的信号，最早 16 日再核。当前没有待触发委托。即使回看[1 月合约](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)，按[IF 交易参数](https://www.cfachina.org/servicesupport/examination/executivetest/testoutline/202312/P020231227501636175867.pdf#page=37)及[IM 合约乘数](https://www.cfachina.org/servicesupport/analygarden/jrl/fxszh6/202208/P020220818370906824708.pdf)一手 IM2701 多、一手 IF2701 空，从前收到收盘标记 +2,380 元，从开盘到收盘却是 (6108−6135)×200 − (3958.6−3963.2)×300 = −4,020 元，尚未扣费，名义与贝塔也不完全匹配。跨过开盘缺口再追，足以让相对方向正确的判断失去价值。
