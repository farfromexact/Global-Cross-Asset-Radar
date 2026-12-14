# 商品 Radar｜油价跌得快，欧线运价涨得够不够？

北京时间信息截点 2026-12-14 16:12。[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/manifest.json) `fc6079cf0f6858b3ae165259a50b0b01cf962d8c`。采用 12 月 14 日收盘批次，公开资料于北京时间 16:13–16:26 检索，限截点前已发布的观测。合约价格均按国内交易所原报价，持仓按手。

## 1. 一句话结论

**继续空仓。** 原油近端仍有溢价，欧线盘后涨价也未证明期货高估。等 21 日第二期指数，再按次日 EC2612 买一价重估，成本吃掉余量就放弃。

## 2. 数据质量与覆盖数表

| 范围 | 实际可见数据 | 能回答的问题 |
|---|---|---|
| [日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/radar_screen.json)与[跨月明细](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/commodity_context.json) | 14 日 15:00，16:09:21 汇编。77 个品种，806 个合约 | 同月结算价可比较。主力换月 5 个，近次月组合变更 16 个，不直接拼曲线 |
| [前一交易日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/snapshots/2026-12-11.json)及[字段复核](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/field_quality/part-001.json) | 11 日快照于 12 日补核，806 个合约逐一对齐，无新增退出，14 日昨结全部吻合 | 上一批 31 处差异分属商品期权 19 处、股指期货 12 处。14 日日终结算尚待下一交易日印证 |
| [最近夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-001.json) | 11 日晚至 12 日凌晨，归 14 日。806 份中 526 份有夜间交易记录，280 份无夜间交易，主力有记录 55/77 | 取最后有成交的完整五分钟线，不能代替交易所正式夜收，缺持仓时不推断方向 |
| [仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-019.json)、[现货代理](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-020.json)与[市场状态](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-001.json) | 各有 76 个品种的仓单、代理记录，历史窗口覆盖 20 个交易日 | 仓单按各品种 Wind 原单位比较。现货地区、等级、交割地和税费未齐，不用代理价做可交割基差 |
| [商品期权](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_index/part-001.json) | 14 日 16:04 批次，64 个品种，458 份抽样合约 | 只能比较局部波动率，分母和报价时间见第 8 章 |

外部的船后结算、周度库存和旬度流通价都比期货慢。以下分别标出观察期，尤其不把 15:05 才可见的数字塞进 15:00 的定价。

## 3. 商品仪表盘

[77 品种初筛](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/radar_screen.json)有 13 涨、56 跌、8 平。剔除主力无成交的 JR、PM、RI、WH、ZC 后，按仓库分类，能源与化工组含集运，25 个里 23 个结算下跌，中位 −3.85%。其余 47 个里 33 个跌，中位 −0.43%。改用同合约收盘对前收，分别为 22 个和 26 个下跌，中位 −2.32% 和 −0.21%。**能化领跌经得住换口径，跌幅大小却不能直接用于追空。**

表中价格为收盘／结算，收益是当前准确月份结算对昨结和对 7 日结算，持仓变化为主力／全月。取自[郑商所](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/report/part-017.json)、[化工](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/report/part-018.json)、[大商所与广期所](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/report/part-019.json)、[上期所与能源中心](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/report/part-020.json)及[逐月对照](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/commodity_context.json)。除原油元/桶、沪金元/克、集运指数点外，价格单位为元/吨。

