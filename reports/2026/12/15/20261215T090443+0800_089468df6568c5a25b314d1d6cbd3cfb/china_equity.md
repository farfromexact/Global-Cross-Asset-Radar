# A 股收盘 Radar｜中证500的广度领先，经得住换名单吗？

收盘交易日为 2026 年 12 月 14 日。北京时间信息截点为 2026 年 12 月 15 日 08:38。权益仓 [China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_screen.json) 提交 `9e8d064b1cacb3febd322cbdfa11f2059f8c2c14`，交叉核验使用商品仓 [China-Commodities-Engine](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/index_radar/part-001.json) 提交 `fc1fcf413fd30e74c89f8d3f04248661b12daa00`。逐股行情最晚于 14 日 16:03:02 取得，期权至 16:04:32。外部原件于 15 日 08:39—08:52 查阅。

## 1. 市场判断

**继续空仓。** 先看 15 日收盘，中证500留样股中收高于开盘的股票能否拿走过半成交额。14 日全 A 有 67.10% 的有效股票上涨，但若把起点从前收移到开盘，收高股票只覆盖 46.90% 的成交额。[全市场广度](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)与[个股开收盘及成交额](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)支持普遍反弹，对盘中持续买盘的支持弱得多。

未来一至五个交易日倾向震荡修复，确信程度中低。若只观察一个群体，选中证500的共同留样。它的当日参与面较好，实际指数回报仍落后中证1000，暂不追多，也不把调样造成的落差当成做空大盘的理由。[14 日 ETF 日表](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-14/part-0106a326a19b34bb879b.parquet)与[融资分区](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-14/part-e0bbf447bc34f5ebca22.parquet)尚不能确认增量资金。

## 2. 市场内部发生了什么

[14 日指数收盘及同口径累计收益](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)与[广度分组](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)中，成交额占比均用该组有交易且收益有效的股票作分母。上涨按相对前收计算。

|指数|收盘点|1日 / 5日 / 20日涨跌幅 %|上涨 / 有效|上涨股成交占比|
|---|---:|---:|---:|---:|
|上证50|2,795.67|−0.14 / −0.94 / +1.05|24/50|38.40%|
|沪深300|3,998.25|+0.21 / +0.10 / +0.46|189/300|57.15%|
|中证500|6,522.50|+0.55 / +2.64 / +3.58|352/499|63.16%|
|中证1000|6,173.74|+0.62 / +3.24 / +0.15|658/1,000|58.84%|

全 A 上涨、下跌、平盘分别 3,743、1,673、162 家，收益中位数 +0.67%，5,547 家可算二十日均线的股票中 75.55% 站在线上。[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-11/part-28aa17c408dab3471f7b.parquet)至 14 日有效成交额从约 17,247 亿降至 14,990 亿元，上涨股成交占比却从 37.21% 升至 59.58%。按当日开盘重新起算，只有 2,900/5,578 家收高。全天成交额按股票归类，无法据此推断买卖主动性。

[申万一级 31 个行业](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/sector_rotation/trade_date=2026-12-14/part-366c3ffa78a8c7e61db8.parquet)有 26 个上涨，汽车 +2.27%、纺织服饰 +1.98%、建筑装饰 +1.91%，银行 −0.67%、电子 −0.65%。五日有 30 个行业上涨。行业指数有报价，成分映射不全，不能用这些行业涨幅直接反算指数贡献。

