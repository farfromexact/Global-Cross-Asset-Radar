# 全球跨资产 Radar｜实际利率下降，长债还有多少上涨空间？

北京时间信息截点为 2026 年 12 月 15 日 08:38。日盘取中美各自 12 月 14 日收盘，国内已结束的夜盘归属 15 日。使用 [China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_manifest.json) 提交 `9e8d064b1cacb3febd322cbdfa11f2059f8c2c14` 和 [China-Commodities-Engine](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/radar_manifest.json) 提交 `fc1fcf413fd30e74c89f8d3f04248661b12daa00`。公开原件于 15 日 08:39—08:57 查阅，动态页只用截点前的已完成观测。

## 1. 结论

**继续空仓。** 未来两个美股常规交易日，最值得重新定价的是美国长期国债 ETF（TLT）。[美国财政部名义曲线](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv)与[实际曲线](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_real_yield_curve&field_tdr_date_value=2026&page&_format=csv)显示，十年利率一周降 15 个基点，其中 11 个来自实际利率。长债已经反弹，[TLT 正式收盘](https://api.nasdaq.com/api/quote/TLT/info?assetclass=etf) 82.34 美元，离可比前高只有约 0.14 美元。即使今晚核心 PPI 偏弱，直接上涨也没有合算的买点。仅在数据偏弱、价格先回落又企稳时复核，触及或跌破 81.76 或核心不弱即取消。对不追价的判断强于对利率方向的判断。

## 2. 全球仪表盘

美债为美东 14 日约 15:30 的平价曲线，比较 11 日和 7 日。利率为年率，变化为基点。盈亏平衡通胀用同期限名义减实际近似，包含流动性及风险补偿。

|期限或利差|14 日|日变 / 周变|含义|
|---|---:|---:|---|
|美国 2 年 / 5 年|4.72% / 4.70%|−2 / −7，−3 / −14|中段降得更快|
|10 年 / 30 年|4.86% / 5.24%|−2 / −15，−2 / −13|长端仍需较高补偿|
|10 减 2 / 30 减 2|14 / 52 基点|0 / −8，0 / −6|周内变平|
|5 年 / 10 年实际|2.63% / 2.78%|−1 / −10，−1 / −11|真实资金价格回落|
|5 年 / 10 年通胀补偿|2.07% / 2.08%|−2 / −4，−1 / −4|通胀重估只占部分|

|汇率、权益与风险|参考值|日变 / 周变|时点和判断|
|---|---:|---:|---|
|[美元指数](https://query1.finance.yahoo.com/v8/finance/chart/DX-Y.NYB?interval=1d&range=1mo)|105.93|+0.40% / +1.23%|14 日供应商日线，[纽约尾盘报道](https://finance.eastmoney.com/a/202612153955128346.html) 105.92，时点略异|
|[欧元兑美元、美元兑日元](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261214.pdf)|1.0768 / 161.65|−0.38% / −0.57%，+0.25% / +0.62%|东京 17 时买卖中值，对[11 日](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261211.pdf)及[7 日](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261207.pdf)|
|[美元兑离岸人民币](https://finance.eastmoney.com/a/202612153955128346.html)|6.6983|+0.0123 / 周值未核|15 日 07:29 报道纽约尾盘，人民币偏弱|
|[标普500](https://apnews.com/article/e3bcc15def76e6735c90f45b11f08d9e)、[纳斯达克综合](https://api.nasdaq.com/api/quote/COMP/info?assetclass=index)|6,984.58 / 23,308.75|−1.15% / −3.29%，−1.18% / −2.17%|美东 16 时。标普编制方动态表未完整读出，以美联社收盘与[历史序列](https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?interval=1d&range=1mo)互核|
|[费城半导体](https://api.nasdaq.com/api/quote/SOX/info?assetclass=index)、[罗素2000](https://query1.finance.yahoo.com/v8/finance/chart/%5ERUT?interval=1d&range=1mo)|8,886.08 / 2,620.58|−3.07% / −1.18%，−0.97% / −3.84%|芯片当日领跌，小盘周跌更深。没有全美逐股广度，不推全面强平|
|[九日](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX9D_History.csv) / [三月波动率](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX3M_History.csv)|25.27 / 25.06|+1.98 / −0.11，+0.84 / +1.26 点|14 日短端略倒挂，周前差距更大|
|[美债 MOVE 二手序列](https://macromoveanalytics.com/volatility/move-index)|92.36|日 +5.44%，周值未核|债价反弹仍伴随利率风险|
|[美国高收益](https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLH0A0HYM2) / [投资级 OAS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLC0A0CM)|380 / 99 基点|+4 / +25，+2 / +5|可核至 11 日，风险溢价反而上升|
|[WTI 一月](https://www.cnfin.com/dz-lb/detail/20261215/4508883_1.html) / [二月黄金](https://uk.marketscreener.com/news/gold-falls-on-dollar-strength-higher-energy-prices-stir-hawkish-fed-bets-ce7850dedb88f023)|77.52 美元/桶，3,689.60 美元/盎司|+0.41% / −4.99%，−1.45% / −2.52%|14 日美盘结算，周内油金均跌，一月原油当日小幅回升|

中国部分以[14 日现货](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)和[12 月期指基差](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-14/part-477e9274c59dc36b9afa.parquet)为准，基差为期货收盘减现货。[Wind 近月 IV](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/option_expiries/trade_date=2026-12-14/part-ded9488186ebe96f5fc4.parquet)为 18 日到期最近现货执行价的配对均值。

|市场|收盘|日 / 五日 %|12 月基差点 / 平值 IV|
|---|---:|---:|---:|
|上证50|2,795.67|−0.14 / −0.94|IH −7.87 / HO 10.81%|
|沪深300|3,998.25|+0.21 / +0.10|IF −8.45 / IO 14.50%|
|中证500|6,522.50|+0.55 / +2.64|IC −9.50 / 无同标的中金所期权|
|中证1000|6,173.74|+0.62 / +3.24|IM −6.14 / MO 28.62%|

[中金所 2027 年 3 月国债期货](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/treasury_futures/part-001.json)两、五、十、三十年 TS / TF / T / TL 收 102.872、107.240、110.665、119.830，较昨结 +0.030、+0.075、+0.105、+0.310 净价点。没有同一最便宜交割券和转换因子对照，不换算成收益率变化。[14 日回购，15 日 07:34 刷新](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/funding/part-001.json)中，存款类 DR001 / DR007 为 1.2307% / 1.2811%，银行间 R001 / R007 为 1.2514% / 1.3196%，交易所 GC001 / GC007 为 1.030% / 1.275%。七天三者日变 +0.33、+0.44、−0.50 基点，五日 −0.14、+0.79、0。R007 超 DR007 仅 3.85 个基点，看不出广泛融资挤压，也不能据此推断央行净投放。

## 3. 当前定价与关键分歧

**长端下行能否直接解释成宽松？** [美联储 12 月 9 日决定](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)加息 25 个基点至 4.00%—4.25%，[预测表一](https://www.federalreserve.gov/monetarypolicy/files/fomcprojtabl20261209.pdf#page=2)今年、明年、后年政策利率中位数为 4.1%、4.6%、4.1%。这是委员判断。[纽约联储 ACM Daily 工作表](https://www.newyorkfed.org/medialibrary/media/research/data_indicators/ACMTermPremium.xls)中，4 日至 11 日拟合十年零息利率 4.9773% → 4.9065%，期限溢价 62.95 → 55.81 基点，预期短率部分只从 4.3478% 变为 4.3484%。模型把这一周的下降几乎全放在期限溢价上。14 日同版分解未取得，不能与另一周的实际利率分解相加。若核心价格走弱而长端升、曲线变陡，优先检查期限补偿重建。

[美国财政部拍卖记录](https://www.treasurydirect.gov/TA_WS/securities/announced)列 7、8、10 日拍出的三年、十年和三十年券分别 580、390、220 亿美元，中标 4.819%、4.977%、5.300%，投标倍数 2.74、2.64、2.57。15 日合计 1,190 亿美元是已定价的毛交割量。若交割后美元融资偏紧且长端回吐，才有新的压力证据。美元走强既可能来自高息持有收益，也可能来自风险收缩。没有同步远期点，无法把名义利差当作可锁定套息。离岸人民币走弱还会缓冲美元商品下跌对进口成本的利好。

**能源价格下跌是否已足够消除通胀风险？** [12 月 10 日美国 CPI](https://www.bls.gov/news.release/archives/cpi_12102026.htm)显示 11 月总项环比 −0.1%、同比 +3.7%，能源环比 −4.6%，核心仍 +0.2%。[WTI 一月](https://query1.finance.yahoo.com/v8/finance/chart/CLF27.NYM?interval=1d&range=1mo)减[二月](https://query1.finance.yahoo.com/v8/finance/chart/CLG27.NYM?interval=1d&range=1mo)由 7 日 0.94 收至 14 日 0.64 美元/桶。按[汽油](https://query1.finance.yahoo.com/v8/finance/chart/RBF27.NYM?interval=1d&range=1mo)和[取暖油](https://query1.finance.yahoo.com/v8/finance/chart/HOF27.NYM?interval=1d&range=1mo)一月报价估算，3∶2∶1 裂差为 14 × (2 × 2.3373 + 3.1581) − 77.52 = 32.14 美元/桶，11 日为 33.85。14 日的[二月油 76.88](https://query1.finance.yahoo.com/v8/finance/chart/CLG27.NYM?interval=5m&range=1d)、[一月汽油](https://query1.finance.yahoo.com/v8/finance/chart/RBF27.NYM?interval=5m&range=1d)和[一月取暖油](https://query1.finance.yahoo.com/v8/finance/chart/HOF27.NYM?interval=5m&range=1d)取下一交易时段供应商快照的 previousClose，历史比较用同一合约日线，未计运费和收率差异。

[EIA 12 月 9 日周报](https://ir.eia.gov/wpsr/summary.txt)截至 4 日原油商业库存增 240 万桶至 4.246 亿桶，汽油和馏分各增 440 万、590 万桶。炼厂开工 97.7%，四周产品供应仍同比增 1.4%。高负荷生产也会累库。布伦特二月 84.78 美元与 WTI 一月月份不同，地缘和航道风险不能用两者相减定价。国内[77 品种结算筛选](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/radar_screen.json)中能源化工日变中位数 −3.69%，但[上海原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-020.json)日收 546.4 到 02:30 仅再跌 3.1 元/桶。若馏分转去库且月差扩大，低通胀交易应降级。

## 4. 统一机会榜

|候选工具与方向|14 日美东常规收盘、观察期|五项评分及总分|现价判断|
|---|---|---|---|
|多美国长债 ETF TLT|82.34 美元，至 16 日美东 15:45|总分留空，前高调整后空间不足，反向回落路径未经支持|只复核，不追|
|多美国中期国债 ETF IEF|[92.035 美元](https://api.nasdaq.com/api/quote/IEF/info?assetclass=etf)，同一窗口|总分留空，缺中段独涨的触发依据|期限溢价反弹时相对占优|
|买黄金 ETF GLD 2027 年 3 月 335/360 看涨价差|标的 [335.38 美元](https://api.nasdaq.com/api/quote/GLD/info?assetclass=etf)，同一事件窗口|总分留空，两腿缺同步时间且温和上涨也可能亏损|不同驱动的替代，见第 6 章|

逻辑上长债直接承接实际利率回落，赔率和当前价格却最受前高约束。PPI 与零售提供催化，期限溢价已经压缩，缺少可验证的拥挤解除证据。IEF 同属利率风险。拿掉整个债券方向，黄金有独立的储备需求，却在实际利率下行时仍跌，美元和期权成本两道障碍都在。A 股承接也未确认。表中排序表示复核顺序，无法从保本门槛推断胜率。

## 5. 最多三张完整研究／交易卡

**TLT 的剩余空间太小，最顺利的利率路径反而买不到。** [iShares 12 月 11 日资料](https://www.ishares.com/us/products/239454/ishares-20-year-treasury-bond-etf)显示，跟踪剩余期限超过二十年的美国国债，有效久期 14.97，平均到期 26.04 年，组合到期收益率 5.34%。[近二十日未复权价格](https://query1.finance.yahoo.com/v8/finance/chart/TLT?interval=1d&range=3mo&events=div)最高 82.81 在 11 月 25 日，跨过 12 月 1 日每股 0.325283 的除息。用当日调整收盘与原收盘之比，82.81 × 81.91209 / 82.24 ≈ **82.48**。这只是已有价格阻力的可比估计。

|检验|每股美元，持有至多跨一夜|
|---|---|
|信号与顺序|北京时间 15 日 21:30 看美国 11 月最终需求剔食品能源 PPI 季调环比，低于[12 月 14 日世界黄金协会转引彭博调查表第 5 页](https://www.gold.org/download/file/21479/WMM_14_Dec_2026_False_claims.pdf#page=5)的 +0.2% 才重估。总项预期 −0.2%，仅能源走低不够|
|价格与放弃|22:30 后仅看常规盘，原研究区间 81.90—82.10 围绕 14 日开盘 82.11 下方，保留离当日低点 0.14 的主观缓冲。至少两根五分钟线结束，后者收盘在合算区间且不低于前一根，再核下一笔卖价也在区间内。若数据不弱、从公布至确认期间触及或跌破 81.76，或当天常规盘未出现，放弃。未发生的信号不挂单|
|目标与退出|回到 82.48 或触及 14 日低点 81.76，最晚北京 17 日 04:45 按可得价退出。若 16 日美国零售剔汽车环比不低于调查的 −0.1%，不再押第二轮走弱，在北京 16 日 22:30 常规盘开盘后以首个可得价退出|
|持有成本|美元现金全额买一股，无融资杠杆。按来回摩擦 0.08、三个月美债 4.39% 的一夜现金成本约 0.01，合计 0.09，压力 0.12。下一[除息日 18 日](https://www.ishares.com/us/literature/shareholder-letters/isharesandblackrocketfsdistributionschedule.pdf#page=2)在退出之后|

以 1.5 倍为主观最低净盈亏比，入价上限为 (82.48 + 1.5 × 81.76) / 2.5 − 0.09 = 81.958，按整美分取 81.95。原区间只剩 **81.90—81.95**。按 82.34 参照，目标净赚 0.05、计划亏 0.67，目标与止损净比 0.075，保本胜率 93.06%。假定确认后能以 81.95 成交，依次为 +0.44、−0.28，净比 1.57、保本 38.89%，时间到价格不动亏 0.09，跳至 81 亏 1.04。若仅回 14 日高 82.415 且成本 0.12，上限 81.902。若仅回 82.34，上限 81.872，交集消失。

这笔交易要求长期收益率先从参考水平反升约 3.2—3.6 个基点，再迅速转降。若长端不动，利好本身创造不了折价。若上升来自财政期限补偿，可能继续升穿止损。数据后缺连续报价时不判断触发，零售跳空也会越过止损。**保留复核窗口，撤回开仓。**

[IEF](https://www.ishares.com/us/products/239456/ishares-710-year-treasury-bond-etf)持七至十年美债，久期 6.92。1 股 TLT 与 2 股 IEF 每基点敏感度约 0.1233 和 0.1274 美元，占款 82.34 和 184.07。按相同每股成本，平行降 4 个基点约赚 0.40 与 0.33，升 4 个基点亏 0.58 与 0.69。若中段降 4 而长端不动，则为 −0.09 与 +0.33。以美元计，未兑换人民币。未对冲持有人若同期美元对人民币跌 1%，会损失约 0.82 美元等值的 TLT 本金折算，足以覆盖目标收益。空仓相对现金基准为零。

## 6. 黄金专题

**美元走强和短期去风险，比实际利率下降更能解释这一周。** 纽约黄金 ETF GLD 14 日收 335.38，日跌 1.59%，比[7 日 346.38](https://query1.finance.yahoo.com/v8/finance/chart/GLD?interval=1d&range=1mo)低 3.18%。[国内黄金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-003.json)从日收 799.68 跌至 02:30 的 792.06 元/克。若市场主要在买实际利率下行或无差别避险，本应看到金、债同涨。风险资产和黄金同跌、美元走强也可能来自流动性需求，缺直接杠杆数据，不能断言被迫卖出。

最强反证来自慢资金。[世界黄金协会 12 月 14 日周报第 2、3、19、24 页](https://www.gold.org/download/file/21479/WMM_14_Dec_2026_False_claims.pdf)记录韩国官方持金增 0.35 吨至 104.75 吨，黄金 ETF 流入以欧洲为主。COMEX 管理资金截至 8 日净多 317.2 吨，较 1 日多 29.3 吨，早于此后下跌。11 日 GLD 一个月、三个月期限的平值隐波 27.49%、26.72%，对应 30、90 日历史波动 33.12%、27.19%。[Cboe GVZ](https://cdn.cboe.com/api/global/us_indices/daily_prices/GVZ_History.csv)14 日升 1.11 至 30.58。这些证据支持保留黄金的保险需求，不能证明今天付出的保险费划算。

[纳斯达克 2027 年 3 月 19 日 GLD 链](https://api.nasdaq.com/api/quote/GLD/option-chain?assetclass=etf&fromdate=2027-03-19&todate=2027-03-19&limit=300&money=all)标的日期 14 日，335 购报 20.15/20.55，360 购报 9.70/10.00，成交各 142、178 张。买低卖高一比一，跨价差支付 10.85 美元，反向立刻平只有 10.15。腿无同步分钟，以下只作估值。[OCC 标准美式 ETF 期权](https://www.theocc.com/clearance-and-settlement/clearing/etf-options)每张 100 股，到期不计费用的损益为 100 × min(max(GLD−335, 0), 25) − 1,085 美元。保本 345.85，最大收益 1,415，最大净支出 1,085，短腿提前指派可能临时占用现金。

以 95 天、年率 4.39%、无分红作欧式近似，由中点反解两腿波动率 26.82% 和 26.06%。估至美东 16 日 15:45，退出扣每股 0.35 半价差合计，往返每腿每边 1 美元，另计权利金两天资金成本。若再加一张[相同到期 TLT 82 沽](https://api.nasdaq.com/api/quote/TLT/option-chain?assetclass=etf&fromdate=2027-03-19&todate=2027-03-19&limit=300&money=all)，报 1.87/1.91，买入占款另加 191 美元。用 SEC 收益率 5.27% 近似连续派息，反推 IV 11.89%，退出扣 0.02 半价差并计双边费用及利息。未精确建模提前行权与离散分红。

|至计划估值时点的假设|黄金价差净损益 美元|再加长债沽后的合计 美元|
|---|---:|---:|
|金 +2%、隐波降 3 点，债 −1%、隐波升 1 点|+69|+119|
|金债平盘、波动率不动|−77|−86|
|金 −2%、隐波升 3 点，债 +1%、隐波降 1 点|−196|−256|

金只涨 1% 且隐波降 3 点，价差仍亏约 11 美元。若金跌债涨，附加保护反会扩大损失。[微型黄金二月合约 MGCG27](https://query1.finance.yahoo.com/v8/finance/chart/MGCG27.CMX?interval=5m&range=1d)前结参考 3,689.60，[每手 10 盎司](https://www.cmegroup.com/content/dam/cmegroup/market-regulation/files/gold-futures-and-options-fact-card.pdf#page=4)，1% 变动约 369 美元，需承受跳空与追保。反手做空又直接暴露于美元转弱和储备买入。等美元回落时黄金能否重新跟上长债，再决定是否值得付波动费。

## 7. AI专题

**供应商已经收到了钱，云厂商的现金回报仍取决于下一轮利用率。** 下面用各自同比相同财季，单位十亿美元，现金资本开支只计现金购建。两家公司财季错开，不能把一个季度的采购与另一个季度的收入逐项配对。

|公司与报告期，去年 → 今年|收入|营业利润|经营现金流|现金资本开支|经营现金流减资本开支|
|---|---:|---:|---:|---:|---:|
|[微软截至 9 月 30 日财季，10 月 28 日发布](https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast)|77.673 → 92.279|37.961 → 45.915|45.057 → 58.000|19.394 → 39.367|25.663 → 18.633|
|[博通截至 11 月 1 日财季，12 月 9 日 SEC 附件](https://www.sec.gov/Archives/edgar/data/1730168/000173016826000089/avgo-11012026x8kxex99.htm)|18.015 → 35.442|7.508 → 19.436|7.703 → 14.289|0.237 → 0.945|7.466 → 13.344|

微软 Azure 收入从 22.384 增至 33.165，贡献集团收入增量 14.606 中的 10.781。营业利润率从 48.87% 升至 49.76%，GAAP 净利还受 OpenAI 投资损益从负 30.86 亿到正 2.07 亿美元影响。现金流增长 12.943 仍小于资本开支增量 19.973。若现金开支不降，经营现金流还要增加 **70.30 亿美元**才能回到去年同期的扣投资后水平，相当于本季经营现金流再增 12.1%。若经营现金流不变，现金开支需降至 323.37 亿。这些是保持现金回报不下降的边界。经营资产负债变化及租赁会改变兑现时点，缺少按机房拆分的利用率，不将差额全算作 AI 亏损。

博通半导体解决方案增量 154.62 亿美元，基础软件增量 19.65 亿，合计解释全部收入增长。AI 半导体收入 223 亿、同比 +245%，倒推约贡献 158 亿增量，超过半导体整体增量，其他芯片合计略降，受披露取整影响。公司下一季 AI 口径指引 260 亿，较本季再增约 16.6%，为管理层目标。网络互连和定制芯片直接受益，软件需看续签和付费席位。设备二线要经过产能利用、扩单、设备验收，数据中心还受并网、供电与折旧约束。若扩建推迟而云端现金差额收窄，上游与云端的股价影响可能相反。

本次没有同日可信的远期盈利一致预期及二线设备订单映射。费城半导体跌 3.07% 说明价格承压，不能拆成估值压缩和盈利下修各占多少。若供货商兑现 260 亿且云端现金缺口缩小，才增强共同盈利解释。不把两种半导体 ETF 当成天然的供需配对。

## 8. 中国股指与公司专题

**指数反弹的起点和成交分布，比股指贴水更重要。** 按[权益仓指数日表](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)、[期指日表](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)和[期限基差](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-14/part-477e9274c59dc36b9afa.parquet)逐品种对照。现货变化按同一指数收盘，量仓按 2612、2701、2703、2706 四个月合计，跨期为 1 月减 12 月。

|指数|现货 1 / 3 / 5 / 20 日 %|12 月期货收 / 结|四个月合计成交 / 持仓 / 日变，手|跨期点|
|---|---|---|---|---:|
|50|−0.14 / −0.99 / −0.94 / +1.05|IH 2,787.8 / 2,789.4|47,696 / 105,807 / −2,187|−22.2|
|300|+0.21 / +0.06 / +0.10 / +0.46|IF 3,989.8 / 3,989.4|110,375 / 297,864 / −1,598|−31.2|
|500|+0.55 / +0.44 / +2.64 / +3.58|IC 6,513 / 6,507.2|162,138 / 296,129 / −192|−69.4|
|1000|+0.62 / +0.95 / +3.24 / +0.15|IM 6,167.6 / 6,158.4|350,169 / 529,341 / −2,292|−59.6|

[商品仓原始期指](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/index_derivatives/part-001.json)和[同日基差](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/index_radar/part-001.json)显示，16 份合约的收结、成交持仓与权益仓一致，主力基差率按小数乘 100 后一致。IC、IM 十二月各减 14,653、29,814 手，后三月合计各增 14,461、27,522 手。跨期主要面对交割迁移。现货涨而贴水扩大也能让多头跑输。美元走高、海外科技承压与国内债券上涨并未提供额外的风险偏好确认。

[全 A 广度](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)为 3,743 涨、1,673 跌、162 平。[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/sector_rotation/trade_date=2026-12-14/part-366c3ffa78a8c7e61db8.parquet)26/31 上涨，汽车 +2.27%、电子 −0.65%。以[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)标记固定 14 日行情，500 对 1000 的上涨家数与上涨股成交占比从旧名单 340/499、56.79% 对 698/1000、62.23%，变成留样 326/449、66.12% 对 638/900、64.53%，新名单为 352/499、63.16% 对 658/1000、58.84%。两组各换 50、100 家。留样剔汽车后成交占比仅 64.38% 对 64.52%，再去掉行业缺失的一只，前者为 64.71%。市值最小千家与中证1000 重合为零。[8 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-08/part-0eda4559c0fb8e432a75.parquet)至今两指数均微跌，多 IC 空 IM 的风格收益缺稳健支持。

[11 日跟踪 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)五只一组，500 和 1000 估算净申购 16.19、57.46 亿元，最大单只占各组绝对额 89.1%、96.4%，分别剔除后仅余 1.77、2.07 亿。[同日融资共同样本](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-11/part-3142659cbf4148f23de3.parquet)3,896 家余额减少 68.94 亿，不能与申购相抵。[14 日份额净值](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-14/part-0106a326a19b34bb879b.parquet)未确认，[同日融资余额](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-14/part-e0bbf447bc34f5ebca22.parquet)没有可比值，无法证明机构净流入。

**同价的波动率可以一升一降。** [11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-11/part-1c182eae40b79bd4e0b0.parquet)至[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-14/part-5a0d81ad0dc14f59da17.parquet)，MO2612 固定 6200 购沽 Wind IV 均值 31.275% → 28.62%，滚动平值从 6100 的 31.98% 下行。14 日 6200 购沽收 73.6、110.2，6500 购持仓 15,407 手，仅代表该行。[商品仓 11 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/index_history/part-046.json)和[14 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/index_history/part-047.json)同版 separate_prices_v3 各 14 腿，按收盘反推远期的平值 IV 却从 33.196% 升至 35.141%，结算为 32.786% → 35.136%。模型按日历 7 天转 4 天，乘剩余年限平方根后幅度 4.60% → 3.68%。Wind 若按 5/242 转 4/242 亦得近似结果，只作解释性模拟。日历假设已足以消除主要分歧。

[商品仓模型两翼](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/index_derivatives/part-005.json)按 6300 购减 6000 沽，收盘 Delta +0.2843、−0.2381，结算 +0.2842、−0.2383，均在 0.05 容差内，RR25 各为 −1.246、−1.196 个波动率点。11 日收盘购 Delta 0.1935 超差，不做跨日变化。Wind 同两腿为 −1.10 点，不能拼接。近月 HO、IO 缺合格两翼，1 月 HO、IO、MO 平值分别 12.245%、16.865%、30.16%。用 510500 期权替代 IC 还要承担到期错位与 ETF 跟踪误差。没有足够依据卖尾险。

### 两个方向相反的计算机股

[数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_stock_candidates.json)。5,582 只排除 4 只停牌，5,217 只有行业及市值对照。要求 12 月 8—14 日五日收益、此前五日平均成交有效，且当日成交至少 1 亿，余 2,642 只。单日同时跑赢或跑输两组中位至少 5 个百分点各有 131、66 只。按成交额各取一只，均属计算机和最高市值五分位，基准分别 −0.284%、+0.576%。

[常山北明 000158，第 59 行](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/01.csv#L59)收 25.18 元，日涨 5.709%，超行业和市值组 5.994、5.134 个点，五日涨 6.16%，市值约 402.53 亿元。[10 月 28 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-28/1225628746.PDF)显示单季收入 16.10 亿，归母 −0.413 亿、扣非 −0.455 亿。前三季收入 53.07 亿，归母 −1.547 亿，扣非 −1.671 亿，非经常净增约 0.123 亿，含搬迁补助。合并净利 −1.574 亿，经营现金流 −17.547 亿，差额 −15.973 亿，不能全归为利润损失。

公司解释预收款减少。合并现金流量表能验证的是，销售收现同比少 10.896 亿、采购支出少 2.001 亿、其他净贡献约 +2.118 亿，合计经营现金流恶化 6.777 亿。购建长期资产现金却由 10.070 降至 1.075 亿，扣除后缺口反从 20.84 亿收窄至 18.62 亿。[去年四季度](https://static.cninfo.com.cn/finalpage/2026-04-03/1225077613.PDF#page=3)归母 1.888 亿、扣非 1.272 亿、经营现金流 14.949 亿。即便复制，全年归母可小幅转正，扣非和经营现金流仍各差 0.399、2.598 亿。要一起转正，后两者需分别比去年同期多 31.3%、17.4%。[12 月 5 日公告](https://static.cninfo.com.cn/finalpage/2026-12-05/1225708933.PDF)中昇腾服务器采购占比 2.30%，没有销售毛利和回款的对应证据。

[华胜天成 600410，第 421 行](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/05.csv#L421)收 23.48 元，日跌 7.340%，落后两组 7.056、7.916 个点，五日跌 17.59%，市值约 257.46 亿。[10 月 30 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-30/1225643798.PDF)前三季收入 38.33 亿、归母 −2.592 亿、扣非 −2.191 亿，非经常净影响约 −0.400 亿。合并亏损 3.503 亿含少数股东亏损 0.911 亿。资产减值损失 5.392 亿为税前合并口径，不能整项加回归母。经营现金流 +4.311 亿，同比多 5.952 亿，其中销售多收 6.057 亿，采购多付 0.335 亿，其余约 +0.230 亿，扣购建现金还剩 1.952 亿。项目收款改善与利润修复可不同步。

第三季度收入 13.31 亿、归母 −0.141 亿、扣非 +0.784 亿、经营现金流 +1.958 亿，构成反对追空的证据。扣非改善也包含股票期权激励成本调整，第四季度扣非需达第三季度约 2.80 倍才能补全年缺口。[12 月 3 日公告](https://static.cninfo.com.cn/finalpage/2026-12-03/1225704243.PDF)称前三季向华为采购智算服务器不足 1,000 万元，向其供货不足 100 万元。

两股都未入榜。即便只用假设的 20 倍稳定市盈率倒推，分别需年归母约 20.13 亿和 12.87 亿。该倍数只测试量级，无法替代市场预期。下一次改判取决于第四季度扣非与回款能否同时改善。直接持股承担个别项目交付风险，行业 ETF 会把两个相反的信号混合，股指期货更难捕获单个公司的现金差额。

## 9. 未来24小时／7天风险与下一窗口地图

- 截点相当于美东 14 日 19:38。[纳斯达克延长时段](https://www.nasdaq.com/market-activity/stock-market-holiday-schedule)还剩 22 分钟，20:00 至 21:00 休息，北京时间 15 日 10:00 再开。只采用美东 16:00 正式收盘作参考。芝加哥 14 日 18:38，微黄金本交易段已开，常规维护前约余 21 小时 22 分。两市场时钟独立。
- 北京时间 15 日 09:00 国内金属日盘恢复，09:30 A 股及股指期货连续交易恢复。[国家统计局 10:00](https://www.stats.gov.cn/xw/tjxw/tzgg/202512/t20251224_1962137.html)看工业、投资与消费能否同向，15:00 后复核中证500留样股收高于开盘的成交占比。过半、去汽车后两种缺失处理均领先 1000，且 IC2701 基差不低于 −78.9034 点，才重算工具。
- [15 日 21:30 美国 PPI](https://www.bls.gov/schedule/2026/12_sched.htm)后，第 5 章最早采用纽约 09:30 即北京 22:30 开始的连续五分钟观察。至少两根结束才复核下一笔，不能用盘前价代入。[16 日 21:30 美国零售](https://www.census.gov/retail/release_schedule.html)与[23:30 能源库存](https://www.eia.gov/petroleum/supply/weekly/schedule.php)分别检验需求和能源。若零售强而成品油去库，债券和黄金可能同时承压。
- [欧洲央行 17 日](https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html)[决议窗口](https://www.ecb.europa.eu/press/govcdec/mopo/html/index.en.html)北京时间 21:15，[日本央行 18 日](https://www.boj.or.jp/en/mopo/mpmsche_minu/index.htm)时间浮动。黄金协会所引调查均指向加息 25 个基点，意外主要来自幅度和措辞。18 日中国股指衍生品近月到期，换月量不支持独立的风格判断。[美国财政部发行日程](https://home.treasury.gov/system/files/221/Tentative-Auction-Schedule.pdf)17 日关注二十年和五年抗通胀债发行预告，实际拍卖在本窗口之后。

共同压力是美元再涨、实际利率回升、海外成长股估值再压缩。长债、金价与中国高弹性股票能同时亏损，不能把三个方向当成分散。以一股 TLT 对一组黄金价差无法天然配平，保留各自单位损益，不建议叠加。

## 10. 最终行动四行

A. 继续空仓，长债已接近可比前高，黄金和中国股票没有给出独立的追价理由。

B. 仅当核心 PPI 环比低于 0.2%、TLT 未触及 81.76 且常规盘在 81.90—81.95 企稳时按第 5 章重估，当日无信号即取消。

C. 15 日看中国收盘参与面及美国核心 PPI，16 日看零售能否证实需求转弱。

D. 回避追高 TLT、用不同日历口径做空 MO 波动率，以及把 GLD 看涨与长债看跌当成无条件保护。

