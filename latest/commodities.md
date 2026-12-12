# 商品 Radar｜油价下跌，为什么近月那一桶更贵了

北京时间信息截点 2026 年 12 月 12 日 12:19。锁定[中国商品仓 fc0086a2](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/radar_manifest.json)及[规则 0d3beb2](https://github.com/farfromexact/AI-prompt-repository/blob/0d3beb2cd2eac3251c82a54320acc0a093d52953/compiled/human_readable/radar_run.md)。12 月 11 日日盘，周五夜间至 12 日凌晨的行情归 14 日交易日。公开资料于北京时间 12 日 12:22—12:44 查阅，仅采用截点前已公布信息。

## 1. 一句话结论

**继续空仓。** [SC2702 下跌](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-020.json)时一二月价差反而扩大，等反弹受阻且两段月差均转弱才试空二月，近端再紧就放弃。

## 2. 数据质量与覆盖数表

| 能判断的问题 | 范围与边界 |
|---|---|
| 下跌是否普遍 | [12 日 11:06 生成的初筛](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/radar_screen.json)逐行覆盖 77 个品种，日结算 30 涨、40 跌、7 平。剔除玻璃、瓶片、PTA、多晶硅四个换月标记后 27 涨、39 跌、7 平。跨日只比较相同合约。期货原件[12 日 10:50 更新](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-021.json) |
| 夜间有没有逆转 | [夜间索引](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/index.json)所列 55 个有夜盘的代表合约相对日收 21 涨、33 跌、1 平，另 22 个无夜盘。按[交易时间](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)取有成交的最后完整五分钟线，未当作交易所结算或持仓 |
| 价格有多可靠 | [最近二十日逐组复核](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/field_quality/part-001.json)及[后半段](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/field_quality/part-002.json)覆盖 80 组。11 日 806 个期货结算尚待下个同合约昨结印证，商品期权 428 条待核、38 条缺结算。无后继观察不算错误，零值不定价 |
| 能否还原持仓 | [明细](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/commodity_details/part-004.json)和[覆盖统计](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/commodity_details/part-007.json)有 76 个品种仓单，基差覆盖 799/806 份合约。多、空前二十各有 65 个品种，SC2702 两榜均空，不能解读为零仓 |
| 能否交易 | [11 月 9 日参数](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/contract_meta/part-005.json)对当前 77 份主力仅 31 份有乘数，26 份有保证金和限幅，SC2702 需外核。期权是 64 个品种的抽样，具体合约及限制见第 8 章 |

## 3. 商品仪表盘

11 日价格为结算，日及五日均对同月前结算序列，持仓变化对上日。夜间一栏按北京时间写末值及相对日收涨跌。原油按元/桶、沪金按元/克、沪银按元/千克、集运按指数点，其他按元/吨。每行链接分别定位日盘、历史和夜间记录。

| 板块及合约 | 结算 | 日 / 五日 | 持仓变化 | 夜间末值 / 对日收 |
|---|---:|---:|---:|---|
| 能源 [原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-005.json) | 573.5 | [−1.24% / −3.92%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-012.json) | +22.24% | [02:30 547.6 / −1.90%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-020.json) |
| [燃油 FU2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-002.json) | 3,863 | [−2.52% / −1.63%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-013.json) | −7.15% | [23:00 3,673 / −2.47%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-008.json) |
| 化工 [甲醇 MA703，2027 年 3 月](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-009.json) | 3,194 | [+2.50% / +3.07%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-002.json) | +9.63% | [23:00 3,057 / −2.92%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-012.json) |
| [苯乙烯 EB2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-005.json) | 8,799 | [+0.42% / +1.75%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-007.json) | −15.47% | [23:00 8,359 / −3.04%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-006.json) |
| [乙二醇 EG2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-006.json) | 5,135 | [−0.93% / −4.50%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-007.json) | −10.40% | [23:00 5,001 / −1.44%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-007.json) |
| [纯碱 SA701，2027 年 1 月](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-010.json) | 961 | [0 / −4.38%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-004.json) | −7.80% | [23:00 955 / −0.10%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-020.json) |
| 黑色 [铁矿 I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-006.json) | 638.5 | [−1.08% / −2.67%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-007.json) | +8.60% | [23:00 635.5 / +0.32%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-009.json) |
| 有色 [沪铝 AL2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-001.json) | 19,365 | [−2.20% / −6.06%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-012.json) | +6.81% | [01:00 18,965 / −1.35%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-002.json) |
| [碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-011.json) | 81,320 | [−2.09% / −3.76%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-010.json) | +3.64% | [无夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-011.json) |
| 贵金属 [沪金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-001.json) | 804.22 | [−1.25% / +0.23%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-013.json) | −0.88% | [02:30 802.24 / +1.59%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-003.json) |
| [沪银 AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-001.json) | 10,567 | [−3.44% / −2.40%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-012.json) | +2.92% | [02:30 10,339 / +1.37%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-001.json) |
| 农产品 [豆粕 M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-007.json) | 2,919 | [−0.44% / +0.17%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-008.json) | +5.11% | [23:00 2,908 / +0.41%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-012.json) |
| 运输 [集运欧线 EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-004.json) | 3,541.5 | [+2.40% / +4.89%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-011.json) | +2.85% | [无夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-007.json) |

油化工的弱势延续到夜间，贵金属却从日收反弹。沪银仍低于 11 日结算，不能说已经收复跌幅。纯碱日收 956、结算 961、夜间 955，换口径会改变跌幅。锂日收 83,720，明显高于结算，等白盘验证。集运欧线没有能与夜间油价同步比较的新盘，待实际订舱运价验证。铁矿减仓单而盘面日结偏弱，需钢材需求配合，暂不把它当成第二笔宏观空头。

## 4. 当前供需与合约定价的分歧

**原油的远端需求风险已经跌了一段，最近一批可交付货物仍然值钱。** [11 日同月日线](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-005.json)中 SC2701、02、03 依次收 569.2、558.2、553.9 元。[12 日 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-020.json)依次为 559.8、547.6、543.5 元。按近减远，前段从 11.0 扩至 12.2，第二段从 4.3 缩至 4.1。二月成交 62,279 手、持仓增 4,672 手至 25,677 手，只有日盘能核持仓。夜间从 535.7 反弹到距高点 549.8 仅 2.2 元，现价再追空相当于押第二次破位。

[Wind 给的 SC2702 基差](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/commodity_details/part-004.json)为 +0.82 元，按现减期和日收倒推约 559.02 元，和[一月 −10.18](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/commodity_details/part-007.json) 对应同一个数。它只验证了内部换算。外部检索未获得可靠数据以核实同油种、交割地、税费和同步时点，因此不用这个代理做套利确认。比它更能改变选择的是两段月差会不会一起收窄。

## 5. 产业链图

**原油、炼厂与燃料油。** [IEA 12 月 11 日月报](https://www.iea.org/reports/oil-market-report-december-2026)估计 11 月全球可见库存减少 3,800 万桶，海上减少 9,500 万桶，相减得到陆上约增加 5,700 万桶，中国转为累库。与此同时全球供应环比少 230 万桶/日，袭击和装运受阻会让海上货源减少。眼前陆上有油和未来到港不足可以同时成立。四季度需求同比下降 270 万桶/日是预测。欧洲和新加坡汽油裂解转负，若长时间持续，将压低炼厂补库意愿。

[EIA 12 月 9 日周报，数据截至 4 日](https://ir.eia.gov/wpsr/summary.txt)显示美国商业原油增 240 万至 4.246 亿桶，汽油和馏分油各增 440 万、590 万桶，开工率达 97.7%。高加工量本身就能造成成品油入库。若降负荷后油品继续累库而 SC 近端走软，才增强需求不足的解释。国内[原油仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-019.json)报 3,181,000、日变零，按 Wind 品种原单位，不代表沿海全部库存。

**甲醇、进口与烯烃。** [隆众资讯 12 月 9 日港口调查](https://finance.eastmoney.com/a/202612093951069522.html)报 61 万吨，减少 1.77 万吨，拆开却是华南减 2.32、华东增 0.55 万吨。不能由总量下降推全国开工改善。[一月](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-008.json)与[三月](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-009.json)收盘价差 3,328−3,149＝179，夜间[3,253−3,057＝196](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-012.json)。三五月反由 253 收至 223。港口区域错配能抬高即期成本，同时压缩外采甲醇制烯烃利润。若华东也去库且三五月重扩，放弃远端疲软解释。苯乙烯、乙二醇都在日盘显著减仓，原料下行也可能修复下游利润，尚无同步销量证据。

**铝土矿、氧化铝与电解铝。** [SMM 12 月 10 日](https://news.smm.cn/news/V2TNIFHQESWAINPN5T6UH3DNKB5NXYHCBBP7ZOY)国内铝锭社会库存约 43 万吨，较前周四下降。[铝一月减二月](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-001.json)由日收 335 元扩到[夜间 385 元](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-002.json)，同期氧化铝二月从 2,626 升至 2,629 元，电解铝二月跌 260 元。若电费和合同定价不变，未套保冶炼利润承压，实物去库又限制了近端做空空间。也可能是到货不足而消费平平。等下次库存和现货升贴水同向，再判断终端强弱。

**大豆、压榨与饲料。** [USDA 12 月 10 日供需报告第 2—3 页](https://www.usda.gov/oce/commodity/wasde/wasde1226.pdf)将 2026/27 全球大豆期末库存上调 60 万至 1.241 亿吨，压榨下调 20 万吨。豆多与粕多之间还隔着压榨利润、进口节奏和开机率。[豆粕一五月](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-007.json)日收差 254 元，夜间[250 元](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-012.json)，国内[仓单原单位](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/futures/part-019.json)增 3,000 到 47,715。若到港多而开机受限，近月仍可能偏紧。未核实国内到港与实际开机共振，暂不卖近买远。四条链均缺逐家同步采购、套保与销量，未将理论加工差外推给上市公司。

## 6. 统一机会榜

只比较能把“高加工量下成品油累积、二月可能补跌”转成损益的方案。评分对应条件价格，持有至 12 月 18 日 14:45 以前。分项依次为逻辑、赔率、催化、价格、拥挤，上限 25、25、20、15、15。

| 候选 | 参考及条件 | 持有 | 逻辑 | 赔率 | 催化 | 价格 | 拥挤 | 总分 | 当前行动 |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 榜1 反弹失败空 SC2702 一手 | [12 日 02:30 末值 547.6](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/night/part-020.json)，按触发后 556 测算 | 14 或 15 日至 18 日 | 17 | 14 | 14 | 9 | 8 | 62 | 等两段月差确认 |
| 榜2 买 SC2702P550、卖 SC2702P520 各一手 | [11 日两腿历史盘口](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/commodity_details/part-006.json)拼得 12.75，按标的 556 时净付 12 测算 | 14 日至 18 日 | 17 | 10 | 14 | 7 | 7 | 55 | 仅作限损比较 |

榜1有两层相对独立的正证。价格量仓显示增仓伴随日结走低，实物端有炼厂高开工下的成品油累积。夜盘和海外油价受同一冲击，合并看待。期限结构给出反证，波动率没有向下偏斜的额外支持。两层支持总分上限 69。下周库存提供催化，但装运消息双向，逻辑与催化都扣分。期货反弹后才有约两倍的毛收益风险比，故赔率一般。二月有交易量但缺夜间持仓和席位确认，压低价格及拥挤分。榜2同一假设，短期目标离下腿还远，时间价值和退出价差吃掉大半收益，再扣赔率、价格和流动性。跨月空近多远直接承担可交割货紧张的风险，现有曲线反对它。两笔油头寸不能分散同一运输风险。

## 7. 最多三张完整研究／交易卡

### 反弹失败后，二月原油还有多少下行空间

市场已经给需求走弱和供应恢复付了相当一部分价格。若近端仍紧，最合理的基准情景是夜间低位上方反复，空仓优于付费等方向。只有反弹后近端溢价也回吐，才有理由重新看向夜间低点。

| 一手短仓 | 条件或后果 |
|---|---|
| 工具与期限 | 空 SC2702，人民币元/桶。[标准合约](https://www.shfe.cn/products/futures/energyandchemical/sc_f/standard_ag_f/202312/t20231205_331279.html)每手 1,000 桶，最小跳动 0.1 元，实物交割。[合约记录](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/contract_meta/part-005.json)最后交易日 2027 年 1 月 29 日，计划远早于交割退出 |
| 触发顺序 | 12 月 14—15 日日盘先反弹到 558.2 附近或以上，再回落至 556—558。要求当时同一时点可核的一月减二月不高于 11、二月减三月不高于 4.0，且二月仍能在区间内卖出。按区间较差的 556 算，低于区间不追 |
| 来源与取消 | 558.2 是日收，555.8 为日低。11 为前段原日收差，4.0 要求第二段比夜间再窄一跳。若装运确认中断、前段再强或先到 536，放弃。15 日日盘未触发即作废 |
| 退出 | 上破至 565 止损，约回到日收与结算间的中部。进场后若两段重扩到 12.2、4.3 或以上即提前退出。目标 536 靠近夜低 535.7。最晚 18 日 14:45 平，不展期 |
| 成本与占用 | [能源中心 6 月 23 日逐月通知](https://www.shfe.com.cn/publicnotice/notice/202606/t20260623_832249.html)和[12 月 11 日参数汇总](https://chinaexchangecirculars.com/zh/parameters/ine/sc/)对二月列一般保证金 16%、限幅 14%。名义 55.6 万元，按入场计最低约 88,960 元，按 573.5 结算为 91,760 元。期货公司可上浮，一月参数不同，交易前重核 |

按开平各 20 元基础费用，预留合计 4—14 跳冲击滑点和约 60 元短期占资等成本，往返预算 500—1,500 元/手。开仓 556，净保本退出价 554.5—555.5 元。以下为各路径先触及退出条件或到时间的结果，无成交均为零。

| 路径 | 一手成本后结果 | 空仓 |
|---|---:|---:|
| 库存继续累积、曲线走平，先到 536 | +18,500 至 +19,500 元 | 0 |
| 两端没有继续松动，退出仍在 556 | −1,500 至 −500 元 | 0 |
| 运输风险回升，按 565 退出 | −10,500 至 −9,500 元 | 0 |
| 跳空至 585.3 才成交 | −30,800 至 −29,800 元 | 0 |

按夜末 547.6 直接空，同一目标仅余 10,100—11,100 元，至止损损失 17,900—18,900 元。假设入场后以最近结算 573.5 为压力锚，固定 14% 连续一、二板的理论价约 653.79、745.32，空头浮亏约 9.78 万、18.93 万元，另加成本。实际逐日结算、取整和扩板会改变数字。保证金率增加 5 个百分点，单按 556 需多 27,800 元，尚不含盯市亏损。封板可能完全买不回，止损不能封顶。人民币贬值也会削弱外盘下跌对境内空头的帮助。

## 8. 商品期权专项

[11 日日终质量表](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/options_quality/part-001.json)和[品种覆盖](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/options_index/part-002.json)显示 64/64 个品种均取得记录，目录 5,194 份合约中抽取 466 份，IV、Delta、Gamma 分别有效 381、438、439 份。有成交的 381 份三项各 381 份有效，成交量未知 0 份。逐面检查共 60 个局部平值、15 个可用偏斜。日终 421 份双边、35 份单边、10 份无日间逐笔，不等于全链可成交。

[SC2702 的 10 份样本](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/options_INE_SC/part-001.json)均为 2027 年 1 月 13 日到期的美式期权，其中 9 份 IV 有值。以 573.5 结算附近的 570 为局部平值，认购 41.63%、认沽 41.80%，[均值 41.715%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/options_surface/part-005.json)，比[同月二十日结算实现波动](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/market_state/part-012.json)31.99% 高约 9.73 个波动率点。610 购和 520 沽的 Delta 分别 +0.2678、−0.2704，均距目标不超过 0.05，IV 43.05% 减 43.07% 为 −0.02 个百分点。高波动体现事件风险，单一到期无法判断期限溢价。标的夜间已到 547.6，原 570 不是新平值。

**同样等反弹，限损是否值得。** [550 沽最后报价](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/commodity_details/part-006.json)14:59:38 卖价 25.10，[520 沽](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/options_INE_SC/part-001.json)14:59:03 买价 12.35。两腿相差 35 秒，净付 12.75 只是历史指示。假定 14 日标的反弹到 556 且满足第 7 章条件，同步可成交净支出不超过 12.00 才比较。按[一组各一手](https://www.shfe.com.cn/products/option/energyandchemical/sc_o/)，支出 12,000 元。用美式期货期权 600 步二叉树，逐节点比较提前行权，年化无风险率假设 1.3%，起始约 30 天，两腿同波动 42% 的模型净值约 11.93。以下为 18 日余约 26 天时的净值，每桶元，固定波动率为情景，忽略两腿偏斜变化。

| SC2702 退出价 | 事件消退 32% | 中性 42% | 冲击 52% |
|---|---:|---:|---:|
| 536 | 15.22 | 15.44 | 15.64 |
| 556 | 10.31 | 11.62 | 12.52 |
| 565 | 8.35 | 10.03 | 11.20 |

按净付 12，另假设双腿手续费、占资和退出折让共 0.5—1.5 元/桶，接近历史整组双边宽度 2.05 的半宽。中性波动三种退出结果约为赚 1,940—2,940 元、亏 880—1,880 元、亏 2,470—3,470 元。若仅跌回 547.6 且 IV 降至 32%，模型约 12.30，扣费仍亏 200—1,200 元。中途先触及期货失效位则按当时价差退出，表中为到计划日才到相应价位的独立情景。

仅看完整组合到期支付，净保本 537.5—536.5，跌至 520 或以下最大净赚约 16,500—17,500 元，涨至 550 或以上最大净亏约 12,500—13,500 元。短腿被提前指派、保证金抵扣失效或拆腿会产生额外期货风险，不能假设只占用净权利金。这个价差保护了跳空，短持兑现却小，暂不选。也不裸卖隐波。

## 9. 下一合法交易窗口风险地图

按[交易日历](https://www.shfe.com.cn/services/calenderandholidays/holiday/)及[交易时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)，周末没有新一轮中国夜盘，SC 下一段是 12 月 14 日周一 09:00 日盘。周五 21:00 至周六 02:30 已有 66 根五分钟线。[路透 11 日纽约市场报道](https://www.reuters.com/world/middle-east/oil-falls-after-us-house-vote-curb-iran-war-netanyahu-ouster-2026-12-11/)及[金融时报报道](https://www.ft.com/content/ae1d8740-dca7-4230-ab81-7c242f0e7018)显示布伦特和 WTI 基准分别收在约 84.77 和 77.20 美元/桶，日跌约 6% 和 5.75%。按海外报道的基准口径用于风险背景，未把它们当作同步同月的可成交对冲腿。大部分时段与国内夜间重叠，不能把全部跌幅在周一再扣一次。

市场已交易缓和预期，尚无足够事实证明航运恢复。周末若有可核装船、保险或通航变化，重估跳空，不能只看政治表态。若周一直接越过目标，剩余空间消失。若内盘逆外盘走强且前段升水扩大，以交割风险优先，按第 7 章取消。

## 10. 未来24小时／7天事件

| 北京时间 | 哪项变化值得改判 |
|---|---|
| 12—13 日未来 24 小时 | 波斯湾装运和运输安全无固定发布时间。实际连续恢复才增加供给证据，再次中断则空头面临非线性风险 |
| 14 日日盘及当周近月移仓 | 观察一二月及二三月同步报价和深度。临近交割的一月若失去代表性，撤销依赖该段的交易条件。铝同时看去库是否持续 |
| 15 日 10:00 | [国家统计局日程](https://www.stats.gov.cn/sj/fbrc/bnxxfb/)的工业、能源及消费数据。若加工回升同时成品需求改善，原油需求走弱判断降级。若仅高加工而消费弱，继续核库存 |
| 16 日 23:30 | 按[EIA 周度安排](https://www.eia.gov/petroleum/supply/weekly/schedule.php)查截至 11 日当周。开工下滑仍连续累库比单周原油增加更偏空。原油和油品同去库则收回供给宽松假设 |
| 16—18 日 | 跟踪港口甲醇分区库存、铝锭到货及南美天气更新，无确定时点的调查以实发为准。若两地去库同步或大豆主产区受损，重估近月风险。18 日退出本轮短持 |

## 11. 最终行动四行

A. 继续空仓，SC2702 的近月升水仍在扩大。

B. 榜1 SC2702 仅在反弹失败且两段月差转弱后按第 7 章试空。

C. 先看 14 日近月交付溢价，再看 16 日 EIA 油品和开工率。

D. 回避榜2 追买波动率及裸卖期权，前者短持兑现有限，后者承担周末跳空。
