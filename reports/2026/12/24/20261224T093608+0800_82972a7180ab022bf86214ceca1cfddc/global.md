# 全球跨资产 Radar｜美股反弹能否传到中国小盘？

北京时间信息截点 2026-12-24 08:55。研究 v27，收件规则 v26。[China-Commodities-Engine](https://github.com/farfromexact/China-Commodities-Engine/blob/1fa02b156e0be828bb0c4765d9ba969118b11296/data/chat/radar_manifest.json) 1fa02b156e0be828bb0c4765d9ba969118b11296（24 日 08:46 可见，日盘 23 日、夜盘归 24 日）。[China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/chat/radar_manifest.json) f2ff0571214b7332a44fb6b0309ef26bedf58f2d（23 日 17:03 可见）。

## 1. 结论

**继续空仓。最容易错过的是 IM2701 开盘直接反弹。** 从[23 日收盘 5954.4 点](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet)算，一手回到[尾盘高点 5980.4](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_intraday_5m/trade_date=2026-12-23/part-e91f20fca7ef7c2f7290.parquet)扣费可赚 4400 元，向下多给昨低约一根五分钟线的空间却要承担 9840 元。跌破昨低迅速收回能改善买价，但历史上相同弱势窗口没有一次能证实买得到。今天只记录首笔机会，不开仓、不加仓。

【A1｜触发仅作模拟，12月24日09:30起至10:30前IM2701先成交≤5928.6再首次成交≥5929.0，紧随的首个卖一有一手且在5929.0至5932.8、最新价仍≥5929.0、往返成本≤800元；撤销自开盘含集合竞价至入场前成交价≤5909.2或≥5980.4、首档不符或无法核序或未成交、或到10:30】

对未来一个交易日的判断是大盘防守可能延续、小盘有反弹风险，确信度中等。关键看承接能否经受前低再测试。美国反弹的参与度和国内跨年资金分层只作辅助。若同业对比在反弹日翻向小盘，撤回大盘持续占优的推断。本文外部原件约在北京时间 08:57 至 09:27 回查，日线均按各自已结束会话，不使用 24 日中国日盘或稍后才发布的数字。

## 2. 全球仪表盘

**美股反弹发生在实际利率仍高、短端比长端上行更多的环境中。** 日、周分别对上个交易日和一周前同日。除单列日期外，以下均取当地12月23日，对22日、16日。收益率变化用基点，指数和价格用百分比，波动率用指数点。

| 美元利率与信用 | 当期 | 日 | 周 | 含义 |
|---|---:|---:|---:|---|
| 2年／5年美债 | 4.86%／4.87% | +1／+1 | +15／+14 | 短端承受加息重估 |
| 10年／30年美债 | 5.03%／5.42% | +1／+1 | +13／+12 | 长债没有提供贴现率缓冲 |
| 30年减2年 | 56基点 | 0 | −3 | 一周熊平 |
| 5年／10年实际利率 | 2.69%／2.86% | −1／0 | +3／+5 | 当日持稳，一周仍升 |
| 5年／10年盈亏平衡通胀 | 2.18%／2.17% | +2／+1 | +11／+8 | 通胀补偿贡献了十年端大部分周变化 |
| [十年零息期限溢价模型](https://fred.stlouisfed.org/data/THREEFYTP10) 12月18日 | 87.79基点 | +0.90 | +3.05 | 滞后估计，不能再加到名义收益率上 |
| [投资级](https://fred.stlouisfed.org/data/BAMLC0A0CM)／[高收益](https://fred.stlouisfed.org/data/BAMLH0A0HYM2)美企债期权调整利差，22日 | 97／358基点 | +1／+1 | −6／−33 | 风险补偿较上周收窄，尚未覆盖23日 |

[美国财政部平价曲线](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202612)约美东15:30取指示买价。23日动态表以[财政部数据转录](https://velmere.si/en/tools/yield-curve)和[历史对照](https://www.lucidelta.com/brief)复核，16、22日查[美联储H.15](https://www.federalreserve.gov/releases/h15/)。实际利率用同日名义减圣路易斯联储[五年](https://fred.stlouisfed.org/series/T5YIE)、[十年](https://fred.stlouisfed.org/series/T10YIE)通胀补偿反算，三者只有两项独立信息。

| 外汇、权益与波动 | 当期 | 日 | 周 | 含义 |
|---|---:|---:|---:|---|
| [美元指数](https://www.investing.com/indices/usdollar-historical-data) | 106.35 | +0.23% | −0.25% | 较上周三略低 |
| [欧元兑美元](https://www.investing.com/currencies/eur-usd-historical-data) | 1.0673 | −0.24% | +0.06% | 当日回吐 |
| [美元兑日元](https://www.investing.com/currencies/usd-jpy-historical-data) | 161.82 | +0.09% | −0.25% | 日元一周升值抵消部分套息 |
| [美元兑离岸人民币](https://www.investing.com/currencies/usd-cnh-historical-data) | 6.7098 | −0.01% | −0.14% | 没有同步贬值压力 |
| [标普500](https://apnews.com/article/e391baec6e3ee0bff2bbeaaaa1f896dd)／[道琼斯工业](https://fred.stlouisfed.org/data/DJIA) | 7,378.44／50,106.46 | +0.82%／+0.65% | +5.80%／+4.57% | 大盘修复 |
| [纳斯达克综合](https://indexes.nasdaq.com/Index/Overview/COMP) | 25,028.96 | +1.14% | +6.74% | 弹性最强，广度较弱 |
| [欧洲斯托克600](https://ca.investing.com/indices/stoxx-600-historical-data) | 657.08 | +1.01% | +4.46% | 欧洲同步回升 |
| [VIX](https://www.cboe.com/tradable-products/vix/)／[MOVE](https://yolft.com/finance/indices/MOVE) | 15.68／85.05 | −1.67／−1.84 | −8.09／−1.51 | 股市波动回落更明显 |

美股按美东16:00常规收盘，[标普](https://fred.stlouisfed.org/data/SP500)和[纳综](https://fred.stlouisfed.org/data/NASDAQCOM)的比较基数用编制方经FRED发布的历史值。欧洲[编制方页面](https://stoxx.com/index/sxxp/)缺可读当日点位，以行情商日终代用。VIX取Cboe 21:15 UTC，历史参照[VIX](https://www.investing.com/indices/volatility-s-p-500-historical-data)和[MOVE](https://www.investing.com/indices/ice-bofaml-move-historical-data)日表，MOVE为二手读数。

[路透收盘统计](https://www.reuters.com/business/us-stock-futures-steady-before-inflation-data-ai-worries-focus-2026-12-23/)中，纽交所涨跌家数比2.11，纳市却上涨2,225家、跌2,460家，新高32家对新低155家。全美125.3亿股成交量低于20日均值190亿股约34%。可见上涨集中，不能据此推断资金回流全市场。[FINRA保证金借方余额](https://www.finra.org/rules-guidance/key-topics/margin-accounts/margin-statistics)11月底1.361万亿美元，较10月底低6.05%，不能据此认定12月已经去杠杆。

外汇均用行情商23日日线，区别于[欧洲央行参考汇率](https://www.ecb.europa.eu/stats/shared/pdf/eurofxref.pdf)欧元兑美元1.0678、欧元兑日元172.73所隐含的美元兑日元161.76。按美元政策中点4.125%、[欧央行存款利率2.75%](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261217~97b834c192.en.html)和[日本央行隔夜目标约1.50%](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf)，多美元空欧元、日元七天的简单利差仅约2.6、5.0个基点，均小于实际汇价周逆风。跨年远期点和融资基差另计。人民币稳定略缓冲进口成本，远不足以抵掉本周油价上涨。

| 商品 | 美元价 | 日 | 周 | 含义 |
|---|---:|---:|---:|---|
| ICE布伦特原油2027年2月／NYMEX西得州原油2027年2月（CLG27），美元/桶 | 90.65／81.29 | −3.46%／−3.62% | +5.19%／+4.30% | 当日降温后仍有运输风险 |
| [现货黄金XAU/USD](https://www.investing.com/currencies/xau-usd-historical-data)，美元/金衡盎司 | 3,617.48 | +0.55% | −1.14% | 日线反弹未扭转周跌势 |

油价按[彭博经Rigzone发布的同月结算](https://www.rigzone.com/news/wire/oil_falls_as_trump_eases_iran_strike_fears-23-dec-2026-185394-article/)及[路透日差](https://www.reuters.com/business/energy/oil-prices-fall-slightly-after-trump-says-no-iran-attack-plan-2026-12-23/)得前结93.90、84.34。16日[布伦特86.18](https://pflpetroleum.com/reports/wp-content/uploads/2026/12/Petroleum_Daily12162026.pdf)、[WTI二月77.94](https://commodity-board.com/crude-oil-prices-rebound-as-futures-curve-signals-long-term-surplus)，舍弃当时一月合约78.34，避免换月误差。黄金是报价商现货日末，不能当伦敦定盘或纽约期货结算。

**中国的压力主要在权益内部和跨年资金。** [Wind 23 日 17:02 获取的亚股日线](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/cross_asset/trade_date=2026-12-23/part-76d0009072c633969f67.parquet)中，[日经 225](https://indexes.nikkei.co.jp/nkave/archives/data/) 收 60196.63，日跌 1.34%、五日涨 3.73%。[韩国综合指数，媒体交叉核对](https://www.stcn.com/article/detail/4392526.html)收 5223.44，日涨 0.97%、五日涨 3.65%。此处仅用截至 23 日已完成的可比收盘。[24 日 05:16 夜盘报道](https://wap.stockstar.com/detail/KX2026122400003714)给出富时中国 A50 期货 12770 点、涨 0.30%，未锁月份，只作大盘风险观察。

中国 23 日收盘，基差均为期货减现货。[现货](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/index_daily/trade_date=2026-12-23/part-12236ab44f1e8c19c398.parquet)与[股指期货](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet)按固定月份，基差变化单位点，日比 22 日、周比 16 日，分项对照见第 8 章。中证 1000 点位另与[中财网 23 日 15:00 收盘记录](https://quote.cfi.cn/quote.aspx?client=phone&stockid=30849)相符。未取得独立于 Wind 的中金所完整当日分合约日表。

| 指数 | 点位 | 日／周 % | 1 月期货收盘 | 基差 | 基差日／周变动 | 含义 |
|---|---:|---:|---|---:|---:|---|
| 上证50 | 2764.63 | -0.02／-0.47 | IH2701 2753.4 | -11.23 | +1.55／+14.80 | 接近平收 |
| 沪深300 | 3929.45 | -0.68／-1.65 | IF2701 3911.2 | -18.25 | +2.70／+14.95 | 大盘相对抗跌 |
| 中证500 | 6376.70 | -1.67／-2.83 | IC2701 6335.6 | -41.10 | -1.33／+6.22 | 贴水限制追空 |
| 中证1000 | 5994.34 | -2.26／-3.20 | IM2701 5954.4 | -39.94 | -6.47／+3.20 | 小盘承担额外折价 |

[1 月 15 日到期的 Wind 滚动平值 IV](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/analysis/option_expiries/trade_date=2026-12-23/part-f4952ff721204bc316a4.parquet)，HO／IO／MO 为 11.55%／15.255%／30.56%，相对[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/analysis/option_expiries/trade_date=2026-12-22/part-21a60922b14609d76fac.parquet)升 0.145／0.225／2.79 个波动率点，相对[16 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/analysis/option_expiries/trade_date=2026-12-16/part-5717846b590e5dd2af58.parquet)变 −1.245／−1.18／+0.55 点。小盘保护需求解释与价格一致，换行权价影响见第 8 章。中证 500 没有这组同标的期权。

| 利率与资金，23 日 | 收盘或利率 | 结算 | 日变化 | 五日变化 | 含义 |
|---|---:|---:|---:|---:|---|
| TS2703 | 102.816 | 102.818 | +0.008 | −0.058 | 持仓减 1931 手 |
| TF2703 | 107.080 | 107.080 | −0.005 | −0.160 | 持仓减 2985 手 |
| T2703 | 110.515 | 110.530 | 0 | −0.150 | 持仓减 4295 手 |
| TL2703 | 119.550 | 119.590 | +0.050 | +0.090 | 持仓减 4293 手 |
| DR 隔夜／7／14 日 | 1.2232／1.2562／1.3548% | — | +1.12／−1.21／−0.69 | −4.17／−2.78／+5.72 | 银行间存款类机构短钱稳定 |
| R 同期限 | 1.2552／1.3283／1.5375% | — | −0.43／−0.33／+5.97 | −3.21／+1.14／+21.37 | 14 天跨年溢价更明显 |
| 沪市 GC 同期限 | 1.460／1.375／1.385% | — | +33／+7.5／+1 | +42／+15／+11.5 | 交易所隔夜涨幅突出 |

[国债期货 23 日 17:07](https://github.com/farfromexact/China-Commodities-Engine/blob/1fa02b156e0be828bb0c4765d9ba969118b11296/data/chat/treasury_futures/part-001.json)对[22 日](https://github.com/farfromexact/China-Commodities-Engine/blob/1fa02b156e0be828bb0c4765d9ba969118b11296/data/treasury_futures/snapshots/2026-12-22.json)与[16 日](https://github.com/farfromexact/China-Commodities-Engine/blob/1fa02b156e0be828bb0c4765d9ba969118b11296/data/treasury_futures/snapshots/2026-12-16.json)同合约结算，变化为每百元面值价格点，未做可交割券转换，不当收益率基点。[回购 24 日 08:46 批次](https://github.com/farfromexact/China-Commodities-Engine/blob/1fa02b156e0be828bb0c4765d9ba969118b11296/data/chat/funding/part-001.json)源日 23 日，变化为基点。DR 和 R 是成交加权，GC 是收盘年化报价。R007 减 DR007 为 7.21 基点，14 天差到 18.27 基点。14 天覆盖元旦，压力集中在跨年和部分交易场所。人民币平稳、长债走强而隔夜存款类回购未跳升，不能把小盘下跌简单归给全面缺钱。

## 3. 当前定价与关键分歧

**美国股债的分歧先看盈利能否覆盖更贵的资金，再看能源能否把短期涨价传进持续通胀。** 12月23日美东08:30的三份数据已进入当日美股收盘。[BEA 11月报告](https://www.bea.gov/news/2026/personal-income-and-outlays-november-2026)显示，PCE物价、核心物价环比分别从0.3%、0.3%回落到0.1%、0.2%，但同比仍为3.8%、3.4%，实际消费环比增0.3%。[三季度GDP终值](https://www.bea.gov/news/2026/gdp-third-estimate-industries-corporate-profits-state-gdp-and-state-personal-income-3rd)实际环比年化4.3%，私人国内最终购买虽下修0.3个百分点仍增5.5%。[劳工部](https://www.dol.gov/ui/data.pdf)已提前发布截至19日当周初请18.1万，持平。强需求能支撑利润，也减弱了短期降息理由。

[联储12月9日加息25基点至4%—4.25%](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)，[2027年底政策中点预测中位数4.6%](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)。[路透转述23日CME盘中定价](https://gvwire.com/2026/12/23/sticky-us-inflation-keeps-fed-on-track-for-2027-rate-hikes/)已给1月再加25基点约85%的权重。仅在加息与维持两种结果下，补足到完全定价仅余约3.75基点，回到维持却可释放约21.25基点。该不对称是单次会议的重定价幅度，不能套在两年债上。若十年实际利率回到16日的2.81%或更低，且纳市涨多跌少，才把这一轮上涨的解释从集中修复上调为更广泛的估值改善。若实际利率突破21日的2.87%、高收益利差反弹回16日的389基点，撤回对成长股的外部支持判断。这些是观察线。

**油价的反证藏在库存构成。** [EIA于23日发布的18日当周平衡表](https://www.eia.gov/petroleum/supply/weekly/archive/2026/2026_12_23/download/overview.pdf)显示，商业石油总库存周降440万桶，光丙烷和丙烯就降620万桶，其余合计反增约180万桶。以万桶/日计，商业原油累库可复算为产量1,419.4＋净进口249.2＋转入72.8−调整33.6−加工1,748.3＋战略库存释放52.3＝11.8。若其他项不变，放储低于40.5就转去库；但净进口单周多了127.6，统计调整也移动49.8，单周方向极易反转。[炼厂开工98.2%，汽油与馏分油四周表需同比降0.8%和2.9%](https://www.eia.gov/petroleum/supply/weekly/archive/2026/2026_12_23/download/summary.txt)，更像供应与航运成本涨价，终端抢购的证据弱。

[媒体所列23日美东11:30盘中报价](https://www.money-speaks.com/article/316549)中，布伦特二月减三月为90.95−88.57＝2.38美元/桶，WTI为81.43−80.43＝1.00。同期二月汽油2.469、超低硫柴油3.3082美元/加仑，按[CME三二一裂解口径](https://www.cmegroup.com/articles/2024/trading-crack-spreads.html)，毛差为42×(2×2.469＋3.3082)÷3−81.43＝34.02美元/桶，不含运费、能耗、损耗与工厂差异。盘中近月升水并不证明结算后仍在扩大。[路透引述航运跟踪](https://www.reuters.com/business/energy/oil-prices-fall-slightly-after-trump-says-no-iran-attack-plan-2026-12-23/)称霍尔木兹附近袭击令部分运输改线。若航运受扰但月差收敛、放储下降后商业库存仍累积，就应下调持续通胀假设。

**可比较的海外替代是多通胀保值债、空名义债，暂列观察。** [美国财政部23日续发](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2026/R_20261223_3.pdf)2031年10月15日到期的通胀保值国债91282CRR4，规模240亿美元，最高实际收益率2.712%，投标倍数2.62，竞争性配售中间接投标者得172.44亿/238.48亿＝72.3%。供给获承接，但五年通胀补偿已升11基点，不能拿当前PCE同比直接减去未来五年的CPI补偿来估算收益。

用[美国通胀保值债ETF（TIP）](https://www.ishares.com/us/products/239467/ishares-tips-bond-etf)多1股对[美国7—10年国债ETF（IEF）](https://www.ishares.com/us/products/239456/ishares-710-year-treasury-bond-etf)空1股作压力比较。22日有效久期6.18、6.88年，23日美东16:00行情商收盘[TIP 104.24](https://stockanalysis.com/etf/tip/history/)、[IEF 90.75](https://stockanalysis.com/etf/ief/history/)美元，两腿每基点约0.06442、0.06244美元。假设24日至30日六个自然日，美元全额现金抵押、两腿各6基点往返费滑、年化借券0.5%，相对持有现金的净持有收益假设介于零与多头年化净支出5%之间。取零端总成本0.124美元。实际收益率不动、相应名义曲线升8／平／降8基点时，约赚0.375／亏0.124／亏0.624美元，仅比较上下两端时保本胜率为62.5%，实际升8而名义降8则亏1.139美元。若费滑各12基点、借券2%、净支出5%，成本增至0.350美元，名义端保本变动从2.0升至5.6基点。两篮子平均到期7.03和8.45年，曲线错配、指数化滞后和美元换汇均可侵蚀结果。油价回落和终端量弱使再扩一个上周幅度缺乏独立支持，除非进口及放储回落后连续去库、近月升水同步走阔，否则不承担融券和期限错配。

**另一处分歧在美元跨年资金。平安夜比年底最后一天更能左右 12 月平均利率。**

按[CME第246期最终公报第10页第一面，12月22日当地结算](https://www.cmegroup.com/daily_bulletin/current/Section10_Interest_Rate_Futures_Continued.pdf)，一个月SOFR期货12月、1月分别95.8850、95.7850，30日联邦基金利率期货12月、1月分别95.9325、95.8300。公报为滚动地址，可按期号、日期和 SR1 FUT、30D FED FD FUT 复查。[本年度公报时刻](https://www.cmegroup.com/market-data/daily-bulletin.html)为下一营业日芝加哥时间约00:00初稿、10:00定稿。截点当地23日18:55，23日结算页未独立核得，不作同步报价。以下只拿22日价格检验情景，将23日公布的22日定盘作为已知项，并未假定定盘在期货结算时已公开。

纽约联储的[SOFR](https://fred.stlouisfed.org/data/SOFR)、[有效联邦基金利率](https://fred.stlouisfed.org/data/EFFR)由圣路易斯联储分别于23日北京时间21:02、22:02更新至22日，末值4.17%、4.14%。依[CME第461章](https://www.cmegroup.com/content/dam/cmegroup/rulebook/CME/IV/400/461.pdf)与[CBOT第22章](https://www.cmegroup.com/content/dam/cmegroup/rulebook/CBOT/III/22.pdf)，周末假日沿用上次定盘，按日历日算术平均，现行规则舍入至0.01基点，再用100减去以百分数表示的平均利率。12月前22日两者累计8951及8883基点·日。按12月期货结算价，余9日分别需均值（411.5×31−8951）÷9＝422.83基点、（406.75×31−8883）÷9＝414.03基点。后者近乎持平，差异落在回购端。反推忽略极小舍入误差，不当作概率。

[SIFMA 12月11日圣诞安排](https://www.sifma.org/news/press-releases/sifma-fixed-income-market-close-recommendations-in-the-u-s-the-u-k-and-japan-for-the-christmas-day-and-u-k-boxing-day-holidays-2026)及[元旦安排](https://www.sifma.org/news/press-releases/sifma-fixed-income-market-close-recommendations-in-the-u-s-the-u-k-and-japan-for-new-years-day-holiday-2026)为24、31日美东14时早收，次日全休。[纽约联储规则](https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates)通常早收仍有观测。24日定盘占12月四天，31日定盘只占12月一天，另有三天进1月。若其余八天均4.17%，单靠31日就要4.695%才能解释12月价格。假设31日有效联邦基金利率仍4.14%，用1月两合约之间4.5基点倒算，1月4至31日SOFR相对联邦基金利差须均为−0.96基点。若这28天保持近期3基点，31日只能约4.325%，12月其余八天须约4.216%。若用2026年1月4至31日同口径实测1.5基点，则变为4.465%及4.199%。跨年尖峰可以解释，但需节后价差显著压缩或月内已经持续变紧。风险溢价也会影响价格。

这能区分“只在跨年当日紧”和“跨年之前就紧”。同样把一日定盘提高 1 基点，24 日对 12 月合约平均数影响约 0.129 基点，31 日只有 0.032 基点。前者是后者四倍。12 月 28 日再查平安夜定盘。22 日旧价格不能支持交易，当前不押注资金转松。

## 4. 统一机会榜

空仓为基准。以下只保留最可能错过且能明确复核的反弹方案，**已放弃实盘，触发仅记模拟**。记录一次实际可见买价，比把全天涨幅记作可赚收益更有用。

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| A1 | IM2701 多1 | IM2701=5954.4点×200@2026-12-23 15:00收盘 | 12月24日日内 | 未评分（可比事件无可验证成交） | 非商品/低 | 放弃 | 【A1｜触发仅作模拟，12月24日09:30起至10:30前IM2701先成交≤5928.6再首次成交≥5929.0，紧随的首个卖一有一手且在5929.0至5932.8、最新价仍≥5929.0、往返成本≤800元；撤销自开盘含集合竞价至入场前成交价≤5909.2或≥5980.4、首档不符或无法核序或未成交、或到10:30】 |

超跌后多数股票可能反弹，尾盘低点也有承接，但收盘参考价赔率差，条件价没有可验证的胜率，二者都不赋总分。最有力的外部理由是美股与 A50 夜盘反弹，可[23 日可见的 60 期滚动相关](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/analysis/cross_asset_rolling_corr/trade_date=2026-12-23/part-83a5cb6587ca6069d2a8.parquet)把 22 日纳斯达克 100 对齐 23 日中国现货，与中证 1000、沪深 300 只有 0.071、0.070，[16 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/analysis/cross_asset_rolling_corr/trade_date=2026-12-16/part-34ce7720645d80cb7c57.parquet)是 0.079、0.087。不能拿美国 23 日涨幅直接推中国 24 日开盘，更不能混用纳综与纳斯达克 100。一旦剔除海外支持，国内价格与广度已足以否决提前买入。

拿掉股市风险后，最强替代是第 3 章的 TIP 多、IEF 空。把周期也缩到一个交易日，按同一组现价、费滑及一天借券，净持有收益取零，每对成本约 0.118 美元。名义利率升降 8 基点、实际不变，约 +0.381／−0.618 美元。以各自不利情景亏损定为一份风险，顺利时回报约 0.62 份，优于昨收抢 IM 的 0.45 份，低于模式出现后按上限模拟的 1.58 份。实际利率和名义利率若同步上升 8 基点，价差约亏 0.134 美元。油价一周仍强，但剔除丙烷后库存并不紧，继续拉宽通胀补偿的独立证据不足。没有共同账户和汇率假设，不把两笔本币损益相加。

## 5. 最多三张完整研究／交易卡

### 【A1】前低能否重新吸引买盘

小盘折价和近月保护成本已经上升。反弹最好的理由是广度可能先于基本面恢复，最坏的路径是价格先跌穿止损、午后才修复。[23 日上涨家数占比 12.86%](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/market_breadth/trade_date=2026-12-23/part-6d4708d26001555ba754.parquet)，前一日为[19.39%](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/market_breadth/trade_date=2026-12-22/part-c96102e1fc8edd395996.parquet)。[23 日 IM2701 五分钟记录](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_intraday_5m/trade_date=2026-12-23/part-e91f20fca7ef7c2f7290.parquet)的 14:20 低点 5928.8 和 14:45 高点 5980.4 定义局部反弹区间。48 根振幅中位数 19.5，向上取整为 19.6 点，设在低点之下作为主观容错。时间只给早盘首小时，减少混入午后消息。

[中金所休市安排](https://www.citicsf.com/e-futures/content/000509/819778)和[IM 合约](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf)显示，12 月 24 日常规交易为北京时间 09:30–11:30、13:00–15:00，无夜盘。截点尚未开盘。[中银国际期货 23 日交易提示](https://www.bocifco.com/info.aspx?cid=3&id=124)列公司保证金 14%、限幅 10%。以结算 5956.8 点计，一手名义 1191360 元，占用约 166790 元，每跳 0.2 点合 40 元。[该公司 12 月 16 日费表](https://bocifco.com/newsinfo.aspx?cid=7&id=49925)按开仓万分之 0.92、平今万分之 2.99，在 5954.4 同价进出约 466 元，另留双边共四跳 160 元、按年息 3% 占资一天约 14 元及 160 元余量，统一取 800 元。已按实际卖一模拟时不重复加滑点。费率、限额与权限须以交易时为准。

| 一手模拟 | 比较基准和处理 |
|---|---|
| 价格与信号 | 第 4 章【A1】的触发与独立撤销均按交易所成交、首个可买报价与顺序号核实。截点尚未开盘。若先到 5928.6、再到 5929.2，随后卖一 5929.4 且其余要求成立，就可记录价格，首档跳到 5940 则作废 |
| 入场以后 | 可卖买一触及或越过 5909.2 认错，触及或越过 5980.4 止盈，按先到的随后可成交价模拟。14:55 起时间退出，封板顺延到可退出。无加仓 |
| 参考收盘 5954.4 | 至目标 +4400，原价 −800，止损 −9840，跳至 5880 为 −15680 元。只计目标和止损，净盈亏比 0.45，保本胜率 69.10% |
| 条件买价 5929.0／5932.8 | 至目标 +9480／+8720，回昨收 +4280／+3520，原价各 −800，止损 −4760／−5520，跳至 5880 为 −10600／−11360 元。净盈亏比 1.99／1.58，保本胜率 33.43%／38.76% |
| 翻转边界 | 净额＝价差×200−800。两态要求至少 1.5 倍则买价最高 5933.68，主动限于昨低上方 20 跳内。上限价再多 1 点摩擦，比例降到 1.49。若只回昨收，收益也盖不住计划损失 |

两态门槛不是真实胜率。若以 23 日结算为起点，连续一次、两次跌停近似按累计跌 10%、19%，上限价遇到的亏损约 11.51 万、22.24 万元。实际限幅、提保和流动性可能改变结果。若航路受阻同时推升实际利率、抬高运输成本又压低股指，IM 多头、长久期成长股及远期运价空头都可能一起亏，通胀债价差也未必抵掉，不叠加承担。

若从昨收直接反弹 15 点，提前持一手扣费赚 2200 元，等回踩会全错过。若先下探且按上限记录，较提前买少冒 4320 元风险。最强反向交易是同日从 5954.4 试空一手，先到 5928.8 净赚 4320，先到 5980.4 亏 6000，时间平出亏 800，双态须赢 58.14%。跌势延续有依据，昨低就有承接的反证也在，不能把继续下破当成免费收益。若反弹完全不回踩，空仓相对受损，但绝对损益为零。

**扩大样本，反弹和赚钱仍是两件事。** 用[12 月 1 日回采基线](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/partitions.parquet)（含[12 月 1 日当日分区](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/market_breadth/trade_date=2026-12-01/part-00000.parquet)）和[本月逐日增量](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/manifest.json)，取 2025-12-26 至 2026-12-23 共 240 个交易日。连续两天全 A 有效收益中上涨比例均≤20%，取第二日距到期至少 7 个自然日的最近 IM，次日仍用该合约。右端本次尚无结果。下表按事件日广度、当日合约、次日合约分别链接，点数为次日开盘减前收、收盘减开盘。历史为事后场景对照，未模拟当时可见数据版本。

| 事件日 | IM | 次交易日 | 上涨占比当日→次日 | 跳空 | 开至收 |
|---|---|---|---:|---:|---:|
| [03-20](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/market_breadth/trade_date=2026-03-20/part-00000.parquet) | [IM2604](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-03-20/part-00000.parquet) | [03-23](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-03-23/part-00000.parquet) | 12.08%→5.56% | -128.0 | -235.8 |
| [03-23](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/market_breadth/trade_date=2026-03-23/part-00000.parquet) | [IM2604](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-03-23/part-00000.parquet) | [03-24](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-03-24/part-00000.parquet) | 5.56%→93.71% | +102.8 | +85.8 |
| [04-03](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/market_breadth/trade_date=2026-04-03/part-00000.parquet) | [IM2604](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-04-03/part-00000.parquet) | [04-07](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-04-07/part-00000.parquet) | 13.05%→72.52% | +22.4 | +36.4 |
| [09-11](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/market_breadth/trade_date=2026-09-11/part-00000.parquet) | [IM2609](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-09-11/part-00000.parquet) | [09-14](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-09-14/part-00000.parquet) | 11.59%→56.32% | -103.2 | +158.0 |
| [10-15](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/market_breadth/trade_date=2026-10-15/part-00000.parquet) | [IM2611](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-10-15/part-00000.parquet) | [10-16](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-10-16/part-00000.parquet) | 7.71%→59.30% | +99.4 | -71.6 |
| [10-30](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/market_breadth/trade_date=2026-10-30/part-00000.parquet) | [IM2611](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-10-30/part-00000.parquet) | [11-02](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-02/part-00000.parquet) | 16.03%→84.02% | +91.4 | +91.6 |
| [11-13](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/market_breadth/trade_date=2026-11-13/part-00000.parquet) | [IM2611](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-13/part-00000.parquet) | [11-16](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-16/part-00000.parquet) | 13.73%→20.39% | -40.0 | -134.6 |
| [11-20](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/market_breadth/trade_date=2026-11-20/part-00000.parquet) | [IM2612](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-20/part-00000.parquet) | [11-23](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-23/part-00000.parquet) | 5.62%→83.63% | -61.6 | +272.0 |

8 次里 6 次次日上涨家数过半，IM 开至收 5 次为正，均值 +25.225 点、中位 +61.1 点。假设开收均能按记录价格成交，每手每次扣 800 元，合计 +33960 元。去掉 11 月 23 日一笔 +53600 元就变成 −19640 元，最坏一笔 −47960 元。前后各 120 日分别 −25120、+59080 元。阈值放宽到 25%，16 次仅 7 次上涨，均值 −10.225 点。把上涨占比连续≤25% 视为同一轮下跌，每轮只留首次满足双日 20% 的信号，剩 6 次、3 次为正，合计 −36000 元。簇内去重防止把同一波卖压算成几次独立机会。阈值只用于检验，未作样本外验证。

更要紧的是成交。将【A1】按各次前低平移相同点数，8 次中 3 次开盘已越下界、4 次越上界，余下 4 月 7 日全天低点还高于前低 44 点。改用相对前低的百分比缩放，6 次开盘越界、另 2 次全天未破前低，仍是零次。按原点数把广度放宽到 25% 后，唯一可能的[11 月 16 日 IM2612 前低 6083.2](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-16/part-00000.parquet)，[次日首根五分钟线](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_intraday_5m/trade_date=2026-11-17/part-00000.parquet)开 6080、低 6028.8、高 6086，收复与向下撤销谁在先无法判断，也没有当时卖一。因此双日 20% 的 8 次里可参与数为零，放宽后至多 1/16。不能把上面的开收收益当作此策略收益。

若今后逐笔样本在扣费、允许跳空并剔除最大收益后依然跨月份稳定盈利，再考虑给这种模式风险预算。今天的收复只改变对承接的判断，不把模拟升级为下单。

## 6. 黄金专题

**黄金更像在消化实际利率上升，暂未看到广泛避险买盘。** 金价本周跌 1.14%，同期美元也跌，十年实际利率上行 5 个基点。23 日实际利率持平，黄金逆美元反弹，说明仅靠折现也解释不完。运输受阻同时抬高能源通胀和实际利率时，长债和黄金可能一起跌，不能把“政策信用期权”理解成有损失上限。

- [外汇局 12 月 7 日公布的官方储备资产表](https://www.safe.gov.cn/en/file/file/20261207/98745280e8cf40f4a831a96e7230f13b.pdf?n=pdf)黄金从 10 月 7830 万增至 11 月 7894 万金衡盎司，增 64 万盎司，约 19.91 吨。官方增储给中期需求提供依据，不能证明 23 日买入。
- [世界黄金协会 12 月 8 日月报](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)显示 11 月全球实物支持 ETF 持仓减 21 吨至 4254 吨。[12 月 21 日周报第 16 页](https://www.gold.org/download/file/21490/WMM_21_Dec_2026_Twice_the_fun.pdf)截至 18 日当周表内净流入 5.359 亿美元、增约 4.2 吨，SPDR 一项 +6.523 亿，剔除后 −1.164 亿。周表覆盖 204 只中的 82 只，按资产约 74.3%，不能外推所有产品，也不能将中国月度增持与周度基金额相抵。
- [CFTC 12 月 21 日仅期货分项 088691](https://www.cftc.gov/dea/futures/other_lf.htm)管理资金多 129294 手，空 23643，净多 105651，约占总持仓 370718 的 28.5%。较 16 日多减 1937、空减 678，净多减 1259。按[12 月 16 日启用的每周两次制度](https://www.cftc.gov/PressRoom/PressReleases/9336-26)，周一观察、周三美东 15:30 发布，即北京 24 日 04:30，不能用来解释当天 02:30 已结束的内盘。
- [AU2702 23 日收 778.56，结 778.90 元/克](https://github.com/farfromexact/China-Commodities-Engine/blob/1fa02b156e0be828bb0c4765d9ba969118b11296/data/latest.json)，[24 日 02:30 夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/1fa02b156e0be828bb0c4765d9ba969118b11296/data/chat/night/part-003.json)780.60，比收高 2.04、比结高 1.70。[23 日、1 月 25 日到期的美式期权](https://github.com/farfromexact/China-Commodities-Engine/blob/1fa02b156e0be828bb0c4765d9ba969118b11296/data/chat/options_SHFE_AU/part-001.json)776 购沽收 23.60、21.26，IV 23.87%、24.11%，均值高于[20 日结算收益样本波动率年化](https://github.com/farfromexact/China-Commodities-Engine/blob/1fa02b156e0be828bb0c4765d9ba969118b11296/data/chat/market_state/part-012.json)17.70% 约 6.29 点。816 购、744 沽 Delta +0.2692、−0.2650，都在 0.25±0.025 的绝对值范围，购减沽 IV 为 23.94%−25.32%＝−1.38 点。只有单期，不能拿人民币近月给美元远月估价。

若实际利率回到 2.81% 或更低且剔除最大单只后周度基金也转正，才更愿意付费买上行。若实际利率继续抬升而金价仍上涨、ETF 转为广泛流入，就应改判为避险需求占优。眼下最有力的反证是官方增量与当日逆美元上涨，尚不足以追多。

三至六个月同到期看涨价差适合限损，宽度 W、含费净支出 D，到期满额收益 W−D，要求最大收益至少两倍风险则 D≤W/3。缺可核同期限双边价，不报理论回报。[CME 微型黄金](https://www.cmegroup.com/markets/microsuite/metals)每手 10 金衡盎司，价格反向 100 美元即亏 1000 美元，未计费且没有权利金式封顶。若将黄金多头与长债看跌期权配对，通胀冲击下后者可能补偿，实际利率回落时则损耗权利金。若配长债看涨期权，两腿更怕实际利率同升。缺两腿同步权利金及久期对冲比，均不配置。反手空黄金还需承担避险跳涨。当前保留现金。

## 7. AI专题

**本轮更值得问的是谁已经收到了现金。** 美光卖出稀缺存储，甲骨文提前向客户交付数据中心容量，设备支出也被提前。对供应商是收入，对云厂商先是设备款。需求强和资本回报不足可以同时成立。

以下是 GAAP 合并单季，百万美元，列本期／上年同季。资本支出取现金流量表中购建支出正数，最后一列为经营现金流减该支出，未调整政府激励、处置或融资。两家财季接近但不完全同日。

| 公司与截止日 | 收入 | 营业利润 | 净利润 | 经营现金流 | 资本支出 | 简单自由现金流 |
|---|---:|---:|---:|---:|---:|---:|
| [美光 12 月 17 日 FY27 Q1](https://investors.micron.com/news/press-release/2026/Micron-Technology-Inc--Reports-Record-Results-for-the-First-Quarter-of-Fiscal-2027/default.aspx)，12 月 3 日／上年 11 月 27 日 | 63613／13643 | 52763／6136 | 47211／5240 | 48248／8411 | 13210／5389 | 35038／3022 |
| [甲骨文 12 月 14 日 FY27 Q2](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/default.aspx)，11 月 30 日 | 22089／16058 | 7430／4731 | 4958／6135 | 6407／2066 | 30825／12033 | −24418／−9967 |

**美光盈利很强，但对价格的依赖不小。** 收入多 49970，销售成本只多 2451，毛利多 47519，扣掉营业费用增加 892 后营业利润多 46627，利息、税和其他净抵减 4656，净利多 41971。经营现金流增加 39837，其中净利 +41971、应收多占 6583、存货多占 771、其他非流动负债多贡献 4411，余项净增 809，其中股权投资净收益的反向调整由 −6 变成 −1537、同比多减 1531，其他合计 +2340。客户合同负债保证金 13655 列在融资流，未加入经营现金流。公司调整后资本支出 11733 还扣了激励款 1446 和处置款 31，得到 36515 的调整后自由现金流。

[同日管理层说明第 7 页](https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1FY27-Prepared-Remarks.pdf)中，DRAM 收入 465 亿美元，环比增 17%，位元量增中个位数、价格约升 10%。NAND 收入 166 亿，环比增 18%，位元量小幅下降，价格升两成出头。故收入放缓可能先体现在提价消失，未必是服务器数量转跌。下一季公司收入指引 680±15 亿美元、毛利率约 87%，对比本季 GAAP 86.7%。若收入达中点而毛利率比指引低 5 个百分点，少 34 亿美元毛利，相当于本季简单自由现金流约 9.7%，不假定全额转成当期现金。

**甲骨文的净利下降不能直接证明云业务转差。** IaaS 收入增 146% 至 100 亿美元，SaaS 增 10%，软件降 4%。营业利润同比多 2699，利息多付 474、营业外净收入少 2330、税费多 1072，净利润少 1177。上年有出售 Ampere 股权约 27 亿美元税前收益，不能再重复剔除。扣优先股股息 81 后本期普通股可得 4877。

用半年累计减[9 月 10 日首季报](https://investor.oracle.com/investor-news/news-details/2026/Oracle-Announces-Q1-Results-Driven-by-Triple-Digit-Growth-in-Cloud-Infrastructure-Revenues/)，经营现金流本期 29510−23103、上期 10206−8140，购建支出 59324−28499、20535−8502。经营净现金同比多 4341，来自净利 −1177、折旧 +2465、应收拖累 −1606 及其余非现金项目与营运资本 +4659。支出却多 18792，净缺口扩大 14451。早交付能解释时点，不能免除回款检验。

按公司全年资本支出 900 亿至 950 亿美元，剩下半年须支出 306.76 亿至 356.76 亿。要实现公司下半年自由现金流约负 50 亿，经营现金流需 256.76 亿至 306.76 亿，接近本季简单乘二的 128.14 亿的 2.0 至 2.4 倍。若只复制本季，下半年约负 178.62 亿至负 228.62 亿。合同安排涵盖 400 亿客户预付、450 亿客户自带硬件及 250 亿供应商融资，跨多个期间，后两项尤其不能当成本期回款或新增利润。公司另报全年净现金支出约 700 亿美元，已调整融资、客户预付及偿还，与这里按购建总支出计算的口径不同。若现金流兑现且新增产能利用率上升，撤回对云端现金压力的偏谨慎判断。

**估值最容易误读的是分母。** 美东 23 日 16:00，Stock Analysis 转录[MU 收 771.03 美元](https://stockanalysis.com/stocks/mu/history/)、[ORCL 收 117.82 美元](https://stockanalysis.com/stocks/orcl/history/)。用最新单季稀释 EPS 41.19、1.58 机械乘四，分别 4.68 倍和 18.64 倍，并非过去十二个月或预测市盈率。若给同一个假设的 15 倍，两者需年 EPS 51.40 和 7.85 美元。甲骨文给出的财年非 GAAP 每股收益超过 8.10 美元，与此处 GAAP 盈利要求并非同一口径。美光同期年化盈利可降约 69% 才到这个数，甲骨文要增约 24%。把倍数降到 10 倍，分别需 77.10、11.78。美光容许较大周期回落，但单季高利润没有持续性保证，甲骨文更依赖回款和增长一起兑现。

- [博通 12 月 9 日季报](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-fourth-quarter-and-fiscal-year-2026)四季度 AI 半导体 223 亿美元、同比增 245%，下一季指引 260 亿。网络和定制计算共享建设预算，不能当两份独立需求。
- [ASML 10 月 14 日季报](https://investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026)三季度销售 116.62 亿欧元、毛利率 57.5%，四季度指引 142 亿至 152 亿。设备交付和验收有时差，若设备强而存储降价，可能是供给追上来。
- [Vertiv 10 月 28 日季报](https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/default.aspx)三季度销售 43.13 亿美元、同比增 61%，经营现金流 7.94 亿、增 64%，有机订单增逾一倍。供配电、散热等配套有扩产红利，若交付推迟，先检查回款而非把订单全额当现金。

若只能做研究排序，美光的现金兑现领先。若收入未达指引且位元量价同弱，应改判需求下行；若量价未变而实际利率上行、股价下跌，先查估值收缩。两股直接配对还会同时暴露存储周期与云厂商融资，不能指望一比一中和。没有核得隔离这些敞口的基金当期权重或同期限期权成本，半日市前不以篮子或期权替代。

## 8. 中国股指与公司专题

**大盘更抗跌，持有大盘对小盘的价差却未必赚钱。** 以下均为 2027 年 1 月合约。[11/25](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/index_daily/trade_date=2026-11-25/part-00000.parquet)、[12/16](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/index_daily/trade_date=2026-12-16/part-12b29378ba150f550e55.parquet)、[12/18](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)、[12/22](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/index_daily/trade_date=2026-12-22/part-1ac3be613721ad8d3d97.parquet)、[12/23](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/index_daily/trade_date=2026-12-23/part-12236ab44f1e8c19c398.parquet)的现货和[11/25](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-25/part-00000.parquet)、[12/16](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-16/part-bacaca3f57b78a472308.parquet)、[12/18](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)、[12/22](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)、[12/23](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet)的期货同日收盘。横列变动按 1、3、5、20 个交易日，分别对 12 月 22、18、16 日及 11 月 25 日，均按同合约重算。

| 工具 | 现货收益 % | 期货收益 % | 基差变动，点 | 1 月减 3 月现值及四期变动，点 |
|---|---|---|---|---|
| IH | -0.02／-0.64／-0.47／+0.46 | +0.04／-0.48／+0.07／+2.48 | +1.55／+4.74／+14.80／+53.82 | 38.0，+0.6／-2.2／-8.6／-3.8 |
| IF | -0.68／-1.53／-1.65／+0.80 | -0.62／-1.38／-1.28／+2.96 | +2.70／+6.65／+14.95／+81.19 | 55.6，+0.4／+3.0／+0.2／+6.2 |
| IC | -1.67／-1.56／-2.83／+8.26 | -1.70／-1.44／-2.75／+11.06 | -1.33／+8.37／+6.22／+144.71 | 109.2，+4.0／+1.4／+4.0／+14.6 |
| IM | -2.26／-2.22／-3.20／+8.17 | -2.37／-2.24／-3.17／+10.74 | -6.47／-0.78／+3.20／+124.61 | 104.2，-5.0／-6.4／-2.8／+7.8 |

| 工具 | 现货成交亿元 | 期货成交／持仓，手 | 成交量变动，手 | 持仓变动，手 |
|---|---:|---:|---|---|
| IH | 1071.6 | 10758／21817 | -906／-3982／+4279／+9166 | -846／+1056／+9898／+20216 |
| IF | 3660.2 | 25979／64477 | -1273／-6688／+7620／+22001 | +391／+1458／+20861／+59597 |
| IC | 2065.7 | 32461／63431 | -4168／-9901／+3551／+26848 | +572／-1609／+19784／+57946 |
| IM | 2599.8 | 64505／117255 | -3648／-18405／+10027／+52595 | +2861／-4189／+31903／+105430 |

1 月合约 11 月下旬才挂牌，20 日量仓增幅含流动性迁移。按 1、2、3、6 月汇总，IH、IF、IC、IM 日变 −1570、+781、+3200、+14861 手。IM 各月分别 +2861、+1360、+8947、+1693。3 月成交 201665 手、持仓 262278 手，均大于 1 月，不能据此推定逐笔深度。[会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/cffex_member_positions/trade_date=2026-12-23/part-c7686ef7c03a07ec857d.parquet)中 IM2701 多空前二十增仓 2894、1827 手，两榜只有 14 家重合，不能相减当资金流。月差本身有风险。买 3 月卖 1 月一比一，104.2 点收窄 10 点毛赚 2000 元，按两腿各 800 元仅净得 400 元，走阔 10 点亏 3600 元，缺本日收敛催化。距到期不同，3 月流动性好也不能套用 1 月低点。

若买 IF2701 一手、空 IM2701 一手，名义 1173360 和 1190880 元。忽略保证金抵扣，按 14% 合计占用约 33.1 万元。以同日共 1700 元成本（IF 加一档点值差额余量）比较，两腿均平亏 1700 元。IF 不动，IM 跌 25.6 点赚 3420 元，IM 涨 26 点亏 6900 元。即使大盘抗跌，IF 同跌 12 点就由盈转亏 180 元。若两腿错开成交，另有裸露风险。以下三组证据决定不追这个价差。

**第一，真正可交易的成分差异较窄。** [23 日全 A](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/market_breadth/trade_date=2026-12-23/part-6d4708d26001555ba754.parquet)上涨 717、下跌 4815、平 43，中位数 −2.43%，成交 1.319 万亿元。有效上涨占比从[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/market_breadth/trade_date=2026-12-22/part-c96102e1fc8edd395996.parquet)的 19.39% 降至 12.86%。最大 300 家与沪深 300 重叠 259 家，最小 1000 家与中证 1000 零重叠。固定[23 日收益及成交](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/stock_daily/trade_date=2026-12-23/part-50da0d4b82cea5bb5bda.parquet)，按[11 日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14 日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)切分，沪深 300 旧、共同、新名单上涨分别 105/300、99/270、105/300，上涨股成交占比 32.67%、32.97%、30.20%。中证 1000 为 140/1000、130/900、139/1000，17.61%、19.36%、18.90%。方向保留，成交广度差从 15.06缩至 11.30 个百分点。

[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/sector_rotation/trade_date=2026-12-23/part-95376cfd62b68eda40e3.parquet)31 个行业 27 跌，银行 40/42 家上涨，电子和通信跌 3.13%、3.98%。没有逐股指数权重，不能把行业跌幅当指数贡献。剔除银行，限制两组行业各至少 10 家，固定 23 日分类。保留 12 个行业中沪深 300 的 215 家及中证 1000 的 692 家，行业内等权，行业间用后者家数权重。以[17](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/stock_daily/trade_date=2026-12-17/part-3ff0da1d27a2beb9998b.parquet)、[18](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)、[21](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/stock_daily/trade_date=2026-12-21/part-b04149733ce6b4027766.parquet)、[22](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/stock_daily/trade_date=2026-12-22/part-1860b5dc9c4bc4655679.parquet)和 23 日收益连乘，反弹日 21 日沪深 300 在 0/12 个行业胜出，后两日各 10、11 个。大盘当日领先 0.80 个百分点，五日反落后 0.17 点。行业等权仍落后 0.08 点，行业内改中位数则领先 0.37 点。若 24 日反弹且大盘仍赢至少 7 个行业、加权差为正，才上调为持续优势，反过来则撤回防守优势。指标只解释风格。

**第二，资金证据有一天时差。** [23 日 35 只跟踪样本](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/etf_flow/trade_date=2026-12-23/part-9f934e41a1a965e3744e.parquet)无当日已确认份额和净值，取[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/etf_flow/trade_date=2026-12-22/part-b92adfdd4ca87458bc08.parquet)减[21 日份额](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/etf_flow/trade_date=2026-12-21/part-1fb48573af4255d9ad5d.parquet)乘 22 日净值。[单位定义](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/chat/radar_screen.json)为份和元/份。两天 35 只产品的资产净值总额字段都原样重复，未用于换算。假设无折算。各五只，沪深 300 估算净申购 121.84 亿元，510300 一只 +122.96 亿元，占组内绝对贡献 96.9%，去掉后约 −1.11 亿元。中证 1000 估算 −46.24 亿元，512100 贡献 −19.11、占 41.3%，其余 −27.13。前者集中，后者普遍。[22 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/margin_financing/trade_date=2026-12-22/part-cc0f69e8ec89e0cd23d1.parquet)同样本 3897 家融资余额减少 87.99 亿元，沪深 300 中 299 家减 58.71 亿，中证 1000 中 931 家增 4.67 亿。两项于 23 日 17:00 补录至 22 日，[23 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/margin_financing/trade_date=2026-12-23/part-f525608eddcb63c8d1b7.parquet)未齐。无法从中识别 23 日增量买盘。

**第三，保护变贵，但固定翼的偏斜没有加深。** [Wind 全部 2100 条期权目录及原值](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/options_surface/trade_date=2026-12-23/part-53843192d78b4ffb01e2.parquet)中，1 月按最接近现货的同执行价双腿 IV 均值。名义 25Δ 取距目标不超过 0.05 的最近腿，RR 为购减沽、BF 为两翼平均减平值，均以波动率百分点计。

| 系列 | 平值及 IV | 购／沽执行价 | 实际 Delta | RR／BF | 沽购持仓比 |
|---|---|---|---|---:|---:|
| HO | 2750，11.55% | 2800／2700 | +0.2911／−0.2566 | −0.28／+0.20 | 0.653 |
| IO | 3950，15.255% | 4000／3800 | +0.2910／−0.2365 | −0.96／+0.555 | 0.606 |
| MO | 6000，30.56% | 6300／5600 | +0.2438／−0.2265 | −4.46／+1.34 | 0.719 |

[22 日 MO 固定 6000](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/options_surface/trade_date=2026-12-22/part-0376d4eb3146d065fafb.parquet)双腿平均 28.445%，固定价也升 2.115 点。滚动 RR 从 −2.80 到 −4.46，固定今天的翼回看则从 −4.72 到 −4.46。2、3、6 月平值为 29.735%、28.46%、27.555%，近月较贵，仍低于现货历史 20 日年化 41.52%，未来未必重复历史。1 月 54 条腿中，6200 行权价持仓 17773/186056 手，按持仓绝对 Gamma 的 1% 变动口径约占 14.70%，未识别做市商方向。缩至 14 腿样本，持仓沽购比就降到 0.666。

**换一套定价再看。** [商品仓 23 日股指衍生品原表](https://github.com/farfromexact/China-Commodities-Engine/blob/1fa02b156e0be828bb0c4765d9ba969118b11296/data/index_derivatives/latest.json)与[权益仓同日逐合约](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/options_surface/trade_date=2026-12-23/part-53843192d78b4ffb01e2.parquet)重叠的 126 条期权收盘、成交和持仓一致，16 条期指另核结算也一致，均来自 Wind。[v3 配对重估](https://github.com/farfromexact/China-Commodities-Engine/blob/1fa02b156e0be828bb0c4765d9ba969118b11296/data/index_derivatives/radar_latest.json)按每个品种 1 月 14 条腿、1.5% 年息、平价远期和收盘反解。1 月 15 日到期的 HO、IO、MO 平值分别 11.826%、15.588%、31.303%。同取两翼最接近 25Δ 且绝对偏差不超过 0.05，购减沽分别 −0.487、−0.772、−3.376 个波动率点，两翼均值减平值为 +0.211、+0.561、+0.888 点。MO 选 6300 购和 5700 沽，Δ 为 +0.243207、−0.287850，若收窄至 ±0.025 沽腿就不合格。改用结算远期 5955.69 对收盘 5955.89，偏斜 −3.355 点，方向未变。[前一期同模型](https://github.com/farfromexact/China-Commodities-Engine/blob/1fa02b156e0be828bb0c4765d9ba969118b11296/data/index_derivatives/radar_history.json)的 MO 沽翼约 −0.317，超出宽容差，不能拼成连续偏斜变化。重叠样本盘口没有可信同步时点，均不用作成交价。 同一模型下 HO、IO 收盘两翼实际 Delta 各为 +0.2929／−0.2549、+0.2902／−0.2382。MO 结算仍选 6300、5700，Delta +0.24315／−0.28793，平值 31.303%。[独立盘口记录](https://github.com/farfromexact/China-Commodities-Engine/blob/1fa02b156e0be828bb0c4765d9ba969118b11296/data/index_derivatives/books/latest.json)的时点未经验证。MO 的 10Δ 沽翼最近也只有 −0.1775，偏离大于 0.03，不报深尾偏斜。IO 二月的模型 RR 收盘 +0.042、结算 −0.505，连符号都变，撤回跨月偏斜交易。

换成一张 MO2701-C-6000，[23 日收 167 点](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/options_surface/trade_date=2026-12-23/part-53843192d78b4ffb01e2.parquet)，乘数 100，权利金 16700 元，往返假设 200 元（手续费各 60 元，余量 80 元），持至到期按现金结算值 6169 才打平。按上面收盘远期、单腿 IV 31.478%、剩余 22/365 年作 Black-76 次日收盘附近静态估算，远期涨 50 点、不动、跌 50 点的净额约 +1881、−611、−2887 元。涨 50 点但 IV 回到 26%，反亏约 1334 元。远期与 IM 不保证同步，报价仅为跨一日压力，最高损失预算 16900 元。当日微弱反弹不宜改买认购。

**个股异常能否独立于市场定价？** 数据仓全量筛选，本轮核对原始行值。[23 日筛选表和八份明细索引](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/chat/radar_stock_candidates.json)共 5584 个不同代码，行情字段最晚 17:01:48。剔除 9 家停牌，5575 家有有效收益和市值，缺行业 362 家。按申万一级和市值五等分组双重可比 5213 家，要求 17 至 23 日五日复合收益及相对 16 至 22 日日均成交倍数有效、当日成交至少 1 亿元，余 2348 家。当日相对两组中位数同向偏离均至少 5 个百分点，强 120、弱 75，各核成交最大一家。下列两家均不入榜。

**摩尔线程 688795。** [第 311 行](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/chat/stock_rows/08.csv)收 352 元、涨 5.09%，高于电子与最高市值组 8.81、6.44 个百分点。五日 +8.44%，相对两组 +14.73、+10.06 个百分点，成交为前五日均值 1.32 倍。[10 月 29 日三季报，第 1–3、6–11 页](https://static.cninfo.com.cn/finalpage/2026-10-29/1225636387.PDF)金额换算为亿元。前三季收入 32.886 对 7.846，毛利率约 53.71% 对 61.87%，归母 0.377 对 −7.235。扣掉非经常性损益 1.684 后仍亏 1.307。单三季度归母 0.493、扣非 0.201，已有改善。

前三季经营现金 −33.092 对 −14.995。销售收现从 5.657 增至 31.383，采购付款从 10.855 增至 51.494，两项同比净拖累约 14.91，其余约 3.18。再减购建 8.175，余 −41.267。较年初存货多 20.305、应收多 5.602、预付多 8.166，减去应付增加 0.1775、加合同负债减少 0.0843，粗算吸收 33.98，较利润与经营现金差约多 0.51，未调税项、减值和折旧。若预付能转成销售并回款，现金缺口才有逆转基础。[12 月 3 日公告](https://static.cninfo.com.cn/finalpage/2026-12-03/1225703082.PDF)截至 11 月末尚未实施所述回购，不能解释 23 日买盘。市值约 1654.5 亿为九个月收入 50.31 倍，若要将全年比值降到假设的 40 倍，四季度收入至少约 8.48 亿。仅达销售门槛不解决现金消耗。

**二六三 002467。** [第 275 行](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/chat/stock_rows/02.csv)收 6.76 元、跌 8.77%，落后通信和第四市值组 5.02、6.67 点。五日 −0.15%，反领先两组 4.24、1.81 点，成交 1.31 倍。[12 月 22 日异动公告](https://static.cninfo.com.cn/finalpage/2026-12-22/1225737577.PDF)针对先前上行，未发现应披露未披露重大事项，不能当作 23 日新利空。

[10 月 28 日三季报第 2–3、6–8 页](https://static.cninfo.com.cn/finalpage/2026-10-28/1225628503.PDF)金额为万元。前三季营收 69014.98 对 59064.87，成本 45141.13 对 33548.06，毛利少约 1643，国际线路放量未等比例转成利润。合并净亏 366.16，少数股东损益 +664.65，归母 −1030.81，对上年 +7582.56。投资收益从 +4409.09 转为 −3919.77，变动 −8328.86，归母变动 −8613.37，差额 −284.51 还包含经营、税和归属等，不能把税前投资损益全部当归母。非经常性损益 −2962.69 主要与苏州龙遨所持银诺医药的公允价值变化有关，扣非仍赚 1931.88；单三季度归母 894.27、扣非 1236.97。

销售收现 82119.98 对 67197.26，采购付现 52366.86 对 38718.04，合计改善约 1274，其他经营收支净拖累约 1936，经营现金从 9547.97 降至 8886.37。减购建 19048.92 后为 −10162.55。约 93.65 亿市值相当于九个月收入 13.57 倍，恢复毛利和降低投资波动比单季扭亏更重要。两股都缺可验证的短期自由现金流重估，个股承担公司风险，行业 ETF 稀释特有收益，指数期货也不能精确表达这两项分歧。保留现金。

## 9. 未来24小时／7天风险与下一窗口地图

中国股指 24 日 09:30 开市，按第 5 章处理。[上交所港股通安排](https://www.sse.com.cn/services/hkexsc/disclo/announ/c/c_20261217_10841110.shtml)24 日下午、25 日停通，28 日恢复，港股资金不能作同步确认。关注 24 日收盘后上述 12 个可比行业，时间晚于日内退出。美元资金先看 24 日约 21:00 公布的 23 日 SOFR，再看 28 日约 21:00 公布的 24 日读数。[25 日上海出口订舱指数](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411578.jsp)可交叉检验航运风险。未核到足以改变所选行动的新增公司财报时点，不预设公告结果。

**今晚先辨别假期缩量，节后再用财政供给检验高利率能否被吸收。** 以下为北京时间，美东冬令时加13小时。美国初请已经公布，不能按旧日历再计一次。[美联储公告](https://www.federalreserve.gov/newsevents/2026-December.htm)说明24日例行日、周统计延至28日。

| 北京时间 | 事件与交易窗口 | 会改变判断的结果 |
|---|---|---|
| 12月24日22:30至25日02:00 | [纽交所24日常规交易09:30至提前收市13:00美东，25日休市](https://www.nyse.com/trade/hours-calendars)，28日22:30重开常规交易 | 若指数继续涨而纳市跌家更多，不把半日市当全面确认 |
| 24日23:00 | [美国4、8周短券竞争性投标截止，900亿、950亿美元](https://retailinterest.com/treasury/auction-schedule) | 关注跨年资金成本，不拿短券信号判断十年期限溢价 |
| 25日01:30／02:30 | [CME黄金／能源提前结算，25日当地不发布结算](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/christmas-holiday-settlement-times-2026.pdf) | 结算时刻不等于收盘，若航运消息发生在之后，计入重开跳空 |
| 29日00:30／02:00，30日02:00 | [美东28日2、5年及29日7年竞争性投标截止](https://tbilldesk.com/calendar/)，依次690亿、700亿、440亿美元，[交叉核对公告转录](https://retailinterest.com/treasury/auction-schedule) | 若中标收益率连续高于投标前同券预发行收益率，且实际利率上升，压低长久期偏好。若低于预发行收益率且广度扩散，弱化该顾虑 |
| 30日23:30，31日03:00 | [EIA周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)及[12月8—9日联储会议纪要](https://www.federalreserve.gov/newsevents/2026-December.htm) | 先看放储、进口和成品库存，再看联储是否倾向连续加息。仅再次强调通胀偏高，增量有限 |
| 31日03:30 | [ICE布伦特2027年2月合约最后交易日为伦敦30日](https://www.ice.com/products/219/Brent-Crude-Futures/expiry)，[按常规19:28起两分钟结算窗结束时终止交易](https://www.ice.com/products/219/Brent-Crude-Futures) | 纪要与到期相距半小时，比较三月与四月价差，避免把换月跳变解释为供给冲击 |

## 10. 最终行动四行

A. 继续空仓，可能错过【A1】小盘反弹，提前抢买的计划损失超过目标收益两倍。  
B. 【A1】仅记录一次模拟首笔，今天没有实盘开仓或加仓条件。  
C. 24 日收盘看同一批 12 个行业的相对回报，检验大盘优势能否跨过反弹日。  
D. 回避追空小盘、裸卖期权和叠加融资敏感仓位，跳空与流动性压力可能同时出现。