| 品种与月份 | 收／结 | 日变 | 五日 | 持仓变化，手 |
|---|---:|---:|---:|---:|
| [原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-005.json) | 546.4 / 544.7 | −5.02% | −6.84% | +6306 / +4759 |
| [对二甲苯 PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-009.json) | 7744 / 7774 | −4.89% | −3.67% | +33349 / +30028 |
| [乙二醇 EG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-006.json) | 4671 / 4731 | −4.79% | −5.57% | +27549 / +27685 |
| [甲醇 MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-009.json) | 3002 / 3043 | −4.73% | −0.23% | +91990 / −46762 |
| [精对苯二甲酸 TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-011.json) | 5660 / 5714 | −4.19% | −2.02% | +8574 / −84468 |
| [铁矿石 I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-006.json) | 619 / 625.5 | −2.04% | −3.84% | +52682 / +61436 |
| [螺纹钢 RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-003.json) | 2938 / 2950 | −1.07% | −2.80% | +140823 / +108893 |
| [沪铜 CU2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-002.json) | 91020 / 91640 | −1.27% | −1.87% | +4242 / +24960 |
| [沪金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-001.json) | 799.68 / 800.18 | −0.50% | −0.36% | +1751 / +8057 |
| [碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-011.json) | 85060 / 84800 | +4.28% | +1.31% | +4541 / −18377 |
| [多晶硅 PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-011.json) | 32330 / 32200 | +2.84% | +3.45% | +2483 / −104 |
| [豆粕 M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-007.json) | 2877 / 2895 | −0.82% | −0.07% | +83041 / +65574 |
| [集运欧线 EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-004.json) | 3609 / 3601.5 | +1.69% | +8.74% | −1182 / −97 |

跌幅最大的 15 个全在能化组，主力增仓 7 个，但各月合计增仓只有原油、PX、乙二醇和纯苯 4 个。全表有 26 个品种主力与总持仓变化反号。乙二醇新主力增加 27,549 手，旧主力 EG2701 减少 25,715 手，其余月份合计仍增 25,851 手。甲醇 MA701 则减 143,588 手。两者都不能只读主力。

另有 16 个品种结算与收盘收益异号。[黄金](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-001.json)相对前收 789.66 涨 1.27%，相对前结 804.22 跌 0.50%。EC2701 对[前收](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/snapshots/2026-12-11.json) 3636 跌 0.74%，与表中的上涨并不矛盾。

## 4. 当前供需与合约定价的分歧

### 欧线提价很大，下一周需要兑现多少？

[EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-004.json) 15:00 收 2876、结 2881，成交 109 手、持仓 1,134 手。[上海航运交易研究所（筹）当期欧线指数](https://www.sse.net.cn/index/singleIndex?indexType=scfis)为 2497，周增 10.1%。按[6 月 18 日 V5.0 编制规则](https://www.sse.net.cn/cninfo/notice/index/202606/P020260618663282893229.pdf#page=9)，周一 15:05 发布，采上周实际离港航次的船后结算价。本期对应 7–13 日，不能用来解释 15 日才生效的提价，也无法按已知 2497 的条件卖在旧收盘价。

[最后交易日为 28 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/contract_meta/part-005.json)。按[发布日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)及[上期能源交割细则第 218 条](https://www.shfe.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)，正常交割取 14、21、28 日三期算术平均。以 2876 倒算，后两期平均须为 **(3×2876−2497)÷2 = 3065.5**，高于首期 22.77%；用结算价算是 3073。若后两期周增相同，每周须约增 14.48%。这只是交割等价门槛，里面没有剥离流动性和风险溢价。

最强反证来自船司。[MSC 11 月 11 日价表](https://www.msc.com/ja/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-nwc-mediterranean-and-black-sea)与[11 月 25 日新价表](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-north-europe-mediterranean-and-black-sea)显示，远东至北欧 20 英尺和 40 英尺普通箱报价从 3,220/4,600 美元升至 3,920/5,600 美元，均一次性上调 21.74%。新价 15 日生效，21 日样本只部分覆盖，28 日才覆盖完整一周。

单一船司多港报价不能直接换算上海结算指数。仅作压力检验，若一次涨幅完全传导并维持，后两期均为 3039.83，交割映射 2858.88，旧收只剩 17.12 点毛差。若第二期到该水平，第三期再涨 1.69% 即吃掉毛差。反过来，[马士基 11 月 16 日公布的航线调整](https://www.maersk.com/news/articles/2026/11/16/structural-changes-ae1-ae2-ae3-gemini-trans-suez)要分批实施，靠泊安排无法证明交割前可售舱位已增加。

### 中国原油跌了，最紧的月份却相对更强

[SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-005.json)前收 558.2、前结 573.5。[12 日 02:30 最后五分钟线](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-020.json)为 547.6，较两者分别低 1.90% 和 4.52%。14 日收 546.4，相对周五前收只跌 2.11%。全程 11.8 元跌幅已有 10.6 元、约 90% 在夜段完成。夜段 66 根记录成交 62,533 手，没有可用持仓序列。

对比[前收和前结](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/snapshots/2026-12-11.json)、[夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-020.json)与[日盘三个月份](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-005.json)，01 减 02、02 减 03 两个相邻价差揭示了不同的交付压力。按前收、夜末、今收，前者 11→12.2→16.4，后者 4.3→4.1→4.0 元/桶。改按前结到今结，前者 11.8→13.5，后者 7.3→4.2。01 减仓 2,773 手，02 增 6,306 手，20 个月合计 55,213→59,972 手。近端溢价只在最前段加强，单押普遍短缺和追空整个曲线都缺证据。

## 5. 产业链图

**原油、炼化与聚酯。** [IEA 12 月 11 日月报](https://www.iea.org/reports/oil-market-report-december-2026)估算 11 月全球供应环比减少 230 万桶/日。海上库存减少 9,500 万桶，陆上反增 5,700 万桶。货物到岸缓解眼前紧张，却可能减少后续在途供给。[EIA 12 月 9 日周报](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)显示，截至 4 日美国商业原油增 236.1 万桶，战略储备减 338.6 万桶，汽油、馏分油增 441.5 万、589.4 万桶。成品油积压对加工意愿不利。国内 [SC 仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-019.json) 为 3,181,000，较 11 日持平。PX 和 TA 同月都跌，按每吨 PTA 消耗 0.655 吨 PX 的情景，703 结算价差 5714−0.655×7774≈622 元/吨，未扣能源和费用，不能当净利。TA 仓单 15,915→15,255，若继续下降，原料跌价可能先改善加工余量。

**矿石与钢材。** [铁矿与螺纹仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-019.json)分别从 4,800 到 5,100、47,558 到 49,058。两者均降价增仓，矿弱于钢。[国家统计局 14 日 09:30 发布的 12 月上旬流通价](https://www.stats.gov.cn/sj/zxfbhjd/202612/t20261214_1966062.html)中，20 毫米 HRB400E 螺纹 3,129.5 元/吨，较 11 月下旬跌 0.2%。5 月期货反映更远需求，不能把两价相减当同日可交割利润。矿价下行可能减轻钢厂成本，焦炭和成材去库若不配合，钢厂利润未必扩大。

**锂盐、硅料与下游。** [锂盐仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-019.json) 13,098→13,328，主力价涨、全月减仓。[LC2701 对 02](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-011.json) 仍高 1,520 元/吨，[PS2701 对 02](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-016.json)却低 40 元/吨。同一份统计局旬报里，磷酸铁锂跌 0.1%，致密料持平于 41 元/千克。近端补库、减仓反弹均能解释盘面。若锂盐仓单连续下降且五月相对一月走强，再提高中期需求回升的权重。

**豆粕与饲料。** [M2701 对 03](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-014.json)结算高 15 元/吨，5 月又比 3 月低 234 元。同期统计局豆粕旬价涨 1.7% 至 3,215.7 元/吨。近端偏紧与远期供应缓解可以同时出现。若到港、压榨及厂库不能验证宽松，不能把远月折价当作继续做空的理由。不同时间和交割等级的价格仅作方向对照。

## 6. 统一机会榜

按 14 日日盘参考价评估，五项依次为逻辑、赔率、催化、价格、拥挤，上限 25、25、20、15、15。分数只表示研究优先级。

| 候选工具与方向 | 参考价与期限 | 五项评分及总分 | 现价判断与行动 |
|---|---|---|---|
| 集运欧线 EC2612 空 1 手 | 15:00 收 2876，测至 12 月 28 日 | 18/9/17/8/5=57 | 只重估。15:05 后没有同条件成交证据，完全传导后仅余 17.12 点，20 点总摩擦即可吃掉毛差 |

价格与薄量合并为一层，船后结算和船司提价是同一运价机制下的正反证，不重复计算，至多两层、上限 69。三次定盘规则清楚，故逻辑和催化较强。余量可能小于总摩擦，薄量又使退出困难，赔率和拥挤项低。能化方向有共振，SC2702 的夜盘已计入大部分跌幅、近月仍强，继续追空缺乏新的交付依据。其他月份或期权会改变风险来源，不据此提高分数。

## 7. 最多三张完整研究／交易卡

### 欧线 EC2612 空头只保留重估条件

[合约](https://www.shfe.cn/products/futures/index_f/ec_f/standard_ec_f/202605/t20260511_831624.html)每点 50 元，半点一跳，现金交割。下表仅测从旧收持有到交割、未提前止损的假设。总摩擦按 20 点即 1,000 元/手，含开仓费用、资金、交割费和价格偏差的压力预算。实际合同尚未确定，不能把交割情景当作随时可兑现的退出价。

| 后两期路径 | 三期交割映射 | 旧收空 1 手净损益 |
|---|---:|---:|
| 连续两周各涨 10.1% | 2757.69 | +4916 元 |
| 单次提价全传导后持平 | 2858.88 | −144 元 |
| 连续两周各涨 15% | 2890.28 | −1714 元 |
| 连续两周各涨 20% | 3029.69 | −8685 元 |

中间情景依据已排期的一次调价，不假设每周重涨，也不赋概率。总摩擦取 10、20、30 点，净额约 +356、−144、−644 元。[中银国际期货 11 月 24 日公示](https://www.bocifco.com/newsinfo.aspx?cid=7&id=49925)非日内按成交额万分之 24，若提前双边交易且两价均约 2876，仅手续费即 13.80 点；若持至交割，按开仓费加实际交割费另算，不能再加一笔平仓费。

**可观察的下一步。** 21 日 15:05 记第二期为 P₂。22 日连续交易开始后取有一手深度的同步买一 E，成本 C 以点计，末期保本线为 3(E−C)−2497−P₂。若只能假设末期持平，P₂=2800 且 C=20，则 E 必须大于 2719，最少 2719.5；若 E 已掉至 2700，交割映射 2699，运价即使不再涨仍亏 950 元。若还要扛住末期续涨 16% 的主观压力，门槛升至 2868.33，至少 2868.5。固定 E=2700 时，两条要求没有交集。价格每先跌 1 点，末期容许值就少 3 点。

这道门槛只决定是否值得重新研究。第二期延迟、难以约束末期涨幅、深度不够、费用或持仓权限不明、提价兑现超过假设，均取消。没有可靠提前退出和止损路径，当前不建仓。28 日停盘后才知正常第三期，无法看完终值再止损。较活跃的 EC2701 成交 15,454 手，却不含本期交割样本；卖近买远还引入 1 月需求风险。相同等待期内空仓净损益按零，优于承担无法管理的末次定盘。

[9 月 21 日通知](https://www.shfe.com.cn/publicnotice/notice/202609/t20260921_833507.html)与[14 日参数原值](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/contract_meta/part-005.json)对应 20% 板幅、22% 保证金。按结算 2881，名义 144,050 元，22% 约 31,691 元；[临交割规则](https://www.shfe.cn/regulation/ineregulation/businessmethods/riskcontrol/202607/t20260721_832649.html)末日前第二个交易日起最低 30%，等价 43,215 元，需考虑前一日结算追保。以结算为起点，一次、两次同幅不利冲击约损 28,810、63,382 元，未计扩板、流动性消失及交割偏差。保证金不能封顶损失。

## 8. 商品期权专项

[64 组抽样](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_index/part-002.json)逐份统计，458 份中 IV、Delta、Gamma 分别有效 359、446、446；361 份有成交的合约中分别为 359、361、361，成交量未知 0。缺 IV 的两只有量合约为 [PD2702-P-220](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_GFEX_PD/part-001.json) 和 [FU2701P5000](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_SHFE_FU/part-001.json)。[局部平值可用 56 组](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_surface/part-001.json)，全曲面和执行就绪均为零。要求有量、有 IV，双翼绝对 Delta 离 0.25 均不超过 0.02，仅 10 组通过；收紧至 0.01 余 4 组，放宽到 0.025 有 14 组。

[SC2702 美式期权](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_INE_SC/part-001.json) 2027 年 1 月 13 日到期。以标的结算 544.7 就近取 540，认购、认沽 IV 43.12%、42.88%，均值 43.00%，高于[同合约 20 日结算收益年化波动](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/report/part-020.json) 35.37%。C600 Delta 0.2531、P510 为 −0.2741，后者超出 0.02 容差。认购减认沽 −0.11 个波动率百分点只算邻点差。没有同标的第二个可比到期。

540 双买按两腿收盘 30.80 加 24.25 为 55.05 元/桶，结算相加却是 63.35。两腿最后卖价 32.85 和 25.30 的时间分别为 14:59:48 和 14:59:33.5，不能认定可同时成交。若静态以 55.05 支出持至到期，忽略费用，支付为到期标的与 540 的绝对差，保本 484.95 和 595.05。以下改看持有三天。用零利率 Black–76 欧式近似，不计提前行权和对冲，起点 F=546.4、剩 30/365 年、IV 43%，模型 53.64 元/桶。三天后余 27 天，重新估值如下。

| 标的期货 | IV 35% | IV 43% | IV 51% |
|---|---:|---:|---:|
| 530 | 41.40 | 50.53 | 59.70 |
| 546.4 | 41.56 | 50.92 | 60.29 |
| 563 | 45.82 | 54.67 | 63.72 |

平盘同波动约损 2.72 元/桶；跌到 530 同时降波，反而损 12.24 元/桶。实际权利金、费用和美式行权会改变结果。买波动需要更大实现幅度，卖波动则暴露于供应中断跳空，当前都不优于空仓。

相较之下，[LC2705，2027 年 4 月 8 日到期](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_GFEX_LC/part-001.json)的 C102000 与 P75000 为 +0.2447、−0.2456 Delta，IV 41.32% 和 39.17%，差 +2.15 个百分点。成交仅 12 对 436 手。即使双翼符合标准，也推不出全链多头拥挤。

## 9. 下一合法交易窗口风险地图

[交易时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)与[休市安排](https://www.shfe.com.cn/services/calenderandholidays/holiday/)下，14 日 21:00 至 15 日 02:30 为 SC、AU 下一夜盘，归 15 日。[SC2702 到期参数](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/contract_meta/part-006.json)与[6 月 23 日交易所通知](https://www.shfe.com.cn/publicnotice/notice/202606/t20260623_832249.html)对应 14% 板幅、16% 一般保证金，按每桶计算的跌幅不能视作每手损失上限。EC 仅日盘，15 日 08:55 竞价、09:00 连续。此前夜间跌幅已在 14 日日盘体现，不重复计作今晚催化。若夜间油价跳升，同时前两个价差都扩大，应先撤回供给宽松推断。若只有 01 走强，继续区分临近交割与普遍供给问题。

## 10. 未来24小时／7天事件

- **15 日**，北欧新报价生效，询价与实际装船分开看。若可售舱位未显著回升，不能仅凭报价高于旧指数做空。
- **16 日 23:30**，[EIA 常规周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)。若商业油和两类成品油转为同步去库，且中国 02 对 03 溢价恢复，削弱追空依据。若库存继续增加而前端价差同步收窄，才重新研究空头。
- **17 日起**，EC2612 进入最后交易日前第七个交易日的限仓阶段，一般客户单向上限按规则降至 360 手。**21 日 15:05** 核第二次定盘。24 日起再降至 120 手，虽在七天以外，已影响持有选择。若交易所临时调整，以新公告为准。

## 11. 最终行动四行

A. 继续空仓，原油近端结构分化，集运欧线缺少盘后可成交的安全余量。  
B. 等 EC2612 第二次定盘后按第 7 章重估，买一落到压力情景保本线或以下就放弃。  
C. 继续观察 16 日美国成品油库存与 SC 两段月差是否同步。  
D. 回避把主力增仓读成全品种新增空头，也回避仅凭历史波动较低卖出原油期权。

