# 全球跨资产 Radar｜通胀放慢后，美债还剩多少上涨空间？

2026-12-23 08:32 北京时间 · 规则 v26 · [权益仓 d736295](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/radar_manifest.json) · [商品仓 7dfd08e](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/radar_manifest.json)。中国取 12 月 22 日收盘，海外按各地市场时钟。公开原件于北京 23 日 08:33 起检索，均按截点前可见值。

## 1. 结论

**继续空仓。** 美国核心通胀放缓已有预期，油价和新债供给还可能抬升利率。唯一保留的是安硕 7 至 10 年美债 ETF（IEF）多 1 股的条件研究，最多三个常规交易日，确信度中等。【G1｜触发12月23日21:30美国11月核心PCE环比≤0.2%且22:35首根5分钟IEF收盘与此后首笔卖一均在90.84至90.89美元；撤销任一条件不符、确认前常规盘最低≤90.65或最高≥91.45、预计交易摩擦超过0.04美元或22:36前未成交】

## 2. 全球仪表盘

**海外利率。** 一周内十年美债收益率上行18bp，实际利率与盈亏平衡通胀各贡献9bp。只逆转本周通胀补偿的涨幅，收益率也只能回落一半。以下日期均为2026年，日、周分别对上一交易日及七个自然日前，收益率变化用基点。

