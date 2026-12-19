<!-- radar:global -->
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

<!-- radar:commodities -->
# 商品 Radar｜到港跳价，不等于二月交割气变紧

北京时间信息截点：2026-12-19 10:05（锁至 10:05:46）。China-Commodities-Engine `64d30240868fd4710a7bd513c1725624373a648b`（北京时间 09:46:55 发布）。12 月 18 日 15:00 日盘；周五夜盘归 12 月 21 日交易日，各品种末根依实际时点。

## 1. 一句话结论

继续空仓。LPG 进口扰动是真的，但注册仓单增加、1–2 月价差夜盘收窄；PG2702 夜末 5950 也超过条件算出的最大参考入价，等二月同质交割货确认，不追。

## 2. 数据质量与覆盖数表

| 模块 | 已核证据 | 边界 |
|---|---|---|
| [日盘初筛](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/radar_screen.json) · [同合约对照](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json) | 77 品种、806 合约；两个原文件与[清单](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/radar_manifest.json)字节和 SHA-256 匹配，关键报价下钻 | 结算不等于收盘，跨月精确代码对照；不把存量当成交 |
| [夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/index.json) | 806 请求中 506 有记录、300 无成交记录；主力末值 55/77 | 最晚 02:30，Wind 最后一根有成交的五分钟线，不称官方收盘，不补夜盘持仓 |
| [期权样本](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/report/part-030.json) | 64 品种、450 选中腿，351 有成交且有 IV/Δ/Γ；总体 IV 351/450 | 选中不等于全链，不推净 Gamma 或实时可成交 |
| 其他 | 注册仓单/代理基差按实际口径；实物低频资料另取 | 进口清关滚动样本不是交割品远期成交 |

## 3. 商品仪表盘

12 月 18 日同合约，元/吨（SC 元/桶、AG 元/千克、EC 指数点）。五日为结算窗口，夜盘为各自 Wind 最后成交 bar。[原始聚合与分片索引](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json)

| 合约 | 日收 / 夜末 | 收对昨收 | 结对昨结 | 五日结算 | 主力 / 可比月合计持仓变化（手） |
|---|---:|---:|---:|---:|---:|
| PG2702 | 5916 / 5950 | +2.05% | +4.83% | +3.90% | +3842 / −2629 |
| SC2702 | 582.4 / 587.4 | +0.54% | +3.39% | +1.43% | −662 / −450 |
| BZ2702 | 7702 / 7760 | +0.21% | +3.41% | +3.52% | +1974 / −297 |
| EB2702 | 8892 / 8948 | +0.36% | +3.24% | +3.64% | +47415 / +23275 |
| EG2702 | 4951 / 4966 | −1.57% | +1.77% | +0.80% | +64483 / +12627 |
| MA703 | 3226 / 3244 | +0.91% | +3.23% | +1.16% | +28725 / −7334 |
| EC2701 | 3840 / — | +2.69% | +1.76% | +6.66% | −168 / +1183 |
| FG703 | 879 / 896 | −0.34% | +1.37% | +3.60% | +88754 / −21394 |
| JM2705 | 1362 / 1362 | −3.37% | −1.50% | +2.84% | −3270 / −34620 |
| AG2702 | 10216 / 10284 | −1.28% | +2.60% | −2.04% | −822 / +1894 |
| LC2705 | 91500 / — | +0.73% | +1.71% | +12.86% | +3919 / −1314 |
| M2705 | 2902 / 2899 | +1.54% | +1.69% | −0.79% | −35900 / −119349 |
| AP705 | 4920 / — | +3.23% | +2.70% | +1.81% | −14907 / −16501 |

