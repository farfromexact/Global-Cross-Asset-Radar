# 全球 Radar｜实际利率抬升，什么样的通胀回落值得买债

北京时间截点 **2026-12-22 17:09** · 规则 v26 · [权益仓 d73629571a339ffa89026d5ff4606518b606ef1b](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/radar_manifest.json) · [商品仓 c2e8fc2079d1c41e4d5cea33f4b19664395dfae6](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/radar_manifest.json)。中国行情截至22日收盘。外部原件于22日17:10起分批检索，17:39后复核除息口径，仅纳入截点前可见的事实。

## 1. 结论

**继续空仓。** 美国十年实际利率一周抬升约9基点，通胀降温即使兑现，长端供给压力也可能抵消债券涨幅。未来五个美股交易日基准判断是高利率震荡，确信度中等。只保留对7至10年美国国债ETF的做多复评，不提前下注。【G1｜触发12月23日21:30美国11月核心PCE首报环比≤0.1%，且22:35美股首五分钟IEF收价及22:36首个卖一均在90.73至90.84美元；撤销任一不符、缺记录、拟入场时估计往返总成本每股逾0.14美元或22:37仍未成交】

## 2. 全球仪表盘

**风险偏好修复与融资成本上升同时发生。** 美国十年利率一周上行16个基点，其中约9个来自实际利率，不能把压力全归给油价。信用市场尚无与股市反弹相反的警报，但数据少一个交易日。

下表日／周分别对前一及前五个同市场交易日，利率及利差变动用基点，其余为百分比，另标者除外。美国12月21日对18日／14日，日韩22日对21日／15日。Wind [21日跨资产原表](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/cross_asset/trade_date=2026-12-21/part-9832ce5b2dc6e55b8337.parquet)中美债、油、股、美指及离岸人民币于北京时间22日16:36:12至19取得，归22日A股会话，日韩用[22日原表](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/cross_asset/trade_date=2026-12-22/part-d15201ff975510594294.parquet)16:38:16同日值，按[字段、单位与源日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/radar_screen.json)核对；本节美国利率、汇率和权益等资料自22日17:11起查证，只用17:09前已有观测。

