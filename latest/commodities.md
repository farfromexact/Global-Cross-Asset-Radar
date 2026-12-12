# 商品 Radar｜油价急跌，近月原油却更贵了

北京时间信息截点 **2026 年 12 月 12 日 08:52** ｜ [商品仓 151b434](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/radar_manifest.json)，12 日 08:46 发布。日盘为 11 日，周五夜盘归属 14 日。外部资料于北京时间 08:54—09:05 查阅，仅使用截点前已经发布的内容。

## 1. 一句话结论

**继续空仓。** [原油 SC2702 夜盘末价 547.6 元／桶，1 月对 2 月仍升水 12.2 元](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-020.json)。等反弹至 555—558 受阻且升水退至 11 元以内再考虑空，升水继续扩大就放弃。

## 2. 数据质量与覆盖数表

**结算收益、夜间成交和供需各回答不同问题。** 价格弱可以确认，国内可交割原油普遍宽松尚待验证。国内为 Wind 数据，海外价格与实体证据分列。

| 范围 | 本次可用事实 | 对决策的限制 |
|---|---|---|
| [全品种表](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/radar_screen.json)与[日盘质量](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-001.json) | 五家交易场所 77 品种、806 个合约，628 个日行情字段齐全。72 个品种可比结算中 29 涨、36 跌、7 平 | 广期所 5 品种缺当日结算，保留收盘和持仓。[玻璃](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/report/part-015.json)、[瓶片、PTA](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/report/part-016.json)及[多晶硅](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/report/part-018.json)换月，不拼前后主力 |
| [夜间覆盖](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-001.json)与[时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/) | 526 个合约有夜间记录，280 个无夜间交易记录。77 个当期主力中 55 个可比日收，21 涨、33 跌、1 平 | 夜盘数字为最后有成交的已完成五分钟线，截止时刻随品种不同。无记录不等于漏采，夜盘持仓缺值 |
| [期权质量](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/options_quality/part-001.json)与[曲面](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/options_surface/part-001.json) | 取数范围为 64 个品种，59 个取得样本，共 400 份合约，IV 有值 68.25%，43 个序列可取局部平值，10 个有偏斜可用标记 | 每个序列单独检查 Delta、到期和报价时间。无法从样本估全市场净 Gamma |
| [跨源核对](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/crosscheck/part-001.json)、[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-019.json)、[基差代理](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-020.json) | 跨源比对不可用。仓单按同一品种、同一供应商原生数量比较 | 不把代理基差当可交割现货价。国内同质同地可成交原油现货，外部检索未获得可靠数据 |
| 外部实物 | [IEA 12 月 11 日月报](https://www.iea.org/reports/oil-market-report-december-2026)看 11 月全球流量，[EIA 12 月 9 日周报](https://ir.eia.gov/wpsr/summary.txt)截至 4 日，[USDA 12 月 10 日](https://www.usda.gov/oce/commodity/wasde/wasde1226.pdf)为产销预测 | 频率、地域不同，不能充当周五夜盘后的新消息 |

## 3. 商品仪表盘

**日盘压力集中在金属和能源。夜间油化工转弱，金银从日收回升。** 主力按当日锁定合约，日、五日均为同月结算比前一、前五交易日结算。价格依次为日结算、日收盘、夜间末价。除标注外均为元／吨，持仓为日终相对前日变化。郑商所三位代码首位 7 代表 2027 年。

| 板块与合约 | 日结算／收盘 | 日变动 | 五日 | 夜间末价 | 最能区分解释的变化 |
|---|---:|---:|---:|---:|---|
| [原油 SC2702，元／桶](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-005.json) | 573.5／558.2 | −1.24% | −3.92% | [547.6](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-020.json) | 持仓 +22.24%，近月仍贵 |
| [甲醇 MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-009.json) | 3,194／3,149 | +2.50% | +3.07% | [3,057](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-012.json) | 日增 76,045 手，夜间跌破前结算 3,116 |
| [苯乙烯 EB2701](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-005.json) | 8,799／8,621 | +0.42% | +1.75% | [8,359](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-006.json) | 减仓 15.47%，夜间较收盘 −3.04% |
| [乙二醇 EG2701](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-006.json) | 5,135／5,074 | −0.93% | −4.50% | [5,001](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-007.json) | 减仓 10.40%，与苯乙烯一同转弱 |
| [烧碱 SH703](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-010.json) | 1,501／1,489 | −2.72% | −3.84% | [1,475](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-021.json) | 增仓 20.19%，待验证下游采购 |
| [铁矿石 I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-006.json) | 638.5／633.5 | −1.08% | −2.67% | [635.5](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-009.json) | 增仓 8.60%，夜盘回补部分日内跌幅 |
| [螺纹钢 RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-003.json) | 2,982／2,969 | −0.93% | −2.52% | [2,962](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-018.json) | 持仓 +4.74%，成材未随矿回升 |
| [铝 AL2702](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-001.json) | 19,365／19,225 | −2.20% | −6.06% | [18,965](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-002.json) | 增仓 19,662 手，铝锭去库构成反证 |
| [氧化铝 AO2702](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-001.json) | 2,630／2,626 | +0.84% | +0.08% | [2,629](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-002.json) | 与金属铝背离 |
| [黄金 AU2702，元／克](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-001.json) | 804.22／789.66 | −1.25% | +0.23% | [802.24](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-003.json) | 较日收 +1.59%，仍低于结算 |
| [白银 AG2702，元／千克](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-001.json) | 10,567／10,199 | −3.44% | −2.40% | [10,339](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-001.json) | 较日收 +1.37%，持仓日增 2.92% |
| [碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-011.json) | 缺／83,720 | — | — | 无 | 持仓 +3.64%，不以收盘拼接结算 |
| [豆粕 M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-007.json) | 2,919／2,896 | −0.44% | +0.17% | [2,908](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-012.json) | 1 月相对 5 月仍有大幅升水 |
| [棕榈油 P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-007.json) | 8,910／8,838 | +1.63% | +0.25% | [8,850](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-014.json) | 减仓 2.62%，不确认需求加速 |
| [集运欧线 EC2701，点](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-004.json) | 3,541.5／3,636.0 | +2.40% | +4.89% | 无 | 增仓 2.85%，集装箱运价不能代表油轮运费 |

五日和持仓复算来自同月历史。[郑商所化工](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-002.json) · [烧碱](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-004.json) · [大商所能化与铁矿](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-007.json) · [豆粕](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-008.json) · [棕榈](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-009.json) · [锂](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-010.json) · [航运](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-011.json) · [油、铝、银](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-012.json) · [黄金](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-013.json) · [螺纹](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-014.json)。化工、黑色和油粕所列末价在 11 日 23:00，铝系 12 日 01:00，油、金、银 02:30。

另两处要防止把短线涨跌直接解释成供需变化。[苹果 AP705](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-001.json)五日 −7.28% 后日结仅回升 0.12%，要看产区出库和等级价差。[丁二烯橡胶 BR2702](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-013.json)五日 +7.34%，[夜间](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-004.json)较日收回落 1.91%，若原料下跌而轮胎订单不跟，涨幅很难靠终端消化。两者都缺同口径现货成交确认。

## 4. 当前供需与合约定价的分歧

**原油的主要分歧在货物位置。** [IEA 12 月 11 日](https://www.iea.org/reports/oil-market-report-december-2026)估计 11 月全球可观测库存下降 3,800 万桶，其中海上减少 9,500 万桶，陆上增加 5,700 万桶。把浮动库存转为陆上可用库存，能压低即期采购意愿，却未必补得上下一船。全球供给环比少约 230 万桶／日，霍尔木兹通行量约 1,180 万桶／日。同期欧洲、新加坡汽油裂解转负，需求端也在减速。运输恢复和需求下滑都能压低远端油价，只有前者较容易让近月紧张一起缓解。

美国数据支持炼厂产品端压力。[EIA 12 月 9 日发布，周截至 4 日](https://ir.eia.gov/wpsr/summary.txt)的商业原油不含战略储备，增加 240 万至 4.246 亿桶，汽油、馏分油各增加 440 万、590 万桶。开工率 97.7%，原油进口增 74 万桶／日，四周成品油总供应量同比还增 1.4%。高开工和进口增加本身就能造成累库，无法单独证明需求坍塌。

最重要的反证来自[国内同月报价](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-005.json)与[同一时刻夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-020.json)。下表是 SC 2027 年合约，单位元／桶。

| 时点 | 1 月 | 2 月 | 3 月 | 1 减 2 月 | 2 减 3 月 |
|---|---:|---:|---:|---:|---:|
| 10 日结算 | 590.7 | 580.7 | 573.9 | 10.0 | 6.8 |
| 11 日结算 | 585.3 | 573.5 | 566.2 | 11.8 | 7.3 |
| 11 日收盘 | 569.2 | 558.2 | 553.9 | 11.0 | 4.3 |
| 12 日 02:30 | 559.8 | 547.6 | 543.5 | 12.2 | 4.1 |

从日收到夜间，2 月跌 10.6 元，1 月仅跌 9.4 元，3 月跌 10.4 元。紧张集中在最近一段，第二段没有同步走强。近月临交割的特定货源和流动性也可能解释它。[原油仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-019.json)原生读数 3,181,000，日变动为零，不支持库存突然增加。若第一段回落至 11 元内、第二段不再走强，供给改善才更可信。若近月进一步走强，空 2 月也面临回补风险。

## 5. 产业链图

**原油到炼化。** 供给中断与炼化利润变差可以并存。进口船货若加速到岸，原油升水先松，原料便宜有机会改善炼厂利润。若汽油、柴油价格跌得更快，炼厂削减采购反而会放大原油下行。国内[苯乙烯、乙二醇](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/report/part-017.json)日终都在减仓，夜盘同跌，不能仅凭油跌做多化工利润。还需要同地区原料、加工收率、库存成本和产品成交价。库存周转慢的生产商可能先承受高价库存损失。

**煤、进口货到甲醇。** [隆众资讯 12 月 9 日，东方财富转载](https://finance.eastmoney.com/a/202612093951069522.html)显示港口库存 61.00 万吨，周减 1.77 万吨，华南减 2.32 万吨、华东反增 0.55 万吨。供应的地区差异比总量更重要。[MA701 减 MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-009.json)由日收 179 扩大到[夜间 196 元／吨](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-012.json)，同期 3 月自身跌 92 元。近月有支撑不等于春季需求强。若华东持续累库、进口回升，近月升水更脆弱。若到货继续推迟，则先压缩外采甲醇制烯烃利润。缺实际煤耗和装置负荷，不给吨利润。

**氧化铝到电解铝。** [SMM 12 月 10 日](https://news.smm.cn/news/V2TNIFHQESWAINPN5T6UH3DNKB5NXYHCBBP7ZOY)的国内电解铝社会库存降至 43 万吨。[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-019.json)铝减少 149，氧化铝增加 302，按各自原生单位，不能相减。[AL2701 减 AL2702](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-001.json)日收 335，至[夜间扩大到 385 元／吨](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-002.json)。远月铝跌、氧化铝偏强，对未套保、外购氧化铝且成品浮价的冶炼厂不利。自备电、长协重定价和套保会改变兑现时间。若铝锭继续去库，追空铝比等待利润收缩更容易遭遇近端反弹。

**进口大豆到豆粕。** [美国农业部 12 月 10 日 WASDE 第 2 页](https://www.usda.gov/oce/commodity/wasde/wasde1226.pdf)把 2026/27 年美国大豆出口调高 2,000 万蒲式耳，压榨调低同量，期末库存仍为 3 亿蒲式耳。[国内 1 月减 5 月](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-007.json)日收升水 254，[夜间 250 元／吨](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-012.json)。近端到港和开机节奏比美国年度总量更能检验这段升水。若国内开机加快而饲料提货平淡，近端可能先回落。若到港继续慢，做空近月要承担交货风险。进口大豆成本还受人民币和运费影响，不以粕价单独反推压榨利润。

## 6. 统一机会榜

**只保留一个有明确价格检验的方向。** 五项上限依次为 25、25、20、15、15，分数反映当前研究优先级。价差或期权只有在能改善同一持有期的损益时才值得单独入榜。

| 顺位 | 候选合约与方向 | 参考价、时点与持有期 | 逻辑 | 赔率 | 催化 | 价格 | 拥挤 | 总分 | 现价判断与行动 |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | 上海原油 SC2702 反弹受阻做空 1 手 | [12 日 02:30，547.6 元／桶](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-020.json)，2—5 个交易日内 | 17 | 10 | 14 | 8 | 8 | 57 | 近端仍紧，暂不追空 |

支持来自两层。[同合约量价](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-012.json)五日结算下降且持仓由 15,147 升至 25,677 手，方向偏弱。[炼化和产品库存](https://www.iea.org/reports/oil-market-report-december-2026)使持续高采购价更难维持。夜间下跌与海外油价下挫可能同受地缘消息影响，一并看待。近月升水反对追空，期权两翼接近对称，均不给方向加分。库存公布有时点，周末事件却双向。夜间低点离参考价太近，短线回补风险高，因此赔率、价格、拥挤三项失分最多。

原油领先于铝和甲醇，是因为下游裂解与成品库存提供了可独立检验的需求依据。后两者眼下的近端去库不利于追空，做多又会暴露在能源成本继续下移的风险中。跨境价差另需运费、品质、币种、税和同步月份，暂时不成立。

## 7. 完整研究／交易卡

**按夜盘末价追空，回到夜低的盈利空间和反弹至日收的损失接近。** 从 547.6 到夜低 535.7 只有 11.9 元，上方日收 558.2 距离 10.6 元。按下述成本区间，若把这两处当作参考退出位，空单每手盈利空间约 10,400—11,400 元，计划损失约 11,100—12,100 元。近端反证仍在时，这个交换不值。

| 项目 | SC2702 条件研究，以下均为元／桶 |
|---|---|
| 触发和成交 | 仅 14—15 日日盘。反弹进入 555—558 区域、未能站回 558.2，在区间内掉头向下，且同步 SC2701 减 SC2702 ≤11、2 月减 3 月不高于 4.1，才考虑卖出 1 手。跌穿 555 未成交就放弃，按不利边界 555 测算 |
| 撤销与退出 | 未入场前 1—2 月差升破 12.2 或出现可核供应中断，撤销。入场后近端重新扩大至 12.2 以上先退，价格达 565 也退出。先发生者优先。低开直破 536 不追 |
| 目标和时间 | 第一目标 536，略高于夜低，全退。最迟 18 日 14:45 退出，不展期。[11 月 9 日合约资料所列 SC2701 与 2702 最后交易日](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/contract_meta/part-005.json)分别为 12 月 31 日和次年 1 月 29 日，不进入交割 |
| 尺度 | 555.8—558.2 为[周五日低至收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-005.json)。同月 20 日结算年化实现波动 31.99%，按 252 日折算单日约 11 元。565 为入场上方约一次日波动的主观风险线，不代表公允价值 |

[能源中心合约手册](https://www.ine.cn/products/futures/energyandchemical/sc_f/manual/202101/W020250324349116728488.pdf#page=72)规定每手 1,000 桶，最小跳动 0.1 元／桶。[6 月 23 日通知](https://www.shfe.cn/publicnotice/notice/202606/t20260623_832249.html)包含 SC2702，一般保证金 16%、限幅 14%。[10 月 30 日后续调整](https://www.shfe.cn/publicnotice/notice/202610/t20261030_833906.html)只把 2612、2701 等指定月份改为 20% 和 18%，没有覆盖 2702。[12 月 9 日参数汇编](https://chinaexchangecirculars.com/zh/parameters/ine/sc/)仍列 2702 为 16% 和 14%。以届时交易所及期货公司最新规定复核，未确认不执行。

按 555 估计名义 55.5 万元，16% 对应占用约 88,800 元。假设手续费、双边滑点和保证金融资合计 0.5—1.5 元／桶，其中交易所隔夜开平费参考每手各 20 元，余量留给价差、经纪费和资金。盈亏平衡退出价 553.5—554.5。每额外 0.1 元摩擦少赚 100 元。

| 先发生的结果 | 退出价 | 1 手成本后损益 |
|---|---:|---:|
| 近端回落、产品库存继续累积 | 536 | +17,500 至 +18,500 元 |
| 供需相抵，时间退出时回到入场价 | 555 | −1,500 至 −500 元 |
| 供应风险重估，计划止损 | 565 | −11,500 至 −10,500 元 |
| 事件跳过止损，假定到 585 才能买回 | 585 | −31,500 至 −30,500 元 |

中性路径最值得防范。夜间已从 535.7 回升到区间上部，近端货源还贵，单靠标题很容易先跌后回。空仓的新增交易损益为零。改做空 1 月、多 2 月可以排除部分油价方向，但直接承担近月挤压，且两腿保证金、限幅不同。若政策反转，同向做空油化工也会叠加同一风险。

若用 555 作为假设前结算，以 14% 不变、两次都按涨停结算简化，一板和两板空头浮亏约 77,700、166,278 元，另计成本。实际首板按真实前结算计算，连续停板可变更参数。仅保证金比例提高 5 个百分点就约多占用 27,750 元，另有价格上升和逐日盯市需求。买不到平仓合约时止损不封顶。

## 8. 商品期权专项

**有方向判断也不急于买波动。** [SC2702 期权 10 份逐合约样本](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/options_INE_SC/part-001.json)中 9 份有 IV，2027 年 1 月 13 日到期，美式行权。以 11 日标的结算 573.5 定位，570 购、沽 IV 分别为 41.63%、41.80%，均值 41.715%，比[同月 RV20](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-012.json)高约 9.73 个波动率点。610 购 Delta 0.2678、520 沽 −0.2704，在本次 ±0.05 容差内，购减沽 IV 为 −0.02 个点，不能据此断言市场在抢看跌。夜间标的已移到 550 附近，原 Delta 和平值定位要重估。

[平值样本](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/options_surface/part-004.json)中白银 AG2702 的 IV 54.81% 对 RV20 55.22%，铝 AL2702 为 19.66% 对 17.35%。[黄金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/options_surface/part-005.json)为 27.89% 对 [25.14%](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-013.json)，三者期权均于 1 月 25 日到期。白银的微弱折价很容易被价差吞没。[甲醇 MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/options_CZCE_MA/part-001.json)八份仅一份有 IV。每个重点品种只核到一个同标的期限，无法推断期限斜率。

**用一组 550／520 熊市看跌价差检验替代成本。** 买 SC2702P550、卖 SC2702P520 各一手，11 日收盘 24.15 和 12.85，差 11.30。两腿盘口分别停在 14:59:38 和 14:59:03，不能据此锁定净支出。以下固定在假设 14 日标的仍为 547.6，距到期 30 个日历日，四天后余 26 日。用 600 步美式期货期权二叉树，期货风险中性漂移为零，利率假设 1.3%，两腿同用起始 IV 42%，得到模型价 13.41。加倍步数约 13.40。忽略波动率微笑，表中为退出模型净值，单位元／桶，未暗示实际成交。

| 18 日标的 | IV 降至 32% | IV 留在 42% | IV 升至 52% |
|---|---:|---:|---:|
| 536 | 15.22 | 15.44 | 15.64 |
| 547.6 | 12.30 | 13.19 | 13.81 |
| 562 | 8.98 | 10.55 | 11.63 |

若双腿往返总摩擦按 0.6—1.5 元／桶假设，跌至 536 同时 IV 降至 32%，按模型入场也只约赚 310—1,210 元／组。净支出若超过 13.72 元，在高成本端这个方向正确的情景也会亏。平盘且降波时，时间和波动率合计侵蚀约 1.11 元，另付摩擦。裸卖波动还会承担周末跳空，均不优先。

若持有到期且顺利同步行权，毛支付在 550 以上为零，520 至 550 为 550 减终值，520 以下为 30。用 13.41 模型支出示意，扣费前盈亏平衡 536.59，最大净支付收益 16.59，损失为 13.41 元／桶。美式短腿可被提前指派，可能形成期货敞口和保证金需求。这个到期例子独立于上表的提前退出。

## 9. 下一合法交易窗口风险地图

**下一次看国内原油是 12 月 14 日周一 09:00 日盘。** [上期所交易时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)与[2026 年休市表](https://www.shfe.cn/services/calenderandholidays/holiday/)下，周五晚交易已结束，周日无第二段国内夜盘。其他所的日盘按各自品种安排，集运和广期所样本不补夜价。

[路透 12 月 11 日能源收市报道](https://www.reuters.com/world/middle-east/oil-falls-after-us-house-vote-curb-iran-war-netanyahu-ouster-2026-12-11/)记录布伦特、WTI 期货分别结算于 84.77 和 77.20 美元／桶，跌 6.00% 和 5.75%。美国立法动向及以色列领导层变化影响风险预期，实际通航恢复仍需核实。国内夜盘已覆盖海外跌势的一部分，欧美正式结算也与上海五分钟末值不同步，不能把海外整日跌幅再扣一遍。仓单可交割品质、计价币种和贸易成本不同，不据此给跨境套利价。若周末货运中断，空头先面对跳空。若继续低开，原先给反弹留出的价格空间也不能沿用。

## 10. 未来24小时／7天事件

以下均为北京时间。没有可靠的一致预期，按能否改变当前矛盾来判断意外程度。

| 时间 | 观察 | 什么会改变选择 |
|---|---|---|
| 至 13 日 08:52 | 海湾装运、通行和保险安排，属于事件风险，无固定发布时间 | 口头缓和难以新增利空，实船恢复并伴近端升水下降才支持弱势。反向中断撤销空头 |
| 14 日日盘至收盘 | SC 同步月差、铝锭现货升贴水、交割前流动性 | 若仅近交割月异动，不外推整条曲线。临近交割的合约不接入方案 |
| 15 日 10:00 | [国家统计局 2026 年日程，11 月工业、地产和消费](https://www.stats.gov.cn/sj/fbrc/bnxxfb/) | 若产销同步好转而铝锭继续下降，减少对金属需求偏弱的判断。生产增而终端弱则留意累库 |
| 16 日 23:30 | [EIA 常规周三 10:30 美东发布时间](https://www.eia.gov/petroleum/supply/weekly/schedule.php)，以临时调整为准 | 若汽油与馏分油转去库且开工不降，削弱炼化端空头依据。仅进口波动导致原油累库不加分 |
| 17—18 日复核 | 港口甲醇、豆粕开机提货、铝社会库存及天气运输 | 华东也去库才加强甲醇近端判断。天气延误若只推高局部近月，避免追远月 |

## 11. 最终行动四行

A. 继续空仓，SC2702 跌后反弹，近端仍紧，当前赔率不足。  
B. 榜1只在 555—558 反弹受阻且月差按第 7 章收窄时考虑做空，否则放弃。  
C. 16 日晚核对美国成品油库存与开工，17 日再看国内近端是否同步松动。  
D. 回避追空近月原油、把旧看跌报价当新成本，以及同时叠加油化工同向仓位。
