<!-- radar:global -->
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

<!-- radar:commodities -->
# 商品 Radar｜欧线涨价要兑现多少，才撑得住 12 月合约？

北京时间截点：2026-12-16 20:53。商品仓 China-Commodities-Engine 固定提交 `e4e3016ed2a8233a3b17f0cf1741eb74505e3550`（16:37:57）。公开资料于北京时间 20:56–21:06 回查，只取截点前已发布的信息，不含今晚新盘。

## 1. 一句话结论

**继续空仓。** [欧线首期定盘](https://www.sse.net.cn/index/scfisTrace)已知，但 [EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-004.json) 空头要在末次定盘前就等到大部分溢价消失；12 月 21 日只重算，不凭一个偏弱读数开仓。

## 2. 数据质量与覆盖数表

能看清涨跌和换月，却不能把一个月的流动性或另一个月的交割价借过来。

|范围|能确认的事实|判断边界|
|---|---|---|
|[12 月 16 日日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/radar_screen.json)、[合约明细](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/index.json)|15:00 收市，16:31 期货、16:37 汇总；77 个品种、806 份合约，按同一合约算收益。黑色建材 10、有色贵金属 14、能源化工含航运 26、新能源 3、农牧油脂 14、软商品等 10|7 个主力变更，13 组近次配对变化；5 日比较不是连主收益|
|[相邻交易日](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/commodity_context.json)、[15 日修订快照](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/snapshots/2026-12-15.json)|20 增、20 退；786 个共同合约的昨结和持仓增量均对上。15 日 17:01:44 版本 PS2704、LC2705 有原始零值标记，但有效结算已是 32,170、84,720|[字段核验](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/field_quality/part-001.json)中 16 日结算没有下一日昨结可比，不等于缺失；不把修订值倒填到当时盘中|
|[归 16 日夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-001.json)|15 日晚至 16 日凌晨，08:19 汇总；513 份有成交、293 份记无夜间成交；主力 55 个有价、22 个无价|用最后有成交的已完成 5 分钟线，不称官方夜收；无夜间持仓，不分解多空|
|[期权抽样](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_quality/part-001.json)|16 日 16:32；64/64 个计划品种，452 份均有源日，有成交 339、零成交 113、成交量未知 0|有报价不等于同步，且 54 份的到期日有疑，见第 8 章|
|产业和海外|12 月 14 日离港结算指数、11 日订舱与硅料周度资料、11 月马棕月报、12 月美国能源展望|下文分别标明，预报不是实绩，报价不是交割价|

## 3. 商品仪表盘

新能源三项结算齐涨，持仓方向却分裂：多晶硅各月合计增仓，工业硅反而大减。以下是 16 日主力，价格为人民币元/吨，黄金元/克、原油元/桶、集运指数点；收涨对前收，结涨对昨结，5 日对 12 月 9 日同月结算。持仓变化单位手，末列为主力 / 两日共有月份合计。[收盘与持仓](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/commodity_context.json)；[五日算法](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-001.json)及[同月历史](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-010.json)。

|板块／品种|合约|收 / 结|收涨 %|结涨 %|5 日结涨 %|持仓变化|
|---|---|---:|---:|---:|---:|---:|
|航运 欧线|[EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-011.json)|3749 / 3700.5|2.08|1.54|9.37|−21 / +925|
|能源 原油|[SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-005.json)|538.8 / 534.7|−1.23|−1.67|−7.75|+2202 / +801|
|燃料油|[FU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-013.json)|3439 / 3408|−1.49|−2.41|−11.09|+7967 / +1181|
|化工 苯乙烯|[EB2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-007.json)|8417 / 8359|0.86|0.92|−2.92|+14781 / +7156|
|新能源 多晶硅|[PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-011.json)|33460 / 33735|3.59|4.86|10.62|+16086 / +22587|
|碳酸锂|LC2705|89220 / 88020|4.77|3.90|5.19|+23413 / +5440|
|工业硅|[SI2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-012.json)|8415 / 8365|2.12|2.20|0.36|−34188 / −88283|
|黑色 焦煤|[JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-006.json)|1384 / 1373.5|1.95|2.39|2.01|+37545 / −759|
|螺纹钢|[RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-014.json)|2961 / 2963|0.41|0.75|−1.95|−24114 / −45996|
|有色 铜|[CU2701](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-002.json)|91500 / 90700|1.67|1.13|−3.24|−10170 / −13036|
|贵金属 黄金|[AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-001.json)|796.96 / 798.28|−0.21|0.31|−1.52|−3707 / −301|
|油脂 棕榈油|[P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-007.json)|9058 / 8945|1.86|0.81|3.76|+40575 / +37846|
|豆油|[Y2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-008.json)|8186 / 8148|−0.13|−1.01|−1.15|+26952 / +15861|
|特色农品 红枣|[CJ705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/report/part-016.json)|5180 / 5180|−1.05|−1.99|−6.41|+9844 / +15837|

[逐品种复算](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/commodity_context.json)：收盘口径 45 涨、27 跌、5 平，结算 51 涨、19 跌、7 平；严格反号 13/77，至少一项为零 7、缺失 0。主力持仓 49 增、23 减、5 平，可比月合计 35 增、37 减、5 平；反号 22/77，含零 5、缺失 0。苯乙烯原主力 EB2701 减 4,298 手；焦煤虽没换主，JM2701 减 43,760 手，不能把五月增仓当成全市场新多。欧线增量有 901 手在三月，不在一月。

夜盘把方向改写了几次。下表为前收 → 夜末 → 日收，括号为两段增量，最后一列是夜末相对前收 / 前结。时间为北京当地日期。

|合约与夜末时点|价格路径|夜末变化 %|
|---|---|---:|
|[SC2702，16 日 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-020.json)|545.5 → 527.6 → 538.8（−17.9、+11.2）|−3.28 / −2.98|
|[AU2702，16 日 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-003.json)|798.66 → 803.36 → 796.96（+4.70、−6.40）|+0.59 / +0.95|
|[JM2705，15 日 23:00](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-010.json)|1357.5 → 1358.5 → 1384（+1、+25.5）|+0.07 / +1.27|
|[EB2702，15 日 23:00](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-006.json)|8345 → 8309 → 8417（−36、+108）|−0.43 / +0.31|

黄金夜涨日吐，结算上涨掩盖收盘下跌；苯乙烯连夜盘的涨跌方向都取决于参照。原油两个基准均跌，但多数跌幅已在日盘收复。

## 4. 当前供需与合约定价的分歧

**12 月空头赌的是涨价兑现不够快，而不是运费下跌。** [上期能源标准合约（2 月 10 日）](https://www.shfe.com.cn/regulation/ineregulation/businessmethods/others/202308/t20230811_800624.html)、[交割细则第 218 条（7 月 25 日版）](https://www.shfe.com.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)与[上海航交所发布日历（2025 年 12 月 5 日）](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)确定，正常发布下 EC2612 于 12 月 28 日现金交割，按当日及之前两次指数的均值。[编制说明](https://en.sse.net.cn/indices/intro_scfistt.htm)按上海**实际离港**周采样，周一 15:05 发布。

- [EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-004.json) 16 日收、结均 2,834 点；[12 月 14 日实值](https://www.sse.net.cn/index/scfisTrace) 2,497。设 21 日公布 X（14–20 日离港）、28 日公布 Y（21–27 日离港）。交割锚 F＝(2,497＋X＋Y)/3。忽略成本与风险溢价，X＋Y 须达 6,005，平均 **3,002.5**；等速路径每周要涨 12.94%。按最近一周 2,497/2,268.80 的未取整比例连涨两期，F 仅 2,756.57，但这不是预测。
- **转化速度不稳定。** [上航交所周报 12 月 4 日](https://finance.sina.com.cn/roll/2026-12-05/doc-inkazwav4784797.shtml)和[11 日](https://finance.sina.com.cn/roll/2026-12-12/doc-inkcvtyv5949457.shtml)（新浪次日转载）：欧线 20/40 尺即期运价周增分别 7.7%/8.5%、13.2%/15.9%；紧接的周一结算指数从 2,190.87 到 2,268.80 再到 2,497，周增 3.56%、10.06%。结算涨幅与同周两种订舱涨幅的比值从 42%–46% 跳到 63%–76%。船期和箱型不同，不是固定传导系数。
- **反证：提价覆盖末周。** MSC 远东至北欧 20/40 尺公告价从[11 月 11 日公布、12 月1–14 日](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-nwc-mediterranean-and-black-sea)的 3,220/4,600 美元升至[11 月 25 日公布、12 月 15–31 日](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-north-europe-mediterranean-and-black-sea)的 3,920/5,600 美元，均涨 21.74%。X 跨越生效日，Y 整周覆盖。只作比例压力：若 Y 比 2,497 高同样幅度，即 3,039.83，而不是在 X 上再涨一遍，则 X 为 2,700–2,730 时 F 为 2,745.61–2,755.61。即使无退出溢价，目标 2,750 也要求 X≤2,713.17。单家挂牌不等于提单；[Drewry 12 月 10 日](https://www.drewry.co.uk/maritime-research-opinion-browser/world-container-index-assessed-by-drewry)上海至鹿特丹 40 尺现货涨 6% 至 4,244 美元，并提示欧洲拥堵，美元价不能直换点数。

## 5. 产业链图

**航运｜订舱涨幅 → 离港结算 → 分月定价。** [EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-004.json) 收 3,749，比十二月贵 915 点；[达飞 12 月 15 日](https://www.cma-cgm.com/news/5737/fak-rates-from-asia-to-north-europe?cat=prices-surcharges)亚洲至北欧 4,050/7,000 美元从明年 1 月 1 日装船生效，不能进入十二月；[同日旺季附加费](https://www.cma-cgm.com/news/5736/pss-from-asia-to-north-europe?cat=prices-surcharges)只适用于有效期超过 30 天的协议，中国出运还可能已含在海运费里。不能再给每个现货箱加 1,000 美元/TEU。一月更活跃，却不是十二月错价的替身。

**光伏｜减产预期 → 库存 → 利润。** [Wind 仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-018.json)按品种原生单位，15→16 日多晶硅 10,940→11,280（+340），工业硅 3,977 不变，碳酸锂 12,846→10,407（−2,439）；不是全产业库存，未换算成吨。[PS2701/04](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-011.json) 收 35,065/33,460，差 1,605 元/吨。[Mysteel 12 月 11 日](https://list1.mysteel.com/zhishi/djglsc.html)N 型致密料均价、现金和生产成本为 36、34.1、42.6 元/公斤。四月期货比这条旧现金成本线还低 640 元/吨，能解释减产预期，不能当同质基差或价格底。

[大全能源 10 月 28 日三季报第 6 页](https://static.cninfo.com.cn/finalpage/2026-10-28/1225630951.PDF#page=6)是反例：三季度产 53,469 吨、销 46,910 吨，产销差仍为 +6,559 吨；按不含税均价 27.75 减单位现金成本 31.56，乘实际销量约 −1.79 亿元，改用单位销售成本 39.76 则约 −5.63 亿元。是产品价差，不等于现金流或归母净亏 4.11 亿元，后者还受存货减值影响。按公司四季度产量指引 3.5 万–4.5 万吨，若销量不变才可能消化约 1,910–11,910 吨；销量低于当季产量则重新累积。等成交、去库同时出现，不追四月。

**能源｜远期累库与眼前缺货可以共存。** [EIA 12 月展望第 5 页](https://www.eia.gov/outlooks/steo/archives/dec26.pdf#page=5)估计四季度全球日均累库超 120 万桶，运输受阻仍可抬高近端。[SC2701/02](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-005.json) 昨收 560/545.5，[02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-020.json) 547.4/527.6，今收 555.9/538.8；一减二从 14.5→19.8→17.1 元/桶。Wind 仓单 3,181,000 不变。近月减仓 3,109 手，二月增 2,202 手，换月也可扭曲曲线；等近差收窄且进口到货改善，不能看见远月跌就追空近月。

**油脂｜减产并未变成去库。** [马棕局 11 月表](https://bepi.mpob.gov.my/stat/web_report1.php?val=202675&val1=11)（[12 月 10 日已见披露](https://www.citicsf.com/e-futures/content/000508/827435)）：产量环比少 274,134 吨，出口少 280,921 吨，总库存反增 78,491 至 3,701,181 吨。其他流量不变，要止住同等累库，月出口需从 1,431,132 增至 1,509,623 吨。[P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-007.json) 减 [Y2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-008.json) 收盘差 872 元/吨，前收差 696；国内仓单棕油 1,901 不变、豆油 24,910→21,910。产地高库存不等于中国可交割货充足，缺同船期到岸成本和港库验证，不押价差继续扩张。

## 6. 统一机会榜

两项只观察。比较窗口为 12 月 22–25 日，16 日 15:00 收盘参考。

|研究顺序及方向|参考点位|逻辑 / 赔率 / 催化 / 价格 / 拥挤|总分与取舍|
|---|---:|---|---|
|1. 空 EC2612 一手|2,834|三期均值 / 收敛待证 / 21 日定盘 / 门槛高 / 量 205|不评分：两种涨价传导已令目标翻转，当前不建仓|
|2. 空 EC2701 一手|3,749|回吐预期 / 止损过窄 / 十二月数据仅间接相关 / 一月新运价尚待兑现 / 日量 12,838|不评分：没有同期限下行锚，不替代近月|

价、差同源，船公司提价不是看空证据；空仓损益为零，无追保。

## 7. 最多三张完整研究／交易卡

### EC2612：为什么算得出赔率，仍撤回开仓方案

**仅作压力算例。**[15 日](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/snapshots/2026-12-15.json)收 2,853.5、结 2,852；[16 日](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-004.json)收/结均为 2,834，分别跌 0.68%/0.63%，持仓减 29 至 1,033 手。

假定 21 日 15:05 正常公布 X＝2,700–2,730（周增约 8.1%–9.3%，较上一期放慢），22 日 09:00 起首次可核的连续竞价双边盘，一手可卖 E＝2,820–2,834。以 16 日高点 2,850.5 附近的 2,850 为主观风险线，目标 2,750，最迟 25 日收市前买回；先触及风险线就退出，不滚月、不等 28 日。数据修正、样本延期、成本超限、不同步或无法退出均取消推演，X 与 E 尚未发生；日线不证明成交顺序。

 按 Y＝1.10X，F＝2,722.33–2,743.33；相对 F 的入场溢价 76.67–111.67 点。若 25 日买回价为 F＋b，要见 2,750，须满足 **2.10X＋3b≤5,753**。X＝2,730 时只能剩 6.67 点溢价；四个端点所需压缩比例 (E−2,750)/(E−F) 为 71.67%–92.65%。25 日连周末离港数据都没有。末周涨幅改为 11%，即使 b＝0，X 上限也降至 2,726.54；若 X＝2,730，F＝2,752.43。反过来，X 弱、期货立即跟跌到 2,800，方向对却已经没有入场余地。

每点 50 元、每跳 0.5 点。参照[海证期货 2024 年 8 月 22 日费率通知](https://hicend.com.cn/h5/CommonArticleDetail/12093)，普通开平各万六、平今万十二，按约 2,820 点隔夜往返约 169 元，日内约 254 元。取手续费预留 260、退出冲击等 200、资金占用 40，合计 **500 元/手＝10 点**，并非实报。空头净额＝50×(E−买回价−10)。人民币计价，不换月。

|卖价情景|目标 2,750|时间退出示例 2,800|风险线 2,850|跳至 2,900|净盈亏比 / 两态保本率|
|---|---:|---:|---:|---:|---:|
|2,834 仅当前参考|+3,700|+1,200|−1,300|−3,800|2.85 / 26%|
|2,820 确认后假设|+3,000|+500|−2,000|−4,500|1.50 / 40%|

2,820 空、2,815 平仍亏 250 元；用 1.5 倍主观盈亏比要求，往返成本 c 点时 E≥2,810＋c。15 点成本把区间压至 2,825–2,834，超过 24 点则为空；保本率不代表真实胜率。若仅剩 20 点溢价、X＝2,730 且 Y 涨 10%，估算买回约 2,763.5，按 2,820 只净赚 2,325 元，盈亏比降至 1.16；若能卖到 2,834，仍净赚 3,025 元，相当于计划净损 1,300 元的 2.33 倍。目标未触及不等于没有赔率；撤回是因为高卖价、提前收敛和顺利退出三者同时出现尚缺依据。

[上期能源 9 月 21 日通知](https://www.shfe.com.cn/publicnotice/notice/202609/t20260921_833507.html)与[12 月 16 日 Wind 原始参数](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/contract_meta/part-005.json)支持用 20% 限幅、22% 保证金做压力；[兴证期货 11 月 27 日表](https://www.xzfutures.com/article/10126883/index.html)列 23 日结算起交易所提至 30%。2,820 点不动，占用从 31,020 升至 42,300 元，实际可能更高。若以 2,820 为基数连续上冲 20% 一次、两次，毛损约 28,200、62,040 元；第二次按 30% 另需保证金约 60,912 元。情景忽略扩板和取整，风险线不保证能平。

**更活跃的替代也不够好。** 同四日窗口空一手 EC2701，以 3,749 作比较、成本 12 点（同费率更高名义与冲击预留），想把计划净损也限在 2,000 元，反向只能走 28 点至 3,777，远小于[同月结算波动](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-011.json)折算的日尺度约 76 点。若回到本日结算 3,700.5 净赚 1,825 元，回前结 3,644.5 才有 4,625 元；不动则亏 600 元，跳涨 100 点亏 5,600 元。十二月离港走弱并不保证一月回前结，两笔空头还会同受港口拥堵冲击，不叠加。

## 8. 商品期权专项

**有成交的样本都有 IV，不等于都能用于定价。** [Wind 抽样质量](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_quality/part-001.json)与[逐系列选择记录](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_index/part-001.json)分开看，三项顺序始终是 IV、Delta、Gamma。

|范围|分母|IV|Delta|Gamma|
|---|---:|---:|---:|---:|
|全部抽样|452|339|436|436|
|有成交|339|339|339|339|
|剔除下述日历疑点后全部|398|287|382|382|
|剔除后有成交|287|287|287|287|

[郑商所 703 系列](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/report/part-024.json)及[尿素](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/report/part-025.json)共 10 个品种，FG、MA、OI、PK、RM、SF、SH、SM、TA、UR 分别 6、8、8、4、10、2、6、2、4、4 份，都写 2027 年 2 月 11 日到期，其中 52 份有成交。该日落在[国务院 11 月 5 日公布的春节假期](https://chinajob.mohrss.gov.cn/h5/c/2026-11-09/635850.shtml)。保留行情，暂停这些系列的期限和希腊值判断，待交易所逐合约日历，不自行改期。其余 398 份也仅排除了这一处冲突。原样本里 414 份曾有双边报价，不是同一时刻的可成交组合。

**原油方向即使看对，也可能付掉全部波动收益。** [SC2702 期权](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_INE_SC/part-001.json)以 1 月 13 日为样本到期，符合[上期能源合约](https://www.shfe.com.cn/upload/20210810/1628562594419.pdf)交割前月倒数第 13 个交易日的常规推算。530 认购/认沽各一手，收价 29.45/20.20，结算 30.05/25.35，合计分别为 49.65/55.40 元每桶；最后盘口时点分别 14:59:54 和 14:59:04，不能当同步净价。Wind IV 41.58%/41.22%，简单均值 41.40%，高于[同合约 20 日结算收益年化波动](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-012.json) 33.21%。后者是过去的样本标准差乘 √252，不是未来一个月的承诺。按绝对 Delta 在 0.20–0.30 的筛选容差，580 购 +0.2805、495 沽 −0.2231，购减沽 IV 为 41.19%−43.18%＝−1.99 波动率点。单到期、非插值，不能推期限斜率或净 Gamma。

若只研究至 12 月 23 日，以期货收盘 538.8、执行价 530、剩余 28→21 个自然日、零利率和共同波动率作 Black-76 重估。忽略美式提前行权及偏斜，起始模型合计 49.37 元/桶。下表为两腿理论合价相对该起点的变化，未扣摩擦；不是拿模型平仓价减异步收价。每组对应 1,000 桶。

|标的变动|IV 31.4%|IV 41.4%|IV 51.4%|
|---|---:|---:|---:|
|跌 10%|+0.17|+5.91|+12.93|
|不变|−16.50|−6.46|+3.64|
|涨 10%|+15.88|+20.57|+27.01|

若油价跌 10% 而 IV 回落 10 点，往返摩擦超过 0.17 元/桶就吃尽理论收益。改用期货不付时间价值，却承担供应中断跳空；卖跨式则暴露双侧尾部。单独看持到期的内在价值，若假设能付 49.65 元，未扣费两端为 480.35 和 579.65，不代表七天退出边界。

[多晶硅 PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_GFEX_PS/part-001.json)只见 3 月 5 日一组到期，符合[广期所说明第 55 问](https://www.gfex.com.cn/gfex/djgcpjt/202412/8d772a1c60c7412fa9de15ed228db70c/files/52ded080cb7640d8bc2a969f17ee7dbd.pdf#page=37)的常规日期。33,500 购沽 IV 32.31%/35.19%，均值 33.75%，对[过去 20 日](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-010.json) 32.10%；38,000 购和 31,000 沽 Delta +0.2622/−0.2911，同一容差内购减沽 +3.23 点。但两翼日量仅 23/28 手，平值两腿收价合计 4,086、结算合计 4,590 元/吨，差 504 元；报价口径的影响太大，不根据两翼高低追买看涨。

## 9. 下一合法交易窗口风险地图

[上期所交易时间](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)与[2026 休市安排](https://www.shfe.com.cn/services/calenderandholidays/holiday/)显示，截点时 16 日 15:00 日盘已结束，今晚 20:55 起夜盘集合申报，21:00 起连续交易归 17 日；燃料油至 23:00、铜至 01:00、原油和黄金至 02:30。**欧线没有夜盘**，最早 17 日 08:55 集合申报、09:00 连续交易。21 日 X 公布时也已收市，首个连续竞价判断点是 22 日 09:00，不能按 21 日收盘成交。

[上期所 11 月 24 日公布的 12 月做市安排](https://www.shfe.com.cn/services/trading/marketmaker/202611/t20261124_834194.html)只列 EC2701/03/04、SC2702–06，不含 EC2612 和 SC2701。不代表后两者无人报价，但近月退出风险相同，不能拿远月盘口替代。达飞公告早于本日日盘，不能再当夜间新增利多。日盘后至截点，同口径新离港结算及可直接折算 SC 到岸价的境外同步报价，外部检索未获得可靠数据。

## 10. 未来24小时／7天事件

- **16 日 23:30**：[EIA 周度石油报告](https://www.eia.gov/petroleum/supply/weekly/schedule.php)按美国东部标准时间周三 10:30 换算。若商业原油与成品油同增且国内近差收窄，才更支持弱势延续；单周美国累库不能替代中国到港。
- **17 日 21:30 常规时点**：[美国农业部出口销售](https://apps.fas.usda.gov/info/factsheets/expsls.pdf#page=2)周四美东 08:30。若美豆对华净售增加，仍须用装船和中国压榨确认，才能解释豆油端供给；不直接当棕油库存。
- **18 日 09:00、21:00**：[上期所 11 月 30 日公告说明](https://www.shfe.com.cn/publicnotice/spotlight/202612/t20261201_834299.html)，瓦楞原纸期货、期权先后上市，后者归 21 日交易日；不计入 16 日覆盖。**18 日通常 15:00** 看[上海航交所订舱运价](https://www1.sse.net.cn/index/scfiintronew.jsp)：两箱型再度双位数上涨，将削弱末周仅涨 10% 的假设。
- **21 日 15:05、22 日、23 日结算**：依次看第二次定盘、定盘后首个独立报价和保证金调整。真正改变选择的是第 7 章的联合约束及可平仓证据。最后一次 28 日发布，在这七天之外。

## 11. 最终行动四行

A. 现在做什么：继续空仓，欧线末周运价和提前退出溢价任一偏高，都足以吃掉目标空间。  
B. 等条件的候选：EC2612 空头仅作观察，21 日公布 X 后按第 7 章重估，22 日若已低于 2,820 或退出成本超限就取消原算例。  
C. 继续观察：18 日查欧线两种箱型报价，21 日查离港兑现，获实证前不假设溢价提前消失。  
D. 应回避的新仓：不用 EC2701 代空十二月，也不把原油隔夜大跌当买跨式的充分理由。

<!-- radar:free -->
# Free Report｜美国电网容量单价若涨近4%，哪种电厂反而少收钱？

北京时间截点：2026-12-16 20:53。仅用截点前已发布的 PJM 原件，未使用行情数据仓。

**若美国电网运营商 PJM 下一轮容量拍卖仍以最高限价成交，同一档单价上涨3.95%，普通燃气轮机每100 MW的年容量费却可能少收67.27万美元，双燃料燃机几乎持平，核电多收44.96万美元。** 这是按[PJM上轮结果（7月14日）](https://insidelines.pjm.com/pjm-capacity-auction-procures-138318-mw-of-generation-resources-as-work-continues-to-address-growing-electricity-demand/)、[新一轮定价参数（9月3日，第4页）](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf#page=7)及[两年容量认定表（10月30日，表25）](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf#page=43)做的同口径测算，不是已公布的成交结果。

[PJM 12月9日公告](https://insidelines.pjm.com/pjm-capacity-auction-for-2029-2030-delivery-year-opens/)显示，2029年6月至2030年5月交付的基础容量拍卖，投标窗口定于12月15日关闭，结果在美东12月22日16:00后、即北京12月23日05:00后公布。看这次结果，最容易误判的是**把买方为每单位可靠容量多付的钱，算成卖方每单位装机多赚的钱**。

## 价格上限里藏着一个除法

PJM 付费购买的是系统吃紧时能指望得上的容量（UCAP），不是机组铭牌上的功率，更不是实际售出的电量。上轮全区出清价触及每 MW·日325美元；新上限是337.83美元。[PJM 2月27日提交给 FERC 的定价设计（第18–19页）](https://www.pjm.com/pjmfiles/directory/etariff/FercDockets/9481/20260227-er26-1556-000.pdf#page=18)写明，两轮均触顶时，作为参照的双燃料燃气轮机按装机计算的容量收入应保持稳定。9月公布的参数中，该参考机组认定比例从79%降至76%。换回每 MW 参考装机每天的上限，325×79%=256.75美元，337.83×76%≈256.75美元。**单价上调几乎精确抵消了参考机组能卖的数量缩水。**

按[PJM 2026年2月25日旧拍卖表](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/28-29-bra-elcc-class-ratings.pdf)和[8月7日新拍卖表](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf)，各取100 MW认定前装机（ICAP），假设个体表现修正系数均为1、并网权充足、认定量全部出清且未锁价。年容量毛收入＝出清 MW×单价×365天，不含电能、辅助服务、履约奖惩及成本。

| 机组类别 | 两轮认定量（MW） | 上轮按325计（万美元） | 本轮按337.83计（万美元） | 追平上轮所需单价（美元/MW·日） |
|---|---:|---:|---:|---:|
| 普通燃气轮机 | 67→59 | 794.79 | 727.52 | 369.07 |
| 双燃料燃气轮机 | 79→76 | 937.14 | 937.14 | 337.83 |
| 核电 | 96→96 | 1,138.80 | 1,183.76 | 325.00 |

普通燃机在上述条件下即使封顶也少收8.46%。若仅成交于325美元，核电也只是持平。两份拍卖表均把双燃料**联合循环**列为逐台评估，不能套用双燃料燃气轮机的76%。[10月研究表33](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf#page=54)把双燃料燃机上轮写成76%，与上轮拍卖专表、研究表3及表25不一致，这里采用三者一致的79%。

## 哪些资产更值钱，取决于缺电发生在什么时候

[PJM的模拟（表25）](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf#page=43)每次加100 MW，看能减少多少预期未供电量。普通燃机两轮分别减少27.41和26.79 MWh/年，变化不大；但同容量、随时可用的理想机组从40.99升到45.29 MWh/年。两者相除，才得到约67%和59%。分母变大是关键，不能说原来那批燃机突然坏得更多。PJM还指出，两轮类别里的机组名单变了。

[同一研究附录IV，表39至43](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf#page=82)有个更有用的对照。基准情形让新增大用户在交付年内陆续接电，冬季负荷比此前夏季多承接了一批用户。改成新增大负荷全年保持恒定，冬季占全年预期缺电天数的比例从77.9%降至60.4%。普通燃机认定比例从59%升至63%，四小时储能从57%升至66%，**储能从落后2个百分点变成领先3个百分点**。

另一次只剔除源自1993/94极寒天气年的负荷情景，储能也以66%超过燃机的64%。因此不能把排序归因于大用户接电这一个因素。更可信的解释是：冬季长时间缺电的权重越高，只有四小时电量的储能越吃亏。这两项测试都不是正式参数，双燃料参考比例也变为78%，不能沿用337.83美元算假想收入。储能按有效铭牌功率、燃机按ICAP计算，比较的是各自每单位基数能获认定的份额，不是等投资额回报。

## 什么能让一台普通燃机反而增收？

[10月30日研究图13及表23](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf#page=41)显示，单机还按风险时段相对同类的历史可用表现修正。若上轮卖出67 MW，本轮封顶也要卖出 **64.46 MW左右** 才能持平。对上表机组，这意味着个体修正系数须从1升到约1.0925。假设升至1.10，可卖64.9 MW，年收800.27万美元，反增0.69%；但单价跌破335.52美元，增收又会消失。这是翻转门槛，不是对某台机组的预测。

所以结果公布后，我会先找同一电厂两轮实际出清的MW数，再查多少收入早已由双边合同锁住。拿不到这两项，就不凭全区容量单价上升上调发电企业盈利。

<!-- radar:china_equity -->
# A 股收盘 Radar｜上涨股占了过半成交，拿掉通信或电子就不成立

交易日：2026 年 12 月 16 日，15:00 收盘｜信息截点：北京时间 2026-12-16 20:53。权益仓 `89e0396b6ea253b31b4e0da8c57d34f92b0d01c0`（16:33 发布），商品仓 `e4e3016ed2a8233a3b17f0cf1741eb74505e3550`（16:37 发布，仅交叉核验股指）。均为 Wind 日终数据，非盘中可成交报价；未取得可独立核对当日四指数点位的交易所原始文件。

## 1. 市场判断

**继续空仓。12 月 17 日收盘先看通信、电子之外的股票，能不能同时拿回上涨家数和上涨股成交额的多数。** 今天沪深 300 涨 0.10%，中证 1000 跌 0.05%，全 A 却只有 27.13% 的股票上涨。上涨股占了 52.39% 的成交额，只剔除通信就降到 49.56%，只剔除电子也降到 49.30%。这不是普涨，也不是一只龙头独撑。见[指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/index_daily/trade_date=2026-12-16/part-12b29378ba150f550e55.parquet)、[全 A 广度](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/market_breadth/trade_date=2026-12-16/part-2cc7ad7fcbd3d4a799e7.parquet)及[逐股分组与八份明细索引](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_stock_candidates.json)。

未来一至五个交易日，基准判断是**反弹中的分化，不追大盘，也不因小票普跌就做空中证 1000**，把握中等偏低。换成两日，两个指数的内部强弱就会倒过来。[当日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/etf_flow/trade_date=2026-12-16/part-2538384fa1ea5f81d1b0.parquet)的份额与净值未完成源日配对，[融资](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/margin_financing/trade_date=2026-12-16/part-075e4805b221539576e8.parquet)也只到前一天，不能把今天的集中成交说成机构净买入或撤资。

## 2. 市场内部发生了什么

[12 月 16 日指数](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/index_daily/trade_date=2026-12-16/part-12b29378ba150f550e55.parquet)按收盘对昨收、五日对 12 月 9 日收盘；[广度](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/market_breadth/trade_date=2026-12-16/part-2cc7ad7fcbd3d4a799e7.parquet)只计有交易及有效收益的股票。上涨股成交占比是这些股票的全天成交额占样本成交额的比例，不是买入额。

| 样本 | 收盘点位 | 当日 / 五日 | 上涨 / 有效 | 上涨股成交占比 |
|---|---:|---:|---:|---:|
| 上证 50 | 2,777.63 | −0.01% / −1.63% | 24/50 | 51.61% |
| 沪深 300 | 3,995.20 | +0.10% / −0.02% | 121/300 | 58.62% |
| 中证 500 | 6,562.12 | +0.08% / +1.05% | 175/499 | 57.62% |
| 中证 1000 | 6,192.54 | −0.05% / +1.25% | 374/1,000 | 55.82% |
| 创业板指 | 2,359.21 | +1.29% / +2.38% | 63/99 | 79.08% |
| 全 A | 不适用 | 当日个股中位数 −0.84% | 1,513/5,576 | 52.39% |

[前一天](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/market_breadth/trade_date=2026-12-15/part-2793adad609d462d0ce0.parquet)全 A 上涨 2,147/5,578，今天少了 634 家，成交额反而从 13,605 亿元升至 14,108 亿元。[申万一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/sector_rotation/trade_date=2026-12-16/part-c580f60742147b7e1ec4.parquet)有 8/31 个指数上涨，仅通信、电子、煤炭内部过半股票上涨。通信涨 2.69%，72/122 家上涨；电子涨 0.53%，291/495 家上涨。两者合计成交 4,698 亿元，67.11% 来自上涨股。剔除这两组，余下 4,959 只有 1,150 只上涨，上涨股成交仅 4,238/9,410 亿元（45.04%）；再剔除 360 只缺行业的股票，仍仅 44.99%。只去掉成交第一的中际旭创，全市场这一比例仍有 51.68%。

**数据仓全量筛选，本轮核对原始行值。** [筛选及 12 月 9 日至 16 日源表](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_stock_candidates.json)最晚行情字段取得于 16:31:30，八份 CSV 共 5,582 个不同代码，去掉 6 家停牌，涨、跌、平为 1,513、3,944、119 家。行业与市值组同时可比 5,216 家；有五日收益、前五日均成交额可比且当日成交至少 1 亿元的 2,373 家中，日收益同时跑赢或跑输申万一级与总市值五分位组中位数至少 5 个百分点的分别为 123、61 家。两边成交第一都在最高市值组：

- [中际旭创 300308.SZ](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/stock_rows/03.csv#L383)收 445 元，涨 6.41%，超通信、同市值组 6.14、6.80 个百分点；五日涨 10.01%，成交额为此前五日均值的 1.43 倍。
- [常山北明 000158.SZ](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/stock_rows/01.csv#L59)收 20.39 元，跌 10.02%，落后计算机、同市值组 9.89、9.63 个百分点；五日跌 19.25%，成交额仅 0.70 倍。两只同组、方向相反，买入“大市值”并不能复制通信的强势。

## 3. 最值得分辨的两种解释

**更像此前反弹受阻，尚不足以判定小盘风格反转。** 剔除通信、电子的 4,959 家中，4,956 家有完整五日收益。按[八份 CSV 的 pct_chg、ret_5d_pct 与 sw_l1](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_stock_candidates.json)交叉统计，今天下跌的 3,698 家里，有 2,487 家（67.25%）从 12 月 9 日收盘算起仍然上涨。整个可比组五日上涨 3,441 家。这既解释了为什么今天跌得普遍，也解释了为什么追空可能太晚。

**最强反证是，大盘今天的优势经得起换名单。** [市值与成分交集](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_screen.json)显示，市值前 300 与沪深 300 重叠 260 家；市值后 1,000 与中证 1000 重叠 **0 家**，前者只有 136/997 上涨，不能据此做空 IM。把[12 月 11 日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14 日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)及共同成分逐码套在[16 日同一组有效行情](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-16/part-cb7d044bc2b736580bb7.parquet)上：

- 沪深 300 的旧名单、共同留样、新名单分别有 115/300、107/270、121/300 上涨，上涨股成交占 57.96%、58.87%、58.62%。调出 8/30 上涨，调入 14/30。
- 中证 1000 同口径为 367/1,000、327/900、374/1,000，占 56.64%、55.99%、55.82%。调出 40/100 上涨，调入 47/100。两项都是沪深 300 领先，调样放大了差距，没有改变方向。

**拿掉通信和电子，同日的成交优势就反转。** 在共同成分中剔除这两个行业，沪深 300 仍有 76/222 家上涨，略好于中证 1000 的 243/778 家，但上涨股成交占比变为 46.51% 对 52.78%。改用新名单剔除两行业，还是 47.79% 对 52.38%。今天能确定的是沪深 300 的上涨家数占比更高；不能确定的是，离开这两条主线，大盘仍有更广的成交支持。

**只把起点往前移一个交易日，结论就反转**。按[15 日逐股收益](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-15/part-3d6f669c840ced57e432.parquet)与 16 日连乘，以 ±0.00000001 个百分点内为平，仍用 16 日成交额作权重。共同留样中，沪深 300 两日累计上涨 94/270、占当日成交额 56.39%；中证 1000 是 377/900、60.79%。新名单也是 111/300 对 439/1,000，58.88% 对 61.51%。这检验的是累计上涨股票在今天的成交分布，不是两天资金流。指数本身，中证 1000 减沪深 300 从当日 −0.15 个百分点变为三日 +0.79、五日 +1.27、二十日 +2.02。

**资金没有给出延续的证据。** 16 日 35 只 ETF 可核申赎为 0/35，融资余额覆盖 0/3,896，独立全市场两融余额待报。最近可核的是[14 日份额](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/etf_flow/trade_date=2026-12-14/part-db31da3ca039c8f306c7.parquet)至[15 日份额及净值](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/etf_flow/trade_date=2026-12-15/part-71205832ff2929116aa0.parquet)（16 日 16:30 补齐），按份额变化乘净值估算，35 只无异常事件标记。中证 1000 五只净申购 24.61 亿元，560010 贡献 21.34 亿元，占五只绝对额之和 83.82%，剔除后 +3.26 亿元；沪深 300 五只净申购 5.24 亿元，510300 贡献 4.94 亿元，占 82.38%，剔除后 +0.30 亿元。[15 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/margin_financing/trade_date=2026-12-15/part-fed9c4137fbc09a9859d.parquet)给出相反倾向：中证 1000 同样本 931 家融资余额减 6.88 亿元，沪深 300 的 299 家增 12.15 亿元。全 A 可比 3,896 家融资余额减 6.23 亿元，与买入减偿还近似；独立 EDB 两融余额 22,310.65 亿元，含融券，不与逐股值相加。

**期货、期权都不足以替代现货确认。** [16 日期指](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/futures_daily/trade_date=2026-12-16/part-bacaca3f57b78a472308.parquet)与[15 日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/futures_daily/trade_date=2026-12-15/part-ae874f924e64a849fc8e.parquet)按同合约核对，[商品仓同日 16 份合约](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/index_derivatives/latest.json)收盘、结算、成交、持仓均一致。沪深 300 的 IF2612 减仓 18,398 手，其余三个月份合计增 21,191 手；中证 1000 的 IM2612 减 27,657 手，其余三个月份合计增 35,058 手。远月增量足以容纳近月减量，不证明全部移仓，更不证明空头回补。[IM2701 多空前二十榜](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/cffex_member_positions/trade_date=2026-12-16/part-aa332bb8a125e5dae78e.parquet)各榜报告增量相减为 −999 手，仅看[同时上榜的 14 个席位](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/analysis/member_net_by_seat/trade_date=2026-12-16/part-00099780992f2264078f.parquet)缩至 −114 手，不能当作机构净卖出。

[1 月收盘基差](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/futures_basis_spread/trade_date=2026-12-16/part-1f9125acdd74dec4acd3.parquet)按期货减现货，IF2701 收 3,962、贴水 33.20 点，IM2701 收 6,149.4、贴水 43.14 点。即便假设到期指数与今天相同，按期货名义等额多 IF、空 IM 的理论收敛差也只有 13.66 个基点（各腿现货除期货再相减，未扣成本）；换成三月 IF2703（3,906.6）、IM2703（6,042.4），反为 −21.67 个基点。这个静态差额不是未来五天的预期收益。

[Wind 期权期限表](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/analysis/option_expiries/trade_date=2026-12-16/part-5717846b590e5dd2af58.parquet)中，中证 1000 期权 MO 的 12 月 18 日与 1 月 15 日到期、同为 6,200 点执行价，认购认沽平均 IV 分别为 28.82%、30.01%；[商品仓收盘价 Black-76 模型](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/index_derivatives/radar_latest.json)为 35.40%、30.85%，连斜率都相反。保持两月各自收价、远期和利率不变，仅各加一个自然日重估，得到 28.90%、30.35%，斜率就翻了。这是模型的日期敏感性，不是对 Wind 算法的归因。[近月 6,300 购](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/options_surface/trade_date=2026-12-16/part-988ec39f1cb6b1edae63.parquet)与 6,100 沽的 Wind Delta 为 +0.2725、−0.2749，认购减认沽 IV 为 −0.96 个百分点，仅说明该组认沽隐含波动率更高，不能推出方向或日历价差机会。

## 4. 下一次怎么验证

12 月 17 日 15:00 收盘后，等当日逐股数据齐全，**固定 16 日通信、电子之外的 4,959 个代码**，对各股昨收计算涨跌，未分类股票仍保留在样本内。若至少 2,480 家上涨且上涨股成交额也超过该组一半，把判断改为反弹向外扩散；只有一项过半，仍按集中行情处理。两项均未过半，先看前述 4,956 家自 12 月 9 日收盘至 17 日的累计上涨数。若降至 2,478 家或以下，即净少至少 963 家，才改判这轮修复已失去多数股票支撑。

以上是本期的多数检验，不是回测买卖点。停牌或缺值不算下跌，不缩小固定分母；缺项足以改变结果就暂不判定。收盘确认不等于能以该收盘价成交。
