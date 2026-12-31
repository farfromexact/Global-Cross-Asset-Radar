# 全球跨资产 Radar｜调入小盘指数前，买盘还剩多少

北京时间信息截点 2026-12-31 07:44｜研究 v31，收件规则 v29。权益仓 `ce1f00ffd99b9515ca9e7a09d61a0a639699fe57`，商品仓 `e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7`。海外按当地交易日，交易窗口用北京时间。回查网页仅取截点前已公开的记录。

本文保留07:44时点的判断，实际交付晚于截点。下文“今天”和“未来24小时”从该截点起算，已过的观察或交易窗口不顺延，不能据此补做，也不推定成交。

## 1. 结论

**继续空仓。** 未来24小时最可能错过美国家庭护理商 Aveanna Healthcare（纳斯达克AVAH）调入标普小盘600前的反弹。按[盘后参考13.30美元](https://stockanalysis.com/stocks/avah/history/)计算，若限时退出时回到30日高点13.61，一股扣费赚0.27美元，跌至公告前低点13.01则亏0.33。[iShares小盘基金IJR的12月29日完整持仓](https://www.ishares.com/us/products/239774/ishares-core-s-p-small-cap-etf/latest-holdings.csv)未见AVAH，调入前的需求可能很大。最贴近生效日的常规收盘在1月4日，本次比较只到美东31日收盘前。对换股需求有中等把握，对提前兑现把握低。若新增披露仍有缺口且买盘提前出现才重新估价，本期放弃首笔。不同驱动的替代是第5章日元信托，只在原窗口按条件考察。

【V1｜触发仅观察美东31日常规盘首半小时13.27能否守住；撤销本期不开仓，纳入或并购延期取消或北京时间23:00结束观察】

【Y1｜触发美东31日常规盘首次卖一56.13至56.15；撤销先到55.96或56.60、首次未成、记录不明或北京时间1日04:55到时】

## 2. 全球仪表盘

**小盘股弱势横跨中美，信用和外汇却没有显示全球融资同步收紧。** [权益快照](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/radar_screen.json)12月30日16时段抓取的美股、油金、美债仍多为29日，下文另核30日纽约行情。

### 海外利率与风险偏好

美国短端回落，长端却仍要更高补偿。按[美国财政部12月30日名义曲线](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_t)（纽约约15:30指示买价，北京31日04:30），日、周分别对29日和23日。[美联储H.15，30日发布](https://www.federalreserve.gov/releases/h15/)可交叉核前两基期。[圣路易斯联储T10YIE](https://fred.stlouisfed.org/series/T10YIE)于北京06:02更新，实际利率用同日名义减盈亏平衡反算，[实际收益率直接序列](https://fred.stlouisfed.org/series/DFII10)仅至29日。

|美国指标|12月30日|日变 bp|周变 bp|含义|
|---|---:|---:|---:|---|
|2年 / 5年|4.83% / 4.87%|−2 / −2|−3 / 0|前端未追涨加息幅度|
|10年 / 30年|5.06% / 5.47%|−1 / +1|+3 / +5|长久期未跟随避险|
|30减2 / 10减2|64 / 23 bp|+3 / +1|+8 / +6|熊陡集中在周线长端|
|10年实际 / 盈亏平衡|约2.90% / 2.16%|+1 / −2|+4 / −1|折现压力来自实际端|

[12月8—9日会议纪要](https://www.federalreserve.gov/monetarypolicy/fomcminutes20261209.htm)在[北京31日03:00公布](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261230a.htm)，会上加息25bp至4%—4.25%。当时市场路径至2027年底约含三次25bp（含当次），调查众数为两次，一部分差距可能来自期限溢价。那是会时预期。纪要所述长端溢价此前回落，不能据这周陡峭化断言溢价反转。[道琼斯经MarketScreener刊发的12月29日拍卖报道](https://www.marketscreener.com/news/u-s-7-year-treasury-auction-draws-weaker-than-expected-demand-ce7959d8dd8af422)显示440亿美元7年券得标4.985%，较发行前4.971%高1.4bp，投标倍数2.30，前次2.43。供给消化也能解释长端软，次日7年回到4.95%，尚不像连续失灵。

|其他市场|12月30日当地值|日变与解释|
|---|---|---|
|美元指数 / 欧元兑美元 / 美元兑日元|106.999 / 1.0597 / 162.39|+0.18% / −0.25% / −0.22%，[新华社31日04:35纽约尾市报道](https://www.xinhuanet.com/fortune/20261231/03c64c7540d14f60a1eebd1fcd340a66/c.html)，日元并未跟欧元走弱|
|美元兑离岸人民币|6.6617|−0.0102，[每经31日06:13纽约尾盘](https://www.nbd.com.cn/articles/2026-12-31/4692159.html)，人民币升值缓冲进口成本|
|标普500 / 纳斯达克100|7,331.44 / 27,555.18|[标普页面](https://www.spglobal.com/spdji/en/indices/equity/sp-500/)未显终值，按[美联社30日16:42美东](https://ny1.com/nyc/all-boroughs/ap-top-news/2026/12/30/how-major-us-stock-indexes-fared-wednesday-12302026)跌61.96点。[纳指公司当日值](https://indexes.nasdaqomx.com/Index/Overview/ndx)的变动栏与前收冲突，只取点位|
|美股波动 / 高收益债利差|[Cboe VIX](https://www.cboe.com/tradable-products/vix/) 16.82 / [ICE经FRED发布](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)351bp|前者30日+1.27，后者只至29日、−1bp，信用还不能验证30日恐慌|


[美债转录](https://globalcharts.com/markets/bonds/)与[17:30美东复核](https://moneytrackerdaily.com/trackers/treasury-yields)支持主要期限。[Kim–Wright十年期限溢价](https://fred.stlouisfed.org/data/THREEFYTP10)12月24日报89.66bp，日−0.21、周+2.77bp，[模型](https://www.federalreserve.gov/data/three-factor-nominal-term-structure-model.htm)29日更新，不能分解30日波动。[财政部预计](https://home.treasury.gov/news/press-releases/sb0675/)下一季净市场融资从6180亿升到8000亿美元，其中现金目标升1500亿。[再融资声明](https://home.treasury.gov/news/press-releases/sb0678/)倾向稳定附息债规模。七年券[本次](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2026/R_20261229_2.pdf)间接投标获配约222亿，占竞争分配50.5%，[上次](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2026/R_20261125_3.pdf)58.2%。追加供给压力更可能先在短票显现。

[点阵图](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)2027年末中位4.625%，比现中点高50bp。[30日07时美东期货推算](https://www.shortratesdesk.com/notes/2026-12-30)纪要前已含1月约21bp、3月39.9bp，[30日互换估计](https://rateprobability.com/fed)4月约50bp，后者时区不清，只用来界定量级。若1月仅加25或不动，前者仅余4bp，后者反向21bp。追空短端需要通胀超预期。

美元、欧元和日元按[23日纽约尾盘](https://imgs.news.cn/fortune/20261224/b7d8d5feb65446f3a1a964e0c04eb795/c.html)分别周变+0.59%、−0.71%、+0.33%（日元按美元兑日元），[美元兑离岸人民币](https://cointime.cloud/news/92787.html)周跌0.70%。[欧洲央行30日参考值](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html)折美元兑日元162.53、兑在岸人民币6.6621，时点及市场不同。29日[有效联邦基金利率](https://fred.stlouisfed.org/data/EFFR)4.14%持平，[SOFR](https://fred.stlouisfed.org/data/SOFR)4.21%日−1、周+4bp。相对[€STR](https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_short-term_rate/html/index.en.html)2.698%和[日本短端政策](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf#page=1)1.5%，美元年息高约144、264bp。与[离岸人民币一周拆息](https://www.gate.com/zh/news/detail/cnh-hibor-rates-fall-across-all-major-tenors-on-december-30-two-week-rate-26570993)1.57455%粗比，七天仅约5bp，远小于即期汇损。人民币走强可减轻进口通胀，不据此推断跨境流量。

### 区域股市与风险

30日当地收盘，日对29日、周对23日。亚洲、欧洲均早于纪要。纽约常规盘结束于北京31日05:00。编制商未返回完整历史行的用行情商和收市报道。

|指数|点位|日 / 周变 %|含义|
|---|---:|---|---|
|[标普500](https://fred.stlouisfed.org/data/SP500) / [纳斯达克100](https://indexes.nasdaqomx.com/Index/Overview/NDX)|7331.44 / 27555.18|−0.84 / −0.64，−0.72 / −1.11|纳指按前收27755.77重算|
|罗素2000，[当日](https://apnews.com/article/wall-street-stocks-dow-nasdaq-452fc0f1432ad4cb4c2f33d1ca5b34a4)及[前周](https://abcnews.com/Business/wireStory/major-us-stock-indexes-fared-wednesday-12232026-139154854)|2645.17|−1.53 / −1.62|日落后标普0.69个百分点|
|欧洲[STOXX 600](https://stoxx.com/index/sxxp/)及[历史](https://ca.marketscreener.com/quote/index/STOXX-EUROPE-600-EUR-7477/)|663.04|+0.16 / +0.91|未随美股下行|
|[日经225](https://indexes.nikkei.co.jp/nkave/archives/data?list=history) / [韩国综合](https://www.thepaper.cn/newsDetail_forward_34814761)|61060.46 / 5177.80|+0.50 / +1.44，−1.16 / −0.87|亚洲科技敞口分化|
|[香港恒生](https://cn.investing.com/indices/hang-sen-40-historical-data)|22723.81|+1.01 / +0.58|港股与人民币同强|

[美股普通股和ADR](https://www.insiderfinance.io/market-breadth)1118涨、4009跌、114平，剔平后上涨21.81%，前日41.67%、前周57.57%，一年新高75、新低294。[路透](https://new.streetinsider.com/Reuters/Wall%2BSt%2Bset%2Bfor%2Bhigher%2Bopen%2Bas%2BAI%2Bsector%2Brecovers%2Bahead%2Bof%2BFed%2Bminutes/27525025.html)全美成交150.6亿股，比20个完整时段均量低16.8%。[杠杆基金](https://www.cftc.gov/dea/futures/financial_lf.htm)28日罗素小合约净空36821手，周增空10592，按[发布日历](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm)31日04:30可见。存量空头若平仓，可能恰好给AVAH提供支撑。

[VIX](https://fred.stlouisfed.org/series/VIXCLS)周升1.14点，[一、二月期货结算](https://www.cboe.com/markets/us/futures/market-statistics/settlement/futures/daily)18.4469、19.3007，保护升温仍未倒挂。[债波MOVE](https://www.eoddata.com/stockquote/INDEX/MOVE.htm?e=INDEX&s=MOVE)88.64，日−0.50、周+3.59点，取日线辅助。[高收益](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)与[投资级](https://fred.stlouisfed.org/series/BAMLC0A0CM)期权调整利差至29日为351、96bp，周−7、−1bp。[HYG](https://stockanalysis.com/etf/hyg/history/)30日收76.08美元，日−0.26%、周−0.16%，按[前日久期](https://www.ishares.com/us/products/239565/ishares-iboxx-high-yield-corporate-bond-etf)3.08及中端降2bp，剔除利率利好后的跌幅约0.32%，相当于收益率上移10.5bp，但前日约0.17%的市价溢价消失就能解释一半。只有利差重越358bp且HYG续跌，才提高信用冲击权重。16—30日十个[标普日收益](https://fred.stlouisfed.org/data/SP500)与[十年名义](https://fred.stlouisfed.org/data/DGS10)、[实际利率](https://fred.stlouisfed.org/data/DFII10)日变相关约+0.70、+0.48，剔17日降至+0.33、+0.05，不能靠长债稳定对冲。

### 商品与输入成本

按30日当地结算，日、周同月对29、23日。金用美元/盎司，油用美元/桶。交易所滚动公报只在明确匹配交易日时使用。

|合约|最新|日 / 周变 %|含义|
|---|---:|---|---|
|COMEX黄金2027年2月GCG27，[路透](https://in.marketscreener.com/news/gold-nears-one-month-low-as-dollar-firms-ahead-of-fed-minutes-ce7959d8d18ef22c)及[23日基准](https://velocityfinancialbrokers.com/research/daily/2026-12-24-daily-market-report.pdf#page=3)|3533.60|−0.86 / −2.35|避险不及实际利率压力|
|WTI二、三月CLG27、CLH27，[当日](https://raymondjames.websol.barchart.com/?module=topNews&region=US&selected=news&storyID=9483978&symbol=)及[前周](https://raymondjames.websol.barchart.com/?0=NEWS&module=topNews&region=CA&selected=news&storyID=9417759&symbol=)|76.36 / 75.88|−3.26 / −6.06，−3.16 / −5.68|相邻月仍倒挂0.48|
|WTI六月、十二月CLM27、CLZ27|73.77 / 68.90|−2.92 / −4.49，−1.94 / −2.75|近端跌得更多|
|[布伦特二月](https://www.xinhuanet.com/fortune/20261231/f419bf571dc84005b8e8f97cdc0daa7d/c.html) / [三月](https://pricing.ems.schneider-electric.com/ice/default.aspx)|87.03 / 84.32|−2.62 / −3.99，−3.28 / 未核|[二月已到期](https://www.ice.com/products/219/brent-crude-futures/expiry)，三月同月跨洋差8.44|

[境内五分钟末值](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/latest.json)属31日，01:00沪铜CU2702为91850元/吨，02:30上海原油SC2702为549元/桶，沪金AU2702为758.68元/克，沪银AG2702为9632元/千克，较[日收](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/latest.json)+0.19%、−1.22%、−1.16%、−2.57%。均早于纪要及纽约原油结算。二月WTI与人民币汇率合算一周降约6.72%，运费和油种会改变落地幅度。

### 中国利率与股指

[30日收盘及基差](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/latest.json)、[历史](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_history.json)与[期权](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_latest.json)。基差为2027年1月期指减现货，日、五日变化用点。期权为同月收盘模型平值年化%，变动用百分点。

|指数 / 期指|现货点|日 / 五日 %|基差及日 / 五日变|期权及日 / 五日变|
|---|---:|---|---|---|
|上证50 IH|2794.9846|+1.40 / +1.10|−3.18，+3.33 / +8.05|HO 10.163，−0.529 / −1.663|
|沪深300 IF|3950.5201|+0.98 / +0.54|−6.12，+5.09 / +12.13|IO 14.275，−0.359 / −1.312|
|中证500 IC|6311.3856|−0.07 / −1.02|−19.79，+3.22 / +21.32|无同标的中金所期权|
|中证1000 IM|5879.3884|−0.92 / −1.92|−10.19，+5.34 / +29.75|MO 30.323，+0.305 / −0.980|

[三月国债期货](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/treasury_futures/latest.json)每百元面值净价及较[29日前收](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/treasury_futures/snapshots/2026-12-29.json)、[23日收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/treasury_futures/snapshots/2026-12-23.json)变动如下，均按同月收盘互比。TS2703两年102.848（+0.018/+0.032），TF2703五年107.205（+0.055/+0.125），T2703十年110.740（+0.080/+0.225），TL2703三十年120.330（+0.330/+0.780）。长端强，缺最便宜交割券转换与久期，不推现金收益。[十年现券曲线](https://yield.chinabond.com.cn/cbweb-pbc-web/pbc/more?locale=en_US)1.5589%，低美债约350bp。

[30日回购，31日07:13生成](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/funding/latest.json)隔夜、七天、十四天按序，年化%及日变bp。存款类质押加权DR为1.2261/1.3893/1.3838（−2.10/+4.68/+1.24），全市场R为1.3002/1.5225/1.4896（+2.12/+1.23/−6.62），交易所GC收盘1.580/1.510/1.405（−1/−1/−2.5）。对[23日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/funding/snapshots/2026-12-23.json)周变依次为DR +0.29/+13.31/+2.90、R +4.50/+19.42/−4.79、GC +12/+13.5/+2bp。R007减DR007从[29日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/funding/snapshots/2026-12-29.json)的16.77降至13.32bp，日缩3.45bp，但对一周前7.21仍扩6.11bp。[另一报道](https://www.cnfin.com/hb-lb/detail/20261230/4516038_1.html)约10.52bp，未混入上述序列。跨年资金分层仍在，结合人民币升值、债市走强，全面紧缩的证据仍不足以做空小盘。

**Human Attention Radar｜人类注意力雷达**

先记原词再看资产。30日07:44至31日07:44的24小时查[百度](https://top.baidu.com/board?tab=realtime)、Google Trends [美](https://trends.google.com/trending?geo=US&hl=en-US&hours=24)[英](https://trends.google.com/trending?geo=GB&hl=en-GB)[德](https://trends.google.com/trending?geo=DE&hl=de)[法](https://trends.google.com/trending?geo=FR&hl=fr)[日](https://trends.google.com/trending?geo=JP&hl=ja)[韩](https://trends.google.com/trending?geo=KR&hl=ko)[印](https://trends.google.com/trending?geo=IN&hl=hi)[巴西](https://trends.google.com/trending?geo=BR&hl=pt-BR)[印尼](https://trends.google.com/trending?geo=ID&hl=id)[墨西哥](https://trends.google.com/trending?geo=MX&hl=es)、[GitHub](https://github.com/trending)、[HN](https://news.ycombinator.com/)、[Product Hunt](https://www.producthunt.com/leaderboard/daily/2026/12/30)及[中](https://apps.apple.com/cn/iphone/charts/36?chart=top-free)[美](https://apps.apple.com/us/iphone/charts/36?chart=top-free)应用榜。31日07:46—48回查，[美4小时](https://trends.google.com/trending?geo=US&hours=4)与[7天](https://trends.google.com/trending?geo=US&hl=en-US&hours=168)、[巴4小时](https://trends.google.com/trending?geo=BR&hl=pt-BR&hours=4)与[7天](https://trends.google.com/trending?geo=BR&hours=168)仅作窗口核查，分别从31日03:44和24日07:44起算。其余地区缺可复现的同口径两窗。动态页不能还原截点名次，未据此判定热度加速或无异常，社区未找到可核付费迁移。

- **巴西南部停电值得复查。** [巴西转载榜](https://pastcharts.com/trends/BR/)的 rge、ceee equatorial、temporal porto alegre 合并一件。rge 组起始03:00，页面2K+缺采集分钟，剔除该量。[居民询问停电](https://www.reddit.com/r/portoalegre/comments/1yxn5lx/estao_sem_luz_tamb%C3%A9m/)，[阿雷格里港市政府04:01](https://prefeitura.poa.br/defesa-civil/noticias/porto-alegre-registra-rajada-de-vento-superior-107-kmh-nesta-quarta-feira)报阵风逾107公里/时、35起民防事件。[MetSul 06:13](https://metsul.com/2026-12-30-vendavais-rajadas-previsao/)报当地19时RGE、CEEE分别73.4万、42.7万户停电。后者占[Equatorial三季报第19页](https://ledge.com.br/api/documento/dd995d01-33f0-4c23-90b3-accc85aa1796#page=19)当地客户21%、集团2.83%。[EQTL3](https://br.investing.com/equities/equatorial-on-nm-historical-data)跌0.34%至34.72雷亚尔，[CPFE3](https://br.investing.com/equities/cpfl-energia-on-nm-historical-data)涨0.66%至42.76，[大盘](https://exame.com/invest/mercados/ibovespa-hoje-30-12-2026/)跌0.07%。[当地18时收市](https://www.b3.com.br/data/files/83/36/BB/10/4F881A10F75B881AAC094EA8/CL%20055-2026-VNC%20NOVOS%20HORARIOS%20DE%20NEGOCIACAO_EN.pdf#page=6)早于统一统计，未必低估损失。按[监管决议](https://www2.aneel.gov.br/cedoc/ren20251137.pdf#page=24)及[适用说明](https://www.gov.br/aneel/pt-br/acesso-a-informacao/perguntas-frequentes/faq-resolucao-normativa-no-1-137-2025)，紧急情形中低压用户城市和非城市看连续24、48小时。若10%受影响户按城市低压30小时、每户适用基数100雷亚尔补57.53，合计约246万，快修可显著降低。1月1—2日清晨查复电，须大面积超时、公司确认净自付且[4日21时复市](https://b3.com.br/pt_br/noticias/confira-o-funcionamento-da-b3-nos-feriados-de-natal-e-ano-novo.htm)仍未反映才重算空头，快修或跳空充分就放弃。
- 美国 power grid emergency 的[滚动原词页](https://ahead.lectiq.ai/UnitedStates/trend/power-grid-emergency-b87073)不能复现截点前量级，剔除搜索强度。[能源部12月18日命令](https://www.energy.gov/documents/202-26-59-order-sherco-1#page=1)要求Sherco一号765MW保持可用，未证实增发。[XEL](https://stockanalysis.com/stocks/xel/history/)收78.84跌1.12%，[公用事业基金](https://stockanalysis.com/etf/xlu/history/)跌1.35%，须核[MISO调度](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/)。中国“美团外卖、淘宝闪购被罚款200万元”[百度至07:02](https://ranking.is/china-pulse/topic/2026-12-31-200-33a8cb/)从第5到6到7，只能确认排名下降。均无新增交易。

## 3. 当前定价与关键分歧

**先买入等指数接货，最大争议是还剩多少人没买。** [标普12月28日更正公告](https://press.spglobal.com/2026-12-28-C-O-R-R-E-C-T-I-O-N-S-P-Dow-Jones-Indices)确认AVAH于1月5日开盘前替换Centerspace。[收购方](https://investors.irtliving.com/news-events/press-releases/detail/369/independence-realty-trust-announces-anticipated-closing-date-of-merger-with-centerspace)预计4日盘后交割，仍有先决条件。31日是生效前倒数第二个美国交易日。若被动资金在4日收盘贴近基准换股，今天空仓者能赚的只有提前交易的价差。

**三组现有基金和一组历史规模给出不同答案。** 12月29日[iShares IJR](https://www.ishares.com/us/products/239774/ishares-core-s-p-small-cap-etf)和[State Street SPSM](https://www.ssga.com/us/en/institutional/etfs/state-street-spdr-portfolio-sp-600-small-cap-etf-spsm)页面记录净资产各约1009.87亿、153.29亿美元。动态页会刷新，IJR的30日值不回填。SPSM的29日指数统计有603只，平均市值30.4492亿美元，乘得18360.87亿美元。该乘积是规模近似，未核为官方流通调整分母。[公司11月12日季报封面](https://www.sec.gov/Archives/edgar/data/1832332/000119312526456866/avah-20261003.htm)11月6日总股数21840.96万，减[11月10日13G/A披露的潜在合计](https://ir.aveanna.com/static-files/94f41993-adbe-486a-a6d6-becb02c320a9#page=7)8263.72万，得13577.24万股。另一端用[流通估计](https://stockanalysis.com/stocks/avah/statistics/)12989万股。两者均不能代替正式可投资权重。

按基金规模除以上述市值，再乘股票数。下表列理论所需**总仓位**，75%是降低复制比例的假设，未扣老仓。欧洲基金按[12月29日同日份额类别合计净资产](https://www.ishares.com/uk/professionals/en/products/251920/ishares-sp-smallcap-600-ucits-etf)24.30亿美元计一次。[Vanguard三季度资料](https://workplace.vanguard.com/assets/corp/fund_communications/pdf_publish/us-products/fact-sheet/F3345.pdf#page=1)全复制基金60.87亿已含ETF的39.99亿，只作扩大范围的压力。另用[标普2025年底年度调查第1页](https://www.spglobal.com/spdji/en/documents/index-news-and-announcements/spdji-indexed-asset-survey-2025.pdf)交易所产品1071.80亿加其他被动产品544.24亿，排除衍生品和主动比较基准。这一行整体替换前三行，不能相加。

|规模情景，亿美元|完全复制，万股|75%复制，万股|
|---|---:|---:|
|美国两只1163.16|823—860|617—645|
|加欧洲实物基金1187.46|840—878|630—659|
|另加Vanguard旧值1248.33|883—923|662—692|
|以去年末被动资产1616.04替换|1143—1195|857—896|

**最大的基金29日直接持有多少？** [iShares IJR逐项持仓CSV](https://www.ishares.com/us/products/239774/ishares-core-s-p-small-cap-etf/latest-holdings.csv)表头为美东12月29日，685条资产记录中按代码AVAH和名称AVEANNA均无匹配，仍列Centerspace（CSR）1,013,590股。该链接随交易日滚动，回查以表头日期为准。按[美国证监会2025年1月16日披露说明](https://www.sec.gov/about/divisions-offices/division-investment-management/accounting-disclosure-information/adi-2025-15-website-posting-requirements)，前一营业日收盘持仓须于下一营业日常规盘开市前公开。29日记录应在30日开盘前可见。截点为美东30日18:44，尚未到31日开盘，不能将29日的直接持仓沿用至30日，也不能把互换等间接敞口当零。[SPSM](https://stockanalysis.com/etf/spsm/holdings/)29日及[VIOO](https://stockanalysis.com/etf/vioo/holdings/)11月底披露可见的前25只，未见此股，不足以证明零仓。

IJR占两只美国基金资产的86.82%，按1009.87÷18360.87乘股数代理，完全复制对应714.41万至746.76万股，75%复制为535.81万至560.07万股。第三行资产若按75%复制，其余基金假设已持有各自目标的20%，只对IJR按29日披露取直接持仓零，待配量约为（1009.87＋238.46×0.8）÷18360.87×股数代理×0.75，即637万至666万股。若所有基金都已买两成则为530万至554万股。若IJR在30日单独补到目标的四分之一，其余不变，待配量降到约503万至526万股。三种均为情景，正式指数权重、其他基金仓位与30日交易未知。

[AVAH逐日行情](https://stockanalysis.com/stocks/avah/history/)28至30日由13.30升到13.39，涨0.68%，比[IJR](https://stockanalysis.com/etf/ijr/history/)强约2.45个百分点。29、30日成交633.89万、451.76万股，扣此前20日均量204.86万的两倍，多约675.94万股（按未取整量算）。即使只看上述637万至666万股，也相当于平时3.1至3.3个交易日的成交量。以两日超额成交作一个极强的供给假设，其中要有约94%至99%可转售才能覆盖这笔规模。若只有一半，差额仍有299万至328万股。成交可能多次转手，已有持有人也能卖，若30日基金直接增持与超额成交重合，不能既扣减待配量又把该笔成交算作可供出售的库存。

**需求越接近收盘集中，越难在本窗口拿到。** 基金靠近1月4日收盘换股可少承担提前偏离基准的风险。套利资金若预期收盘买单大，可能在31日抢买，也可能正好把29、30日买到的股票卖给后来者。29日开14、最高14.15，30日高点降至13.61，放量后仍未收复首日开价。较大的待配情景使AVAH保留现价第一，却无法证明提前买单大于提前供货。31日常规开盘前可再看30日持仓，若已接近目标，提前抢买的理由反而削弱。若仍缺且首半小时量价走强，需从当时价格重算，不能回用13.30。

**第二个分歧是油价能否让利率压力退潮。** [EIA在30日23:30公布的周报](https://www.eia.gov/petroleum/supply/weekly/archive/2026/2026_12_30/download/summary.txt)至25日商业原油增500万桶，调查原预期[减210万](https://boereport.com/2026/12/30/us-crude-stocks-and-distillate-inventories-rise-gasoline-inventories-fall-eia-says/amp/)。[平衡表第1页](https://www.eia.gov/petroleum/supply/weekly/archive/2026/2026_12_30/download/overview.pdf)商业累库709千桶/日，含战略储备仅179。炼厂加工少225，净进口少335，调整由−336跳到391。若调整按零或前周不变，机械外推的周增量为223万或−13万桶。实测不改，继续外推须慎重。

按[美国能源信息署12月30日公布的纽约港汽油](https://www.eia.gov/dnav/pet/hist/EER_EPMRU_PF4_Y35NY_DPGD.htm)、[超低硫柴油](https://www.eia.gov/dnav/pet/hist/EER_EPD2DXL0_PF4_Y35NY_DPGD.htm)和[库欣原油](https://www.eia.gov/dnav/pet/hist/RWTCD.htm)估算，12月29日每桶3∶2∶1裂解毛差为(2×2.225＋2.985)×42÷3−80.90＝23.19美元，22日输入2.304、3.388、86.64。前周毛差25.30。跨区未扣运费与加工损耗，只检验边际变化。 馏分油库存增440万桶、四周消费同比−7%支持宽松，但[海运警报](https://www.ukmto.org/-/media/ukmto/products/20261230-ukmto_warning_280_26.pdf#page=1)及三月布油比六月贵3.97美元仍显示时间与地域有价差。若库存剔除调整仍上升且近月溢价消失，通胀回落才更可靠。若航线受阻，跨洋溢价可先升，国内化工与进口成本一起反弹。

**上期跟踪**　[12月26日12:53的S2、B2](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/b99788d952c89873337a0fabaeda0d51227e2a96/reports/2026/12/26/20261226T131754+0800_8032254ed08199422a2833380e504b82/global.md)及[11:18的S1、B1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/b99788d952c89873337a0fabaeda0d51227e2a96/reports/2026/12/26/20261226T113848+0800_d4f6366b5074a58d66f2eae2e0844b33/global.md)均限28日日盘。[28日全会话](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-28.json)白糖SR705最高5127，低于两次卖档下沿5131、5155，未见触发证据，S2另须SR701卖一≤5077。顺丁橡胶BR2702区间17320—17935覆盖B1买档17320—17350和17900撤销线，B2仅观察17640且二三月差>380。缺同步双腿、时序及分窗盘口，B1路径未知，B2不能确认。S2、B2于10:00结束，S1、B1日盘结束到期，记录不全者依原约撤销。[07:21的C1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/b99788d952c89873337a0fabaeda0d51227e2a96/reports/2026/12/26/20261226T074340+0800_48a985377c4819bb44632196dbde3a72/commodities.md)多沪铜CU2701空CU2702，同步可买差2770—2800且费用≤80，先见可卖差≤2690或现货联合反证撤。28日两腿收差3350，无法还原10:15前顺序，路径未知且到期。[30日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/latest.json)收差已到3520，BR二三月差仅315，糖五月收5149也不重启旧案。

同一轮股指方面，[12月26日12:53的I2](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/b99788d952c89873337a0fabaeda0d51227e2a96/reports/2026/12/26/20261226T131754+0800_8032254ed08199422a2833380e504b82/global.md)、[11:18的A1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/b99788d952c89873337a0fabaeda0d51227e2a96/reports/2026/12/26/20261226T113848+0800_d4f6366b5074a58d66f2eae2e0844b33/global.md)、[07:21的I1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/b99788d952c89873337a0fabaeda0d51227e2a96/reports/2026/12/26/20261226T074340+0800_48a985377c4819bb44632196dbde3a72/global.md)都是空中证1000期货IM2701。按[12月28日该合约开高低收](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_history.json)，首价5878即低于5883.4、5890、5883.4各自撤销线，优先撤销，最高5951亦未及5956、6020、5985。原10:30、14:30、11:30三窗均过，不推定成交。旧组381家至少191家收复12月23日收盘、原成交额权重是否过半及去金融后1000上涨成交占比，缺28日逐股路径与原成员标记，未能判定。新一轮按30日成分重评。

## 4. 统一机会榜

**AVAH仍排现价第一，本期放弃入场。** 29日基金披露增强了潜在需求的依据，交易时钟和30日持仓缺口仍未解决。第一行条件分只用于比较等待。最强的不同驱动机会是[日元信托FXY](https://stockanalysis.com/etf/fxy/history/)。按原参考价衡量同一天的温和反弹，FXY低于约56.245美元才在每元计划净损对应的收益上超过AVAH，按完整持有成本只考察56.13—56.15。以下按现分排序，一两分差距没有显著意义。

现=参考价，条=条件价，分数不代表胜率

| 方向 | 总分 | 逻辑25 | 赔率25 | 催化20 | 价与波15 | 技术15 | 预期持有 | 阶段 | 工具 | 亏损封顶 |
|---|---|---|---|---|---|---|---|---|---|---|
| V1 纳入前买需 | 现66/条63 | 21/19 | 12/14 | 17/14 | 9/10 | 7/6 | 1日内 | 放弃 | AVAH 多1 | 是 |
| Y1 日元空头回补 | 现62/条64 | 17/16 | 14/18 | 12/11 | 10/11 | 9/8 | 6日 | 待触发 | FXY 多1 | 是 |
| S3 白银调权 | 现59/条65 | 16/15 | 11/18 | 16/15 | 10/11 | 6/6 | 6至10日 | 待触发 | SLV 多1 | 是 |
| K1 新粮压力 | 现57 | 17 | 10 | 12 | 8 | 10 | 4日 | 受限 | C2703 空1 | 否 |
| M1 甲醇修复 | 现53 | 14 | 11 | 12 | 9 | 7 | 3日 | 受限 | MA703 多1 | 否 |

- V1｜AVAH=13.30美元/股×1@2026-12-31 06:51盘后末价｜非商品/中｜条件价=13.27美元/股｜【V1｜触发仅观察美东31日常规盘首半小时13.27能否守住；撤销本期不开仓，纳入或并购延期取消或北京时间23:00结束观察】
- Y1｜FXY=56.28美元/股×1@2026-12-31 07:30盘后末价｜非商品/中｜条件价=56.13美元/股｜【Y1｜触发美东31日常规盘首次卖一56.13至56.15；撤销先到55.96或56.60、首次未成、记录不明或北京时间1日04:55到时】
- S3｜SLV=36.42美元/股×1@2026-12-31 05:00常规收盘｜商品1层/低｜条件价=35.24美元/股｜【S3｜触发美东31日至1月7日常规盘首次卖一35.24至35.30且调权增配仍有效；撤销先到34.48或38.30、增配取消、首次未成或美东7日15:55到时】
- K1｜C2703=2118元/吨×10@2026-12-30 23:00五分钟末值｜商品2层/中｜现价｜【K1｜触发仅观察31日日盘玉米能否下探2108；撤销本期不开仓，14:30结束观察】
- M1｜MA703=3066元/吨×10@2026-12-30 23:00五分钟末值｜商品2层/中｜现价｜【M1｜触发仅观察31日日盘能否回到3109；撤销本期不开仓，15:00结束观察】

- 【V1】29日最大基金尚未见直接持仓，且九例中五例没回踩就上行，均支持提前参与的逻辑。等到13.27虽节省三美分，也可能遇到供货占优、催化时间缩短的路径，故条分反而低。支持位失守与止损分开检验。
- 【Y1】日元杠杆空头有回补空间，美元持息优势拖延兑现。相同截止下，低价提升凸性也可能意味着拥挤还在增加。第5章按两个可见报价核价。
- 【S3】iShares白银信托与股票调入同属预先交易的再平衡，实物传导另受美元和工业需求支配。只计国际指数调权一层。价差改善难以抵消跌破支撑的风险，按第5章单列。
- 【K1】[大连玉米三月](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/latest.json)有价格量仓与[北方四港库存覆盖升至6.13周](https://stock.finance.sina.com.cn/stock/go.php/vReport_Show/kind/11/rptid/851955091432/index.phtml)两层依据。[辽宁省粮储局发布序列](https://lcj.ln.gov.cn/lswzcb/xwdt24/tjxx/index.shtml)显示第49至52期分别发布于12月9、16、23、30日，连续四个周三。[30日第52期](https://lcj.ln.gov.cn/lswzcb/xwdt24/tjxx/2026123013471054019/index.shtml)对应29日玉米平均收购价2131元/吨。未核到31日14:30前能发布下一笔同口径均价的安排或临时渠道。不能排除抢粮带来的上涨，本期不开仓，只按参考价比较。至1月6日14:50，取[30日高点](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/latest.json)上一跳2141失效、按[三月玉米20日结算波动率](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-019.json)7.60%年化折四日约20元下沿2098兑现，买粮反证先到先退。扣每手30元（费8、滑点20、资金2），2118起算净亏260或赚170，若提前至首日按2108退出只赚70。若反弹到2128再空，净亏160或赚270，仅为价格敏感度。收购价反升、北港下海量恢复到前周56.3万吨附近，或东北新增收储确认库点且不晚于1月6日起收，都削弱卖压。按[玉米交易参数](https://www.9qihuo.com/shouxufei/c)和[大商所风险管理办法第十九条（2024年12月4日修订文本转发）](https://www.jingduqh.com/news/2715.html)，首个不利单边市按2257结算后幅度由6%升至9%，提保至11%，再至约2460则两个起点分别损3450和3350元。
- 【M1】郑州三月甲醇[MA703夜末3066](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/night/part-012.json)距日收3109仅43元，按[12月16日同月结算](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/market_state/part-002.json)3016失效、30日结算3172兑现，最迟1月5日14:55退出。每手10吨，往返36元（费14、滑点20、资金2）后保本3069.6，回日收赚394、回3016亏536。光大[30日报道](https://finance.sina.com.cn/money/future/2026-12-30/doc-inkfwyuk0844657.shtml)的4.41万吨外轮数在[23日原披露](https://qhweb.eastmoney.com/news/202612233962231572.html)已对应50.18万吨库存，不把它与[30日去库2.26万吨](https://www.cnfin.com/yw-lb/detail/20261230/4515970_1.html)相加。15万吨预估起止日和到港转实卸时差不明，单靠船期不能开仓。若真实入库7.5万吨，用[另一转述](https://www.sina.cn/news/detail/5381825908180749.html)未证实的7.1加去库2.26，假设净流出9.36或其八成估，去库1.86万吨或微累库。重新核同一周的库流量与各月曲线前，不设开仓条件。港口低库存与[一三月倒挂305元](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/latest.json)两层支持，三五月差收窄、三月贴近夜低，继续受限。

**未入榜的钢镍差。** [上期所10月23日通知](https://www.shfe.com.cn/publicnotice/notice/202610/t20261023_833816.html)把镍和不锈钢分别列入套利指令品种，跨品种组合另行通知。[11月26日上期发〔2026〕412号](https://www.shfe.com.cn/publicnotice/notice/202611/t20261126_834231.html)列明12月7日起支持热轧卷板与螺纹钢的跨品种组合。未核到能把二月镍多2手和不锈钢空5手作为一组同时全部成交的机制。同秒双边不能锁住整组，撤回同步执行方案，不拆腿，不打总分。[31日01时NI2702与SS2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/latest.json)分别110010、13645元/吨，镍2吨、钢25吨。钢减0.08倍镍由[30日收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/latest.json)4667增至4844.2，二月扩大177.2，三月也扩144.8。[印尼贸易部12月22日](https://www.kemendag.go.id/index.php/berita/siaran-pers/kemendag-sosialisasikan-kebijakan-tata-kelola-ekspor-sda-strategis)披露1月1日起启用NADI，38号条例新增两个须技术核验的镍生铁税号。[Katadata 12月23日报道](https://katadata.co.id/berita/energi/6b2ba039d0dc1/fee-ekspor-dsi-ancam-gerus-25-keuntungan-industri-pengolahan-nikel)的服务费为出口离岸货值的0.5%加每份合同上传费250万印尼盾。用[30日到港含税镍铁1034.5元/镍点](https://news.smm.cn/live/detail/GGS7L34EEOK3GZEKTIT43F3LOBUC5YB4BRPN3II)乘0.5%再乘8，41.38元/吨仅是比例敏感度。实际离岸计费、固定费分摊和转嫁率未知。纯镍也涨160，若全部钢价变化都由镍铁解释，每镍点需涨（177.2＋0.08×160）÷8＝23.75元。[成材去库](https://stock.finance.sina.com.cn/stock/go.php/vReport_Show/kind/11/rptid/851532507034/index.phtml)可独立支撑钢价，单批放行不能证明到港成本已稳定。

按[上期所6月30日通知](https://www.shfe.com.cn/publicnotice/notice/202606/t20260630_832357.html)，NI2702与SS2702一般持仓保证金分别为12%、7%，常规限幅10%、5%。结合[镍业务细则第二十九条](https://www.shfe.com.cn/index/othercontents/2026_Futures-Options/rules-1.pdf#page=5)、[9月24日发布的不锈钢业务细则第四十七条](https://www.shfe.com.cn/regulation/exchangerules/productrules/202608/t20260831_833156.html)和[7月6日发布的风险控制办法第五、八、十三条](https://www.shfe.com.cn/regulation/exchangerules/otherrules/202606/t20260622_832192.html)，交割月前第一月首个交易日适用10%，前一交易日结算调整，多项标准取高。以30日结算110010、13440元/吨估算，31日结算起逐腿占用60002.4元。两腿均按情景价计，至1月8日14:55，往返滑点290、手续费64、年化3%资金8天39，合计393元。每吨收窄1元每组得25元。仅收回二月多扩的32.4，净417元，对扩大至5000亏4288元。按30日结算对镍−10%、钢+5%约损3.41万元，若均为不利单边市且板价结算，次日−13%、+8%约损8.80万元。直接对夜末施加−10%、+5%的另一个情景约损3.95万元。上述压力均按未取整板价测算，实际退出可能更差。

股指相对价值的成交区间与现货强度相冲突，见第8章。强美元、全球融资收紧可同时打击白银、美国小盘和化工，印尼与中东的运输风险也会影响多条腿。五项从同一空仓起点各自衡量，不当作可同时投入的组合。

## 5. 最多三张完整研究／交易卡

**在同一退出窗口比较立即买、等价和保留现金。** 空仓交易损益为零。第一张为放弃的机会，后两张只考虑一股，不加仓。不同持有期用计划净损作分母另作首日比较，不假设有任何成交。

### 【V1】纳入前的买盘能否撑住13.27

依据标普[11月23日](https://www.spglobal.com/spdji/en/documents/indexnews/announcements/20261123-1485689/1485689_aes54val6hzo.pdf#page=1)、[24日](https://www.spglobal.com/spdji/en/documents/indexnews/announcements/20261124-1485698/1485698_dv6.pdf#page=1)、[12月4日](https://www.spglobal.com/spdji/en/documents/indexnews/announcements/20261204-1485929/1485929_shuffle546-december2026.pdf#page=1)、[16日](https://www.spglobal.com/spdji/en/documents/indexnews/announcements/20261216-1485964/1485964_mktx-idrm-46.pdf#page=1)公告，取12月生效、非跨指数迁入的九例。行情见[CTRI](https://stockanalysis.com/stocks/ctri/history/)、[TGLS](https://stockanalysis.com/stocks/tgls/history/)、[GRDN](https://stockanalysis.com/stocks/grdn/history/)、[COLD](https://stockanalysis.com/stocks/cold/history/)、[GTX](https://stockanalysis.com/stocks/gtx/history/)、[MGNI](https://stockanalysis.com/stocks/mgni/history/)、[CDNA](https://stockanalysis.com/stocks/cdna/history/)、[FIGR](https://stockanalysis.com/stocks/figr/history/)、[MIAX](https://stockanalysis.com/stocks/miax/history/)。倒数第二日收盘涨幅中位2.37%，开到收只剩1.17%，最后一日量放至约5.39倍，涨幅中位转为−0.93%。有五家来自同批，不能视作九个独立冲击。

**提前承受风险的证据比回踩子样本强。** 各股用当日价÷前收×13.39还原同一起点。取CTRI、TGLS的11月27日，GRDN的11月30日，COLD、GTX、MGNI、CDNA、FIGR的12月17日和MIAX的12月18日。全九例有八例日高达到13.61，六例达到13.75，日低均高于13.01。若把前收13.39作为已承担风险的起点、以收盘近似退出，每股扣0.04后中位收益约0.277美元。剔除12月17日同批五例，其余四例收盘涨幅中位仍有2.42%。这一对照包含跳空，未按盘中先触目标离场，不能当成盘后13.30买入至次日15:55的策略收益。

|折算后的日内路径|对提前承担风险的含义|等待买价的限制|
|---|---|---|
|CTRI、TGLS、MGNI、CDNA、FIGR均未低至13.30|五例最高都过13.75，只有提前承担风险才可能吃到完整涨幅|最低13.339至13.651，等13.27全部错过|
|GRDN、COLD、GTX、MIAX均低于13.27|四例最低依次13.058、13.174、13.062、13.223，均未触及13.01止损|GTX开13.788、MIAX开13.223，开盘即在观察区间外，前者越上界，后者破下界|

[GRDN当日](https://stockanalysis.com/stocks/grdn/history/)高13.649、低13.058，不能识别先到13.61撤销还是先回踩。COLD日高13.606，仍缺首半小时报价与先后。机械地从13.27到两者收盘，扣费后分别为−0.156与+0.026美元，不能认作成交。全样本的有利走势足以挑战空仓，但只覆盖四个生效日，调入原因、流动性和市场环境不同。即使不等回踩，九例中也有四例折算开盘已高于13.61，能否以截点前参考价进入恰是问题。

|一股现款，美元|虚拟比较窗口|
|---|---|
|[30日美东收盘与17:51盘后](https://stockanalysis.com/stocks/avah/history/)|13.39与13.30，后者距截点53分钟。13.27为公告后首日低|
|只观察|【V1｜触发仅观察美东31日常规盘首半小时13.27能否守住；撤销本期不开仓，纳入或并购延期取消或北京时间23:00结束观察】|
|路径|自截点起查逐笔成交与公告，一旦成交价先低于13.27或先达到13.61、事件延期取消或顺序不明，就剔除该等待路径。13.27是观察位，13.01才是已承担风险后的模拟止损。比较常规盘首半小时首次可买到13.27且成本不超0.04的路径。价格从13.33回到13.27即可满足，直接涨走则等待收益为零|
|假设持有|[28日低点](https://stockanalysis.com/stocks/avah/history/)13.01或以下止损，18日高13.75或以上止盈，按可卖买一，事件延期取消先退，其余美东31日15:55即北京1月1日04:55退出|

|起点|13.75|限时回13.61|限时回13.39|13.01|按13.75净比 / 两态保本率|
|---|---:|---:|---:|---:|---|
|盘后参考13.30|+0.41|+0.27|+0.05|−0.33|1.24 / 44.6%|
|常规盘条件13.27|+0.44|+0.30|+0.08|−0.30|1.47 / 40.5%|
|追到13.39|+0.32|+0.18|−0.04|−0.42|0.76 / 56.8%|

按美元现金，不融资，交易滑点与费用合计约0.038、年化4.5%一天资金约0.002，往返取0.04。平价退出亏0.04，跳到[14日收12.64](https://stockanalysis.com/stocks/avah/history/)各亏0.70、0.67、0.79，极端停牌本金及费用均有损失风险。若换回人民币，美元跌1%会再吃掉约0.13美元等值收益。两态只算目标与止损，13.75等利损上界为13.34。更可信的是在昨高内消化，若上沿仅13.61，等利损上界降至13.27，现价门槛升至55%，成本翻到0.08则远目标也只剩1比1。

最支持首笔的是五只未回踩者。若只有直接到13.61赚0.27与等价省0.03两种结局，前者占比超过10%即值得抢。加入提前失效一项，假如等待能避开0.33的损失，其他路径净差为零时，直达次数须超过失效次数的1.22倍。样本中没有触及止损的案例，无法据此估算失效频率。更重要的是，13.30比五只未回踩样本的折算低点都低。主动把成交假设抬到13.39，温和反弹仅赚0.18对亏0.42，门槛升至70%。按相同0.04成本，13.30起算要涨到13.67才与计划亏损相等，已高于30日高点。市场广度弱、30日高点低于29日，缺乏判断调仓会在31日提前到场的独立依据。放弃13.27至13.30，即使守住也不自动开仓。

同一常规盘结束前若改做空小盘，[反向日重置ETF RWM](https://www.proshares.com/our-etfs/leveraged-and-inverse/rwm)的29日敞口约87%互换、13%三月期货。取[30日基金官方市价30.23、净值30.21](https://www.proshares.com/our-etfs/leveraged-and-inverse/rwm)。滚动盘后页缺固定快照，不按小时报价作决策。按收市前五分钟近似重置、成本0.0442美元和零溢价，净额约30.21×（1−罗素涨幅）−30.2742。重复跌1.53%赚0.40，反涨亏0.53，每元计划损失只赚约0.76，按AVAH温和反弹的净比0.818倒推，约30.212美元才持平。跟踪偏差10bp再改变0.03。信用未确认扩散，不押相反方向。

### 【Y1】买日元要补偿美元持息优势

[12月28日CFTC杠杆基金](https://www.cftc.gov/dea/futures/financial_lf.htm)净空日元40599手，周增22379手，占总仓10.91%。另一[传统非商业分类](https://www.cftc.gov/dea/futures/deacmesf.htm)净多466手，拥挤集中在部分账户。[日本财务省30日](https://www.mof.go.jp/english/policy/international_policy/reference/feio/monthly/20261230e.html)公布本月至28日干预为零，[三季度干预合计](https://www.mof.go.jp/policy/international_policy/reference/feio/data/quarter/2026_3Q.html)15.3993万亿日元，不能当成这次保证。美元短端年息优势约264bp。只有空头被迫减仓或美元预期降温，汇率变动才容易压过持有成本。

[信托历史](https://stockanalysis.com/etf/fxy/history/)与[报价页](https://stockanalysis.com/etf/fxy/)复核，美东30日16时常规收56.40，18:30盘后见56.28，早次回查同时间也曾显示56.40。动态页冲突，分开测算，盘后不下结论。按美元现金，信托自身[费用与日元利息](https://www.sec.gov/Archives/edgar/data/1353613/000119312526450286/fxy-20260930.htm)体现在价格里。往返假设0.06，加美元年化4.5%至多九天约0.063，上取0.13。每股按12月初收56.98与52周低55.96测算，12月24日开56.60为部分回补情景。

|起点|56.98|56.60|55.96|净比 / 两态门槛|
|---|---:|---:|---:|---|
|56.28|+0.57|+0.19|−0.45|1.27 / 44.1%|
|56.40|+0.45|+0.07|−0.57|0.79 / 55.9%|
|56.13|+0.72|+0.34|−0.30|2.40 / 29.4%|
|56.15|+0.70|+0.32|−0.32|2.19 / 31.4%|

【Y1｜触发美东31日常规盘首次卖一56.13至56.15；撤销先到55.96或56.60、首次未成、记录不明或北京时间1日04:55到时】

[7月29日曾收56.13](https://chartexchange.com/symbol/nyse-fxy/historical/)，至8月3日升到58.50。[日本财务省11月9日逐日披露](https://www.mof.go.jp/policy/international_policy/reference/feio/data/quarter/2026_3Q.html)显示7月30、31日及8月3日卖美元买日元各7.9756、5.5523、1.8714万亿日元。那轮反弹与干预重合，只借用价格，不能外推自然回补幅度。截点起按逐笔成交先验撤销。美东31日09:30起首次有一股卖一落在区间才核价，成本不高于0.13，无法立即符合就撤。由56.28跌0.15与当日常规收盘涨额相同，回到56.13仍高于55.96。即使按56.40口径，回落0.27也未破年低。触发后仍须按实价核算，至56.98兑现、55.96失效，按可卖买一先到先退，最迟美东1月8日15:55即北京9日04:55退出。平价亏0.13，跳至55.15从56.28亏1.26、从56.13亏1.11，极端可损本金及费用。

**用同一天的退出成本重排。** 假定原窗口内美东31日15:55退出，日元信托只加一天4.5%资金，合计每股约0.067美元。回到56.60，56.28和56.40两个起点净赚0.253和0.133，至55.96净亏0.387和0.507。每元计划净损对应收益0.654和0.262，低于AVAH从13.30回13.61的0.818。令（56.60−买价−成本）÷（买价−55.96＋成本）＝0.818，等比价约56.245。若AVAH只能按13.39比较，净比0.429，日元的两个起点便分列其两侧，排序不稳。故不用冲突的盘后差价开仓。

**完整持有期仍按0.13。** 更可能只回56.60，两个现价版本分别赚0.19、0.07。温和回补下等利损入价56.15，56.13起算赚0.34对亏0.30，56.15起算赚亏各0.32。跌到区间若源于美元融资挤压，可能直接穿过年低，首次核价及撤销优先，不能把弱势当成利好。若总耗增到0.17，等利损界线降至56.11，整个等待区间失去吸引力，已超原成本上限。1月5日披露与[8日美国就业](https://www.bls.gov/schedule/2027/01_sched_list.htm)只用于理解空头变化。日元六日窗口短于白银调权期，催化不如调权明确，却少一层期货到实物传导。

### 【S3】白银要等出调权前的折价

[彭博10月29日](https://assets.bbhub.io/professional/sites/27/BCOM-2027-Target-Weights.pdf#page=1)把目标权重从3.943644%升至4.555981%，[11月末实际](https://assets.bbhub.io/professional/sites/27/BCOM-Month-End-Constituent-Weights.pdf#page=1)仅2.06%。用[SLV](https://stockanalysis.com/etf/slv/history/)和[商品基金BCI](https://stockanalysis.com/etf/bci/history/)作近似，截至29日为2.06%×(37.08/38.80)÷(22.78/23.36)＝2.019%。若按[30日分配记录](https://chartexchange.com/symbol/nyse-bci/historical/)加回5.201，改用36.42与17.35＋5.201，得2.003%，对应约255bp。每百亿美元完全复制约增2.55亿美元白银敞口，规模不明，基金收益也偏离期货。[指数规则](https://assets.bbhub.io/professional/sites/27/BCOM-Methodology-JAN-2025.pdf#page=26)对应1月7日算新乘数，预计8至14日调仓，三月期货买需未必传到[实物信托](https://www.ishares.com/us/products/239855/ishares-silver-trust-fund)。[CFTC至28日](https://www.cftc.gov/dea/futures/deacmxsf.htm)非商业净多11237手、少600手，沪银也弱，先防下跌延续。

|一股现款，美元|规则及测算|
|---|---|
|[30日常规收盘](https://chartexchange.com/symbol/nyse-slv/historical/)36.42，[盘后页](https://stockanalysis.com/etf/slv/)已刷新，未能固定同刻记录，只对36.44作敏感度|【S3｜触发美东31日至1月7日常规盘首次卖一35.24至35.30且调权增配仍有效；撤销先到34.48或38.30、增配取消、首次未成或美东7日15:55到时】|
|执行|截点起逐笔查成交和指数公告，先查撤销。按11月25日开盘35.24上浮最多六分，首次入区验足量，缺记录撤销。调权有效指未更改且按上述更新法仍须增配|
|退出|至11月25日低34.48止损、12月24日收38.30兑现，增配撤回先退，最迟美东1月14日15:55（北京15日04:55）退|
|净损益|按费用与点差0.07、资金年化4.5%至多约0.07，合计0.14。36.42到目标/失效赚1.74或亏2.08，净比0.84、门槛54.45%。36.44则赚1.72或亏2.10。35.24为2.92对0.90，3.24、23.6%，不动均亏0.14|

若相对权重不变，SLV跌至35.24仍与增配相容。从36.42回落3.24%，相当于近两日累计跌幅，底部未必守住。若首日即在37.08退出，按0.07交易费及4.5%一天资金约0.00449，净赚0.586，对跌至34.48亏2.014，净比0.291。与AVAH净比0.818相等的首日买价约35.836，仍高于实际考察区间。若按完整持有期0.14费用，回37.08净赚0.52，先跳至32.80则亏3.76。若美元走强且期货与现货脱节，最终只回36.42，则条件净赚1.04、现价亏0.14，成本加倍后条件价只赚0.90对亏1.04。资金全部占用，最大损失为本金加费用。比较相同持有期内现金的零交易损益，先等更低价格，并不同时押注两个指数再平衡。

## 6. 黄金专题

**短线最像美元和实际利率压制，央行与实物需求让我也不愿追空。** 二月金一周跌2.35%，十年实际利率升约4bp，美元升约0.59%，股票走弱和航道风险都没能扭转方向。[纽约现货14:05](https://in.marketscreener.com/news/gold-nears-one-month-low-as-dollar-firms-ahead-of-fed-minutes-ce7959d8d18ef22c)3528.97美元/盎司。[黄金结算](https://www.cmegroup.com/market-data/files/Daily-Settlement-Time-Ranges.pdf)北京02:30已结束，03:00纪要不能解释此前跌幅。若实际利率回落而金仍破[当日现货低位](https://in.marketscreener.com/news/gold-nears-one-month-low-as-dollar-firms-ahead-of-fed-minutes-ce7959d8d18ef22c)3513.48，优先查配置撤退。若实际利率仍升、金却收复3564.20，再找独立避险需求。

[外管局12月7日](https://www.safe.gov.cn/en/file/file/20261207/98745280e8cf40f4a831a96e7230f13b.pdf?n=pdf#page=1)报11月储备由7830万增至7894万盎司，多19.91吨。[世界黄金协会12月3日](https://www.gold.org/goldhub/gold-focus/2026/12/central-bank-gold-buying-marches-october)报10月央行净购约40吨，跨月不合并。[中国11月上金所出库](https://www.gold.org/goldhub/gold-focus/2026/12/china-gold-market-update-strong-wholesale-demand-november)144吨，同比增71%，可能有补库。[30日Au99.99](https://www.sge.com.cn/sjzx/quotation_daily_new?end_date=2026-12-30&start_date=2026-12-30)765.53元/克，比沪金二月日收低2.09，收市相差半小时。[11月全球黄金ETF](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)减21吨至4254吨，[至12月18日当周](https://www.gold.org/download/file/21490/WMM_21_Dec_2026_Twice_the_fun.pdf#page=16)却增4.2吨至4268.4吨。月底[IAU单点](https://www.ishares.com/us/products/239561/ishares-gold-trust-fund)不能延伸为净申购。[CFTC 28日管理基金](https://www.cftc.gov/dea/futures/other_lf.htm)多127759减空23286＝净多104473手，占370175手的28.22%，周减1178手，多空都减。官方需求慢，交易仓位仍有释放空间。

[30日沪金二月期权](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/options_SHFE_AU/part-001.json)16条中13条成交，1月25日到期，768两侧IV均值23.53%，高于[20日结算实现波动](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/market_state_latest.json)13.85%。800购与736沽Delta为0.2645和−0.2494，IV 23.61%减24.68%为−1.07个百分点。保护偏贵，夜盘已移出原平值，短期数据不能估远月。

**三至六个月工具只按共同报价日比较。** [CME 29日金期货](https://www.cmegroup.com/daily_bulletin/current/Section62_Metals_Futures_Products.pdf)二、四、六月结算3564.20、3593.40、3624.90，前后差60.70含持有成本。[六月黄金期权](https://www.cmegroup.com/daily_bulletin/current/Section64_Metals_Option_Products.pdf)OG买3700C一张182.60、卖4000C一张89.50，每张100盎司，付9310美元，5月25日到期。初始方向约19盎司，比较[六月微金MGCM27两手](https://www.cmegroup.com/content/dam/cmegroup/rulebook/COMEX/1a/120.pdf)20盎司。[六月美国长债期货](https://www.cmegroup.com/daily_bulletin/current/Section09_Interest_Rate_Futures.pdf)105点，[同月OZB](https://www.cmegroup.com/daily_bulletin/current/Section42_10YrNote_5yrNote_2yrNote_30YrBond_Options.pdf)112C和98P各结54/64、48/64点，每点千美元，各加一张分别共付10153.75和10060，5月21日到期。两只债券期权均零成交，未按久期配平。

按[黄金](https://www.cmegroup.com/content/dam/cmegroup/rulebook/COMEX/1a/115.pdf)、[长债](https://www.cmegroup.com/content/dam/cmegroup/rulebook/CBOT/II/18A.pdf)美式合约用1600与1601步期货二叉树均值，年率4.125%，分别剩147、143天，金两腿隐波23.82%、24.04%，债11.87%、12.13%。到1月6日过8天重估，金价差往返100美元，债另72.5，权利金融资同利率。两手微金占用按名义10%计息、摩擦24。表为净美元，债波不变，缺30日全套可比报价，不能按旧价成交。

|金变 / 债变点 / 金IV变百分点|金价差|加债购|加债沽|多两手微金|
|---|---:|---:|---:|---:|
|+3% / +3 / −5|1572|2195|1077|2144|
|0 / 0 / −5|−1080|−1214|−1209|−31|
|−3% / −3 / +5|−1377|−1945|−854|−2205|
|+3% / −3 / +5|2194|1627|2718|2144|

金涨1%而隐波降5点，价差仍亏220，平价平波亏189。到期未计费则3793.10保本，最多赚20690、亏9310，提前指派会留下单腿。实际利率回落利好两项看涨，政策信用受损时长债看跌更有效。信用保险只是比喻，微金有追加保证金风险。

反手空[二月微金MGCG27](https://cmegroupclientsite.atlassian.net/wiki/spaces/EPICSANDBOX/pages/457088147/Gold)按30日派生结算3533.60，每手10盎司，至1日05:30费用与资金假设12美元。再跌30.60净赚294，平价亏12，反弹至3564.20亏318，跳涨5%亏1779，追到3518.30后同目标只赚141。3550.10附近若美元与实际利率仍压制，可重估459对153的对照。没有证据证明当前能覆盖约52%的两态门槛，保留现金。

## 7. AI专题

**营收兑现比现金兑现容易。** 12月30日[费城半导体指数](https://indexes.nasdaqomx.com/Index/Overview/SOX)9491.35点，按[前收9634.80](https://www.marketscreener.com/quote/index/PHLX-SEMICONDUCTOR-5333609/quotes/)日跌1.49%，周跌3.46%。[英伟达NVDA](https://stockanalysis.com/stocks/nvda/history/)收136.67美元，日跌2.46%、周跌2.94%，[网络设备Arista](https://stockanalysis.com/stocks/anet/history/)和[微软](https://stockanalysis.com/stocks/msft/history/)却周涨0.61%、0.43%。市场在区分现金回报，目前还推不出算力订单全面转弱。

下表为最近单季同比，单位十亿美元，GAAP合并，超威为持续经营。自由现金按经营现金减购建付现，英伟达含无形资产，未扣融资租赁本金。

|原件及发布日、季末|营收|营业利润|净利|经营现金|资本开支|自由现金|
|---|---:|---:|---:|---:|---:|---:|
|[英伟达11月17日，10/25](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx)|57.006→115.844|36.010→77.520|31.910→65.287|23.750→48.253|1.637→4.422|22.113→43.831|
|[超威AMD 11月3日，9/26](https://ir.amd.com/news-events/press-releases/detail/1303/amd-reports-third-quarter-2026-financial-results)|9.246→13.377|1.270→2.832|1.172→2.428|1.788→1.202|0.258→0.648|1.530→0.554|
|[微软MSFT 10月28日，9/30](https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast)|77.673→92.279|37.961→45.915|27.747→36.629|45.057→58.000|19.394→39.367|25.663→18.633|
|[甲骨文ORCL 12月14日，11/30](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/)|16.058→22.089|4.731→7.430|6.135→4.958|2.066→6.407|12.033→30.825|−9.967→−24.418|

按上年毛利率乘增收，再加毛利率变化贡献和期间费用贡献，依表顺序营业利润增量分别为43.194＋1.633−3.317、2.136＋0.294−0.868、10.085−1.156−0.975、4.013−1.728＋0.414。结构、单位成本与售价仍合在第二项。净利到经营现金增量分别另加非现金等调整1.463、0.807、1.728、5.254，再计营运资产负债−10.337、−2.649、+2.333、+0.264，末位舍入。

- [英伟达12月9日10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)数据中心增收56.395，其中超大云24.996，其他31.399。毛利率从73.41%升至74.82%。应收、库存与预付同比额外占用12.469、3.325、1.277，应付等释放6.734。[财务负责人说明](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm)回款天数从60到64，涉及发货和延长账期。供应产能承诺390、云协议32及最高105附条件担保都不宜一次性扣现。内控重大缺陷仍是折价理由，追加程序未发现报表错报。
- [超威](https://www.sec.gov/Archives/edgar/data/2488/000000248826000191/amd-20260926.htm)数据中心多4.205，客户端游戏少0.326，嵌入式多0.252。应收、存货、预付多占0.843、2.359、1.188，应付多释放1.862。单季备货可解释现金下降，九个月自由现金仍从3.437到4.678。[30日收473.05](https://stockanalysis.com/stocks/amd/history/)对[2026年调整EPS预测8.09](https://stockanalysis.com/stocks/amd/forecast/)约58.5倍，容错小。
- [微软](https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast)Azure多10.781、365云多4.084，其他少0.259，收入汇兑影响约−0.309。OpenAI投资净利贡献由−3.086转+0.207，剔除后净利增约18.1%。[现金投入](https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm)增19.973，超过经营现金增量12.943。按[年度预测](https://stockanalysis.com/stocks/msft/forecast/)自由现金33.68，未来三季合计只需15.047，投入放缓反而可能超预期。
- [甲骨文](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/)云增收6.351，其他少0.320。上年出售股权约2.7税前收益，本季利息多0.474。按[半年](https://www.sec.gov/Archives/edgar/data/1341439/000119312526497485/orcl-20261130.htm)减[一季度](https://investor.oracle.com/investor-news/news-details/2026/Oracle-Announces-Q1-Results-Driven-by-Triple-Digit-Growth-in-Cloud-Infrastructure-Revenues/default.aspx)，经营现金29.510−23.103，购建59.324−28.499。预收0.504已进经营现金。[全年自由现金预测](https://stockanalysis.com/stocks/orcl/forecast/)−34.48隐含下半年−4.666，接近公司约−5的估计，空头需要融资或预付安排进一步恶化。

**反推英伟达。** [下一季指引](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx)收入130±3%、毛利率71%至72%、费用11。14周对13周，中点营业利润81.95，每周反降1.84%。保持周均需收入132.14或在130收入上做到72.68%。[12月21日市场预测](https://stockanalysis.com/stocks/nvda/forecast/)全年收入423.37、自由现金179.44，扣九个月293.681和113.819，末季需129.689和65.621。若购建仍为4.422，经营现金要70.043。按本季转化率41.65%仅约54，差约12天销售额，税款时点与预收可填一部分。

按[上年末季](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Fourth-Quarter-and-Fiscal-2026/)滚动四季自由现金148.725，约240亿股对应现金收益率4.53%，全年预测兑现才有5.47%。[财年调整EPS 9.65](https://stockanalysis.com/stocks/nvda/forecast/)对应14.16倍，低倍数不能替代回款证据。下次若每周利润持平、回款天数再降，低估值才更可信。

**谁能在芯片替代中受益？** [博通12月9日](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-fourth-quarter-and-fiscal-year-2026)AI半导体收入22.3，下季指向26，自由现金14.289−0.945＝13.344。[财年报告](https://investors.broadcom.com/static-files/eb060c5e-fb54-4e4f-b7eb-635123acbd29)新机架残值担保最高43，仍承担下游风险。若定制芯片分走通用GPU订单，代工、网络与供电仍可增收。若云厂一起缩预算，则共同受损。

- [台积电三季度](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/f83780000ddc0c3b48e57a87eab6814c4ab35058/3Q26%20ManagementReport.pdf)十二英寸等效出货408.5万到447.6万片，美元兑新台币均价29.91到31.98。收入增加约504.32十亿新台币，依次按量、汇率拆出94.75、75.07，余334.50含产品结构。[九个月](https://investor.tsmc.com/sites/ir/financial-report/2026/TSMC%202026Q3%20Consolidated%20Financial%20Statements_E_0_0.pdf)减[半年](https://investor.tsmc.com/sites/ir/financial-report/2026/TSMC%202026Q2%20Consolidated%20Financial%20Statements_E_0.pdf)经营现金919.775，自由现金476.569。按[四季指引](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/526b65af7305df2dde6b9ece6812b1fdf1e49f9b/3Q26%20EarningsRelease.pdf)中点533亿美元、汇率31.8，扣[十月](https://pr.tsmc.com/english/news/3349)586.89及[十一月](https://pr.tsmc.com/english/news/3361)561.91，十二月需546.14十亿新台币。
- [应用材料11月12日](https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-announces-fourth-quarter-and-fiscal-year-2026)单季收入10.409，增53%，自由现金2.616只增约28%。[Arista 11月3日](https://investors.arista.com/Communications/Press-Releases-and-Events/Press-Release-Detail/2026/Arista-Networks-Inc--Reports-Third-Quarter-2026-Financial-Results/default.aspx)收入3.658、营业利润率44.9%，扣[半年](https://investors.arista.com/Communications/Press-Releases-and-Events/Press-Release-Detail/2026/Arista-Networks-Inc--Reports-Second-Quarter-2026-Financial-Results/default.aspx)后单季自由现金1.100，低于去年1.238。[Vertiv 10月28日](https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/)有机订单翻倍以上，经营现金0.794，购建0.139。交付和收款决定电力瓶颈能否转成利润。
- [Salesforce 12月2日](https://investor.salesforce.com/news/news-details/2026/Salesforce-Delivers-Record-Third-Quarter-Fiscal-2027-Results/)收入11.630，扣收购贡献0.470后机械同比增约8.8%，经营现金1.634，资本开支0.168。单季自由现金降33%，九个月近持平，应用层要看续约。

[12月29日SMH](https://www.vaneck.com/us/en/investments/semiconductor-etf-smh/holdings/)和[SOXX](https://www.ishares.com/us/products/239705/ishares-semiconductor-etf/latest-holdings.csv)共有23只股票，逐个取低权重合计71.66%。等额多前空后仍多英伟达7.93、台积电5.84、四家设备商5.11个百分点，空超威3.45、美光3.41点，不能隔离现金回报。直接持股更纯，期权代价也高。

[1月15日英伟达135购](https://www.optionistics.com/quotes/option-prices?optsym=NVDA++270115C00135000)卖6.85、[145购](https://www.optionistics.com/quotes/option-prices?optsym=NVDA++270115C00145000)买2.67，30日日终非同步。买低卖高各一张按[每张100股](https://www.theocc.com/clearance-and-settlement/clearing/equity-options-product-specifications)净付418美元，隐波51.39%、49.89%。假设31日常规盘仍有此价，6日美东15:55余9天，无中间股息，用欧式近似、[利率4.21%](https://markets.newyorkfed.org/api/rates/secured/sofr/last/5.json)，每腿单次0.65、退出滑点4美元。股价跌5%、不变、涨5%，平波净约−243、−38、+195美元，双腿降10点为−290、−59、+224，升10点为−206、−24、+173。若只到138且降波仍亏4，同本金约三股现货扣费息后赚3.57。到期另算，未计摩擦保本139.18、最多赚582或亏418，须管理提前指派。现金兑现不足以支持现在买这段波动。

## 8. 中国股指与公司专题

**大盘相对强有现货依据，追空小盘却要承受贴水回补，个股涨得快也没解决现金兑现。** [权益仓30日16:06—16:09取得](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/radar_screen.json)有效5577家，1365涨、4131跌、81平，中位数−1.79%，上涨股占1.258万亿元成交的41.01%。按真实成分，沪深300和中证1000各有204/300、346/1000上涨。按总市值，前300上涨210家，和沪深300只重合257家，尾部一千有效995只、涨78只，与中证1000无重合。改用801—1800名则涨359家，仍弱于大组。

数据仓全量筛选，本轮核对原始行值。[筛选及同版历史清单](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/radar_stock_candidates.json)已计算，广度匹配。按代码复算[1](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/01.csv)、[2](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/02.csv)、[3](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/03.csv)、[4](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/04.csv)、[5](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/05.csv)、[6](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/06.csv)、[7](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/07.csv)、[8](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/08.csv)八份明细，行情字段最晚16:07:35取得，698×7＋699＝5585个不同代码，剔除停牌8家，交易且有收益、成交的5577家全部有市值，行业缺365家。行业和市值五分位双可比5212家，五日收益及成交倍数各5565家。历史齐、双可比且当日成交至少1亿元的2315家中，同时偏离两组当日等权中位数至少5个百分点，上侧112家、下侧130家。五日用24—30日复合收益，量比用23—29日均额。 [分区清单](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/manifest.json)有成分标志，但不能解码调样前后Parquet，未能按旧名单、留样和新名单固定同日复算上涨率与上涨成交占比。用市值前两大组行业内分别不少于10家检验，21个申万一级行业中，大组当日收益中位数领先18个，上涨成交占比领先17个，改看五日赢家的当日成交只剩15个。银行40/42涨、机械66/542涨，行业结构有帮助，不能解释行业内差异。

在上述八份明细中固定30日市值分组和成交金额，以（1＋五日收益）÷（1＋30日收益）−1还原前四日，五日与单日之差在±0.000000005个百分点内按平盘处理。[中国电建601669，06表309行](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/06.csv#L309)五日收益2.63736264%，30日涨2.63736263736%，反推四日仅高约2.57×10⁻⁹个百分点，落在五日字段末位舍入误差内。[英为财情12月23日与29日收盘](https://cn.investing.com/equities/cn-power-const-historical-data)均为4.55元，归平后建筑装饰最大组赢家成交占比从57.48%降至48.07%，低于次大组48.84%。最大组比次大组，前四日收益中位数领先16/21，以30日成交权重计的赢家成交占比领先8/21，双领先也是8/21。五日和当日双领先分别15/21与17/21。改为市值前300名对第801—1800名，同样要求行业内两组各至少10家，同时领先的行业当日11/12、五日10/12、前四日7/12。只有原五分位比较在剔除末日后降到半数以下。样本与行业组成都会影响判断。取[10月16日至12月30日现货收盘序列](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_history.json)，沪深300单日领先中证1000至少1.5个百分点后，有完整后五个交易日的11次中仅5次继续领先，五日复合收益之差中位为−1.49个百分点。窗口重叠，未来一至五日仅弱偏大盘。31日收盘按最大组对次大组检验，若收益领先不过半则撤回，若单看收益过半但双领先不过半则降至中性，双领先过半只保留弱倾向。

[30日权益摘要](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/radar_screen.json)中，七个指数各5只ETF，30日份额及净值虽各有35个字段值，但源日确认0/35，披露递延。29日的 `previous_session.sample.usable` 也是0。[同版29日分区清单](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/manifest.json)的 `estimated_net_creation_cny` 却在逐只表有值35/35、指数汇总有值7/7。摘要衡量确认后可用范围，清单只计估算字段有值的行数。无法逐只复核确认标记、份额折算与异常事件，不能据此算净申赎、最大单只绝对额占比和剔除后净额，更不能认作零申赎或移作30日证据。逐股融资沪深北可用0/1682、0/1860、0/357，独立市场余额也缺。29日同样本3899家融资余额少10.34亿元，不能前移。[国资委29日18:29](https://www.news.cn/fortune/20261229/beafd3fe84cf4267b09b79a26c82242e/c.html)调整激励安排。12月30日，[中国诚通](https://www.cctgroup.com.cn/cctgroup/2026-12/30/article_2026123018325929300.html)披露累计使用回购增持再贷款资金增持上市公司股票超600亿元，[中国国新](https://www.crhc.cn/rmzx/tzggs/2026/12/1241411b4a204f3292b50ef79c0ce629.htm)披露自2025年4月以来旗下相关主体用再贷款及自有资金累计增持近700亿元。两者都提到后续支持科技类央企。若长期资金偏向这些公司，行业内也会出现规模分化，但累计数没有给出30日新增金额、所买成分或特定指数净流入，无法据此认定当天买方身份。人民币与长债走强、回购分层日缩周扩，全面退出与持续承接都缺资金实证。

### 合约对风格判断的检验

[中金所合约逐月行情](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/latest.json)按2027年1、2、3、6月排列，收盘和跨期用点，持仓用手。两仓16个收盘、持仓、增减与基差相符，同源只计一次。成交和结算以商品仓逐约表为准，权益原分区不能解码，未声称双核。

|期指|收盘|各月日增仓|总持仓（日变）|三月减一月|
|---|---|---|---:|---:|
|IH|2791.8/2776.6/2768.2/2724|3821/654/8283/1268|107381（+14026）|-23.6|
|IF|3944.4/3920.4/3905/3825.2|2312/1714/7651/2189|311424（+13866）|-39.4|
|IC|6291.6/6244/6195/6028.8|3712/72/5630/2248|289032（+11662）|-96.6|
|IM|5869.2/5821.4/5781.8/5620.6|7303/247/16913/2001|533370（+26464）|-87.4|

16个月份都增仓，简单的近月减、远月增无法解释。12月30日17:15[中金所排名转载](https://www.kanpanba.com/futures/2026-12-30)覆盖13份合约各两张前20榜，共520行。按同时入两榜的席位计算，未平仓买增减去卖增减，[IF一月](https://webnewslt1.pobo.net.cn/DATA/STOCK/6859376.HTML)为−11，[IM一月](https://webnewslt1.pobo.net.cn/DATA/STOCK/6859385.HTML)为+1055，[三月](https://webnewslt1.pobo.net.cn/DATA/STOCK/6859386.HTML)与[六月](https://webnewslt1.pobo.net.cn/DATA/STOCK/6859387.HTML)合计−524。[IM近月](https://webnewslt1.pobo.net.cn/DATA/STOCK/6859385.HTML)14个共同席位买仓增5782、卖仓增4727，仅两席卖仓下降共447，不支持普遍回补。与[29日](https://www.kanpanba.com/futures/2026-12-29)比，IF前20净额少86手，剔除[二月新增净额−546手](https://webnewslt1.pobo.net.cn/DATA/STOCK/6859377.HTML)后共同月份却多460手。均不足以识别最终客户的现货方向。

以下依次对29日、25日、23日、2日。现货和一月期指为收盘收益%，成交和持仓为一月手数及变化，跨期为三月减一月的变动点。[历史记录](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_history.json)与[12月2日三月补充行情](https://reportify.cn/reports/1325820034072842240)，二月21日新挂，不拼20日。

|一月合约|现货|期指|成交及变化|持仓及变化|基差变动|跨期变动|
|---|---|---|---|---|---|---|
|IH2701|1.40/1.57/1.10/−1.55|1.52/1.82/1.39/−0.22|15586，6806/4549/4828/12221|25201，3821/2994/3384/19998|3.33/6.52/8.05/37.82|8.4/12/14.4/22.4|
|IF2701|0.98/1.22/0.54/−3.08|1.12/1.53/0.85/−1.99|33829，11101/9495/7850/27035|65361，2312/892/884/51910|5.09/11.72/12.13/45.37|5.4/8.6/16.2/12|
|IC2701|−0.07/−0.10/−1.02/−3.98|−0.02/0.06/−0.69/−2.49|36624，6511/6275/4163/30364|65564，3712/2590/2133/54942|3.22/10.19/21.32/101.05|4/9.6/12.6/17.4|
|IM2701|−0.92/−0.86/−1.92/−6.40|−0.83/−0.60/−1.43/−4.96|73825，12405/12604/9320/58606|121900，7303/6356/4645/100416|5.34/15.49/29.75/96.10|5.2/10.2/16.8/17|

[权益Wind平值](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/radar_screen.json)取最靠现货的有效配对，12月30日16:09取得，1月15日到期的上证50期权HO2800、沪深300期权IO3950、中证1000期权MO5900年化IV为9.99%、14.02%、29.78%。同执行价MO认购和认沽各比29日高0.70个百分点，29日部分收盘30日16:06补取，仅作当下比较。中证500期货IC没有对应的这三种期权。

[商品仓模型](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_latest.json)与[历史](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_history.json)均按 separate_prices_v3，以收盘和结算分别反推远期。1月三者收盘IV为10.163%、14.275%、30.323%，结算10.170%、14.275%、30.323%。[逐腿观察](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/latest.json)中收盘认购Delta仅0.179、0.1992的HO和IO都不够0.20，结算亦然，不报标准偏斜。MO两翼+0.202/−0.241，收、结均合格，认购减认沽−3.575个百分点，两翼均值减平值+1.630。Wind翼Delta未复核，不拼序列。

最能改变解释的是换腿。[29日](https://webnewslt1.pobo.net.cn/Data/STOCK/6858236.HTML)至[30日](https://webnewslt1.pobo.net.cn/Data/STOCK/6859400.HTML)，滚动收盘偏斜从−3.140变−3.575，但认沽从5700换成5600。按各日模型远期和固定利率1.5%，固定C6200/P5600的29日Delta为+0.233/−0.217，也合格。认购IV由28.964%到30.165%，认沽由33.718%到33.741%，固定偏斜反而回升1.179个百分点。把滚动变化解释成保护性买盘加速，证据不足。

二、三月收盘IV分别为HO 10.944/12.408、IO 14.442/16.170、MO 27.499/28.286%，小盘近月相对贵。[HO](https://webnewslt1.pobo.net.cn/Data/STOCK/6859398.HTML)、[IO](https://webnewslt1.pobo.net.cn/Data/STOCK/6859399.HTML)、[MO](https://webnewslt1.pobo.net.cn/Data/STOCK/6859400.HTML)一月全链分别32、46、54条，成交29、45、53条。最大持仓行权价2800、4000、6500，占19.94%、18.32%、10.12%。MO全链持仓增5084手，但14条模型样本只10条相同，样本减452手。固定6200购增1501、5600沽减439。样本无符号Gamma峰在6200，不能推交易商净头寸。[盘口](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/books/latest.json)时间验证不足。MO5900购成交在Wind和公开日表为30256与30327，取后者，收盘同价。

**不列入榜的两种表达。** 多一手IF2701、空一手IM2701，每点[300](https://chinaexchangecirculars.com/zh/parameters/cffex/if/)、[200](https://chinaexchangecirculars.com/zh/parameters/cffex/im/)元。令E＝3IF−2IM，现货同权得C。E由−134到94.8，当日变动占五日84.7%，C收92.7835。按开仓万分之0.23、平今2.3加每腿各一跳和余量，合计900元。若31日14:55到158.8（再走约半个常见现货日幅）净赚5500，回到−90附近净亏19380。即使等E＝20且偏离现货不超过5，C也须吐掉至少67.78，回昨收只赚6580对亏11900。现货优势可能已退。三月组合E＝151.4，入场更贵。若300涨0.1%、1000不动，IM贴水收窄10点、IF基差不变，方向正确仍亏约1715元。

若只看上证50反弹，[HO2701-C-2800](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/latest.json)收18.8点，一手1880元。按Black-76、远期2789.16、该腿IV10.214%、年率1.5%、资金与交易成本预算80元，1月5日余10天，远期+1%/平/−1%、波动不变，净约+906/−568/−1419元。波动降2点为+564/−925/−1660，升2点为+1258/−207/−1142。到期按100倍内在价值减1960，限损却抓不到大盘少跌。故连回调也不试。

### 两家同样涨过28%的公司

[启明星辰002439，02表250行](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/02.csv#L250)收21.30元，涨10.02%，相对计算机−2.20%及最高市值组+0.16%分别多12.22、9.86个百分点，五日涨41.25%。[峨眉山A 000888，01表335行](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/01.csv#L335)收21.53元，跌7.91%，相对社会服务−1.97%和第四组−1.34%分别少5.94、6.58个百分点，五日仍涨18.23%。前四天分别涨28.38%、28.39%，第五天走势分开。 改用行业与市值组交集并剔除自身，其余55、11家当日中位数为+0.064%、−0.699%，异常仍在。只对这两家公司查公告。

[启明星辰异常波动记录](https://cfi.cn/p20261229001915.html)29日20:02已见，[043号公告](https://epaper.stcn.com/att/202612/30/ZQ30B122-XM-ZN_eBook.pdf#page=1)提示AI安全收入占比小。30日收盘后[18:57记录](https://cfi.net.cn/p20261230002494.html)与[31日落款的044号公告](https://file.finance.sina.com.cn/211.154.219.97:9494/MRGG/CNSESZ_STOCK/2026/2026-12/2026-12-31/9178ACBFF9-095318F9153AFA64ABBA7B3A29E70A87.PDF)显示中移资本2.8311亿股于1月5日解禁，占总股本23.37%，未证实减持。峨眉山A[29日22:51已有记录](https://www.cfi.net.cn/p20261229004549.html)，[45号公告](https://file.finance.sina.com.cn/211.154.219.97:9494/MRGG/CNSESZ_STOCK/2026/2026-12/2026-12-30/9178ACBFF9-F6500156E5FBA6E8128DE31056033425.PDF)称12月至公告时滑雪收入5.84万元。[乐山机场首航](https://www.leshan.gov.cn/lsswszf/bmdt/92337840/881764480417925.html)有利引流，但[金顶限票](https://static.cninfo.com.cn/finalpage/2026-05-27/1225330077.PDF#page=1)日8000张，未核到全面解除。

据两家10月30日三季报第2—11页，人民币万元，2026年1—9月对上年同期。下表为合并口径，利润取归母，购建含无形资产。

|公司|收入 / 同比|毛利率及变动|归母变化 / 当期扣非|经营现金变化|购建 / 余现金|
|---|---|---|---|---|---|
|[启明星辰](https://disc.static.szse.cn/disc/disk03/finalpage/2026-10-30/91afd902-0982-441f-b7a8-cc08e712dc70.PDF#page=4)|173670 / +12.21%|55.96%，−5.82点|−21576→3840 / 5702|−14718→17457|16031 / 1426|
|[峨眉山A](https://static.cninfo.com.cn/finalpage/2026-10-30/1225640356.PDF#page=3)|66628 / −9.09%|50.25%，−2.72点|23422→21316 / 21409|33071→22133|4768 / 17364|

前者归母增25416，毛利、销售管理研发三费节省、财务费、其他收益、投资与公允价值、减值、少数股东及其余税项等贡献约+1571、+33984、−991、+2207、−9060、−390、−330、−1574。研发少约1.98亿元，开发支出余额却多1.15亿。[半年报](https://disc.static.szse.cn/disc/disk03/finalpage/2026-08-22/3d542e61-be92-4dd5-a1a6-5ee2c0098de5.PDF#page=10)安全服务增28.02%，毛利率少4.05点，存储成本和资本化节奏都影响利润。第三季收入增20.95%，毛利只增54万元，单季扣非亏326万元。累计非经常净损1862万。经营现金同比多32175，销售收现反少10781，采购和职工少付10358、24518，剩余约8080来自税费和其他收付。

后者归母少2106，同序−5340、−336、+3241、+1446、+202、+1219、−1853、−685。债务重组收益1657，少数股东因素抵销后非经常净额约−93，不能全扣。[半年报](https://static.cninfo.com.cn/finalpage/2026-08-28/1225516793.PDF#page=12)索道占收入39.05%，毛利率81.29%，酒店仅3.17%，游客转化比客流本身重要。经营现金少10938，销售少收10302，采购及职工少付1698，其余税费及其他收付净拖累2334。第三季单季收入降18.99%，经营现金由17481到11149。

两家经营现金减合并净利约13617和772。应收票账、预付、存货、合同资产、应付与合同负债按期初末差额约解释7906及−5385，余5711、6157含非现损益、薪酬税项等，缺间接法明细。未分清销量、售价、汇兑和套保贡献，不据题材预估毛利。

结合[启明星辰2025年报](https://disc.static.szse.cn/download/disc/disk03/finalpage/2026-04-13/2333a9fe-8adb-470e-94bf-a8c1574c7fe4.PDF#page=3)及[现金表](https://disc.static.szse.cn/download/disc/disk03/finalpage/2026-04-13/1899daba-320b-4543-8a12-7fa6e6fa32d1.PDF#page=69)、[峨眉山年报](https://disc.static.szse.cn/download/disc/disk03/finalpage/2026-04-28/ce1fd252-9bb5-42f6-aa8b-6778430772c2.PDF#page=3)及[现金表](https://disc.static.szse.cn/disc/disk03/finalpage/2026-04-28/44d23efa-526a-49fd-9647-d93b716d8495.PDF#page=18)，滚动归母分别−3.18、1.99亿元，经营现金减购建4.06、1.74亿，约为市值1.57%、1.54%。前者市值258亿按公告行业滚动52.81倍需年赚4.89亿，[关联销售上限](https://epaper.stcn.com/att/202611/20/ZQ20B030-QX-ZN_eBook.pdf#page=1)19.50亿未上调。后者按行业静态28.92倍需3.92亿，2025年仅2.20亿。口径各自独立，均为估值敏感性。看前者回款能否追上收入，后者看限票放松后索道兑现。[信息安全ETF 562920](https://cn.investing.com/etfs/562920-historical-data)收0.907，[旅游ETF 159766](https://cn.investing.com/etfs/159766-historical-data)收0.521元，[各自](https://dataclouds.cninfo.com.cn/sjother2/fund/2026/20261026/56d22cfe69dd7a006e5502a1659166c6.pdf#page=2)[三季报](https://www.fullgoal.com.cn/wbs-file/fund_report/20261027/CN_50100000_159766_FB030030_20260010.pdf)前十均未含相应公司。直接股票最纯，也要独自承担解禁与容量风险，期指仅表达风格，当前均不新开仓。

## 9. 未来24小时／7天风险与下一窗口地图

**今天先有国内日盘，后有美国正常交易，跨年两地风险不能同步退出。** 下表用北京时间，观察止于1月7日07:44。未列市场一致预期的用前值或本期检验线。

|时间|事件及行动含义|
|---|---|
|31日07:44至09:00、10:00后|截点为纽约30日18:44。[纳斯达克](https://www.nasdaq.com/23-5-trading?mod=article_inline)及[Arca](https://www.nyse.com/trade/equities/extended-hours-trading?trk=public_post_comment-text)盘后还剩76分钟，21时美东重开隔夜段。核实证券与通道资格，只验撤销，不抢第一股|
|09:00起|[上期所](https://www.shfe.com.cn/publicnotice/notice/202612/t20261228_834672.html)、[郑商所](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50588)、[大商所](https://chinaexchangecirculars.com/zh/notices/dce-7f977cedf3d4aa130b3c/)主要商品09:00—10:15、10:30—11:30、13:30—15:00，今晚无夜盘，4日恢复。【K1】仅观察至14:30，【M1】仅观察至15:00，两者本期不开仓|
|09:30及午间|[国家统计局2026日程](https://www.stats.gov.cn/sj/fbrc/ljxxfb/202512/t20251224_1962137.html)把12月制造业PMI安排在31日09:30。[11月30日发布值](https://www.stats.gov.cn/sj/zxfbhjd/202611/t20261130_1965955.html)中，大型49.6、小型47.8、新订单49.4。调查口径按企业规模划分，与上市公司市值分组不一致。 小型改善且订单过50，削弱防御逻辑。[香港半日市](https://www.hkex.com.hk/-/media/HKEX-Market/Services/Circulars-and-Notices/Participant-and-Members-Circulars/HKSCC/2026/ce_HKSCC_CLR_047_2026.pdf#page=3)约[12:08—10随机收市](https://www.hkex.com.hk/services/trading-hours-and-severe-weather-arrangements/trading-hours/securities-market?sc_lang=en)。[日本](https://www.jpx.co.jp/english/corporate/about-jpx/calendar/)和[韩国](https://kind.krx.co.kr/external/2026/12/17/000119/20261216003059/99303.htm)休市|
|21:00、22:00及21:30|[纽约联储](https://www.newyorkfed.org/research/calendars/i-dec26.html)依次更新SOFR与有效利率。中间公布[美国初请](https://www.dol.gov/ui/data.pdf)，前值18.1万。融资升水再扩、就业转弱且信用恶化，会增加小盘承压风险|
|22:30至1日05:00|纽约31日09:30—16:00[美股正常盘](https://www.nyse.com/trade/hours-calendars)，元旦当地[休市](https://www.nasdaq.com/market-activity/stock-market-holiday-schedule)。按第5章首半小时只观察【V1】，正常盘另验【Y1】，23时[四周900亿](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2026/A_20261229_3.pdf)及[八周950亿美元](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2026/A_20261229_1.pdf)票据竞争投标截止，需求不振看美元。23:30查[天然气库存](https://ir.eia.gov/ngs/schedule.html?src=email)，异常去库上调能源尾部|
|1日02:00、03:00|[CME多数利率品种提前结算](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/new-years-eve-holiday-settlement-times-2027.pdf#page=1)，[SIFMA建议债市早收](https://www.sifma.org/news/press-releases/sifma-fixed-income-market-close-recommendations-in-the-u-s-the-u-k-and-japan-for-new-years-day-holiday-2026)，对冲流动性下降。美股仍开至05时，【Y1】开仓窗口于收盘前五分钟结束|
|美国当地1日|[国会送交文本S.6088](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm)按[报道](https://www.investing.com/news/stock-market-news/explainerheres-whats-in-the-china-chip-curbs-bill-trump-will-let-become-law-5104868)有无签署成法风险。核法律状态与许可安排，[已有管制](https://www.federalregister.gov/documents/full_text/html/2026/11/19/2026-23529.html)和英伟达指引未含中国数据中心计算收入不可重复扣减，重点查海外云利用率|
|4日至5日|[CME时段补证](https://lpfutures.com/christmas-new-year-2026-futures-trading-hours/)主要合约4日07时起恢复，先看油价跳空。4日至5日14:55只观察印尼多批放行与镍铁到港报价，不据此启动钢镍交易。4日22:30美国正常盘恢复，收盘及随后并购进展验证纳入，5日04:30查[CFTC顺延披露](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm)。AVAH在美国5日开盘前调入，仅作观察，不补做此前窗口|
|5日19:45、23:00|[RPM季报](https://www.rpminc.com/media/2nfjbiuk/2q27-rpm-conference-call-release.pdf#page=1)看工业成本。[ISM制造业](https://www.ismworld.org/supply-management-news-and-reports/reports/rob-report-calendar/)与[11月JOLTS](https://www.bls.gov/schedule/2027/home.htm)同发，订单和职位齐强支持已有加息路径，齐弱且利差走阔才支持信用扩散|
|6日美股盘前及21:15、23:30|[Conagra](https://www.conagrabrands.com/news-room/news-conagra-brands-to-release-fiscal-2027-second-quarter-earnings-on-january-6-2027-prn-122975)验证食品成本转嫁，[ADP](https://mediacenter.adp.com/2026-12-02-ADP-National-Employment-Report-Private-Sector-Employment-Increased-by-76,000-Jobs-in-November)看就业广度，[EIA](https://www.eia.gov/petroleum/supply/weekly/schedule.php)核实库存与平衡项。若加工回升、调整回落且去库，撤回油市持续宽松判断|

[中金所12月18日通告，中银国际期货21日转发](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50571)与[上交所12月23日通告](https://www.sse.com.cn/disclosure/announcement/general/c/c_20261223_10841920.shtml)均明确1月1—3日休市，4日复市。按[华泰期货合约表第7页](https://htfc.com/wz_upload/png_upload/20250703/175153382525404e38d.pdf#page=7)，境内股指期货下一连续时段为北京时间12月31日09:30—11:30、13:00—15:00，最小变动0.2点，普通限幅按昨结上下10%测压。 [境内股票竞价](https://www.szse.cn/www/investor/institute/bookshelf/manualseriesbook/P020190322685818724112.pdf#page=21)先于PMI，不使用开盘价兑现其后才有的判断。美东7日的白银乘数计算落在七天观察窗之后，单独按【S3】时钟管理。

## 10. 最终行动四行

A. 继续空仓，接受错过【V1】AVAH回到昨高的一段，IJR在29日未见直接持仓仍不足以确认31日收盘前的买需。  
B. 【V1】仅观察，独立替代【Y1】满足第5章条件才考虑现金买一股日元信托，不加仓。  
C. 31日09:30看中国小企业与订单的变化，检验大盘领先是否仍有需求支撑。  
D. 回避追空小盘、分腿交易钢镍和同时押注两笔指数调整，信用信号、成交时序和提前供货都限制收益。
