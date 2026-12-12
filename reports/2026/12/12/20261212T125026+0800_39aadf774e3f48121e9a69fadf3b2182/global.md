# 全球跨资产 Radar｜利率回落，谁还不肯承担风险

北京时间信息截点 2026 年 12 月 12 日 12:19。锁定[规则 0d3beb2](https://github.com/farfromexact/AI-prompt-repository/blob/0d3beb2cd2eac3251c82a54320acc0a093d52953/compiled/human_readable/radar_run.md)、[权益 a087a937](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/chat/radar_manifest.json)和[商品 fc0086a2](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/radar_manifest.json)。中国市场用 11 日收盘和截至 12 日 02:30 的相关夜间记录，美国用当地 11 日已完成会话。公开原件于北京时间 12 日 12:22—12:44 查阅，按各自实际发布日使用。

## 1. 结论

**继续空仓。** 下周一收盘若全 A 上涨股成交额过半、沪深300 站回[周五五日线 4,002.10 点](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)，周二国内数据后仍守住，再等 [IF2701](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)回踩确认做多，最晚周四离场。若只有尾段基差走强，取消追价。未来一周我对局部修复有中等把握，对全面回暖把握低。[十年美债收益率](https://www.investing.com/rates-bonds/u.s.-10-year-bond-yield-historical-data)周降近 14 个基点，[美股小盘](https://apnews.com/article/33be69a04075b597a0b49321d8698ea1)却周跌约 4.6%。决定是否冒险的是利率下降能否换来更广的承接。

## 2. 全球仪表盘

### 美国利率、汇率和信用

以下 11 日市场数据取 Investing.com 日线，日、周差分别对 10 日、4 日。债券为收益率变化，1 基点等于 0.01 个百分点。官方不同步的序列单列。

| 指标 | 最近值 | 日差 / 周差 | 读法 |
|---|---:|---:|---|
| [2 年](https://www.investing.com/rates-bonds/u.s.-2-year-bond-yield-historical-data) | 4.757% | −1.4 / −4.9 基点 | 近期政策约束仍强 |
| [5 年](https://www.investing.com/rates-bonds/u.s.-5-year-bond-yield-historical-data) | 4.733% | −4.2 / −12.6 基点 | 中段反应更大 |
| [10 年](https://www.investing.com/rates-bonds/u.s.-10-year-bond-yield-historical-data) | 4.883% | −4.6 / −13.9 基点 | 长期贴现压力减轻 |
| [30 年](https://www.investing.com/rates-bonds/u.s.-30-year-bond-yield-historical-data) | 5.267% | −3.5 / −11.1 基点 | 远期融资成本仍高 |
| 30 减 2 年、10 减 2 年 | 51.0、12.6 基点 | −2.1 / −6.2、−3.2 / −9.0 基点 | 牛市趋平，长端比短端更强 |
| [10 年实际，10 日](https://fred.stlouisfed.org/series/DFII10) | 2.80% | −1 / 较 4 日 −10 基点 | 与[美联储 H.15](https://www.federalreserve.gov/releases/h15/)同日名义 4.93% 配合看 |
| [10 年盈亏平衡通胀，11 日](https://fred.stlouisfed.org/series/T10YIE) | 2.09% | −4 基点，7 日 2.12% | 10 日为 2.13%。不同收盘源不相减推算 11 日实际利率 |
| [美元指数](https://www.investing.com/indices/usdollar-historical-data) | 105.51 | −0.16 / +0.61 | 周五回吐，周线仍强 |
| [欧元兑美元](https://www.investing.com/currencies/eur-usd-historical-data) | 1.0784 | +0.0021 / −0.0043 | 欧元仅局部修复 |
| [美元兑日元](https://www.investing.com/currencies/usd-jpy-historical-data) | 161.39 | −0.23 / +0.69 | 日元融资有政策跳空风险 |
| [美元兑离岸人民币](https://www.investing.com/currencies/usd-cnh-historical-data) | 6.6850 | +0.0018 / +0.0190 | 美元油价下跌向国内传导稍被抵消 |
| [美高收益债期权调整利差，10 日](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) | 376 基点 | +11 / 较 4 日 +21 基点 | 信用尚未给宽松背书，不能称它周五继续走阔 |

[美联储 9 日决议](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm?v=2)加息 25 基点至 4.00%—4.25%，[经济预测](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)将 2027 年末政策利率中位数从 4.1% 提到 4.6%。这是决策者判断，不能当作市场远期价格。[BLS 10 日公布](https://www.bls.gov/news.release/archives/cpi_12102026.htm)的 11 月 CPI 环比 −0.1%，能源 −4.6%，核心 +0.2%，住房 +0.4%。能源可以压低短期通胀补偿，却很难单独改变服务通胀约束。美元利差仍可能支撑持有美元，但缺同期限外汇远期点，不把政策利差当套保后收益。

[美联储期限溢价模型经 FRED 发布](https://fred.stlouisfed.org/series/THREEFYTP10)的十年估计 4 日为 0.9048%，比 3 日低约 2.8 基点，滞后太久，不能替周五行情归因。[财政部日历](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf)列 10 日三十年续发，按[两份财政数据汇编](https://squawkdeck.com/sources/us-treasury-auctions/reports/2026-12-10-30-year)及[拍卖结果表](https://www.hodlhud.com/treasury-tracker/auctions/30y-2026-12-10)，规模 220 亿美元，最高收益率 5.300%，投标倍数 2.57。缺同步发行前交易价，无法用尾差判需求强弱。未来一周先看结算吸收现金的影响。

### 权益、能源与波动

| 市场 | 最近观察 | 日 / 周或最近可比变化 | 影响 |
|---|---|---|---|
| [标普500](https://fred.stlouisfed.org/series/SP500) / [纳斯达克综合](https://indexes.nasdaq.com/Index/Overview/COMP) | 7,066.17 / 23,587.96 | [美联社 11 日收盘统计](https://apnews.com/article/33be69a04075b597a0b49321d8698ea1)日 +0.3% / +1.1%，周 −3.2% / −2.5% | 科技反弹快于大盘 |
| [罗素2000](https://apnews.com/article/33be69a04075b597a0b49321d8698ea1) / [日经225](https://indexes.nikkei.co.jp/nkave/archives/summary?dt=20261211&idx=nk225) | 2,646.16 / 57,564.61 | 罗素日 −0.3%、周 −4.6%，日经 11 日日跌 3.76% | 小盘没有跟进，东京收市早于美国反弹 |
| [VIX](https://www.investing.com/indices/volatility-s-p-500-historical-data?cid=1096487) / [MOVE](https://www.investing.com/indices/ice-bofaml-move-historical-data) | 23.25 / 87.59 | 日 −2.98 / +1.50，周 +1.58 / −2.84 点 | 股票保护回吐，债券波动当天上升 |
| [布伦特及 WTI 基准](https://www.reuters.com/world/middle-east/oil-falls-after-us-house-vote-curb-iran-war-netanyahu-ouster-2026-12-11/) | [11 日报道](https://www.ft.com/content/ae1d8740-dca7-4230-ab81-7c242f0e7018)约 84.77 / 77.20 美元每桶 | 日 −6.0% / −5.75% | 海外报道仅判断方向，非同步可跨市套利价 |
| [SC2702 日结](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-005.json)及[夜间](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-020.json) | 573.5 / 547.6 元每桶 | [结算日 −1.24%、五日 −3.92%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-012.json)，夜间对日收 −1.90% | 近端供应反证见第 3 章 |
| [现货金](https://www.reuters.com/world/india/gold-heads-weekly-loss-firm-dollar-fed-tightening-outlook-2026-12-11/) / [沪金二月](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-003.json) | 纽约 14:03 为 3,726.90 美元/盎司，沪金夜末 802.24 元/克 | 现货报道时 +1.2%、当周约 −1.7%，沪金对日收 +1.59% | 避险和美元反转均可解释 |

美国市场广度用小盘相对表现作代理，未取得可核全市场上涨家数。标普和 VIX 共用股市冲击，不能算两票。周内债强股弱而周五同向反弹，提示相关性依赖冲击类型。没有逐日可比杠杆头寸，不能据此认定系统资金被迫卖出。

### 中国股、债与资金

11 日股指按[权益现货](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)与[期货主表](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)核对[商品仓同日合约](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_derivatives/part-001.json)。基差均为期货收盘减现货收盘，单位点。期权为[权益仓 Wind 最近现货执行价配对 IV](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/analysis/option_expiries/trade_date=2026-12-11/part-8427856c9649ee54bb8f.parquet)，没有用模型值填补。

| 指数 | 现货收盘 | 日 / 五日 | 2612 收盘与基差 | 12 月 / 1 月平值 IV |
|---|---:|---:|---:|---:|
| 上证50 | 2,799.54 | −0.83% / −0.82% | IH 2,793.0，−6.54 | HO 11.24% / 12.56% |
| 沪深300 | 3,989.75 | −0.68% / −0.40% | IF 3,981.4，−8.35 | IO 15.66% / 17.24% |
| 中证500 | 6,486.88 | −1.14% / +1.12% | IC 6,487.8，+0.92 | 无同标的股指期权 |
| 中证1000 | 6,135.91 | −0.84% / +1.09% | IM 6,142.6，+6.69 | MO 31.98% / 32.65% |

| [国债期货 11 日结算](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/treasury_futures/part-001.json) | 价格 | 对昨结 / [4 日同月结算](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/treasury_futures/snapshots/2026-12-04.json)，点 |
|---|---:|---:|
| TS2703 | 102.842 | +0.024 / +0.090 |
| TF2703 | 107.165 | +0.060 / +0.225 |
| T2703 | 110.560 | +0.065 / +0.375 |
| TL2703 | 119.520 | +0.280 / +1.590 |

[11 日加权回购，12 日 08:46 汇出](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/funding/part-001.json)，隔夜 DR/R/沪市 GC 分别 1.2423%/1.2512%/1.0750%，日变 −0.10/−1.29/−23.00 基点。七天分别 1.2778%/1.3152%/1.2800%，日变 −0.06/−0.21/−2.50、五日变 +0.04/+1.37/−1.00 基点。七天 R 减 DR 仅 3.74 基点，银行间没有同步急剧抽紧。交易所隔夜下行不能直接当成买股资金。上表国债期货为每百元面值的净价点数，未按久期归一，不能把点差当收益率基点。

## 3. 当前定价与关键分歧

**主判断是风险溢价还没有跟着无风险利率一起降。** 利率下行可来自能源拖低通胀，也可能来自增长下修。若是单纯贴现率利好，信用、小盘和现金回收期长的企业应逐渐一起受益。现在看到的是 10 日信用走阔、11 日大科技修复而小盘收低。下次信用回到 4 日的 355 基点附近，且罗素在收益率仍低时连续走强，我会提高风险资产判断。若十年回到 5% 上方而美元走强，估值缓冲消失。

**油价信号取决于库存在哪里。** [IEA 11 日原件](https://www.iea.org/reports/oil-market-report-december-2026)显示 11 月全球可见库存减 3,800 万桶，其中海上少 9,500 万桶，意味着陆上约多 5,700 万桶。欧美和亚洲部分汽油裂解偏弱，[美国 EIA 截至 4 日的周报](https://ir.eia.gov/wpsr/summary.txt)又显示原油、汽油、馏分油同增。需求走弱有依据，但全球供应环比少 230 万桶/日，装运受阻也会减少在途货。中国[77 品种日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/radar_screen.json)和[夜间分品种数据](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/index.json)中 40 个日结下跌，55 个有夜盘的品种里 33 个较日收走低，偏弱并非全面崩落。尤其一二月原油近减远由日收 11 元扩至夜末 12.2 元。若运力受损，油和长端利率可能一起反弹，此时长债未必能对冲权益。

**中国的分歧在成交结构。** [全 A 广度](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/market_breadth/trade_date=2026-12-11/part-28aa17c408dab3471f7b.parquet)显示上涨家数过半，[逐股成交](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/stock_daily/trade_date=2026-12-11/part-4019cb2d7dd95e9414ac.parquet)却只有 37.21% 落在上涨股。ETF 增份支持定向承接，周五恰逢多指数[收盘换样](https://www.cls.cn/detail/2559302)，要看下周这笔需求是否能离开收盘时段。只有这条分歧能直接给出本轮国内新仓的验证和失效价。

## 4. 统一机会榜

按未来触发后可接受的价格比较，五项上限依次为 25、25、20、15、15。两项均押注国内权重修复，不能叠加当作分散。

| 候选 | 时点与参考价 | 持有 | 逻辑 | 赔率 | 催化 | 价格 | 拥挤 | 总分 | 当前吸引力 |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 榜1 做多 IF2701 一手 | [11 日收 3,950.8](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)，按确认后 3,970 | 15—17 日 | 18 | 12 | 13 | 10 | 10 | 63 | 等现货，拒绝直接抄底 |
| 榜2 IO2701 买 4000 购、卖 4150 购各一张 | [11 日留存报价](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_books/part-001.json)两腿时钟未核，指示净付 40.6 点，按触发时 45 点 | 15—17 日 | 16 | 10 | 13 | 9 | 9 | 57 | 限损备选，暂无价格优势 |

榜1领先在于回升幅度有限也能直接兑现，且不需要隐波配合。逻辑分受调样影响，赔率分受等待确认后剩余距离约束，催化有公布时间却没有可靠共识。一月贴水提供部分价格缓冲，换月及日成交明显少于近月限制技术分。榜2短时间内未必接近上腿，隐波回落与买卖差再扣分。美国长债和黄金分别已有利率回落和避险反弹，缺与当前短催化匹配的独立优势。两家 A 股异常均未达到新仓标准。

## 5. 最多三张完整研究／交易卡

### 用一月沪深300承接反弹，有条件才承担跳空

[IF2701 周五成交 10,931 手、持仓 26,495 手](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)，收盘较现货低 38.95 点。折价中有分红、套保和资金因素，几天内不指望自然收敛。若现货重回五日与二十日均线 4,002.10、4,000.62 上方，按原折价映射约 3,963 点，这才给条件价格一个依据。最强反证是调样日申购结束、美元持续偏强而权重继续缩量下跌。

| 条款 | IF2701 多一手 |
|---|---|
| 日期与确认 | 14 日收盘第 1 章两项均满足。15 日 10:00 国内数据后，现货守住 4,002.10，期货先回到周五高点 3,961.2 上方，再回踩企稳于 3,962—3,970，区间内能成交才做 |
| 放弃 | 14 日未过关、15 日仅期货强、贴水显著扩大或直接跳过区间均放弃。收盘未入场即作废 |
| 失效 | 现货有效跌回 4,000 下方且反抽未收回则提前退出，期货到 3,940 直接止损。比周五收盘再低约 11 点，容忍确认价下约 30 点的波动 |
| 目标与时限 | 4,018 点。按原基差约对应现货 4,057，接近周五收盘加[14 日平均真实波幅 65.33 点](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)的情景。17 日 14:45 前退出。合约 2027 年 1 月 15 日到期，本次不展期 |
| 资金 | [合约乘数](https://www.cfachina.org/servicesupport/sspz/?type=6)每点 300 元，最小变动 0.2 点。按 3,970 占名义 119.10 万元，[11 日参数表](https://chinaexchangecirculars.com/zh/parameters/cffex/if/)一般保证金 12% 约 14.29 万元，压力预算按 15% 为 17.865 万元 |

按区间高端买入，开平通常各约 27 元，平今收费更高。预算往返含手续费、数跳滑点和短期保证金占资 360—720 元，若更高就重算。净保本 3,971.2—3,972.4。最近日收直接买的确认条件未满足，低价本身不能补偿错误方向。

| 15—17 日先发生的退出路径 | 一手成本后 | 继续空仓 |
|---|---:|---:|
| 上涨成交扩散，到 4,018 | +13,680 至 +14,040 元 | 0 |
| 轮动，按 3,970 到时退出 | −720 至 −360 元 | 0 |
| 假突破，到 3,940 | −9,720 至 −9,360 元 | 0 |
| 跳空到周五低点 3,902.4 才成交 | −21,000 至 −20,640 元 | 0 |

轮动有行业分布支持，广度反转还欠一天确认。原折价扩至 60 点，即使现货达到 4,057，期货也只约 3,997。主要收益来自价格修复。按[上次结算 3,954.0282](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet) 作压力锚，假设连续一、二次跌 10%，理论点位约 3,558.63、3,202.76，较入场亏约 12.34 万、23.02 万元，另有成本。限幅重置、封板和流动性枯竭可使实际结果更差。若在预算基础上另提 5 个百分点，按原名义再需 59,550 元，仍需另付逐日亏损。

### 若只愿承担净权利金

[一月沪深300购 4000 和 4150](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_derivatives/part-001.json)日收 64.2、24.0 点，成交 2,751、787 张。[留存盘口](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_books/part-001.json)的低执行价卖价 64.2 减高执行价买价 23.6 得 40.6 点。时钟未核实，现货若上涨，不能假定还能用旧价开仓。仅以同一确认日净付不超过 45 点、每腿一张测算，[每点 100 元](https://futures.hnchasing.com/cx-website/sys/common/static/temp/39AFA41C4FC95269A035FC736354CBE0.pdf#page=9)。两腿均于 2027 年 1 月 15 日到期。

假设 15 日用同月期货 3,970 代理远期、无风险率 1.5%、两腿隐波同为 17.44%，Black-76 按 31 天算净值约 44.84 点。到 17 日余 29 天，若此前未失效，退出净值如下。共同波动率冲击未计偏斜变化。

| 一月远期情景 | IV 14% | IV 17.44% | IV 22% |
|---|---:|---:|---:|
| 4,018 | 53.73 | 57.08 | 59.92 |
| 3,970 | 38.34 | 44.04 | 49.19 |
| 3,940 | 29.97 | 36.60 | 42.85 |

假定一组往返费用、退出滑点和占资共 1—2 点，高于留存盘口单边价差。中性波动三种情景依次约赚 1,008—1,108 元、亏 196—296 元、亏 940—1,040 元。平盘且隐波回落会亏 766—866 元。沿用同一失效条件，提前退出不再领取到期损益。仅在完整持有到期的假设下，保本约 4,046—4,047，最大损失 4,600—4,700 元，最大收益 10,300—10,400 元。组合保证金抵扣待核，拆腿有额外风险。两种工具初始敏感度不同，不能把一组当作一手等额替代。当前首选仍是等。

## 6. 黄金专题

**眼下黄金同时受高实际利率压制和尾部风险买盘支撑，尚不适合追涨。** [路透截至 11 日纽约 14:03 的报价](https://www.reuters.com/world/india/gold-heads-weekly-loss-firm-dollar-fed-tightening-outlook-2026-12-11/)显示金价盘中触及 3,641 美元后回升，与当日美元回落一致。但美元周线仍升，周内金价表现也没有验证单边避险。实际利率最近可核 2.80%，周内下行却未能扭转金价周弱势，单看一个利率变量会漏掉资金压力。

[世界黄金协会 12 月 3 日披露](https://www.gold.org/goldhub/gold-focus/2026/12/central-bank-gold-buying-marches-october)10 月央行净买约 40 吨，[12 月 8 日报告](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)却显示 11 月全球实物支持黄金 ETF 流出约 16 亿美元，持仓减 21 吨至 4,254 吨。月份不同，不能相减。[CFTC 期货单列数据汇编](https://meltvalue.com/cot-report/gold)与[另一份复核表](https://xoomar.com/markets/cot/gold)显示 8 日 COMEX 管理资金多 124,338、空 25,487，净多 98,851 手，周增 6,557 手。两表同源，无法说明周五增减。避险资金已经参与，若美元重新走强也存在去杠杆风险。

[美股黄金 ETF 波动指标 GVZ](https://fred.stlouisfed.org/series/GVZCLS)10 日 30.90，日升 0.97 点。[沪金二月期权](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/options_SHFE_AU/part-001.json)800 行权价两侧 IV 28.27% 和 27.78%，按[最近结算的 808 档](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/options_surface/part-005.json)两侧 28.17% 和 27.60% 算，局部平值约 27.89%。不把它们接成一条历史序列。用 3—6 个月看涨价差可以减少权利金，代价是截断极端涨幅。[沪金 AU2704、AU2706](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-003.json)末值 803.94、806.08 元/克，外部检索未获得可靠数据以核同期限两腿权利金，不能外推二月 IV 估值。

[CME 微型黄金期货](https://www.cmegroup.com/markets/metals/precious/e-micro-gold)每手 10 盎司，金价反向 100 美元即损失 1,000 美元，另有保证金和汇率风险。黄金看涨配长债看涨同押实际利率下行，若油价反弹推高通胀，长债腿可能亏损。反手做空又暴露于周末突发风险。等下周美元与实际利率同升时黄金仍能守住这次低点，并有更新的 ETF 持仓止跌，再重估中期保险。跌破且资金继续流出则取消。

## 7. AI专题

**芯片公司的现金增量和云厂商的现金余量已经走向不同方向。** 关键风险是设备卖得很快，客户投入的资本却要更久才能收回。下面按各自财季同比，不把两个不同截至日的金额直接合并。单位百万美元，左为上年同期，右为本期。

| 同口径单季 | [英伟达 11 月 17 日业绩，季末 10 月 25 日](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/) | [微软 10 月 28 日业绩，季末 9 月 30 日](https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast/) |
|---|---:|---:|
| 营收 | 57,006 → 115,844 | 77,673 → 92,279 |
| 毛利率 | 73.4% → 74.8% | 69.05% → 67.79% |
| 营业利润 | 36,010 → 77,520 | 37,961 → 45,915 |
| 净利润 | 31,910 → 65,287 | 27,747 → 36,629 |
| 经营现金流 | 23,750 → 48,253 | 45,057 → 58,000 |
| 现金投资 | 1,637 → 4,422，另偿设备等本金 24 → 54 | [固定资产增加](https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm) 19,394 → 39,367 |
| 上述扣除后 | 22,089 → 43,777 | 25,663 → 18,633 |

英伟达经营现金流增加 24,503。净利润增 33,377，应收和存货新增占用分别多 12,469、3,325，其他净项合计补回 6,920。扣完现金投资后仍几乎翻倍，但不能拿出货当收现。[12 月 9 日提交的 10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/0001045810-26-000101-index.htm)中，[客户集中度、管理层讨论及第 4 项控制披露](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)尤其重要。三家直接客户各占营收 14%、11%、11%，不能由此推算最终用户的独立数量。公司披露董事会独立调查仍在进行，管理层认为截至 10 月 25 日披露控制与程序无效，并称经额外程序后报表在重大方面公允列报。前者提高了核查要求，后者也不支持把收入直接认定为虚增。下季应收增速、回款、库存拨备和控制整改需一起看。

微软经营现金流增 12,943。按[季报现金流量表](https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm)，净利增加 8,882，折旧摊销等加回增加 3,597，投资损益调整减少 4,138，递延税调整增加 2,118，其他合计增加 2,484。固定资产现金支出增 19,973，超过整个经营现金流增量，扣后少 7,030。受 OpenAI 投资损益影响，GAAP 净利润增长 32%，公司调整后增长 18%。若下一季度同样的经营现金流要恢复上年同期本表的现金余量，现金投资需压到 32,337，或经营现金流需再增 7,030。现金口径未加尚未付款的租赁投入。

**最强反证是客户确实在扩容，设备正在转成收入。** 英伟达数据中心单季 1,076 亿美元，Vera Rubin 机架开始交付，网络互连随整机部署放量的逻辑成立，但不能把整个[计算与网络分部](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)计成网络收入。[ASML 10 月 14 日报告](https://investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026)三季销售 117 亿欧元、毛利率 57.5%。[供电及散热设备商 Vertiv 10 月 28 日报告](https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/)销售 43.13 亿美元、增长 61%，经营现金 7.94 亿。微软 Azure 营收增 48%，商业 Microsoft 365 云按公司调整口径增 18%。设备、供电、网络和软件都受同一轮机房建设影响。硬件出货早于并网，软件付费留存又晚于开通，不能把五个环节当五次独立终端订单。

[英伟达 11 日收 127.53 美元](https://www.investing.com/equities/nvidia-corp-historical-data)，[微软收 439.91](https://www.investing.com/equities/microsoft-corp-historical-data)，周跌约 8.13% 和 2.24%，另与[英伟达](https://www.stockquote.io/stocks/NVDA/history)、[微软日表](https://www.stockquote.io/stocks/MSFT/history)核对。机械用单季稀释 EPS 2.70、4.92 美元乘四，价格约为该年化数的 11.8 和 22.4 倍，既非过去十二个月也非一致预期。英伟达下一季指引中点收入 1,300 亿美元、毛利率 71.5%，对应毛利约 929.5 亿，较本季 866.76 亿仍增约 7.2%。市场可以同时给增长和毛利率回落定价。没有足够证据把整段周跌归于估值压缩，更不能只据低倍数买入。先看云厂商现金缺口是否收窄及芯片回款能否跟上。缺能隔离这些风险的实证权重，暂不做半导体 ETF 配对。

## 8. 中国股指与公司专题

**减仓速度比升水更有解释力。** 以下现货收益按[权益日线](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)同日比较。期货变化固定为 2612，同名合约取自[11 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_derivatives/part-001.json)、[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_daily/trade_date=2026-12-10/part-e20c1d6e6dd14afe9e30.parquet)、[8 日](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_daily/trade_date=2026-12-08/part-1dfe2b3a1720c3f232fa.parquet)、[4 日](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_daily/trade_date=2026-12-04/part-a7523ba1302d3d4af738.parquet)、[11 月 13 日原始合约表](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/index_derivatives/snapshots/2026-11-13.json)。二十日前屏幕近月还是 2611，这里没有拼接。所有四元组均为 1 / 3 / 5 / 20 个交易日。

| 品种 | 现货收益 % | 2612 收盘变化，点 | 2612 持仓变化，手 |
|---|---|---|---|
| 上证50 / IH | −0.83 / −0.74 / −0.82 / +0.88 | −21.6 / −13.0 / −6.4 / +59.6 | −4,967 / −2,532 / −9,342 / −13,284 |
| 沪深300 / IF | −0.68 / −0.60 / −0.40 / −0.66 | −25.2 / −13.6 / +12.6 / +24.8 | −11,429 / −15,426 / −38,978 / −58,659 |
| 中证500 / IC | −1.14 / −0.56 / +1.12 / +0.33 | −53.2 / −15.0 / +129.8 / +112.8 | −17,793 / −22,345 / −42,992 / −51,579 |
| 中证1000 / IM | −0.84 / −0.63 / +1.09 / −3.48 | −28.4 / −29.4 / +116.4 / −134.2 | −26,947 / −40,377 / −78,325 / −84,997 |

| [11 日分月](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet) | 2612 成交 / 持仓，手 | [2701 减 2612](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_basis_spread/trade_date=2026-12-11/part-91dfdd7f0bcf094cf80a.parquet)，点 | 其余三个月份日增减 / 四个月份合计日增减，手 |
|---|---:|---:|---:|
| IH | 36,480 / 49,883 | −26.0 | +744 / −4,223 |
| IF | 71,132 / 114,681 | −30.6 | +1,906 / −9,523 |
| IC | 102,292 / 119,002 | −67.8 | −3,796 / −21,589 |
| IM | 223,143 / 210,159 | −58.2 | −431 / −27,378 |

同合约二十日基差较[11 月 13 日现货](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_history/part-021.json)和[当月合约原件](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/index_derivatives/snapshots/2026-11-13.json)分别改善 35.08、51.34、91.40、87.15 点。IM2612 同期价格仍少 134.2 点，基差改善不保证多头获利。

16 份合约当日收盘、结算、量、仓均对上，商品仓期减现比率乘 100 再比权益仓百分数。[商品仓修订](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/field_quality/part-001.json)按后续同合约昨结核过部分历史值。[更新时点](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_derivatives/part-006.json)为 12 日 11:04。8、10 日 IF、IH、IC 各四个月份与权益仓仍有 24 处结算差异，停用这些跨仓结算变动。以收盘比较，不把对昨结收益当成对前收。

[IM 的 11 日期指](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_intraday_5m/trade_date=2026-12-11/part-55c34f51c48f276e94b2.parquet)和[现货](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/analysis/index_intraday_5m/trade_date=2026-12-11/part-121c7fdd6bba479af1d5.parquet)最后五分钟分别跌 1.60、9.00 点，基差从 −0.71 变 +6.69。全日减仓，最后五分钟增仓 1,006 手，两者都不能给多空身份。[会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/cffex_member_positions/trade_date=2026-12-11/part-477282881eeae894a320.parquet)IM2612 前二十多空所报变动分别为 −18,551、−23,730 手，符合部分回补，却无法锁定交易动机。对[11 日持仓排名汇总](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/analysis/member_concentration/trade_date=2026-12-11/part-6e639b977992dc590416.parquet)仅核到 15 个合约，缺 IH2701。若把 IM 升水当增量买盘，或者买 IC、卖 IF 追五日风格，两种表达都容易把调样和到期效应当成持续收益。单做近远月也要承受分红与套保需求变动。

### 股指期权还在为哪种风险付款

[商品仓收盘模型](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_radar/part-001.json)和[逐合约两套观测](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_derivatives/part-005.json)为 separate_prices_v3，固定年率 1.5%，按期权平价远期及最接近 50 Delta 的两腿配对。仅取每个到期 14 条报价。下表均用 2612、2701 固定月份，平值为百分数，变化为波动率百分点。比较端来自[10 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_history/part-045.json)、[8 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_history/part-042.json)、[4 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_history/part-039.json)和[11 月 13 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_history/part-021.json)同版记录，按[11 日同版观测](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_history/part-046.json)及[历史索引](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_history/index.json)还原。

| 合约 | 12 月收盘 / 结算 IV | 1 月收盘 / 结算 IV | 12 月收盘 IV 变化，1 / 3 / 5 / 20 日 |
|---|---:|---:|---|
| HO | 11.63 / 11.67 | 13.13 / 13.11 | −1.21 / −1.71 / −1.67 / −2.06 |
| IO | 16.27 / 16.27 | 17.44 / 17.45 | −0.64 / −2.02 / −2.30 / −0.98 |
| MO | 33.20 / 32.79 | 33.20 / 33.21 | −2.09 / −2.48 / −2.79 / +4.16 |

[IO 收盘腿](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_derivatives/part-001.json)和[HO 收盘腿](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_derivatives/part-002.json)都受平值选法影响。以 IO 为例，模型选 3,950，Wind 配对 4,000，不将差异解释成套利。HO2701 在[8 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_history/part-042.json)至[9 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_history/part-043.json)收盘 IV 下降约 0.116 点，结算 IV 却升约 0.179 点，故历史信号只取同基准。

[MO2701 两翼](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_derivatives/part-003.json)购 6500 和沽 5700 的收盘 Delta 约 +0.275、−0.262，在 ±0.05 容差内，购减沽 −5.01 点，两翼平均减平值 +1.49 点。HO2701 两翼 +0.246、−0.258，购减沽 −0.17 点。IO2701 沽约 −0.302，近月 MO 购约 +0.193，均超容差，近月 HO、IO 也缺标准双翼。Wind 同月 MO 的购减沽约 −4.13 点，只作独立口径对照。[Wind 行权价持仓](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/analysis/option_strike_oi_gamma/trade_date=2026-12-11/part-c95a6da20b26c20d5a94.parquet)中 MO2612 的 6500 档两侧合计 18,608/274,116 手，占 6.79%，不能假设为做市商净 Gamma。小盘下行保护仍贵，直接追方向和双买的证据都弱。

### 承接到底有多宽

[日线广度](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/market_breadth/trade_date=2026-12-11/part-28aa17c408dab3471f7b.parquet)为 2,925 涨、2,479 跌、175 平，有效 5,579 家。成交 17,247.15 亿元，较[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet)增 2.74%。[一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/sector_rotation/trade_date=2026-12-11/part-ee857c33d304c63cd304.parquet)20/31 上涨，电子、计算机、通信合计占成交 40.99%，剔除后上涨股的成交额占比升至 50.91%。这些是同一次价格观察，未按指数权重拆贡献点数。

[权益仓 11 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)与[10 日份额](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/etf_flow/trade_date=2026-12-10/part-c1f342987e91011d44f7.parquet)按份额差乘净值，35 只净申购估算 204.13 亿元，前两只[560010](https://www.etf.run/etf/SSE/560010)及[159915](https://www.etf.run/etf/SZSE/159915)占约 54%。事件标记为空，但不能排除所有折算。[商品仓四只参考 ETF](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_derivatives/part-005.json)的原始份额仍等于前值且禁用换算，未作资金证据。以[510300](https://www.etf.run/etf/SSE/510300)为例，补采后份额增加 3.285 亿份，不能将旧快照的零当作反证。[159361](https://www.etf.run/etf/SZSE/159361)和[588080](https://www.etf.run/etf/SSE/588080)的外部逐日表仅可核前一日，剔除两只后仍约 175.43 亿元。12 日 10:37 的[两融修订](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/margin_financing/trade_date=2026-12-11/part-f0bef18125b1f86ec0c2.parquet)与[前日原始逐股余额](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet)可配对的仅沪市 1,682 只同样本融资余额下降 7.41 亿元，深、北待补。两融全市场合计留空。资金证据支持局部承接，对指数广泛走强的支持仍有限。

### 同一行业里，成交最大的两个异常

[数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/chat/radar_stock_candidates.json)。剔除 4 只停牌，5,579 只有效收益中 5,218 只同时有申万一级和当日市值五分组比较。12 月 7—11 日五日收益及相对 4、7—10 日成交额均值可算、当日成交至少一亿元的 2,628 只中，相对两组单日中位数同时超出正负 5 个百分点的正负侧各 99、67 只。各取成交最大一只核查。二者均属计算机和最大市值组。以下金额单位为百万元人民币，合并口径，前三季与上年同期相比，另列单季。

**[电科网安 002268](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/chat/stock_rows/02.csv#L91)，观察技术商业化，暂不追涨。** 周五 24.58 元，+5.04%，分别超行业、市值组 6.15、5.53 个百分点，五日 +45.36%，成交为前五日均值 1.10 倍。[12 月 10 日异常波动公告](https://static.cninfo.com.cn/finalpage/2026-12-10/1225717006.PDF)明确当时抗量子密码新业务尚未产生收入，9 日 22.51 元对应静态市盈率 330.06 倍。固定该分母外推约 360 倍，不能把标准进展直接折成已交付收入。

[10 月 30 日三季报](https://disc.static.szse.cn/disc/disk03/finalpage/2026-10-30/8c9e86c0-f14f-444a-ba96-579504ef93b1.PDF)显示前三季收入 645.79，减少 111.52，成本只降 21.81，毛利减少 89.71。归母亏损 212.66，减亏 0.62，意味着毛利以外净贡献改善约 90.33。归母比扣非好 19.26，含政府补助及金融资产项目等。单三季度归母 −41.66、扣非 −52.62。销售收现多 24.65，采购付款多 280.14，其他现金净项再少 22.25，经营现金流降到 −540.50，扣长期资产购置 46.21 后约 −586.71。若下一轮有可核验收和回款，毛利与收现同时改善，再重估直持。仅有概念催化而采购继续先行，现金压力反而增大。

**[华胜天成 600410](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/chat/stock_rows/05.csv#L422)，不能把报表亏损直接等同主营崩塌。** 周五 25.34 元，−8.95%，两项相对收益 −7.84、−8.46 个百分点，五日 −7.85%，成交 1.21 倍。[11 月 28 日波动公告](https://big5.sse.com.cn/site/cht/www.sse.com.cn/disclosure/listedinfo/announcement/c/new/2026-11-28/600410_20261128_ZYOS.pdf#page=3)只说明当时经营变化和核查情况，无法解释本周五的抛压。

[10 月 30 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-30/1225643798.PDF)前三季收入 3,832.62，增加 660.80，成本增 612.03，毛利仅增 48.78。投资收益多 154.75，公允价值变动收益从 +472.19 到 −170.16。三项合计约 −438.82，归母同比少 617.52，其余费用、税、少数股东等合计约 −178.69。前三季归母 −259.17、扣非 −219.15，但单三季度归母 −14.13、扣非 +78.38。销售收现增 605.72，采购多付 33.45，其他现金净项增 22.97，经营现金流改善 595.24 至 431.15，扣长期资产购置 235.98 后约 195.17。

后者市值约 277.85 亿元，已是前三季收入的 7.25 倍，这里使用未年化的九个月收入，只衡量定价压力。若收入扩张主要来自低毛利设备转售，回款稍慢即可侵蚀现金改善。若下一季扣非盈利延续、回款与毛利额同步增长，我会先上调它的研究优先级。两家均无足够披露拆开同期销量、单价、汇兑和套保净贡献，残差不归给热门业务。行业 ETF 会混入大量不同现金流模式，直接持有又承担估值与事件风险。只想参与大盘修复时，第 5 章的条件期指更合适。

## 9. 未来24小时／7天风险与下一窗口地图

| 北京时间 | 哪项信息会改变判断 |
|---|---|
| 12—13 日 | 周末看实际装运、保险与通航消息。若供应受损同时推高美元和油价，降低权益修复预期。没有可核实增量不追政治标题 |
| 14 日 09:30 起 | 依[中国交易日历](https://www.sse.com.cn/disclosure/dealinstruc/closed/)和[股指交易时段](https://www.cfachina.org/servicesupport/sspz/?type=6)，这是下一国内股指日盘。指数换样和周末跳空可能扭曲第一笔价差，判断以收盘为准 |
| 15 日 06:00 | [甲骨文 12 月 7 日通知](https://investor.oracle.com/investor-news/news-details/2026/Oracle-Sets-the-Date-for-its-Second-Quarter-Fiscal-Year-2027-Earnings-Announcement/)的电话会。若新增云收入仍靠更多前置融资支撑，削弱科技估值缓冲 |
| 15 日 10:00、21:30 | [国家统计局月度数据](https://www.stats.gov.cn/sj/fbrc/bnxxfb/)看工业与消费能否一起改善。[美国 BLS 11 月 PPI](https://www.bls.gov/schedule/2026/12_sched_list.htm)看能源以外成本是否反向抬升。核心压力回升并带动美债和美元走强才改变风险取向 |
| 美国 15、17 日，对应北京当晚至次晨 | [财政部暂定表](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf)列 3、10、30 年券 15 日结算，17 日公告 20 年续发及五年通胀保值债，拍卖在再下一周。留意期限溢价与融资利差，不把公告当成交 |
| 16 日 23:30 及 17—18 日 | [EIA](https://www.eia.gov/petroleum/supply/weekly/schedule.php)核美国油品库存。[日银政策会议](https://www.boj.or.jp/en/mopo/mpmsche_minu/m_ref/mref250731a.pdf)若推动日元急升，防范融资头寸退出。18 日[国内 2612 到期](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)，近月收敛信息价值下降 |

## 10. 最终行动四行

A. 继续空仓，信用和权重股承接尚未同时改善。

B. 榜1 IF2701 等周一广度与现货过关，周二按第 5 章复核后才考虑做多。

C. 继续观察 15 日国内数据、美国生产价格及下一次信用利差。

D. 回避依据 IM 尾盘升水追多和按旧报价买入榜2 IO2701 价差。
