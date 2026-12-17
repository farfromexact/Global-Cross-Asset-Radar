# 商品 Radar｜油价再涨一段，买哪一档看涨期权还能挣钱？

北京时间信息截点：2026-12-17 18:52（10:52 UTC）。仅用 [China-Commodities-Engine · daccc1373d757dc8bb27e0f2d3e389f6b5689d01](https://github.com/farfromexact/China-Commodities-Engine/commit/daccc1373d757dc8bb27e0f2d3e389f6b5689d01)，18:48:04 提交。外部原件于当日北京时间 18:54 至 19:03 检索，限截点前已公开的观测。下文均为北京时间，金额为人民币，另注除外。

## 1. 一句话结论

**继续空仓，不追原油。** 油轮遇险还没坐实中国到港短缺；明天只有装运受阻、SC2702 守住今日收盘且 610 看涨足够便宜才重估，缺一就取消本周方案。

## 2. 数据质量与覆盖数表

能区分同一合约的上冲、移仓和结算差异，不能把日终期权样本当成一张同步可交易的链。

| 证据 | 可用范围 | 决策边界 |
|---|---|---|
| [12/17 全品种](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/radar_screen.json)、[相邻日逐月配对](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/commodity_context.json) | 15:00 日终，期货 18:24 生成，摘要 18:48；77 个不同品种，12/16 和 17 日各 806 张期货合约全部一一对上，新增、退出与持仓缺项均为 0 | 72 个主力有成交。3 个主力换月，2 组曲线换对；27 个品种缺曲线标准分，其中 5 个无合格近次月对。不拼主力历史 |
| [20 日同约窗口](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/market_state/part-001.json)、[结算追验](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/field_quality/part-001.json) | 11/20 至 12/17；当日期货 806、商品期权 452 条结算尚需后续同合约昨结验证，非空缺 | 当日昨结与上日结算逐约一致；[交易所对照](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/report/part-024.json)源日为 11/11，不称已完成当日官方核价 |
| [12/16 晚至 17 日凌晨](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/night/part-001.json) | 18:37 生成，503/806 张有成交时段记录；55/77 主力有末根成交五分钟线，其余 22 无夜盘成交记录 | 按 12/17 交易日使用，不是 17 日晚；无成交不等于漏采，不推夜盘仓位 |
| [12/17 期权](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/options_quality/part-001.json)、[抽样范围](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/options_index/part-002.json) | 18:26 生成，64/64 个目标品种、452 张抽样合约；有成交 337，零成交 115，量未知 0 | 全样本 IV 337/452、Delta 435/452、Gamma 435/452；成交样本三者各 337/337。仅供应商字段可读，不等于全链或参数无误 |
| 产业原件 | 11 月全球油市、中国加工、马来西亚棕榈油；12/11 止美国库存；12/16 海事通报；12/17 海外盘中价 | 低频数据限定短缺解释。对同品质、同交割地、同税费的中国原油现货及最新逐船到港，**外部检索未获得可靠数据**；不用代理基差做套利 |

## 3. 商品仪表盘

**这轮强在油和化工，不只是报价基准造成的。** 全表按同约收盘对前收为 62 涨、10 跌、5 平，结算对昨结为 58 涨、14 跌、5 平；**12/77 反号**。能源化工分类有 23/26 收涨，有色贵金属 14/14 收涨，后者中的金银却双双结算下跌。

下表为 12/17 主力；日收、日结分别对前收、昨结，五日为同合约结算收益，单位 %。持仓变化为手；价格除金（元/克）、银（元/千克）、油（元/桶）、欧线（点）外均元/吨。行内为期货原件，收益与持仓按[逐月及会话明细](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/commodity_context.json)和[郑商所等](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/report/part-017.json)、[大商所](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/report/part-018.json)、[广期所及上海](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/report/part-019.json)同约记录。

| 链条与合约 | 收盘 | 日收 | 日结 | 五日 | 主力 / 各月持仓变化 |
|---|---:|---:|---:|---:|---:|
| [原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-005.json) | 579.3 | +7.52 | +5.22 | −3.12 | −2,972 / −3,916 |
| [燃料油 FU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-002.json) | 3,666 | +6.60 | +5.55 | −5.27 | +22,054 / +10,846 |
| [液化气 PG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-007.json) | 5,797 | +7.19 | +5.49 | −0.46 | +6,087 / +3,691 |
| [对二甲苯 PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-009.json) | 8,298 | +5.36 | +4.14 | −0.51 | +8,785 / +12,437 |
| [PTA TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-011.json) | 6,014 | +5.47 | +4.06 | −0.57 | +106,587 / +126,942 |
| [焦煤 JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-006.json) | 1,409.5 | +1.84 | +1.82 | +3.44 | +26,040 / −806 |
| [铁矿 I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-006.json) | 627 | +0.48 | −0.40 | −3.18 | −4,815 / −13,002 |
| [黄金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-001.json) | 797.50 | +0.07 | −0.96 | −2.92 | +1,701 / +3,841 |
| [白银 AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-001.json) | 10,348 | +2.15 | −0.84 | −7.81 | +8,340 / +16,626 |
| [碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-011.json) | 90,840 | +1.82 | +2.52 | +8.64 | +11,683 / +318 |
| [多晶硅 PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-011.json) | 33,800 | +1.02 | +0.15 | +9.53 | +2,629 / −4,775 |
| [棕榈油 P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-007.json) | 9,193 | +1.49 | +2.47 | +4.55 | −10,404 / −37,613 |
| [红枣 CJ705](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-008.json) | 5,005 | −3.38 | −1.83 | [−7.38](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/report/part-016.json) | +19,990 / +26,478 |
| [集运欧线 EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-004.json) | 3,739.5 | −0.25 | +0.31 | +7.33 | −2,109 / +178 |

主力与各月合计持仓变化**19/77 反号**。增加、减少、零变化分别 43/29/5 与 32/39/6，两组价格及持仓比较均无缺失。五个价格双平的 JR、PM、RI、WH、ZC 主力皆零成交；WR2701 主力减 1 手而全月合计不变，不算反号。[豆二](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/report/part-017.json)换至 B2703 增 14,165，原 B2701 减 20,024，全月反减 1,004；[纯苯](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/report/part-018.json) BZ2702 增 1,762、原 BZ2701 减 804，全月增 1,265；[锡](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/report/part-020.json) SN2702 增 2,279、原 SN2701 减 1,274，全月增 992。纯苯和液化气的曲线配对也变了，不能用滚动月差跳动证明挤仓。

**把夜盘拆开看。** 下列均为前收 → 夜盘最后成交五分钟线 → 日盘收盘，括号为两段绝对变动。[SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/night/part-020.json) 538.8 → 559.1 → 579.3（+20.3、+20.2），02:30 末值对前收 +3.77%、对昨结 534.7 则 +4.56%；[黄金](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/night/part-003.json) 796.96 → 784.48 → 797.50（−12.48、+13.02），[白银](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/night/part-001.json) 10,130 → 9,953 → 10,348（−177、+395），均至 02:30。油两段都涨，金银都是白天收复夜跌。至前晚 23:00，[燃料油](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/night/part-008.json) 3,439 → 3,518 → 3,666（+79、+148），[液化气](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/night/part-015.json) 5,408 → 5,438 → 5,797（+30、+359），后者主要涨在白天。

## 4. 当前供需与合约定价的分歧

**市场付了二月风险的钱，但还看不见整条近端曲线都在争夺实货。** [英国海事贸易行动办公室 12/16 第 251-26 号通报](https://www.ukmto.org/-/media/ukmto/products/20261216-ukmto_warning_251_26.pdf?rev=e5a9b18270ea4b66b804ab70a46872b5#page=1)证实巴士拉附近发生油轮受损事件，系延迟报告；没有给出对华减装数量。下表由[同约期货](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-005.json)与[同刻夜盘记录](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/night/part-020.json)按近月减远月重算，元/桶；日终为各腿最后成交，并非同步组合成交。

| 价格或月差 | 12/16 收 | 12/17 02:30 | 12/17 收 | 昨结 → 今结 | 成交 / 期末持仓（手） |
|---|---:|---:|---:|---:|---:|
| SC2701 | 555.9 | 572.3 | 586.0 | 553.3 → 575.6 | 10,385 / 3,212 |
| SC2702 | 538.8 | 559.1 | 579.3 | 534.7 → 562.6 | 129,004 / 32,888 |
| SC2703 | 535.1 | 553.1 | 572.7 | 531.3 → 559.7 | 19,246 / 12,809 |
| 一月－二月 | 17.1 | 13.2 | 6.7 | 18.6 → 13.0 | — |
| 二月－三月 | 3.7 | 6.0 | 6.6 | 3.4 → 2.9 | — |

- **最强多头解释**：若已经装船的货能赶上一月、现在延误的船只影响二月，合理表现恰是二月同时跑赢一、三月。一月减仓 2,377 手（−42.53%），还受 12/21 自然人退出影响，不能拿一二价差变窄就否定二月风险。
- **检验**：二三收盘价差扩大 2.9，但结算价差反缩 0.5。二月收盘高于结算 16.7，三月高出 13.0，两腿差 3.7，正好解释收盘 6.6 与结算 2.9 的全部差距。这更像尾段把二月抬贵，尚非整日都缺油。若三月维持结算 559.7，二月结算至少要到 566.3 才能把 6.6 的收盘溢价留住；若三月也涨，门槛等量上移。只做二三正套，即便判断对了、下一次结算达到 6.6，从今天的收盘差起算，毛利仍为零。二月成交最活跃，但 1 手多二月、1 手空三月每 1 元差仅值 1,000 元，两腿各按第 7 章 0.60 元的成本预算，需升至 7.8 才保本。
- **落地证据**：[Wind 品种仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-018.json)原油 12/16 → 17 为 3,181,000 → 3,181,000，无变化。该表为品种原生单位，未核同日交易所原单，不折吨、不与全国库存混用。判断翻转需要货主、港口或承运人给出原定与改后船期、装量和目的港，证明影响的是可交付二月的油；若有替代货按时到港，风险事件不再构成这笔多头的理由。

**美国去库也没证实需求抢跑。** [EIA 12/16 发布、12/11 止周库存](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_NUS_W.htm)对 12/4：含战略储备原油减少 603.8 万桶，战略储备占 396.4 万桶；商业原油仅降 207.4 万桶。汽油增 310.9 万、馏分油增 63.7 万，三项合计反增 167.2 万桶。汽油增量中 310.1 万是调和组分，不能反过来断言终端需求崩塌；全部非战略储备石油库存仍降 88.7 万桶。[同周供需表](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm)显示进口原油 644.4 → 550.0、炼厂投入 1,744.2 → 1,717.0 万桶/日，进口比加工降得更快。两张表是一套证据，都早于本周海事事件。

## 5. 产业链图

**原油最怕把在途减少读成岸上短缺，PTA 最怕把成本上涨读成利润扩张，棕榈油最怕只看减产。**

**① 中东供给 → 海运 → 炼厂 → 燃料。** [IEA 12/11 月报](https://www.iea.org/reports/oil-market-report-december-2026)估计 11 月全球供应环比降 230 万桶/日、炼厂加工回升 140 万桶/日，确实偏紧；但观测总库存减 3,800 万桶中，在途减 9,500 万，倒推陆上反增 **5,700 万桶**，中国陆上库存八个月来首次回升。[国家统计局 12/15 发布](https://www.stats.gov.cn/sj/zxfb/202612/t20261215_1966079.html)的 11 月规上原油产量 1,789 万吨、加工 5,899 万吨，后者同比仍降 3.1%。按日均加工 196.6 减产量 59.6，三天差额约 411 万吨，需由进口及库存等衔接；这只是量级，不是本周断供估计。

若航程推迟而岸上仍能缓冲，原料先涨反会压缩炼厂利润。[燃料油](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-002.json)一三结算差 101 → 90 元/吨、[液化气](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-007.json)一二结算差 282 → 268 元/吨，均未扩大。只有同口径产品裂解与到港同时验证，才把产品补涨当作需求证据；不同硫含量和桶吨换算未对齐，不做跨市套利。

**② PX → PTA → 聚酯。** [华润材料 2024/5/24 公告，第 6 页](https://static.cninfo.com.cn/finalpage/2024-05-24/1220156277.PDF#page=6)曾采用每吨 PTA 耗 0.654 吨 PX，按月均现货、汇率及税费结算。合同已过期，仅借物耗做同月敏感性，不是今天的公司盈利预测。取 TA703 − 0.654 × PX703：前收 551.10 → 前晚 23:00 的 558.78（[TA 5,762](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/night/part-024.json)、[PX 7,956](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/night/part-018.json)）→ 收盘 587.11 元/吨。PTA 涨 312 元，原料解释约 276 元，**仅余 36 元**；用结算算则 552.49 → 570.59，只余 18.10 元。物流、能源或现货折价多出这点就抹掉改善。

[PTA 仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-018.json)从 13,249 降至 1,717（−87.0%，Wind 原生单位），但[一三月结算差](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-011.json)从 146 缩至 118 元/吨。注销或交割流转也会令仓单下降；未见下游订单与同口径现货加工差同步扩大，不追利润。对冲若用 3 手 TA 对 2 手 PX，按[TA](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/contract_meta/part-014.json)、[PX](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/contract_meta/part-012.json)原始合约乘数各 5 吨，多对冲 0.19 吨 PX；期货价差不是厂家的无风险加工费。

**③ 棕榈油产地 → 出口 → 国内远月。** [马来西亚棕榈油局 11 月初值，12/10 海关截数](https://bepi.mpob.gov.my/stat/web_report1.php?val=202675&val1=11)及[月报表 1](https://bepi.mpob.gov.my/images/mid-year-review/2026/Laporan%20Prestasi%20Nov%202026.pdf#page=1)：产量环比少 274,134 吨，出口却少 280,921 吨，按月报表 1，月末库存反增 78,493 至 3,701,182 吨（网页表为增 78,491 至 3,701,181 吨，以下门槛仅差 2 吨）。若其余月度流量不变，出口须从 1,431,132 增至 **1,509,625 吨**才停止累库；若再减产 10 万吨，门槛降至 1,409,625 吨。[国内 P2701－P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-007.json)结算差从 −510 扩至 −547 元/吨，[国内仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-018.json)原生值 1,901 → 4,301，短端并不急。若产地继续减产且国内近月贴水收窄，再重估远月；不把油价带来的生柴替代预期当成已发生的出口。

**其他异动。** [新能源](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-011.json)锂与多晶硅五日涨幅突出，但一月分别减仓 13,372 和 6,641 手，[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-018.json)分别为 10,407 → 9,992 与 11,280 → 11,280；等近月退出后再验去库。焦煤一月减 37,838 手，五月的增仓不能证明新需求，等铁矿和钢厂利润共同确认。红枣和欧线分别要看交割等级可用量、对应月份实际结算运价，不把增仓当新空，也不用欧线集装箱运价对冲油轮运费。

## 6. 统一机会榜

**只有一个值得继续算的方向，不值得按现价买。** 空仓是比较基准，既没有期权耗时，也会错过突然断供时的跳涨。

| 候选与方向 | 12/17 参考价及持有期 | 逻辑 /25 | 赔率 /25 | 催化 /20 | 价格与期限 /15 | 拥挤与技术 /15 | 总分 / 行动 |
|---|---|---:|---:|---:|---:|---:|---|
| 1．买 1 手 SC2702C610 | [14:59:35 卖一 16.00 元/桶、1 手](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/options_INE_SC/part-001.json)，以 12/24 日盘退出估值 | 16 | 5 | 13 | 6 | 6 | **46/100，仅观察** |

两层独立支持，最高 69：① SC2702 两段上涨，成交 129,004 手，但 20 个月份合计持仓 60,721 → 56,805，不能推新多；④ 海事事件使延误具有现实路径，但具体损失未知。② 二三月差对收盘和结算结论相反，③ 陆上缓冲与缺少对华减装证据，⑤ 看涨报价本身都不给多头加证据。逻辑保留供应扰动，催化有时间压力而无已证货损，最大扣分在回到近月高位也只赚小额、行权价附近流动性偏薄。未来低价情景不与本价混排。

## 7. 完整研究卡｜SC2702C610 能否买到合算的上行？

**就算油价一周涨回 613.4，买得贵仍可能只挣 2 元多，或者到期亏掉大半权利金。** 这是[SC2702 近 20 日最高结算](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/market_state/part-011.json)（12/3），比当前收盘高 5.89%，约为按 20 日结算波动率换算的 1.09 个五日标准差，只是反弹压力测试，不是公允价值。选择二月是为了覆盖航程延误，避开一月交割退出；不主张预测海事冲击的概率。

**比较口径。** [上期能源期权合约手册，第 9 页](https://www.shfe.cn/products/option/energyandchemical/sc_o/brochure/202106/P020240320695775020687.pdf#page=9)：每手对应 1,000 桶，权利金最小变动 0.05 元/桶，美式。[样本到期日](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/options_INE_SC/part-001.json)为 2027/1/13，与一月倒数第 13 个交易日推算相符，节假日调整以交易所为准；[标的最后交易日](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/contract_meta/part-006.json)为 1/29。以 12/17 收盘距到期 27 天、12/24 收盘余 20 天计，采用期货美式二叉树（650、651 步均值，期货无漂移，年贴现 2%，实际日数/365，每节点比较行权与续持）。均为可比时点估值，非收盘成交承诺；不展期，不持至行权。

每桶从历史卖一另扣 C610 **0.80**、C650 **0.20**：退出半价差分别 0.60、0.025，另留手续费及资金 0.10 和余量 0.10、0.075；实际可能更高。假设买入成本已含跨到卖一，不重复扣开仓半差。长权不转期货，按权利金和全部费用预算承受损失。表中单位为**元/手**，不假设止损先成交。30% 为事件消退的压力，不是预测；38.24% 锚定同约历史；高波动看 55%。

| 12/24 标的 / 退出 IV | C610 估值，元/桶 | 参考买价 16 净损益 | 假如确认后仅付 5.45 的净损益 |
|---|---:|---:|---:|
| 回到 613.4 / 38.24% | 23.56 | +6,760 | +17,310 |
| 同样涨到 613.4 / 30% | 18.87 | +2,069 | +12,619 |
| 横盘 579.3 / 30% | 5.61 | −11,191 | −641 |
| 退回结算 562.6 / 30% | 2.54 | −14,258 | −3,708 |
| 跳回昨结 534.7 / 55% | 5.84 | −10,957 | −407 |

**先算可行性，再谈触发。** 用全损预算 L 而非止损，主观要求压力目标的净赚 G 至少为 2L。若 12/24 回到 613.4、IV 降到 30%，可容纳的买价不超过 18.8695÷3−0.80＝5.4898，向下取整到 **5.45**。以 16 买，压力目标 G/L＝2.0695/16.8＝0.12，简化为仅目标和全损两态时保本胜率 89.0%；5.45 买才有 12.6195/6.25＝2.02 和 33.1%。两者都不是实际胜率。退出 IV 30% 时，前后两档保本油价约 609.47、581.85；这也解释低价买入后油价不动仍可能亏。

| 观察卡，不是挂单 | 判定 |
|---|---|
| 信号与最早重估 | 12/18 日盘至 14:55 前，先有可核的对华二月相关减装或延误且无替代，再看 SC2702 最近成交不低于 579.3，同刻 C610 可买一手价格不高于 5.45；仅在证据已发布后用新报价复算，无同步记录不算触发。14:55 只是给收市留余量 |
| 当前状态与可行范围 | 当前没有已核船货缺口。以 12/18 余 26 天试算，固定 Wind IV 41.13% 要油价不高于约 547.63 才值 5.45，与 579.3 下限**无交集**；油价恰为 579.3，模型 IV 要低至约 25.99% 以下。即使降至 25%，理论交集也仅约 579.3–581.3，尚未给卖方加价留空间 |
| 不做与退出 | 船货补足、时限内缺任一条件或重算不足 2 倍即取消，不把触发前低价当成交。若仅做模拟，装运恢复或油价跌破 562.6 即按其后可卖价退出，最迟 12/24 日盘收市前平仓；若无法卖出按全损预算，避免自动行权。上表是未提前退出时的收盘附近估值，跳空越过失效点则按实际首个可卖价，不能再赚后来的反弹 |

例如 12/21 提前跌至 562.5、余 23 天、IV 30%，模型价约 3.17，按 16 或 5.45 买入的单手损失约为 13,634 或 3,084 元，退出后不再计算 12/24 反弹。

5.45 这个边界非常薄：退出 IV 低于约 29.79% 就不足 2 倍；若总摩擦从 0.80 增至 1.40，最高可付降为 4.85。即使多头成立，波动率大幅下降才买得到；油价走到目标时，波动率还要从买入条件回升，或者油价必须涨得更高、更早。**没有理由预设这种组合会出现，故不启动交易。**

**最强线性替代：买一手 SC2702。** [标准合约](https://www.shfe.cn/products/futures/energyandchemical/sc_f/standard_ag_f/202312/t20231205_331279.html)每手 1,000 桶、每跳 0.1 元/桶，报价不含税。往返成本假设 0.60 元/桶（手续费预留 0.10、双向各两跳、资金 0.10），按 579.3 到 12/24 的 613.4、579.3、562.6，分别 +33,500、−600、−17,300 元。562.6 是放弃日尾溢价的止损参考，非损失上限。目标/计划损失为 1.94，二态保本胜率 34.1%；确认后若仍要 2 倍，入场不得高于 578.93，已低于确认底线。若跳至 534.7 才能退出，亏 45,200 元，入场上限进一步降至 560.33。期货最小一手的计划损失已超过当前一手看涨的全损预算，不能用分数手伪造等风险。

[上期能源 6/23 通知](https://www.shfe.cn/publicnotice/notice/202606/t20260623_832249.html)与[12/17 原始参数](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/contract_meta/part-006.json)均指向二月一般持仓 16%、限幅 14%。按结算 562.6 保证金约 90,016 元，按参考成交价约 92,688 元，非经纪商实收。[7/6 风控细则第十六条](https://www.shfe.cn/regulation/ineregulation/businessmethods/riskcontrol/202607/t20260721_832649.html)规定若首日构成单边市，次日幅度增加 3 个百分点、保证金相应至少 19%。极端假设首日也结在跌停，连续两次下限量级 483.84、401.58，按 579.3 持有含成本约亏 9.61 万、17.83 万元；首日按 19% 计次日保证金仍约 9.19 万。不能平仓时须同时补足盯市损失与保证金。例未取整到交易所停板价，临时调整或经纪商加收会改变结果。

## 8. 商品期权专项

**同样支付 16 元/桶，是买一张 610 还是两张 650？决定结果的是油价何时到、两档波动率怎么变。** [SC2702 期权原始报价](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/options_INE_SC/part-001.json)共 10 张，7 张有成交，只有 1/13 一期，不能比较期限结构。日终 IV 和 Delta 是 Wind 字段；不假定与任一盘口同秒，亦不把结算价当权利金成本。

| 期权 | 结算 / 收盘 | IV / Delta | 成交手数 | 买一 / 卖一（手）与时刻 |
|---|---:|---:|---:|---|
| C560 | 30.50 / 36.90 | 42.22% / 0.6371 | 1,530 | 35.25 / 38.00（1 / 1），14:59:55 |
| P560 | 27.90 / 18.30 | 43.38% / −0.3646 | 363 | 17.60 / 18.30（4 / 1），14:59:53 |
| C610 | 12.50 / 14.00 | 41.13% / 0.3427 | 487 | 14.80 / 16.00（1 / 1），14:59:35 |
| C650 | 5.30 / 8.00 | 47.21% / 0.2031 | 11,357 | 7.95 / 8.00（1 / 3），15:00:00 |
| P520 | 11.80 / 7.50 | 46.21% / −0.1787 | 568 | 7.15 / 7.30（13 / 7），14:59:55 |

560 是样本中最接近结算 562.6 及收盘 579.3 的行权价，两侧平均 IV 42.80%，不是精确平值。以绝对 Delta 距 0.25 不超过 0.03 为准，最近的 C650、P520 仍分别差 0.0469、0.0713。不报 25Δ 风险逆转，不推做市商净敞口。[SC2702 逐日结算收益](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/market_state/part-011.json)按样本标准差乘 √252，20 日为 38.24%，去掉今天的前 19 个观测为 33.71%，最近五日却达 58.94%，由 12/14 的 −5.02% 和今天 +5.22% 主导。窗口一换，贵贱就变了，不能凭 20 日波动率卖尾部。

**等权利金检验。** C610 与 C650 盘口相差 25 秒，以下只比较两种独立预算，非同时成交。12/24 到 613.4 时，按第 7 章费用，一张与两张净损益分别为：

| 退出情景（610 / 650 的 IV） | 1 × C610 | 2 × C650 |
|---|---:|---:|
| 各自仍为 41.13% / 47.21% | +8,405 元 | +10,127 元 |
| 同降至 38.24% / 38.24% | +6,760 元 | +1,215 元 |
| 同降至 30% / 30% | +2,069 元 | **−6,222 元** |

固定 650 为 47.21%，610 只需回到约 44.15% 就追平两张 650。即使两档原 IV 不变，若同样的反弹迟至 12/28 才出现，余 16 天，净利约 5,938 对 5,095 元，排名也翻转。这是另一个时间情景，不是延期承诺。若一周后横盘在 579.3，650 的 IV 升至 55%，单张也只约值 8.00，扣成本仍亏约 200 元。故宁愿研究更靠近标的的 610，不豪赌高执行价持续变贵。

**更便宜的组合也有陷阱。** 买 1 张 C610、卖 1 张 C650，异步净支出 16−7.95＝8.05，反向平仓 14.8−8＝6.8，静态差已达 1.25。若假设确能以 8.05 买入，另扣两腿共 1.00 元/桶（含退出、手续费和资金预算），12/24 两档同为 38.24%，油价 613.4 时净值变化为 (23.56−8.81−9.05)×1,000，净赚约 5,703 元；横盘约亏 2,313，回到 562.6 亏 5,044。若只降 610 至 30%、650 仍 47.21%，即使涨到 613.4，仍是 (18.87−13.26−9.05)×1,000，**净亏约 3,444 元**。

按[上期能源期权细则第 46、47 条](https://www.shfe.cn/regulation/ineregulation/businessmethods/trade/202606/t20260622_832194.html)，未计组合优惠的 650 卖方保证金例为 5,300＋max(90,016−43,700，45,008)＝51,616 元，不能把 8,050 元净支出说成全部资金。短腿可能提前被指派，异步拆腿还会暴露方向风险。仅作到期对照：若到期仍是 613.4，610 毛内在价值 3.4、650 为 0，价差毛支付也仅 3.4；以上持有期盈利并不保留。不给这组价差执行资格。

**与油无关的参数隔离。** [品种到期汇总](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/commodity_context.json)及[甲醇](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/options_CZCE_MA/part-001.json)、[PTA](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/options_CZCE_TA/part-001.json)等逐合约明细中，FG、MA、OI、PK、RM、SF、SH、SM、TA、UR 的 703 共 54 张、48 张有成交，标记到期 2027/2/11，落在[国办 11/5 公布的 2/5–13 春节假期](https://www.forestry.gov.cn/lyj/1/szxx/20261105/695102.html)内；[PX703 六张](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/options_CZCE_PX/part-001.json)标 1/27，不在其中。以[郑商所甲醇合约](https://www.czce.com.cn/cn/rootfiles/2024/03/26/1708572241789969-1708572241836105.pdf#page=14)为例，按前月 15 日含当日向前数第三个交易日，暂排 2/3，交易所可另定。未核交易所最终日历前不重写日期，保留价格，隔离这些期权的期限、IV 和敏感度推断；不据此断定供应商计算也用了错误时钟。

## 9. 下一合法交易窗口风险地图

**最近的风险窗口是今晚，不是明早。** 据[上期所交易时段](https://www.shfe.cn/services/calenderandholidays/tradinghours/)与[2026 年休市安排](https://www.shfe.cn/services/calenderandholidays/holiday/)，12/17 周四晚 20:55 起集合竞价、21:00 连续交易，归 12/18。原油及期权、金银至次日 02:30，燃料油至 23:00；郑商所[PX](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207143825910.pdf#page=1)、[PTA](https://www.czce.com.cn/cn/uploadfile/2024/11/19/20241119163530748.pdf#page=2)夜盘常规至 23:00。届时聚酯链先闭市，不能假定随后原油跳空有同步对冲腿。

美国上周数据和海运风险已有机会进入国内盘。日盘后，[路透 12/17 报道](https://www.reuters.com/business/energy/oil-prices-rise-middle-east-tanker-attacks-revive-supply-concerns-2026-12-17/)的 16:54 快照显示布伦特、WTI 期货各 87.57、79.71 美元/桶，较各自前结约 +1.6%、+1.8%，并非 15:00 后新涨这么多。未对齐月份、品质、汇率与运费，不能按这两个百分比给 SC 开盘定价。上跳常使权利金先贵，下跳则可能破坏原假设，均不抢夜盘。

## 10. 未来24小时／7天事件

| 北京时间 | 观察与改判 |
|---|---|
| 今晚至 12/18 日盘 | 港口、货主或承运人若证实原定对华装运延后且无替代，才按第 7 章重估；同一事件重复报道不算新证据。下一份仓单与日结若在收市后才出，只供复盘；二三结算差仍不及 6.6，不能证明收盘溢价持久 |
| 12/21 闭市前 | 据[上期能源风控细则第 66 条](https://www.shfe.cn/regulation/ineregulation/businessmethods/riskcontrol/202607/t20260721_832649.html)和[中信期货 11/23 提示](https://www.citicf.com/e-futures/content/000211/827053)，不能开收规定发票的个人客户 SC2701 持仓须归零；一月腿无法陪同二月策略走到 12/24。近月减仓和价差变化先排除交割因素 |
| 12/23 23:30 | [EIA 预定发布日](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_NUS_W.htm)与[例行时间](https://www.eia.gov/petroleum/supply/weekly/schedule.php)：美东标准时间 10:30。若进口回升、炼厂投入也回升而商业原油与主要成品仍齐降，需求解释才强于本周；再现进口下滑伴原油去库不够。此时原油仍可交易，燃料油已闭市 |
| 12/24 日盘结束前 | 本轮估值截止。即使运输冲击未解，也不把 1/13 到期支付或更晚的反弹塞进这一周的收益 |

## 11. 最终行动四行

A. 现在做什么：**继续空仓**，二三月差未获结算确认，原油期权已为快速上涨收取不低的价钱。  
B. 等条件的候选：榜 1 SC2702C610 只在 12/18 14:55 前有对华二月相关减装或延误且无替代、SC2702 不低于 579.3、同刻一手卖价不超 5.45 时按第 7 章重估，缺一取消。  
C. 继续观察：12/18 结算能否留住二三月 6.6 元溢价，12/23 23:30 再看美国去库是否有加工需求支持。  
D. 应回避的新仓：不追 SC2702、不用 650 深虚值看涨替代 610，也不借临近交割的一月腿押短缺。