| 美国利率与信用 | 水平 | 日／周 | 日期、来源与含义 |
|---|---:|---:|---|
| 2年／5年 | 4.86%／4.86% | +5／+14，+4／+16 | 21日[财政部约15:30美东取价机制](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202612&type=daily_treasury_yield_curve)，[Funkfolio转录当日全曲线](https://funkfolio.com/rates)，前端已明显高于政策利率 |
| 10年／30年 | 5.02%／5.41% | +4／+16，+4／+17 | 21日[另一份同源期限对照](https://mortgageratestoday.com/yield-curve)，2年及10年与Wind一致，长端并未独跌 |
| 30年减2年／10年减2年 | 55／16基点 | −1／+3，−1／+2 | 21日，短端与长端同向多于曲线重排 |
| 10年实际／盈亏平衡 | 约2.87%／2.15% | +3／+9，+1／+7 | 21日[FRED通胀补偿](https://fred.stlouisfed.org/series/T10YIE)16:02美中更新，实际取5.02减2.15，[实际利率直接序列](https://fred.stlouisfed.org/series/DFII10)只到18日2.84%，14日2.78% |
| 10年零息期限溢价 | 84.74基点 | −2.12／周未取 | [美联储模型经FRED 15日更新](https://fred.stlouisfed.org/series/THREEFYTP10)仅到11日，不能解释21日升幅 |
| 美元投资级／高收益债期权调整利差 | 97／365基点 | −2／−2，−6／−15 | ICE BofA经FRED 21日更新，[投资级](https://fred.stlouisfed.org/data/BAMLC0A0CM)与[高收益](https://fred.stlouisfed.org/data/BAMLH0A0HYM2)均为18日对17日／11日，融资风险补偿回落 |

[美联储H.15的2年](https://fred.stlouisfed.org/series/DGS2)、[5年](https://fred.stlouisfed.org/series/DGS5)、[10年](https://fred.stlouisfed.org/series/DGS10)及[30年](https://fred.stlouisfed.org/series/DGS30)21日发布值仍止于18日，故21日5年、30年沿用财政部转录，非实时成交。10年收益率最近五次日变动为−2、+6、+9、−1、+4基点，样本日标准差4.66基点，衡量已实现波动，不能代替MOVE隐波。

| 汇率、权益及能源 | 水平 | 日／周 | 日期、来源与含义 |
|---|---:|---:|---|
| 美元指数／美元兑离岸人民币 | 106.179／6.7088 | −0.25／+0.24，−0.05／+0.16 | 21日Wind日值，周线美元偏强，单日回吐 |
| 欧元兑美元／美元兑日元 | 1.06745／161.74 | −0.46／−0.87，+0.37／+0.06 | 日本银行东京17时买卖中点，[21日](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261221.pdf)对[18日](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261218.pdf)及[14日](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261214.pdf)，并非纽约收盘 |
| 标普500／纳斯达克100 | 7349.16／27897.92点 | +0.66／+5.22，+0.26／+7.50 | 21日16时美东收，[标普页面](https://www.spglobal.com/spdji/en/indices/equity/sp-500/)未回显点位，取[路透21日收市](https://www.reuters.com/business/wall-st-futures-edge-up-chips-megacaps-fuel-year-end-rally-hopes-2026-12-21/)与Wind，[纳斯达克官方](https://indexes.nasdaqomx.com/Index/Overview/NDX)核点位，日变动按[前收](https://fred.stlouisfed.org/series/NASDAQ100)重算 |
| 标普隐波VIX | 17.00点 | −0.39／−7.61点 | [Cboe 22日列前收](https://www.cboe.com/tradable-products/vix)，保护价格一周明显回落 |
| 日经225／韩国综合 | 61013.60／5173.41点 | −0.69／+4.84，−2.21／+3.26 | 22日当地15:30，[日经正式收盘](https://indexes.nikkei.co.jp/nkave/index/profile?cid=6&idx=nk225)已核，[韩交所](https://data.krx.co.kr/contents/MDC/MAIN/main/index.cmd?locale=ko_KR)未回显当日点位，韩国用Wind |
| 欧洲STOXX 600 | 651.14点 | +0.62／无同刻周比 | [路透22日16:15北京](https://www.reuters.com/business/aerospace-defense/european-shares-rise-banks-defence-stocks-gain-tech-lags-2026-12-22/)，银行+1.3%，科技−1.1%，涨势有明显分化 |
| 布伦特／WTI 2027年2月 | 90.61／81.64美元每桶 | +0.66／未核，+1.18／未核 | [路透21日结算](https://www.reuters.com/business/energy/oil-prices-rise-supply-worries-stoked-by-middle-east-attacks-2026-12-21/)及[EnergyNow合约月与18日前结](https://energynow.ca/2026/12/oil-prices-hold-steady-as-middle-east-supply-risks-offset-global-oversupply-concerns/)，同月差8.97美元 |
| 纽约原油连续CL.NYM | 81.81美元每桶 | +0.94／+5.82 | 21日Wind连续收盘，仅看方向，不能接实际月份结算 |

[路透22日亚洲时段](https://www.reuters.com/world/africa/dollar-holds-ground-ahead-key-us-inflation-reading-2026-12-22/)美元指数106.24、欧元1.0686、日元161.61，无同分钟离岸人民币。美国政策中点4.125%，[日本银行18日](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf#page=1)短率目标1.5%，[欧央行17日](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261217~97b834c192.en.html)已宣布存款利率由2.50%升至2.75%，23日生效。用生效后利差平推七天，持美元对日元／欧元毛息差仅0.050%／0.026%，不足抵消一次普通汇价反向变动，未含基差。21日中美十年期差按美国减中国为350.5基点，中国用Wind S0059749的1.515%；离岸融资另计。美元及油价若同时上行，人民币计价进口压力更大。

[路透22日欧盘前](https://www.reuters.com/world/china/global-markets-view-europe-2026-12-22/)报美众院通过芯片出口限制法案，仍待总统处理，纳指和标普期指分别跌0.4%、0.1%，报道未注明月份，仅作情绪参照。21日纽交所涨跌家数比1.72，创新高72家、创新低194家，反弹尚未修复左尾。[FINRA 11月末融资借方余额](https://www.finra.org/rules-guidance/key-topics/margin-accounts/margin-statistics)1.361万亿美元，月降6.05%，不能判断近几日是否再加杠杆。以[21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/analysis/cross_asset_rolling_corr/trade_date=2026-12-21/part-41dcf0c8867f150acc73.parquet)和[22日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/analysis/cross_asset_rolling_corr/trade_date=2026-12-22/part-37f2dde288035824ff5c.parquet)A股归属日的60期滚动相关看，标普对沪深300从0.080到0.072，美十年利率变动从−0.167到−0.200，均不足以直接判断国内指数买卖时点。

### 黄金与中国市场

**美国利率抬升压制贵金属。国内高波动股票走弱，国债却只收复了一部分周内失地。** [COMEX二月黄金 GCG27](https://www.cmegroup.com/daily_bulletin/current/Section62_Metals_Futures_Products.pdf)21日结算3635.90美元/盎司，较18日跌1.14%，较[14日同月结算3689.60](https://www.reuters.com/world/india/gold-holds-steady-with-inflation-data-focus-2026-12-14/)跌1.46%。中国[77个商品](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/radar_screen.json)22日收盘对前收42涨30跌5平，按结算则34涨36跌7平。[沪银二月、原油二月](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-019.json)收盘分别跌3.79%、涨1.06%，结算却是跌1.90%、跌0.65%。国内价格还不足以支持新一轮普遍通胀。

[指数日收](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-22/part-1ac3be613721ad8d3d97.parquet)与[期货日收](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)为22日15:00，16:36至16:37入库。基差为期货减现货，期货均为2027年1月合约，基差变化、隐波变化分别以点、百分点计。日／周对[21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-21/part-1ce7968d62562ffeaf3d.parquet)和[15日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-15/part-ae874f924e64a849fc8e.parquet)。末列为[Wind 一月平值](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/analysis/option_expiries/trade_date=2026-12-22/part-849fb850908edd1ca254.parquet)，对比[21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/analysis/option_expiries/trade_date=2026-12-21/part-791e27ca4b6516bf737e.parquet)、[15日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/analysis/option_expiries/trade_date=2026-12-15/part-f7d3c83a1947fc22eef8.parquet)同到期重新选档。

| 现货与期指 | 现货点数 | 现货日／周% | 一月收盘／基差 | 基差日／周变动 | 期权IV与日／周变化 |
|---|---:|---:|---:|---:|---|
| 上证50 IH | 2765.18 | −0.04／−0.46 | 2752.4／−12.78 | −4.00／+14.94 | HO 11.405%，−0.125／−1.210 |
| 沪深300 IF | 3956.55 | −0.78／−0.87 | 3935.6／−20.95 | −3.09／+16.38 | IO 15.030%，−0.170／−1.825 |
| 中证500 IC | 6485.18 | −1.32／−1.09 | 6445.4／−39.78 | −7.77／+22.97 | 无同标的中金所期权 |
| 中证1000 IM | 6132.67 | −2.02／−1.02 | 6099.2／−33.47 | −0.27／+17.74 | MO 27.770%，+2.105／−2.640 |

[上交所](https://www.sse.com.cn/market/sseindex/overview/focus/)、[中证指数](https://www.csindex.com.cn/)及[中金所交易统计](http://www.cffex.com.cn/rtj/)未回显完整同日终值，保留同批Wind记录。[股指明细](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/index_derivatives/latest.json)与权益仓对16份同月合约的收盘、结算、量和仓逐项相符。外部[IM2703日统计](https://www.zhiqishuju.com/symbols/im0001.html)亦为5990点、196336手成交、253331手持仓。同源行情只算一次。

[2027年3月国债期货](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/treasury_futures/latest.json)为22日15:15日收，比较[21日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/treasury_futures/snapshots/2026-12-21.json)及[15日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/treasury_futures/snapshots/2026-12-15.json)同月净价，均以点计。不能从净价差直接读出收益率基点或中性对冲手数。

| 合约 | 日收 | 日变 | 周变 | 持仓日变，手 |
|---|---:|---:|---:|---:|
| 二年 TS2703 | 102.810 | +0.004 | −0.072 | −1349 |
| 五年 TF2703 | 107.095 | +0.010 | −0.155 | −8965 |
| 十年 T2703 | 110.545 | +0.060 | −0.150 | −3647 |
| [三十年 TL2703](https://zhiqishuju.com/symbols/tl0001.html) | 119.54 | +0.46 | −0.36 | +476 |

**跨年资金仍贵于隔夜。** [22日15:30五分钟末值](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/funding/intraday/latest.json)中，沪市GC隔夜／7日／14日为1.130%／1.300%／1.375%，深市为1.105%／1.300%／1.355%。沪市相对[21日日终](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/funding/latest.json)低19.5／5.5／2.0基点，相对[15日日终](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/funding/snapshots/2026-12-15.json)高16.5／10.5／12.5基点。分时末笔与日终字段比较只看量级。14天跨年、7天未跨，7.5基点斜率不能全归为流动性恶化。

银行间加权最新可独立核实到[21日新华财经](https://www.cnfin.com/hg-lb/detail/20261221/4511951_1.html)，隔夜／7／14天存款类机构DR为1.3016%／1.3368%／1.3778%，全市场R为1.3374%／1.3467%／1.4189%，隔夜差3.58基点。两仓21日[Wind日值](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/cross_asset/trade_date=2026-12-21/part-9832ce5b2dc6e55b8337.parquet)却报DR为1.2411%／1.3378%／1.3696%，R为1.2972%／1.3643%／1.4372%。对照[18日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/funding/snapshots/2026-12-18.json)没有整组重复，但两套值仍不合，故不拿差额确认松紧。22日[央行隔夜逆回购2470亿元，中新网转述](https://m.sohu.com/a/1118091059_123753)是操作额。未取到同口径当日银行间完整加权值。国债反弹、交易所隔夜回落且离岸人民币上一日未急贬，更像权益内部降风险，尚无跨市场融资挤兑的证据。

## 3. 当前定价与关键分歧

**市场已计入加息预期。这笔买债设想押注实际利率走低，带动名义收益率下行。** 即使实际利率持平，通胀补偿收窄也能推高债价。按90.84美元、有效久期6.90算，若7至10年名义收益率仅因此下行3个基点，每股扣0.14美元成本后仍约赚0.048美元。 [美联储12月9日](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)加息至4.00%—4.25%，[同日记者会第1页](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20261209.pdf#page=1)给出2027年底政策利率中位数4.6%。[路透22日](https://www.reuters.com/world/africa/dollar-holds-ground-ahead-key-us-inflation-reading-2026-12-22/)报市场隐含1月再加息概率约85%，到6月另一次25基点已充分计价。这是媒体转述的当时价格，无法由两年国债独立复现。

从4.86%的两年期倒推，若政策中点首年从4.125%线性升至4.60%，第二年横走，两年简单均值4.48%。余下约38基点要靠更早加息、更高终点或风险补偿解释。若完全没有补偿，第二年平均需5.36%，若两年平均另含20基点补偿，门槛降到4.96%。这是忽略复利与息票的路径检验，不能把38基点全算作可回收收益。更强的反证是，加息前置和新增久期供应可使中长端在核心通胀放慢时继续走弱。

**运输风险先体现在交付成本，尚难支持全面追涨能源。** 21日到期的WTI 2027年1月结算81.94美元，比2月高0.30，18日为0.56，临到期月差缩窄，旧合约已不能参与。[路透22日15:31北京](https://www.reuters.com/business/energy/oil-holds-steady-middle-east-risks-offset-rising-supply-2026-12-22/)两基准盘中90.60／81.66美元，报道标示的WTI日变动与上述结算不合，故不拼接收益。该文同时记录海峡船只遇袭，及沙特10月原油出口环比增16.5%至627万桶／日。旧出口数据只能说明冲击前供给的缓冲。

[EIA 12月16日原表](https://www.eia.gov/petroleum/supply/weekly/archive/2026/2026_12_16/download/summary.txt)显示截至11日美国商业原油降210万桶至4.225亿桶，但进口日减94.4万桶，单这一项折周少到货661万桶，炼厂投料反而日减27.2万桶，开工率96.9%。汽油与馏分油分别增310万、60万桶，汽油四周隐含消费同比降0.6%。用EIA经FRED 16日发布的15日[美湾汽油](https://fred.stlouisfed.org/series/DGASUSGULF)2.320、[柴油](https://fred.stlouisfed.org/series/DDFUELUSGULF)2.968美元／加仑及[库欣WTI](https://fred.stlouisfed.org/series/DCOILWTICO)77.73美元／桶，三桶原油出两桶汽油和一桶柴油，毛裂解价差约28.78美元／桶，14日28.36。它未扣运输、能耗和收率差异，也早于最近的航运冲击。若新一周成品同步去库、炼厂投料回升且通胀补偿继续走高，才更支持油价向终端传导；若仅原油再降，进口减少仍足以构成竞争解释。

## 4. 统一机会榜

**继续空仓。** 唯一保留的观察对象是iShares 7至10年美国国债ETF（IEF）。[标普全球市场情报经Stock Analysis，12月21日](https://stockanalysis.com/etf/ief/history/)美东16时收90.72美元，成交809.4万股，另见当晚22:22报90.77，均早于事件。参考收盘折北京时间如下。

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| G1 | IEF 多1 | IEF=90.72美元/股×1@2026-12-22 05:00美股常规收盘 | 最多5个交易日 | 未评分（通胀意外向实际利率传导缺独立支持） | 非商品/低 | 受限 | 【G1｜触发12月23日21:30美国11月核心PCE首报环比≤0.1%，且22:35美股首五分钟IEF收价及22:36首个卖一均在90.73至90.84美元；撤销任一不符、缺记录、拟入场时估计往返总成本每股逾0.14美元或22:37仍未成交】 |

央行路径与期限价格可以交叉检验，公布时刻明确。主要缺口是数据走弱未必带来长端买盘，价格有利时又容易错过入场，假期流动性和拥挤程度也无正面佐证。满足条件只进入复评。拿掉美国利率方向后，最有吸引力的不同风险来源是能源股ETF，除息校正后收盘价已不合算，隔夜上涨进一步削弱赔率，而成品库存并未证实需求加速。国内股指也缺少境外相关性或全面风险偏好回升的支持来改变排序。

## 5. 最多三张完整研究／交易卡

**【G1】只有低于预期的通胀和有限的首轮涨幅同时出现，才值得重估。** [美国经济分析局11月25日发布](https://www.bea.gov/news/2026/personal-income-and-outlays-october-2026)9月、10月核心个人消费支出价格指数月增均为0.3%，10月同比3.3%。路透22日所报11月预估为月增0.2%、同比3.4%。0.1%是比预估低一档的研究门槛，月率机械年化约1.2%，一次低读数不能证明趋势。现有证据更支持市场消化大致符合预估的数据，实际利率维持高位，反弹不足以完全回吐本周跌幅。

| 一股美元现金头寸 | 研究边界 |
|---|---|
| 风险来源 | [iShares，12月18日组合](https://www.ishares.com/us/products/239456/ishares-710-year-treasury-bond-etf)国债99.94%，7至10年占97.50%，有效久期6.90年，30日买卖价差中位0.01%。21日净值90.69，页面所列90.95是18日收盘。 |
| 入场与放弃 | 按【G1】依次核BEA初值、美国常规盘合并成交首五分钟末笔，再核22:36首条有效最优卖价。满足后才可模拟按所见价格限价，未成交不追。公告尚未来临，日线不能证明成交。 |
| 逻辑失效及退出 | 只在常规盘看可卖出买一，先到91.69止盈或90.54止损，后者取自上次政策会议前的支撑位。两者皆无则12月30日22:36首个有效买一退出。跨休市跳空按恢复成交价承担。 |
| 价格依据 | [截至21日同一复权序列](https://stockanalysis.com/etf/ief/history/)12月8、14、17日收盘分别90.54、91.69、90.84。目标取回到一周前，入场至少高于21日收盘一美分，且不超过17日水平。下限要求正向确认。低于下限虽便宜，却未能高于既定参考收盘，供应冲击解释仍成立；若22日已先涨过该区间，回落入带也无法证明数据利好，故只复评。 |

[iShares 17日分配日程第2页](https://www.ishares.com/us/literature/shareholder-letters/isharesandblackrocketfsdistributionschedule.pdf)与[IEF分配记录](https://stockanalysis.com/etf/ief/dividend/)显示，18日已除息每股0.33391美元，23日派付与新买家无关。14日未复权收92.03，比较须用复权91.69。另有美东29日盘后可能宣布的税务分配，30日除息，金额未知，若有则用含应收额的总值观察退出，避免机械止损。

每股全额占款90.73至90.84美元，无借券、杠杆或展期。用[21日三个月美债4.45%](https://funkfolio.com/rates)作现金机会成本，七天约0.078美元，另预留往返佣金0.02与滑点、费用约0.042，合计按0.14计，早退也按整周保守扣除。按买卖两侧实际报价比较，不再扣一次价差。退出价包含基金净值中已累积的利息及费率影响，若发生除息，目标和止损按分配额等额下调，以价格加所得计回报。现金基准超额为零。

| 退出路径，每股美元 | 按90.72参考收盘假设 | 按90.84条件上限假设 |
|---|---:|---:|
| 好，回到91.69 | +0.83 | +0.71 |
| 中，时间到仍在90.84 | −0.02 | −0.14 |
| 坏，90.54退出 | −0.32 | −0.44 |
| 压力，跳至89.50才可卖 | −1.36 | −1.48 |
| 目标／计划损失，二态保本胜率 | 2.59倍，27.83% | 1.61倍，38.26% |

上限成交后需涨至90.98才抵成本。只到90.95，即使方向正确仍亏0.03。以最低1.5倍作为主观研究筛选线，买价上限为（91.69＋1.5×90.54）÷2.5减总成本，即90.86，与价格信号相交剩90.73至90.84。若目标只回到16日复权91.45，上限降至90.76，原价上沿赔率仅1.07倍。若预计成本升到0.22，数学上限90.78，但按原撤销条款整案取消。二态门槛遗漏横盘与跳空，不能当作胜率预测。

**最容易错过的恰是最看好的路径。** 固定份额净值折溢价及曲线形状，90.72乘6.90对应每基点约0.0626美元，首轮最多容许收益率回落约1.92基点。若提前降4基点，估价90.97，超出区间。若在上沿成交，还要再降约13.6基点才能靠价格到目标。核心数据偏低却被财政供给抵消时，买入后也可能亏损。美元现金计价下极端本金损失接近全额，另有摩擦；以人民币衡量且另与持人民币比较，若美元贬1%，上沿买入即便达到美元目标，折回约亏入场汇率等值的0.21美元，未含换汇费。

**相同五个交易日，以计划损失约1.7美元比较。** 四股IEF按上沿占款363.36，目标净赚2.84，计划亏1.76。以下只做价格压力比较，互为替代，报价均非未来成交。

- [iShares 20年以上美债ETF（TLT），18日](https://www.ishares.com/us/products/239454/ishares-20-year-treasury-bond-etf)久期14.87年、20年以上占99.57%。[18日除息0.32564美元](https://stockanalysis.com/etf/tlt/dividend/)，按[21日收79.98](https://stockanalysis.com/etf/tlt/history/)两股占159.96，成本每股0.12含资金约0.07与摩擦0.05。平行反向6基点约亏1.67，回14日复权82.01可赚3.82。若长端等幅回落，它胜出；若短端回落而长端额外承担供给压力，较长久期会放大损失。
- [道富美国能源精选行业ETF（XLE）](https://www.ssga.com/us/en/individual/etfs/state-street-energy-select-sector-spdr-etf-xle)18日埃克森美孚及雪佛龙合占40.06%，油价之外还受炼化和股票估值影响。[21日收60.55，10日与18日收61.79及60.05](https://stockanalysis.com/etf/xle/history/)，[道富分配日历第3页](https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf#page=3)列12月21日除息，23日支付。[Dividend Vision当周已宣布金额](https://www.dividendvision.com/dividends/etfs-ex-dividend-this-week)与[MarketBeat记录](https://www.marketbeat.com/stocks/NYSEARCA/XLE/dividend/)均为每股0.3981美元，发行人动态表未回显金额。上述行情表的两列价格仍相同，故只用原收盘价，按现金等额下调旧目标与失效线至61.3919和59.6519。按21日收盘测算，两股占121.10美元，每股往返总成本0.08含资金约0.05和摩擦0.03。目标净赚1.52、计划净亏1.96，赔率0.78倍。北京22日16:53隔夜价60.97时，再缩到一股也只能赚0.34、亏1.40，约0.24倍。要恢复1.5倍，买价上限60.2679，按整美分向下取60.26，且油品需求须验证。油价推高折现率时能源股与债券可能同跌，不能假定互相对冲。

## 6. 黄金专题

**我不买这次下跌。** 黄金正在承受实际利率走高的持有成本。12月21日美元回吐，黄金却继续跌，美元本身解释不完。反过来，能源航线出事也没有带来持续的避险买盘。若美国通胀低于预期，实际利率下行，黄金却还跑输债券，我会进一步下调对短线避险需求的判断。

### 谁在买，谁还会卖

- [路透22日16:43北京的盘中观测](https://www.reuters.com/world/india/gold-steadies-markets-await-us-inflation-data-rate-clues-2026-12-22/)为现货每金衡盎司3,596.05美元、纽约2月期金3,612.10，后者比21日结算低0.65%。美国十年实际利率最近可比估值单日上行约3基点。两者时点不同，只支持机会成本解释，不能估算即时弹性。
- [世界黄金协会12月21日周报](https://www.gold.org/download/file/21490/WMM_21_Dec_2026_Twice_the_fun.pdf#page=2)的18日止周，北美黄金ETF流入6.1吨，欧、亚合流出2.2吨，其他流入0.1吨，合计约+4.0吨。该报图示COMEX管理资金净多约338吨，前周约318吨，持仓周标取自周报，不能当成周五实时仓位。[10月官方部门净购40吨](https://www.gold.org/goldhub/gold-focus/2026/12/central-bank-gold-buying-marches-october)，其中中国26吨，支持中期实物需求。买盘增加仍未挡住价格走弱，新增多头也可能在高利率下转成卖盘。
- 反证在于政策和信用风险可能同时拉升实际利率与黄金。若下一轮债券拍卖疲弱、实际利率继续升，金价却能收复21日结算且下一周ETF流入扩至欧洲，我会改看分散美元资产风险的需求。若只是美元回落时金债一起涨，持有两者会叠加同一风险。

### 为反弹付多少钱

[COMEX第245期初报第62节第2、4页](https://www.cmegroup.com/daily_bulletin/current/Section62_Metals_Futures_Products.pdf)中，12月21日四月黄金期货 GCJ27 和微型 MGCJ27 均结算3,665.30美元，较二月高29.40美元。按[CME当期发布表](https://www.cmegroup.com/market-data/daily-bulletin.html)初报通常在次日芝加哥零时左右发布，17:09北京为当地03:09，未用终报。以下为这组匹配结算的七天压力试验，22日盘中已变价，不把二月新价代入四月旧权利金。

[同日第64节第1、30、31页](https://www.cmegroup.com/daily_bulletin/current/Section64_Metals_Option_Products.pdf)列2027年4月黄金期权 OGJ27 于3月24日到期，买3700看涨一张、卖4000看涨一张，分别163.90和67.30美元／盎司。[每张100盎司](https://www.cmegroup.com/market-regulation/files/gold-futures-and-options-fact-card.pdf#page=2)，净付9,660美元。两档当日各仅见6手电子成交，实际摩擦可能很高。[美式行权规则](https://www.cmegroup.com/content/dam/cmegroup/rulebook/COMEX/1a/115.pdf#page=2)下用800步期货二叉树，风险中性期货期望不变，年贴现4.125%为假设，365日制。以93日和上周五96日各腿结算反推，隐波24.59%／24.69%，前值约24.63%／24.57%。下跌尚未让这两档显著变贵，也没有出现廉价上行保护。

从21日结算持至28日同一估值时刻，余86天。每组假设往返费用及滑点共300美元，权利金融资年率5%另约9美元，按两腿隐波同时变化重估。末列是多两手[微型四月合约](https://www.cmegroup.com/markets/microsuite/metals)，每手10盎司，接近价差初始约23盎司的方向暴露，按两手共60美元往返和保证金资金成本估计。损益为美元，均未换汇。

| 四月期货情景 | 隐波降6点 | 不变 | 升6点 | 微型多两手 |
|---|---:|---:|---:|---:|
| 跌5%至3482.04 | −6090 | −4401 | −3187 | −3725 |
| 横盘3665.30 | −1548 | −437 | +230 | −60 |
| 涨5%至3848.57 | +4324 | +4143 | +3967 | +3605 |

隐波不动时，七天要涨到约3,683.19才打平。横盘降波会同时损失时间和波动价值。冲高时短腿也增值，涨得多且波动上升未必最赚钱。若一直持至到期、两腿完整匹配，每盎司的到期支付是期货价高于3,700的部分、上限300美元，扣权利金后费用前打平3,796.60，最多亏9,660、赚20,340美元。提前指派、单腿失配或行权产生期货时，现金和保证金需求会跳升，不能拿到期图给盘中风险封顶。

若只争一次低通胀反弹，微型期货免去时间损耗，但两手名义73,306美元，跳空10%约损7,331美元且需补保证金。反手做空则怕供应事故引发避险急升。黄金看涨配长债看涨在通胀冲击时会一起损失权利金，配长债看跌则要黄金逆实际利率上行才有机会双赢。

[同一期CME初报第42节第1、2、11、12页](https://www.cmegroup.com/daily_bulletin/current/Section42_10YrNote_5yrNote_2yrNote_30YrBond_Options.pdf)还可以检验多金配多债。合约月份为2027年4月的30年美债期权 OZBJ27 在3月25日到期，比金腿晚一天，按[CBOT第18A章](https://www.cmegroup.com/rulebook/CBOT/II/18A.pdf)对应六月期货 ZBM27，结算105又25/32点。107看涨结算栏207即2又7/64点，每跳15.625美元，一张约2109美元。四月看涨系列在12月21日合计成交为零、持仓128手，未见对应四月看跌有效系列。这个价格只作压力基准。

一组金价差再买这一张长债看涨，合计净付约11769美元。按同一美式树模型，长债从94日减至87日，隐波反解12.51%，多留80美元交易成本及约2美元融资。七天后若债券期货跌2%、持平或涨2%，其隐波不变时分别贡献−966、−180、+873美元。两腿同跌、同平、同涨，黄金用表中上下5%且隐波不变，组合分别约−5367、−618、+5016美元。若金涨债跌，就只赚3176美元。即使债跌时其隐波增两点，债腿仍约亏604美元。长债到期毛支付为六月期货超过107点的部分乘1000，无法对冲实际利率同时冲击两头。**目前空仓胜出。**

## 7. AI专题

**暂不新开AI仓位。** 最近一季，美光经营现金流扣除购建支出还剩350亿美元，甲骨文缺244亿。云厂商要证明客户回款跟得上设备交付。对设备股，先核实可能受限的机型和维保收入。

### 谁把增收变成了现金

下表取各公司最近一个已披露季度，箭头从上年同期指向本期。单位为亿美元，采用合并GAAP营业利润、经营现金流及现金购建支出。末列为经营现金流减购建后占收入比例，按未舍入数算。英伟达购建含无形资产，其余取固定资产或报表资本开支行，不另扣软件资本化，均未扣股权投资。各公司业务混合，不能当成AI分部回报率。

| 公司（季末，披露日） | 收入 | 营业利润 | 经营现金流 | 购建 | 扣购建后占收入 |
|---|---:|---:|---:|---:|---:|
| [英伟达 NVDA（10/25，11/17）](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/) | 570.06→1158.44 | 360.10→775.20 | 237.50→482.53 | 16.37→44.22 | 38.8%→37.8% |
| [迈威尔 MRVL（10/31，12/1）](https://www.sec.gov/Archives/edgar/data/1633978/000110465926133342/tm2630233d4_425.htm) | 20.75→31.55 | 3.58→6.44 | 5.82→7.76 | 0.74→1.82 | 24.5%→18.8% |
| [阿里斯塔网络 ANET（9/30，11/3）](https://www.sec.gov/Archives/edgar/data/1596532/000159653226000252/ex991q326-earningsrelease.htm) | 23.08→36.58 | 9.78→16.42 | 12.68→12.01 | 0.30→1.01 | 53.6%→30.1% |
| [维谛技术 VRT（9/30，10/28）](https://www.sec.gov/Archives/edgar/data/1674101/000162828026067707/q32026exhibit991vrt10282026.htm) | 26.76→43.13 | 5.17→9.84 | 4.83→7.94 | 0.45→1.39 | 16.4%→15.2% |
| [奥多比 ADBE（11/27，12/9）](https://www.sec.gov/Archives/edgar/data/796343/000079634326000177/adbeex991q426.htm) | 61.94→68.66 | 22.61→24.18 | 31.60→28.02 | 0.34→0.50 | 50.5%→40.1% |
| [甲骨文 ORCL（11/30，12/14）](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/) | 160.58→220.89 | 47.31→74.30 | 20.66→64.07 | 120.33→308.25 | −62.1%→−110.5% |
| [美光 MU（12/3，12/17）](https://www.sec.gov/Archives/edgar/data/723125/000072312526000042/a2027q1ex991-pressrelease.htm) | 136.43→636.13 | 61.36→527.63 | 84.11→482.48 | 53.89→132.10 | 22.2%→55.1% |

**七家营业利润都在增长，只有美光在扣除购建后，每百元收入留下的现金更多。** [台积电（2330.TW）12月10日公布](https://pr.tsmc.com/chinese/news/3361)11月收入同比增63.5%、环比降4.3%，月度收入还难证明代工需求全面加速。迈威尔数据中心收入同比增75%，存货却从释放0.35亿变成占用2.80亿，扣购建后的现金占比降幅大于英伟达。网络端用阿里斯塔九个月减[8月4日半年数](https://www.sec.gov/Archives/edgar/data/1596532/000159653226000174/ex991q226-earningsrelease.htm)，库存占款从0.97亿升至6.75亿。供配电和散热商维谛购建支出升至上年同期三倍多，扣后现金仍从4.38亿升至6.55亿。软件端奥多比递延收入及其他经营性资产负债同比少贡献6.34亿，超过经营现金流降幅3.58亿。若随后两季网络厂商仍在累库、软件预收未恢复且毛利率下滑，需求走弱的解释才更有力。

### 云客户付款要快多少

**甲骨文即使兑现自由现金流指引，仍要看钱从哪来。** [12月14日财报](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/)显示，2027财年第二季云基础设施收入同比增146%。公司总收入同比多60.31亿，云与软件成本多37.93亿，其他营业开支净省4.61亿，营业利润多26.99亿。上年同期含出售Ampere的27亿税前收益。用[12月15日半年报](https://www.sec.gov/Archives/edgar/data/1341439/000119312526497485/orcl-20261130.htm)减[9月11日首季报](https://www.sec.gov/Archives/edgar/data/1341439/000119312526389274/orcl-20260831.htm)，净利同比少11.77亿，折旧及投资损益等调整多52.54亿，经营性资产负债多贡献2.64亿，经营现金流合计多43.41亿，赶不上资本开支多出的187.92亿。

[公司预计](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/)全年资本开支900至950亿，扣指定客户预付和相关净融资后的现金支出约700亿，下半年自由现金流约负50亿。上半年已支出593.24亿，净支出434.59亿。所以下半年毛支出306.76至356.76亿，所需经营现金流256.76至306.76亿。把已计入经营现金流的预付剔除，**下半年其余经营现金流须约等于700−434.59−50＋相关净融资，即215.41亿加净融资额**。净融资为零时，比上半年295.10−118.67＝176.43亿高22.1%。若重复上半年净融资39.98亿（40.09−0.11），增幅要达44.8%。预付不能算两次。

[10-Q附注1](https://www.sec.gov/Archives/edgar/data/1341439/000119312526497485/orcl-20261130.htm)还列出因11月美国监管要求应退的预付款，流动与非流动负债分别为65亿、68亿。它们是余额，不能整笔再扣下半年指引。[12月14日电话会转录](https://stockanalysis.com/stocks/orcl/transcripts/749603-q2-2027/)称移除的合同金额已获替补，收款时点仍待核。[Stock Analysis](https://stockanalysis.com/stocks/orcl/history/)记录12月14日至21日美东16时收盘从98.60升至120.98美元（[嘉信同价](https://www.schwab.wallst.com/research/Public/Stocks/Summary?symbol=ORCL)），涨22.7%。按[12月10日31.39447亿普通股](https://www.sec.gov/Archives/edgar/data/1341439/000119312526497485/orcl-20261130.htm)，以公司[2029财年自由现金流超300亿目标](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/)的300亿为例，相当于静态市值的7.9%，未折现、未计稀释。若仅靠放慢交付降低支出，回报质量仍存疑。若第三季云收入增速达到[公司按美元计75%至81%的指引](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/)，且剔预付后的回款跟上上述要求，才重估云端回报。

### 存储利润能否延续

**美光预计下季每股多赚1.96美元，股数下降就能解释约0.98美元。** 美光（MU）[2026年12月17日财报第7、9页](https://www.sec.gov/Archives/edgar/data/723125/000072312526000042/a2027q1ex991-pressrelease.htm)显示，截至12月3日的2027财年首季，GAAP稀释每股收益为41.19美元，次季指引中值43.15美元。把次季预计的约11.2亿股换回首季11.46亿股，保持次季净利不变，每股只剩42.17美元。按指引下沿42.15美元和预计股数算，次季净利约472.08亿美元，与首季472.11亿基本持平。若预计股数上下浮动500万股，股数变化对中值增量的贡献约为四至六成。

[美光12月18日申报的10-Q附注10](https://www.sec.gov/Archives/edgar/data/723125/000072312526000044/mu-20261203.htm)显示，首季公司在回购计划下的买入量为零，季后12月9至17日已花191.2亿美元买回约2500万股。加权稀释股数还受执行日期和股权激励影响，不能把减少的股数全部归于这批回购。按[Stock Analysis记录的12月21日美东16时MU收盘800美元](https://stockanalysis.com/stocks/mu/history/?period=1d&range=6M)（北京时间22日05时，[嘉信理财同价](https://www.schwab.wallst.com/research/Public/Stocks/Summary?symbol=MU)），把次季中值机械年化得到约4.63倍市盈率，换回首季股数也只升至4.74倍。判断便宜与否，关键仍在高利润能维持多久。

**主营利润仍有增长空间，但两类存储芯片的出货方向分化。** [首季含15.37亿美元税前股权投资净收益，次季指引不含此项](https://www.sec.gov/Archives/edgar/data/723125/000072312526000042/a2027q1ex991-pressrelease.htm)。检验主业可以绕开每股收益。假设次季收入只到指引下沿665亿美元，毛利率和营业费用仍取[美光12月17日说明会第10页](https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1FY27-Prepared-Remarks.pdf)的非GAAP指引约87%和23.9亿美元，调整后营业利润约554.65亿美元，仍比首季531.77亿美元高4.3%。在相同收入与费用下，毛利率降至83.56%便会抹平增长。[同场说明会第7页](https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1FY27-Prepared-Remarks.pdf)显示，首季DRAM按位元计的出货量环比增幅为中个位数，NAND的降幅为低个位数，后者收入靠提价与产品组合支撑。下季若每股收益创新高，先看调整后营业利润能否超过531.77亿美元，再看两类芯片能否同时多卖。

**美光的现金也有时间差。** 首季收入同比多499.70亿，减去销售成本增量24.51亿和营业费用增量8.92亿，营业利润多466.27亿。[首季现金流量表](https://www.sec.gov/Archives/edgar/data/723125/000072312526000042/a2027q1ex991-pressrelease.htm)从净利472.11亿出发，折旧摊销和股权激励扣除投资收益净加15.19亿，应收与库存占用80.75亿，应付及其他负债贡献72.14亿，其他净加3.79亿，得到482.48亿。扣购建剩350.38亿，再加补助14.46亿和资产出售0.31亿才是公司调整值365.15亿。[10-Q](https://www.sec.gov/Archives/edgar/data/723125/000072312526000044/mu-20261203.htm)称非流动负债增量主要来自全球最低税相关应付税款。上季14周、本季13周，只要NAND总出货降幅小于7.14%，周均出货反而上升。

### 设备风险从哪一天算

[美众院美东12月21日16时33分表决](https://clerk.house.gov/Votes/2026382?Page=1)以331比0通过[含设备管制条款的S.6088](https://chinaselectcommittee.house.gov/media/press-releases/house-passes-moolenaar-backed-export-control-legislation)，北京时间22日05时33分，美股常规交易已收市。[12月20日参院通过文本第3条](https://www.govinfo.gov/content/pkg/BILLS-119s6088es/pdf/BILLS-119s6088es.pdf#page=1)覆盖指定浸没式深紫外光刻机，排除干式机。若成法，90天内审查设备和设施，150天内认证盟国协调情况，管制颁布期限可有条件延长一次、最多90天，部分维保也涉及许可。

[路透22日欧洲早盘报道](https://www.reuters.com/business/aerospace-defense/european-shares-rise-banks-defence-stocks-gain-tech-lags-2026-12-22/)中，斯托克欧洲600指数截至北京时间16时15分涨0.62%，科技板块跌1.1%，阿斯麦（ASML.AS）跌近3%。[路透转述公司当天回应](https://www.reuters.com/world/china/asml-continue-expansion-plans-despite-us-match-act-2026-12-22/)，明年浸没式产能仍计划增30%。[10月14日三季报](https://www.investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026)显示全球服务与现场升级销售32.89亿欧元，占收入28.2%，其中受限部分待核。新机有机会转卖别处，现有装机服务却难迁移。[英伟达11月17日下季指引](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/)已不计中国数据中心计算收入，不能再机械扣一次。暂将股价回落理解为估值承压。若许可收紧后维保收入下降、海外交付也补不上，再下调盈利。

## 8. 中国股指与公司专题

**如果只看三月的中证1000期货，容易高估今天新增的做空压力。** IM2703跌139.8点，其中现货跌126.33点，一月基差多贴0.27点，三月相对一月又便宜13.20点。近月与现货基本同步。今天最值得追问的是弱势能否持续到第二天，不能把远月贴水扩张再算一次现货卖压。

### 换一个月份，再换一个起点

22日收盘相对[21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-21/part-1ce7968d62562ffeaf3d.parquet)、[17日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-17/part-a7c6d05d2c7bb42df15d.parquet)、[15日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-15/part-ae874f924e64a849fc8e.parquet)和[11月24日同约及现金指数](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/index_derivatives/snapshots/2026-11-24.json)，对应1／3／5／20个交易日。现货来自[指数分区](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-22/part-1ac3be613721ad8d3d97.parquet)，期指只用[同月收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)，不拼主力。下表三列均为百分比。

| 指数 | 现货 | 2701 | 2703 |
|---|---:|---:|---:|
| IH | -0.04／-0.25／-0.46／-0.34 | -0.18／+0.03／+0.08／+1.12 | -0.24／+0.23／+0.44／+1.27 |
| IF | -0.78／-0.90／-0.87／-0.18 | -0.86／-0.70／-0.47／+1.19 | -1.03／-0.67／-0.47／+1.06 |
| IC | -1.32／-0.78／-1.09／+6.10 | -1.44／-0.83／-0.75／+7.97 | -1.63／-0.86／-0.61／+7.97 |
| IM | -2.02／-1.14／-1.02／+5.75 | -2.03／-1.14／-0.74／+7.63 | -2.28／-1.21／-0.68／+7.71 |

| 点数 | 三月收盘／基差 | 一月基差变化，1／3／5／20日 | 三月基差变化，同序 | 三月减一月，及同序变化 |
|---|---:|---:|---:|---:|
| IH | 2715／-50.18 | -4.00／+7.86／+14.94／+39.91 | -5.60／+13.26／+24.74／+43.31 | -37.4，-1.60／+5.40／+9.80／+3.40 |
| IF | 3880.4／-76.15 | -3.09／+8.39／+16.38／+53.47 | -9.49／+9.99／+16.58／+47.87 | -55.2，-6.40／+1.60／+0.20／-5.60 |
| IC | 6340.2／-144.98 | -7.77／-3.16／+22.97／+103.06 | -18.17／-3.96／+32.77／+95.06 | -105.2，-10.40／-0.80／+9.80／-8.00 |
| IM | 5990／-142.67 | -0.27／-0.03／+17.74／+98.94 | -13.47／-2.63／+21.74／+94.94 | -109.2，-13.20／-2.60／+4.00／-4.00 |

| 手 | 四个月合计成交／持仓 | 一、二、三、六月各自日增减 | 净增减 |
|---|---:|---:|---:|
| IH | 39146／91734 | +1891／+157／+1492／+682 | +4222 |
| IF | 92147／285435 | +677／+987／+4617／+2070 | +8351 |
| IC | 138459／273542 | -2671／-6／-2720／+2289 | -3108 |
| IM | 302540／490913 | -5199／-484／-83／+2773 | -2993 |

沪深300当日跑赢1000约1.24个百分点，拉到20日则落后5.94点。四个三月合约相对一月今天全部走弱，IM曲线比五日前还平4点。IM三月成交196336手、持仓253331手，仅减83手，不能叫新空大举进场。

[48个同步五分钟现货收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/analysis/index_intraday_5m/trade_date=2026-12-22/part-8b5bb550ba6554d0d57f.parquet)与[同刻期货](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_intraday_5m/trade_date=2026-12-22/part-ad2af618ea6947206e99.parquet)给出更直接的检验。中证1000从13:05的6126.85弹到13:35的6177.92，再回落至收盘6132.67，反弹51.07点仅剩5.82。最后十分钟现货只升0.58点，一月反而升10.4点，三月升7.4点。**近月贴水收窄主要发生在尾盘，股票本身没有同步收复跌幅。** 若次日只有基差回补，不能当成新一轮普涨。

### 强的是哪些股票

[12月11日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)与[14日调样](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)对到[22日有效交易](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-22/part-9544c0211ed84319800a.parquet)。最大市值五分组1115只，含300全部成分、1000中仅219只。固定今天行情，300的旧名单、留样、新名单分别155/300、144/270、146/300上涨，上涨股成交占36.44%、36.20%、32.05%。1000换入100只，同三组为210/999、191/899、196/999，占23.50%、25.32%、22.43%。调样没有推翻单日方向，但剔除银行和食品饮料后，新样本上涨成交占比只差约2.26个百分点。两日从[18日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)计算，300跌0.86%、1000涨0.04%，单日胜负不够支持持续风格交易。

[申万通信、电子、计算机](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/sector_rotation/trade_date=2026-12-22/part-96c804e778056747f1b6.parquet)分别跌6.35%、4.22%、2.07%。从[逐股明细](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/radar_stock_candidates.json)拿掉这三类和缺分类股票，余4262只仍有3212只下跌。行业结构能解释跌幅差，解释不了全部卖压。固定其中[21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-21/part-b04149733ce6b4027766.parquet)上涨且两天均成交的3558只，自18日收盘累计仍涨2416只。若23日收盘后仅余半数或以下即1779只，才更支持连续走弱。到2669只即至少四分之三则改看修复，两者间维持震荡偏弱。按日收益连乘，累计百分数保留九位小数，缺值上下界跨线则不改判。

[22日35只ETF](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/etf_flow/trade_date=2026-12-22/part-a8d46651b7ab1fd6b6c4.parquet)无一确认。[前日原表](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/etf_flow/trade_date=2026-12-21/part-1fb48573af4255d9ad5d.parquet)22日才补齐，与[前日可用数为零的汇总](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/radar_screen.json)有差别。仅把原表确认标志为1、份额变动乘净值与产品估计一致的数作条件参照，无法完全排除份额折算。21日300和1000各五只分别净申购约37.49亿、40.16亿元。最大产品510300、159845占组内绝对额86.4%、39.9%，剔除后仍有5.10亿、24.13亿元。[18日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)至[21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-21/part-b04149733ce6b4027766.parquet)同股票融资余额却分别增5.08亿、减0.58亿元，覆盖299、931只。[22日融资分区](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/margin_financing/trade_date=2026-12-22/part-007f23001cb087c46e83.parquet)尚无完整当日值。今天不能再给资金方向一票。

### 做空指数与买入波动的成本差多少

[权益仓一月合约](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/options_surface/trade_date=2026-12-22/part-fb7f6ccd69dd4c887b73.parquet)为2027年1月15日到期，近现货选档后与[二、三月](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/analysis/option_expiries/trade_date=2026-12-22/part-849fb850908edd1ca254.parquet)比较。RR用购减沽，蝶式用两翼均值减平值，单位百分点。两翼各距绝对0.25不得超过0.05。

| 一月期权 | IV覆盖 | 平值档 | 购／沽实际Delta | RR／蝶式 | 二月／三月平值IV |
|---|---:|---:|---:|---:|---:|
| HO2701 | 30/32 | 2750 | +0.2956／−0.2565 | −0.38／+0.115 | 12.905%／13.565% |
| IO2701 | 46/46 | 3950 | +0.2497／−0.2865 | −0.50／+0.440 | 16.300%／16.960% |
| MO2701 | 54/54 | 6100 | +0.2604／−0.2498 | −2.80／+0.580 | 27.615%／26.955% |

[同日商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/index_derivatives/radar_latest.json)与[15、21、22日历史](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/index_derivatives/radar_history.json)均用 separate_prices_v3 的收盘分析，三个一月系列各日各取14份，执行价会换。按15→21→22日顺序，收盘模型平值年化为 HO 13.05%→12.00%→11.79%，IO 16.97%→15.89%→15.54%，MO 31.47%→26.78%→28.70%。[22日明细](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/index_derivatives/latest.json)用平价远期、固定年率1.5%，到期统计乘100，合约IV已是百分数。HO的2800购／2700沽Delta为+0.2963／−0.2558，RR与蝶式为−0.47／+0.12。IO的4050购／3850沽为+0.2503／−0.2856，得−0.63／+0.46。MO远期6101.89，6100购沽模型IV为28.37%／29.03%，6400购+0.2617，最近的5900沽−0.3169越界。Wind另有5800沽合格，故能算RR。两仓选样及估值输入有别，不接成一条曲线。22日商品仓126份期权结算均未见，不以[21日结算结果](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/index_derivatives/snapshots/2026-12-21.json)或收盘替补。[盘口](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/index_derivatives/books/latest.json)有记录但时刻未核实。

固定[21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/options_surface/trade_date=2026-12-21/part-3ccb4d1c8c7465ce4676.parquet)至[22日MO](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/options_surface/trade_date=2026-12-22/part-fb7f6ccd69dd4c887b73.parquet)同一6100档，购沽均值26.58%到27.77%，仅升1.19点。6300档只升1.005点。滚动平值却从6300移至6100、升2.105点，其中0.915点来自起点差异。6200和6500两档合计持仓各为16096、16034手，不能据此判定做市商方向。成交沽购比0.760升到0.869，持仓比0.909降到0.805，也不足以证明净买入保护。

**一周压力测试。** [MO2701-C-6100与P-6100各买一张](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/options_surface/trade_date=2026-12-22/part-fb7f6ccd69dd4c887b73.parquet)按收盘177.8和180点、[每点100元](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/yjs/kj/jyxl_3495/202302/P020230301605501986986.pdf#page=11)，支出35780元。按前述远期与两腿模型IV逐腿用欧式Black模型，余期24日变17日，12月29日同刻退出。假定往返费用及滑点236元、资金年率2%约14元，隐波各平移5个百分点，无对冲。净损益如下。

| 远期变化 | 降波5点 | 不变 | 升波5点 |
|---|---:|---:|---:|
| −3% | −7389 | −2912 | +1759 |
| 横盘 | −11153 | −5906 | −660 |
| +3% | −6593 | −1967 | +2855 |

不升波时远期须约跌4.14%或涨3.75%才打平。到期支付则是结算指数与6100差值的绝对值乘100，费用前保本5742.2和6457.8。近月历史实现波动高也不保证继续走出这种路径。单空IM承担反抽，卖三月买一月等于在109.2点的近月升水上再押它走扩；若只回到昨日96点，反而每组毛亏2640元。多IF空IM会把单日抗跌当持续风格。上述结构均不如空仓。

### 同样缺现金，中际旭创和三六零的问题不同

**我更愿意研究中际旭创回款能否赶上交货，但今天两只都不买。** 数据仓全量筛选，本轮核对原始行值。[12月22日全量筛选](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/radar_stock_candidates.json)最后相关字段16:37取得。5,583只剔除停牌8只后5,575只有收益和成交，涨1,081、跌4,404、平90。市值组均可比，行业可比5,214只，缺行业的361只不作行业解释，五日有效5,572只。先按当日收益分别减申万一级行业、同市值五分组中位数，再查两家异常的披露。下表为对前收和前五个交易日，超额用百分点，金额为人民币。

| 收盘线索 | 当日／五日 | 超行业中位数 | 超最大市值组中位数 | 当日成交／此前五日均额 |
|---|---:|---:|---:|---:|
| [三六零601360.SH，9.20元，06表第264行](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/stock_rows/06.csv#L264) | +5.02%／+14.43% | +7.98／+12.30 | +5.70／+15.72 | 5.23倍 |
| [中际旭创300308.SZ，401.43元，03表第383行](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/stock_rows/03.csv#L383) | −9.91%／−4.01% | −5.82／−2.61 | −9.23／−2.72 | 1.15倍 |

计算机、通信和最大市值组分别335、122、1,115只。两个相反的极端都落在最大组，笼统买大盘无法复制这组分化。

**中际旭创需要验证订单转成现金的速度。** [10月30日三季报第1、3至5页](https://static.cninfo.com.cn/finalpage/2026-10-30/1225643953.PDF#page=2)显示，2026年第三季度收入277.69亿元、归母85.87亿、扣非归母90.18亿，非经常净拖累4.31亿。前三季收入从上年同期250.05亿升至695.47亿，成本148.18亿升至372.81亿，毛利增220.79亿，毛利率40.74%升至46.39%。高速光模块放量及产品结构改善能解释方向，未见可把售价与出货量精确分开的季报桥。同期汇兑损失约13.87亿，不能假定美元销售天然对冲采购。

[合并报表及现金流量表](https://static.cninfo.com.cn/finalpage/2026-10-30/1225643953.PDF#page=10)显示，前三季净利润240.95亿，其中少数股东18.57亿、归母222.38亿、扣非归母221.10亿。经营现金流80.08亿，比合并净利少160.87亿。相对年初，应收账款增110.32亿、存货增111.97亿、应付账款增66.48亿，三项近似占款155.81亿，余约5.06亿含其他营运资本和非现金调整，不把时点变动当审计调节表。销售收现585.03亿，购建长期资产91.61亿，经营净现金扣购建由上年同期约+38.40亿降至−11.52亿。相同投资额下，回款改善相当于上述占款约7.4%，其他不变就够补缺。若回款延后同时扩产，利润增长仍会消耗现金。

[12月21日翌日披露表转载](https://www.cfi.net.cn/p20261221001251.html)列深圳回购6.73万股，均价445.33元。新收盘低于回购价，仅说明这笔回购没有形成价格下限。按行情字段总市值约4,706亿元、假设15倍年化扣非归母，单季要赚78.43亿，较三季度扣非口径低约13%。这是假设全部股数按A股价映射，忽略H股折溢价，未用作目标价。下期若扣非仍高于该量级、经营现金重新覆盖购建，才有理由研究直接持股。若库存跑赢订单、毛利转降，这点缓冲很容易消失。

**三六零的难题是利润基数。** [10月30日三季报，原表千元](https://static.cninfo.com.cn/finalpage/2026-10-30/1225642827.PDF#page=1)中，三季度收入21.53亿元、归母1.08亿、扣非0.44亿，扣非同比降72.16%。前三季收入63.25亿、归母3.24亿、扣非1.98亿。相对上年同期，收入多2.57亿且营业成本少0.44亿，毛利改善3.01亿，销售费又省1.21亿，合计解释归母改善4.46亿中的约4.22亿，其他税费、损益与归属净余约0.25亿。不能将费用节省直接外推为订阅增长。

[前三季合并报表](https://static.cninfo.com.cn/finalpage/2026-10-30/1225642827.PDF#page=11)净利3.14亿，少数股东亏0.10亿。经营净现金从−3.38亿升至1.20亿，仍较合并净利少1.94亿，应收减少、存货增长及应付增加三项合计占约0.32亿，约1.62亿待其他项目解释。购建支出2.12亿，缺口0.92亿。[12月16日公告转载](https://vip.stock.finance.sina.com.cn/corp/view/vCB_AllBulletinDetail.php?id=12763885&stockid=601360)披露原认缴10亿元基金的合伙人变更，不计作当期新收入。以644亿元市值反推，即使允许40倍年化扣非，每季也要约4.02亿元，约为本季九倍。下一步看经营回款能否覆盖购建，以及扣非利润能否连续上行。

行业ETF会分散单一客户和回款风险，同时稀释两家特有的现金流变化。IF或IM主要承担市场风险，均不宜替代这两项公司判断。没有核清个股反转或相对收益的时钟，宁可放弃第一段反弹，也不做两家公司互相对冲。

## 9. 未来24小时／7天风险与下一窗口地图

**下一次常规交易就在今晚，但核心通胀要到明晚才揭晓。** 22日17:09北京对应纽约04:09 EST，距常规盘5小时21分。[纳斯达克](https://www.nasdaq.com/market-activity/stock-market-holiday-schedule)全球时段及[纽交所Arca](https://www.nyse.com/trade/hours-calendars)早盘均在进行，两市当地22日09:30至16:00即北京22日22:30至23日05:00；当地24日13时提前收市，北京25日02:00，25日休市，28日22:30北京恢复常规盘。德国[Xetra核心交易](https://www.cashmarket.deutsche-boerse.com/cash-en/trading/trading-calendar-and-trading-hours)已到10:09 CET，距北京23日00:30转收盘竞价尚7小时21分，[24至26日休市](https://live.deutsche-boerse.com/en/know-how/handeln/trading-hours-and-trading-calendar)。[东京](https://www.jpx.co.jp/english/faq/others_general.html)与[首尔](https://global.krx.co.kr/contents/GLB/01/0109/0109000000/guide_to_trading_in_the_korean_stock_market.pdf#page=2)已收，次日常规开盘09:00当地即北京08:00。

| 北京时间 | 可能改变判断的结果 |
|---|---|
| 22日23:00、23日02:00 | [美国消费者信心，Investing.com 22日日历](https://in.investing.com/news/stock-market-news/cb-consumer-confidence-headlines-tuesdays-us-economic-calendar-93CH-5768445)上次103.3，随后美国20年债续发，[竞标截止时间据Market Catalysts](https://www.marketcatalysts.net/events/treasury-auction-2026-12-22-20-year-bond/)。信心走强且中标收益率高于发行前交易水平，长债压力更难解除；反向组合才支持久期修复。 |
| 23日21:30、22:35起 | [BEA日程](https://www.bea.gov/news/schedule?full=1)11月个人收入支出与三季度GDP终值、企业利润同发，若增长数据抵消低通胀信号，严格按【G1】看价格反应。法案签署及实施文本发布时间未定，设备出口限制范围比重复表决消息更关键。 |
| 23日23:30至24日凌晨 | [EIA周报排期](https://www.eia.gov/petroleum/supply/weekly/schedule.php)对应18日止周，路透22日四人小样本预计原油去库30万桶，关注成品和投料；美国当地23日五年通胀保值债续发，若实际利率上升则削弱买债依据。 |
| 29日凌晨及之后 | [美国财政部11月4日融资计划](https://home.treasury.gov/news/press-releases/sb0678)及[四季度日程](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf#page=1)列当地22日20年130亿美元、23日五年保值债240亿美元、28日两年和五年合计1390亿美元，29日七年440亿美元在七日窗边界后。后两场按美东拍卖日换算至北京次日凌晨，未把时分或结果当作已定。短中期供应若需加价让利，不将反弹外推。 |

[境内股市日历](https://www.sse.com.cn/disclosure/announcement/general/c/c_20251222_10802507.shtml)、[中金所通知转载](https://www.citicsf.com/e-futures/content/000509/819778)及[交易时段](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/yjs/kj/jyxl_3495/202302/P020230301605501986986.pdf#page=11)表明，12月22日股指已收，下一连续交易为23日09:30。国内[沪铜与黄金夜盘](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)今晚21时先开，归23日。它们能提前反映美元和大宗风险，不能替代次日15时后的股票广度。芝加哥黄金期货仍在[常规电子时段](https://www.cmegroup.com/market-regulation/files/gold-futures-and-options-fact-card.pdf#page=2)，至北京23日06时休市一小时，按[CME圣诞周结算表](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/christmas-holiday-settlement-times-2026.pdf#page=1)，24日纽约12:30即北京25日01:30为黄金提前结算时点，不能当全天收盘。

若供给冲击推高油、美元与实际利率，即使电力及算力订单兑现，债券、黄金和科技股也可能一起跌。相反，需求降温会同时冲击能源股和周期盈利。没有证据支持把这几笔当成相互独立的分散仓位。

## 10. 最终行动四行

A. 继续空仓，实际利率和供给都未支持追买久期。

B. 仅按【G1】全套条件复评一股IEF的做多价值，超出价格或时间边界即放弃。

C. 23日收盘后核国内反弹股的留存，晚间再用美国通胀与债券反应区分需求降温和供给压力。

D. 回避押注金债必然对冲、按一次芯片表决全面做空设备，以及仅凭远月贴水追空小盘。
