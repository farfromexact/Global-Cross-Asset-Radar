# 全球跨资产 Radar｜美债涨了，谁的融资成本真降了？

北京时间信息截点：2026-12-16 20:53（纽约 07:53 EST）。权益仓 `89e0396b6ea253b31b4e0da8c57d34f92b0d01c0`；商品仓 `e4e3016ed2a8233a3b17f0cf1741eb74505e3550`。公开材料于北京时间 20:54–21:11 检索，只取截点前已可见的信息。下文日期除另注均为 2026 年。

## 1. 结论

**继续空仓。** 未来五个美股交易日，先看美债上涨能否真正降低企业的融资成本。12 月 8→14 日，[十年美债](https://fred.stlouisfed.org/series/DGS10)降 15bp，[美国高收益债有效收益率](https://fred.stlouisfed.org/series/BAMLH0A0HYM2EY)反升 7bp。就算 AI 订单没问题，[甲骨文 ORCL](https://stockanalysis.com/stocks/orcl/history/) 20:52 盘前参考价 110 美元也距财报反应日高点仅 0.29 美元，连假设的往返成本都不够。除非新一期信用数据改善且股价先回到 103.03–104.18 美元，否则不重估这笔多头；常规时段先触及 110.29 或 101.58 都撤销观察。对“不追价”把握较高，对市场下一步方向把握低。

## 2. 全球仪表盘

**短端回落，美元仍强，信用风险的价格没有同步下降。** 美债按美国当地日终，日变对 12/14、周变对 12/8。12/15 财政部动态表未能直接读到整行，采用 [GlobalCharts 名义曲线](https://globalcharts.com/markets/bonds/)及 [Treasury Rate Watch 名义、实际曲线](https://www.treasuryratewatch.com/daily/)转录；前两期以美联储 FRED 的 [2 年](https://fred.stlouisfed.org/series/DGS2)、[5 年](https://fred.stlouisfed.org/series/DGS5)、[30 年](https://fred.stlouisfed.org/series/DGS30)及 [10 年实际](https://fred.stlouisfed.org/series/DFII10)核对。

|12/15 美国利率|水平|日变 / 周变，bp|读法|
|---|---:|---:|---|
|2 / 5 年|4.67% / 4.66%|−5 / −16；−4 / −19|中短端周内降得更多|
|10 / 30 年|4.84% / 5.24%|−2 / −17；0 / −14|30 年当日没跟涨|
|10 年实际 / [盈亏平衡通胀](https://fred.stlouisfed.org/series/T10YIE)|2.77% / 2.07%|−1 / −11；−1 / −6|当周主要是实际利率下行|
|10−2 / 30−2 年|17 / 57bp|+3 / −1；+5 / +2|日陡、周变化小|

[12/9 美联储](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)加息 25bp 至 4%–4.25%；[预测中位数](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)把 2027 年底政策利率从 4.1% 调到 4.6%，并非期货定价。[路透 12/16](https://www.reuters.com/world/china/global-markets-global-markets-2026-12-16/)报道市场已倾向 1 月再加，不把加息本身当意外。[美联储零息 10 年期限溢价模型](https://fred.stlouisfed.org/series/THREEFYTP10)12/8→11 从 89.71 降至 84.74bp，非 15 日实测，不拿它硬拆整周。[财政部 11/2](https://home.treasury.gov/news/press-releases/sb0675/)四季度私人持有可流通债净融资估计 6,180 亿美元，比上次低 100 亿；剔除期初现金较高的影响反高 240 亿，不能说供给压力已经解除。

|资产、时点|水平|日 / 周变化|含义|
|---|---:|---:|---|
|美元指数 DXY、欧元兑美元、美元兑日元，12/16 伦敦早报|106.03、1.07、162.03|+0.11% / +1.32%；−0.03% / −1.16%；+0.17% / +0.81%|美元升值未被美债上涨逆转|
|布伦特原油 2027 年 2 月 BZG27；纽约黄金 2027 年 2 月 GCG27，同上|83.62 美元/桶；3,702 美元/盎司|+0.54% / −6.78%；−0.96% / −2.61%|周比较均用指定合约，金油同跌|
|[标普 500](https://fred.stlouisfed.org/series/SP500) / 纳斯达克 100，12/15 收盘|6,893.46 / 25,728.48|−1.30% / −5.01%；−0.86% / −3.61%|标普 11 板块悉跌，弱势超出芯片|
|[Cboe VIX](https://www.cboe.com/tradable-products/vix) / [ICE MOVE 二手历史表](https://www.investing.com/indices/ice-bofaml-move-historical-data?_pmch=1705915434960)，12/15|25.40 / 92.60|+0.79 / +3.57；+0.24 / −0.91 点|权益与美债隐波没有一起飙升|

汇率、期货、周变和美股板块见 [Libella 12/16 伦敦 07:30 版](https://www.libella-group.com/morning/2026-12-16/)（北京时间 15:30 发布，不是同步成交）；纳指、标普及 VIX 另核 [Wind 跨市字段 aligned](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_screen.json)，源日 12/15。该早报的杠杆指标到 12/14 为历史低分位，只是模型；不能从一次股债反向就推断系统性去杠杆或稳定负相关。

美元政策中点相对[欧央行存款利率 2.50%](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html)、[日本央行隔夜目标约 1.25%](https://www.boj.or.jp/about/press/kaiken_2026/kk261102a.pdf#page=1)有 162.5 / 287.5bp 静态优势；实际套息要扣远期点、基差和事件波动。[12/16 16:30 人民币报价转述](https://finance.stockstar.com/IG2026121600030921.shtml)在岸 6.7149、离岸 6.7199，后者较此前参考弱 154 点，不能同 12/15 不同截点的 Wind 日值硬相减。人民币走弱会缓冲美元油价下跌带给进口成本的降幅，不是境外资金流向的证据。

**中国收盘。** 12/16 15:00，[期货收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_derivatives/part-001.json) 减 [同日现货收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_derivatives/part-005.json)，单位指数点；周变按第 8 章同一合约。[期权收盘年化 IV](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_radar/part-001.json) 用本地模型，非 Wind IV。

|指数 / 12 月期货|现货（日变 / 周变）|期货 / 基差|12 月 / 次年 1 月平值 IV|
|---|---:|---:|---:|
|上证 50 IH2612|2,777.63（−0.01% / −1.63%）|2,770.2 / −7.43|HO 未合格 / 12.88%|
|沪深 300 IF2612|3,995.20（+0.10% / −0.02%）|3,996.0 / +0.80|IO 18.75% / 16.85%|
|中证 500 IC2612|6,562.12（+0.08% / +1.05%）|6,575.0 / +12.88|无同标的股指期权|
|中证 1000 IM2612|6,192.54（−0.05% / +1.25%）|6,201.4 / +8.86|MO 35.40% / 30.85%|

[国债期货 12/16 15:15](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/treasury_futures/part-001.json) TS / TF / T / TL 2703 收于 102.868、107.255、110.695、119.460 元/百元面值，较**昨结** −0.012、+0.010、+0.020、−0.410 点，长端偏弱，不能换算成收益率或与美债等手对冲。[回购仅到 12/15](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/funding/part-001.json)：银行间加权 DR001 / R001 为 1.2336% / 1.2494%，DR007 / R007 为 1.2765% / 1.3130%（日变 −0.46 / −0.66bp，五日 −0.61 / +0.38bp）；上交所收盘 GC001 / GC007 为 0.965% / 1.195%。不同统计不能替代 16 日资金面。

## 3. 当前定价与关键分歧

**第一处：信用利差上升，做空信用债却可能亏钱。** 同一 ICE BofA 指数的[高收益 OAS](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)、[有效收益率](https://fred.stlouisfed.org/series/BAMLH0A0HYM2EY)和[含息总回报](https://fred.stlouisfed.org/series/BAMLHYH0A0HYM2TRIV)均只取已发布的美国日终共同样本，不把指数收益率当新券发行利率。

|美国日期|12/8|12/10|12/11|12/14|
|---|---:|---:|---:|---:|
|高收益 OAS，bp|360|376|380|385|
|有效收益率，%|8.47|8.55|8.56|8.54|
|总回报指数|1,866.62|1,863.02|1,863.28|1,863.49|

8 日起债券总回报 −0.168%；把起点换成 10 日，利差再扩 9bp，收益率却降 1bp、总回报 **+0.025%**。[投资级 OAS](https://fred.stlouisfed.org/series/BAMLC0A0CM)8→14 日只扩 6bp 至 101bp；10→14 日单 [B 级](https://fred.stlouisfed.org/series/BAMLH0A2HYB)扩 11bp，[CCC 及以下](https://fred.stlouisfed.org/series/BAMLH0A3HYC)反收 7bp。更像风险补偿分化，而非信用全面失速。只有利差与指数名义收益率一起回落，才更支持融资改善；两列同源，不能算两票。

那么只空利差？[iShares 利率对冲高收益债 HYGH](https://www.ishares.com/us/products/264544/ishares-interest-rate-hedged-high-yield-bond-etf)与[普通高收益债 HYG](https://www.ishares.com/us/products/239565/ishares-iboxx-high-yield-corporate-bond-etf)12/15 分别收 83.29 / 76.07 美元，30 日中位买卖价差 18 / 1bp；12/14 有效久期 0.03 / 3.15 年。等本金卖空、暂设信用反应相同，利率降约 5.45bp 才抵消前者多花的 17bp 往返跨价成本。两基金 OAS 319.84 / 336.26bp，未必同敏感度；再考虑掉期、借券、补分红和折溢价，不能由 ICE 指数直接推净利，不做。

**第二处：油价跌不等于供给已经安全，去库也不等于需求好。** [IEA 12/11 月报](https://www.iea.org/reports/oil-market-report-december-2026)11 月可观测库存 −3,800 万桶，拆开是水上 −9,500 万、陆上 **+5,700 万**，部分来自在途转上岸。供应环比少 230 万桶/日，海湾出口降至 1,780 万桶/日，陆上库存仍低于战前 4.19 亿桶；但欧洲、新加坡汽油裂解转负，布油近月溢价收窄。若陆上也持续去库、裂解和近月溢价一起回升，才提高供应冲击权重。[路透 20:26](https://www.reuters.com/business/energy/oil-prices-edge-higher-us-inventory-draw-2026-12-16/)布油 / WTI 盘中 84.71 / 77.34 美元/桶，所引 API 美国原油周减 143 万桶并非 EIA 公布值。

[国内 77 品种](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/radar_screen.json)、[同约前收及前结](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/commodity_context.json)中，收盘上涨 / 下跌 / 平盘 45 / 27 / 5，按结算则为 51 / 19 / 7，有 13 个反向；55 个主力有已结束夜盘观察。[上海原油 SC2701 / SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-005.json) 结算 553.3 / 534.7 元/桶，近月溢价由昨结 15.5 扩到 18.6 元；二月从前收 545.5 到[16 日 02:30 最后一根五分钟线](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-020.json) 527.6，日收 538.8，仍跌 1.23%。国内近端偏紧与海外需求走弱可以并存；交割约束、计价汇率与运输时差都阻断直接套利。[美国劳工统计局 12/15](https://www.bls.gov/news.release/archives/ppi_12152026.htm)11 月最终需求 PPI 环比 −0.1%，能源 −6.8%，服务却 +0.5%。只据油价押政策转松，漏掉了服务。

## 4. 统一机会榜

**只有一个值得反推价格的观察对象，没有获准进场的方案。**

|主题、工具与方向|参考价、窗口|逻辑 /25|赔率 /25|催化 /20|价格 /15|拥挤 /15|总分与状态|
|---|---|---|---|---|---|---|---|
|云交付兑现，甲骨文普通股 ORCL 一股多头|12/15 收 108.32 美元；12/16–18 观察，最晚 22 日退出|交付明确、回款待证|现价仅 0.24 倍|财报已公布，信用数据待更|逼近前高|无可靠个股拥挤证据|不计分，仅观察；缺少足以支持胜率和跳空风险的证据|

不以宏观利差代替甲骨文自己的信用风险。这里看的是融资环境会否继续压制估值，盈利兑现另看第 7 章。拿掉 AI 与信用交易，最强替代是以美国长债表达需求走弱；它不依赖云订单，却要对抗服务通胀、再加息和供给，详见下节。

## 5. 最多三张完整研究／交易卡

**ORCL：若利好推动价格直接上涨，恰好不能参与。** [12/15 纽约常规交易时段](https://stockanalysis.com/stocks/orcl/history/)开 103.03、高 110.29、低 101.58、收 108.32 美元，较前收 98.60 涨 9.86%；[第二份历史表](https://www.stockquote.io/stocks/ORCL/history)核到开高低，交易所页面未独立返回完整收盘行。反应日区间只是本次反推的主观边界，并非历史胜率或估值目标。

|项目|只用于检验，不下单|
|---|---|
|先看信用|12/16–18 美股常规时段，用第 3 章 FRED 两列已公开、日期最新且一致的日值，源日不早于 12/15。OAS ≤380bp（回到 11 日）且有效收益率 ≤8.47%（回到 8 日），不符合、异步或未发布均不启用。14 日两项都未过。|
|再看价格|从 16 日常规开盘起，逐笔先碰 110.29 或 101.58 均永久撤销；盘前不算。信用合格后第一根收盘落在 103.03–104.18 的完整 5 分钟线，再看下一笔可成交卖价仍在区间，才重估。须有完整先后记录，不用该根收盘替成交，不追跳空；18 日 15:55 EST 到期。|
|假设退出|全额美元现金一股，无融资、借券、保证金或展期。上测 110.29 退出；跌至 101.58 或信用条件撤回即按下一个可得常规时段价格离场；最晚 12/22 15:45 EST（北京 23 日 04:45）退出。停牌或跳空可越过止损。|

假设每股往返佣金、价差及滑点 0.20 美元，另留最多六天的资金成本预算 0.10 美元，总额 C=0.30；不是实报费率。到时平价退出均亏 0.30。美元口径，不另假定人民币换汇收益。

|假设买价 E|上测净赚|按计划退出净亏|净盈亏比 / 两状态保本率|跌回 98.60 净损益|
|---|---:|---:|---:|---:|
|108.32（前收）|1.67|7.04|0.24 / 80.83%|−10.02|
|110.00（盘前参考）|−0.01|8.72|目标已亏，不适用|−11.70|
|104.18（条件上界）|5.81|2.90|2.00 / 33.30%|−5.88|

要求净利至少两倍计划净损，则 E ≤ (110.29 + 2×101.58)/3 − C。成本翻倍，上界降至 103.88；若用财报前收作跳空退出价，上界仅约 102.20，**低于观察下限 103.03，交集为空**。连最便宜的合格价格也抗不住这项检验。信用改善但股价停在 108.32，或涨破前高后才回落，同样不参与。保本率不含时间退出和跳空，更不是胜率；先计为零新增风险。

**不同驱动的对照：** 假设16 日起持有至 22 日，买一股 20 年以上美国国债 ETF [TLT，12/15 收 82.33 美元](https://stockanalysis.com/etf/tlt/history/)，[iShares](https://www.ishares.com/us/products/239454/ishares-20-year-treasury-bond-etf)12/14 有效久期 15.01 年，SEC 收益率 5.22%。相对假设现金 4.25%，用六天持有收益代理减往返成本 5bp，长端平移 −25 / −10 / 0 / +10 / +25bp，每股净变化约 +3.06 / +1.21 / −0.03 / −1.26 / −3.12 美元。以 +10bp 损失 2.90 美元对齐 ORCL 计划损失，折算 2.295 股，−10bp 只赚 2.77，+25bp 却亏 7.15；这是风险比例，不是整股成交。忽略凸性、曲线变化和折溢价，[12/18 除息、23 日支付](https://www.ishares.com/us/literature/shareholder-letters/isharesandblackrocketfsdistributionschedule.pdf#page=2)，不能再加分红或用裸价判盈亏。利率上冲会同时伤害长债与云股，组合并不保证对冲；相对现金的增量收益基准为零。

## 6. 黄金专题

**实际利率下行尚未带回黄金买盘。** [路透 12/16 20:37](https://www.reuters.com/world/india/gold-slips-fed-rate-hike-bets-2026-12-16/)现货 3,660.95、二月期货 3,680.60 美元/盎司，分别跌 1.2% / 1.5%。与美元升值方向一致，和避险买金、单看实际利率的判断相反；不同收盘截点并非同步回归。

[世界黄金协会 12/8](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)11 月全球实物支持 ETF 流出 16 亿美元、减 21 吨，月底 COMEX 净多折合 471 吨、环比少 89 吨；但[协会 12/14 中国报告](https://www.gold.org/goldhub/gold-focus/2026/12/china-gold-market-update-strong-wholesale-demand-november)称央行当月增 20 吨，12 月前两周中国 ETF 仍小幅流出。长线官方需求与短期投资者撤退可以并存，频率不同，不能相抵。[Cboe 黄金 ETF 隐波 GVZ](https://fred.stlouisfed.org/series/GVZCLS)12/11→14 从 29.47 升至 30.58，不是远月黄金期权 IV。

[沪金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-001.json) 从前收 798.66 经过[16 日 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-003.json) 803.36 到收盘 796.96 元/克，收跌 0.21%，结算 798.28 较昨结却涨 0.31%。[可比七个月份](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/commodity_context.json)合计仅减 301 手，不把主力减 3,707 手当整盘撤资。若美元掉头、实际利率仍低于 12/8 而黄金仍弱，就下调美元解释；若金价转强且周度 ETF 转增，再看三至六个月看涨价差。外部检索未获得可靠的同到期双腿报价或长债期权价格，不能拿二月金价算四月价差。[微型黄金 MGC](https://www.cmegroup.com/markets/microsuite/metals)每手 10 盎司，逆行 100 美元/盎司就损失 1,000 美元，保证金不是上限。反手做空还暴露于供应冲击和美元反转；不买保险也不卖波动。

## 7. AI专题

**甲骨文需要的不是再多一张订单，而是在不重复计算预付款的条件下，让同一笔订单带来更多现金。** [公司 12/14 FY27 二季报及现金支出附表](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/)截至 11/30，以下均为十亿美元。

|单季|上年同期|本期|解释|
|---|---:|---:|---|
|收入 / 营业利润|16.058 / 4.731|22.089 / 7.430|云收入增 6.351，其余合计减 0.320；营业利润率 29.46%→33.64%|
|净利润 / 普通股可得|6.135 / 6.135|4.958 / 4.877|营业利润增 2.699，利息多 0.474、其他非经营收益少 2.330、税多 1.072，另扣优先股股息 0.081；上年含 Ampere 税前一次性收益约 2.7|
|经营现金 / 资本开支|2.066 / 12.033|6.407 / 30.825|自由现金流 −9.967→−24.418，支出增量比经营现金增量多 14.451|

基础设施云收入增 146%，应用云增 10%，传统软件降 4%；得州园区提前交付，收入与支出都可能前移。按 108.32 美元除公司全年非 GAAP 每股收益指引下限 8.10，约 13.37 倍，分母不是已实现利润，更不能当现金回报率。

**反推半年约束。** 前半年经营现金 29.510，资本开支 59.324，自由现金流 −29.814。全年资本开支指引 90–95、净现金支出约 70、下半年自由现金流约 −5，意味着下半年总支出 30.676–35.676，经营现金须 25.676–30.676。若支出回落只是时间差，这个目标并非不可能。

但预付款 P 已在经营现金内。按公司附表，前半年净支出 N=59.324−11.867（P）−4.009（短融净额）+0.011（长期供应商偿付净额）=43.459。下半年 N 需约 26.541。令 F 为资本开支相关净融资流入，则 **经营现金−P−F = 自由现金流+N**，这项检验量须从上半年 13.645 升至约 21.541，增约 58%。若净支出目标不变，只把融资换成客户预付，不能消除差额；若融资转为净偿付，检验量也会上升，所以它不等于经常性利润。

[12/15 SEC 10-Q，附注 1、4](https://www.sec.gov/Archives/edgar/data/1341439/000119312526497485/orcl-20261130.htm)：待退预付款列流动 / 非流动负债 6.5 / 6.8，是余额，不把 13.3 全扣在下半年；供应商额度 15.7，期末未提款，年息 5.50%，限定指定设备，不可直接冲退款。下次核验重点是实际退款、剔除预收后的回款及净融资，不能拿 638 的剩余履约义务顶现金。

**设备交付与客户回报要分开看。** [英伟达 11/17](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx)FY27 三季度数据中心收入 107.6，毛利率 74.8%，下季指引 71%–72%；[同期现金表](https://investor.nvidia.com/files/doc_financials/2027/Q327/Supplemental-Financial-Information-NVDA-2027-Q3.pdf)中经营现金 48.253，减设备与无形资产支出 4.422 后余 43.831，上年同期 22.113。净利 65.287 到经营现金的落差中，应收与存货占用 26.200，其他项净加回 9.166；股权证券购买 15.696 另列，不混进设备投入。[应用材料 11/12](https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-announces-fourth-quarter-and-fiscal-year-2026)财年四季度收入 10.41、经营现金 3.30；[电力与散热商 Vertiv 10/28](https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/)三季度收入 4.313、经营现金 0.794。上游现金兑现并不排除下游融资承压；网络端见下节。若收入兑现而估值下跌，先检验折现率；只有毛利、回款和订单兑现同步转弱才上调基本面恶化权重。没有核准组合权重与期权价格，不拿半导体 ETF 对冲云商退款。

## 8. 中国股指与公司专题

**不能把微盘股弱势直接做成空 IM，也不能把 AI 板块高成交解读为全市场风险偏好回升。** [权益期指 16 行](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/futures_daily/trade_date=2026-12-16/part-bacaca3f57b78a472308.parquet)与[商品仓同日 16 行](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_derivatives/part-001.json)收盘、结算、成交、持仓相符，均源于 Wind，按一次事实计。下表固定 **2026 年 12 月合约**，不接主力连续；对照日分别为[12/15](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_history/part-049.json)、[12/11](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_history/part-046.json)、[12/9](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_history/part-044.json)、[11/18](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_history/part-025.json)，终点[12/16](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_history/part-050.json)，11/18 取当时的次月。价差均为点，涨幅为收对收。

|品种|现货涨幅，1 / 3 / 5 / 20 日 %|期货同窗 %|基差同窗变化|次年 1 月减 12 月|
|---|---|---|---|---:|
|IH|−0.01 / −0.78 / −1.63 / +0.47|−0.02 / −0.82 / −1.40 / +1.43|−0.31 / −0.89 / +6.66 / +25.91|−18.6|
|IF|+0.10 / +0.14 / −0.02 / +0.29|+0.25 / +0.37 / +0.53 / +1.72|+6.12 / +9.15 / +21.84 / +56.16|−34.0|
|IC|+0.08 / +1.16 / +1.05 / +4.46|+0.26 / +1.34 / +1.54 / +6.15|+11.43 / +11.96 / +32.04 / +101.10|−60.2|
|IM|−0.05 / +0.92 / +1.25 / +2.31|+0.03 / +0.96 / +1.59 / +3.57|+5.07 / +2.17 / +20.19 / +74.29|−52.0|

|品种|12 月成交 / 持仓，手|四个到期月合计成交 / 持仓，手|12 月 / 其余三个月份持仓日变|合计持仓日变|
|---|---:|---:|---:|---:|
|IH|24,264 / 32,894|49,237 / 104,223|−6,420 / +5,176|−1,244|
|IF|55,975 / 67,601|123,568 / 300,138|−18,398 / +21,191|+2,793|
|IC|86,268 / 70,213|202,722 / 302,526|−20,892 / +24,142|+3,250|
|IM|170,346 / 133,413|402,538 / 543,733|−27,657 / +35,058|+7,401|

临近 18 日到期，移仓足以让近月和合计方向相反，总持仓并不告诉我们哪方在加仓。中证 1000 今天落后沪深 300 约 0.15 个百分点，五日、二十日却领先 1.27、2.02 个百分点；一月 IM 已较现货低 43.14 点，空它须防贴水收敛，跨期还要分辨预期分红与套保持仓需求。人民币偏弱、TL 偏弱与美国高收益债未明显受益于利率下行，只削弱追多依据，不足以建立反向交易。

**期权：近月更贵这个判断连计时口径都扛不住。** [MO 合约原始行](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_derivatives/part-003.json)、[定价设定](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_derivatives/part-005.json)采用 15:00 收盘、平价远期、固定假设利率 1.5%、Black-76，12/15 与 16 均为 separate_prices_v3。每月样本各 14 腿，12 月 / 1 月平值同为 6200，隐波日变 +0.08 / −0.61 个百分点；25Δ 认购与认沽分别为 6300 / 6100（+0.272 / −0.276）、6500 / 5800（+0.275 / −0.254）。认购减认沽 RR 为 −0.96 / −2.98，双翼均值减平值 BF 为 +0.85 / +0.92 个百分点。昨日近月双翼不合格，远月认购从 6600 换档，不作固定腿资金解读。12 月 6500 样本合计持仓 15,541 / 87,917 手，绝对 Gamma 峰在 6200，均不代表净方向。HO 近月平值认购 Δ 0.740 不合格；IO 近月 25Δ 认购偏差 0.079，均不强补。

[权益 Wind 曲面](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/options_surface/trade_date=2026-12-16/part-988ec39f1cb6b1edae63.parquet)同价位 MO 近远 IV 为 28.82% / 30.01%，与模型 35.40% / 30.85% 排序相反。保持总方差近似不变，把 2 / 30 天改成 3 / 31 天，按 √(旧天数/新天数) 已变成 28.90% / 30.35%；这并非断言 Wind 算法。两仓重合 84 腿价格量仓相符，但权益中金所 764 腿无有效双边盘口，不把模型差当跨月套利。

**成交集中在哪？** [数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_stock_candidates.json)，16:31:30 前取得报价，computed、matched。8 个 CSV 共 5,582 个不同代码，去 6 家停牌，5,576 家有效，上涨 / 下跌 / 平盘 1,513 / 3,944 / 119。上涨仅 27.13%，却占总成交 14,107.79 亿元的 52.39%；剔除中际旭创还有 51.68%，剔除电子和通信则仅 1,150/4,959 上涨、成交占比 45.04%。效应在两行业，不只一家公司；不能把成交额当净流入。[成分交集与资金覆盖](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_screen.json)显示市值后千名与真实中证 1000 交集为零，前者上涨率 13.64%（997 家有效），后者 37.40%；当日 ETF 份额净值同配 0/35，融资余额同样本 0，不能读作净流量为零。

按[11 日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、共同留样、[14 日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)，固定[16 日行情](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-16/part-cb7d044bc2b736580bb7.parquet)，沪深 300 上涨 115/300、107/270、121/300，上涨股成交占比 57.96% / 58.87% / 58.62%；中证 1000 分别 367/1,000、327/900、374/1,000，占 56.64% / 55.99% / 55.82%。换名单不翻转，但共同留样再剔除通信、电子，沪深 300 的上涨家数占比仍较高（76/222 对 243/778），上涨股成交占比却变成 **46.51% 对 52.78%**。对冲用哪一个指数，取决于要隔离这两个行业还是保留它们，不能只看总广度。

按当日申万一级、正市值五等分组分别比中位数，两组均可比 5,216 家。再要求 12/10–16 五日收益、对前五日均额的倍数有效及成交至少 1 亿元，余 2,373 家；当日较两组同时强 / 弱至少 5 个百分点命中 123 / 61 家。各取成交额第一名核查，不做全市场财报审计。

- [中际旭创 300308.SZ](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/stock_rows/03.csv#L383) 445 元，日涨 6.41%，超通信 / 大市值组 6.14 / 6.80 个百分点，五日 +10.01%，成交 206.26 亿元、前五日均额的 1.43 倍。[深交所 10/30 三季报，第 2–5、11–13 页](https://disc.static.szse.cn/disc/disk03/finalpage/2026-10-30/69b9a643-5429-4811-90b8-1e90f6b02bbd.PDF)前三季收入 695.47 亿元、成本 372.81 亿，毛利率 46.39%；合并净利 240.95 亿扣少数股东 18.57 亿，归母 222.38 亿、扣非 221.10 亿。三季度归母 85.87 亿、扣非 90.18 亿，非经常性净影响 −4.31 亿，不再另扣公允价值项。经营现金 54.55→80.08 亿：销售收款多 354.11 亿、采购付现多 323.28 亿，退税多 32.39 亿，职工和税费支出多 8.29、25.43 亿，其他收支合计净减 3.96 亿（四舍五入）。购建长期资产支出 91.61 亿，经营现金扣此项由 +38.40 转 −11.52 亿。应收、存货、预付增量减应付增量约 170.14 亿，是备料及回款占用线索，不是现金流量表调节项。若交付延后，锁料会从保障供货变成占款。[12/15 澄清](https://static.cninfo.com.cn/finalpage/2026-12-15/1225726724.PDF)不等于订单指引。以 A 股价乘[12/4 注销后股本 1,172,256,578 股](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1207/2026120701567_c.pdf#page=2)，统一折算市值 5,216.54 亿，若分别要求全年归母 17 / 15 倍，四季度要赚 84.48 / 125.39 亿；不是 A、H 分别计价的公允市值。前者只需接近三季度，后者需显著提速；等出货与回款一起改善。直接持有最贴近订单，但行业 ETF 稀释个股兑现、期指只给市场敞口，目前均不追。
- [常山北明 000158.SZ](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/stock_rows/01.csv#L59) 20.39 元，日跌 10.02%，相对计算机 / 大市值组 −9.89 / −9.63 个百分点，五日 −19.25%，成交 64.92 亿元、前五日均额的 0.70 倍。[10/28 三季报](https://static.cninfo.com.cn/finalpage/2026-10-28/1225628746.PDF)前三季归母 −1.55 亿、扣非 −1.67 亿，经营现金 −10.77→−17.55 亿，收款少 10.90 亿、采购少付 2.00 亿、其余净改善 2.12 亿。[12/5 公告](https://static.cninfo.com.cn/finalpage/2026-12-05/1225708933.PDF)的 2.30% 指昇腾服务器采购占比，不是收入或毛利。需可核订单利润与收款，不抄底也不把亏损直接变成做空理由。两家均无合格新仓。

## 9. 未来24小时／7天风险与下一窗口地图

**美国零售早于正股开盘，能源数据则在开盘后。** 以下均为北京时间，冬令时纽约慢 13 小时。预期缺可靠数值时只列会改变判断的结果。

- 12/16 20:53，纽约 07:53，[NYSE Arca 早盘](https://www.nyse.com/trade/hours-calendars)尚余 97 分钟；ORCL 只看纽约 16 日 09:30–16:00，即北京 22:30–次日 05:00。即便信用已先公布合格，最早也要 22:35 后再取下一报价。美盘前高开可能先消灭候选。[微型金时段](https://futuresspecs.com/mgc/)仍在交易，到北京 17 日 06:00 休市一小时；[上期所黄金及原油](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)今晚 20:55 开始申报，21:00–02:30 连续交易，归 17 日。
- 16 日 21:30 [美国人口普查局零售](https://www.census.gov/economic-indicators/calendar-listview-2026.html)，强需求伴短端抬升不追久期；弱需求若同时扩大信用利差，不能当云股利好。23:30 [EIA 周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)，原油下降但成品油增加，仍不确认终端短缺。
- 17 日 09:30 中国股指与国债期货恢复连续交易，分别至 15:00 / 15:15，18 日股指 12 月合约到期，优先看远月和真实成分，而非近月减仓。[中金所休市公告转载](https://news.bjd.com.cn/2025/12/17/11469627.shtml)及[经纪商时段表](https://www.cjfco.com.cn/m/h5/views/h5customerservice/h5tradingguide/h5jyxz/index.html)。
- 17 日 [英国央行](https://www.bankofengland.co.uk/monetary-policy/upcoming-mpc-dates/)与 21:15 [欧洲央行](https://www.ecb.europa.eu/press/calendars/weekly/html/index.en.html)，18 日 [日本央行会议结束](https://www.boj.or.jp/mopo/mpmsche_minu/m_ref/mref250731a.pdf#page=1)，不预设日银分钟。市场已有收紧预期，若实际指引比预期更紧但美元仍涨，避险解释增强。18 日 06:30 [美光财报电话会](https://investors.micron.com/news/press-release/2026/Micron-Technology-to-Report-Fiscal-First-Quarter-Results-on-December-17-2026/default.aspx)，区分存储报价强与客户延后接货。
- [美国财政部 11/4 融资计划](https://home.treasury.gov/news/press-releases/sb0678)与[暂定日历](https://home.treasury.gov/system/files/221/Tentative-Auction-Schedule.pdf#page=1)：当地 17 日拟公告，22 日 20 年债续发计划 130 亿美元，按通常纽约 13:00 在北京 23 日约 02:00 观察；若高于发行前收益率且长端走弱，不把弱增长自动变成债券收益。当地 23 日五年 TIPS 计划 240 亿美元，及北京 23 日 21:30 [美国 PCE 与三季度 GDP 终值](https://www.bea.gov/news/schedule/)均在严格七天窗外，不作持仓理由。

## 10. 最终行动四行

A. 继续空仓，债券上涨未带来明确的信用缓和，云股的好消息已先反映在股价上。  
B. ORCL 仅按第 5 章先等信用、再看 103.03–104.18 美元，先触任一边界即撤销，符合也只重估。  
C. 今晚 21:30 看美国零售，23:30 核能源库存结构，信用等同日两列实际公布。  
D. 不追云股，不直接空高收益债，也不按单一模型的波动率倒挂卖近月 MO。

