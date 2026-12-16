# 全球跨资产 Radar｜利率下降没托住股票，海外波动值得带回 A 股吗？

北京时间 2026-12-16 08:21 信息截点。中国日盘取 12 月 15 日，夜盘归 16 日，境外取截点前最后可核时点。Wind 数据来自 [China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/chat/radar_screen.json) `9a84e0e6df290cb6069a3ca504e81c11cf869ca0` 与 [China-Commodities-Engine](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/radar_screen.json) `71484098473cdc20cde9d74f8ea62bd978bad1de`。下文时钟除标注外为北京时间，海外资料检索于 16 日早间。

## 1. 结论

**继续空仓。** 今后三个交易日，最值得跟踪的是海外抛售会否让中证1000在周五结算时真正远离 6200。美国实际利率回落，信用利差却走阔，不能指望利率下降自动托住股票。中国的银行间资金仍平稳，中盘强势又集中于三个行业，暂不足以押注单边下跌。对不追价的判断把握较高，对波动方向把握低。

[中证1000股指期权 MO2612 的 6200 购、沽](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_derivatives/part-003.json)12 月 15 日合计收 158.4 点。加 2 点假设成本，按[12 月 10 日到期提示](https://cfc108.com/zxjtqh/2026-12/10/article_2026121013504137110.shtml)，要靠 **18 日最后两小时的指数均价** 低于 6039.6 或高于 6360.4 才能到期获利。16 日收盘若两腿跌至 118 点，剩下的时间也更短。只有新增证据足以把剩余两日平均绝对偏移的合理估计推过 120 点，才重估，价格单独达标仍放弃。

## 2. 全球仪表盘

### 海外利率、汇率和风险资产

**这轮下跌最难用「美债利率太高」单独解释。** 12 月 8 日到 15 日，十年实际利率降了 11 个基点，标普 500 却跌了 5.01%，美元指数升了 0.93%。美元计价融资的压力仍在。

以下均为 2026 年当地日期。海外资料于北京时间 12 月 16 日 08:23—08:34 读取，只取 08:21 前已公布的值。日变动对 14 日，周变动对 8 日，滞后项单列。美债为[美国财政部 12 月 15 日平价曲线全表](https://www.treas.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve)纽约约 15:30 指示性买价拟合，20:46 UTC 发布，[GPA 逐日转载表](https://gpafixedincome.com/about-us/market-updates/)可复算三日数据。8 日和 14 日与[美联储 15 日 H.15](https://www.federalreserve.gov/releases/h15/)核对。15 日实际利率用名义减圣路易斯联储 22:02 UTC 已更新的[五年](https://fred.stlouisfed.org/series/T5YIE)及[十年盈亏平衡通胀](https://fred.stlouisfed.org/series/T10YIE)反推，按公布精度取整，十年与[Capital Monitor 美东 17:05 转载值](https://monitor.capstack.space/)一致。

| 美债指标 | 12 月 15 日 | 日变动，基点 | 周变动，基点 |
|---|---:|---:|---:|
| 2 / 5 年 | 4.67% / 4.66% | −5 / −4 | −16 / −19 |
| 10 / 30 年 | 4.84% / 5.24% | −2 / 0 | −17 / −14 |
| [10 年减 2 年](https://fred.stlouisfed.org/series/T10Y2Y) / 30 年减 2 年 | 17 / 57 基点 | +3 / +5 | −1 / +2 |
| 5 / 10 年实际 | 2.63% / 2.77% | 0 / −1 | −9 / −11 |
| 5 / 10 年通胀补偿 | 2.03% / 2.07% | −4 / −1 | −10 / −6 |

[美联储期限溢价模型，经 FRED 发布](https://fred.stlouisfed.org/series/THREEFYTP10)的十年估计从 8 日 89.71 降到 11 日 84.74 基点。它可能解释部分长债上涨，不能和实际利率及通胀补偿相加。按[财政部 11 月 4 日再融资公告](https://home.treasury.gov/news/press-releases/sb0678/)及[现行暂定日历第 1 页](https://home.treasury.gov/system/files/221/Tentative-Auction-Schedule.pdf#page=1)，12 月 17 日拟公告 130 亿美元二十年债及 240 亿美元五年通胀保值债续发，分别于美东 22 日、23 日拍卖。二十年 5.27% 比三十年高 3 基点，尚不能据此判定供给已被充分吸收。

| 市场及价格口径 | 15 日 | 日变动 | 周变动 |
|---|---:|---:|---:|
| 美元指数 DXY / 欧元兑美元 | 105.721 / 1.0773 | −0.19% / +0.27% | +0.93% / −0.84% |
| 美元兑日元 / 离岸人民币 | 161.77 / 6.7057 | −0.03% / +0.11% | +0.60% / +0.46% |
| 标普 500 / 纳斯达克综合指数收盘 | 6,893.46 / 23,106.43 | −1.30% / −0.87% | −5.01% / −3.83% |
| [芝加哥期权交易所 VIX](https://www.cboe.com/tradable-products/vix) | 25.40 | +0.79 点 | [较 8 日](https://fred.stlouisfed.org/series/VIXCLS) +3.57 点 |

汇率取新华社纽约尾市[15 日，东方财富 16 日 04:45 转载](https://qhweb.eastmoney.com/news/202612163956187577.html)与[8 日](https://www3.xinhuanet.com/fortune/20261209/4ce59c0497df486d9a12d1f8a32ec54f/c.html)，离岸人民币取[每经 16 日 06:19](https://www.nbd.com.cn/articles/2026-12-16/4679328.html)与[财联社 9 日 06:06](https://cj.sina.com.cn/articles/view/2868676035/aafc85c3020020e6m)。美元当天下跌，离岸人民币却又走弱 74 点。以[东方财富 16 日汇总的 15 日 16:30 在岸报价](https://finance.eastmoney.com/a/202612153956117524.html)粗算，美元兑人民币 6.6980 减一年掉期 2,091.6 点得 6.48884，远期贴水 3.12%。这反映在岸持有成本，不能套用作离岸收益或汇率预测。对中国进口商，人民币走弱会抵消部分美元商品跌幅。

[标普全球行情栏](https://www.spglobal.com/en)与[纳斯达克官方指数页](https://indexes.nasdaqomx.com/Index/Overview/COMP)核点位，[路透 15 日收市报道](https://www.reuters.com/business/wall-st-futures-rebound-oracle-results-ease-ai-nervousness-2026-12-15/)与[美联社](https://apnews.com/article/37b550b57015b933455a6c8c7a94d4cc)交叉核对，基期用 FRED 转发的[标普](https://fred.stlouisfed.org/series/SP500)及[纳综](https://fred.stlouisfed.org/series/NASDAQCOM)收盘。纽交所、纳斯达克下跌家数分别为上涨的 3.20、1.83 倍。纳综周跌幅更小，不能把抛售全归给 AI。

**信用有压力，尚不足以认定融资市场失灵。** 将数据对齐到 14 日，从 8 日起标普跌 3.75%、十年实际利率降 10 基点，[ICE 美银高收益债期权调整利差](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)由 360 扩至 385 基点，[投资级](https://fred.stlouisfed.org/series/BAMLC0A0CM)只从 95 到 101 基点，两者差额扩大 19 基点。[美债波动率 MOVE 的二手历史表](https://www.investing.com/indices/ice-bofaml-move-historical-data)14 日为 92.36，较 11 日升 4.77 点，却低于 8 日的 93.51。利差上升在信用较弱的借款人中更明显，股市也可能同时下修盈利。若实际利率续降、两级信用利差回收且广度转正，才增强估值修复解释。[美国金融业监管局月表](https://www.finra.org/rules-guidance/key-topics/margin-accounts/margin-statistics)显示，11 月客户证券保证金账户借方余额从 10 月 14,483.60 亿美元降至 13,607.14 亿美元，环比 −6.05%（[12 月 14 日已可见](https://www.thetrading.tools/margin-debt)）。这项月度数据无法证明本周被动平仓。15 日信用利差外部检索未获得可靠数据，也不足以判定股债相关性已长期改变。

### 中国的短钱、长债和权益风险

[四指数与历史收益](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/index_daily/trade_date=2026-12-15/part-ac92909773405e7d0513.parquet)取同一交易日收盘。期货采用[中金所 2612、2701 同合约日线](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/futures_daily/trade_date=2026-12-15/part-8c8109283a250d99be17.parquet)，点差为[期货收盘减现货](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/futures_basis_spread/trade_date=2026-12-15/part-2e4cc2135f780538cde9.parquet)。[另一仓 16 份合约](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_derivatives/part-001.json)收、结、成交与持仓逐一相符。下表涨跌为%，依次对一、三、五、二十个交易日前收盘。量、仓、增减均为手。

| 指数 | 收盘 | 1日 / 3日 / 5日 / 20日 | 2612 收盘 / 基差 | 2612 量 / 仓 / 仓变 | 2701 减 2612 | 四个月合计仓变 |
|---|---:|---:|---:|---:|---:|---:|
| 上证50 IH | 2777.92 | −0.64 / −1.59 / −1.51 / +0.35 | 2770.8 / −7.12 | 23658 / 39314 / −4274 | −20.6 | −340 |
| 沪深300 IF | 3991.33 | −0.17 / −0.64 / −0.56 / +0.37 | 3986.0 / −5.33 | 58362 / 85999 / −14109 | −32.0 | −519 |
| 中证500 IC | 6556.75 | +0.53 / −0.07 / +0.51 / +4.36 | 6558.2 / +1.45 | 90502 / 91105 / −13244 | −64.2 | +3147 |
| 中证1000 IM | 6195.61 | +0.35 / +0.12 / +0.33 / +1.69 | 6199.4 / +3.79 | 187000 / 161070 / −19275 | −55.0 | +6991 |

[Wind 到期序列](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/option_expiries/trade_date=2026-12-15/part-f7d3c83a1947fc22eef8.parquet)按现货最近有效配对取购沽平均。上证50期权 HO、沪深300期权 IO、中证1000期权 MO 的 12 月 / 1 月平值年化 IV 分别为 10.47% / 12.62%、15.46% / 16.86%、28.76% / 30.41%。12 月合约有 IV 的分别为 34/40、64/68、89/90。中证500没有对应的同标的股指期权。模型与 Wind 对期限斜率给出的答案不同，见第 8 章。

[国债期货 15 日收盘，17:01 更新](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/treasury_futures/part-001.json)以每百元面值净价计。2、5、10、30 年 2703 合约 TS、TF、T、TL 依次报 102.882、107.250、110.695、119.900，较前结 +0.014、+0.030、+0.045、+0.140 点。四个主力合约均减仓，不能把长端点数大当成同幅度收益率下降。该快照未给同合约周净价或可交割最便宜券的利率敏感度，不算跨期限套利。

[回购 15 日，16 日 08:19 汇总](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/funding/part-001.json)中存款类机构 DR001、DR007 为 1.2336%、1.2765%，日变 +0.29、−0.46 基点，五日变 −0.39、−0.61 基点。全市场银行间 R007 为 1.3130%，日降 0.66、五日升 0.38 基点。交易所 GC007 报 1.195%，日降 8、五日降 1.5 基点。R007 比 DR007 高 3.65 基点，较一周前只扩 0.99 基点。人民币走弱并未伴随可见的短钱急升，不能直接推演境内去杠杆。

商品端，[上海原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-005.json)收 545.5 元/桶，结 543.8，日、五日结算回报 −0.17%、−5.82%。与 3 月价差从收盘 +4.1 缩至[02:30 最后成交五分钟线](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-020.json)的 527.6−524.3＝3.3 元。沪金则回升，原油降温和风险保护需求可以共存。[全表 77 品种](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/commodity_context.json)中 28 个收盘与结算日变动严格反号，不能用结算涨跌代替隔夜风险。

## 3. 当前定价与关键分歧

**交易者给短端留了多少加息空间？** [美联储 12 月 9 日](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)加息 25 基点至 4%—4.25%，[同日预测](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)把 2027 年底政策利率中位数从 4.1% 上调至 4.6%。用一年期美债 4.67% 作近似，假定未来一年每季中点依次为 4.125%、4.375%、4.625%、4.625%，均值 4.4375%，差 23.25 基点。若两次加息立刻兑现并保持，差额仅 4.5 基点。期限溢价、滚动短债收益和复利都能吃掉它。一周持有另算。假设[纽约联储 14 日 SOFR，15 日公布](https://fred.stlouisfed.org/series/SOFR)维持 4.14%，用它近似融资成本，按单利估计 4.67%×7/365 减 4.14%×7/360 只剩本金的 0.91 个基点，未计交易费用。若修正久期约 0.95 年，收益率上行约 1 基点即可抹去。短债吸引力依赖再定价，不能把全年息差当作一周安全垫。

同样的问题也限制做多美元。按美国政策区间中点 4.125%、[欧洲央行 9 月 16 日起存款利率](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html) 2.50% 和[日本银行 10 月 30 日隔夜目标](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261030a.pdf)约 1.25% 粗算，借入欧元或日元持有美元，7 天名义利差约 3.1、5.5 基点，尚未计入换汇与基差。美元只要回吐本周对日元升幅的十分之一，后者就会被抹去。

[美国劳工统计局 12 月 15 日发布的 11 月 PPI](https://www.bls.gov/news.release/ppi.nr0.htm)环比 −0.1%，能源 −6.8%，剔除食品、能源及贸易服务仍涨 0.4%。五年通胀补偿比[五年后五年远期](https://fred.stlouisfed.org/series/T5YIFR)的 2.11% 低 8 基点。短期能源走低本就能产生这种斜率。即使差额收敛，也可能全靠远端回落。买五年通胀债、卖同久期名义债将无价差收益，还需负担两腿交易与融资成本。未核同步券价、指数比率及两腿利率敏感度，暂不列为交易。

**原油的消费端传导要看成品油。** [路透 12 月 15 日](https://www.reuters.com/business/energy/oil-slips-surplus-concerns-even-saudi-arabia-cuts-output-2026-12-15/)和[新华社 16 日 05:26](https://www.xinhuanet.com/fortune/20261216/65534352df49485ab81495c548093907/c.html)报纽约轻质原油 2027 年 1 月（CLF27）、布伦特 2 月分别结算于 76.08、83.17 美元/桶，均跌约 1.9%，较[新华社 9 日所报 8 日同合约收盘 82.29、90.75 美元](https://www.xinhuanet.com/20261209/7510a58fc4294fdeb9c05342786a6ed8/c.html)分别跌 7.55%、8.35%。两者异月，不能将差价视作运费。美东 05:34 [Morgan Downey 同屏快照](https://commoditynews.morgandowney.com/news/2026-12-15)显示 WTI 1 月比 2 月高 0.57 美元，布伦特 2 月比 3 月高 1.29 美元。按同屏 1 月汽油 2.324、取暖油 3.147 美元/加仑和原油 76.66 美元/桶，3∶2∶1 裂解价差约 32.47 美元/桶，尚未扣除加工和物流成本，不能用之后的结算价替换其中一腿。

美国能源信息署（EIA）12 月 9 日公布，截至 4 日当周[商业原油库存](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=W&n=PET&s=WCESTUS1)增 236.1 万桶至 4.24555 亿桶，[馏分油](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=W&n=PET&s=WDISTUS1)增 589.4 万桶，[炼厂利用率](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=W&n=PET&s=WPULEUS3)从 97.8% 降至 97.7%。[12 月 8 日展望](https://www.eia.gov/outlooks/steo/)估四季度全球每日累库超过百万桶，仍预计 2027 年布伦特现货均价 85 美元。预测与单月期货不等期，过剩叙事已难单独支撑追空。若霍尔木兹运输风险继续推高近月溢价，炼油利润又不回落，原油走弱给通胀带来的好处会打折。

**铜的近月溢价究竟紧在哪里？** 先将[上期所铜 CU](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-002.json)和[国际铜 BC](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-004.json)分别取 2701 减 2702，单位元/吨。按[上期所交割部口径](https://www.shfe.com.cn/services/activity/industry/202107/P020240320696961463267.pdf#page=4)和[增值税法第十条](https://m.mof.gov.cn/zcfb/202412/t20241225_3950494.htm)仅做税率归一，定义差额为 CU 月差减 1.13 倍 BC 月差。15 日结算为 2340−1.13×2430＝−405.9，收盘为 2510−1.13×2220＝+1.4。[16 日 01:00 沪铜](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-006.json)90540/88040，[国际铜](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-003.json)81150/78640，差额回到 −336.3。

相对收盘变化 −337.7 中，2 月 CU 减含税 BC 由 −1102 变 −823.2，解释了 82.6%。不能把错位归给 1 月新增挤仓。BC2702 仅 45 个五分钟段有交易，且[上期所 10 月 29 日已暂停阴极铜保税交割](https://www.shfe.com.cn/publicnotice/notice/202610/t20261029_833879.html)。只有在四腿同时有深度、可交付货物相对升水也变化时，才重估地域短缺。这个差额不是等手数的可执行利润。

## 4. 统一机会榜

以空仓为比较基准。下表按需要重新估价的先后排列，逻辑、赔率、催化、价格和拥挤度的上限依次为 25、25、20、15、15 分。没有可辩护的胜率或持有期目标时不强算总分。

| 候选工具及方向 | 参考价与窗口 | 五项评分与依据 | 现价判断与行动 |
|---|---|---|---|
| 买入 MO2612-C-6200 与 MO2612-P-6200，各一手 | 15 日 15:00 收 80.0＋78.4 点，至 18 日交割 | 总分留空。海外事件集中，波动传导未证实，短样本赔率随起点翻转，时间成本高，6200 集中度无方向 | 不买。16 日收盘重算剩余支付空间 |
| 做空集运指数欧线 EC2612 一手 | [15 日收 2853.5 点](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-004.json)，至 28 日 | 总分留空。定盘有约束，传导幅度不足以支持赔率，21 日有新数，成本敏感，仅成交 271 手 | 观察实际离港运价，不能用单家公司挂牌封顶 |
| 买入英伟达 NVDA 普通股 | [美东 15 日收 119.22 美元](https://www.investing.com/equities/nvidia-corp-historical-data)，至下一季报 | 总分留空。回款有基础，账期与或有责任影响估值，催化较晚，收益率上升主要来自跌价，无独立拥挤优势 | 等每周经营成果与回款，不以股价回撤作触发 |

去掉权益风险后，最有约束力的是欧线运价。它有明确的现金结算时钟，但交易误差足以吞掉预计差价。海外的五年通胀补偿交易又可能因远端单独下行而无利可得。跨市场信号改变的是对波动幅度的关注，没有增强做多中盘或做空小盘的依据。

## 5. 最多三张完整研究／交易卡

### 中证1000双买，便宜多少才值得再算

[权益仓逐腿报价](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/options_surface/trade_date=2026-12-15/part-b27ffb77d0539c84b7fd.parquet)和商品仓收盘一致。15 日两腿成交 57955、39865 手，持仓 8231、5491 手。前一日同执行价[收 73.6、110.2 点](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/options_surface/trade_date=2026-12-14/part-a01d4a95f546aba10c15.parquet)，指数上涨 21.87 点，购赚 6.4 点，沽亏 31.8 点，组合仍少 25.4 点。没有逐笔对冲，收益最终取决于偏离执行价的幅度。上周的高波动可以是理由，也最容易造成错觉。

**用结算窗口检验这个错觉。** 把每个窗口起始的中证1000收盘归一为 6200，终点取最后两小时 24 根五分钟收盘的等权均值，再算相对 6200 的绝对偏移。即 6200 乘以“终点均值除以起始收盘再减一”的绝对值。这模拟每次从平值出发的尺度，不是固定 6200 的历史盈亏，也没有逐笔还原交易所均价。起点取[指数历史](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_history/index.json)的[11 月底](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_history/part-034.json)至[12 月中](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_history/part-049.json)，终点为 12 月 [2 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/index_intraday_5m/trade_date=2026-12-02/part-e76be280391f47b5d324.parquet)、[3 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/index_intraday_5m/trade_date=2026-12-03/part-0de556c9625fff3a7cf4.parquet)、[4 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/index_intraday_5m/trade_date=2026-12-04/part-672bb1f63cda5eb48539.parquet)、[7 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/index_intraday_5m/trade_date=2026-12-07/part-ae8a50597e286e6600b0.parquet)、[8 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/index_intraday_5m/trade_date=2026-12-08/part-b90cf428369dc8b069b5.parquet)、[9 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/index_intraday_5m/trade_date=2026-12-09/part-f0b0a3bebb4db1817bb2.parquet)、[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/index_intraday_5m/trade_date=2026-12-10/part-a8b21bae17eb061505ce.parquet)、[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/index_intraday_5m/trade_date=2026-12-11/part-121c7fdd6bba479af1d5.parquet)、[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/index_intraday_5m/trade_date=2026-12-14/part-4784a35fcc0204f0b355.parquet)、[15 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/index_intraday_5m/trade_date=2026-12-15/part-a3b90d057cd750c053c7.parquet)，均为同一指数。未将相互重叠的窗口当独立样本。

| 终点保持不变 | 十窗平均绝对偏移 | 最近五窗 | 十窗中位 | 与报价比较 |
|---|---:|---:|---:|---|
| 三个交易日 | 129.56 点 | 74.10 | 71.58 | 4/10 超过 160.4 |
| 两个交易日 | 97.54 点 | 49.18 | 70.16 | 3/10 超过 120 |
| 一个交易日 | 85.06 点 | 49.72 | 70.83 | 均值低于 120 |

三日每窗以各段低价均值和高价均值包住等权采样，逐窗取最近及最远偏移，十窗均值范围 120.62—137.68，仍低于 160.4。**但若每隔三天取一个窗口**，从 2、3、4 日分别开始，均值变成 212.03、90.25、58.90，仅 4、3、3 次。更长的 [20 个三日收盘窗口](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_history/index.json)均值达 241.17 点，其中最高 809.42 点（[11 月 25 日](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_history/part-031.json)至[30 日](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_history/part-035.json)）。多头最强理由是大跳跃重来，不能把最近平静当卖波动理由。

拿掉前一晚无法买到的跳空，从首日 09:35 第一根五分钟收盘起算，到第三个交易日午后，八个可比窗口平均偏移为 130.14 点，最近五个为 85.73 点。改从下一交易日早盘观察仍不足以支持追价。

| 一组双买的约束 | 处理方式 |
|---|---|
| 当前参考与费用 | 权利金 15840 元。每点 100 元。每组两腿开平或交割相关费用预留 80 元、买卖冲击合计 110 元、资金 10 元，合计 200 元即 2 点，均为假设。若费用合计 4 点，所有净利再减 200 元 |
| 唯一复评 | 16 日 15:00 后看两腿新收盘、剩余事件和同期限分布。测试价 118 来自三日样本下沿约 120 减成本，属于有意检验的旧门槛。到该时点已只剩两日，按两日均值反算仅 95.54 点。118 也不自动合算 |
| 顺序与放弃 | 若指数在 6150—6250 点，即 6200 仍为最近执行价之一，17 日 09:30 起核同秒可买两腿合计、指数和远期。只在总权利金不高于 118 且新证据支持剩余预期支付严格超过实际报价加成本时重新研究。缺任一项、开盘已远离执行价、只有单腿报价或剩余事件风险已消退即撤销。截点时该检验尚未发生 |
| 退出与损失 | 不卖裸腿，不追加，不移仓。以持有到 18 日现金交割作有限损压力，损失预算为全部权利金加费用，无卖方保证金。不假设提前止损能成交。若 17 日事件失去影响，只比较当时可平价值，不能同时计入后来交割收益 |

**低价、长时间和高波动能否一起出现？** [本地模型](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_derivatives/part-005.json)按收盘隐含远期、固定利率 1.5%、Black–76、自然日/365。假设两腿共用 35.321% 波动率，余两天时改变远期也只能把组合压至约 129.31 点。远期 6200 时降到 118 要求波动率不超过 32.23%。若波动率为 25%，远期约 6109.7—6288.5 才满足。等到只剩一天，保持 35.321% 也能在约 6109.6—6288.6 内看到 118 以下，但可兑现的时间同时缩短。先发生大跳跃反而难以低价参与。

17 日 15:00 假设剩一天，按上述模型重估双腿，单位为元/组。表中每格先列前收参考成本 160.4 点的净值变动，斜线后为假设能以 118 点买到、含成本 120 点的压力结果。两种价格均未认定成交，模型不处理午后平均结算造成的方差收缩。

| 远期点位 | IV 回落至 25% | 35.321% | 升至 45% |
|---|---:|---:|---:|
| 6000 | +3991 / +8031 | +4303 / +8343 | +5031 / +9071 |
| 6200 | −9567 / −5527 | −6895 / −2855 | −4389 / −349 |
| 6400 | +4001 / +8041 | +4367 / +8407 | +5178 / +9218 |

到期按交割均价与 6200 的绝对差减总成本，再乘 100。偏离 200、100、0 点，参考组依次净赚 3960、净亏 6040、16040 元，低价组依次 +8000、−2000、−12000 元。200 点取两个近端行权间距作压力，绝非预测。只看 200 和 0 两态，净盈亏比 0.247、0.667，保本胜率 80.2%、60%，真实分布有中间值和更远尾部。若指数一度到 6400、最后两小时均价回到 6300，看对冲击仍亏。

**相近最大损失的替代。** 同日 [MO2612-C-6300 与 P-6100](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_derivatives/part-003.json)各收 39.2、41.8。各买两手共 16600 元含双倍成本，偏离 0、200、300 点净损益 −16600、+3400、+23400 元。相较一组平值双买，要超过 205.6 点才更优。三日样本平均支付仅每组 60.49 点，低于成本 83。继续空仓的增量损益为零，优于依赖少数跳跃的两个方案。

### 另一种风险来自运价传导

[12 月 14 日欧线 SCFIS 为 2497](https://www.sse.net.cn/index/scfisTrace)，按[上期能源交割说明](https://www.shfe.com.cn/products/futures/index_f/ec_f/manual/202511/P020251118364288519657.pdf)推算，余两次均值需 3031.75 才与 EC2612 收盘相平。[地中海航运上期](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-nwc-mediterranean-and-black-sea)与[11 月 25 日新报价](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-north-europe-mediterranean-and-black-sea)的 40 尺箱从 4600 涨至 5600 美元。若提幅先兑现 6/7、下一期全兑现，交割约 2833.04，空一手每点 50 元，预留往返 600 元仅赚 423 元。两期指数各比映射值再高 0.43% 即转亏。只在 21 日 15:05 定盘不高于 2800 点、22 日 09:00 后首组有效买一不低于 2852.5 点且总成本不超 12 点时复核。若实际离港运价已支持末期 3347 点、首组锁板或规则变化，则撤销，不按定盘当日收盘建仓。

与双买对齐到 18 日，此时第二次定盘尚未出现，运价兑现路径无法在相同期限锁定。据[合约](https://www.shfe.com.cn/regulation/ineregulation/businessmethods/others/202308/t20230811_800624.html)每点 50 元，按[12 月 15 日参数表](https://www.hcqh.net/news/view/20354)从结算价 2852 点上行 20% 的毛损失约 2.85 万元，超过一组平值双买全部成本。若外部冲击推高运费但 A 股盘中波动随后回吐，两者可同时亏损，黄金与长债也可能一起受实际利率反弹打击。没有把它们当成对冲组合。

## 6. 黄金专题

**黄金像是在交易美元回落带来的反弹，尚未表现出持续的避险买盘。** 纽约商品交易所 2027 年 2 月黄金期货（GCG27）由[路透 14 日结算 3,689.60](https://www.reuters.com/world/india/gold-holds-steady-with-inflation-data-focus-2026-12-14/)升至[15 日 3,738.10 美元/盎司](https://www.reuters.com/world/india/gold-drifts-higher-us-inflation-data-radar-2026-12-15/)，涨 1.31%，仍比[路透 8 日同合约结算 3,797.10 美元](https://www.reuters.com/world/india/gold-holds-steady-markets-await-fed-decision-2026-12-08/)低 1.55%。当天实际利率只降 1 基点，美元跌 0.19%。前一天股票和黄金同跌，单日反弹无法分清避险、美元回落和回补空头。

[世界黄金协会 12 月 3 日](https://www.gold.org/goldhub/gold-focus/2026/12/central-bank-gold-buying-marches-october)估算 10 月央行净买入 40 吨。[澳洲央行 12 月 15 日披露](https://www.rba.gov.au/speeches/2026/sp-ag-2026-12-15.html)约 36 吨黄金从 9 月下旬开始卖，11 月中旬市场波动加大前已经成交，12 月初交割。规模相当于前述月度净买量的九成，跨期且统计口径不同，不能相减，更不能算作 15 日新增卖压。价格上涨令其黄金配置超重，再平衡本身就能产生供给。

[世界黄金协会 12 月 8 日月报](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)显示 11 月全球黄金 ETF 净流出 16 亿美元、持仓减 21 吨。[12 月 14 日周报第 3 页](https://www.gold.org/download/file/21479/WMM_14_Dec_2026_False_claims.pdf#page=3)又见欧洲主导流入，短期期权情绪仍偏弱。[美国商品期货交易委员会 12 月 8 日持仓表，代码 088691](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2026/futures/deacmxsf120826.htm)标准黄金期货非商业多头 210,058 手、空头 49,798 手，净多 160,260 手，周增 9,022，不能外推到本周。[Cboe 黄金 ETF 波动率 GVZ](https://fred.stlouisfed.org/series/GVZCLS)截至 14 日由 11 日 29.47 升至 30.58。

若十年实际利率和美元同升时金价仍走强、下期 ETF 持仓继续增加，再研究 3—6 个月看涨价差。它以放弃上方收益换取较低净权利金，仍会受时间损耗和波动率回落影响。近月 GVZ 不能代替两腿报价。[微型黄金期货（MGC）](https://www.cmegroup.com/markets/metals/precious/e-micro-gold)每手 10 金衡盎司，保留涨幅，也承担追加保证金、跳空及交割风险。黄金与长债看涨期权同时买入会叠加实际利率上行风险。反向做空又面临资金回流。外部检索未获得相同期限的可靠两腿报价，均不评分，继续空仓。

境内[沪金 AU2702 收 798.66、结 795.82 元/克](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-001.json)，日、五日结算分别跌 0.54%、1.84%。[16 日 02:30 成交分钟线末值](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-003.json)803.36，对前收涨 0.59%，对前结涨 0.95%。同一时点 4 月、6 月为 805.28、807.08。夜间反弹未消除远月升水，不能当成交割紧缺或以不同时点汇价计算跨境套利。

## 7. AI专题

**英伟达现金回报领先，但暂不买入。** 芯片厂向客户延长账期、提供信用支持，利润增长未必同时增加可分配现金。若客户融资受阻，实际利率走低也可能伴随股价下跌。另一方面，云厂商的采购仍在扩大，直接做空整条产业链同样缺少依据。

下表取各公司最近披露的单季，对照上年同季，单位为百万美元。按美国会计准则合并口径，AMD 取持续经营，剔除去年终止业务净利 71、经营现金流 371。现金投入取购建设备等现金支出，英伟达合并披露无形资产。末列为经营现金流减现金投入，未扣融资本金。

| 公司、季末和公告日 | 收入 | 营业利润（当季利润率） | 净利 | 经营现金流 | 现金投入 | 剩余现金 |
|---|---:|---:|---:|---:|---:|---:|
| [英伟达 NVDA，10/25，11/17](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027/) | 57,006 → 115,844 | 36,010 → 77,520（66.9%） | 31,910 → 65,287 | 23,750 → 48,253 | 1,637 → 4,422 | 22,113 → 43,831 |
| [超威半导体 AMD，9/26，11/3](https://ir.amd.com/news-events/press-releases/detail/1303/amd-reports-third-quarter-2026-financial-results) | 9,246 → 13,377 | 1,270 → 2,832（21.2%） | 1,172 → 2,428 | 1,788 → 1,202 | 258 → 648 | 1,530 → 554 |
| [微软 MSFT，9/30，10/28](https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast) | 77,673 → 92,279 | 37,961 → 45,915（49.8%） | 27,747 → 36,629 | 45,057 → 58,000 | 19,394 → 39,367 | 25,663 → 18,633 |

**三家现金差异的来源。** 下列各项为同比增减，按上述公司顺序。毛利分别多 44,827、2,430、8,929，经营费用多 3,317、868、975，营业利润多 41,510、1,562、7,954。其他损益和税项等合计影响 −8,133、−306、+928，得到净利增量 33,377、1,256、8,882。再加非现金等调节 +1,463、+807、+1,728 及经营资产负债变动 −10,337、−2,649、+2,333，经营现金流增量分别为 +24,503、−586、+12,943，三张表均勾稽。芯片价格、销量和套保的各自贡献无法从披露中单独还原。

- [英伟达 12/9 季报，附注 1、7、8、10 及管理层讨论与内控](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)将毛利率从 73.4% 升至 74.8% 归于 Blackwell Ultra 产品结构改善。应收多占 12,469，部分投资级客户账期延至 90 天至一年，未披露延期所占金额。研发 7,454 已费用化，现金部分已经影响经营现金流，股权激励等另调，不再全额扣减。公司确认披露控制无效，同时说明已识别的重大缺陷未导致历史及本季报表错报。
- [AMD 11/4 季报](https://www.sec.gov/Archives/edgar/data/2488/000000248826000191/amd-20260926.htm)显示数据中心收入同比增 97%，客户认股权证公允价值变动拖累损益，股权激励产生 772 的单项税收利益。库存同比多占 2,359，应付多提供 1,862。若备货随新品交付回收，其他不变只需少占 976，便可恢复去年同期剩余现金，故不以本季现金下降判定需求恶化。
- 微软剔除 OpenAI 投资后净利增幅由 32% 降至 18%。Azure 增 48%，微软 365 商用云按报表增 17%，[10/28 电话会](https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1)披露商用付费席位增 5%，高价产品和用量也有贡献。现金投入多 19,973，经营现金增量尚差 7,030。下季管理层预计总资本开支超 500 亿美元，含起租时确认的融资租赁，不能直接从当季现金流扣除。

**现价对回款的要求。** [StockAnalysis 美东 12/15 16 时未复权收盘](https://stockanalysis.com/stocks/nvda/history/)报 119.22 美元，日跌 3.56%、较 12/8 跌 8.19%。[Investing 历史表](https://www.investing.com/equities/nvidia-corp-historical-data)核对四个收盘价一致。[纳斯达克历史页](https://www.nasdaq.com/market-activity/stocks/nvda/historical)未返回数值，限估值参考。按 12/9 盘后披露的 12/7 在外股数约 240 亿股固定估算，英伟达过去四季自由现金流为[上财年末季 349.02 亿美元，2/25 公告](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2026/)加本财年前九个月 1,136.72 亿，按公司口径另扣设备和无形资产相关本金支付。自 12/10 收盘 125.57 美元至今，收益率从 4.93% 升至 5.19%，全由股价下跌解释。

**多出的一周改变了利润方向。** 本财年共 53 周，末季 14 周，上季 13 周。按指引下沿收入 1,261 亿美元、毛利率 71% 和约 110 亿营业费用，末季营业利润 785.31 亿，高于上季 775.20 亿。按周却从 59.63 亿降至 56.09 亿，降幅 5.93%。即使按指引中值收入 1,300 亿、毛利率 71.5%，周均仍降 1.84%。在此毛利率和费用下，须收入约 1,321 亿才持平。指引已排除中国数据中心计算收入。

以接近当前的 5% 和再高一个百分点作情景。按固定市值，53 周财年达标需要末季自由现金流 293.92 亿或 580.05 亿美元。统一折为 52 周，门槛升至 321.43 亿和 613.06 亿。即便取较宽松的 580.05 亿，周均也要从上季的 437.77÷13＝33.67 亿升至 41.43 亿，增幅 23.0%。维持原速度尚缺 108.60 亿。上季应收占用相对收入从上年同期的 9.79% 升至 15.58%，按同等收入多占约 67 亿。即使下一季一次收回这部分，其他条件不变仍有缺口。

股权投资和信用担保还会影响可供股东分配的现金。股权投资列投资现金流，若前九个月股权净买入 486.07 亿美元中有 55.1 亿（11.3%）属于维持订单必需的现金支出，过去四季的现金收益率就会降到 5%。实际占比未知。10/25 季末后至 12/7 又买入或承诺投资 110 亿，承诺不等于付款，不能追扣。另有 1,180 亿担保上限，信用衍生品负债账面金额不重大。最大一笔 1,050 亿对应 SB Energy 项目，分九期，首期原定 2029 财年。融资建设、供电验收、启租后再出现约定违约才会触发支付，季报称尚未赔付。

**行业反证与改判。** [阿斯麦 ASML 10/14](https://investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026)三季度新光刻机销量环比从 86 台到 113 台，[网络设备商 Arista ANET 11/3](https://www.sec.gov/Archives/edgar/data/1596532/000159653226000252/ex991q326-earningsrelease.htm)季度营业利润率同比从 42.4% 到 44.9%，[数据中心供电与散热商维谛 VRT 10/28](https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/)有机销售额同比增 55%。[博通 AVGO 12/9](https://www.sec.gov/Archives/edgar/data/1730168/000173016826000089/avgo-11012026x8kxex99.htm)截至 11/1 单季 AI 半导体收入增 245%，表明客户还可选择其他供应商。以上均不能验证英伟达客户的最终回款。若英伟达末季自由现金流达到按 52 周折算的 613 亿美元、应收占用回落且无需扩大信用支持，再重估直接持股。若末季自由现金流低于 321 亿美元且账期继续拉长，撤销低估假设。当前不押注单股反弹，也不以行业基金或期权替代尚待验证的信用判断。

## 8. 中国股指与公司专题

### 三个行业足以解释大部分相对强势

[12 月 15 日全 A](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/market_breadth/trade_date=2026-12-15/part-2793adad609d462d0ce0.parquet)有 2147 涨、3261 跌、170 平，成交 1.3605 万亿元，上涨股成交占 50.30%。[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/sector_rotation/trade_date=2026-12-15/part-f337a45a3eb3ce061587.parquet)仅 9/31 个行业指数上涨，居前三的汽车、电子、机械设备分别涨 1.21%、1.12%、0.81%。未经指数权重还原，不把行业涨幅当成指数贡献点数。

将[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)和[15 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-15/part-ce9c3aaa3606d89d9d31.parquet)的 Wind 成分按代码交叉。沪深300、中证500、中证1000各换 30、50、100 家。固定 15 日行情，依次用旧名单、留样、新名单，格内为上涨/有效家数和上涨股成交占比。

| 指数 | 旧名单 | 留样 | 新名单 |
|---|---:|---:|---:|
| 300 | 108/300 · 46.75% | 96/270 · 46.88% | 113/300 · 50.40% |
| 500 | 266/499 · 59.30% | 244/449 · 58.65% | 271/499 · 59.61% |
| 1000 | 518/1000 · 58.55% | 472/900 · 57.23% | 539/1000 · 58.98% |

调样能把 300 的成交占比推过半数，未颠倒 500 与 1000 的排名。最小一千家市值股票与中证1000重合零家，不能用其弱势直接做空 IM。将 500 和 1000 的留样固定，剔除上述三个行业，再各删当日成交额最大的一只，用精确到分的前收与收盘核涨跌，500 为 **178/356、49.87%**，1000 为 302/676、45.77%。[南钢股份 12 月 9 日公告](https://static.cninfo.com.cn/finalpage/2026-12-09/1225714122.PDF)每股除息 0.06 元，4.73 减完正是收盘 4.67。若采用 Wind 小数尾差，这一只就能将 500 的两个比率都推过半数。只有下一次同口径双过半且均领先，才上调相对强度判断。

[12 月 14 日融资余额](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/margin_financing/trade_date=2026-12-14/part-0e7ebe333d766b790bfd.parquet)对[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/margin_financing/trade_date=2026-12-11/part-3142659cbf4148f23de3.parquet)直接相减，300、500、1000各为 +225.66、−76.50、−79.96 亿元。仅看两期均有余额的 270、449、847 只，则为 −2.35、+3.87、+8.35 亿元。原始差值会把三个方向全部说反。按[14 日份额与净值](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/etf_flow/trade_date=2026-12-14/part-db31da3ca039c8f306c7.parquet)估算，500、1000 各五只基金剔除最大绝对申赎项仍为 −1.53、−5.78 亿元。[15 日份额数据](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/etf_flow/trade_date=2026-12-15/part-a805191af1dfa44549f3.parquet)未确认，不能把前日申赎写成当天资金。

IM2612 持仓少 19275 手，1、3、6 月共增 26266 手。做空近月可能碰到正基差收敛，换成做空 1 月却先付出 51.21 点贴水。多 IC2701 空 IM2701 也需承受两条基差独立变化，三日现货收益差 −0.19 个百分点已经反向。海外信用走弱增加了对极端下跌的担忧，却不足以把这一差异变成确定的方向。

### 期限斜率相反，先回到权利金

[商品仓收盘模型](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_radar/part-001.json)按平价隐含远期、最接近目标 Delta 的实际合约和自然日，MO2612 的 6200 两腿 IV 为 35.413%、35.229%，均值 35.321%，MO2701 同执行价 31.468%。[Wind 对应报价](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/options_surface/trade_date=2026-12-15/part-b27ffb77d0539c84b7fd.parquet)则给出 28.76%、30.41%。两仓 84 个重合合约的收盘、成交和仓位一致。固定三天的 Black–76 平值时间尺度，若改为 4.52 天，保持总方差不变即可把 35.32% 换成约 28.77%。这说明改变年化口径足以产生同量级的差距，不反推 Wind 实际算法，也不据此交易跨月波动率。

[14 日](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_history/part-047.json)到[15 日](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_history/part-049.json)均为 separate_prices_v3、收盘口径，MO2612 相同 14 腿、6200 平值，IV 35.141%→35.321%，组合却跌价。15 日模型绝对 Gamma 集中在 6200，只反映样本敏感度。6300 购、6100 沽的 Delta 为 +0.314、−0.307，均超出 ±0.05 容差，不能报标准 25Δ 风险逆转。[1 月 6600 购、5800 沽](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/index_derivatives/part-005.json)收盘 +0.224/−0.262、结算 +0.224/−0.261，购减沽 IV 为 −3.46、−3.66 个百分点。下行保护较贵，方向并未由此确定。HO2612 合格两翼按收盘 +0.208/−0.281、按结算 +0.214/−0.271，偏斜从 +0.30 变 −0.94 个百分点，连正负都不稳。IO2612 购侧仅 0.180，不报告标准偏斜。

### 北方华创的估值有多依赖第四季度

数据仓全量筛选，本轮核对原始行值。[本批逐股清单](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/chat/radar_stock_candidates.json)八片共 5582 行，代码无重。剔除 4 家停牌后有 5578 家有效，缺一级行业 362 家，5216 家可同时对比行业与当日总市值五分位。核 12 月 9—15 日五日复合收益及相对 8—14 日平均成交额的倍数，要求当日成交至少一亿元，2440 家入池。单日同时高于或低于两组中位数至少五个百分点的分别有 130、105 家。

[筛选表第二片第 187 行](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/chat/stock_rows/02.csv#L187)北方华创（002371.SZ）收 557.70 元，涨 7.87%，高于电子和同市值组中位数 7.33、7.78 个百分点，成交为前五日均值 1.32 倍。五日只涨 3.63%，此前四日约跌 3.93%。[第 84 行](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/chat/stock_rows/02.csv#L84)拓维信息（002261.SZ）收 26.01 元，跌 6.44%，落后 5.10、6.53 个百分点，五日跌 26.86%，成交仅均值 0.60 倍。后者仅作为缩量下跌的行业反例，本次仅深入核查第一家公司。

[北方华创 10 月 30 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-30/1225641389.PDF)披露前三季营收 314.67 亿元，归母 53.92 亿，扣非归母 53.21 亿。归母非经常净贡献约 0.71 亿，不能把全部其他收益都算一次性。新品验证成本与大客户折让拖累毛利率。同比多出 11.07 亿毛利，四项费用与税金附加多消耗 13.03 亿，其他收益增 5.10 亿，投资、公允变动、减值、处置等合计改善 1.60 亿，营业外净增 0.18 亿，所得税多 2.79 亿，少数股东亏损扩大使归母再多 0.48 亿，归母合计增 2.62 亿。

**现金确实改善，毛利没有同步。** [现金流量表第 9 页](https://static.cninfo.com.cn/finalpage/2026-10-30/1225641389.PDF#page=9)显示经营现金净额从 −25.66 亿到 55.91 亿。销售收款多 103.64 亿、采购少付 7.12 亿、退税和其他收款多 19.81 亿，人员、税费、其他付款多耗 48.99 亿。扣购建长期资产 10.67 亿余 45.23 亿。扣除[8 月 26 日中报累计](https://static.cninfo.com.cn/finalpage/2026-08-26/1225501903.PDF#page=52)，三季度单季经营现金由 6.25 亿升到 18.17 亿，毛利额却从 44.98 亿降至 43.34 亿。其他收益多 3.98 亿，已超过税前利润增量 3.10 亿。若这项持平，税前反少约 0.88 亿。订单验收、成本下降与折让收窄，才是能让现金和盈利持续靠拢的条件。未披露单价、销量与汇率各自贡献，不能把全部变化都归给 AI。

[2025 年年报第 12 页，4 月 18 日发布](https://static.cninfo.com.cn/finalpage/2026-04-18/1225122918.PDF#page=12)给出去年末季归母 3.92 亿。用当日 Wind 市值 4059.80 亿除滚动归母 57.84 亿约为 70.2 倍。若只把 60 倍、55 倍作为估值压力，全年归母需达到 67.66 亿、73.81 亿，末季相应需要 **13.74 亿、19.89 亿**。若重复第三季 20.22 亿，则全年约 54.8 倍。低基数足以显著改变滚动倍数，单凭高倍数做空也危险。

[12 月 14 日股东会决议](https://money.finance.sina.com.cn/corp/view/vCB_AllBulletinDetail.php?id=12760471&stockid=002371)议题为变更会计师，不能证明订单兑现。[11 月 24 日持股计划完成公告](https://money.finance.sina.com.cn/corp/view/vCB_AllBulletinDetail.php?id=12718399&stockid=002371)的 27700 股也已购完。若下次披露显示归母达到较高情景且毛利率回升、收款同步，再评估直接持股。行业 ETF 会稀释个体交付收益，宽基期货更加依赖风格。三者目前都不能替代对验收利润的验证。

## 9. 未来24小时／7天风险与下一窗口地图

中国 16 日未开盘。[中金所股指期权交易细则第 15—22 条](https://www.cfc108.com/zxjtqh/articleFileDir/2024-01/02/33b90a32780e41e1931b82612df1bc38/2024010214451430671.pdf#page=4)规定 09:25 起集合竞价，09:30 起连续竞价，午后 13:00 复市，14:57—15:00 收盘集合竞价。收盘后才完整的信号不能按该收盘成交。以下事件都应与当时的价格反应合看。

- 北京时间 12 月 16 日 21:30 [美国人口普查局 11 月零售先行值](https://www.census.gov/retail/release_schedule.html)，看汽油以外销售和前值修订。消费仍强且两年利率反弹，削弱短债修复假设。23:30 [EIA 周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)，若原油累库但成品油去库、裂解扩大，不加强能源降温判断。
- 17 日 04:30 首次按[美国商品期货交易委员会 14 日新规](https://www.cftc.gov/PressRoom/PressReleases/9336-26)发布 14 日持仓，此后每周两次。若金价跌时非商业净多反而上升，须防拥挤多仓。若净多下降，仍要等下一期检验反弹是否伴随增仓。
- 17 日 20:00 [英格兰银行决议](https://www.bankofengland.co.uk/monetary-policy/upcoming-mpc-dates)，按[伦敦中午发布惯例](https://www.bankofengland.co.uk/monetary-policy)换算。21:15 [欧洲央行决议，21:45 记者会](https://www.ecb.europa.eu/press/calendars/weekly/html/index.en.html)。17—18 日[日本银行会议](https://www.boj.or.jp/en/mopo/mpmsche_minu/index.htm)，决议不预设分钟。若欧元回升只因欧洲利率上调，美元指数回落不能自动外推为中国融资改善。若日元急升与信用转弱并存，防范套息交易减仓。
- 美东 22 日二十年债拍卖看需求与发行前收益率之差。五年通胀保值债拍卖和[美国 11 月个人收入与支出](https://www.bea.gov/news/schedule)在七天截点之后，后者为北京时间 23 日 21:30。
- [纽交所](https://www.nyse.com/markets/hours-calendars)12 月 16 日常规时段美东 09:30—16:00，即北京时间 16 日 22:30 至 17 日 05:00。零售先于开市，EIA 在盘中。美股盘前、盘后交易不能套用常规收盘成交假设。按[CME 节假日历](https://www.cmegroup.com/tools-information/holiday-calendar.html)和上述微金规格，芝加哥 15 日 17:00 至 16 日 16:00 对应北京 16 日 07:00 至 17 日 06:00，截点已开市，尚余 21 小时 39 分。
- 18 日 05:30，[美光 11 月 19 日公告](https://investors.micron.com/news/press-release/2026/Micron-Technology-to-Report-Fiscal-First-Quarter-Results-on-December-17-2026/default.aspx)的电话会对应美山地时间 17 日 14:30。看存储价格与出货量能否同时支持现金增长，不能代替英伟达客户授信核验。18 日 13:00—15:00 是 MO2612 交割均价窗口，盘中极值不可代替结算。
- 21 日 15:05，[上海航交所日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)对应第二次欧线定盘。若兑现显著高于简单提价映射，撤回近月高估假设。最早于 22 日日盘重新比较，28 日最后定盘在本周观察范围外。

## 10. 最终行动四行

A. 继续空仓，信用走弱与境内短钱平稳并存，现有报价没有给波动买方足够余量。  
B. 等 MO2612 两腿新报价及剩余支付证据，118 点只是复核价，任一条件不足就放弃。  
C. 16 日收盘看中盘领涨行业之外能否双过半，21 日收盘后看 EC2612 第二次定盘。  
D. 回避仅凭 NVDA 跌价买入、按 6200 集中度卖出波动，或拿挂牌涨幅当运价上限。
