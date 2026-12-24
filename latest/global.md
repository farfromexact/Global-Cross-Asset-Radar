# 全球跨资产 Radar｜海外风险缓和，国内风格修复还值多少

北京时间 **2026-12-24 15:59** ｜ 研究 v27，收件规则 v26 ｜ 12月24日收盘研究

[权益仓 e652cfb4a42960bf6765eb866e72002cbb5dc14d](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/radar_manifest.json)、[商品仓 bb8ea4168d2843c5e288434ae84bceab4040097b](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/radar_manifest.json)。权益15:50:02、商品15:53:58 已发布。无统一快照时刻，以下按各块实际源日。

## 1. 结论

**继续空仓。未来24小时最可能漏掉的是一手多中证1000期货 IM2701、一手空沪深300期货 IF2701 的日内反弹。** 两腿同为2027年1月。以[24日15:00收盘](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)算，价差 S＝6019−1.5×3907＝158.5点。按这个位置抢，回到早盘强点净赚3840元，退到早盘整理区计划亏7520元。若直接弹回午后177.3，少赚约2060元。我只愿在早盘回试午间价差后重新走强时试一组，海外风险偏好回暖不改变这道价格限制。

【A1｜触发12月25日09:30至10:30买入价差先到143.1至146.8、随后首次上穿146.8落在149以内且整组往返不超1700元；撤销此前或同时跌破143.1或达到186.2、首穿不合格、失去同步、条款不符或到10:30】

未来一至五天偏向制造和科技带动的相对修复，确信度中低。美国科技股反弹和人民币升值已在内地午休前得到部分反映，利率与油价还可能逆转这一交易。主看国内相对价格，离岸人民币和美国实际利率只作解释。

## 2. 全球仪表盘

**信用利差收窄，融资门槛仍高。** 标普500一周涨5.80%，信用和股指波动支持反弹，但两年期美债收益率一周抬升15个基点，纳斯达克上涨家数还不到涨跌样本的一半。对中国资产，外需尾部风险下降可以改善出口预期，无法单独确定哪一种市值风格更有利。

### 海外利率、信用与汇率

