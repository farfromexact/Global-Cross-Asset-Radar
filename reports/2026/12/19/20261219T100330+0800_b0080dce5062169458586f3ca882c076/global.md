# 全球 Radar｜美国股市修复，实际利率和欧洲局部风险还没替它背书

北京时间信息截点：2026-12-19 09:56（锁定至 09:56:36）。China-Equity-Engine `d58f861bab227e6ed94448fbb331cb0598d5e5f8`；China-Commodities-Engine `64d30240868fd4710a7bd513c1725624373a648b`。国内现金市场用 12 月 18 日收盘，商品周五夜盘按 12 月 21 日归属；海外 12 月 18 日行情按各自当地时点。

## 1. 结论

继续空仓。美国股票在涨，但 10 年真实利率仍高于上周，日元加息后也没守住盘中最强价；不能把美国股市反弹解读为跨资产共同宽松。最值得追的是法国预算通过后**短期政治折价是否消失、但新增供给风险仍留在长债**。如无同步价格和利差持续性，不抢交易。离开同一利率因子，最值得独立验证的是 ETS2 新旧合约成本约束，不买泛欧碳价作为替代。

## 2. 全球仪表盘

| 资产 | 12 月 18 日可核参考 | 关键比较 |
|---|---|---|
| 美债 2/5/10/30年 | 4.81% / 4.82% / 4.98% / 5.37% | 对 17 日 0/0/−1/−1bp；对 11 日 +7/+9/+10/+11bp |
| 10 年实际利率／通胀补偿 | 约 2.84% / 2.14% | 4.98−2.14；周变约 +5/+5bp，非通胀单独推高 |
| 美股 | S&P 500 7301.33 +1.46%；Nasdaq 综合 24888.18 +1.92% | 收盘，与债券不共用精确报价时刻 |
| 汇率 | 东京 17:00 USDJPY 161.14、EURUSD 1.0724 | 前日同刻 162.165、1.06785；纽约晚段报道 USDJPY 161.68 |
| 美元、人民币 | DXY 106.0641（17 日 Wind 归属）；USD/CNH 18 日纽约末端参考 6.71222 | DXY 不把 17 日冒充 18 日，CNH 无统一官方收盘 |
| 原油、黄金 | WTI 81.25／Brent 90.02 美元每桶为报道结算；现货金 3656.01 美元每盎司为报道时点 | WTI −0.26、Brent +0.36，现货金 −1.05% |
| 中国利率／资金 | T2703 110.615，TL2703 119.14；DR007 1.2914% | 前两对昨结 −0.180、−0.550 点；DR007 日变 0bp，沪 GC001 收 1.425% 上升 24.5bp |