收／昨收 29涨、5平、43跌；结／昨结 55涨、7平、15跌，77 品种中严格反号 26，主力与各月合计持仓严格反号 28/77（至少一边零 5，缺失零）。有夜样本对日收 39涨、1平、15跌；对日结 26涨、1平、28跌。PG2702 昨收→日收→夜末 5797→5916→5950；原油 579.3→582.4→587.4；白银 10348→10216→10284，没收复日盘跌幅。能源化工按收为 14/26 上涨、按结为 24/26，贵金属与有色为 2/14 对 12/14。焦炭、铜原主力 J2701/CU2701 分别减 11228／10744 手，不把换月冒充全品种加仓。[夜盘 PG](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-015.json) · [夜盘 SC](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-020.json)

## 4. 当前供需与合约定价的分歧

**LPG 的海上边际货紧，不能直接卖给二月可交割价。** [上海石油天然气交易中心与海关监测 12 月 17 日](https://www.shpgx.com/html/xyzx/20261217/10507.html)披露 12/7–13 丙烷／丁烷到岸指数环比 +28.51%／+49.89%，实际到港 11.50 万吨、环比 −62.42%，12 月沙特 CP 各涨 10 美元/吨，PDH 利用走弱。用 2019 年指数基期反算是综合到岸约 6504／6478 元/吨，不是二月特定交割仓的现货成本。[PG 1/2 月](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-007.json)收盘 6156／5916，当晚 23:00 [6170／5950](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-015.json)，同窗口近差从 240 缩到 220；结算近差 242，发布器曲线对刚换过，不能拿旧历史 z 分数说明新组合极端。[Wind 登记仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_details/part-003.json) 7078→7491（原生单位），也可能是库存转注册，不当作港口实物增量。等同港、按 [PG002-2026 交割规则](https://www.dce.com.cn/dce/content/2026/ywggytz/19624781.html)的远期合格实货与连续到港共同确认。若只有清关指数上冲、PDH 降负荷而仓单持续升，撤掉多头。

**欧线的分歧可以用剩余定盘算。** [EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-004.json) 日收 2842、结 2830，76 手、持仓 1009，EC2701 收 3840 却是另一组三次定盘。[三次结算均值](https://www.shfe.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html) 已知 [12/14 SCFIS 欧线 2497](https://www.sse.net.cn/index/scfisTrace)，按正常发布序列余 21、28 日，两次均值到 3014.5 才使 2842 毛保本；第一笔若涨 10% 至 2746.7，第二笔须 3282.3。成本每手 50 元、多头所需剩余均值加 1.5 点。船司 [Maersk](https://www.maersk.com/news/articles/2026/11/25/revise-peak-season-surcharge-far-east-asia-north-europe) 的 12 月附加费不是已入样结算，另一份 [CMA CGM 1 月装船报价](https://www.cma-cgm.com/news/5737/fak-rates-from-asia-to-north-europe?cat=prices-surcharges)不能塞进 12 月定盘；不做 2612，不把它搬到 2701。

## 5. 产业链图

1. **油—LPG—聚丙烯**：进口延误先推海上价，PDH降负可能切掉边际买家。同港交割货跟涨比近月高价更能证实供不应求。
2. **芳烃—苯乙烯—硬胶**：EB−BZ 夜盘 1188 对日收 1190，假设每吨 EB 用 0.80 吨 BZ，未扣乙烯残值从 2730.4 到 2740.0，仅 +9.6 元/吨；BZ 系数 0.79–0.84 已把夜盘残值改成 2817.6–2429.6，乙烯 0.27–0.30 吨的情景尚未计价。Wind 原始合约单位 BZ 30、EB 5 吨/手，按 0.8 的最小整数 15 手 EB 对 2 手 BZ 也不是完整裂解对冲。缺同地区、同交付月、同税乙烯及加工费，不写利润扩大。[EB](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-006.json) · [BZ](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-005.json) · [合约字段](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/contract_meta/part-007.json)
3. **地产—玻璃—重碱**： [统计局 12 月 15 日](https://www.stats.gov.cn/sj/zxfb/202612/t20261215_1966081.html) 1–11 月投资 −22.1%、新开工 −24.8%，不等于周度玻璃现货，却压住需求外推。FG703 夜收 896，仓单 968→364，主力加 88754、全月反减 21394 手，SA 仓单 951 不变。可能是节前货少，也可能只是移仓和交割库存变动，等厂库、出货和重碱消耗。[玻璃明细](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_details/part-002.json) · [纯碱明细](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_details/part-004.json)
4. **班轮报价—装船—结算**：见上章，只让同航次结算影响当前合约。报价、货运占比和期限任何一项不齐，不用一月工具替十二月风险。

## 6. 统一机会榜

本期空榜。PG 的供给机制可检验但现价赔率不足；EC 缺对应结算路径，EB/BZ 没有乙烯腿和同口径转换利润。等待 2 月可交割实货与下一次欧线定盘，两条均不按价格跳动自动触发。

## 7. 研究卡｜PG2702 的确认价约束

这不是待执行订单。取 12 月 18 日 23:00 末值 5950，取整目标 6200（约贴 1 月晚盘）、假设计划退出 5800（低于同夜 5848 低点），只作 12/21–24 可验证的价格尺。20 吨/手、往返假设 10 元/吨（不代表经纪报价），名义 11.9 万元。好、中、坏退出 6200/5950/5800 净 +4800/−200/−3200 元，一次下跳只能 5600 则 −7200。1.5R、二状态保本率 40% 不是概率预测。要求 2R 且这些退出假设不改，入价 ≤5923.33（按一元跳最大 5923）；成本翻倍则 ≤5913.33。就算下一笔实货支持上涨，若期价已经跳过这个区间，判断可以对而交易不合算。Wind 元数据示例 11% 约占 13,090 元，但实际保证金和跳空追加另算。[规则与行情](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/contract_meta/part-009.json) · [夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-015.json)。若新证据仅支持一月而不支持二月，取消，不临交割换月追价。

## 8. 商品期权专项

[PG2702 逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/options_DCE_PG/part-001.json) 12 选中腿中 7 有成交，1 月 19 日到期。5900 C/P 的 Wind IV 40.09/41.53%，平均40.81%，与[过去 20 日 RV42.34%](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/report/part-019.json)相近，回看不能证明买跨式便宜。6400C Δ+0.264、5450P Δ−0.234，IV 39.00/41.93%，同源近似 RR −2.93pp，不能外推期限。历史异步盘口 288.8+279.4＝568.2 元/吨，跨式到期静态保本 5331.8／6468.2；5950/6400 买权价差历史异步净支出 172.4，保本 6122.4，名义到期最大毛收益 277.6 元/吨，提前指派、费用及中途估值另算。到周四仅小涨而波动回落，方向对仍会亏；没有同步盘口与退出估计，不做期权替代。

## 9. 下一合法交易窗口风险地图

周六境内停市。周一 12/21 09:00 日盘，CME WTI 以官方常规周日 17:00 CT＝北京 07:00 先开，[CME 时钟](https://www.cmegroup.com/markets/energy/crude-oil/light-sweet-crude/specs)。境内开盘不能按已知周五夜价成交。若同时做原油、LPG、芳烃，运输恢复／恶化是共同冲击，不能假定这三腿可分散持有。EC 无该夜盘，公布后的成交只能用下一个合法窗口。

## 10. 未来24小时／7天事件

12/19–20 只查新增到港延期是否指向具体交割口岸。12/21 SCFIS 欧线第二个值为 X，则按照 2842 的静态参考最后一笔需 6029−X；发布时钉在对应合约。12/23 23:30 北京 EIA 常规周报窗看丙烷出口／库存是否同向以及到亚洲船期；12/24–25 海外能源假期波动与市场深度另外核对。[航交所](https://www.sse.net.cn/index/scfisTrace) · [EIA](https://www.eia.gov/petroleum/supply/weekly/schedule.php) · [CME 假期](https://www.cmegroup.com/trading-hours)。12/28 最后定盘不在 7 日窗内。

## 11. 最终行动四行

A. 继续空仓，因为 2 月实货与赔率尚未同时达标。  
B. 等 PG2702 同质可交割货与到港仓单双证，若盘面超过净赔率上限则不追。  
C. 看 12 月 21 日欧线第二次定盘，按公式检验剩余压力。  
D. 避开低流动性交割仓和把名义 EB/BZ 当加工利润的新仓。

<!-- radar:free -->
# Free Report｜机组就在隔壁，也不等于数据中心拿到了备用电

**信息截点：2026 年 12 月 19 日 10:05，北京时间（锁至 10:05:46）。** 仅用 FERC 与 PJM 公开原件，不使用权益或商品数据仓。

数据中心最值得核对的，不是隔壁电厂有多少兆瓦，而是**电网最紧时，那些兆瓦先归谁**。12 月 17 日，FERC 确认：既有机组即使只在没有被 PJM 日前调度时为共址项目做可中断备用，只要这部分负荷不取输电、靠场外直供，相应的容量并网权仍须先撤出。另一种结构可以保留该权利，但数据中心拿到的是经电网和日前市场提供的非坚定电能，不是同样的备用保障。[FERC 原令，第 123–125 页](https://www.ferc.gov/sites/default/files/2026-12/EL25-49-003.pdf#page=123) · [FERC 会议总结](https://www.ferc.gov/news-events/news/summaries-december-2026-commission-meeting)

## 同一台机组，三种不同的交付承诺

| 安排 | 电网紧张时 | 对原有 PJM 容量 |
|---|---|---|
| 既有容量机组对不取输电服务的共址负荷场外直供 | 负荷依靠现场电源和合同，即使只是可中断备用也不豁免 | 对指定部分先撤销容量并网权（CIR） |
| 既有机组保留 CIR，负荷用非坚定合同需求输电服务（NFCD） | 买方在日前市场报买、机组报卖；输电可削减 | 不因这种安排机械撤权；买家也没得到同等可靠的备用 |
| 临时非坚定输电（Interim NITS）搭配合资格现场机组 | 输电被削减时可用合资格现场电源，不能继续从输电网取电 | 现场电源若确为新增、未进入容量池，就没有抽走原有容量，也不能同时算成公共容量 |

第三种不是任何邻近电厂都能兜底。FERC 没有在本命令对超出合资格范围的安排裁决，也没有定下最终输电费率。[FERC，第 6–7、109–110 页](https://www.ferc.gov/sites/default/files/2026-12/EL25-49-003.pdf#page=109)

## 同样标着 100 MW，卖方可能少一笔上千万美元的年收入

先把装机、负荷与经认可容量（UCAP）分开。假设被指定的机组部分相当于 100 MW UCAP，保留时能在 2029/30 基础剩余容量拍卖全中标，全年 365 个计费日。按 PJM 公布的该期上下限 **181.91–337.83 美元／UCAP MW／日**，容量收入的毛机会成本约 **664 万–1233 万美元**。改走 NFCD，这笔收入并不因共址而机械消失，但买方的可靠性也不一样。[PJM 规划参数](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf#page=7)

这不是电厂利润，也不是私有协议报价或 PPA 溢价下限。若原本不会全中标，放弃的收入更少；若实际比较项目收益，还要算电能销售、接网改造、运行以及中断。当买家能迁移或暂停工作负荷，且没有小时级交付承诺时，保留公共容量、通过 NFCD 买电可能对双方更划算，这会推翻「一定值得为专用备用付费」。若数据中心不能挪负荷，最坏情景是电网削减与现场故障恰好同时发生，平均电价再便宜也不证明可以接受。

## 下一次看什么

上一次 2028/29 拍卖价格已经按 325 美元／UCAP MW／日触顶，但连同 FRR 计入，承诺供应仍较可靠性要求少 6,831.3 MW UCAP。触顶不能告诉我们缺口是大了还是小了，也不保证到时停电。下一轮 2029/30 结果预定 **12 月 22 日美东 16:00 之后，北京时间 12 月 23 日 05:00 之后**公布。投标 12 月 15 日就结束了，早于本次裁决，不能用结果声称新规造成了变化。看系统要看成交承诺相对可靠性目标的缺口；看单个项目，要查输电服务类别、撤掉多少 CIR，以及削减时买方实际能调什么机组。[PJM 上期报告](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf#page=7) · [PJM 下期时间](https://insidelines.pjm.com/pjm-capacity-auction-for-2029-2030-delivery-year-opens/)

我会把「已签电力协议、旁边有电厂」降为一个线索。只有能证明买方在最紧的时候调得动未重复承诺的电源，才上调项目投产可靠性。单凭这道裁决不做发电股或电价方向。

<!-- radar:china_equity -->
# A 股 Radar｜大小盘差距并非调样，先看交割后的第一天

交易日：2026-12-18。北京时间信息截点：2026-12-19 10:05（锁至 10:05:46）。China-Equity-Engine `d58f861bab227e6ed94448fbb331cb0598d5e5f8`；商品衍生品对照 `64d30240868fd4710a7bd513c1725624373a648b`。股指用 12 月 18 日收盘，商品夜盘交易日不替代指数日期。

## 市场判断

继续空仓，等中证1000固定周五名单在周一收盘能否恢复参与。不追上证50，也不凭交割日收弱追空 IM。未来 1–5 个交易日权重相对抗跌、小盘可能继续偏弱，确信度中低；1000 相对300五日仅落后 0.12pp，20 日仍领先 7.61pp。看到价格、宽度和期指月份变动，不知道机构净卖出。

仓内 12 月 18 日 35 只 ETF 有份额或净值字段，但 0/35 可核该日净申赎，不能用成交额代填；逐股融资 0/3896，Wind EDB 市场总额未提供。同一比较组 12 月 17 日融资增加 30.10 亿元，是旧日数据。[ETF](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/etf_flow/trade_date=2026-12-18/part-89734062d5085bf002ce.parquet) · [两融](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/margin_financing/trade_date=2026-12-18/part-2de2627feaac6efe4fe2.parquet)

## 市场内部发生了什么

| 12 月 18 日 | 收盘及日变化 | 有效成分上涨或成交占比 |
|---|---|---|
| 上证综指 | 3619.74、+0.10% | — |
| 上证50 | 2782.57、+0.37% | 32/50，上涨股成交占 59.85% |
| 沪深300 | 3990.70、−0.05% | 132/300，36.75% |
| 中证500 | 6477.87、−0.89% | 148/499，23.33% |
| 中证1000 | 6130.16、−1.18% | 238/1000，24.85% |
| 全 A | 等权中位 −0.658% | 1631 涨、3727 跌、220 平；成交 1.35638 万亿元、上涨股占 33.77% |

[指数](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet) · [广度](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/market_breadth/trade_date=2026-12-18/part-90eabf6e21ea12990f29.parquet)。[申万行业原件](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/sector_rotation/trade_date=2026-12-18/part-0acd43a16efa5fa31fa9.parquet)一级 22/31 下跌，通信 −1.72%、汽车 −1.58%、机械 −1.48%，运输 +0.99%、银行 +0.46%。科创50 +0.28% 与电子指数 −0.73% 共存；五个市值组中位数全负，最小组 −0.50%、最大组 −0.55%、第二大组 −0.97%，不是越小跌得越多。

**固定行情重算调样。** 将 [12/11 旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、共同留样和 [12/18 新名单](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)套相同 12/18 个股收益、成交额与有效过滤。沪深300 上涨比例 45.00%／45.19%／44.00%，上涨股成交额占 37.46%／37.33%／36.75%；中证1000 为 24.50%／24.78%／23.80% 和 25.45%／26.35%／24.85%，排序不翻。1000 新入 15/100 涨、剔除 22/100 涨，只压低总体 0.70pp。市值前300与沪深300重合259，中证1000与市值末1000零交集。不能以 IM 代全市场微盘。[调样原件](https://oss-ch.csindex.com.cn/notice/20261127153013-%E9%99%84%E4%BB%B6%EF%BC%9A%E9%83%A8%E5%88%86%E6%8C%87%E6%95%B0%E6%A0%B7%E6%9C%AC%E8%B0%83%E6%95%B4%E5%90%8D%E5%8D%95.pdf) · [分组摘要](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json)

**逐股初筛没有新仓。** 八份 CSV 字节与 SHA-256 一致，实算 5583 唯一代码、5 停牌、5578 有效，5217 有双重同业；成交及历史过滤池 2433，双超额门槛正负 122/82。五日 12/14–18，成交量基线用 11、14–17 日。[筛选与原始行清单](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_stock_candidates.json)。[688347 华虹宏力](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/08.csv#L20) 190.30 元 +4.84%，相较行业和市值组 +6.30/+5.40pp，但五日 −5.34%、行业 +0.17%，又是沪深300新入样本，不能指作被动净买入。[002086 东方海洋](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/01.csv#L616)日跌 8.28%、五日涨 3.68%，成交仅相对此前五日均额 0.97 倍。两者不是持续信号。

## 最值得分辨的两种解释

广泛风险收缩比「只是调样或电子拖累」更贴合。剔除电子仍仅 1527/5083 涨，较全市场提高约 0.8pp；旧名单和留样不翻。反方是交割与获利回吐，所以不会自动成为新空头趋势。IM 12/1/3/6 月持仓变动 −74782/+22726/+33819/+6810，合计 −11427；存续增量/到期减少 84.7% 不是同账户滚仓率。[期指原始](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet) 与[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/index_derivatives/part-001.json) 16 只同日收、结、昨结、量仓一致（同源 Wind）。IF/IH/IC/IM 1 月收 3965.8/2766.6/6428.4/6091，对现货基差 −24.90/−15.97/−49.47/−39.16 点。IM2701 多空两份前20名榜分别增 19319/18690 手，样本不同，不能直接相减当机构方向。[席位原件](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/cffex_member_positions/trade_date=2026-12-18/part-36ccc58b9391d7d9ef4c.parquet)

[Wind 逐腿](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/options_surface/trade_date=2026-12-18/part-3d7d84f580851501962b.parquet) MO 1／2 月同 6100 配对均值 29.10/29.21%；两翼实际 Delta 1 月 +.2765/−.2755、2 月 +.2680/−.2561，RR C−P 约 −3.01/−4.06pp，说明这组保护报价相对贵，不代替方向。HO1 月认购最近 +.1862 未达到 ±.05 容差，不报 RR。[商品模型](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/index_radar/part-001.json)同执行价 1／2 月 29.46/27.90%，期限斜率翻转，远期/模型不一致，不将两仓拼成可做价差；交割日旧 2612 不作 IV 开仓依据。

## 下一次怎么验证

周一 12/21 15:00，用固定周五中证1000名单。若上涨超过半数且这些股票贡献至少半数有效成交额，撤销延续偏弱、转中性；若上涨不多于 238 只且现货收低于周五低 6105.12，再研究空头；混合继续空仓。停牌或缺列用当日可比分母并披露，门槛不是交易模型。下一次日盘 09:30 开，不能用周一收盘才见的触发模拟周一收成交。

IM2701 周五 6091。假设空头目标现货 6000、期货归零基差；失效现货回周四收盘 6203.24、贴水仍39.16，乘数200元/点、每手往返摩擦假设500，净利 17,700、净亏约15,116 元，1.17R、两状态保本约46.1%；若失效时贴水也收零，约亏22,948 元，跳空可能更大。要有2R须空在至少6111.89，与现货低于6105.12才确认、且期货不转升水无交集。若目标到达时贴水仍39.16，最低卖价降至6098.83，说明真正敏感的是目标期基差。现货方向猜对仍可因基差路径损失，条件未成不下单。