|美国利率或利差|12月22日|日变|周变|含义|
|---|---:|---:|---:|---|
|[2年](https://fred.stlouisfed.org/series/DGS2) / [5年](https://fred.stlouisfed.org/series/DGS5)|4.85% / 4.86%|−1 / 0|+18 / +20|中短端一周内重估幅度不弱于长端|
|[10年](https://fred.stlouisfed.org/series/DGS10) / [30年](https://fred.stlouisfed.org/series/DGS30)|5.02% / 5.41%|0 / 0|+18 / +17|30年相对10年仍多39bp|
|[10年减2年](https://fred.stlouisfed.org/series/T10Y2Y) / 30年减2年|17 / 56bp|+1 / +1|0 / −1|周内近似平移，难归于长债供给一项|
|[5年](https://fred.stlouisfed.org/series/T5YIE) / [10年](https://fred.stlouisfed.org/series/T10YIE)盈亏平衡通胀|2.16% / 2.16%|+3 / +1|+13 / +9|近端修复更多，含流动性和通胀风险溢价|
|[5年](https://fred.stlouisfed.org/series/DFII5) / [10年](https://fred.stlouisfed.org/series/DFII10)实际利率|2.70% / 2.86%|−3 / −1|+7 / +9|日内贴现压力略松，周内仍增|

[财政部平价曲线](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202612&type=daily_treasury_yield_curve)取纽约约15:30指示性买价，即北京23日04:30。原表动态行未回传，22日四点取[BondStats当日21:00 UTC逐项转载](https://www.bondstats.org/daily/2026-12-22/)，与FRED于北京时间06:02更新的10减2利差一致。22日实际利率以名义减同日FRED盈亏平衡推得。表中期限链接为美联储12月22日更新的历史基数，21日名义4.86/4.86/5.02/5.41%，15日4.67/4.66/4.84/5.24%，同期5年和10年实际分别为2.73/2.87%、2.63/2.77%。[美联储十年零息期限溢价模型](https://fred.stlouisfed.org/data/THREEFYTP10)12月22日更新到18日87.79bp，日增0.90、周增3.05bp。该估计较15日升7.29bp，与同期实际利率上升可重叠，不另加到收益率上。

**汇率。** 美元兑欧元有息差支持，兑日元一周却下跌。人民币计价的进口成本还要看离岸汇率能否抵消外盘变化。

|外汇|最近值|日变|周变|采样及解释|
|---|---:|---:|---:|---|
|美元指数DXY同篮子估算|106.209|+0.06%|+0.16%|22日欧洲统一时点，美元小幅走强|
|[欧元兑美元](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html)|1.0690|−0.16%|−0.40%|欧元下跌是篮子上行的主要贡献|
|[美元兑日元](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-jpy.en.html)|161.684|+0.04%|−0.22%|欧洲交叉价，日元周涨幅超过一周息差|
|[美元兑在岸人民币](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-cny.en.html)|6.7065|+0.03%|+0.12%|同一欧元基准交叉，非中间价|
|[美元兑离岸人民币](https://www.asiapacificex.com/exchange/operations/daily-fx-rates)|6.7104|+0.013%|未取到|亚太交易所新加坡12月23日06:10日初折算率，前一日同时6.7095，非纽约收盘|

[欧洲央行12月22日](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html)约14:10中欧时间采样，16:00附近发布。按[ICE第15.01条](https://www.ice.com/publicdocs/rulebooks/futures_us/15_ICE_USDX_Futures_and_Options.pdf#page=2)用欧元、日元及[英镑](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-gbp.en.html)、[加元](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-cad.en.html)、[瑞典克朗](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-sek.en.html)、[瑞郎](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-chf.en.html)折为每美元外币数量，按57.6/13.6/11.9/9.1/4.2/3.6%加权取几何平均乘50.14348112。21、15日同算106.141、106.041。未取到ICE官方纽约收盘，欧洲代理不能说明美国尾盘美元方向。以[12月21日有效联邦基金利率4.14%](https://fred.stlouisfed.org/series/DFF)、[欧央行12月17日决定、23日起存款利率2.75%](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261217~97b834c192.en.html?date=20261217)及[日银12月18日目标1.50%](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf#page=1)粗估，五天持美元相对欧、日利差仅1.90、3.62bp，实际远期还受基差影响。风险规避下日元回升足以吃掉套息。若美元商品跌1%，美元兑离岸人民币须升1.01%才能抵消，不将异时在离岸报价相减推断外流。

**权益与风险。** 信用利差只到21日，无法检验22日股跌是否同步传到信用市场，科技内部等权也弱，不能把损失全归给几只大股。

|指标|最新值|日变|周变|信号|
|---|---:|---:|---:|---|
|[标普500](https://apnews.com/article/wall-street-stocks-dow-nasdaq-81b7338f9b46570a9ce82b7cd2427304)（[基数](https://fred.stlouisfed.org/series/SP500)）|7318.07|−0.42%|+6.16%|美联社称多数成份上涨，市值加权仍跌|
|[纳斯达克综合](https://indexes.nasdaqomx.com/Index/Overview/COMP)（[基数](https://fred.stlouisfed.org/series/NASDAQCOM)）|24745.98|−1.08%|+7.10%|科技拖累更重|
|[纳斯达克100](https://indexes.nasdaqomx.com/Index/Overview/NDX)（[基数](https://fred.stlouisfed.org/series/NASDAQ100)）|27528.26|−1.33%|+7.00%|周涨幅仍领先|
|[纳斯达克100等权](https://indexes.nasdaqomx.com/Index/Overview/NDXE)（[基数](https://fred.stlouisfed.org/series/NASDAQNDXE)）|9643.81|−1.35%|+5.14%|当日未靠分散权重避险|
|[Cboe VIX](https://www.cboe.com/tradable-products/vix)（[基数](https://fred.stlouisfed.org/series/VIXCLS)）|17.35|+0.35点|−8.05点|保护价格较上周下降|
|美国投资级 / 高收益债OAS|96 / 357bp|−1 / −8bp|−5 / −28bp|只到21日，早于芯片下跌|
|7至10年美债ETF五日实现波动|5.17%|−0.41个百分点|+3.51个百分点|短期利率风险仍高于上周|

美股指数取12月22日纽约16:00常规收盘，VIX取[Cboe](https://www.cboe.com/tradable-products/vix)12月22日所列现货日值。标普[编制方动态表](https://www.spglobal.com/spdji/en/indices/equity/sp-500/)未返回当日行，采用美联社收市稿。纳斯达克页面自带变动栏与前收不符，统一用指数点位对FRED分发的21日、15日收盘重算。[ICE美银投资级](https://fred.stlouisfed.org/data/BAMLC0A0CM)、[高收益](https://fred.stlouisfed.org/data/BAMLH0A0HYM2)12月22日发布，周基数用14日。以[安硕7至10年美债ETF（IEF）](https://stockanalysis.com/etf/ief/history/)与[标普500 ETF（SPY）](https://stockanalysis.com/etf/spy/history/)复权收盘简单日收益，五日样本标准差乘√252估算债券波动，非期权隐波。两者同期相关系数由截至15日的+0.25降至22日的−0.69。每段仅五笔，通胀反弹仍可能让股债同跌。

[CFTC期货分项](https://www.cftc.gov/dea/futures/financial_lf.htm)12月16日持仓、[18日发布](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm)，十年美债期货043602杠杆基金多662902、空3202124，净空2539222张，占总持仓6315217的40.2%。这是跨月合计，可能含现券基差对冲，不足以确认方向性挤仓。[纳指100合并口径](https://www.cftc.gov/dea/futures/financial_lf.htm)同期净多8002张，不能外推到本周二。

**布油一周涨近13%，美国五年通胀补偿上行13个基点。** 12月22日海外期货结算对21、15日，油每桶、金每金衡盎司，美元。北京时间23日08:35起核对路透收市稿、交易所结算及行业周报，只用截点前披露。美盘已进入23日电子交易，以下不用截点后更新的报价。

| 品种 | 22日结算 | 日变 | 周变 | 参照 |
|---|---:|---:|---:|---|
| ICE布伦特原油2027年2月 | [93.90](https://www.reuters.com/business/energy/oil-holds-steady-middle-east-risks-offset-rising-supply-2026-12-22/) | +3.63% | +12.90% | 路透按当期近月，[21日90.61](https://www.reuters.com/business/energy/oil-prices-rise-supply-worries-stoked-by-middle-east-attacks-2026-12-21/)、[15日83.17](https://www.streetinsider.com/Reuters/Oil%2Bprices%2Bfall%2Bto%2Bfour-month%2Blow%2Bas%2Bdemand%2Bworries%2Boutweigh%2Bshipping%2Bthreats/27478039.html) |
| 纽约轻质原油CLG27 | [84.34](https://www.reuters.com/business/energy/oil-holds-steady-middle-east-risks-offset-rising-supply-2026-12-22/) | +3.27% | 缺同月 | [芝商所21日2月81.67](https://www.cmegroup.com/daily_bulletin/current/Section61_Energy_Futures_Products.pdf#page=1)，1月已到期，不拼接 |
| 纽约黄金GCG27 | [3607.30](https://www.reuters.com/world/india/gold-steadies-markets-await-us-inflation-data-rate-clues-2026-12-22/) | −0.79% | −3.50% | [21日3635.90](https://www.cmegroup.com/daily_bulletin/current/Section62_Metals_Futures_Products.pdf#page=2)、[15日3738.10](https://www.reuters.com/world/india/gold-drifts-higher-us-inflation-data-radar-2026-12-15/) |

**同月布油相对美油的溢价扩大。** 路透22日引述伊拉克、阿联酋附近油轮遇袭的消息。布油相对同月WTI的结算差从8.94扩大至9.56美元。海运风险能解释扩大的一部分，不能把它全部归给运费，更不能由遇袭艘数倒推减产量。21日WTI二月比三月80.92贵0.75美元，近端已带溢价。按[同日2月纽约港汽油、取暖油期货](https://www.cmegroup.com/daily_bulletin/current/Section61_Energy_Futures_Products.pdf#page=2)每加仑2.4711、3.3316美元，用42加仑一桶，三二一裂解参考为14×(2×2.4711+3.3316)−81.67=34.16美元/桶。用前结重算34.68。原油反弹时炼厂产品价差反而缩了0.51。含品级、地域和出率假设，未核22日同组结算，不外推炼厂利润。

[美国能源信息署12月16日周表](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm)显示，4日至11日当周，美国商业原油从424.555降至422.481百万桶，汽油与馏分油库存合计却增加374.6万桶，炼厂开工97.7%降至96.9%，原油净进口从每日290.6万桶降至121.6万桶。原油去库可以来自进口变少。[国际能源署12月11日月报](https://www.iea.org/reports/oil-market-report-december-2026)预计2027年日供给1.069亿桶、需求1.044亿桶。相差250万桶/日，供应若再少2.34%就足以抹去差额，尚未计算补储。11月霍尔木兹流量约1,180万桶/日，并非本周实际流量。近端运输拥堵与明年供给宽松可以并存。[美国石油协会周报日程](https://www.api.org/energy-insights/statistics/wsb)通常为周二美东16:30，[Investing日历22日记录](https://www.investing.com/economic-calendar/united-states-api-weekly-crude-stock-656)库存增加248.4万桶。与路透22日初调预计官方库存减约80万桶分属两套样本，不能当成已公布的官方意外。若23日官方报告原油与成品油同增且炼厂开工下滑，航运溢价仍可能在，终端拉动解释却要减弱。若库存同降且炼厂开工升，油价对实际收入及下一轮通胀的压力更持久。十一月核心通胀不包含十二月这次油价冲击，债券反应可能短促。

### 中国股票与利率

**股市有明显的规模差，国债和回购没有提供同等强度的避险信号。** [亚洲其他市场](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/cross_asset/trade_date=2026-12-22/part-d15201ff975510594294.parquet)按当地 22 日收盘，16:38 取得。韩国综合 5,173.41，日跌 2.21%、周涨 3.26%，[日经编制方](https://indexes.nikkei.co.jp/en/nkave/archives/data)日经225 为 61,013.60，日跌 0.69%、周涨 4.84%。韩交所和中金所动态页未能验证同日各行，相关数据取 Wind。境外科技承压会影响中国成长风格，却不能把已经出现的日间跌幅再算成隔夜冲击。

[现货](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-22/part-1ac3be613721ad8d3d97.parquet)与[期货](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)分别于 22 日 16:36、16:37 取数。[第二仓逐约](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/index_derivatives/latest.json)16:42 生成，16 个期指的收、结、量、仓逐一相等，同源算一次。以下均为指数点，收益为收对收百分比，基差取期货减现货。IH、IF、IC、IM 依次跟踪上证50、沪深300、中证500和中证1000。HO、IO、MO 分别对应上证50、沪深300和中证1000，未给中证500套用近似期权。三月合约贯穿四窗，按[21日](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/index_derivatives/snapshots/2026-12-21.json), [17日](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/index_derivatives/snapshots/2026-12-17.json), [15日](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/index_derivatives/snapshots/2026-12-15.json), [11月24日](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/index_derivatives/snapshots/2026-11-24.json)回算，不跨主力。

| 现货 / 3月期指 | 现货收盘 | 现货 1 / 3 / 5 / 20 日 % | 期指同窗 % | 3月基差 / 占现货% | 基差日变 / 周变 |
|---|---:|---:|---:|---:|---:|
| 上证50 IH2703 | 2,765.18 | -0.04 / -0.25 / -0.46 / -0.34 | -0.24 / +0.23 / +0.44 / +1.27 | -50.18 / -1.81 | -5.60 / +24.74 |
| 沪深300 IF2703 | 3,956.55 | -0.78 / -0.90 / -0.87 / -0.18 | -1.03 / -0.67 / -0.47 / +1.06 | -76.15 / -1.92 | -9.49 / +16.58 |
| 中证500 IC2703 | 6,485.18 | -1.32 / -0.78 / -1.09 / +6.10 | -1.63 / -0.86 / -0.61 / +7.97 | -144.98 / -2.24 | -18.17 / +32.77 |
| 中证1000 IM2703 | 6,132.67 | -2.02 / -1.14 / -1.02 / +5.75 | -2.28 / -1.21 / -0.68 / +7.71 | -142.67 / -2.33 | -13.47 / +21.74 |

**债券按净价点数比，不能把 T 与 TL 当成相等的久期风险。** [中金所国债期货22日Wind](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/treasury_futures/latest.json)取 15:15 后的 16:42 批次，变动对[21日](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/treasury_futures/snapshots/2026-12-21.json)、[15日](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/treasury_futures/snapshots/2026-12-15.json)同月收盘。TS、TF、T、TL 依次为 2、5、10、30 年期，成交持仓为手。

| 2027 年 3 月 | 收 / 结 | 日变 / 周变 | 成交 / 持仓 | 增仓 | 3月减6月收差 |
|---|---:|---:|---:|---:|---:|
| TS2703 | 102.810 / 102.810 | +0.004 / -0.072 | 54,101 / 91,042 | -1,349 | +0.002 |
| TF2703 | 107.095 / 107.085 | +0.010 / -0.155 | 94,305 / 224,467 | -8,965 | +0.035 |
| T2703 | 110.545 / 110.530 | +0.060 / -0.150 | 113,406 / 379,314 | -3,647 | +0.175 |
| TL2703 | 119.540 / 119.540 | +0.460 / -0.360 | 130,673 / 208,041 | +476 | +0.040 |

[回购12月22日](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/funding/latest.json)取 23 日 08:26 的版本。每格为年利率 %，括号内日变、周变 bp。银行间日加权与交易所收盘报价分列，跨年 14 天和未跨年的 7 天不可替换。基准见[21日](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/funding/snapshots/2026-12-21.json)及[15日](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/funding/snapshots/2026-12-15.json)。

| 市场 | 隔夜 | 7 天 | 14 天 |
|---|---:|---:|---:|
| 存款类机构 DR | 1.2120（-2.91 / -2.16） | 1.2683（-6.95 / -0.82） | 1.3617（-0.79 / +9.53） |
| 银行间全市场 R | 1.2595（-3.77 / +1.01） | 1.3316（-3.27 / +1.86） | 1.4778（+4.06 / +10.38） |
| 上交所 GC | 1.1300（-19.50 / +16.50） | 1.3000（-5.50 / +10.50） | 1.3750（-2.00 / +12.50） |
| 深交所 R | 1.1050（-20.00 / +16.50） | 1.3000（-5.00 / +14.00） | 1.3550（-1.50 / +12.00） |

交易所隔夜日降近 20bp，周内仍上行。按 Wind，R 比 DR 三档高 4.75、6.33、11.61bp。[新华财经22日](https://www.cnfin.com/hg-lb/detail/20261222/4512561_1.html)给的 DR 是 1.2563%、1.2853%、1.3688%，R 是 1.2756%、1.3114%、1.4174%，相减 1.93、2.61、4.86bp。两个来源都呈长端差较大，幅度不同。报价时段和修订无法统一，不把单一利差点位或方向当成去杠杆证据。国债未取到各月最便宜可交割券及基点价值，不推算精确套保手数。

### 股指期权有多贵

[22日Wind逐腿表](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/options_surface/trade_date=2026-12-22/part-fb7f6ccd69dd4c887b73.parquet)按距现货最近、购沽均有 IV 的同档均值。下表 1 月到期日为 2027 年 1 月 15 日，后一列比较 2、3 月同样算法。日、周取[21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/options_surface/trade_date=2026-12-21/part-3ccb4d1c8c7465ce4676.parquet)、[15日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/options_surface/trade_date=2026-12-15/part-b27ffb77d0539c84b7fd.parquet)同一到期滚动执行价。RR 为购减沽，实际 Delta 距 ±0.25 各不超过 0.05 才报，差用百分点。

| 系列 | 1月档 / IV% | 日变 / 周变 | 购、沽档与实际Δ | RR | 2月 / 3月 IV% | 1月持仓最大档 / 样本占比 |
|---|---:|---:|---|---:|---:|---:|
| HO2701 | 2750 / 11.405 | -0.125 / -1.210 | 2800（+0.2956）、2700（-0.2565） | -0.38 | 12.91 / 13.57 | 2800 / 20.4% |
| IO2701 | 3950 / 15.030 | -0.170 / -1.825 | 4050（+0.2497）、3850（-0.2865） | -0.50 | 16.30 / 16.96 | 4000 / 16.9% |
| MO2701 | 6100 / 27.770 | +2.105 / -2.640 | 6400（+0.2604）、5800（-0.2498） | -2.80 | 27.62 / 26.955 | 6200 / 9.5% |

**不能把模型差当作可赚的波动率。** [商品仓模型历史](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/index_derivatives/radar_history.json)与[当批原件](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/index_derivatives/latest.json)均锁定 2701，按平价远期、各侧最接近半 Delta 与 Black-76 重算。22 日结算补采截至 23 日 08:26:53，126/126 有结算，其中 70 条恰与收盘相等。表中 IV 为百分数，RR 同前，仅 22 日列两种价格基准。

| 系列 | 15→21→22日收价模型IV | 22日结价模型IV | 收 / 结 RR | 收价两翼购、沽实测Δ |
|---|---|---:|---|---|
| HO | 13.053 → 12.005 → 11.788 | 11.789 | -0.472 / -0.460 | 2800（+0.29632）、2700（-0.25578） |
| IO | 16.968 → 15.893 → 15.540 | 15.540 | -0.627 / -0.627 | 4050（+0.25028）、3850（-0.28560） |
| MO | 31.468 → 26.778 → 28.699 | 28.699 | 不合格 / 不合格 | 6400（+0.26172）、5900（-0.31695） |

MO 看跌翼在模型样本仅到 5,900 档，偏差 0.06695，按规则留空。Wind 有 5,800 档，收紧到 0.02 仍合格。对 21 日固定同档，IO 3,950 与 MO 6,100 分别变动 −0.275 和 +1.190 个百分点，后者小于滚动结果。高下行保险成本支持谨慎，不等于必跌。持仓按购沽相加，只见存量，不能由此倒推交易商净 Gamma。[盘口文件](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/index_derivatives/books/latest.json)不能提供截点同步可执行价格。

为区分方向和波动，假设按 22 日收价买一组 MO2701-C-6100 与 MO2701-P-6100，177.8 + 180.0 点，乘 100 即 35,780 元。以模型远期 6,101.895、利率假设 1.5%、剩余 24 天独立反解购沽 IV，七天后剩 17 天用 Black-76 全价重估，不做动态对冲。预留往返两腿各边一跳共 80 元、假设优惠后四笔手续费合计 60 元、占资 20 元。表中为扣 160 元后人民币，期满费用前保本界限 5,742.2/6,457.8。

| 远期相对变动 | 隐波各降5个百分点 | 不变 | 各升5个百分点 |
|---|---:|---:|---:|
| -5% | -546 | +2,850 | +6,683 |
| +0% | -11,063 | -5,816 | -570 |
| +5% | +480 | +4,157 | +8,272 |

反解 IV 分别 28.37%、29.03%，等波到第七天要低于 5,851.0 或高于 6,328.6 才有净收益。若按[中信建投期货12月18日新户标准](https://www.cfc108.com/zxjtqh/kfzx/rszn/gssxfgs/index.shtml)每手每边 60 元，四笔共 240 元，总成本升至 340 元，表内每格再少 180 元，保本界限扩大至 5,847.3/6,332.4。即使出现较大单边波动，隐波回落仍会侵蚀获利。持有到期最多损失权利金及相关费用，裸卖则承担跳空；眼下无足够证据认为这段时间值得买或卖波动。

## 3. 当前定价与关键分歧

**需要看到核心通胀放缓后中段收益率继续下行，才值得承担节日跳空风险。** [美联储12月9日](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)已加息25bp至4%至4.25%。[CME第245期12月21日最终结算表第10节第1页](https://www.cmegroup.com/daily_bulletin/current/Section10_Interest_Rate_Futures_Continued.pdf)中2027年2、6、12月联邦基金期货（ZQG27、ZQM27、ZQZ27）为95.650、95.315、95.300，100减价格得月均隐含4.35%、4.685%、4.70%，较21日有效利率高21、54.5、56bp。尚无22日同版结算。远端略高于[美联储12月预测](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)的2027年底政策中位4.6%，月份均值和年末目标有口径差，不能认定多定价了一次加息。

[BEA于11月25日披露](https://www.bea.gov/news/2026/personal-income-and-outlays-october-2026)9、10月核心PCE均环比+0.3%，10月实际消费近乎持平。[克利夫兰联储12月22日模型](https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting)对11月总项、核心分别估+0.06%、+0.25%，12月核心仍估+0.28%。总项回落已在模型内，核心0.25%又恰在一位小数取整边界。单月0.2%、0.3%若持续一年分别相当于2.43%、3.66%。另据[世界黄金协会12月21日周报第5页所列彭博调查](https://www.gold.org/download/file/21490/WMM_21_Dec_2026_Twice_the_fun.pdf#page=5)，核心环比预估已从前值0.3%降至0.2%，耐用品订单预估−0.7%。与这份调查比，只有低于0.2%才算额外降温。0.2%本身只过初筛，价格是否留出继续上涨的空间才决定选择。调查与模型均不等于截点实时共识。若增长修订偏强或新券需求弱，即使核心回落，期限补偿也能吞掉全部价差。

**芯片走弱能否换来更广的上涨？** [景顺标普500等权ETF（RSP）](https://www.invesco.com/us/en/financial-products/etfs/invesco-sp-500-equal-weight-etf.html)按[12月21日持仓](https://stockanalysis.com/etf/rsp/holdings/)，博通0.25%、甲骨文0.24%，仍有科技敞口。12月22日[RSP](https://stockanalysis.com/etf/rsp/history/)跌0.13%而SPY跌0.38%，但对15日复权仅涨3.80%，落后SPY的6.17%。纳百等权同步跌、[安硕罗素2000 ETF](https://stockanalysis.com/etf/iwm/history/)跌0.75%，与部分大盘股相对抗跌更相符。只有等权自身突破且继续跑赢市值加权，才有理由把相对抗跌外推为广度扩张。

## 4. 统一机会榜

空仓保留对数据的选择权。投资吸引力依次为逻辑、赔率与凸性、催化、价格与期限、拥挤与技术，上限 25、25、20、15、15。按触发后最贵容许价格估算，不给前收价下的纸面赔率加分，也不把保本胜率当获胜概率。

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| G1 | IEF 多1 | IEF=90.76美元×1@2026-12-23 05:00常规收盘 | 最多3个美股交易日 | 17/13/17/10/8=65 | 非商品/中 | 待触发 | 【G1｜触发12月23日21:30美国11月核心PCE环比≤0.2%且22:35首根5分钟IEF收盘与此后首笔卖一均在90.84至90.89美元；撤销任一条件不符、确认前常规盘最低≤90.65或最高≥91.45、预计交易摩擦超过0.04美元或22:36前未成交】 |

【G1】催化时间明确，主要扣分在单月取整、供给压力及成交后余量。实际消费停滞与中段利率已上行支持等确认，核心预测和期限溢价上升构成反证。拿掉利率交易，最强替代是RSP参与美股上涨面扩大，但突破确认价已高于保守收益风险门槛的最高买价，撤回。

## 5. 研究与交易卡

**【G1】只研究通胀弱、利率先小幅回落、随后继续下行的路径。** [安硕12月21日](https://www.ishares.com/us/products/239456/ishares-710-year-treasury-bond-etf)列IEF有效久期6.89年、30天SEC收益率4.84%、买卖中位价差0.01%，隔日用作一阶近似。[交易所历史页](https://www.nasdaq.com/market-activity/etf/ief/historical)不提供可核同日行，以下ETF价格均取Stock Analysis所载标普全球市场情报12月22日16:00美东常规收盘。以[IEF](https://stockanalysis.com/etf/ief/history/)当日高90.83确认突破，以21日低90.65认错，以16日复权收盘91.45作为回补目标。[18日除息0.33391美元](https://stockanalysis.com/etf/ief/dividend/)已扣，23日买入不享当期派息。

|要素|每股美元，均为北京时间|
|---|---|
|工具、触发和放弃|按【G1】。BEA初值发布后再看常规盘09:30至09:35美东合并成交，首根指22:30:00起、22:35:00前的合资格常规成交，取最后一笔；确认后只检验首笔全国最佳卖价，按该卖价一次限价，只接受一次申报，过时撤余单，未成不追。限价只能约束最高买价，若成交价改善到90.84以下，照记成交并按突破失效在可得买一退出，不倒删交易。截点数据未发，尚未触发。|
|退出|常规盘以全国最佳买价先到91.45止盈、跌至或低于90.65止损，跌穿21日低点即视为宽松预期未能压低中段收益率。否则12月29日04:55按可得买一退出，含23、24、28日三场。|
|持有和成本|全额美元现金，无借券、展期、额外保证金。按[12月21日SOFR](https://fred.stlouisfed.org/series/SOFR)4.17%估五个日历日资金机会成本（假定正常交收间隔，24日至29日，年化按365天折），另预留往返费税和执行偏差0.04美元，含约0.01价差及0.03缓冲。用固定五日成本保守比较早退。目标和止损按价格变化算，已含基金内应计收益，不重复加息。|

|入场假设|总成本|目标净利 / 计划净损|净盈亏比 / 两状态保本胜率|
|---|---:|---:|---:|
|90.76，仅作未确认基准|0.092|0.598 / 0.202|2.96 / 25.23%|
|90.84，确认后下沿|0.092|0.518 / 0.282|1.84 / 35.24%|
|90.89，确认后上沿|0.092|0.468 / 0.332|1.41 / 41.49%|

**只能买到温和反应。** 设成交价为P、成本C=0.04+P×4.17%×5/365。主观要求净赚至少为计划净损1.4倍，为假期流动性留余量。联立91.45−P−C≥1.4×(P−90.65+C)及突破条件，得90.83＜P≤90.8914，按美分取表中区间。确认前价格不动就不触发；若通胀显著降温已将价格推到90.90，盈亏比降至1.34，方向正确也放弃。以1.4倍为门槛，上沿对应总成本极限0.0933，交易摩擦若翻倍，数学上限只余90.85，按原案直接撤销。若改为按成交至最后退出约5.26天计，上沿成本约0.0946，数学上限收窄到90.88。这仅是敏感性测试，原案以五天交收间隔计。

**买入后仍要再跌约8bp。** 上沿每基点净值变动约0.0626美元。用年化4.84%估五天持有收益0.060美元，忽略凸性和持仓漂移。好情景下组合收益率再降8bp可接近目标。基准是政策路径未被单月数据改变，收益率不变时含息退出净亏0.032，价格完全不动净亏0.092，跌0.5bp仍近乎打平。坏情景是供给挤压，按计划损失0.332，若停牌复牌或跳空低于入场1%或2%，净亏约1.001或1.910。仅在常规盘管理风险，延长时段的价格保护无法锁住止损。全额现货本金极端可损尽。美元对人民币跌1%，即使到目标，以期初汇率折回也约亏0.446美元等值。保本胜率仅对应二元退出，缺乏节日样本支持把它当作实胜率。

**相同期限的替代。** 价格均按12月22日美股常规收盘，成本同样计五天占资，以每股计划损失作分母。

- 同一利率判断下，[安硕20年以上美债ETF（TLT）](https://www.ishares.com/us/products/239454/ishares-20-year-treasury-bond-etf)久期14.83年，SEC收益率5.37%。[收79.88](https://stockanalysis.com/etf/tlt/history/)，以当日高低外1美分80.11、79.78作突破价和止损，16日复权81.31为目标。往返摩擦0.04，总成本0.086。按前收目标净利/净损1.344/0.186，确认价1.114/0.416，价格不变亏0.086、跳跌2%亏1.688，确认后盈亏比2.68、保本27.17%。但止损仅距约3.3bp，止损价差约为近五日单日波动的0.73倍（年化8.97%）；上沿IEF止损约4.8bp。若中段再跌3bp，IEF净赚0.156，长端不动则TLT含息净亏0.027。按同等计划风险，长端须跌约1.87bp才追平。长端同步下行时TLT可胜出，若期限溢价继续抬升则相反，故不以高目标赔率优先选它。
- 不依赖降息的替代是RSP，押注上涨范围扩大。[21日已除息0.80737](https://stockanalysis.com/etf/rsp/dividend/)，取[18日高216.50](https://stockanalysis.com/etf/rsp/history/)按复权系数214.23/215.04折至215.68，近两日低213.68再低1美分退出。单股往返摩擦假设0.08，含占资共0.203。前收214.52下目标净利/净损0.957/1.053，盈亏比0.91、保本52.37%；若突破两日高215.10后以215.11买入，只余0.367/1.643，盈亏比0.22、保本81.74%，价格不变亏0.203，跳空跌2%亏4.505。与5股IEF计划损失1.660接近，但等权策略的1.4倍门槛只允许买到214.30，交集为空。即使把目标改为9日复权217.44，仍仅1.29倍。二者都怕通胀超预期，不能按近期负相关假定可相抵。空仓相对现金收益为零，优于两笔基准情景。

## 6. 黄金专题

**这次海运风险先推高了原油，黄金反而连续下跌。** 二月金周跌3.50%，同期美国十年实际利率高9个基点，美元同篮子估算仅升0.16%。机会成本比单纯汇兑更有解释力。但22日实际利率小降1个基点、黄金仍跌，利率也解释不了全部卖压。黄金对政策信用有保护作用只是情景判断，合约本身没有给持有人保底。

[世界黄金协会12月3日](https://www.gold.org/goldhub/gold-focus/2026/12/central-bank-gold-buying-marches-october)的十月央行净买入为40吨，其中中国26吨。[12月21日周报第15–16页](https://www.gold.org/download/file/21490/WMM_21_Dec_2026_Twice_the_fun.pdf#page=15)列示截至12月16日COMEX管理资金净多约341吨、全部口径净多518吨。截至18日一周，实物黄金ETF流入4.744亿美元、增加3.9吨，北美增7.6吨而欧洲减3.9吨。月度买盘和地区分化未能阻止截至22日的三连跌。若美元与实际利率仍高而二月金收复15日结算，随后一周欧洲也转入，我会提高对避险需求的判断。仅靠金债同涨，不能证明两者相互分散。

### 看对反弹，还剩多少收益

[芝商所公告时间](https://www.cmegroup.com/market-data/daily-bulletin.html)显示初版约在次日芝加哥零时，即北京时间14时。截点未到22日同批公告时间。以下只比较**21日结算时就能同时估值的结构**，拒绝把22日二月金和21日四月期权拼成现价。[第245期第62节第2、4页](https://www.cmegroup.com/daily_bulletin/current/Section62_Metals_Futures_Products.pdf#page=2)四月黄金GCJ27和微型MGCJ27均结3665.30。按[第64节第1、30页](https://www.cmegroup.com/daily_bulletin/current/Section64_Metals_Option_Products.pdf#page=30)及[第31页](https://www.cmegroup.com/daily_bulletin/current/Section64_Metals_Option_Products.pdf#page=31)，2027年4月OG看涨3月24日到期，买3700、卖3900各一，权利金163.90和91.30，Delta约0.490和0.327，成交6及41手。按[芝商所黄金合约说明](https://www.cmegroup.com/cn-s/education/files/fact-card-gold-futures-options.pdf#page=2)标准100盎司、[微型10盎司](https://www.cmegroup.com/markets/metals/precious/e-micro-gold/overview)，组合净付7,260美元，初始约16.3盎司方向暴露。

以结算到七天后同刻为标准化比较，时间由93天减至86天。美式期货期权800步二叉树，风险中性下期货无漂移，年贴现4.5%为假设。按两腿权利金反算年化隐波24.60%和24.52%，两腿平移，不假设能成交在结算。费用滑点合计300美元、资金约7美元。微型用两手，名义73,306美元，计往返与保证金资金成本合计60美元（压力情景不假定保证金封顶）。表中净损益均为美元。

| 四月期货情景 | 隐波降5个百分点 | 不变 | 升5个百分点 | 多两手微型 |
|---|---:|---:|---:|---:|
| 跌5% | −4,163 | −3,240 | −2,578 | −3,725 |
| 横盘 | −830 | −376 | −88 | −60 |
| 涨5% | +3,106 | +2,794 | +2,552 | +3,605 |

横盘耗时，涨后升波也会抬高空头腿的回补成本。不变波动率下七天需约3687美元才保本。若四月金走出二月合约22日同样的跌幅后停住，七天损失约861美元。直接卖空两手微型虽在跌5%时可赚约3605美元，但反弹5%会亏约3725，跳涨10%亏约7391，还需补保证金。若价差完整持有到期，净收益为每盎司高于3700部分、上限200，再扣72.60，乘100。费用前盈亏平衡3772.60，最多赚12,740、亏7,260。提前指派、平仓失配或行权后期货暴露另计。

### 配一张长债看涨能保护什么

[同日第42节第1、2、11页](https://www.cmegroup.com/daily_bulletin/current/Section42_10YrNote_5yrNote_2yrNote_30YrBond_Options.pdf#page=11)四月美国30年国债期权OZBJ27的107看涨3月25日到期，六月ZBM27结105又25/32，期权结算栏207按2又7/64点读。[芝商所CBOT规则18A01.C及D.2](https://www.cmegroup.com/rulebook/CBOT/II/18A.pdf)规定四月非季月对应随后六月期货，每点1,000美元，通常每跳1/64点即15.625美元。成本前权利金2109.38美元。整组四月看涨当日零成交，持仓128手，流动性是实质约束。按同一模型94天到87天，反推隐波12.51%，预留费用及占资52美元。六月债期货跌2%、横盘、涨2%时不变波动净损益分别约−936、−150、+903美元。若隐波降两个百分点，依次为−1,282、−553、+494，升两个百分点则为−574、+254、+1,315。到期每点高于107付1000美元，扣权利金后费用前打平109.109375。

金价差和债看涨各一组，权利金合计约9369美元。金跌5%债跌2%时合亏4176美元，债隐波即使升两点，组合仍亏3814。金涨5%债涨2%则合赚3697。金涨债跌仅赚1858。**实际利率冲击下，增加债看涨反倒扩大损失。** 当前既不押注这种组合，也不裸空黄金。

## 7. AI 专题

**硬件供应商的订单兑现了，云厂商还在为这些订单垫付现金。** 最值得跟踪的变化是现金流增长能否摆脱少付设备款、供应商融资或预收客户款的影响。以下均为各公司独立财季，单位百万美元，营业利润用 GAAP，现金余量为经营现金减列示的购建支出，不将各季机械相加。

| 财季截至、披露原件 | 收入 | 营业利润 | 经营现金 | 购建支出 | 现金余量 |
|---|---:|---:|---:|---:|---:|
| [微软 MSFT，9月30日，10月28日](https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm) | 92,279 | 45,915 | 58,000 | 39,367 | 18,633 |
| [博通 AVGO，11月1日，12月9日](https://www.sec.gov/Archives/edgar/data/1730168/000173016826000089/avgo-11012026x8kxex99.htm) | 35,442 | 19,436 | 14,289 | 945 | 13,344 |
| [应用材料 AMAT，10月25日，11月12日](https://www.sec.gov/Archives/edgar/data/6951/000162828026073360/exhibit991q42026earningsre.htm) | 约10,410 | 约3,660 | 3,300 | 684 | 2,616 |
| [维谛 Vertiv VRT，9月30日，10月28日](https://www.sec.gov/Archives/edgar/data/1674101/000162828026067707/q32026exhibit991vrt10282026.htm) | 4,313 | 约984 | 794 | 139.1 | 654.9 |

**芯片和网络。** 博通收入同比多 17,427，半导体从 11,072 增至 26,534，贡献 15,462，基础软件从 6,943 到 8,908，贡献 1,965。成本增加 5,691，期间费用减少 192，营业利润正好多 11,928。[10-K分部说明](https://www.sec.gov/Archives/edgar/data/1730168/000173016826000094/avgo-20261101.htm)中定制计算和互联网络在同一业务内，不能把整段都归给单一芯片。AI 半导体收入 22,300，同比约增 245%。下季公司指引总额 38,700、AI 26,000，两者相减，其他收入隐含由 13,142 降至 12,700。这一轮业绩对 AI 增量的依赖在提高。

[博通现金流附表](https://www.sec.gov/Archives/edgar/data/1730168/000173016826000089/avgo-11012026x8kxex99.htm)从净利 15,719 加回非现金及其他 4,821，应收、库存各用 6,199 和 1,210，应付和雇员项贡献 2,162、227，其他流动项目用 1,265、长期项增 34，得 14,289。扣支出后较去年 7,466 增 5,878，却比上季 14,197 − 532 = 13,665 少 321。仅须应收占用减少 321 就能抵消这个环比落差，其他条件不变。若靠延付供应商，现金改善的质量较低。

按[12月22日博通常规收盘](https://stockanalysis.com/stocks/avgo/history/) 388.94 美元，季度摊薄盈利 3.22 静态年化约 30.2 倍。假设倍数压到 25 倍，要每季 3.8894 美元才能守价，较本季多 20.8%。若盈利只增 10%，对应约 354.2 美元，低约 8.9%。这是估值敏感度，未取得同日全市场一致预测。高收入指引已经公开，超出 AI 收入指引、非 AI 收入不再缩和应收周转改善同时出现，才更支持提高盈利预期。

**云、软件、设备和电力。** [微软10月28日披露](https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast) Azure 等收入增 48%，集团收入多 14,606，销售成本多 5,677，毛利多 8,929。营业利润同比多 7,954，差额 975 被营业费用吸收。经营现金由 45,057 升至 58,000，购建支出却从 19,394 增至 39,367，现金余量反降 7,030。若购建不降，须有 65,030 经营现金才回到上年 25,663 余量。融资租赁与未来承诺不在这条现金减法内。

设备端应用材料季度毛利率 50.4%、经营现金由 2,828 增至 3,300，领先于晶圆厂新产能转化为终端利润。供电与散热端 Vertiv 收入、营业利润上年约 2,676、517，新增营业利润占增量收入约 28.5%。经营现金从 482.7 增至 794，扣购建和另列的资本化软件 2.7 后为 652.2，去年为 482.7 − 45.2 − 1.5 = 436.0。下游延后机房交付有机会先节省云厂商现金，却延后设备验收。四家公司并无可核的逐笔客户对应，不把相关性写成同一合同。行业 ETF 混合芯片、设备和网络，未经逐只持仓与估值配对，不拿它表达这笔现金时差。

### 甲骨文的现金改善要跨过两道门槛

**甲骨文的自由现金流即使改善，也很难单凭这一点确认 AI 回款加速。** 据[甲骨文 12 月 14 日业绩公告及现金流附表](https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-ex99_1.htm)，截至 11 月底的 2027 财年上半年，收入、营业利润分别同比增 34%、57%，经营现金流由 102.06 亿增至 295.10 亿美元。新增 193.04 亿中，带重大融资成分的客户净预付款占 118.67 亿（61.5%），剔除这项后仍增长 72.9%。同期资本开支从 205.35 亿升至 593.24 亿美元，自由现金流降至负 298.14 亿美元。

按公司全年资本开支 900 亿至 950 亿美元、下半年自由现金流约负 50 亿美元的指引，下半年资本开支比上半年少 236 亿至 286 亿美元，足以解释自由现金流改善额的 95% 至 115%。但[同份公告的净现金支出表](https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-ex99_1.htm)还给出另一道约束。全年资本开支净现金支出约 700 亿，上半年已用 434.59 亿。要同时兑现两项现金指引，下半年经营现金流扣除上述净预付款后，须约为 215.41 亿美元（700 − 434.59 − 50）加上资本开支相关短期融资与长期供应商融资的合计净流入。净流入为零时，相比上年同期的 171.79 亿要增 25.4%。若净流入维持上半年的 39.98 亿，则要增 48.7%。

[管理层 12 月 14 日称](https://s23.q4cdn.com/440135859/files/content_files/Oracle_Q2_FY2027_Transcript.pdf#page=3)，因监管变化移除的合同金额在 12 月前几周已由新签合同补足。但[12 月 15 日 10-Q 附注 1](https://www.sec.gov/Archives/edgar/data/1341439/000119312526497485/orcl-20261130.htm)另列待退客户预付款，流动负债 65 亿、非流动负债 68 亿美元，不能全计入本财年下半年。下一季先核退款和供应商实际提款。待截至 2027 年 5 月的半年数据披露，若剔除净预付款后的经营现金流超过按实际融资重算的门槛，再上调对公司现金回收能力的判断。这仍不能单独证明 AI 利润率改善。（原件均于北京时间 12 月 23 日 08:34–08:35 取得。）

## 8. 中国股指与公司专题

**一天看大盘抗跌，两天看小盘反弹尚未消失，空仓优于追空。** 对[22日广度](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/market_breadth/trade_date=2026-12-22/part-c96102e1fc8edd395996.parquet)，上证50、沪深300、中证500、中证1000上涨数依次 27/50、146/300、162/499、196/999，上涨股成交占比 40.83%、32.05%、30.47%、22.43%。[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/sector_rotation/trade_date=2026-12-22/part-96c804e778056747f1b6.parquet)通信、电子跌 6.35%、4.22%，剔除两行业，沪深300其余 139/235 上涨、上涨股占成交 59.59%，中证1000仅 190/847、28.99%。这是剔除检验，不冒充按自由流通权重分解指数点数。

但把起点从 21 日收盘前移至[18日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)，按[18日指数](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)到[22日指数](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-22/part-1ac3be613721ad8d3d97.parquet)计算，中证1000累计 +0.041%，沪深300 −0.856%。固定[21日反弹](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-21/part-b04149733ce6b4027766.parquet)且[22日有效](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-22/part-9544c0211ed84319800a.parquet)的 816 家中证1000股票，672 家次日回落，但按逐日涨跌幅连乘仅 271 家两天累计为负，524 家仍为正、21 家持平。23 日收盘以同一基点检验，负收益≥409 家视为大半反弹失守，若少于 271 家且中证1000跑赢沪深300，撤销大盘相对占优判断。其余仍属低确信，缺值上下界若跨门槛则不判。亚洲股指下跌及隔夜美股科技走弱加强对成长股隔夜风险的警惕，未改变这两个本地判据。

**用旧成分再算一次。** 依[12月11日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)和 22 日同一天的成交与有效收益，去掉停牌及零成交。每格为上涨家数/有效家数、上涨组占有效成交额。14 日到 22 日的四组名单未变。按 5,583 只正市值排序，最前 300 家与沪深300重合 260 家，最后 1,000 家与中证1000没有重合。另按有效股票市值五分组，最高组 1,115 家与四指数有效成分依次重合 50、300、482、219 家，最低组均无重合。不能用最小市值股代替实际成分。

| 范围 | 旧名单 | 留样 | 新名单 | 换出 | 换入 |
|---|---|---|---|---|---|
| 上证50 | 30/50，47.95% | 26/45，46.39% | 27/50，40.83% | 4/5，90.61% | 1/5，5.22% |
| 沪深300 | 155/300，36.44% | 144/270，36.20% | 146/300，32.05% | 11/30，43.00% | 2/30，1.52% |
| 中证500 | 150/499，25.60% | 148/449，32.51% | 162/499，30.47% | 2/50，1.50% | 14/50，17.31% |
| 中证1000 | 210/999，23.50% | 191/899，25.32% | 196/999，22.43% | 19/100，11.44% | 5/100，4.45% |

沪深300的上涨家数是否过半取决于名单。相对强弱在三种整体样本中都不变，改变结论的仍是把周一反弹收入观察窗。

**合约选择。** [12月22日收结及量仓](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)对[21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-21/part-1ce7968d62562ffeaf3d.parquet)同约，基差仍为期货减现货。末列从同品种 1 月合约减当行合约，括号内为该差的日变动。各合约成交与持仓为手，不将某月增减当作方向资金。

| 期指 | 收 / 结 | 成交 / 持仓 | 增仓 | 收基差 / 日变 | 1月减本月（日变） |
|---|---:|---:|---:|---:|---:|
| IH2701 | 2,752.4 / 2,751.4 | 11,664 / 22,663 | +1,891 | -12.78 / -4.00 | — |
| IH2702 | 2,733.2 / 2,732.0 | 821 / 927 | +157 | -31.98 / -3.20 | +19.2（-0.8） |
| IH2703 | 2,715.0 / 2,715.2 | 22,923 / 55,320 | +1,492 | -50.18 / -5.60 | +37.4（+1.6） |
| IH2706 | 2,667.2 / 2,666.4 | 3,738 / 12,824 | +682 | -97.98 / -5.20 | +85.2（+1.2） |
| IF2701 | 3,935.6 / 3,937.6 | 27,252 / 64,086 | +677 | -20.95 / -3.09 | — |
| IF2702 | 3,908.4 / 3,909.2 | 3,824 / 3,740 | +987 | -48.15 / -5.89 | +27.2（+2.8） |
| IF2703 | 3,880.4 / 3,883.4 | 52,527 / 150,932 | +4,617 | -76.15 / -9.49 | +55.2（+6.4） |
| IF2706 | 3,800.0 / 3,800.4 | 8,544 / 66,677 | +2,070 | -156.55 / -5.69 | +135.6（+2.6） |
| IC2701 | 6,445.4 / 6,455.4 | 36,629 / 62,859 | -2,671 | -39.78 / -7.77 | — |
| IC2702 | 6,388.0 / 6,401.6 | 2,793 / 2,754 | -6 | -97.18 / -17.37 | +57.4（+9.6） |
| IC2703 | 6,340.2 / 6,350.2 | 82,998 / 150,011 | -2,720 | -144.98 / -18.17 | +105.2（+10.4） |
| IC2706 | 6,167.4 / 6,176.8 | 16,039 / 57,918 | +2,289 | -317.78 / -21.97 | +278.0（+14.2） |
| IM2701 | 6,099.2 / 6,105.0 | 68,153 / 114,394 | -5,199 | -33.47 / -0.27 | — |
| IM2702 | 6,042.2 / 6,055.0 | 4,737 / 4,570 | -484 | -90.47 / -7.87 | +57.0（+7.6） |
| IM2703 | 5,990.0 / 5,999.6 | 196,336 / 253,331 | -83 | -142.67 / -13.47 | +109.2（+13.2） |
| IM2706 | 5,813.4 / 5,823.0 | 33,314 / 118,618 | +2,773 | -319.27 / -15.07 | +285.8（+14.8） |

IM2703 成交最活跃，收基差走低 13.47 点，持仓只少 83 手。IM2701 基差仅低 0.27 点，自身减仓 5,199 手。两月收差扩大 13.2 点，空近多远会受损，近远收敛没有统一到期日。四个月合计 IF 增仓 8,351，IM 减仓 2,993。TL 日涨 0.46 点但周跌 0.36 点，人民币交叉价变化有限，跨年回购成本高于一周，缺乏从普遍流动性冲击推断持续卖出的证据。

**资金要看同一交易日。** [22日基金表](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/etf_flow/trade_date=2026-12-22/part-a8d46651b7ab1fd6b6c4.parquet)35 只确认数为零，[融资逐股](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/margin_financing/trade_date=2026-12-22/part-007f23001cb087c46e83.parquet)零覆盖。[21日确认行](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/etf_flow/trade_date=2026-12-21/part-1fb48573af4255d9ad5d.parquet)按与[18日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/etf_flow/trade_date=2026-12-18/part-f80d9d46fecfc15e50a3.parquet)的份额变化乘净值估算，无折算假设下，沪深300和中证1000各五只约净申购 37.49、40.16 亿元，前者四只正、一只零，后者五只均正。510300 和 159845 分别占各组净申赎绝对值合计的 86.4% 和 39.9%，剔最大贡献各余 5.10、24.13 亿元。摘要对前一交易日的可用数与明细有异，故仅作敏感性。[21日融资](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/margin_financing/trade_date=2026-12-21/part-14c2ff8377433a6c5864.parquet)对[18日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/margin_financing/trade_date=2026-12-18/part-8e18e36c964e09f15625.parquet)同股，沪深300的 299 家增加 5.078 亿元，中证1000的 931 家减少 0.584 亿元。两类资金并不一致，无法借此断定 22 日资金撤出。

**同一方向，价格却不给空间。** [中信期货合约表](https://www.citicsf.com/zt/2020/jr2020/indexQD.html)列 IF/IM 每点 300/200 元。按[中信建投期货12月18日新户标准](https://www.cfc108.com/zxjtqh/kfzx/rszn/gssxfgs/index.shtml)假设隔夜开平各万分之 0.92，每腿每边一跳 0.2 点，1 至 5 个交易日多 IF2701 一手、空 IM2701 一手。IF 不动，IM 相对 6,099.2 跌/涨 30 点的目标和止损下，单空净 +5,696/−6,305 元，组合净 +5,359/−6,642 元。组合原地退出约亏 642 元，若确认后 IM 已先跌 10 点而目标不变，净额变 +3,359/−8,642 元。净赚至少等于计划净损要求 IM 卖价至少 6,102.6 点且不能已碰逆向价。一比一并非市场风险中性，组合按收盘名义净空 3.916 万元。按相同假设两腿均涨约 1% 至 IF 3,975.0、IM 6,160.2，组合毛亏 380、扣费约亏 1,024 元，单空约亏 12,506 元。此处隔夜对照尚未扣保证金占资，计入只会更差。风格正确而贴水收窄 27 点时，现货跌 30 点只留期指 3 点、毛利 600 元，仍亏。上面的 MO 跨式也会因时间损耗亏损，两类都放弃。

### 两个极端样本里，谁更值得跟踪

**先跟踪中际旭创（300308.SZ）的设备款和客户回款，两家都不建仓。** 三六零（601360.SH）回款改善，毛利尚未覆盖销售、研发等开支。中际旭创的单季购建支出已有经营现金覆盖，是否能持续取决于尚未付清的扩产成本。

数据仓全量筛选，本轮核对原始行值。[12月22日筛选表](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/radar_stock_candidates.json)覆盖5,583家，剔除停牌8家后涨、跌、平各1,081、4,404、90家。市值齐全，361家缺行业。两组可比、五日收益与成交额倍数可算且当天成交至少1亿元的2,393家中，单日同时跑赢、跑输两组中位数至少5个百分点的各111、109家，各取成交额最大者。两股同属最大市值五分组（1,115家）。五日为12月16日至22日，成交倍数对前五个交易日均值。行情字段最晚于22日16:37:06取得。

| 12月22日收盘与原始行 | 股价（元）／成交（亿元）／倍数 | 当日涨跌／五日涨跌 | 当日超额（行业／市值，百分点） | 五日超额（同序） |
|---|---:|---:|---:|---:|
| [三六零 601360.SH · 06.csv 第264行](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/stock_rows/06.csv#L264) | 9.20／43.38／5.23 | +5.02%／+14.43% | +7.98／+5.70 | +12.30／+15.72 |
| [中际旭创 300308.SZ · 03.csv 第383行](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/stock_rows/03.csv#L383) | 401.43／177.66／1.15 | −9.91%／−4.01% | −5.82／−9.23 | −2.61／−2.72 |

计算机335家、通信122家当日中位数分别为−2.96%、−4.09%，大市值组为−0.68%。中际旭创的极端弱势集中在最后一天。以下按两家公司及代码检索至北京时间12月23日08:32可见的定期报告及近期公告。财务金额均为人民币亿元，单季收入和利润取三季报，单季成本与现金流用前三季减半年，均先算后取整。购建支出指购建固定资产、无形资产和其他长期资产所付现金。

| 公司及披露原件 | 2026年期间 | 收入／成本 | 归母／扣非归母 | 合并净利 | 经营净现金／购建支出 | 两者之差 |
|---|---|---:|---:|---:|---:|---:|
| [三六零 10月30日三季报](https://static.cninfo.com.cn/finalpage/2026-10-30/1225642827.PDF#page=1) | 1—9月 | 63.25／19.39 | 3.24／1.98 | 3.14 | 1.20／2.12 | −0.92 |
| [三六零 8月20日半年报](https://static.cninfo.com.cn/finalpage/2026-08-20/1225483359.PDF) | 第三季 | 21.53／6.73 | 1.08／0.44 | 1.05 | 1.77／0.88 | +0.89 |
| [中际旭创 10月30日三季报](https://static.cninfo.com.cn/finalpage/2026-10-30/1225643953.PDF#page=2) | 1—9月 | 695.47／372.81 | 222.38／221.10 | 240.95 | 80.08／91.61 | −11.52 |
| [中际旭创 8月22日半年报](https://static.cninfo.com.cn/finalpage/2026-08-22/1225491753.PDF) | 第三季 | 277.69／148.26 | 85.87／90.18 | 93.62 | 62.09／43.59 | +18.50 |

**三六零的关键是毛利能否覆盖日常开支。** 前三季毛利同比增3.01，销售费用省1.21。三季度收入同比降3.94%，毛利从15.38降至14.79，扣销售、管理、研发及税金附加后还差0.69。同期利息收入1.36，联营合营投资收益从1.28降至0.66。单季非经常损益净额0.64，含税前补助0.26及金融资产相关收益0.44。[上交所601360公告页](https://www.sse.com.cn/assortment/stock/list/info/announcement/index.shtml?productId=601360)的动态列表未完整显示，据[公告目录](https://vip.stock.finance.sina.com.cn/corp/go.php/vCB_AllBulletin/stockid/601360.phtml)核到[12月16日公司公告第2026-046号](https://file.finance.sina.com.cn/211.154.219.97%3A9494/MRGG/CNSESH_STOCK/2026/2026-12/2026-12-16/692B3AD95E-3FB6FB4AF8BC0062E944358DE7BD835D.PDF#page=1)，涉及创投基金同一控制下的合伙人变更，公司称所持权益不变。此次检索未见22日晚可上调盈利的公司原件。

回款提供了看多的理由。第三季经营净现金减购建支出由上年同期−4.88升至+0.89。前三季销售收现同比增3.94，购货和职工付款分别少1.23、1.26，其他收支净拖累1.86，经营净现金由−3.38转正。按期末减年初的应收账款、存货、预付减应付账款估算，净占款增加0.85（−1.58＋2.10＋0.53−0.20），合并净利与经营净现金仍有1.09差额未由这四项解释。按[12月22日总市值字段](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-22/part-9544c0211ed84319800a.parquet)643.96测算，即使假设给50倍扣非市盈率，未来四季季均扣非归母仍需3.22，远高于三季度0.44。先等新增付费收入扣除获客与算力成本后填平0.69的缺口，再看现金结余能否延续。若推广支出反弹而收入不增，盈利修复逻辑失效。

**中际旭创的分歧在于扩产能否自筹。** 公司将前三季增长归因于800G、1.6T光模块出货，毛利率由上年同期40.74%升至46.39%。三季度汇兑损失约6.78，其中港股募集资金相关汇损约3.90，计入相应利息后这笔募集资金净拖累归母约2.54。另有股权投资公允价值变动拖累归母约4.40，已反映在单季非经常损益净额−4.31中。售价与销量各自贡献、套保后的净敞口未能分拆，汇损不宜全额加回。

前三季合并净利比经营净现金多160.87。按相同四项估算，净占款增加170.14（110.32＋111.97＋14.33−66.48），其余项目净抵消9.27。两家公司的净占款估算均未调折旧、税项、票据和非现金变动。第三季销售收现256.51，相当于收入的92.37%，高于上半年78.64%。这支持回款改善，跨期收现仍会影响比率。扣购货付款195.36，加退税25.41，减职工和税费支出20.69及其他净流出3.78，经营净现金为62.09。

另一种解释是扩产付款滞后。其他应付款从6月底25.64升至9月底56.51，公司称年内增量主要来自设备和工程款。若下一季重复第三季收支，再额外结清相当于这30.87增量约60%的设备款，18.50结余就会耗尽。付款进度未知，这是压力测试。

[港交所披露时间](https://www1.hkexnews.hk/search/titlesearch.xhtml?category=0&market=SEHK&stockId=1000311764)为12月22日16:50。[中际旭创回购报表第4页](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1222/2026122200410.pdf)显示，当日在深交所回购24.84万股留作库存股，金额约1亿元，仅占成交额0.56%。公告发布在A股收盘后。将[12月7日注销公告](https://static.cninfo.com.cn/finalpage/2026-12-07/1225712494.PDF#page=1)列示的11.7226亿股（含H股）统一按A股价折算，权益价值4,705.79亿元，未按港股价格分别计值。假设15倍扣非市盈率，未来四季季均扣非归母需78.43，较第三季低13.0%。若下季扣非低于这一水平或设备付款后结余再转负，跌幅未必足够。若利润守住且新增设备应付款回落、现金结余仍正，才重估直接持股。

上述倍数只用于反推盈利门槛，不代表市场共识。直接持股才能集中承担各自回款和扩产的风险。软件、通信行业ETF会混入其他公司的利润周期，[两股同属沪深300](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-22/part-9544c0211ed84319800a.parquet)，用沪深300股指期货会把两股与其余成分一起买卖。当前均留在观察名单。

## 9. 未来24小时及7天风险与下一窗口地图

**今晚先看数据，随后才看价格。** 截点相当于12月22日纽约19:32，延长交易尚余28分钟。[纳斯达克12月4日公告](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-77)、[纽交所Arca](https://www.nyse.com/trade/equities/extended-hours-trading)均已在12月6日扩展交易。北京时间09:00至10:00例行暂停，美东22日21:00即北京23日10:00进入下一交易日夜间时段。[纳斯达克说明](https://www.nasdaq.com/docs/nasdaq-global-trading-hours-faqs-for-issuers#page=1)的夜间20%静态价格带并非常规盘日涨跌停。常规盘仍为纽约09:30至16:00。【G1】只取常规盘确认后的价格。

|北京时间|风险及处理|
|---|---|
|12月23日21:30、23:00|[BEA](https://www.bea.gov/news/schedule)同时公布11月收入支出、三季度GDP第三次估值及企业利润。[人口普查局](https://www.census.gov/economic-indicators/calendar-listview-2026.html)同刻发耐用品，23:00发新屋销售。核心通胀若弱而订单、消费强，防止利率先降再升，按【G1】处理。|
|23日纽约白天至24日凌晨|[财政部12月18日券号表](https://treasurydirect.gov/instit/annceresult/press/preanre/TreasuryCUSIPRelease.pdf)排定17周票据23日拍卖，2、5、7年券同日公告。[11月4日再融资声明](https://home.treasury.gov/news/press-releases/sb0678)原计划690、700、440亿美元。金额上调或认购疲弱会侵蚀久期收益，不把已公布的计划量本身当意外。|
|23日23:30|[EIA常规周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)。商业原油、成品油和开工联合检验第2章判断，供给冲击若延长，债券即使先涨也可能失去支持。|
|24日04:30|[CFTC新发布日历](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm)排定发布21日持仓，若期货净空已回补而现券仍弱，则削弱挤仓解释。|
|24日21:30、23:00|[纽约联储日程](https://www.newyorkfed.org/research/calendars/nationalecon_cal)列美国初请和多变量核心通胀趋势。若单月读数回落但趋势不降，不延长持有。|
|25日02:00、03:00、06:00|[纳斯达克12月15日通知](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-79)规定美东24日13:00常规早收、17:00结束延长交易，25日休市。[SIFMA于12月11日](https://www.sifma.org/news/press-releases/sifma-fixed-income-market-close-recommendations-in-the-u-s-the-u-k-and-japan-for-the-christmas-day-and-u-k-boxing-day-holidays-2026)建议美债24日14:00早收。现金债和ETF交易时段错开时折溢价可能放大。|
|28日07:50、10:00、22:30|[日银日程](https://www.boj.or.jp/en/mopo/mpmsche_minu/m_ref/mref250731a.pdf#page=1)列东京08:50发12月会议意见，若加息倾向增强，警惕日元套息平仓。23日07:50已发的是[10月纪要](https://www.boj.or.jp/en/mopo/mpmsche_minu/minu_2026/g261030.pdf)。美东27日21:00恢复交易，28日09:30为节后首场常规开盘。|
|28日晚至30日凌晨|按上述券号表，纽约28日拟拍2、5年合计1390亿美元，29日拟拍7年440亿美元，31日交割。7年拍卖在本计划最迟退出后，只影响后续评估。竞标截止时刻以23日正式公告为准。以发行收益率相对同券拍前预交易收益率的差判断承接，若连续偏高，不延长【G1】。美联储[12月会议纪要](https://www.federalreserve.gov/newsevents/2026-December.htm)在北京时间31日03:00，已超出七日窗口。|

**境内。** [中金所2025年12月17日休市通知转发件](https://www.citicsf.com/e-futures/content/000509/819778)和[上交所日历](https://www.sse.com.cn/disclosure/dealinstruc/closed/c/c_20251222_10802510.shtml)对应 12 月 23 日周三，股指及现货 09:30 进入连续交易，15:00 后才可核固定样本。隔夜美股科技回落与油价上行同时压制估值，若原油继续走高、实际利率上升，成长股、黄金和长债都可能同跌。相同压力下，5 股 IEF 按入场上沿跌 2% 与 1 股等权 RSP 按突破价跌 2%，含成本合亏约 14.05 美元，不把商品、成长和久期头寸叠加。

## 10. 最终行动四行

A. 继续空仓，核心通胀放缓的预期尚不足以抵消能源和供给压力。

B. 若第 5 章【G1】全部满足，按该章限价研究买入 IEF 一股，任一撤销条件成立即放弃。

C. 继续观察 23 日中国收盘的固定样本、晚间美国通胀与本周原油库存结构。

D. 回避跳涨后追债、追空小盘，以及把黄金与长债看涨组合视为相互保险。
