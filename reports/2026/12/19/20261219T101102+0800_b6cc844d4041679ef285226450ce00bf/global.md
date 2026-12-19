# 全球 Radar｜等 20 年美债拍卖，不押整条收益率曲线

北京时间信息截点：2026-12-19 10:05（锁至 10:05:46）。权益数据仓 `d58f861bab227e6ed94448fbb331cb0598d5e5f8`，商品数据仓 `64d30240868fd4710a7bd513c1725624373a648b`；均用截点已见版本。各市场使用其本地实际时点。

## 1. 结论

继续空仓。最值得等的是 12 月 22 日美债 20 年期续发：若 20 年券被供给压得比两翼便宜，而且拍卖后其相对强弱有独立修复，可以只研究曲线，不押全体利率下行。目前拟合曲线的折价只有 23.5bp，离有净赔率的假设区间尚远；还没有同交割三腿价格，不是等待必然入场。不同驱动下，SJT 停派纪要反而提供一个可以算清的分红门槛，但其股票不是天然气现货的替代。

## 2. 全球仪表盘

| 市场及本地时点 | 参考价 | 该读数支持什么 |
|---|---|---|
| 美国国债 12/18 2/5/10/20/30 年财政部拟合 | 4.81/4.82/4.98/5.41/5.37% | 2s10s 17bp、10s30s 39bp；周变化 +3/+1bp |
| 美国 10 年实际／通胀补偿 | 2.84%／2.14% | 同日名义减通胀补偿，实际约比 12/11 高 5bp |
| 纽约美股 12/18 | 标普 7301.33 +1.46%；纳指综合 24888.18 +1.92% | 度量价格，不当作跨资产风险已一致下降 |
| 东京同窗 17:00 | USDJPY 161.14，EURUSD 1.0724，EURJPY 172.81 | 纽约 USDJPY 后段约 161.68，不能拼为东京收盘 |
| 美元／CNH | DXY 纽约盘内参考高 106.327；USD/CNH 纽约 16:59:57 参考 6.71222 | 均不是统一官方收盘或同一时刻 |
| 12/18 纽约油、黄金 | WTI 81.25、Brent 90.02 美元/桶；现货金报道时点 3656.01 美元/盎司 | WTI −0.26、Brent +0.36、金 −1.05%；两油月份不同，不构成同月差 |
| 国内 12/18 现货与债 | 上证50 +0.373%、中证1000 −1.178%；T2703 110.615、TL2703 119.14；DR007 1.2914% | 长债下跌和银行间回购持平并存，不是银行间资金普遍收紧 |