日差对上个当地交易日，周差对七个自然日前。美债用12月23日[财政部平价曲线转录](https://globalcharts.com/markets/bonds/)，与[权益仓 Wind 的 G0000887、G0000891](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/radar_screen.json)复核2年、10年。曲线是官方日值口径，与交易商尾盘和亚洲盘中报价分开。本节海外报价于北京时间12月24日16:00—16:06回查，仅用15:59前已公布或形成的观测。

| 市场与源日 | 水平 | 日变动 | 周变动 | 解释 |
|---|---:|---:|---:|---|
| 12/23 美债2年、5年 | 4.86%、4.87% | 各+1bp | +15、+14bp | 短端率先重估 |
| 同日10年、30年 | 5.03%、5.42% | 各+1bp | +13、+12bp | 两段都缺乏宽松确认 |
| 10减2年、30减2年 | 17、56bp | 均持平 | −2、−3bp | 周线小幅熊平 |
| [5年](https://fred.stlouisfed.org/data/T5YIE)、[10年通胀补偿](https://fred.stlouisfed.org/data/T10YIE) | 2.18%、2.17% | +2、+1bp | +11、+8bp | 短期油价冲击尚未逆转 |
| 10年实际利率，名义减同日补偿 | 2.86% | 持平 | +5bp | 13bp周升幅约八个基点出自通胀补偿 |
| 12/22 [ICE美高收益债OAS](https://fred.stlouisfed.org/data/BAMLH0A0HYM2) | 358bp | +1bp | −33bp | 周度信用修复，未覆盖23日 |
| 12/23 [VIX](https://ca.investing.com/indices/volatility-s-p-500-historical-data?cid=1096487)、[MOVE](https://www.investing.com/indices/ice-bofaml-move-historical-data) | 15.68、85.05点 | −1.67、−1.84点 | −8.09、−1.51点 | 股票波动回落明显，利率波动回落有限 |
| 12/23 [纽约尾市美元指数](https://www1.xinhuanet.com/fortune/20261224/b7d8d5feb65446f3a1a964e0c04eb795/c.html)、欧元兑美元、美元兑日元 | 106.367、1.0673、161.86 | +0.24%、−0.29%、+0.12% | [−0.23%、+0.08%、−0.23%](https://www.news.cn/world/20261217/cead85b910924bf6a6d8df3cb2d58b98/c.html) | 当天美元走强，一周仍小跌 |
| 12/23 [Wind 美元兑离岸人民币](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/radar_screen.json) | 6.7091 | −0.028% | 不拼不同定盘 | 次日亚洲已明显走低 |

[美联储12月9日](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm?v=2)加息25bp至4%—4.25%，[点阵图中值](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)给2027年底4.6%，9月预测为4.1%。[欧央行](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261217~97b834c192.en.html)存款利率2.75%，[日银](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf#page=1)隔夜目标约1.5%。按美国政策中点及365天年基计算，多美元对日元、欧元一周利差仅约0.050%、0.026%，一个交易日汇率波动足以抵消，实际远期还受基差影响。12/23中美10年期收益率差约351bp（美债减[中债1.5211%](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/radar_screen.json)，时点不同），不能当离岸融资利差。

[亚洲早盘](https://www.afp.com/en/asian-stocks-track-wall-street-higher-tech-enjoys-bounce)北京时间约10时欧元兑美元1.0685、美元兑日元161.77。[路透亚洲报道](https://www.reuters.com/world/china/global-markets-update-1-2026-12-24/)美元指数106.25、美国10年券约5.016%，均属盘中。[中国外汇交易中心中间价经新华社发布](https://www.xinhuanet.com/fortune/20261224/f5c5c5cf5ba74cf59e467c979159fb1b/c.html)为6.7040，[路透亚洲稿](https://www.brecorder.com/news/amp/40455146)报11:01在岸6.6881，同文离岸6.6945，离岸较Wind前日价低约0.22%。美元商品价格不变时，人民币计价进口成本有同量级缓冲，结售汇和套保会改变传导。Wind 美元指数源日23日为106.3305，与新华社纽约尾市采样有别，美元指数表内跨日只用新华社。

### 股票、风险承担和商品

| 资产与当地交易日 | 收盘或结算 | 日变动 | 周变动 | 对判断的含义 |
|---|---:|---:|---:|---|
| 12/23 [标普500](https://fred.stlouisfed.org/data/SP500)、[纳斯达克综合](https://fred.stlouisfed.org/data/NASDAQCOM) | 7378.44、25028.96点 | +0.82%、+1.14% | +5.80%、+6.74% | 科技股反弹领先 |
| 12/24 [日经225](https://indexes.nikkei.co.jp/nkave/archives/data?list=history)、[韩国综合](https://cn.investing.com/indices/kospi-historical-data) | 60615.39、5246.43点 | +0.70%、[+0.44%](https://www.yna.co.kr/view/AKR20261224121900008) | +1.42%、+1.80% | 同涨，幅度落后台湾 |
| 12/24 [台湾加权](https://www.twse.com.tw/indicesReport/MI_5MINS_HIST?date=20261203&response=html) | 38040.02点 | +2.06% | −0.59% | 前一周起点仍未收复 |
| 12/24 [恒生、恒生科技半日](https://finance.eastmoney.com/a/202612243963228915.html) | 22697.41、3621.78点 | +0.46%、+0.81% | [+3.77%、+1.91%](https://cn.investing.com/news/stock-market-news/article-3718461) | 科技当日占优，周线落后 |
| 12/23 [NYMEX 美油 CLG27、ICE 布油2027年2月](https://www.rigzone.com/news/wire/oil_falls_as_trump_eases_iran_strike_fears-23-dec-2026-185394-article/) | 81.29、90.65美元/桶 | [−3.62%、−3.46%](https://www.cnfin.com/dz-lb/detail/20261224/4513117_1.html) | 仅[布油+5.19%](https://www.news.cn/world/20261217/1a3d92b1c23f45b58f38b7cdf7de1dac/c.html) | 上周美油头月为1月，不接算 |
| 12/23 [COMEX 黄金 GCG27，2027年2月](https://www.eoption.com/market-review-december-23-2026/) | 3618.60美元/金衡盎司 | [+0.31%](https://fx.minkabu.jp/news/387999) | [−0.56%](https://fx.minkabu.jp/news/387365) | 亚洲时段另有反弹 |

[路透12月23日美股收盘统计](https://www.reuters.com/business/us-stock-futures-steady-before-inflation-data-ai-worries-focus-2026-12-23/)显示纽交所涨跌比2.11，但新高59家、新低198家，纳斯达克2225涨、2460跌，剔平上涨率47.49%。这是带有广度缺口的修复。[FINRA](https://www.finra.org/rules-guidance/key-topics/margin-accounts/margin-statistics)客户证券保证金账户借方余额11月末1.361万亿美元，环比降6.05%，只反映上月。股涨、长债ETF周跌的组合与通胀冲击相容，不能据一周背离假定股债相关性稳定为负。

[12月24日14:48路透](https://www.reuters.com/world/india/gold-lacklustre-sticky-inflation-reinforces-fed-rate-hike-bets-2026-12-24/)现货金3657.77、二月期金3672.90，后者较结算升1.50%。[15:26路透](https://www.reuters.com/business/energy/oil-prices-drop-supply-fears-recede-after-trump-rules-out-immediate-iran-action-2026-12-24/)美油80.86、布油89.89。两组并非同步可成交报价。[权益仓 cross_asset.aligned](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/radar_screen.json) 的 CL.NYM 81.18、GC.CMX 3641.40 为23日连续收盘，和上表固定月结算分开，上述Wind前日值均于24日15:47取得，日韩源日为24日、15:49取得。

**只看商业原油累库，容易高估供应宽松程度。** [EIA 12月23日公布的18日止当周库存](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)中，商业原油增加82.8万桶，战略储备减少366.1万桶，合计反而减少283.3万桶。汽油、馏分油分别增87.7万、166.1万桶，而剔除战略储备的油品与原油总库存减少435.1万桶。[净进口](https://www.eia.gov/dnav/pet/PET_SUM_SNDW_DCUS_NUS_W.htm)由121.6升至249.2万桶/日，炼厂投入由1717升至1748.3万桶/日，开工率98.2%。若其余项不变，净进口每天少11.83万桶（82.8÷7）就会吃掉商业原油累库，只有当周净进口增量的约9%。这个静态门槛不能当供需预测，储备变动和统计调整仍会改变结果。

[美湾轻质原油3:2:1裂解价差](https://www.eia.gov/todayinenergy/prices.php)22日21.28美元/桶，日降2.4%，是扣除炼制费用前的毛差。[国内行情转录](https://finance.sina.com.cn/money/future/fmnews/2026-12-24/doc-inkfevhr7043560.shtml)23日美油、布油近月相对第三月（2月减4月）仍升水1.90、4.09美元/桶，分别收窄0.59、0.73。伊朗风险暂缓与[伊拉克近海油轮遇袭报道](https://www.reuters.com/business/energy/oil-prices-drop-supply-fears-recede-after-trump-rules-out-immediate-iran-action-2026-12-24/)并存。运输受阻若未造成装运量下降，不宜追地缘溢价。反过来，近月仍贵、商业累库很容易逆转，也不宜把油价一日下跌外推成持续通缩。

### 内地股指与波动率

**中证1000相对强，但远未收复前五日失地。** 北京24日15时，[指数](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/index_daily/trade_date=2026-12-24/part-fbeaa4e0ae6144c75a5a.parquet)和[各月期指](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)取至15:48，[基差](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_basis_spread/trade_date=2026-12-24/part-2eafcbd770039b63c814.parquet)为期货收盘减现货。[商品仓同批中金所明细](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/index_derivatives/latest.json)16个月份的收、结、量、仓与权益仓逐项一致，只计一次。

| 现货及2027年1月期货 | 现货点 | 日／五日 % | 期指收／结 | 基差点 | 近月量／仓，手 | 近月／四月合计增仓，手 |
|---|---:|---:|---:|---:|---:|---:|
| 上证50 IH2701 | 2759.22 | -0.196 / -0.47 | 2742.6 / 2743.6 | -16.62 | 10395 / 22226 | +409 / +1333 |
| 沪深300 IF2701 | 3929.50 | +0.001 / -1.58 | 3907 / 3909.4 | -22.50 | 23034 / 62187 | -2290 / -4513 |
| 中证500 IC2701 | 6411.65 | +0.548 / -1.91 | 6368.6 / 6370.6 | -43.05 | 23784 / 60631 | -2800 / -11177 |
| 中证1000 IM2701 | 6064.37 | +1.168 / -2.24 | 6019 / 6023 | -45.37 | 58896 / 110309 | -6946 / -26619 |

[1月15日到期Wind年化隐波](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/analysis/option_expiries/trade_date=2026-12-24/part-ad5cadb6a6ba5956996f.parquet)取最近现货的有效购沽配对均值，和[23日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/analysis/option_expiries/trade_date=2026-12-23/part-f4952ff721204bc316a4.parquet)、[17日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/analysis/option_expiries/trade_date=2026-12-17/part-00863a1a7bbad7eaad19.parquet)比较，变化与偏斜为波动率百分点。两翼各距±0.25不超过0.05，RR为购减沽，BF为两翼均值减平值。

| 对应期指／期权 | 平值执行价／IV | 日／五日变化 | 购／沽执行价 | 实测Δ | RR / BF |
|---|---:|---:|---:|---:|---:|
| IH / HO | 2750 / 10.610% | -0.940 / -1.440 | 2800 / 2700 | +0.2401 / -0.2712 | +0.01 / +0.505 |
| IF / IO | 3950 / 14.855% | -0.400 / -1.440 | 4000 / 3800 | +0.2769 / -0.2260 | -0.49 / +0.470 |
| IM / MO | 6100 / 28.590% | -1.970 / -0.820 | 6300 / 5700 | +0.2693 / -0.2346 | -4.19 / +1.535 |

中证500期指IC没有同标的的上述期权，500ETF期权还受跟踪和分红影响。隐波回落说明保护变便宜，不能单凭它确认上涨。四类近月仍有贴水，靠期货抢跑的解释较弱。

### 人民币利率及融资条件

[国债期货24日收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/treasury_futures/latest.json)对[23日](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/treasury_futures/snapshots/2026-12-23.json)与[17日](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/treasury_futures/snapshots/2026-12-17.json)固定2027年3月合约，每百元面值净价点数。四类周线全跌，日内分化集中在长端。十年合约对昨收小升，对昨结持平。

| 国债合约 | 收盘 | 日／五日点差 | 收对昨结 | 全月增仓，手 |
|---|---:|---:|---:|---:|
| TS2703，2年 | 102.820 | +0.004 / -0.088 | +0.002 | -820 |
| TF2703，5年 | 107.090 | +0.010 / -0.215 | +0.010 | +797 |
| T2703，10年 | 110.530 | +0.015 / -0.250 | +0.000 | -4555 |
| TL2703，30年 | 119.450 | -0.100 / -0.360 | -0.140 | -661 |

没有同步最便宜可交割券、转换因子与每基点价值，不能按上表直接配平曲线。[回购日值](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/funding/latest.json)源日23日，各组按隔夜、7日、14日排列，对22日和[16日](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/funding/snapshots/2026-12-16.json)。DR为存款类机构银行间质押加权，R为银行间质押加权，GC与深市用交易所收盘报价。

| 市场 | 年率 % | 日差 bp | 五日差 bp |
|---|---:|---:|---:|
| DR | 1.2232 / 1.2562 / 1.3548 | +1.12 / -1.21 / -0.69 | -4.17 / -2.78 / +5.72 |
| R | 1.2552 / 1.3283 / 1.5375 | -0.43 / -0.33 / +5.97 | -3.21 / +1.14 / +21.37 |
| GC | 1.4600 / 1.3750 / 1.3850 | +33.00 / +7.50 / +1.00 | +42.00 / +15.00 / +11.50 |
| SZ_R | 1.4250 / 1.3750 / 1.3650 | +32.00 / +7.50 / +1.00 | +40.00 / +12.50 / +13.00 |

23日R减DR的14天价差18.27bp，一周扩大15.65bp。[24日15:30末根五分钟](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/funding/intraday/latest.json)沪市1/7/14日为1.350/1.455/1.400%，深市1.320/1.435/1.385%。与23日收盘相比，末笔隔夜更低、七天更高，跨年的14天银行间融资溢价另看前一日加权值。没有把今日末笔当银行间定盘或央行净投放。人民币走强和外部尾部风险缓和可以解释部分风险修复，但长债和跨年融资尚不支持宽松驱动的全面加杠杆。

## 3. 当前定价与关键分歧

**中美延长经贸安排，能支撑到哪一步？** [商务部12:24](https://www.mofcom.gov.cn/xwfb/rcxwfb/art/2026/art_ad459360529c4a17ac03431e17383c3c.html)及[13:00说明](https://www.mofcom.gov.cn/xwfb/xwfyrth/art/2026/art_ea05399281f4491ca83e45098ee11663.html)确认《中美吉隆坡经贸磋商联合安排》相关安排从2027年1月10日延至7月10日。[路透](https://www.reuters.com/world/china/global-markets-update-1-2026-12-24/)已报道美方当地23日表态。按[港交所半日市规则](https://www.hkex.com.hk/Services/Trading-hours-and-Severe-Weather-Arrangements/Trading-Hours/Securities-Market?sc_lang=en)，香港最迟12:10收盘，离岸人民币早盘也已有反应，内地午后才有一整段消化中方原文的时间。把港股、人民币、中方确认算成三条新利好会夸大胜算。延期压低的是近期政策突变风险，公告没有给出芯片许可或新增订单数字。若后续限制仍收紧，或离岸报价回到前日6.7091附近而出口链相对强度消失，就撤回外需改善的解释。反过来，离岸坚挺且实际订单改善，才有理由把一次风险缓释上调为盈利修复。

**油跌足够买长债吗？** [BEA 12月23日](https://bea.gov/news/2026/personal-income-and-outlays-november-2026)报11月总、核心PCE价格环比+0.1%、+0.2%，同比仍为3.8%、3.4%。[路透转述CME FedWatch](https://www.reuters.com/world/india/gold-lacklustre-sticky-inflation-reinforces-fed-rate-hike-bets-2026-12-24/)明年1月加息概率由数据前83%升至85%，若只比较不变与加25bp，新增定价仅0.5bp。美国5年通胀补偿一周升11bp、10年升8bp，原油下跌当天两者仍升。油价下降尚未传导为中长期贴现率下降。[Kim–Wright十年零息期限溢价](https://fred.stlouisfed.org/series/THREEFYTP10)至18日为87.79bp，16日82.47bp，可说明持有久期的额外风险，却无法替23日收益率变动作归因。

多头最有力的证据是[22日20年券投标倍数2.80、23日五年通胀保值债续发240亿美元，实际中标收益率2.712%、投标倍数2.62](https://www.insiderfinance.io/treasury-auction-schedule)。但没有发行前同券报价，投标倍数本身不能证明买家愿意主动压低收益率。未来一周还有1830亿美元2、5、7年固定利率新券供给，风险在拍卖折价能否传到长端。

### 剔除股票风险后，现金买一股美国长债ETF仍输给空仓

[iShares 20年以上美国国债ETF（TLT）](https://www.ishares.com/us/products/239454/ishares-20)截至22日持美债99.96%，20年以上占99.57%，有效久期14.82年。以[12月23日纳斯达克常规收盘79.88美元、16:58盘后79.93美元](https://chartexchange.com/symbol/nasdaq-tlt/historical)分别估算。12月16日至23日从81.64跌至79.88，加回18日除息0.325641，持有回报仍为−1.76%。油价回落、假期回补可推动反弹，但收益率曲线陡化时，短债走强也可能伴随长债继续下跌。

只比较一个常规交易日，**放弃这笔多单**。按美东24日[09:30开盘](https://www.nasdaq.com/docs/nasdaq-global-trading-hours-faqs-for-issuers#page=1)至12:50（北京22:30至25日01:50），预留10分钟避开[提前收盘](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-79)。取18日收盘80.34作回补目标、23日低点79.61作认错价。由79.93到目标需涨0.41美元，几乎用尽上日0.44美元振幅，按久期一阶估算需长端平行下移约3.46bp。没有足够证据支持半天内走完这段。

| 1股情景，美元 | 到80.34净利 | 到79.61净损 | 盈亏比 | 仅两态保本胜率 |
|---|---:|---:|---:|---:|
| 79.88常规参考 | 0.4187 | 0.3113 | 1.34 | 42.65% |
| 79.93盘后参考 | 0.3687 | 0.3613 | 1.02 | 49.50% |
| 先越过23日高点80.05，再假设80.06能买到 | 0.2387 | 0.4913 | 0.49 | 67.30% |

一股全额美元现金，无借贷或追加保证金。按往返佣金与价差滑点各0.02美元的低费假设，加[1个月美债4.35%](https://globalcharts.com/markets/bonds/)按200分钟占全年365天比例折算的机会成本，合计0.0413美元。未触价到时按成交价退出，原价退出亏0.0413，从79.93跳跌2%并越过认错价则亏1.64，极端损失可及全部本金和费用。以上不含换汇，美元对人民币跌1%对约80美元本金的影响已超过目标。两态门槛不代表实测胜率。

等突破可避开直接跌破前低时的约0.36美元损失，若提前上涨再按80.06买到则比79.93少赚0.13美元。要让净利至少覆盖计划净损，买价最多79.9337，往返费滑翻倍就降至79.8937，突破后追价的交集为空。即使放宽到24、28、29日三个交易日并于29日收市前退出，按约五个自然日机会成本、无新增分红的情景，79.93对应净赚0.322或亏0.408，仍仅0.79倍。只有长端与通胀补偿同步回落，且回踩后上行空间足够，才值得重新估算。上述历史价格都不视为已成交。

## 4. 统一机会榜

**空仓优先。** 只列一个有条件的相对交易。按已知收盘给投资吸引力打分，未来价不另混排。

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| A1 | IM2701 多1；IF2701 空1 | IM2701=6019点×200@2026-12-24 15:00收盘；IF2701=3907点×300@2026-12-24 15:00收盘 | 12月25日日内 | 16/8/10/8/8=50 | 非商品/低 | 待触发 | 【A1｜触发12月25日09:30至10:30买入价差先到143.1至146.8、随后首次上穿146.8落在149以内且整组往返不超1700元；撤销此前或同时跌破143.1或达到186.2、首穿不合格、失去同步、条款不符或到10:30】 |

五项按逻辑、赔率、催化、价格与期限、拥挤及技术分别给分。现货相对优势经得起换名单，海外科技和汇率只降低部分外需风险。现价的净赔率不足一倍，政策确认前已反弹，换成两日窗口后优势不稳，总持仓也不能辨识哪边急于退出，故不追价。

**拿掉中国股票后最强的不同驱动是美债长端回补。** 同取下一场日内交易、以计划损失为一单位，TLT按盘后参考能赚1.02单位，优于直接按收盘配对的0.51，但通胀补偿没有响应油价下跌，24日又是短场。国内价差按148假设可得1.10单位，还有现货行业内相对强度支撑。若长端利率和通胀补偿联降且TLT仍低于第3章成本界限，排序可能反转。若只剩午后高点的空间，国内配对也不合算。两组均可能在实际利率跳升、成长股估值收缩时受损，不能视为互保。另一个组合风险是政策意外。一旦储备采购加码同时金融权重领涨，农产品空头与小盘相对大盘多头可能同亏。无共同风险预算，不假定可叠加。

## 5. 最多三张完整研究／交易卡

市场已经给了中证1000相对修复的价格，却没有给普遍反弹的广度。我的分歧在于这次修复能否再走一天。最不利的解释是昨天跌得多的股票今天短暂回补，明天沪深300接棒。用历史相同起点先检验为什么值得研究，盘中只按可承受的价格决定。

**为什么配对。** 从[Wind历史分区](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/partitions.parquet)和[12月增量](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/manifest.json)按日配对，2024-01-02至2026-12-24共722天，仅用前收已知且有次日的720个中间日。按收盘重算中证1000减沪深300日收益，至少领先1个百分点的107次中，前后两日四个IM代码相同且当日总持仓下降51次，非减仓50次，换合约6次剔除。逐日选距最后交易日不少于7个自然日的最近月，固定到下一日开盘至收盘，按ΔIM−1.5ΔIF看毛点数。示例见[首例现货](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/index_daily/trade_date=2024-01-25/part-00000.parquet)、[首例合约](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2024-01-25/part-00000.parquet)、[次日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2024-01-26/part-00000.parquet)及[末例现货](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/index_daily/trade_date=2026-11-27/part-00000.parquet)、[合约](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-27/part-00000.parquet)、[结果](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-30/part-00000.parquet)。历史基础包12月1日回采，供本截点条件对照，不能证明过去实时可见，更没有验证盘中顺序成交。

| 同样本改一个条件 | 次数 | 多IM均值，点 | 配对均值，折IM点 | 对今天的影响 |
|---|---:|---:|---:|---|
| 领先≥1点且减仓 | 51 | +9.76 | +16.72 | 扣8.5后27次为正 |
| 四月合计不降 | 50 | +1.1 | −1.2 | 只有强势还不够 |
| 同为减仓但只看领先1至不足1.25点 | 22 | +3.51 | +8.40 | 今天+1.167在内，已不够付费 |
| 减仓且可比近月基差变小，领先≥1点 | 24 | −4.09 | +16.85 | 去最大盈利后配对仅+6.7 |

最后一行逐日各取剩余至少7天的最近月，剔除与前日所选合约不同的5次，再取期货收盘减现货的点数下降者。它包含升水收窄。

51次配对毛均值分年为+10.68、+19.11、+21.88点，换成两腿各自在同样期限限制下当日成交最大的月份（可不同月）为+17.85点。把门槛降到0.75个百分点，75次只剩+9.66点。全组样本标准差71.94点，最大一笔来自[2024-10-08](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2024-10-08/part-00000.parquet)两腿同跌，−161.4−1.5×(−273.8)＝+249.3。去掉它仍有12.07点，2024单年却变负。阈值是尺度测试，样本相互依赖，不能把历史平均当明天的期望收益。

**换起点甚至会改变工具选择。** 据[12月22日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/index_daily/trade_date=2026-12-22/part-1ac3be613721ad8d3d97.parquet)与[24日现货](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/index_daily/trade_date=2026-12-24/part-fbeaa4e0ae6144c75a5a.parquet)，两日复合1000仍落后300约0.43个百分点。51次再取两日仍落后只余10次，单多IM次日毛均+13.3点，配对+1.6点、中位−0.55，费后4次正。故不在开盘盲配。配对只用于剥离共同涨跌的一部分。若固定次日退出为今收加1.6点的160.1，入场由158.5降至148，净额才从−1380转到+720元。回落也可能把退出价一起拉低，若跟跌超过3.6点，优势又消失。先止住相对跌势才承担该风险。这也是纯多不入榜、配对只列低确信度条件价格的原因。

**【A1】只承担相对价格风险，仍有方向残差。** [24日同标签五分钟收盘](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_intraday_5m/trade_date=2026-12-24/part-77a1f18a0d4a4fe16bef.parquet)的 S 在10:50为186.2、11:30为146.8、13:05为143.1，午后高177.3。[23日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_intraday_5m/trade_date=2026-12-23/part-e91f20fca7ef7c2f7290.parquet)高186.6，[22日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_intraday_5m/trade_date=2026-12-22/part-ad2af618ea6947206e99.parquet)收195.8。目标取连续两天都到过的上沿，失效取今天早盘第二段整理的129.4。前述收盘组合仅标位置，不能证明同步盘口。

| 项目 | 一组首笔，人民币 |
|---|---|
| 工具与时钟 | 多IM2701一手、空IF2701一手。[收盘／结算](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)6019／6023、3907／3909.4。[中金所日历转登](https://www.citicsf.com/e-futures/content/000509/819778)、[IM合约](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf)、[IF参数](https://fee.suiqierdong.com/cffex/if/)，无夜盘，北京12月25日09:30启动，11:30至13:00休市，14:55主动平仓 |
| 入场与撤销 | 只按【A1】。逐次比较同交易所时标、可满足各一手的IM卖一减1.5倍IF买一，须先回试再收复。条款包括两腿的乘数、最小跳动、合法时段、费率预算与限价可交易性。全程监测，撤销优先，首穿失败不重试。两腿同时限价，未成撤单，单边成即撤余单、平裸腿 |
| 退出 | 持有时改看反向可平价差，即IM买一减1.5倍IF卖一，到186.2止盈，至129.4或以下止损，先到先平。失去同步立即按可用报价降至零。全程不加仓 |
| 成本 | [中银国际期货12月16日费表](https://www.bocifco.com/newsinfo.aspx?cid=7&id=49925)按开万0.92、平今万2.99，参考合计929元。两腿每跳40、60元，各往返合计另留4跳共400元，余371元留给资金占用、两腿错时与费用变化，总预算1700元即8.5点。日内无展期，开仓前以当时报价和费率估算，实际退出成本可超预算 |

盈亏＝200×(平仓S−开仓S)−1700。下表假定两腿完成，以同一组在两个价位算，时间退出价用158.5举例，非预测。

| 入场S | 至186.2 | 至129.4 | 时间退出 | 净盈亏比 | 两态保本胜率 |
|---|---:|---:|---:|---:|---:|
| 158.5收盘标尺 | +3840 | −7520 | −1700 | 0.51 | 66.2% |
| 148，假定6010及3908 | +5940 | −5420 | +400 | 1.10 | 47.7% |
| 149，价格上界 | +5740 | −5620 | +200 | 1.02 | 49.5% |

固定IF在3908，IM先6007再6010，S从145到148，交集可达。随后IM至6048.2或5991.4，对应目标或止损。IM涨10、IF涨9也会净亏2400元。若没有回试直接走到177.3，按158.5假设进场的机会损失为18.8×200−1700，不把隔夜跳空算可得。反面是直接回到143.1会先亏4780元。再等到177.3才追，只剩80元。**净赚至少等于计划净亏的上限是149.3**，即两端中点减8.5。成本多400元，上限147.3。若只给午后高，原成本下上限144.85，收复后已没有空间。这是最脆弱假设，小幅优势不足以接第二次。两态门槛不预测胜率，午休跳空或提前平仓另计。

按结算名义合计237.742万元，[IM费率样本](https://fee.suiqierdong.com/cffex/im/)及IF参数所列12%仅供比照，保守按双边毛额14%假设占33.28万元，不预支组合减免。IM名义多约3.1万元，波动敏感度也不相等。价差跳低50点亏11700元。按双腿反向各动10%、第二天各再动10%的假设，参考一日损失约23.94万元、两日约47.69万元含成本，实际涨跌停及调保依届时结算和规则。锁板时可能追保、无法日内离场，单腿风险高于表中计划。

同样一日，单买IM以6019到6077.8或5992，往返800元，净赚10960或亏6200，表面1.77倍更优，但在贴水转弱子样本它连费用前都为负。若IF补涨，配对会落后甚至亏损。空仓两端均为零。

## 6. 黄金专题

**高实际利率压制金融买盘，但还不能据此做空黄金。** 二月金在纽约结算后反弹约1.50%，同期能核实的前一日美国实际利率仍达2.86%。人民币又先走强，内外做多的收益会不同。[路透12月24日14:48](https://www.reuters.com/world/india/gold-lacklustre-sticky-inflation-reinforces-fed-rate-hike-bets-2026-12-24/)二月金3672.90美元，与11时附近离岸6.6945粗算约790.5元/克（每金衡盎司31.1035克）。[沪金AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/latest.json)15时收788.42，结780.50。报价不同步且交割地、品质、汇率和持有成本未配齐，约2元差不能交易。

- **官方需求慢，基金需求集中。** [外汇局12月7日储备表](https://www.safe.gov.cn/en/file/file/20261207/98745280e8cf40f4a831a96e7230f13b.pdf?n=pdf)中国黄金10月至11月从7830增至7894万盎司，增约19.9吨。[世界黄金协会12月8日](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)11月全球实物支持ETF减21吨。两者量级相近，统计主体、渠道与结算不同，不能相抵求市场净需求。
- **有新买盘，广度存疑。** [协会21日周报第16页](https://www.gold.org/download/file/21490/WMM_21_Dec_2026_Twice_the_fun.pdf)截至18日一周流入5.359亿美元、需求4.2吨，但SPDR Gold Shares单只6.523亿美元，拿掉它余下净流出1.164亿美元。完整报送82/204只、覆盖资产74.3%。[CFTC编号088691，仅期货](https://www.cftc.gov/dea/futures/other_lf.htm)21日管理资金129294多减23643空，净105651张，较16日少1259张。依[12月14日改版通知](https://www.cftc.gov/PressRoom/PressReleases/9336-26)周一数据周三公布，对应北京24日04:30，不能解释24日盘中谁买。
- **成本对双向都不友好。** [沪金二月1月25日到期期权](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/options/latest_shards/2026-12-24/SHFE/AU.json.gz)784购沽收23.52和19.18元/克，IV 23.01%和23.09%，824购与744沽的Δ为+0.2728、−0.2042，购减沽−1.45个百分点，仅在0.05容差下合格。[同月20日结算实现波动](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/report_input_latest.json)16.50%，年度化差6.55点，不能直接兑现。若后续实际利率降而基金流入扩至多只，做多理由增强。反过来，美元持续走强且新增申购消失才重评空头。

三至六个月要押政策可信度受损，看涨价差比裸多更能约束预算，但付出的净权利金必须低于预期可兑现的行权价差，且仍会损失时间价值。没有核到该期限同步两腿报价，不拿上面一个月的IV代填。[CME微型黄金MGC](https://www.cmegroup.com/education/courses/understanding-micro-futures-contracts-at-cme-group/micro-gold-and-silver-futures/micro-gold-and-micro-silver-futures-product-overview?hideAddThisExt=y&hideFooter=y&hideHeader=y&hideRightRail=y&hideSubnav=y)每张10盎司，每盎司逆行100美元就亏1000美元，未取同期限买卖价，不作报价推荐。黄金看涨配长债看跌适合期限溢价上升而金价仍涨，若实际利率回落带动金债同涨，债券看跌腿会耗损。缺同期限权利金及对冲敏感度，不配手数。反向新空还暴露于官方买盘和突发避险，当前选空仓。

## 7. AI专题

**最值得追的差异是现金回收。** 英伟达的应收和库存增长没有吃掉全部新增利润。微软的经营现金也在增长，但现金购建支出增长更快。暂不把这个差异做成多空仓位，两家公司承担的投资风险和资本化时点不同。

下表为各公司最近可核的财季对上年同期，十亿美元，利润为GAAP净利润，末列按经营现金减现金购建重算，非统一会计定义。英伟达包含无形资产，微软取固定资产。两家公司财季相差约一个月，比较各自同比。

| 公司、披露日、季末 | 收入 | 营业利润 | 净利润 | 经营现金 | 现金购建 | 扣购建后 |
|---|---:|---:|---:|---:|---:|---:|
| [英伟达 NVDA，11月17日，10月25日止](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx) | 57.006→115.844 | 36.010→77.520 | 31.910→65.287 | 23.750→48.253 | 1.637→4.422 | 22.113→43.831 |
| [微软 MSFT，10月28日，9月30日止](https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast) | 77.673→92.279 | 37.961→45.915 | 27.747→36.629 | 45.057→58.000 | 19.394→39.367 | 25.663→18.633 |

**芯片的强项和隐性资本占用。** 英伟达数据中心季度收入107.6，毛利率74.8%，同比升1.4个百分点。净利润增33.377，应收和存货比去年同期多吸收12.469和3.325，应付改善4.647，其余调整净增2.273，得到经营现金增24.503。再扣购建增量2.785，现金余量增21.718。若连股权投资净买入也从现金余量中剔除，本季只余30.388，去年同期18.409，同比增长约65%，低于原口径98%。投资购买的是资产，不能直接记成经营损失，也不能假设均为客户融资。公司下一季收入指引130上下3%，不含中国数据中心计算收入，贸易安排延期本身不构成盈利上调。[11月12日管理层更替公告](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-CEO-Transition/)也给执行增加不确定性。

**云和软件要跨过什么门槛。** 微软Azure收入22.384升至33.165，贡献公司收入增量约74%。Microsoft 365商业云按公司调整口径增长18%。剔除OpenAI投资影响后净利润30.833升至36.422，增量5.589，账面增量中另有3.293来自投资影响变化。报表净利增8.882，折旧摊销等增3.597，投资及衍生品调整少4.138，其他经营现金项目合计增4.602。经营现金多12.943，购建多19.973，缺口7.030。要追平去年现金余量，固定购建需经营现金到65.030，或经营现金不动、购建降至32.337。[微软10月28日电话会](https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1)称资本开支45.2、融资租赁7.4，部分第三方交付延后。在建项目转付、租赁起算和现金支付不同步，不能把7.4直接再扣一次。若产能投放后利用率提升，现金余量会反转，现有缺口不等于云需求恶化。

**检查传导。** [博通12月9日四季报](https://www.sec.gov/Archives/edgar/data/1730168/000173016826000089/avgo-11012026x8kxex99.htm)AI半导体收入22.3，同比增长245%，定制计算和网络共享支出，不把整项当交换机收入。[阿斯麦10月14日](https://investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026)三季度销售117亿欧元，四季度指引142亿至152亿欧元，设备验收可以先于云端收费。[维谛10月28日](https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/default.aspx)三季度销售增61%、有机订单增逾100%，供电散热订单还有交付和收款风险。若软件收费放慢而这些订单继续扩张，更可能先挤压云厂商现金。若交付延误或取消蔓延，二线配套的经营杠杆也会反向放大。

[12月23日美东16时英伟达收140.81美元](https://stockanalysis.com/stocks/nvda/history/)、[微软收460.21美元](https://stockanalysis.com/stocks/msft/history/)。用当季摊薄每股2.70、4.92美元机械乘四，约13.0倍与23.4倍，不能当市场一致预期。若未来年化盈利各低20%，价格不变则升至16.3与29.2倍。若盈利不降而价格跌20%，才是单纯倍数收缩。前者的周期高点和股权波动、后者的回款滞后都可能让表面便宜失真。没有同日借券、对冲比与可验证的相对催化，放弃多芯片空云。没有核到同刻成分及权重可隔离这两类敞口的ETF，也不拿板块期权替代。

## 8. 中国股指与公司专题

**中午的政策确认没有制造今天的价格高点。** [现货五分钟](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/analysis/index_intraday_5m/trade_date=2026-12-24/part-c6a75ed5d838cab3292a.parquet)与[期货五分钟](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_intraday_5m/trade_date=2026-12-24/part-77a1f18a0d4a4fe16bef.parquet)均在中方确认前的10:50见中证1000和IM2701日高6100.74和6077.8。11:30、13:05、15:00，中证1000分别6037.22、6033.79、6064.37，沪深300为3921.38、3917.21、3929.50。午后相对涨幅约0.24个百分点。IM2701持仓从午前105981回到110309手，收盘仍低于昨收117255。下午有人重新承担风险，但没有证据证明其立场。使用的两个一月合约各48根完整，IH二月少一根，不外推到全部月份。

### 月份、持仓与价格

按[现货](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/index_daily/trade_date=2026-12-24/part-fbeaa4e0ae6144c75a5a.parquet)、[期货](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)收盘，列内次序均为1、3、5、20个交易日，对[23日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet)、[21日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_daily/trade_date=2026-12-21/part-1ce7968d62562ffeaf3d.parquet)、[17日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_daily/trade_date=2026-12-17/part-a7c6d05d2c7bb42df15d.parquet)、[11月26日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-26/part-00000.parquet)。现货用[23日现货](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/index_daily/trade_date=2026-12-23/part-12236ab44f1e8c19c398.parquet)、[21日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/index_daily/trade_date=2026-12-21/part-bf7a01518952a4e77f9e.parquet)、[17日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/index_daily/trade_date=2026-12-17/part-05744a7f42301cf2842c.parquet)及[11月26日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/index_daily/trade_date=2026-11-26/part-00000.parquet)。固定2027年1月和3月，从未拼接主连。基差变动为今日基差减起点，跨期为一月减三月。

| 品种 | 现货涨幅 % | 一月涨幅 % | 基差变化，点 | 跨期现值，点 | 跨期变化，点 |
|---|---|---|---|---:|---|
| IH | -0.20 / -0.25 / -0.47 / +0.20 | -0.39 / -0.54 / -0.33 / +1.95 | -5.38 / -7.84 / +4.02 / +46.89 | 36.2 | -1.80 / +0.40 / -6.60 / -4.00 |
| IF | +0.00 / -1.45 / -1.58 / +0.74 | -0.11 / -1.58 / -1.42 / +2.28 | -4.25 / -4.64 / +6.84 / +58.25 | 51.4 | -4.20 / +2.60 / -5.40 / +2.40 |
| IC | +0.55 / -2.44 / -1.91 / +9.35 | +0.52 / -2.62 / -2.02 / +11.12 | -1.95 / -11.05 / -6.44 / +89.08 | 108.8 | -0.40 / +14.00 / +4.40 / +10.60 |
| IM | +1.17 / -3.11 / -2.24 / +9.63 | +1.08 / -3.32 / -2.44 / +11.20 | -5.43 / -12.17 / -11.93 / +73.67 | 102.8 | -1.40 / +6.80 / -3.80 / +2.20 |

三月IM成交175163手，高于一月58896手。但三月IM减1.5倍三月IF今天收132.8，昨天66.8，上行66点，比一月少4.9点。若把同一组相对交易机械换远，需另估远月折价。只做近远月也会把风格判断换成融资、空头套保和分红预期，在一天内未必收敛。IM四个到期月分别减6946、479、16746、2448手，跨月没有等量增仓。[23日最近有效榜](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/cffex_member_positions/trade_date=2026-12-23/part-c7686ef7c03a07ec857d.parquet)一月多空前20分别增2894和1827手，有14席重合，今天的榜单[尚未披露完整](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/manifest.json)。

**多一手对空一手，留下的市场风险有多大。** [Wind 23日纳斯达克100指数](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/cross_asset/trade_date=2026-12-23/part-bd315a2933b468a4a152.parquet)收27865.04点，涨1.223%，24日15:47:35取得，按下一A股交易日对齐。[60期滚动相关](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/analysis/cross_asset_rolling_corr/trade_date=2026-12-24/part-97d9fca687f32727facf.parquet)对1000和300分别为0.078和0.077，[一周前](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/analysis/cross_asset_rolling_corr/trade_date=2026-12-17/part-1c06dadb8726606976e4.parquet)为0.088、0.096。美国科技反弹对挑哪条腿帮助很小。

用[11月26日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/index_daily/trade_date=2026-11-26/part-00000.parquet)以来20个现货日收益，1000与300的相关为0.912，[再前20日的基期](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/index_daily/trade_date=2026-10-29/part-00000.parquet)起前段为0.866。最近20日两者日波动2.67%和1.12%，1000对300的回归斜率约2.17。一比一接近名义匹配，仍明显偏多市场，也不等于期货日内最小方差配比。把IF空头增至两手作挑战，同样51个历史日按ΔIM−3ΔIF，均值23.68点，标准差114.57点。多一手IF费用按增900元计（费率约459元，四跳240，余量201），全组2600元即13点。剔除最大值660后毛均只10.96点，加上两日落后条件更变为−10.10点。相比之下，一比一去最大后12.07点尚能付8.5点。追求更低市场暴露会放大大盘突然补涨的损失，故不增加IF手数。

### 同一个下行偏斜，为什么能读出两个方向

[权益仓1766条Wind记录](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/options_surface/trade_date=2026-12-24/part-c86f63d72edcb6f721c2.parquet)含ETF，1577条有效IV。与商品仓[126条中金所期权原件](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/index_derivatives/latest.json)交集逐码核对，收盘、成交和持仓全部相等。商品仓结算原始零值均转缺，[盘口](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/index_derivatives/books/latest.json)无可靠时间。[当日模型](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/index_derivatives/radar_latest.json)与[23日及24日历史](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/index_derivatives/radar_history.json)同为separate_prices_v3、close。近月各14条，模型利率1.5%。后表中的Δ、平值和两翼都只用收盘，结算另空。

| 1月合约 | 模型远期 | 模型平值K，昨→今 | IV%，昨→今 | 今日购、沽候选Δ | 判断 |
|---|---:|---:|---:|---|---|
| HO2701 | 2744.70 | 2750不变 | 11.826→10.759 | 2800 +0.2399，2700 −0.2714 | RR +0.028、BF +0.513点 |
| IO2701 | 3909.96 | 3950不变 | 15.588→15.088 | 4000 +0.2775，3850 −0.3343 | 沽不合格，不报两项 |
| MO2701 | 6019.79 | 6000→6100 | 31.303→28.984 | 6400 +0.2007，5800 −0.3012 | 沽差0.0512，超限 |

商品仓的IV由收价反推，不能接在Wind序列后面。[Wind前一日逐腿](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/options_surface/trade_date=2026-12-23/part-53843192d78b4ffb01e2.parquet)对今日，MO平值固定6100从30.01%降至28.59%，近月仍比二月27.98%、三月27.115%高。购6300不变，沽从5600换到5700，滚动RR从−4.46变−4.19点。若固定今日的两腿，昨日Δ为+0.2438、−0.2871，仍合格，RR却从−3.52变−4.19。旧沽今天Δ仅−0.1811。保护相对变贵或变便宜取决于换腿，不能靠它判方向。[Wind按执行价汇总的总Gamma](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/analysis/option_strike_oi_gamma/trade_date=2026-12-24/part-cc9c8d7e205593802869.parquet)与商品仓近月样本峰值都在HO 2750、IO 4000、MO 6200。它们没有提供做市商净头寸，不能预测钉住或加速。

**替代工具的价格风险。** MO2701-C-6100收135.8点，每点100元，原始Wind IV 28.67%，用上述远期反解为29.168%。取Black-76、余22天变21天，预留佣金120元和滑点资金200元，按[期权费表](https://www.bocifco.com/newsinfo.aspx?cid=7&id=49925)和情景预算。一张在次日同一时刻的人民币净额如下，按收盘比较退出估值，不假设可在收盘后倒成交。

| 远期变动 | IV降3点 | IV不动 | IV升3点 |
|---|---:|---:|---:|
| −50点 | −4426 | −2785 | −1129 |
| 不变 | −2413 | −710 | +999 |
| +50点 | −141 | +1599 | +3339 |

看涨且看对50点也可能亏。初始权利金13580元，若留至到期，按同预算净额约为100×max(交割指数−6100，0)−13900。到期保本6239不能代替明日盈亏平衡。它只有单边上涨暴露，持仓同样无法隔离沪深300，因此不代替配对。

### 涨幅来自哪些公司

[广度](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/market_breadth/trade_date=2026-12-24/part-d5434910042db23b2ee1.parquet)由[昨日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/market_breadth/trade_date=2026-12-23/part-6d4708d26001555ba754.parquet)717/5575涨变为2943/5573。全A成交12058亿元，比昨天少8.58%。按[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/sector_rotation/trade_date=2026-12-24/part-749c3a66e60a495a72bc.parquet)31个行业10涨21跌。机械、汽车、计算机、电子是仅有涨幅超1%的四个行业。[24日成分与交易额](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/stock_daily/trade_date=2026-12-24/part-ebcb9bbeed3318d3af72.parquet)显示1000有270/323只相关成分上涨，在余下677只中，318只上涨，这318只占该组成交额的60.87%。若全数有效，明日后组至少339只上涨才把解释升级为扩散，仅作观察。行业是参与度分解，没有当日指数自由流通权重，不报精确贡献点数。

按[11日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)的成分标记，24日固定行情重算。1000调入、调出各100只，旧／留／新上涨590/1000、525/900、588/1000，上涨股成交占75.09%、76.99%、75.82%。300进出各30只，对应144/300、125/270、143/300和53.32%、52.46%、55.65%。两指标均不翻转。[总市值分组](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/radar_screen.json)最小1000只有386/996涨，与中证1000交集为零。最大300与沪深300重合258只。要表达今天的强势，不该买最小市值篮子。

[今日ETF](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/etf_flow/trade_date=2026-12-24/part-60570014292334a5486c.parquet)确认0/35，[两融](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/margin_financing/trade_date=2026-12-24/part-5814dc70fe152df38894.parquet)也不能证明今日流向。按[22日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/etf_flow/trade_date=2026-12-22/part-b92adfdd4ca87458bc08.parquet)至[23日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/etf_flow/trade_date=2026-12-23/part-6d2c8c6874ca4e734798.parquet)同代码份额差乘23日净值，35只样本估计净申购169.36亿元。沪深300五只+133.67亿元，去掉占绝对额92.2%的510310后变−12.12。中证1000五只−13.84，去掉占78.9%的512100后变+0.54。按源日确认且未见复权比例变化，优先于摘要上期可用零条，未排除全部折算事件。[23日融资](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/margin_financing/trade_date=2026-12-23/part-0091b2cd4d454a43cc4c.parquet)3898只买入减偿还−99.16亿元，较[22日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/margin_financing/trade_date=2026-12-22/part-cc0f69e8ec89e0cd23d1.parquet)3897共同样本余额少99.63亿元，独立市场两融余额22142.73亿元。数据更支持上期杠杆收缩，不能推出今天机构买卖。

**数据仓全量筛选，本轮核对原始行值。** [当批筛选](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/radar_stock_candidates.json)最晚取至15:48:26。八份明细5584行且代码唯一，剔停牌11，正成交、有效日收益中2943涨2383跌247平。市值可比5573，缺一级行业362。要求18日至24日五个交易日收益与17日至23日成交均值可算、日成交至少1亿元、行业与当日市值五分位可比，余2160只。对两组中位数同时跑赢或跑输至少5个百分点分别195与52只，各查成交最大者。以下仅核两家公司截至截点可见的三季报、相关更正及异动披露。财务数以人民币百万元计。

**绿的谐波。** [688017.SH 第435行](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/stock_rows/07.csv#L435)收333.60元、涨13.53%，超机械设备和最大市值组12.38、13.40个百分点，五日涨11.50%，成交额为前五日均值2.08倍。它在中证500。[10月31日三季报第1至3、6、9至12页](https://static.cninfo.com.cn/finalpage/2026-10-31/1225648782.PDF)和[11月3日更正公告](https://star.sse.com.cn/disclosure/listedinfo/announcement/c/new/2026-11-03/688017_20261103_17HT.pdf)显示更正针对股东表。公司解释工业机器人份额提升、具身智能业务放量，未拆清净售价与销量。

- 三季度收入242.33、归母51.97、扣非46.51。前三季收入406.65升至590.88，毛利148.83升至193.29，毛利率36.60%降到32.71%。归母93.67升至122.08，增量比毛利增量少16.05，包含期间费用、税及非经营等净影响。扣非104.68，差17.40，非经常项目中金融资产相关税前15.38、政府补助4.54。不能全按减速器利润资本化。
- 经营净现金110.27降至−71.32。销售回款增70.50、其他经营流入减79.36、采购和人工多付108.49和61.77，其余净减约2.47。期末应收与存货较年初多107.07、141.94。现金购建140.96，扣后约−212.28。三季报第3页进一步解释，销售收取的银行承兑汇票背书用于购置长期资产，经营性应付款则开票结算，到期兑付压低经营现金。现金购建未覆盖所有投资，不能把经营现金下滑全判成客户拖欠，也不能再把同一张汇票当现金投资重复扣除。以市值611.59亿元、假定能给50倍年利润作压力尺，需要归母12.23亿元，约为本季度乘四的5.9倍。倍数只是检验，不是目标。等新增交付能同时带回毛利率和现金，才重看直接持有。

**常山北明。** [000158.SZ 第59行](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/stock_rows/01.csv#L59)收18.43元，跌5.05%，低于计算机和同市值组6.28、5.18个百分点，五日仍涨0.16%，成交倍数0.93。[12月18日证券时报所载公告2026-052](https://epaper.stcn.com/att/202612/18/ZQ18B014-XM-ZN_eBook.pdf#page=1)只确认15日至17日异常波动和截至披露日的自查结果，不能解释今天下跌。[10月28日三季报第2、3、7至9页](https://static.cninfo.com.cn/finalpage/2026-10-28/1225628746.PDF)披露部分集成和软件项目尚待调试验收，存货较年初多496.95。报表第3页还把预付款增加739.43归于在手订单带动采购，应付票据同时增加459.81，部分采购由供应链融资承接。

- 三季度收入1609.76、归母−41.34、扣非−45.53。前三季收入5124.52增至5307.25，毛利增56.68到626.70，其他收益少43.92，余下费用、税与少数股东等合计拖累约12.15，归母从−155.35变−154.74。扣非−167.08，非经常净额12.34，其中搬迁补助税前11.82。
- 经营净现金由−1077.02变−1754.73。销售回款少1089.61，采购少付200.13，其他经营收付净改善145.30，其余净改善约66.48，仍不足抵消。现金购建1006.99降至107.47，扣后现金缺口反而收窄约222。若验收带来集中回款，这正是做空会受伤的地方。按市值294.63亿元、假设30倍测试，年利润须9.82亿元，尚无持续盈利锚。

两家公司均非中证1000成分，不能拿两只极端股替代股指信号。直接持有分别押扩产回款与验收扭亏，行业ETF会稀释特定订单回报，期指也不覆盖特定现金流风险。未核到足以改变上述桥接的新增业绩数字或可锁定的融券成本，两只均不立项。

## 9. 未来24小时／7天风险与下一窗口地图

**今晚美股交易日短，明日内地开市时美国、香港都缺少常规交易确认。** 以下均为北京时间，冬令时纽约慢13小时、芝加哥慢14小时、伦敦慢8小时，东京快1小时。初请失业金已由[美国劳工部在23日发布](https://www.dol.gov/index.php/newsroom/releases/ETA?lang=zh-hans)，截至19日当周18.1万人，和上周持平，今晚不重复等待。

| 北京时间 | 事件、交易窗口及应对 |
|---|---|
| 12/24 15:59至12/25 06:00 | 纽约24日02:59，[纳斯达克隔夜段](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-72)还剩56分钟，北京16:55结束并撤单，[17:00起盘前](https://www.nasdaq.com/docs/nasdaq-global-trading-hours-faqs-for-issuers#page=1)。[常规时段22:30至次日02:00，盘后至06:00](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-79)。23:00有[4周及8周国库券投标截止](https://www.insiderfinance.io/treasury-auction-schedule)，短券利率抬高只提示短期资金压力。夜间流动性不足时不追动量。 |
| 12/25 01:30—03:00 | [CME黄金01:30、能源02:30提前结算](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/christmas-holiday-settlement-times-2026.pdf#page=1)，[美油与黄金电子盘02:45收](https://www.gameoffutures.com/is-the-futures-market-open/christmas-2026/)，[ICE布油02:28—02:30结算、03:00收](https://www.ice.com/publicdocs/Trading_Schedule.pdf#page=9)。[SIFMA建议美债03:00收](https://www.sifma.org/news/press-releases/sifma-fixed-income-market-close-recommendations-in-the-u-s-the-u-k-and-japan-for-the-christmas-day-and-u-k-boxing-day-holidays-2026)，非强制停市。若再传油轮遇袭，先看实物流和近远月，不追单一头条。 |
| 12/25 07:30起 | [东京区部12月CPI初值](https://www.stat.go.jp/english/data/cpi/1582.html)于[日本08:30](https://www.stat.go.jp/english/data/cpi/1585.html)公布。若通胀升温伴日元急升，警惕融资交易回撤。按[沪市日历](https://www.sse.com.cn/disclosure/announcement/general/c/c_20251222_10802507.shtml)及[时段](https://one.sse.com.cn/onething/gptz/)，09:15开始集合竞价，09:30连续交易。[中金所日历转引](https://www.citicsf.com/e-futures/content/000509/819778)及[股指品种时段](https://www.cjfco.com.cn/main/a/20220720/44325.shtml)对应09:25起集合、09:30—11:30及13:00—15:00连续交易，今晚没有股指夜盘。盘中确认信号仅按确认后报价评估。 |
| 12/27 09:30至12/28上午 | 周日公布[中国工业经济效益](https://jh.gov.cn/jhtjj/0200/202601/43cd5223eef946809030e3f4a71a0a87.shtml)，关注利润与收入能否同升。28日07:00[芝商所油金重开](https://www.gameoffutures.com/is-the-futures-market-open/christmas-2026/)，07:50[日本央行意见摘要](https://www.boj.or.jp/en/mopo/mpmsche_minu/m_ref/mref250731a.pdf#page=1)，若加息倾向强化并推升长端，降低长久期反弹预期。[港股25日休市、28日恢复](https://www.hkex.com.hk/-/media/HKEX-Market/Services/Circulars-and-Notices/Participant-and-Members-Circulars/SEHK/2025/ce_SEHK_CT_075_2025.pdf#page=2)，09:30起看香港与内地出口股能否相互印证。 |
| 12/29 00:30、02:00，12/30 02:00 | 对应美东28日11:30、13:00及29日13:00。[财政部暂定日历](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ32026.pdf#page=3)核拍卖日，[公告数据转录](https://www.insiderfinance.io/treasury-auction-schedule)核2年690亿、5年700亿、7年440亿美元。若中标收益率高于发行前同券收益率且长债价格跟跌，放弃抢反弹。若低于发行前收益率，仍需检验剩余价差。 |
| 12/30 23:30至12/31 09:30 | 30日23:30 [EIA周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)看净进口及商业原油是否共同回落。[布油2月合约伦敦30日最后交易](https://www.ice.com/products/219/brent-crude-futures/expiry)，换月比较固定月份。31日03:00[美联储纪要](https://www.federalreserve.gov/newsevents/2026-december.htm)关注进一步收紧的条件，已知加息不算新信息。09:30[中国PMI](https://jh.gov.cn/jhtjj/0200/202601/43cd5223eef946809030e3f4a71a0a87.shtml)看新出口订单是否跟随政策风险下降，若仅生产改善，暂不提高外需兑现预期。 |

美国当地25日休市，[纳斯达克](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-79)27日21时即北京28日10时重启隔夜交易，常规开盘仍为北京28日22:30。在[英伟达活动页](https://investor.nvidia.com/events-and-presentations/events-and-presentations/default.aspx)未核到未来七天新的业绩发布时间，芯片出口规则以正式文本的适用范围为准。

## 10. 最终行动四行

A. 继续空仓，可能错过【A1】相对修复，但按收盘追入只剩0.51倍净盈亏比。  
B. 【A1】只处理首笔，满足条件才试一组日内配对，不加仓。  
C. 25日收盘看四个强行业之外的中证1000成分是否多数上涨，用来检验扩散。  
D. 回避追涨长债和单买近月指数看涨期权，前者缺利率配合，后者可能被波动回落抵消。