**先固定行情，再换成分。** 对照[中证指数 11 月 27 日调样附件](https://oss-ch.csindex.com.cn/notice/20261127153013-%E9%99%84%E4%BB%B6%EF%BC%9A%E9%83%A8%E5%88%86%E6%8C%87%E6%95%B0%E6%A0%B7%E6%9C%AC%E8%B0%83%E6%95%B4%E5%90%8D%E5%8D%95.pdf#page=3)和[上交所上证50生效通知](https://www.sse.com.cn/market/sseindex/diclosure/c/c_20261127_10839235.shtml)，用[11 日旧标记](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14 日新标记](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)按代码取交集。下表全用 14 日行情和同一交易过滤，单元格为上涨家数/有效家数及上涨股成交额占比，不能当作两日收益变化。

|范围|旧名单|共同留样|新名单|新入|剔除|
|---|---:|---:|---:|---:|---:|
|50|27/50 · 43.94%|24/45 · 43.86%|24/50 · 38.40%|0/5 · 0%|3/5 · 45.18%|
|300|201/300 · 63.06%|182/270 · 63.23%|189/300 · 57.15%|7/30 · 17.80%|19/30 · 60.04%|
|500|340/499 · 56.79%|326/449 · 66.12%|352/499 · 63.16%|26/50 · 49.09%|14/50 · 28.28%|
|1000|698/1000 · 62.23%|638/900 · 64.53%|658/1000 · 58.84%|20/100 · 23.19%|60/100 · 49.15%|

旧名单中，500 的上涨股成交占比落后 1000 约 5.44 个百分点。共同留样领先 1.58 个点，新名单领先 4.33 个点。旧 500 转进 300 的 15 只仅 2 只涨，转进 1000 的 19 只仅 3 只涨，上涨股成交占比各为 14.89%、13.71%。弱股换组就能同时抬高原组、压低新组。

拿掉留样中明确属于汽车的公司，500 对 1000 变成 64.38% 对 64.52%。再剔除 500 中行业缺失的 689009.SH，前者回到 64.71%。一只分类未知的股票就能改变排序。对[市值分组](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_screen.json)也要谨慎，按全部正市值先排序，前 300 与沪深300 重合 260 家，尾部 1,000 与中证1000 重合 **0 家**。尾组含停牌的 688130，故 667/999 家上涨。

**数据仓全量筛选，本轮核对原始行值。** [八个逐股分片的筛选结果与历史来源](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_stock_candidates.json)合计 5,582 个不重复代码，排除停牌 4 只，涨跌平和广度相符。5,217 只有行业及市值两组可比值。再要求成交至少 1 亿元、12 月 8—14 日五日收益及对前五日平均成交倍数有效，余 2,642 只。单日同时高于或低于两组中位数至少 5 个百分点，各有 131、66 只。

两侧按成交额最大的股票恰在同一计算机行业、同一最高市值五分位。行业中位数 −0.284%，市值组 +0.576%。[常山北明 000158，第 59 行](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/01.csv#L59)涨 5.709%，分别超出 5.994、5.134 个百分点。[华胜天成 600410，第 421 行](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/05.csv#L421)跌 7.340%，分别落后 7.056、7.916 个百分点。五日回报 +6.16% 和 −17.59%，成交倍数 1.12 和 0.88。这种分化无法支持买入整个计算机板块，两个异常均不构成个股新仓。

## 3. 最值得分辨的两种解释

**解释一是盘中承接已经扩散，解释二是开盘修复叠加成分更替。** 留样股上涨成交占比从 11 日的 36.15% 和 34.48% 同时回到六成以上，说明修复确实发生。可是留样改用收高于开盘的股票，500 和 1000 的成交占比仅为 46.33% 和 47.47%。[12 月 8 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-08/part-0eda4559c0fb8e432a75.parquet)两指数已到 6,523.39 和 6,175.06，至 14 日反而各低 0.89 和 1.32 点。把反弹首日移出，追涨理由明显减弱。更偏向第二种解释。

**资金证据无法给第一种解释加码。** 14 日 16:04 的 35 只 ETF 有份额和净值，但与 11 日逐只相同，源日确认未通过，净申赎有效数为 0/35。最近可核[11 日 ETF 样本](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)按份额变化乘净值估算，无事件标记，拆分系数空，未独立确认所有折算。每组五只，最大占比的分母为各产品绝对额之和。

|跟踪范围|估算净申购亿元|最大贡献代码及亿元|占绝对额|剔除后亿元|
|---|---:|---|---:|---:|
|上证50|0.80|510050 · 0.75|93.5%|0.05|
|沪深300|14.24|510300 · 13.35|93.7%|0.89|
|中证500|16.19|510500 · 14.42|89.1%|1.77|
|中证1000|57.46|560010 · 55.38|96.4%|2.07|

560010 增 21.6 亿份乘 2.564 元。两边各去掉最大产品后，1000 相对 500 的优势由 41.27 亿降至 0.31 亿元。与此同时，[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet)和[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)共同有融资余额的 3,896 家余额减少 68.94 亿，与同样本买入减偿还相符。11 日样本融资余额 2.0617 万亿，[独立 EDB 两融余额](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-11/part-3142659cbf4148f23de3.parquet)为 2.2268 万亿，两者范围不同。14 日缺有效共同样本和独立 EDB 行，不能把 11 日数字顺延。

[中金所期指四个月份](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)按 2612、2701、2703、2706 排列，持仓变化单位为手。[基差](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-14/part-477e9274c59dc36b9afa.parquet)按期货收盘减现货，单位为点。

|品种|各月持仓变化|合计|各月收盘基差|
|---|---|---:|---|
|IH|−6,295 / +1,464 / +2,132 / +512|−2,187|−7.87 / −30.07 / −78.07 / −130.47|
|IF|−14,573 / +4,239 / +5,824 / +2,912|−1,598|−8.45 / −39.65 / −93.85 / −182.25|
|IC|−14,653 / +4,828 / +4,496 / +5,137|−192|−9.50 / −78.90 / −193.30 / −382.30|
|IM|−29,814 / +13,323 / +9,295 / +4,904|−2,292|−6.14 / −65.74 / −177.34 / −356.54|

[商品仓 16 份合约](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/index_derivatives/part-001.json)的收、结、量、仓逐项一致，主力小数基差率乘 100 与权益仓一致。IC、IM 后三月增仓抵消近月减仓的 98.7%、92.3%，接近 18 日交割，不能断言空头回补。[11 日最新可核会员表](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cffex_member_positions/trade_date=2026-12-11/part-477282881eeae894a320.parquet)覆盖 15 个合约，各取多空前 20 名，IC2612 两榜分别减 13,183、16,669 手，IM2612 分别减 18,551、23,730 手。两榜席位不同，也早于本次收盘。

**同一个周末，年化波动率竟然有两个方向。** [14 日 Wind 到期表](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/option_expiries/trade_date=2026-12-14/part-ded9488186ebe96f5fc4.parquet)的 HO、IO、MO 12 月 18 日平值 IV 为 10.81%、14.50%、28.62%，1 月 15 日为 12.245%、16.865%、30.16%。近月只有 MO 两翼均合格，6300 购与 6000 沽 Delta +0.2846、−0.2378，购减沽 −1.10 个波动率点。IC 缺同标的中金所期权，510500 还有到期日和跟踪误差。

[11 日 Wind 明细](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-11/part-1c182eae40b79bd4e0b0.parquet)至[14 日同腿](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-14/part-5a0d81ad0dc14f59da17.parquet)，MO2612 固定 6200 购沽均值 31.275% 降至 28.62%，滚动平值从 6100 的 31.98% 降至 6200 的 28.62%。[商品仓 11 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/index_history/part-046.json)和[14 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/index_history/part-047.json)均有 14 腿，按近 50 Delta 选取，恰与 Wind 就近现货选出的平值执行价相同。同版收盘模型却从 33.196% 升至 35.141%。用模型的 7/365 和 4/365 乘入方差再开方，到期前隐含一倍标准差为 4.60% 和 3.68%。若给 Wind 滚动值试用 5/242 和 4/242，也得到 4.60% 和 3.68%。这是可复现的日历解释，未核定 Wind 内部算法。不能把年化差异当作卖波信号。

## 4. 下一次怎么验证

**15 日 15:00 后只先问一个问题，中证500共同留样中，收高于开盘的股票是否占有效成交额过半？** 固定 11 日与 14 日交集，再按 15 日有效交易过滤。过半是本次区分广泛承接与开盘抬升的简单条件。过半后再以同一收高成交占比剔除汽车，检验保留与剔除未知行业两种口径是否都领先中证1000。若只有第一关过，承认市场修复，放弃风格押注。

[8 日至今的期指起点](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-08/part-8e199af5e38ff813236f.parquet)也提示工具风险。IC2701 从 6,441 到 6,443.6，仅涨 2.6 点，IM2701 从 6,119.8 降到 6,108。若两种广度检验均通过且 IC2701 基差不低于 14 日的 −78.9034 点，再按下一可交易时段比较 510500 和 IC2701 的新价格。贴水加深、两种样本再度翻转或主观察未过，取消偏向 500 的判断。确认发生在收盘之后，不能用确认日收盘价倒算成交。