[财政部名义曲线](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_=&type=daily_treasury_yield_curve) · [FRED 通胀补偿](https://fred.stlouisfed.org/series/T10YIE) · [日银外汇记录](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261218.pdf) · [Reuters 市场报道](https://www.reuters.com/world/china/global-markets-global-markets-2026-12-18/) · [CNH 报价源](https://massive.com/quote/forex/usd-cnh) · [权益仓跨市场源日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json) · [中国国债期货](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/treasury_futures/part-001.json) · [回购](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/funding/part-001.json)。回购资金的交易所收盘率与银行间加权利率不作套利等同，未核截点前同档信用利差更新，不据价格推融资改善。

## 3. 当前定价与关键分歧

**法国：投票风险和融资风险是两件事。** [法国国民议会](https://www.assemblee-nationale.fr/dyn/actualites-accueil-hub/adoption-du-plf-2027-apres-le-rejet-de-deux-motions-de-censure-deposees-suite-a-l-engagement-de-la-responsabilite-du-gouvernement-49-al.3-en-lec)确认两项不信任动议未过，分别 120、142 票，所需 288 票，财政案在议会最终读会获通过。制度冲击可能使 OAT 相对 Bund 修复，但若今年底折价主要来自融资供给、财政信誉或整个欧元利率重估，行政程序进展不能单独令相对利差收敛。[最后一票官方票数](https://www.assemblee-nationale.fr/dyn/17/scrutins/10506)无分钟；[当地媒体直播](https://www.ouest-france.fr/elections/presidentielle/direct-budget-2027-sebastien-lecornu-survit-aux-ultimes-motions-de-censure-rejetees-par-lassemblee-les-textes-definitivement-adoptes-4cddbe4a-1755-4e1c-977a-b703602b34c5)巴黎 21:20（北京周六 04:20）已报道最后动议失败，离两腿常规期货收市约 40 分钟。Eurex 的 17:15 参考结算在这一报道前，不能作投票后反应；交易时段存在不等于已有可比成交。下一合法交易时段须用同期限 OAT/Bund/BTP 比较：只法债走强支持政治解释；若法意同步、或法债落后且期限溢价上升，优先考虑共同欧元风险或法国供给，而不是追假收敛。没有核实当晚两腿在公告后同步成交，不声称市场反应不足。

**日本：利率差传导未确认。** [日银 12 月 18 日决定](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf#page=1) 7:2 将指引提至 1.50%；东京同刻日元较前日强约 0.63%，但纽约晚段 161.68 高于东京 161.14，不能把现货上涨或回吐拆成单一政策惊喜。强反证是美国短端高位、风险偏好恢复同时抵消利差的微小变化。若日元在下一共同时间窗相对美元和欧元都升值、美国—日本前端预期差同步缩小，才复审，而不是按加息方向硬连做单。法国/日元不合并为同一低风险仓位。

## 4. 统一机会榜

本期空榜。法国没有核到公告后同窗可复算 OAT/Bund 两腿，日元无同窗前端重定价，ETS2 尚无现货交易、交割与合格跨腿价格；这些是研究优先级，不是可投方向评分。分别等待欧洲开盘、亚洲开盘、以及 ETS2 1 月 18 日真实竞价。

## 5. 最多三张完整研究／交易卡

没有合格新仓。分别走反事实而不是填卡。

- 法债观察表达是 Eurex 2027 年 3 月 FOAT 对 FGBL；[FOAT](https://www.eurex.com/ex-en/markets/int/fix/government-bonds/Euro-OAT-Futures-137290) 与 [FGBL](https://www.eurex.com/ex-en/markets/int/fix/government-bonds/Euro-Bund-Futures-137458) 各自按最便宜交割券和转换因子配 DV01，不能一手对一手当中性。若 OAT、Bund 同时下降 10bp，等名义手数也可能亏；若经久期匹配法国利差收 5bp，定义每腿 DV01 为每 bp €100 的**情景**组合则毛利 €500，走阔 5bp 对称毛亏 €500、宽 15bp 压力 €1,500；不是整数手可成交方案，无成本后赔率。政治通过这一事实不是成交触发。
- 独立替代：EEX 2027 年全年早期拍卖安排由 293.2175 增至 315.0865 百万份；前 12 场占比 **18.8614%→18.8520%**，所以增加的是绝对量，不是相对前置。1 月 18 日连续 SEU2 截至安排从北京 15:00 开，首次拍卖 20:00–22:00；未成交不当低价。假设现货买价 €55、同一年 FEU2 12 月可卖 €57，337 天、融资 3%，每吨融资 €1.523，按交易及清算费示例 €0.008，1000 吨毛含融资余额约 €469（未计保证金融资及交收）；融资 5% 时约 −€547，远期空腿涨 €10 途中可能先出 €10,000 变动保证金。没有经过拍卖的可成交报价，模型不能变成入场。 [EEX 修订](https://www.eex.com/fileadmin/EEX/Downloads/Trading/Calendar/Auction_Calendar/EEX_Auction_Calendar_ETS2_16.12.2026.pdf) · [连续现货安排](https://www.eex.com/fileadmin/Global/News/EEX/EEX_Customer_Information/2026/20261109_EEX_CI_EU_ETS2_Auction_Spot_Launch.pdf) · [FEU2](https://www.eex.com/en/markets/environmentals/eu-ets2-futures)。与空仓相比，只有实盘净 carry 越过融资、流动性和交割门槛才有理由继续。

## 6. 黄金专题

**初步是风险偏好改善与实际利率高位并行，而不是黄金已失去对冲作用。** 油涨而金跌，不支持把两者同时上涨当作本轮供应风险确认；美 10 年真实利率日变小、周仍上，不能用日度单因子解释金价。[世界黄金协会](https://www.gold.org/goldhub/data/global-gold-backed-etf-holdings-and-flows) 11 月实物支持 ETF 流出约 16 亿美元、持仓减约 21 吨至 4254 吨，与年内仍净增不同频。内盘 [AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json) 收 794.08 元/克、夜末 792.32，对日收 −0.22%；FX、境内外时段和交易规格未对齐，不做套利。若后续真实利率回落且金价仍弱，要先检验需求而非重复「利率是唯一变量」。

## 7. AI 专题

**芯片增长兑现不等于所有融资项目等量去风险。** [Micron 8-K](https://www.sec.gov/Archives/edgar/data/723125/000072312526000042/a2027q1ex991-pressrelease.htm) FY27 Q1 截至 12 月 3 日，收入 636.13 亿美元比前季 542.29 亿美元，GAAP 毛利率 86.7% vs 86.8%，经营现金流 482.5 亿美元 vs 439.7；按现金流量表购置项目的现金支出 132.12 亿美元，简单差额约 350.38 亿美元。经营现金流未把 [10-Q](https://www.sec.gov/Archives/edgar/data/723125/000072312526000044/mu-20261203.htm) 的客户合同存款融资现金流 136.55 亿当收入；不能再从经营现金流扣一次。指引 680±15 亿不是已实现利润。在电力侧，[IREN](https://iren.gcs-web.com/static-files/aeb3649c-c09b-4d94-a319-1707f1143354#page=1) 的 3.2GW 包含此前已知项目，[ERCOT 通告](https://www.ercot.com/services/comm/mkt_notices/M-D121826-01) 只涉及负荷审查和预期，既不是 3.2GW 新增也不是全部投运。芯片、设备、网络、云厂、软件与电力的现金流兑现不同；尚未核实能把 ETF 持仓变成两种净暴露的配比，不用半导体 ETF 多空代表这条链。

## 8. 中国股指与公司专题

上证50 +0.37%、沪深300 −0.05%、中证500 −0.89%、中证1000 −1.18%，全 A 成交有效 5578 只、29.24% 涨，剔电子仍 30.04%。用实际 2701 合约，IH 收 2766.6、IM 6091；相对现金指数基差 −15.97、−39.16 点。IM 1 月增 22,726 手但含到期 12 月总净减 11,427，不报机构净卖。Wind 1 月 MO 29.10%、商品模型 29.46%，月间相对方向也可能反；不等价。跨资产没给足确认：美股风险偏好回升并未扩散为中国股指广度，国内交易所回购与银行间表现也不一致。[全 A 筛选](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_stock_candidates.json) · [期指原件](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet) · [商品模型](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/report/part-002.json)

华虹宏力： [原始行](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/08.csv#L20) 190.30 元，+4.84%，高于行业/市值组 6.30/5.40pp，五日仍 −5.34%。[三季报](https://static.cninfo.com.cn/finalpage/2026-11-06/1225659080.PDF#page=3)按重述同口径，单季收入 67.06 亿、归母 8.35 亿、扣非 6.16 亿；归母与扣非差 2.19 亿，合并日前被合并方损益为项目之一而非等额。前三季 OCF 73.77 亿但现金购建支出 129.96 亿，简单差 −56.19 亿（上年同口径 −44.70 亿），不把[定增 5901 万股、128.06 元](https://static.cninfo.com.cn/finalpage/2026-12-05/1225708986.PDF)误认为同日增量买盘或当前公允价值。下一决定性证据是量价改善后经营现金能否覆盖增量资本支出；行业 ETF 降低单厂风险但不隔离这一验证，暂不买。

东方海洋：[原始行](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/01.csv#L616) 6.20 元、−8.28%，行业/市值相对 −7.90/−7.32pp，五日 +3.68%。[三季报](https://static.cninfo.com.cn/finalpage/2026-10-29/1225633776.PDF#page=2)前三季收入 2.47 亿元、归母 −0.679 亿元、扣非 −0.864 亿元、OCF +0.096 亿元，不能把账面亏损当现金流出；[12 月 8 日异动披露](https://disc.static.szse.cn/download/disc/disk03/finalpage/2026-12-08/d1fcb0d5-d502-4ad7-bead-06bb35a90c90.PDF)指两大板块仍亏，非 18 日股价事件证明。等扣非和经营回款连续改善，不以大成交或治理争议做交易。两只都淘汰，零入选。

## 9. 未来24小时／7天风险与下一窗口地图

周末只核新公告。周一先看日本和中国：东京时段现汇按同一时刻比较，北京时间 09:30 中金所股指期货开盘；Eurex 两腿常规最早巴黎 01:10＝北京 08:10，承认此时现金法国债不一定同步，仍等 FOAT、FGBL、意大利对照真正同时有报价，巴黎法定时间比北京慢 7 小时。12 月 23 日美国 PCE 08:30 ET＝北京 21:30；食能推动名义利率而真实利率不涨，与两者同时升高对黄金和高久期科技含义不同。12 月 24 日 NYSE 提前 13:00 ET＝北京 12 月 25 日 02:00 收市，25 日休市；不能拿缩短窗口与完整日常成交比较。[BEA](https://www.bea.gov/news/schedule) · [NYSE](https://www.nyse.com/trade/hours-calendars)

## 10. 最终行动四行

A. 继续空仓，因为美国股市反弹没有得到全球真实利率和国内广度的共同确认。  
B. 等法国开盘后对德、对意同步重估；若只有欧元大盘共振而无相对变化，取消该线。  
C. 观察日元同窗前端利差、ETS2 首次清算及美 PCE 对实际利率的影响。  
D. 不追单一美元叙事、到期股指腿或不能区分原料交割与金融价格的替代品。

