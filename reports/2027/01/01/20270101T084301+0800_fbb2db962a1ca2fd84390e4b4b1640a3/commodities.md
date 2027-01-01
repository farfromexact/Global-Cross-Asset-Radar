# 商品 Radar｜原油收在日高附近，为什么近月溢价却缩了？

北京时间信息截点 2027-01-01 08:03｜研究 v31，收件规则 v29｜[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_manifest.json) 2f27ad5cac2c47671ef8c2c832ec4f542ad89234。国内交易日 2026-12-31，海外截至各自最近已完成时段。公开原件于 1 月 1 日北京时间 08 时段核取，仅计截点前已发布事实。

## 1. 结论

**继续空仓。** [国内休市](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834540.html)，24 小时没有追买窗口。最怕上海原油 [SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)跳涨，但[护航通行增加](https://www.ukmto.org/-/media/ukmto/products/update-127-jmic-advisory-31-dec.pdf?rev=b0f6f546dbb547918393696e5a1ca8dc#page=8)、近差缩小，573.3 元抢多一手计划亏 14,800 元，大于延续情形净利 12,400 元。只接受复市让价，持一至三日，低确信。

【X1｜触发1月4日09:00至09:05首个双边报价卖一566.9至568且同秒三月布油买一至少90美元且霍尔木兹仍为SEVERE，条款已核、往返不超600元；撤销任一不符、不同步、首报未成或到时】

## 2. 数据质量与覆盖数表

**可判断同月涨跌和换仓方向，不能把国内收盘后的海外变化算进当天持仓。**

| 数据 | 确认范围及北京时间 | 能支持的结论 |
|---|---|---|
| [12 月 31 日全表](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_screen.json)与[逐品种记录](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json) | 1 月 1 日 07:01:08 生成，日终时点 15:00，76 个不同品种，含黑色、金属、能源化工、新能源、农业和航运 | 收益列以结算为准，按同月查收盘。普麦、早籼稻等配对不足不估月差 |
| [30 日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)、[31 日日终](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)与[结算复核](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/wind_daily/field_quality.json) | 806 → 795 合约，交集 795，无新增。粳稻 JR 六个、强麦 WH 五个离开样本，WH701 缺结算与持仓 | 20 日 80 组已比项无错配，9 组有待核。31 日 794 个期货结算尚待下一同约昨结验证，未发现冲突。退出样本不当作平仓 |
| [夜盘五分钟线](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/night_session/latest.json) | 31 日 07:13 汇总，30 日晚起，528/795 有夜盘成交，267 条无夜盘成交，主力有末值 55/76 | 末根已完成线，非官方夜收。没有 31 日晚新一轮，21 个空值不补零 |
| [合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_terms.json)与[原件](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/contract_meta.json) | 31 日 16:11 乘数与单位，静态跳价 12 月 19 日复核 | 限对应月份与源日，复市前核有效费率、风控、交割限制 |
| [商品期权](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/options/quality_latest.json) | 31 日 64 品种、456 份合约，435 条结算待核，21 条缺失，原始零价不用 | 可做局部估值，缺同刻可成交组合价 |
| 外部 | [EIA 截至 25 日当周](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm)、[12 月年度预测](https://apps.fas.usda.gov/psdonline/circulars/oilseeds.pdf#page=20)、[31 日油价结算报道](https://www.thestar.com.my/news/world/2027/01/01/crude-futures-settle-higher) | 频率不同，国内同质到岸现货的外部检索未获得可靠数据，不用代理基差下单 |

## 3. 商品仪表盘

**铜与燃料油强，原油、甲醇则是日盘逆转。** 同一合约，持仓为当月与可比各月日变动手数。价格除原油元／桶、黄金元／克、欧线点数外为元／吨。收盘比前收，结算比前结，[五日固定当期合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/market_state_latest.json)。夜末为 30 日 23:00，铜和不锈钢到 31 日 01:00，原油、黄金到 02:30，缺项为横线。

| 品种与合约 | 前收 → 夜末 → 收盘 | 结算 | 收／结日变% | 结算五日% | 本月／各月持仓变动 |
|---|---:|---:|---:|---:|---:|
| [原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-019.json) | 555.8 → 549 → 573.3 | 559.1 | 3.15/-1.38 | -2.37 | -3594/-3222 |
| [低硫燃料油 LU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-019.json) | 4335 → 4273 → 4493 | 4383 | 3.64/0.25 | -1.84 | 11499/7184 |
| [燃料油 FU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-020.json) | 3563 → 3567 → 3783 | 3678 | 6.17/1.94 | 1.07 | 14521/37686 |
| [甲醇 MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-017.json) | 3109 → 3066 → 3218 | 3132 | 3.51/-1.26 | -2.97 | -77544/-150478 |
| [铜 CU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-020.json) | 91680 → 91850 → 98950 | 96380 | 7.93/5.37 | 5.52 | 10333/-4753 |
| [黄金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-020.json) | 767.62 → 758.68 → 769.8 | 762.28 | 0.28/-0.79 | -2.33 | -7734/-7715 |
| [不锈钢 SS2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-020.json) | 13495 → 13655 → 13685 | 13640 | 1.41/1.34 | -0.22 | -3200/-21162 |
| [铁矿石 I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-018.json) | 606.5 → 602 → 606.5 | 605 | 0.0/-0.33 | -2.81 | -1030/8061 |
| [丁二烯橡胶 BR2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-020.json) | 17450 → 17080 → 17595 | 17205 | 0.83/-1.63 | 5.26 | 4127/-20919 |
| [胶版印刷纸 OP2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-020.json) | 3664 → 3636 → 3702 | 3654 | 1.04/-0.05 | 0.66 | 2956/-3765 |
| [碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-019.json) | 85580 → — → 86200 | 86020 | 0.72/0.42 | -3.52 | 2319/-2573 |
| [棕榈油 P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-019.json) | 9397 → 9437 → 9596 | 9488 | 2.12/0.86 | 1.45 | 11818/13331 |
| [豆油 Y2705](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-019.json) | 8143 → 8165 → 8216 | 8183 | 0.9/0.04 | -1.49 | -8428/-21927 |
| [玉米 C2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-018.json) | 2128 → 2118 → 2125 | 2120 | -0.14/-0.47 | -0.33 | 43058/55830 |
| [集运指数（欧线） EC2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-019.json) | 2267.5 → — → 2300 | 2303 | 1.43/2.45 | -10.44 | -205/-1012 |

按[全样本未舍入变动](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)，收盘与结算方向 75 对有效，67 对都非零，16 对反号（收涨结跌 14，反向 2），双零 4、收涨结平 2、收平结跌和结涨各 1，缺 1。主力持仓对各月合计 75 对有效，71 对都非零，11 对反号（主增总减 7，反向 4），双零 3，主平总减 1，缺 1。

原油夜里跌 6.8，日盘涨 24.3。铜至 01:00 仅涨 170，日盘再涨 7100。甲醇先跌 43 再涨 152。切回结算，原油和甲醇的反弹都不足以抬高全天成交重心至昨结以上。换月的丁二烯橡胶、胶版纸、不锈钢，按[旧二月合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)对[前日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)，收盘分别 17765→17950、3700→3704、13455→13675，结算 17800→17545、3696→3684、13440→13625，持仓各减 21553、6691、20841 手。前两个三月增仓不足以抵掉二月减仓，不锈钢两月同减。

## 4. 当前供需与合约定价的分歧

**海运风险已经抬价，能否再涨取决于还有多少是上海收盘后才发生的。**

[12 月 31 日上海国际能源交易中心原油 SC2702 的 Wind 日线](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)前收 555.8，夜末 549，日收 573.3，结算 559.1 元／桶。[同一会话的夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/night_session/latest.json)是 30 日晚至 31 日 02:30 的已完成五分钟末值。日盘已从夜末抬升 24.3 元。二月减三月[前日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)至当日，收盘价差从 8.9 缩到 8.0，结算差从 9.3 缩到 6.7。二月减仓 3,594 手，三月只增 461 手，[20 个可比月份](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)合计减 3,222 手。接近高点 573.8 的收盘允许回补加速解释，曲线没有跟着显示更紧。[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)连续两日为 3,181,000，按 Wind 原生记录，不能读成国内可动用总库存。

[新华社 1 月 1 日转报 12 月 31 日结算](https://www.thestar.com.my/news/world/2027/01/01/crude-futures-settle-higher)，纽约西得州轻油 WTI 2027 年 2 月 80.87 美元／桶，日涨 4.51，ICE 布伦特 2027 年 3 月 90.33，涨 6.01。[ICE 合约日历](https://www.ice.com/products/219/brent-crude-futures/expiry)显示二月布油已在 12 月 30 日到期，三月到 1 月 29 日。不能把两个油种相减当成布油月差。

最影响判断的是国内收盘时海外已涨到哪里。每经快讯在 [14:02](https://www.nbd.com.cn/articles/2026-12-31/4692549.html) 报布油 87.597、WTI 79.412，[15:04](https://www.nbd.com.cn/articles/2026-12-31/4692624.html)只报布油突破 88，[17:18](https://www.nbd.com.cn/articles/2026-12-31/4692848.html) 报 89.030、80.742，单位美元／桶。快讯未注明月份，且都与 15:00 不同步。固定人民币、油种差和运费，用 573.3 乘以海外结算除以各参照，布油对应 591.2、约 588.5、581.7，WTI 对应 583.8 或 574.2 元。88 只是关口，588.5 是按该关口算的上界情景。后一个时间点已在收盘之后，适合压低剩余空间做压力测试。不存在无风险的内外套利价。

若复市布油只有 90，按 88 与 89.030 两个参照，映射约 586.3、579.5 元。取后者为中间情形，因国内收盘已在高位、近差回落，前者只作延续目标。若退到 88，保守映射降至 566.7 元，即使国内回调也不值得接。

**另一个容易买贵的是铜。** 

[白宫 12 月 30 日公告第 1、2 项](https://www.whitehouse.gov/presidential-actions/2026/12/further-strengthening-actions-taken-to-adjust-imports-of-copper-into-the-united-states/)对附件所列精炼铜按进口消费申报或出库时间计，美东 1 月 1 日 00:01（北京 13:01）起 15%，2028 年起 30%，仍有例外。截点前政策已公布，第一道税尚未生效。进口商可付给境外的未税价，若终端价不动，由 100 降到 100/1.15＝86.96，或须把成本转嫁给美国客户。关税可以抬高美国境内溢价，同时把货源挤回其他市场。

[路透社 12 月 31 日伦敦 14:54](https://www.reuters.com/world/china/copper-miners-rise-trump-announces-tariffs-refined-copper-imports-2026-12-31/)报 LME 铜 12,456 美元／吨，涨 3.8%，早先一度跳涨 9%。该报道同时指出，2028 年税率还要翻倍，已有美国库存可能继续被留在境内，令美国以外的现货更紧。新增进口与既有库存对关税的反应可以相反。[上海 2701 与 2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)收 101440、98950 元／吨，[前一日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)至今月差从 3520 缩至 2490。近月减 15,521 手，二月增 10,333，全部可比月反减 4,753。[Wind 仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)从 5965 降至 5689，支持局部紧张。若是全面缺铜，近差更该走阔。[31 日行业综述](https://finance.sina.com.cn/money/future/fmnews/2026-12-31/doc-inkfyxmq0979220.shtml)提示部分到货推迟、线缆赶旧单而新增偏弱，与[国家统计局当日制造业生产 51.2、新订单 49.3](https://www.stats.gov.cn/sj/zxfbhjd/202612/t20261231_1966220.html)相容。后两者只作需求背景。等到货正常后仍去库且一二月差重新超过 3520，才把国内持续紧缺提升为主要解释。没有同刻同库、含税运保的进口平价，不追沪铜，也不把 15% 直接加给矿山售价。

## 5. 产业链图

**原油、海运和炼化。** [联合海事信息中心 JMIC 12 月 31 日第 127 期，情报截至北京时间 14:00，第 2B 节及分区威胁表](https://www.ukmto.org/-/media/ukmto/products/update-127-jmic-advisory-31-dec.pdf?rev=b0f6f546dbb547918393696e5a1ca8dc#page=8)显示，霍尔木兹海峡仍为 SEVERE，报告期五艘油轮和一艘散货船遇袭。可观察到的船舶自动识别信号极少，美国协助通行却由 24—26 日日均约 35 次增至 27—30 日约 39 次。将关闭应答器等同于海峡没有运量，会高估缺口。

[EIA 12 月 30 日引 Vortexa](https://www.eia.gov/todayinenergy/detail.php?id=68684)显示，三个绕行港口出货从 2025 年日均 240 万桶增至 2026 年 3—11 月 550 万桶，延布由 130 万增至 360 万，含境内流转。若后者损失一成就是每日 36 万桶风险量。尚未证实这项损失。[JMIC 在红海部分](https://www.ukmto.org/-/media/ukmto/products/update-127-jmic-advisory-31-dec.pdf?rev=b0f6f546dbb547918393696e5a1ca8dc#page=8)明确指出，袭击延布以东泵站是胡塞方面的声称，沙方未确认。短线买的是绕行也可能受阻，弱点在于护航仍在增加。

[美国 EIA 12 月 30 日周报库存表](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_NUS_W.htm)与[投入量表](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm)给出相反的约束。截至 25 日一周，商业原油不含战略储备从 4.23309 亿桶升至 4.28269 亿桶，炼厂原油投入由日均 1,748.3 万降到 1,725.8 万桶，开工率 98.2% 降至 97.3%。按七天算，投入减少只能机械解释约 158 万桶，余约 339 万桶还受产量、进出口、调整项影响。开工率不能替代裂解利润，若产品没跟上，原料越贵，炼厂越可能减量。

[三月低硫燃料油 LU2703 减燃料油 FU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)，前收差 772，夜末 706，日收 710，结算从 764 降至 705 元／吨。[低硫仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)从零增到 20,000，燃料油 58,850 不动。仓单均指 Wind 按品种记录的原生量，未向交易所复核，不跨品种相加。高硫端更强，不能从原油涨价推出低硫利润扩张。若原油补涨、船燃的品质溢价却没有恢复，做多低硫对空高硫会跑输直接持有原油。炼厂原料结构、脱硫成本、船舶洗涤塔和可用库存均会改变这一传导。

**油脂替代。** [美国农业部 12 月《油籽》表 11](https://apps.fas.usda.gov/psdonline/circulars/oilseeds.pdf#page=20)按 2025/26 到 2026/27 年度，印尼棕油产量从 4,700 降到 4,500 万吨，国内消费 2,282.5 增至 2,337.5 万吨，出口 2,503.1 降至 2,160 万吨。马来西亚出口多 51.5 万吨，只补约 15% 的印尼降幅，期末库存从 333.5 降至 252.5 万吨。关键反证是这两个出口预测相对 11 月均未再下调，全球期末库存预测只再降 8.7 万吨。按[印尼能源部 7 月 27 日解释](https://migas.esdm.go.id/post/Migas-Regulatory-Perspective-Meet-Up-2026-Perkuat-Pemahaman-Peran-Ditjen-Migas-dalam-Implementasi-Program-Mandatori-Biodiesel-B50)，取得配额者 2026 年下半年已负有 B50 掺混义务，实际达标率未核，元旦规格变化不等同于再一次提高掺混率。

[农业农村部 12 月 10 日供需表](https://scs.moa.gov.cn/jcyj/202612/t20261210_6490149.htm)预测中国豆油产量从 1,854 降至 1,717 万吨，进口 13 增至 20 万吨，简单相加仍少 130 万吨，豆油并非无限替代品。棕油进口口径不含硬脂，300 增至 350 万吨，与美国农业部中国栏 375.1 降至 370 万吨不能混用。若印尼内需挤出出口，马来卖方短期获得订单，价差升高后食品用户转用豆油，可能反过来抬升豆油价格，削弱配对收益。

[大连棕榈油减豆油](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)三、五、九月收差分别 990、1380、1427 元／吨。五月比三月多 390，其中棕油远月高 248，豆油远月低 142。若只抹平豆油这一折价，五月差就回到 1238。五月两腿成交 86.88 万、24.32 万手，远高于三月的 1.68 万、4.74 万手，适合比较。对[30 日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)五月收差 1254、结差 1227，31 日结差已到 1305。[20 次同合约结算变动](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/market_state_latest.json)累计扩 742，棕油贡献 456，豆油下跌贡献 286。[31 日棕油仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)反从 2900 增到 3840，豆油 23910 不动，短期可交割货没有给出棕油急缺的确认。

**矿石、精炼铜与终端。** 关税可能先让美国本地精炼厂受益，再压缩下游利润，若需求被挤掉，矿石议价也会受损。国内铜价上冲后，二月对一月折价仍在，检验点是第 4 章的到货和月差。铁矿石一月与二月结算只差 11 元／吨，五月收盘走平，主力减仓而合计增加。[建筑业新订单指数 41.9](https://www.stats.gov.cn/sj/zxfbhjd/202612/t20261231_1966220.html)限制把铜外溢成建筑需求普遍反弹。碳酸锂五月也见主增总减，[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)7910 增至 7995，待检验正极排产能否消化交割库存。两者暂不选方向。

**运力与欧线结算。** [上海航交所 12 月 28 日欧洲基本港指数](https://www.sse.net.cn/index/singleIndex?indexType=scfis)3196.04，周升 10.2%，[一月 EC2701、三月 EC2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)收 3770、2300，结 3771、2303 点。[上期能源交割规则](https://www.ine.cn/products/futures/index_f/ec_f/manual/202308/P020250812538017993692.pdf#page=39)取最后交易日及前两次发布均值，[发布日历](https://en.sse.net.cn/eninfo/Bulletin/202612/t20261208_1481071.shtml)对应 1 月 11、18、25 日和 3 月 15、22、29 日。尚无观测锁定。若各自第一期都是 3196.04，余两期平均须为 4056.98、1851.98 才打平收盘，未扣交易成本。[马士基 11 月 16 日公布的苏伊士航线计划](https://www.maersk.com/news/articles/2026/11/16/structural-changes-ae1-ae2-ae3-gemini-trans-suez)能缩短周转，红海安全恶化又能抵消这部分新增运力。三月已反映运力释放，不能只凭计划做空，先核首批船实际路线。

**上期跟踪。** [12 月 31 日 07:44 原文](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/91f4ceff9096d189434c4de493efc60953f2bb12/reports/2026/12/31/20261231T131012+0800_23541d35c7fbaedfb5fda7fe384c6804/commodities.md)。[玉米 C2703 与甲醇 MA703 日线](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)及[归属 31 日的夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/night_session/latest.json)显示，旧 K1 玉米全日低 2113，高于 2108，14:30 观察到期未到价。旧 M1 甲醇夜高 3093 低于 3109，日收 3218、高 3220，日盘已回到目标以上，15:00 观察结束。两项均未授权首笔，不能记成交。甲醇涨价伴总减仓，仍缺同周实际卸货确认。 旧 N1 按原二月镍 NI2702 与不锈钢 SS2702，钢减 0.08 倍镍从夜末 13645−0.08×110010＝4844.2 降至日收 13675−0.08×112710＝4658.2 元／吨。[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)分别从 76543 降至 75580、41454 降至 41217。价格走对不能证明两腿同步成交。仍只观察 1 月 4—5 日多批放行与镍铁到港报价，5 日 14:55 原期限结束。

## 6. 统一机会榜

现=参考价，条=条件价，分数不代表胜率

| 方向 | 总分 | 逻辑25 | 赔率25 | 催化20 | 价与波15 | 技术15 | 预期持有 | 阶段 | 工具 | 亏损封顶 |
|---|---|---|---|---|---|---|---|---|---|---|
| X1 上海原油补涨 | 现65/条70 | 17/17 | 12/17 | 16/16 | 9/11 | 11/9 | 1至3日 | 待触发 | SC2702 多1 | 否 |
| P1 棕豆油差扩大 | 现55/条59 | 16/15 | 10/17 | 10/9 | 7/10 | 12/8 | 5日 | 受限 | P2705 多1；Y2705 空1 | 否 |

- X1｜SC2702=573.3元/桶×1000@2026-12-31 15:00日盘收盘｜商品1层/低｜条件价=568元/桶｜【X1｜触发1月4日09:00至09:05首个双边报价卖一566.9至568且同秒三月布油买一至少90美元且霍尔木兹仍为SEVERE，条款已核、往返不超600元；撤销任一不符、不同步、首报未成或到时】
- P1｜P2705=9596元/吨×10@2026-12-31 15:00日盘收盘；Y2705=8216元/吨×10@2026-12-31 15:00日盘收盘｜商品2层/中｜条件价=1305元/吨｜【P1｜触发仅观察1月4日09:00至10:00五月棕油卖一减豆油买一首次同秒报1305；撤销不开仓，先至1227或以下、缺同步、首次记录后或到时】

【X1】仅把海运风险这项国际证据计一层。外盘涨价和日内回补可能同源，月差、仓单与美国累库没有独立确认。袭击仍在发生，故催化强，护航和国内盘中已交易的幅度压低逻辑与赔率。让价后改善的是净利和剩余空间，逆着强收盘回落会削弱技术分。

【P1】有年度可出口量收缩和五月同约价仓分化两层，价格和持仓合为一层。国际配额与年度预测不重复加分。豆油远期折价、棕油仓单增加和已有的大幅扩差压制估值，年度预测对五天的催化偏慢。若回到结差 1305，赔率上升，但替代已经起作用的风险也更大，技术与逻辑下调。若出口实际再缩且同期棕油仓单转降、价差仍未重扩，而海峡风险缓和，再优先核这组，现有观察不自动转成订单。

## 7. 最多三张完整研究／交易卡

### 【X1】等节后第一次报价，放弃高开追涨

[SC2702，12 月 31 日 15:00 收 573.3](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)。[最后交易日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/contract_meta.json)分别为 SC2701 的 12 月 31 日和 SC2702 的 1 月 29 日。一月合约当日仅成交 6 手，二月 109,298 手、三月 29,799 手。二月便于表达近期运费冲击，以三月替代会增加对风险持续时间的要求。条款见[同日元数据](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/contract_meta.json)、[乘数与最小变动](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_terms.json)及[交易所手册](https://tsite.shfe.com.cn/upload/20240410/1712738473147.pdf#page=75)，1 手 1,000 桶，0.1 元一跳即 100 元。

| 一手多仓 | 判断和执行边界，均为北京时间 |
|---|---|
| 开仓 | 按【X1】。1 月 4 日 08:55 先核最新有效 JMIC 海峡评级与经纪条款，至报价前更新。09:00 起至 09:05 前，限首个有一手深度的双边报价，INE 卖一 566.9—568，ICE 三月布油同秒买一 ≥90 美元，评级仍为 SEVERE，往返预算不超 600 元。按该卖一限价只试一手，不预挂。 |
| 入场前撤销 | 条款、时间戳、评级或深度缺一即撤，首报超界、未成交或到时即取消，不等第二次回落。 |
| 入场后 | 按可平买一，先到 586.3 止盈，先到 559.1 或以下认错。布油买一跌破 88 或海峡评级下调，首个能成交的窗口离场。最晚 1 月 6 日 14:55 平，不展期、不加仓。 |
| 观察 | 仓单和二三月差只帮助解释涨价，不能否决首笔。 |

566.9 是前结，[20 次同月结算变动](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/market_state_latest.json)样本标准差 13.75 元。要求约四成个日波幅的让价，573.3 减 5.5 后按整元近似取 568。低于前结，国内弱势可能另有交割或需求原因。559.1 是本次结算重心，若回到这里说明收盘溢价已消失。固定布油 90 且等级不变，国内 567.5 仍可参与，若直接跳至 580，最强路径反而无法进场。首报窗口仅宽 1.1 元，相对日波动很窄，踏空比精确买到更应防备。

[5 月 15 日费率](https://www.shfe.cn/publicnotice/notice/202605/t20260515_831715.html)和[6 月 23 日平今调整](https://www.shfe.cn/publicnotice/notice/202606/t20260623_832255.html)按每边 20 元、平今豁免作参考，仍留 40 元，另留每边两跳共 400 元、资金和执行余量 160 元。按[6 月风控通知](https://www.shfe.com.cn/publicnotice/notice/202606/t20260623_832249.html)的一般保证金 16%、限幅 14% 测压，[10 月另调](https://www.shfe.com.cn/publicnotice/notice/202610/t20261030_833906.html)指向 SC2612 与 SC2701。按 559.1 结算占用约 89,456 元，复市实际标准须重新核对。以下为按先到条件退出或未触发才持到期末的互斥情景，每手人民币，净盈亏比取目标对止损。

| 入价 | 586.3 | 到时 579.5 | 到时 573.3 | 559.1 | 跳至日低 546.3 | 净比／二态保本率 |
|---|---:|---:|---:|---:|---:|---:|
| 573.3 参考 | +12,400 | +5,600 | −600 | −14,800 | −27,600 | 0.84／54.41% |
| 568 上沿 | +17,700 | +10,900 | +4,700 | −9,500 | −22,300 | 1.86／34.93% |
| 566.9 下沿 | +18,800 | +12,000 | +5,800 | −8,400 | −21,200 | 2.24／30.88% |

原价退出均损失 600，回本须涨 0.6 元。只看 579.5 中间情形，568 的净比降至 1.15，若只给 WTI 后段所示的 574.2，净赚仅 5,600 元，仍会输给一次止损。更贴近海湾海运的布油才是这笔首单值得保留的理由。当地风险不变而人民币升值 1%，机械映射 579.5 再少约 5.8 元，足以让中间情景丧失吸引力。它说明模型的脆弱性，不另设汇率条件。

若从 559.1 机械连跌一板、两板至约 480.83、413.51，568 入场净损约 8.78 万和 15.51 万元，573.3 对照约 9.31 万和 16.04 万。连续停板可能扩板、追加保证金、无法退出，计划损失不能封顶。空仓相应均为零。

### 【P1】多五月棕榈油、空五月豆油各一手，只比较不交易

[大连 P2705 与 Y2705](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)12 月 31 日 15:00 收 9596 和 8216 元／吨，手数一比一，[各 10 吨](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_terms.json)，[大商所规则转发](https://www.sdicfutures.com.cn/annc/business/20318.html)自 4 月 10 日各一元一跳，每腿一跳 10 元。[最后交易日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/contract_meta.json)均为 2027 年 5 月 19 日。两腿总名义 178,120 元。若按各 12% 且无抵扣仅作压力假设，占用约 21,374 元。单边棕油暴露于两种油共同下跌，配对隔离等额每吨冲击，却没有消除美元、豆粕联产和原油敏感度差异。

[五月同月历史](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/market_state_latest.json)20 次价差结算变动样本标准差 66.8，按五日平方根约 149 元。取 1380 上行约 150 至 1530 为强情形，回到前结差 1227 视作失效，1 月 8 日 14:55 截止。往返四个单边各一跳共 40 元，另预算费和资金 40 元，合计 80 元。收支平衡须扩 8 元／吨，两个起点各为 1388 和 1313。按价差变化乘十减成本，实际平仓要用棕油买一减豆油卖一。

| 价差起点 | 1530 | 到时 1380 | 1227 | 跳至三月差 990 | 净比／二态保本率 |
|---|---:|---:|---:|---:|---:|
| 1380 | +1420 | −80 | −1610 | −3980 | 0.88／53.14% |
| 1305 | +2170 | +670 | −860 | −3230 | 2.52／28.38% |

【P1】只记 1 月 4 日 09:00—10:00 第一组同秒价差 1305，先到 1227 或更低、缺同步、首记或到时结束，不开仓。固定豆油买一 8216，棕油卖一须 9521。若豆油涨 75、棕油不变，也会到价，后者却可能表明替代需求正在反转。若价差止于九月差 1427，1305 对照只赚 1,140 元。成本翻倍再少 80。若棕油跌、豆油涨各 5%，原价组合约亏 8,986 元，单腿封板会大幅放大风险。需要看到出口供应收紧落实为国内替代，届时要用新的两腿和时间重估，不能把 1305 留作可成交价格。

把两项都放到 1 月 6 日，按相同 1,000 元计划损失标准化，原油 568 走到 579.5 可得约 1,147 元，油脂 1305 回到 1380 得约 779 元（仍扣全程费用），空仓零。这是尺度比较，不能买分数手。

若要匹配油脂的 670/860，原油按 568、566.9 入场分别需要 576.00、574.04 的理论退出价，按每跳 0.1 向上取为 576.1 和 574.1，均非触发价。基准下调约 0.60% 就能颠倒上沿排序。若人民币升值 1% 且完全传导，中间情景降至 573.705，上下沿每千元风险仅回报约 537、739 元，打平油脂的入价上限约 566.71，低于整个观察带。届时油脂在账面占优，但仍属受限，不能转单。此处固定油脂退出价、只改变原油折算，是单因素压力。按[纽约尾盘美元兑离岸人民币 6.6691、人民币当日跌 74 点](https://wap.cj.sina.cn/7x24/5314203)看，升值 1%并非当下已发生的事实，仍按汇率持平保留低确信的一手方案。

油价下跌可能同时打击生物燃料价值，不叠加。未来 24 小时境内没有可错过的实际成交。若下一窗口从 573.3 一步到 580，事后看似少赚 6,100 元，但复市首报已不在区间，不可能按节前收盘补买。若到价因外盘降到 88，取消可避免逻辑失效后的风险。

## 8. 商品期权专项

**首选有让价的期货，放弃用高隐波替自己买保险。** [样本质量](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/options/quality_latest.json)中 IV、Delta、Gamma 依次有效 374/456、443/456、443/456，有成交子集均为 374/374，成交量未知 0，另 82 份无成交。[局部曲面](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/options/surface_latest.json)有 62 个平值可用，18 组偏斜就绪，不能视作全链期限、仓位或执行就绪。动力煤 ZC702 期权标的与所列期货主力 ZC701 不同，且和沥青 BU2703 一样未形成合格平值。例见[五月棕油](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_DCE_P/part-001.json)与[豆油](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_DCE_Y/part-001.json)，同于 4 月 19 日到期，9500 和 8200 平值各 20.29%、13.99%，棕油 10200 购 Delta 0.3163 超界，豆油 8700 购、7800 沽为 0.2407、−0.243，认购减认沽 14.50%−14.85%＝−0.35 个百分点。仅一到期，不能估出价差组合的相关性。

[SC2702 期权 10 个样本均有成交](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_INE_SC/part-001.json)，1 月 13 日到期，按 559.1 结算附近 560 购沽 IV 44.78%/45.40%，平均 45.09%，高于[20 日同月结算实现波动](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/market_state_latest.json)38.35% 约 6.74 个百分点，后者以 252 日年化。按 573.3 收盘，560 已偏离平值。620 购 0.1985、530 沽 −0.1704，两翼距目标都超过 0.05，不报标准风险逆转。未获第二个可比期限。

**看对涨幅也可能赔掉权利金。** 固定 [SC2702C590](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_INE_SC/part-001.json)，14:59:35 买卖 11.1/12.5 各一手，收 11.75、结 9.15、IV 44.92%、Delta 0.3779，成交 533、持仓 354 手。[美式条款](https://www.ine.cn/products/option/energyandchemical/sc_o/attach/202106/P020240923693283211078.pdf#page=9)下，以零利率欧式 Black–76 做持有至 1 月 6 日的近似，剩 7/365 年，按历史卖一加假设费用及退出摩擦 0.30 元／桶，净成本 12,800 元。下表全价重估，未假定当前成交，单位元／手。

| 1 月 6 日期货价 | IV 35% | 44.92% | 55% |
|---|---:|---:|---:|
| 559.1 | −10927 | −8975 | −6618 |
| 573.3 | −7987 | −5207 | −2240 |
| 579.5 | −5977 | −2940 | +205 |
| 586.3 | −3183 | +18 | +3278 |

到 586.3 但波动降至 35% 时，期权总价须低于约 9.62 元／桶才有正收益。同一标的 560 购在 14:59:51 报 25.3/27.4，不与异步 590 腿拼价。到期另算，净值为 1000×最大值（期价减 590，零）减 12,800，602.8 回本。行权形成期货后另有保证金和交割风险。报价变化一元就改变 1,000 元，且时间消耗已跨元旦。高波动溢价也不值得裸卖，绕行港若同时受损，上跳损失可远超所得。

## 9. 下一合法交易窗口风险地图

[上期能源](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834540.html)、[上期所](https://www.shfe.com.cn/publicnotice/notice/202612/t20261228_834672.html)及[大商所安排转发](https://finance.eastmoney.com/a/202612183959071097.html)均指向 12 月 31 日晚无夜盘、1 月 1—3 日休市、4 日恢复，上期能源 [08:55—09:00 集合竞价](https://www.ine.com.cn/publicnotice/notice/202612/t20261228_834673.html)，当晚恢复夜盘。[ICE 节日通知](https://www.ice.com/publicdocs/circulars/26186.pdf#page=1)及[布油合约时间](https://www.ice.com/products/219/Brent-Crude-Oil-Futures)指向伦敦周日 23:00，即北京 4 日 07:00 起按正常周一时段交易，早于国内。用海外复市后的报价验证【X1】，不可拿 90.33 结算当成当时买一。油脂仅按【P1】记同秒价差，不凭两腿日高低推算成交。

## 10. 未来24小时／7天事件

- 1 月 1 日至 2 日 08:03，查是否有可验证的延布实际停运或护航恢复。单有袭击声称不提高缺口估计。今日 13:01 美国精炼铜税进入执行期，已知税率难再构成新增意外，重点看例外和改港。
- 4 日复市核油价和交割条款。15:05 [欧线指数采样规则](https://www.sse.net.cn/cninfo/notice/index/202606/P020260618663282893229.pdf#page=5)对应 12 月 28 日至 1 月 3 日离港。若仍近 3196，近月升水对后续提价更敏感。4—5 日复核镍铁通关，不能把旧货放行等同新供给。
- 6 日 14:55 原油退出，按[EIA 标准日程](https://www.eia.gov/petroleum/supply/weekly/schedule.php)当日美东 10:30 即北京时间 23:30 的周报在后。库存下降若仅伴随炼厂增投，解释弱于出口上升且库存下降。没有为周报延持的理由。
- 7 日前后看马来西亚出口装船与新单报价，若能补上印尼缺口，棕豆油强弱差应下调。未核到固定发布时间，不预设天气损失或采购量。

## 11. 最终行动四行

A. 继续空仓，接受错过【X1】上海原油复市跳涨，现价传导空间抵不过认错代价。  

B. 仅【X1】第 7 章全部首笔条件成立时限价试多一手，不加仓。  

C. 1 月 4 日收盘看二三月差和仓单，分辨现货压力与回补。  

D. 回避【P1】分腿扩差及裸卖原油波动，替代效应和跳空都可能放大损失。

