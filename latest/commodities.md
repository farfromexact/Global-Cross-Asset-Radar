# 商品 Radar｜欧线运费兑现早一周，12 月空头就会亏钱

北京时间信息截点 2026-12-15 07:39｜China-Commodities-Engine 提交 fc1fcf413fd30e74c89f8d3f04248661b12daa00。日盘截至 12 月 14 日，夜盘归 15 日。公开产业资料于北京时间 07:43–07:57 检索，仅取截点前已公开版本。

## 1. 一句话结论

**继续空仓。** [集运欧线 EC2612 收 2876](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-004.json)，扣掉[首期 2497](https://www.sse.net.cn/index/scfisTrace)，后两期需均值 3065.5。等 21 日第二期后复算空头余量，若高运价迅速兑现或期价先跌就放弃。

## 2. 数据质量与覆盖数表

| 能回答的问题 | 样本和边界 | 对判断的影响 |
|---|---|---|
| 哪里在动 | [全品种表](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/radar_screen.json)及[合约上下文](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/commodity_context.json)于 15 日 07:34 生成，77 个不同品种。[11 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/snapshots/2026-12-11.json)与[14 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/manifest.json)均有 806 份商品期货，逐合约对齐，无新增、退出或持仓缺口 | 5 个主力切换、16 组曲线换对。粳稻、普麦、早籼稻、强麦、动力煤缺有效近次配对，不能用静止价格证明稳定 |
| 能否比较结算 | [字段复核](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/field_quality/part-001.json)及[总览](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/overview.json)覆盖 20 场 80 组，未解错配 0，尚待后续对照 6 组。14 日期货 806、期权 458 仍待下一交易日昨结核验 | 可以读当日结算，尚未通过次日交叉确认。供应商记录不等同交易所逐笔复核 |
| 隔夜发生了什么 | [夜盘记录范围](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-001.json)覆盖全目录，500 份有成交末值，306 份无夜间交易记录。主力 55／77 有末值，其余 22 不补零 | 14 日晚至 15 日凌晨，最后有成交的已完成五分钟线，非官方夜盘收盘。无可用夜间持仓。没有夜盘制度与无成交须分别判断 |
| 波动率能否定价 | 14 日 [64 个期权品种的抽样](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/options_quality/part-001.json)，458 份中 IV／Delta／Gamma 有效 359／446／446。有成交 361 份中为 359／361／361，成交未知 0 | 日盘历史双边 420／458，有成交样本双边 359／361。两笔有成交但无 IV 是[钯 PD2702-P-220](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/options_GFEX_PD/part-001.json)和[燃油 FU2701P5000](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/options_SHFE_FU/part-001.json)。多数品种只能研究单个到期 |

## 3. 商品仪表盘

按[合约日线](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/commodity_context.json)与[同月结算序列](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/radar_screen.json)计算，列前收→14 日收／结、收对前收与结对昨结、五日同约结算变动、日末主力／全部可比月份持仓增减（手）。末列为 15 日所属夜盘末值及对 14 日收／结的变化。涨跌均为 %，价格按合约原生单位，欧线为点、原油元／桶、黄金元／克、白银元／千克，其他元／吨。郑商所 7xx 为 2027 年相应月份。

| 板块及合约 | 前收→收／结 | 收／结涨跌 | 五日 | 持仓变化 | 夜末，对收／结 |
|---|---:|---:|---:|---:|---:|
| [航运 欧线 EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-004.json) | 3636→3609／3601.5 | −0.74／+1.69 | +8.74 | −1182／−97 | 无夜盘 |
| [能源 原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-005.json) | 558.2→546.4／544.7 | −2.11／−5.02 | −6.84 | +6306／+4759 | [543.3](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-020.json)，−0.57／−0.26 |
| [液化气 PG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-007.json) | 5557→5389／5438 | −3.02／−3.94 | +0.07 | +1854／−930 | [5253](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-015.json)，−2.52／−3.40 |
| [化工 甲醇 MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-009.json) | 3149→3002／3043 | −4.67／−4.73 | −0.23 | +91990／−46762 | [2983](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-012.json)，−0.63／−1.97 |
| [对二甲苯 PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-009.json) | 7960→7744／7774 | −2.71／−4.89 | −3.67 | +33349／+30028 | [7840](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-018.json)，+1.24／+0.85 |
| [精对苯二甲酸 TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-011.json) | 5826→5660／5714 | −2.85／−4.19 | −2.02 | +8574／−84468 | [5670](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-024.json)，+0.18／−0.77 |
| [黑色 铁矿 I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-006.json) | 633.5→619／625.5 | −2.29／−2.04 | −3.84 | +52682／+61436 | [623.5](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-009.json)，+0.73／−0.32 |
| [焦煤 JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-006.json) | 1334.5→1315／1322 | −1.46／−1.31 | −0.53 | +9874／−14207 | [1340](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-010.json)，+1.90／+1.36 |
| [螺纹 RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-003.json) | 2969→2938／2950 | −1.04／−1.07 | −2.80 | +140823／+108893 | [2948](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-018.json)，+0.34／−0.07 |
| [有色 铜 CU2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-002.json) | 92180→91020／91640 | −1.26／−1.27 | −1.87 | +4242／+24960 | [89690](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-006.json)，−1.46／−2.13 |
| [贵金属 金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-001.json) | 789.66→799.68／800.18 | +1.27／−0.50 | −0.36 | +1751／+8057 | [792.06](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-003.json)，−0.95／−1.01 |
| [银 AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-001.json) | 10199→10227／10290 | +0.27／−2.62 | −4.59 | −6930／−2486 | [9927](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-001.json)，−2.93／−3.53 |
| [新能源 碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-011.json) | 83720→85060／84800 | +1.60／+4.28 | +1.31 | +4541／−18377 | 无夜盘 |
| [农产品 豆粕 M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-007.json) | 2896→2877／2895 | −0.66／−0.82 | −0.07 | +83041／+65574 | [2873](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-012.json)，−0.14／−0.76 |
| [苹果 AP705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-008.json) | 4817→4949／4916 | +2.74／+2.16 | −1.66 | −17433／−23361 | 无夜盘 |

14 日收盘涨／跌／平为 24／48／5，结算为 13／56／8。两种收益严格反号 **16／77**，至少一端为零 8，缺 0。主力与全月持仓严格反号 **26／77**，触零 5，缺 0。夜盘按前收有 31 涨、24 跌，按前结为 17 涨、37 跌、1 平，13／55 反号。能源化工组含航运 26 个，日结中位 −3.69%，夜间 23 个对收中位 +0.30%，反弹不足以抹掉日跌。黄金日间加 10.02、夜间减 7.62，净加 2.40 元／克。白银日加 28、夜减 300，已转负。夜盘不再计作另一个完整交易日。

[逐月持仓表](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/commodity_context.json)中，新主力／原主力／总变化为[纯碱 705 与 701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-010.json) +62,766／−46,163／+22,124，[乙二醇 2702 与 2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-006.json) +27,549／−25,715／+27,685，[焦煤 2705 与 2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/report/part-018.json) +9,874／−27,640／−14,207，[PVC 2705 与 2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-008.json) +45,170／−58,321／−29,046，[镍 2702 与 2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-002.json) +3,578／−1,111／+8,235。甲醇没切主力也有如此大的反号。单月增仓无法区分移仓、新多和新空。

## 4. 当前供需与合约定价的分歧

**运价要涨多少，取决于在何时离港。** [上期能源 2026 年合约](https://www.shfe.com.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html)、[交割规则第 39 页](https://www.ine.cn/products/futures/index_f/ec_f/manual/202308/P020250812538017993692.pdf#page=39)及[航交所 2026 发布日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)将 12 月现金交割锚定 14、21、28 日三次 SCFIS 欧洲基本港指数的算术平均。[6 月 18 日编制规则](https://www.sse.net.cn/cninfo/notice/index/202606/P020260618663282893229.pdf#page=4)采上周一至周日实际离港航次、含实收费附加费，周一 15:05 发布。14 日的 [2497](https://www.sse.net.cn/index/singleIndex?indexType=scfis) 比 7 日 2268.80 高 10.06%，公布晚于 15:00 收盘。不能按公布前价格成交。

[12 月合约](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-004.json)前收 2887.5→收 2876，昨结 2878→结 2881。按收盘倒算余两期均值 (3×2876−2497)/2 = 3065.5，比首期高 22.77%。按结算则要 3073。若两期连续以相同周速上涨，每周需约 14.5%。[EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/report/part-019.json)收 3609，比 12 月收盘高 25.49%，但比未定两期均值只高 17.73%。同板块 3 月收 2177.5，1 月溢价集中，主力减 1182 手中有 1070 手对上 3 月增仓，无法证明春节前需求突然消失。

**用订舱报价检验，而非直接把美元当指数点。** [航交所 2 月箱型权重](https://www.sse.net.cn/cninfo/notice/index/202602/t20260205_1413378.jsp)和[3 月换算系数](https://www.sse.net.cn/cninfo/notice/index/202603/t20260302_1413758.jsp)结合[《期货与金融衍生品》2025 年第 5 期第 21 页](https://www.shfe.com.cn/services/marketresearch/magazine/202601/W020260120637791494787.pdf#page=2)的经验基期，作近似映射。20、40 尺美元价为 T、F，参考点数为 998.95264 × (0.25T/830 + 0.75F/1500)。830 和 1500 是研究估值，国内样本、箱量和离港日都会造成误差。

[GATH 两周报价表](https://gathlogistics.com/)及[12 月 12 日行业周报](https://finance.sina.com.cn/money/future/wemedia/2026-12-12/doc-inkcweqf2862671.shtml)中，12 月 4 日 2623／4063 和 11 日 2969／4707 分别折成 2818.61、3244.38。两档均为[当周订舱市场评估](https://www1.sse.net.cn/index/faqnew.jsp)，没有逐票离港匹配。若分别落在 21、28 日，交割约 2853.33，空头毛空间仅 22.67 点。若第二档已赶上两个离港周，交割上移至 2995.25，反亏 119.25 点。若依次兑现但指数只达两档估算的 96%，交割降至 2772.49。即使看对运价涨幅，错一周也会做错方向。

[德鲁里 12 月 10 日](https://www.drewry.co.uk/supply-chain-advisors/world-container-index-weekly-update/world-container-index-assessed-by-drewry)上海至鹿特丹 40 尺 4244 美元，涨 6%，低于基本港篮子 4707。[赫伯罗特 12 月 1 日计价](https://www.hapag-lloyd.com/zh/services-information/news/2026/11/shipping-between-far-east-and-europe--a-price-announcement-is-av.html)的 3000／4500 约折 3150，部分附加费另计。两者使高价迅速兑现有疑问，仍不足以排除。**选择等第二期，放弃凭首期低于期货就直接卖空。**

## 5. 产业链图

**船公司提价 → 订舱 → 离港 → 交割。** [马士基 11 月 25 日通知](https://www.maersk.com/news/articles/2026/11/25/revise-peak-season-surcharge-far-east-asia-north-europe)的远东北欧旺季附加费于 12 月 14 日起为 750／1500 美元，[12 月 14 日通知](https://www.maersk.com/news/articles/2026/12/14/pss-update-far-east-asia-to-north-europe-jan)明年元旦改为 1000／2000。只看增量 250／500，全市场同步足额传导才约 325 点。即使对 3244 点加满也只到 3569，距 1 月收盘不足 40 点，基础报价再涨 1.22% 就能填平。不能把一家公司的附加费再次叠加到已经包含它的运价。[1 月发布日历](https://en.sse.net.cn/eninfo/Bulletin/202612/t20261208_1481071.shtml)对应 11、18、25 日定盘。若船期延到 12 月 28 日至 1 月 3 日离港，对应 1 月 4 日发布，两个交割月都不计入。不能用空 1 月代替空 12 月。

**原油 → 芳烃 → 聚酯。** [原油 1、2、3 月日收](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-005.json)为 562.8／546.4／542.4，[02:30 同刻末值](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-020.json)为 558.8／543.3／539.3。近两月差 16.4→15.5，次两月差仍 4，近端相对紧，整条曲线在下移。[EIA 12 月 8 日展望](https://www.eia.gov/outlooks/steo/report/global_oil.php)估中东 11 月受限产量 320 万桶／日，全球四季度仍日增库逾 120 万桶。绕道受阻可能使前端持续贵。若用每吨 PTA 耗 0.655 吨 PX 的固定情景、暂不计加工费，TA703−0.655×PX703 从前收 612.20 到日收 587.68、23:00 到 534.80 元／吨。按日结却有 622.03。夜间 PX 多涨 96 元，PTA 仅涨 10 元，成本吸收差 52.88 元。用量假设改 0.65，夜间仍少 52.40。绝对差不足以覆盖多少成本须查实际加工费与税基，不把它当利润或可成交跨品种报价。

**铁矿、焦煤 → 铁水 → 钢材。** [光大期货 14 日晨报转引钢联](https://finance.sina.com.cn/money/future/fmnews/2026-12-14/doc-inkeahet4683124.shtml)，247 家日均铁水 226.8 万吨，周增 1.62 万吨，但盈利率 9.96%。47 港库存 17565.34 万吨，周减 91.94 万吨、同比多 1453.87 万吨。若给到 5 月前 20 周抹平这笔静态超额，周均需减 72.69 万吨。眼下速度够，持续性未知。[14 日午后更新的 7–13 日到港](https://qhweb.eastmoney.com/news/202612143954609815.html)为 2683.5 万吨，周减 272.4 万吨，削弱单凭高库存追空的理由。若恢复到港而盈利仍低，去库会失速。夜盘焦煤回升 25 元，螺纹仅补 10 元，利润修复尚无把握。

**仓单 → 近月铜 → 远月供应。** [Wind 产品仓单记录](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-019.json)中，11→14 日铜 11280→23195、碳酸锂 13098→13328、原油 3181000→3181000、豆粕 47715→47715，均按各品种原生单位，未独立确认为交易所吨数。[14 日钢联社库](https://qhweb.eastmoney.com/news/202612143954634324.html)铜 6.65 万吨，较 10 日增 0.74 万吨。按[铜交割时点](https://www.shfe.com.cn/products/futures/metal/nonferrousmetal/cu_f/standard_cu_f/202312/t20231205_331277.html)，15 日临近交割转仓可使仓单与社库同时变化，两者不能相加。避开临交割月，[1 月减 2 月](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-002.json)前收 2030、日收 2490、日结 2340，[01:00](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-006.json) 89690−87230 = 2460 元／吨。价差没有随库存增加而消失，待交割后复核仓单流出和现货升贴水。锂则要看到仓单逆转且多月增仓才能把强势解释为持续紧缺。

**大豆 → 压榨 → 豆粕。** [美国农业部 12 月 10 日供需报告第 2 页](https://www.usda.gov/oce/commodity/wasde/wasde1226.pdf#page=2)把 2026/27 美豆出口调高 2000 万蒲式耳，压榨调低同量，期末库存仍 3 亿蒲式耳。海外压榨收缩可能支持粕价，出口增加也可能改善进口地原料供应。国内豆粕仓单持平、5 月增仓下跌，等到港转成压榨量和油厂库存再判断，不能把美国出口增量全算给中国。

## 6. 统一机会榜

按逻辑、赔率、催化、价格期限、拥挤技术五项，上限分别 25、25、20、15、15。条件分只评价所列假设，当前没有执行指令。

| 具体工具与方向 | 参考价、持有期 | 五项评分及总分 | 判断 |
|---|---|---|---|
| 1．卖出一手欧线 EC2612 | 14 日收 2876。只评第二期 2800、22 日可卖 2876 的情景，持至 28 日 | 18/11/17/7/4=57 | 现价不评分。三期平均明确，第二期可观测。末期船期敏感，薄成交严重扣分。只复核 |
| 2．卖出一手欧线 EC2701 | 14 日收 3609，若 22–28 日同窗退出 | 不评分，交割前重估幅度无法核实 | 更活跃，但 1 月定盘没有锁定，约 40 点误差即可改判 |
| 3．买入原油 SC2702 的 540 购、沽各一手 | 14 日收合计 55.05 元／桶，三日事件窗口 | 不评分，缺少覆盖权利金的路径优势 | 能防双向跳跃，温和波动仍损耗 |

首项的有效支持限于交割结构与订舱兑现之间的缺口。近月相对远月已便宜，成交稀少，不能再给价格确认一票。不同报价反映相近运费冲击，合并按一层、上限 59，未来定盘不提前计入。原油期权与航运分享运输扰动，不能在没有组合损失约束时一起承担。

## 7. 最多三张完整研究／交易卡

### 欧线 12 月空头，先问价格会不会比数据走得更快

14 日 EC2612 成交 109 手、持仓 1134，1 月 15454／27507，3 月 6461／13579。[交易所 11 月 24 日安排](https://www.shfe.com.cn/services/trading/marketmaker/202611/t20261124_834194.html)列了 1、3、4 月做市，未列 12 月。以下到期情景均以未先止损为前提，按[每点 50 元、每跳 0.5 点、现金交割](https://www.shfe.com.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html)计算。假设开仓到平仓或交割合计 12 点，含手续费及交割费预留 4、滑点与冲击 7、资金 1，合计 600 元。实际费率、可持至交割资格、保证金与剩余流动性须重核。

若偷用 2876，按两档依次实现、两周都高、两周依次打 96 折，扣费后约 +534、−6563、+4576 元。第一种的毛缓冲 22.67 点，扣费只剩 10.67 点。固定末期 3244.38，首个未定周从 2818.61 向高档多兑现 **7.52% 的档间涨幅**，就能吃光净利。没有证据说实际传导会慢到这个程度。

设 21 日 15:05 公布值为 X，最后一期为 Y，22 日可卖价格为 P。持有至 28 日现金交割的理论净点数为 P−12−(2497+X+Y)/3，最终按交易所发布值结算。把 Y 的低、中、高分别放在 2818.61、3244.38、3570。高档用约一档额外提价作压力，未把 1 月费率套用到 12 月。

| 保持 X=2800 | 低档净利 | 中档净利 | 高档净损 | 好坏比／两态保本胜率 |
|---|---:|---:|---:|---:|
| 仍能卖到 2876 | 7940 元 | 844 元 | 4583 元 | 1.73／36.60% |
| 只能卖到 2867.5 | 7515 元 | 419 元 | 5008 元 | 1.50／39.99% |

保本门槛为净损除以净利与净损之和，不是胜率预测。中档最贴近最新订舱信息，收益却很小。要求中档仍赚钱、好坏比至少 1.5，后一条更严，**P ≥ 12 + (2497 + X + 3269.444)/3**，按 0.5 点向上取整。3269.444 是低、高档按 40% 和 60% 加权。若价格不动，X 至多 2825.56 才有交集。若 X=2850，仍卖 2876，中档仅约 10 元，好坏比降至 1.31。成本从 12 提至 24 点，X=2800 时最低卖价变 2879.5，旧价失格。

22 日 09:00 后才可能验证。先看 18 日订舱与 21 日公布的 14–20 日离港数据能否支持低档，若第二期走强且下一批已兑现高价就取消，不能仅靠期货同步涨高重启。随后读取当时卖出可成交买价，09:00–09:15 未达到限价、滑点过预算或无法交割都放弃。即使过线也只进入复评，低档发生频率未获验证。若作路径测试，入场后可买回价较卖价高 80 点即退出，含成本计划亏 4600 元，80 点约等于 240 点末期意外除三。若先止损不再领取交割结果。若提前退出时价未动，损失 600 元。到期最后一次指数发布晚于终盘，坏情景可以直接越过止损。

[14 日合约参数原始栏](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/contract_meta/part-005.json)与[交易所 9 月 21 日公告](https://www.shfe.com.cn/publicnotice/notice/202609/t20260921_833507.html)给出 12 月 22%／20% 的保证金与幅度参照，[申万期货 14 日通知](https://www.sywgqh.com.cn/Pc/Customer_Service/Cover_Cost/132462.html)列次日公司标准 39%。按结算 2881 算约 3.17 万／5.62 万元。[交割手册第 29 页](https://www.shfe.com.cn/products/futures/index_f/ec_f/manual/202511/P020251118364288519657.pdf#page=29)列最后交易日前第二个交易日起最低 30%，同价约 4.32 万元。规范化参数空白，不能当 22 日承诺。机械一、两次同幅涨停损失约 2.88 万、6.34 万元另加费，提保、扩板或无对手均会加剧。若换 1 月同样一手、同按 12 点费用，到 28 日市场若标在 3569／3609／3709，按 3609 参考卖出分别 +1400／−600／−5600 元。三者为重估假设，未锁结算。空仓三者均为零，当前更好。

## 8. 商品期权专项

[原油样本](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/options_INE_SC/part-001.json)标的为 SC2702，2027 年 1 月 13 日到期，[美式、每手 1000 桶](https://www.shfe.com.cn/upload/20210810/1628562594419.pdf)。14 日 540 购／沽成交 233／181，持仓 147／204，收 30.80／24.25，结 34.00／29.35，收盘合计比结算少 8.30 元。Wind IV 43.12%／42.88%，样本平值约 43%，[20 日同约年化实波](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/radar_screen.json) 35.37%。600 购、510 沽 Delta +0.2531、−0.2741，均在 ±0.03 内，购减沽 43.62−43.73＝−0.11 个波动率点。不能把单期偏斜当方向。夜末标的 543.3，原腿仍近价，但日盘快照不同步，需重估。

以日收 546.4、剩余 30 个自然日做复算。用 500 步期货期权二叉树，利率假设 1.5%，每步允许提前行权，波动率统一 43%，理论跨式 53.57，低于收盘和。三天后余 27 日，假设往返共 1 元／桶含价差、费和资金，按付 55.05 计，以下为每组千元净损益。只是机制试算，没有按收盘同时成交的证据。

| 三日后期货 | IV 降至 33% | IV 仍 43% | IV 升至 53% |
|---|---:|---:|---:|
| 520 | −14.83 | −4.10 | +6.85 |
| 546.4 | −16.85 | −5.19 | +6.51 |
| 575 | −6.80 | +3.17 | +13.92 |

跌到 520 又降波，跨式只值 41.22，净成本前买价须低于 40.22 才能赢。若单纯看跌，期货更直接，但承担跳涨和追保。若持至到期、忽略提前行权，毛支付为 1000×|结算价−540|，扣保费的两端为 484.95／595.05，再扣同额费用为 483.95／596.05。行权产生期货敞口，未平仓前不能只看权利金。反向卖波也经不起运输突发跳空。

[锂 5 月标的、4 月 8 日到期](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/options_GFEX_LC/part-001.json)的 102000 购和 75000 沽 Delta +0.2447／−0.2456，RR +2.15 点，但成交仅 12 对 436。[TA703 的 5700 档](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/options_CZCE_TA/part-001.json)购沽 27.47%／27.71%，[PX703 的 7800 购](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/options_CZCE_PX/part-001.json)零成交无 IV。它们无法共同给加工价差定价。各样本没有足够同标的多期可比点，期限斜率不作判断。

## 9. 下一合法交易窗口风险地图

[交易所交易时间](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)及[休市安排](https://www.shfe.com.cn/services/calenderandholidays/holiday/)下，上海与北京时间一致。15 日周二 EC 无夜盘，08:55 集合申报、08:59 撮合阶段、09:00 连续，首次消化 14 日 15:05 定盘。[原油、铜等交易时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)已有 15 日所属夜盘，日盘 09:00 续交易。不要把它们当作与 EC 同时首次开市。

[路透 14 日纽约结算报道](https://www.reuters.com/business/energy/oil-rebounds-four-month-lows-fear-more-houthi-attacks-2026-12-14/)及[分月报价 Close 栏](https://pricing.ems.schneider-electric.com/cme/ngco/default.aspx)显示，WTI 1 月 77.52、布伦特 2 月 84.78 美元／桶。按 WTI 美东 14:30 为北京 03:30，晚于 SC 末值一小时。纽约冬令时 14 日 18:39 已过[常规能源电子盘重开点](https://www.cmegroup.com/markets/energy/crude-oil/light-sweet-crude.contractSpecs.html)，未取新一场同刻可成交组合。内外品质、币种和税费不同，不能用两个结算价直接造套利。15 日 21:00 再开夜市的品种归 16 日，EC 仍要等下一日盘。

## 10. 未来24小时／7天事件

- 15 日 10:00 看[国家统计局 11 月生产、能源和投资](https://www.stats.gov.cn/sj/fbrc/)。钢材产出若强而终端投资弱，优先检验成材库存，不能只上调矿石需求。21:30 [美国 PPI](https://www.bls.gov/schedule/2026/12_sched.htm)落在夜市，美元走强且贵金属再创新低才增强外部压力。
- 16 日 23:30 [EIA 周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)在 SC 交易中。上期成品油累库，若转去库却伴随炼厂降负荷，不能等同需求增量。观察近月差是否同步扩大。
- 18 日 09:00 [瓦楞原纸期货上市](https://www.shfe.com.cn/publicnotice/notice/202611/t20261127_834270.html)，属于未来扩围。当天跟踪下一次欧洲基本港订舱价，若新高伴高执行率，空头的慢传导假设弱化。
- 21 日 15:05 取得第二期定盘。真正的意外是其与新订舱组合把余下隐含门槛推到可支持区间之外。28 日最终定盘在七日窗外，别提前计入。

## 11. 最终行动四行

A. 继续空仓，两周兑现顺序足以反转欧线空头损益。  
B. 仅复评榜首 EC2612 空头，21 日定盘后按第 7 章核价，高运费已兑现或期价先跌则取消。  
C. 观察 16 日原油库存和 18 日订舱，核对库存与传导时间。  
D. 回避把 EC2701 当近月替代，也不追买 SC2702 平值跨式。