[财政部曲线](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_=&type=daily_treasury_yield_curve) · [通胀补偿](https://fred.stlouisfed.org/series/T10YIE) · [日银汇率](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261218.pdf) · [纽约盘观察](https://www.newsquawk.com/headlines/us-market-wrap-stocks-continue-to-rebound-while-dollar-jumps-on-quad-witching) · [CNH](https://massive.com/quote/forex/usd-cnh) · [美股收盘](https://apnews.com/article/d4b680a5fa081093dd08a4b022ae55ac) · [油、金](https://www.reuters.com/world/china/global-markets-global-markets-2026-12-18/) · [A股](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json) · [国债期货](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/treasury_futures/part-001.json) · [回购](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/funding/part-001.json)。[ICE 高收益 OAS](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)最近可核 12/17 371bp，与周五股价不同步；VIX 供应商 12/18 收 17.39、降 2.99 点，不当周五融资改善证据。[ICE 延时](https://www.ice.com/products/219/brent-crude-futures/data?marketid=5049357) 12 月 18 日 19:57 GMT 展示布伦特 2/3/4 月最后成交 90.270/88.000/85.900，近差 +2.270/+2.100 美元/桶，不是同步可成交双边；[WTI 1月](https://www.cmegroup.com/markets/energy/crude-oil/light-sweet-crude/calendar) 12/21 最后交易与布伦特 2 月不同期。

## 3. 当前定价与关键分歧

**20 年并未出现相对恐慌。** 用相同财政部曲线算 D＝20Y−(10Y+30Y)/2，12 月 11 日 23bp、17 日 22.5bp、18 日 23.5bp；虽 20 年绝对收益率一周 +11bp，但蝶式只宽 0.5bp。[财政部现期](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_=&type=daily_treasury_yield_curve) · [17 日同表](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?page=1) · [20 年上周基线](https://alfred.stlouisfed.org/series?seid=DGS20)。[12 月 22 日竞价、28 日增发交割](https://fiscaldata.treasury.gov/datasets/treasury-securities-auctions-data/)的是已有 912810UZ9，不是新的票息/新券种；公告金额 130 亿美元，不能称供给突然超预期。最强竞争解释是结构性 20 年需求弱，拍卖尾差就算变宽也不会自动反转；另一个是两翼尤其长端单独波动，制造「飞蝶赚钱」假象。只有 20 年券自身在同交割下相对两翼收窄且可成交，才验证供给被吸收。

**全球风险价没有一起宽松。** [联储 12 月 9 日](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)升至 4.00–4.25%，[2027 年底 SEP 中值](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm) 4.6%，不是市场隐含远期；[日银 18 日](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf#page=1) 7:2 提至 1.50%，东京强日元到纽约回吐部分，不拿 25bp 决策等同可持有的汇率收益。单押美元短仓或国内股指买入不是 20 年局部错价的替代。

另一条跨资产观察不靠利率：欧盟 [实施条例 2026/2819](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32026R2819) 2027 年 1 月 1 日起并未削减 1A 热卷总配额，而是从共享池 120,921 吨减至 94,129 吨，重新分给日本和越南（+15,289／+11,503 吨）。首个合格国别配额耗尽次日，共享池每季只锁一次、10 个工作日。若进口计税货值为 €660/吨，50% 超配额税约 €330；若同规格、同到港、同目的地的含税保证合同仅贵 €30，忽略仓储等后纯关税事件门槛约 9.1%，不是市场概率。日本此前额度有结余、越南已耗尽是行业媒体的 TARIC 转录而非本轮直接核原始余额；也可能只是挪了使用者。等 1 月真实申报和同口径含税保价，不能从西北欧出厂月均结算的 [EHR](https://www.cmegroup.com/markets/metals/ferrous/north-european-hot-rolled-coil-steel-argus/specs)倒推单船关税。

## 4. 统一机会榜

本期空榜。20 年蝶式的近似折价未到所测赔率门槛，同交割三腿还不可核；SJT 经营现金门槛清楚、但现金流期限和气价基差未明。等待 20 年续发结果后的同交割报价、以及信托下一期净欠账更新，不对没有可证现价优势的研究题打分。

## 5. 研究与交易检验

**主观察的组合反推。** 跟踪 [纽约联储登记的三只票息债](https://markets.newyorkfed.org/read?eventCodes=900&format=pdf&limit=1&productCode=90)：多 2046 年 5.375% 912810UZ9 面值 100 万美元；空 2036 年 5.00% 91282CRX1 面值约 77.8 万；空 2056 年 5.375% 912810UY2 约 40.7 万。用 17 日附近收益代理、12 月 21 日结算和实际票息推 DV01 约 1206/602/602 美元每 bp；货币 DV01 近中性但总面额约 218.5 万、空腿市值约 119.1 万对多腿约 100.1 万，不是现金或担保品中性。买 20 年和空两翼应各自按买卖价核算；CMT 是拟合指示曲线，不是三只现券的可成交收益率。拍卖尾差要对可成交的 12 月 28 日交割 WI，不能用已有 CUSIP 的 T+1 报价直接减；可行时三腿统一交割，并核空券源和假期回购，不持有跨结算错配的裸腿。拍卖后观察最高中标收益率相对截标前同券 WI 有无至少 1bp 尾差（本次假设门槛），结果后用两次间隔约五分钟的同步报价检查残差不再扩大，而且 20 年实际收益率下降、对两翼都收窄。若未达止盈或失效，最迟纽约 12 月 24 日 12:30、北京 25 日 01:30 退出研究持有窗。

设同交割实际 D 在 31bp、目标 24、计划退出 34，1bp 往返全成本是**假设**：净 +7,236／−4,824 美元（1.50R，两状态保本 40%）；持平时按时间退出 −1,206，跳到 39 时 −10,854，不是最大损失。要达到 1.5R，设成本折算为 c bp，联立 (D−24−c)/(34−D+c) ≥1.5 得 D ≥30+c。1bp 成本须至少 31；2bp 成本须至少 32。若只允许 31–32 的观察区间，超过 2bp 便没有交集；目标改 25，入价下限变成 30.4+c。若 30 年独升 14bp、20 年与 10 年不变，D 也会从 31 到 24，完全不证明中腿恢复；触发必须见 20 年对两翼都相对改善，且进价仍在门槛内。缺两腿券源、明显放弃流动性或进价已脱离区间，取消。向两翼同时加 25bp 的近似风险很低，不免除个券、假日成交和回购风险。其余形状假设不变时，该组合比单腿久期更贴命题，但空仓仍优先。

**最强不同驱动的替代是 SJT，不是另一种美债仓位。** [信托 12 月 18 日 08:30 ET 公告](https://www.prnewswire.com/news-releases/san-juan-basin-royalty-trust-declares-no-cash-distribution-for-december-2026-302971428.html)早于纽约开盘；[SEC 附件](https://www.sec.gov/Archives/edgar/data/319655/000119312526502461/sjt-ex99_1.htm)显示三道门是权利金欠账、补现金储备、偿付信用额度本息。[11 月](https://www.sec.gov/Archives/edgar/data/319655/000119312526468054/sjt-ex99_1.htm)已零分红，新增信息是实际气价从 2.06 涨到 2.31 美元/MMBtu，净待弥补生产成本反升约 44.93 万美元。12 月净欠 1,014.97 万、现金储备距 200 万目标差 199.60 万、公告用款后的信用额度本金 138.27 万；静态最低合计 1,352.84 万，未含未来费用和利息。

保持 10 月 226.9156 万 MMBtu 月销量、油收入及支出不动，月净额近似为 75%×(226.9156万×实现气价−583.2079万)；实现气价约 2.57 美元只够当期成本，不恢复分红。连同静态缺口，12 或 6 个月清掉分别需要约 3.23／3.90 美元；假设每月再用 12 月管理费用 17.11 万，升至 3.33／4.00。不是期货报价或预测：减产、税费、成本与审计追偿会改变路径。报价商记录纽约收盘 12 月 17 日 4.730、18 日 4.855 美元（+2.64%）；这是公告后价格，无法从两日变动分离气价预期、市场风险偏好或对冲，不能说错价。做多 SJT 不等于做多 Henry Hub；做空又暴露旺季气价、成本纠纷解决和短券源风险。等下一份月报确认欠账由增转减，以及当地净回价与 Henry Hub 的实际基差，再比较 SJT 与气价工具。现阶段不做。[同供应商现金价](https://ycharts.com/companies/SJT/price) · [EIA 12 月展望](https://www.eia.gov/pressroom/releases/press595.php)

## 6. 黄金专题

真实利率本周上行与黄金承压相容；18 日真实利率却略降而黄金仍弱，美元和避险需求是竞争解释。11 月全球实物 ETF 流出约 16 亿美元、持金减少约 21 吨，年内净增与短线流出并不矛盾。[世界黄金协会](https://www.gold.org/goldhub/data/global-gold-backed-etf-holdings-and-flows) | [国内 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json) 日收 794.08 元/克、周五夜盘末 792.32。海外现货与人民币期货非同步，不能径直成交基差。若下一次 PCE 后真实利率和美元同降、金仍弱，撤掉简单利率解释；没有核到相同到期的权利金及两腿排列，不以期权为名承诺限损。

## 7. AI 专题

美光的经营现金是真，边际估值是否够是不同问题。[SEC FY27Q1 原件](https://www.sec.gov/Archives/edgar/data/723125/000072312526000042/a2027q1ex991-pressrelease.htm)收入 636.13 亿美元比上季 542.29 亿美元、GAAP 毛利率 86.7% 对 86.8%，OCF 482.48 亿，毛现金资本支出 132.10 亿，简单差 350.38 亿；调整 FCF 365.15 亿。客户合同存款 136.55 亿列融资现金流，不能加为造血或再从经营现金扣除。[10-Q](https://www.sec.gov/Archives/edgar/data/723125/000072312526000044/mu-20261203.htm) Q2 收入指引 680±15 亿美元，还不是实际订单兑现。12 月 18 日正常收盘 MU 约 806.37 美元，比 17 日 859.81 下跌约 6.2%，而标普上涨；价格并未表现为 AI 全链同强。[行情来源](https://stockanalysis.com/stocks/mu/history/) 设备看交付而非资本开支承诺，网络拆互联/定制芯片/软件，云与电力看实际接电及客户验收：[ERCOT 负荷说明](https://www.ercot.com/services/comm/mkt_notices/M-D121826-01)并不等于任何一座机房已上架。未验证能隔开这些敞口的具体 ETF 成分配比，不列行业对冲。

## 8. 中国股指与公司专题

沪深300 3990.6961（−0.046%），上证50 2782.5715（+0.373%），中证500 6477.8677（−0.893%），中证1000 6130.1591（−1.178%）。有效 5578 家中 1631 涨，固定 12/18 行情重跑旧、共同、新成分，300/1000 广度差为 20.50／20.41／20.20pp；上涨股成交占比差 12.01／10.98／11.90pp，均未翻转。IM2701 日收 6091、贴水 39.16 点，持仓 +22726，但含 12 月到期的四月合计 −11427，不能说机构开空；IF2701 日收 3965.8、贴水 24.90 点。Wind MO 6100 一、二月 29.10/29.21%，商品模型同合约同收盘价却是 29.46/27.90%，不能拼成期限建议。ETF 当日可核 0/35，逐股两融 0/3896，缺报不等于零流量。12/18 对前1/3/5/20 个收盘，50 +0.373/+0.167/−0.606/−0.120%，300 −0.046/−0.016/+0.024/+0.914%，500 −0.893/−1.203/−0.139/+7.855%，1000 −1.178/−1.056/−0.094/+8.525%。长窗口没有跟着反转，不用来支持追空。[收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/index_history/part-053.json) · [近3日](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/index_history/part-049.json) · [近5日](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/index_history/part-047.json) · [20日](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/index_history/part-027.json)。国内 T2703 110.615／TL2703 119.14 较昨结 −0.180／−0.550，DR007 1.2914%持平，国内长端与全球风险偏好不能替期指广度作确认。[指数和宽度](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json) · [期指明细](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet) · [商品仓模型](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/index_radar/part-001.json) · [国内国债期货](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/treasury_futures/part-001.json)。

华虹宏力 [原始行](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/08.csv#L20) 190.30 元，单日 +4.84%，相对电子和同市值组 +6.30/+5.40pp；五日 −5.34%，行业 +0.17%。全 A 两组门槛同时达标的正向 122 家，本行为成交额最大，非自动推荐。[境内三季报](https://static.cninfo.com.cn/finalpage/2026-11-06/1225659080.PDF#page=3)单季归母 8.35 亿、扣非 6.16 亿，差 2.19 亿；主要非经常项目包括同控并表前子公司利润 3.24 亿与政府补助 0.63 亿，须再扣税和少数股东等。九月累计归母 16.03 亿、经营净现金 73.77 亿、购建 129.96 亿，简单差 −56.19 亿；不是归母自由现金流。不能用 ETF 代投并购与现时资本回报，等剔同控并表后量价延续、现金资本支出差缩小。另一端最大成交异常东方海洋 [原始行](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/01.csv#L616) 6.20 元、−8.28%，五日 +3.68%；[三季报](https://static.cninfo.com.cn/finalpage/2026-10-29/1225633776.PDF#page=2)前三季归母亏 0.679 亿而经营现金净流入 0.096 亿，不能把亏损写成持续烧钱，也无证据当日下跌表示盈利恶化。两只均不入选。

## 9. 未来24小时／7天风险与下一窗口地图

周末无这里讨论的现金债、美国股票或中国股指连续交易。周一亚洲开市后先看中国现金及离岸汇率，A股与股指 09:30 北京；美国股票常规 09:30 ET＝22:30 北京。[NYSE](https://www.nyse.com/trade/hours-calendars)。12 月 22 日 **13:00 ET＝北京 12 月 23 日 02:00** 美国 20 年竞价结束，结果与 WI 对眼、再看同交割三腿。12 月 23 日 21:30 北京美国 PCE／三季度 GDP 三值；若收益率全线变动而 D 不动，不算催化验证。[BEA](https://www.bea.gov/news/schedule?full=1)。12 月 24 日美国股票 13:00 ET 提前收，SIFMA 建议固收 14:00 ET 提前收、25 日休；后者是交易时段建议，不是结算截止，务必分开。[SIFMA](https://www.sifma.org/news/press-releases/sifma-fixed-income-market-close-recommendations-in-the-u-s-the-u-k-and-japan-for-the-christmas-day-and-u-k-boxing-day-holidays-2026)。

## 10. 最终行动四行

A. 继续空仓，因为 20 年相对折价与可证赔率还不支持新仓。  
B. 等 20 年续发后同交割三腿同时给价，且中腿相对两翼改善；若只有长端走弱或已跑过可行区间，撤掉。  
C. 观察 SJT 月度净欠账和当地气价净回值，不拿 Henry Hub 涨跌代填。  
D. 回避把周五股市反弹当成各市场资金已同时转松的方向仓。

