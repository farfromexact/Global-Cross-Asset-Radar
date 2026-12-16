# 商品 Radar｜多晶硅三四月价差中的交割品变化

北京时间 2026-12-16 16:48 截点。商品仓 China-Commodities-Engine 固定提交 `e4e3016ed2a8233a3b17f0cf1741eb74505e3550`，采用 [12 月 16 日 15:00 日终快照](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/overview.json)，16:37:57 提交。公开资料于当日 16:51—17:01 回查，只用截点前已发布部分。下文均为北京时间。

## 1. 一句话结论

**继续空仓。** [多晶硅 PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-011.json) 大涨，但[上周硅料仍在累库](https://finance.sina.com.cn/money/future/fmnews/2026-12-14/doc-inkeahen4077604.shtml)。下周一只在硅料显著去库、硅片不再累库且期价回踩时重估做多，缺一就放弃。

## 2. 数据质量与覆盖数表

今天可以区分涨价与移仓，也能核算换交割标准的影响。仓单的品级分布、实际货权和新标货物成交仍需另证。

| 范围 | 有效观测 | 可以支持的判断 |
|---|---|---|
| [全表](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/radar_screen.json)和[合约明细](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/index.json) | 77 个品种、806 个合约，693 个有成交。72 个主月有成交，7 个换主月，6 个缺流动性月差，13 组曲线换腿 | 以当日主月回看同一合约，曲线换腿不接续 |
| [前日原件](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/snapshots/2026-12-15.json)与[本日复核](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/field_quality/part-001.json) | 前日字段最后更新 17:01:44。两日交集 786 个，新增、退出各 20 个。786 个昨结全部对上，含 PS2704 的 32,170 | 前日原始零值已按有效值核对。当日 806 个结算均待下一交易日昨结印证，未作缺失处理 |
| [12 月 15 日晚至 16 日凌晨](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/commodity_context.json) | [513 个合约](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/radar_screen.json)有夜盘末笔所在已完成 5 分钟线，含 55 个主月。其余 293 个未见夜间交易 | 可拆分价格，不能推算夜间净增仓或把末值当官方夜收 |
| [期权样本](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_quality/part-001.json) | 16 日日终 64 品种 452 份合约，IV、Delta、Gamma 分别有效 339、436、436 份。有成交 339 份，三项均 339/339，成交量未知 0 份 | 只判断所抽执行价，不能推断全链净头寸 |

仓单统一取 [Wind 按品种的 st_stock 原单位](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-018.json)，比较 12 月 15 日和 16 日，不跨品种相加，未取得交易所同日逐库原单。产业调研与境外统计按发布日单列。

## 3. 商品仪表盘

**强势集中在新能源材料，原油链拖后腿。** 表中收盘涨跌对同约前收，1 日及 5 日结算涨跌对同约前结及 12 月 9 日结算，单位 %。价格为元/吨，黄金为元/克、原油为元/桶、欧线为指数点。持仓为主月及可比月份合计的日变化，单位手。逐行链接当日价格，持仓和前值见[逐月配对](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/commodity_context.json)，同约窗口见[焦煤与豆粕](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/report/part-018.json)、[新能源与原油](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/report/part-019.json)、[燃油与螺纹](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/report/part-020.json)。

| 板块 | 品种与合约 | 收盘 / 结算 | 收盘日变 | 结算 1 日 / 5 日 | 主月 / 总持仓变化 |
|---|---|---:|---:|---:|---:|
| 新能源 | [多晶硅 PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-011.json) | 33460 / 33735 | +3.59 | +4.86 / +10.62 | +16,086 / +22,587 |
| 新能源 | [工业硅 SI2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-012.json) | 8415 / 8365 | +2.12 | +2.20 / +0.36 | -34,188 / -88,283 |
| 新能源 | [碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-011.json) | 89220 / 88020 | +4.77 | +3.90 / +5.19 | +23,413 / +5,440 |
| 黑色 | [焦煤 JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-006.json) | 1384 / 1373.5 | +1.95 | +2.39 / +2.01 | +37,545 / -759 |
| 黑色 | [螺纹钢 RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-003.json) | 2961 / 2963 | +0.41 | +0.75 / -1.95 | -24,114 / -45,996 |
| 贵金属 | [黄金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-001.json) | 796.96 / 798.28 | -0.21 | +0.31 / -1.52 | -3,707 / -301 |
| 能化 | [原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-005.json) | 538.8 / 534.7 | -1.23 | -1.67 / -7.75 | +2,202 / +801 |
| 能化 | [燃料油 FU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-002.json) | 3439 / 3408 | -1.49 | -2.41 / -11.09 | +7,967 / +1,181 |
| 油粕 | [棕榈油 P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-007.json) | 9058 / 8945 | +1.86 | +0.81 / +3.76 | +40,575 / +37,846 |
| 油粕 | [豆油 Y2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-008.json) | 8186 / 8148 | -0.13 | -1.01 / -1.15 | +26,952 / +15,861 |
| 油粕 | [豆粕 M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-007.json) | 2852 / 2841 | +0.28 | -0.56 / -2.44 | +40,690 / -85,542 |
| 航运 | [集运指数（欧线） EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-004.json) | 3749 / 3700.5 | +2.08 | +1.54 / +9.37 | -21 / +925 |

77 个品种中，收盘涨/跌/平为 45/27/5，结算为 51/19/7，严格反号 **13/77**，任一为零 7 项，缺值 0。黄金、豆粕的方向随口径翻转。主月与可比月份合计持仓严格反号 **22/77**，其中主增总减 18 项、主减总增 4 项，双零 5 项，缺值 0。剔除无成交主月后，两组反号分别为 13/72 和 22/72。[豆一换月](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-005.json)最容易误读，A2703 增 6,730 手，原 A2701 减 11,456 手，合计减 4,303 手。

夜盘归属 16 日。[SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-020.json) 前收 545.5 → 02:30 的 527.6 → 日收 538.8，夜间 −17.9 元、白天 +11.2 元，夜间对前收 −3.28%、对昨结 543.8 为 −2.98%。[FU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-008.json) 前收 3,491 → 15 日 23:00 的 3,398 → 日收 3,439，两段 −93、+41，夜间对前收 −2.66%、对昨结 3,492 为 −2.69%。弱势仍在，追空却要承担部分跌幅已经收复的风险。多晶硅没有夜盘，不把白天涨幅分摊给隔夜。

## 4. 当前供需与合约定价的分歧

**把 PS2703 比 PS2704 贵出的 1,820 元全当成四月过剩，会把交割制度造成的价差也算进去。** 反过来，把 2,000 元升水全数扣掉，同样需要非常强的假设。

[3 月、4 月逐约记录 778—779](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-011.json)显示，收盘 35,280 和 33,460，结算 35,575 和 33,735，近减远分别为 1,820 和 1,840 元/吨。[广期所 2024 年 12 月旧标附件 4.1](https://np-newsimg.dfcfw.com/download/A2_cms_f_20241213203214471337?direct=1#page=16)与 [2026 年 4 月 1 日第 16 号公告附件 4.1、4.2 及第 47 条](https://np-newsimg.dfcfw.com/download/A2_cms_f_20260401174246838245?abc3433.pdf=&direct=1)对照可见，PS2704 起纳入合格颗粒硅等基准品。原基准致密料若满足新替代品标准，包括受主杂质不高于 0.05 ppba、基体金属总量不高于 0.5 ppbw 等全套指标，可在四月**交割货款**中取得 2,000 元/吨升水。只平期货拿不到这笔钱。

- **卖方有选择权。** 若四月优质货的合规到库总成本比基准货高逾 2,000 元/吨，交基准货更经济。相反，优质货成本差低于升水时，更容易由优质货定价。当天仓单从 10,940 增至 11,280，无法识别其中有多少符合条件。
- **对能交割的企业，算一批货的账。** 若三月接到旧基准、品牌包装与质检都合格、仓单可转作四月替代，买三卖四各 10 手对应一个 30 吨交割单位。按收盘价差毛垫仅 180 元/吨，合 5,400 元，按结算只有 160 元/吨。按[广期所 2024 年 12 月 20 日仓储费通知第五条](https://www.nanhua.net/news/2024/12/619488ca-e003-444b-ac97-54d00b92565a.html?updatetime=short)及[2026 年 7 月 7 日交易费通知](https://www.guoyuanqh.com/notice/details_616_30879.html)费率延续，持货 30 天、融资年息假设 2%，每吨余 180 − 4×30 − 35,280×2%×30/365 − (35,280+33,460)×0.0001 = **−4.87 元**，结算口径 −25.41 元。若缩到 20 天分别余 54.46、34.08 元，还须扣保证金融资、交割、滑点、税差和重注册成本。持货天数、分配货物和双腿成交均无保证。
- **同标准对照。** 四减五月收盘 −40、结算 +75，连方向都不稳。五月减六月收盘却达 −2,225，六月只成交 472 手，还跨越第 43 条规定的五月末仓单注销窗口，生产日期 90 天内的仓库仓单有例外。不能用换标解释整条曲线，也没有可锁定的价差回归。

更重要的是货卖得怎样。[华泰期货 12 月 14 日周报](https://finance.sina.com.cn/money/future/fmnews/2026-12-14/doc-inkeahen4077604.shtml)给出截至 11 日当周的估计，硅料产量 1.95 万吨、库存 39 万吨，周增 0.5%，硅片库存 27.65GW。忽略进出口、统计范围变化，周净流出约 1.95 − (39 − 39/1.005) = **1.76 万吨**。若要单周去化 0.50 万吨，稳产下净流出需达到 2.45 万吨，约增 40%。若净流出不变，产量需降至约 1.26 万吨。前者更有利于硅片销售修复，后者可能只改善硅料议价权。这是压力测试，库存变动取整会影响反推。

[Mysteel 12 月 11 日周评](https://list1.mysteel.com/zhishi/djgxhjg.html)报颗粒硅 32—35 元/公斤、致密料 34—38 元/公斤，采购仍偏刚需。四月收盘折 33.46 元/公斤，落在前一区间，便宜与否取决于实际可交品牌和到库成本。未拿到同日同质成交，不能据此报基差。最强反证是优质料先短缺，行业总库存尚未见顶就能涨价。届时应先看到同品级新单上移、交割品牌库存偏紧，不要求所有等级同时上涨。

## 5. 产业链图

**工业硅 → 多晶硅 → 硅片。** [PS2704 成交量从 24,433 升至 101,862 手](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-010.json)，全月持仓增加 16.70%，一月仅减 2,847 手，简单移仓解释不全。[工业硅 SI2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-012.json)上涨却全月减仓 88,283 手，仓单 3,977 未变。若原料涨价先于组件提价，加工端利润受压，硅片厂可能继续压低采购。相较之下，碳酸锂仓单 12,846 降至 10,407，但 LC2701 减 22,203 手已抵消五月大部分增仓，需看注销后是否真正出库。两者都不能靠增仓认定新增多头。

[通威股份 8 月 27 日半年报](https://static.cninfo.com.cn/finalpage/2026-08-27/1225509887.PDF)披露，高纯晶硅主要售予下游硅片厂，双方有长单合作，公司还自用部分电池片生产组件。即便硅料涨价，实际对外销量、长单调价日与下游成本变化共同决定合并收益。按不含税单价每公斤上调 1 元、对外发货 1 万吨、成本和数量不变的例子，增加毛利 1000 万元。若只传导三成，只剩 300 万元，同期成本每公斤再增 0.30 元就归零。没有用期货涨幅替代该公司的实际售价。

**原油 → 炼厂 → 燃料油。** [美国 EIA 12 月 9 日周表](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)显示，截至 4 日商业原油周增 236.1 万桶，汽油增 441.5 万桶。[SC 一月减二月结算仍为 +18.6 元/桶](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-005.json)，[燃油一月减二月 +41 元/吨](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-002.json)。国内两项仓单分别为 3,181,000、2,600，均未变。海外库存压力与近月货源偏贵并存。人民币、运费、油种和加工收率未统一，不能把两条曲线之差当炼厂利润。若海外油品转去库，国内近月仍偏紧，空远月也有反弹风险。

**焦煤 → 焦化 → 螺纹。** [JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-006.json) 主月增仓强，但一月减 43,760 手，全月净减 759 手。[RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-003.json) 对应的螺纹品种仓单从 49,058 降到 42,458，焦煤为 396 持平。若煤价传给焦炭而钢价不跟，钢厂减产反过来削弱原料需求。暂缺同周铁水和终端成交双确认，不能用仓单流出代替建筑需求。

**马来及印尼供给 → 到港 → 棕豆替代。** [棕榈油](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-007.json)减[豆油](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-008.json)五月结算差 642 → 797 元/吨，棕涨 72、豆跌 83。一月差也从 −82 到 +65。五月相对一月的溢价只多了 8 元。五月价差从 12 月 9 日的 378 算扩大 419，从 11 月 19 日的 793 算只扩大 4，见[棕油同约](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-009.json)和[豆油同约](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-010.json)。追价要解释为何这次会突破旧区间。

[MPOB 12 月 10 日公布的 11 月表一](https://bepi.mpob.gov.my/images/mid-year-review/2026/Laporan%20Prestasi%20Nov%202026.pdf)显示，马来西亚棕油累库 7.85 万吨。稳产、进口与内用不变，出口须由 143.11 升至 150.96 万吨才能止累库，若产量再降 5%，门槛只剩 141.56 万吨。印尼 GAPKI [11 月 14 日](https://gapki.id/news/2026/11/14/proyeksi-2027-ekspor-minyak-sawit-indonesia-diperkirakan-turun-1227-menjadi-2973-juta-ton/)与[12 月 8 日](https://gapki.id/news/2026/12/08/gapki-proyeksikan-produksi-sawit-2027-turun-2-juta-ton/)两次预测的 2027 年含油化品出口均为 2,973 万吨。供给收紧可能兑现，但这条预测没有上修。国内棕油仓单持平、豆油仓单减少 3,000，尚缺到港与替代消费证据，不追五月棕豆差。

## 6. 统一机会榜

| 候选与方向 | 12 月 16 日收盘参考、期限 | 逻辑 /25 | 赔率 /25 | 催化 /20 | 价格 /15 | 拥挤 /15 | 总分与行动 |
|---|---|---:|---:|---:|---:|---:|---|
| 多 PS2704 | 33,460 元/吨，比较持有两个交易日的反弹空间 | 13 | 3 | 7 | 5 | 7 | 35/100，仅观察，不追 |

只有价格与成交这一层明确支持延续，单层上限 59。减产方向有根据，但库存与仓单没有配合，财务上承担 1 元计划损失仅对应 0.125 元目标收益。下次周报发布时间未锁定，五日已涨逾一成，持仓快速扩大又放大预期落空的风险。现价分数不沿用至未来回踩价。三四月价差缺少可锁定的仓单条件，油脂缺少五月独有的新增信息，都不入榜。

## 7. 研究卡与成本压力测试

### PS2704｜反弹需要一轮真实的库存下降

主导变量为去库，辅助只看硅片有无同步改善及回踩成本。若减产预期完全正确，价格直接冲高，仍可能没有参与机会。本卡用条件检验是否值得重新研究，**当前未触发，条件满足也须复核成交和成本**。

| 项目 | 观察方案 |
|---|---|
| 单位及期限 | [广期所 4 月 14 日公告转载](https://finance.eastmoney.com/a/202604143704537464.html)规定 PS2704 最小开仓 5 手，按 3 吨/手即 15 吨，最小跳动 5 元/吨。[11 月 27 日公告](https://finance.sina.com.cn/money/future/fmnews/2026-11-27/doc-inkaefwk5601590.shtml)已把一般客户单日开仓上限调至每合约 600 手。按规则延续测算，不进交割月、不展期 |
| 先核周报 | 12 月 21 日 08:45 查看已发布的华泰期货同口径下一周数据。硅料库存须从 39 降至不高于 38.5 万吨，且硅片库存不高于 27.65GW。门槛是希望看到明显超过本周约 0.19 万吨累库的反向变化，并降低库存仅转入硅片的误判风险，属主观检验条件。缺报、变口径或任一不合格即撤回 |
| 再看价格 | 只看当日 09:00—10:15 连续竞价逐笔成交与卖一深度，首个同时可买足 5 手、全数报价落在 32,300—32,500 的机会才复核。从本次截点到拟入场前先跌破 32,300、先到 33,735、顺序不明、成本超限或时段结束均取消。今天的最低价不能补做成交 |
| 退出假设 | 反弹至 [12 月 16 日结算 33,735](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-011.json)即止盈。跌至 31,800 止损，取前一日低点 31,760 上方附近。去库数据被更正推翻则提前退出，否则最迟 12 月 23 日 14:55 退出。均按先发生者处理，跳空按实际可得价 |
| 费用和资金 | 隔夜双边交易手续费约 7 元/吨，按上文万一假设，平今一侧万 2.5。另给滑点与佣金、资金占用等合计预算，往返全包 60 元/吨即 900 元。按年息 2%、占用 15% 算 4 天融资约 1.1 元/吨，已含在内。平今按每吨另多约 5 元核算并挤占滑点预算，60 元是预算，非实际报价 |

32,300 是昨日收盘兼今日低点，32,500 是在此上方约 0.6% 内等回踩的主观上限。设入价为 F，往返每吨成本为 c，要求净盈亏比至少 1.5，则 (33,735−F−c) ≥ 1.5×(F−31,800+c)，即 **F ≤ 32,574−c**。c=60 时按整跳不高于 32,510，交集为 32,300—32,500。若 c=100，上界降至 32,470，原计划失效，须重新评估。若现价不变，纵然去库达标也高出上限 960 元/吨。

| 5 手入价 | 到目标净利 | 计划净损 | 原价到时退出 | 跳空至 31,000 | 净盈亏比 | 两状态保本率 |
|---|---:|---:|---:|---:|---:|---:|
| 33,460，收盘对照 | 3,225 | 25,800 | −900 | −37,800 | 0.125 | 88.89% |
| 32,500，区间上端 | 17,625 | 11,400 | −900 | −23,400 | 1.55 | 39.28% |
| 32,300，区间下端 | 20,625 | 8,400 | −900 | −20,400 | 2.46 | 28.94% |

金额为元，净损一栏列绝对值。每手按 3×(退出价−入价−60) 计算，保本价为入价加 60。保本率不含中途退出，也不是胜率。即便从 32,500 买入后实际涨到 32,550，仍净亏 150 元。止损处发生跳空、连续封板或追加保证金时，实际损失可能远超计划。

[合约目录第 779 行](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/contract_meta/part-015.json)显示最后交易日为 2027 年 4 月 15 日。Wind 原始参数 target_margin、change_limit 分别为 13、9，标准保证金和限幅字段为空，故仅用 13% 占用、9% 单日跌幅作压力尺度。33,460 和 32,500 两价分别占用约 65,247、63,375 元，若提至 19% 则为 95,361、92,625 元。以入价为起点，连续一次、两次跌 9% 并复合，含成本损失分别约 46,071/87,177 元与 44,775/84,701 元。此处不预测实际板价或扩板规则，遇流动性消失，损失还会扩大。

**空仓的计划盈亏为零。** 现在追涨，回到今日结算的空间过小。改买认购能限制跳空损失，但即使按回踩后相近风险比较，价差也可能吃掉两天的方向收益。

## 8. 商品期权专项

[PS2704 的 8 份美式期权](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_GFEX_PS/part-001.json)均于 2027 年 3 月 5 日到期，7 份有成交。IV 有效 7/8，Delta、Gamma 均 8/8，有成交组均 7/7。33,500 认购和认沽收盘 1,936、2,150，结算 2,412、2,178 元/吨。Wind 报告 IV 为 32.31%、35.19%，简单平均 33.75%，仅高于[标的同约 20 日结算实现波动率](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/report/part-019.json) 32.10% 约 1.65 个百分点。两者期限不同，不能据此卖波动。

38,000 认购 Delta +0.2622、31,000 认沽 −0.2911，距目标分别 0.0122、0.0411，均在 0.05 内。IV 39.24% 减 36.01% 得认购翼溢价 3.23 个百分点，但只成交 23 和 28 手。只有一个到期，无法验证期限结构。成交与仓位也不能识别做市商方向。

**替代工具为两手 PS2704-C-33500。** 14:59:52 的历史买卖价 1,972/2,582，深度各 3 手，跨价 610 元/吨。收盘末价比这笔买价还低，不能当可买价。用 300 步美式期货期权二叉树，期货风险中性漂移为零、年利率假设 2%、实际天数/365，起始 IV 32.31%，持有两天。假设进出各付半个历史价差，另留 10 元/吨给费用和资金成本，全包 620 元/吨。未来可能更窄或更宽。按两手共 6 吨计，净损益为 6×(终值−初值−620)。

| 标的路径 | IV 降 5 个百分点 | IV 不变 | IV 升 5 个百分点 |
|---|---:|---:|---:|
| 12 月 16 日至 18 日对照，33,460 → 33,735 | −4,809 | −2,974 | −1,140 |
| 12 月 21 日至 23 日假设，32,500 → 33,735 | −1,972 | −197 | +1,578 |
| 同期，32,500 → 32,500 | −5,572 | −3,872 | −2,154 |
| 同期，32,500 → 31,800 | −7,203 | −5,611 | −3,976 |

两个起点剩余 79、74 天，模型初值约 1,978、1,450 元/吨，加半价差后的权利金约 13,697、10,531 元，后者接近 5 手期货计划损失 11,400 元。只比较持有期末刚到各价、此前没有提前退出情形。回踩后涨到目标且 IV 不变，模型终值约 2,037，每吨可容纳的总摩擦约 587 元。若实测收窄到 300 元，净利可到约 1,723 元，仍明显低于期货情景。买方到期另按 6×max(期货价−33,500,0) 减已付权利金与费用，回踩情景计入 10 元费用后保本约 35,265，价外最多损失投入与费用，行权生成期货另有风险。卖方承担反向跳空和追保，放弃裸卖。

## 9. 下一合法交易窗口风险地图

[上期所交易时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)与[2026 年休市表](https://www.shfe.com.cn/services/calenderandholidays/holiday/)下，今晚 21:00 开始的连续竞价属于 12 月 17 日，燃油至 23:00，原油和黄金至次日 02:30。上一个夜盘下跌和今日日盘反弹已经进入收盘，未核到足以重新估算境内外价差的 15:00 后同月海外同步价，外部检索未获得可靠数据。原油与燃油同跌时两者风险会叠加。

按[广期所 2025 年 12 月 17 日的 2026 年休市安排](https://www.yhqh.com.cn/col420/25905.html)与[多晶硅交易时段](https://www.gfex.com.cn/gfex/djgcpjt/202412/8d772a1c60c7412fa9de15ed228db70c/files/52ded080cb7640d8bc2a969f17ee7dbd.pdf#page=37)，PS 下一次连续交易是 12 月 17 日 09:00，隔夜减产消息可能直接反映在跳空中。本轮条件评估要等到 21 日。若从截点至评估前已先触及目标或跌破 32,300，直接放弃。

## 10. 未来24小时／7天事件

- **12 月 16 日 23:30。** 按 [EIA 周历](https://www.eia.gov/petroleum/supply/weekly/schedule.php)美国东部周三 10:30，冬令时相差 13 小时。若商业原油和汽油一起转去库，会直接挑战上一周的宽松信号，届时原油仍交易、燃油已收。单项去库须同时看炼厂开工变化。
- **12 月 17—18 日盘后。** 核新仓单及硅料同质现货成交。若仓单增加且同品级签单下移，放弃把单日上涨解释为短缺。欧线 EC2701 五日涨 9.37%，须用新公布的欧洲航线结算运价与实际装船核实，不能将船司报价换算为已兑现涨幅。
- **12 月 21—23 日。** 21 日08:45 按第 7 章复核周度库存，发布时间不预设。若新数据只能在开盘后取得，本轮取消。23 日为研究时间退出日，不能把更晚的供需变化补回本次损益。

## 11. 最终行动四行

A. 继续空仓，PS2704 追价的剩余收益不足，三四月裸价差也不能锁住交割收益。  
B. 12 月 21 日 08:45 仅在硅料库存不高于 38.5 万吨且硅片库存不高于 27.65GW 时，依第 7 章复核 PS2704 回踩 32,300—32,500 的做多机会，条件不齐即撤回。  
C. 今晚先看 EIA 的原油与汽油库存是否同步转向，随后跟踪硅料真实签单和仓单。  
D. 回避追多五月棕豆差、买入宽价差多晶硅认购及用裸卖期权替代观望。

