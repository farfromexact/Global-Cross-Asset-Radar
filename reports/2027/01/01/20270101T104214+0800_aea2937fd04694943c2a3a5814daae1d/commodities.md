# 商品 Radar｜上海原油还能补多少，铜月差又有多少可以兑现

北京时间信息截点 2027-01-01 10:06　·　研究 v31，收件规则 v29　·　[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_manifest.json) `2f27ad5cac2c47671ef8c2c832ec4f542ad89234`。国内交易日 2026-12-31，外部资料按当地发布日期，1 日 10:06 起回查，仅取截点已公开内容。

## 1. 一句话结论

**继续空仓。** 未来 24 小时休市，最可能错过上海二月原油 SC2702 多头的节后跳涨。海运有风险，二三月升水却收窄，开到 580 元半补只剩 300 元净利。

【E2｜触发1月4日09:00–09:05首个同秒足量双边报价，SC开盘及卖一均在566.9至570.1且三月布油买一≥90.33美元，限一手；撤销开盘越界、官方确认恢复正常通航、首报缺失或失配、未成或到时】

## 2. 数据质量与覆盖数表

**足够识别口径翻转，不能用 1 月 1 日的刷新时间充当新成交。**

| 数据 | 源日与覆盖 | 能据此判断什么 |
|---|---|---|
| [全品种](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_screen.json)与[日终](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json) | 12 月 31 日 16:09:58，76 品种、795 份合约，794 有效收结及持仓，完整字段 694 | WH701 缺行情，JR 本批无有效目录。同合约接[30 日快照](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)，不拼主连 |
| [夜段](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/night_session/latest.json) | 31 日 07:13:34，528/795 有记录，主力 55/76，末值 42 个 23 点、10 个 01 点、3 个 02:30 | 30 日晚起算，取最后完成且有成交的五分钟线。末仓不足，不拆夜段增减仓 |
| [结算质量](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/wind_daily/field_quality.json)、[期权](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/options/quality_latest.json) | 20 日 80 组，未解错配 0，待核 9 组。31 日期货 794、期权 435 个结算待下一日昨结核实 | 期权 21 个原始零结算不采用，30 日期货可比 794 均吻合 |
| [期权原件](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/options/latest.json) | 31 日 16:11，64 品种 456 张，IV、Delta、Gamma 各 374/456、443/456、443/456。63 品种有成交，各字段均 374/374，成交未知 0 | 日内曾有双边 423、单边 22、无展示 1、无 tick 10。只支持局部选腿 |
| [仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)与[日度背景](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json) | 31 日源值，仓单 75 个品种、缺集运。1 日 07:01:08 重组 | Wind 品种原生单位，不跨品种加总。单独列美国周报、海外结算和国内报价，均无同步成交假设 |

## 3. 商品仪表盘

**金属与油化工一同重估，烧碱逆行。** [全部 76 条](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/report_input_latest.json)中，能化含航运 26，黑色建材 10，有色贵金属 14，新能源 3，农畜油脂 14，软商品及特色 9。12 月 31 日对 30 日，[五日结算对 24 日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/market_state_latest.json)，表中先列收盘变化，再列结算变化。除原油元/桶、黄金元/克、集运点数外为元/吨，仓变为手。括号内 23:00 在 30 日，其余在 31 日。

| 主力 | 前收→夜末→收 | 前结→结 | 收1日/结1日/结5日 % | 主力/全月合计仓变 |
|---|---:|---:|---:|---:|
| 原油 [SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L79) | 555.8→549(02:30)→573.3 | 566.9→559.1 | +3.15/-1.38/-2.37 | -3594/-3222 |
| 液化石油气 [PG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L65) | 5663→5714(23:00)→6128 | 5705→5896 | +8.21/+3.35/+1.15 | 6042/8565 |
| PTA [TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L45) | 5862→5846(23:00)→6248 | 5894→6032 | +6.58/+2.34/+1.79 | 106051/72668 |
| 对二甲苯 [PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L36) | 8050→8038(23:00)→8566 | 8108→8298 | +6.41/+2.34/+1.57 | 16313/23242 |
| 烧碱 [SH703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L42) | 1460→1449(23:00)→1436 | 1449→1446 | -1.64/-0.21/-4.87 | 7465/3738 |
| 铜 [CU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L87) | 91680→91850(01:00)→98950 | 91470→96380 | +7.93/+5.37/+5.52 | 10333/-4753 |
| 黄金 [AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L84) | 767.62→758.68(02:30)→769.8 | 768.34→762.28 | +0.28/-0.79/-2.33 | -7734/-7715 |
| 顺丁橡胶 [BR2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L85) | 17450→17080(23:00)→17595 | 17490→17205 | +0.83/-1.63/+5.26 | 4127/-20919 |
| 胶版印刷纸 [OP2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L91) | 3664→3636(23:00)→3702 | 3656→3654 | +1.04/-0.05/+0.66 | 2956/-3765 |
| 不锈钢 [SS2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L97) | 13495→13655(01:00)→13685 | 13460→13640 | +1.41/+1.34/-0.22 | -3200/-21162 |
| 螺纹钢 [RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L93) | 2944→2934(23:00)→2946 | 2940→2940 | +0.07/+0.00/-1.18 | -28335/-61311 |
| 碳酸锂 [LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L70) | 85580→—→86200 | 85660→86020 | +0.72/+0.42/-3.52 | 2319/-2573 |
| 玉米 [C2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L52) | 2128→2118(23:00)→2125 | 2130→2120 | -0.14/-0.47/-0.33 | 43058/55830 |
| 棕榈油 [P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L64) | 9397→9437(23:00)→9596 | 9407→9488 | +2.12/+0.86/+1.45 | 11818/13331 |
| 集运欧线 [EC2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L76) | 2267.5→—→2300 | 2248→2303 | +1.43/+2.45/-10.44 | -205/-1012 |

收涨 56、跌 13、平 6，结涨 43、跌 26、平 6。有色贵金属 14/14、能化含集运 22/26 收涨。收结日变反号 16/75（双非零 16/67，14 个收涨结跌），至少一零 8、缺 1。持仓主力与各月总变动反号 11/75（双非零 11/71，7 个主增总减），至少一零 4、缺 1。PM、RI、ZC、WR 四个收结双零主力均无成交。

[换月三项](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_screen.json#L98-L110)按[原主力](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)再核，BR2702 收 17765→17950、结 17800→17545、仓减 21553；OP2702 收 3700→3704、结 3696→3684、仓减 6691；SS2702 收 13455→13675、结 13440→13625、仓减 20841。前两项换成新主力，单月增仓就不能代表全曲线。锂也出现同类分歧，待总仓回升再谈延续。集运 [一月和三月](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L76)收 3770/2300、结 3771/2303，二月未在本批挂牌，不能拿 1470 当连续月价差。玉米仓单虽降，价格两口径均弱，先等收储和港口到货。

## 4. 当前供需与合约定价的分歧

**原油最有可能先动，但能争取的仅是跨时区余量。** [上海原油二月 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json#L8545) 12 月 31 日 15:00 收 573.3 元/桶，较前收涨 3.15%，对照[前结 566.9、当结 559.1](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L79)则跌 1.38%。[夜盘末笔所在五分钟线](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/night_session/latest.json#L33329)为 31 日 02:30，549 元。此前一晚跌 6.8，白天涨 24.3。不能再把整个海外涨幅叠上去。

[东方财富 31 日 15:04](https://qhweb.eastmoney.com/news/202612313969147141.html)报布油突破 88 美元、涨 4.36%，倒推基数约 84.32。[新华社 1 日 05:00](https://www.xinhuanet.com/20270101/854a5ec0699f48778a7efc80550ef536/c.html)给出三月布伦特结算 90.33，涨 6.01 或 7.13%，二月 WTI 80.87，涨 4.51 或 5.91%（均美元/桶，[交叉核对](https://edgeconsultancykw.com/oil-update-31-december-2026/)）。前者基数吻合，但快讯未注月份且晚四分钟。**取 88 作近似分界，剩下只涨了 2.65%。** 在汇率、品质价差比例及运费不变时，573.3×90.33/88≈588.5。换成 89，映射仅 581.9。若再少传一半，约 577.6。不同月份、油种和时钟之间没有可锁的无风险差价。

[12 月 31 日 JMIC 127 第 6 页](https://www.ukmto.org/-/media/ukmto/products/update-127-jmic-advisory-31-dec.pdf?rev=b0f6f546dbb547918393696e5a1ca8dc#page=6)仍把霍尔木兹列为严重风险，级别并未继续上调。[同份第 3 页](https://www.ukmto.org/-/media/ukmto/products/update-127-jmic-advisory-31-dec.pdf?rev=b0f6f546dbb547918393696e5a1ca8dc#page=3)显示美方协助通行日均由 24–26 日约 35 艘升到 27–30 日约 39 艘。同期标普跟踪的开启 AIS、逾千载重吨等限定条件下非协助载货船未见通行。口径不重合，不能外推零通行。[当日路透](https://www.reuters.com/business/energy/oil-prices-rise-more-than-2-after-fresh-houthi-strikes-riyadh-2026-12-31/)报道的是潜在升级，无法量出新增断供桶数。[EIA 30 日周报](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_NUS_W.htm)截至 25 日美国商业原油从 4.23309 亿增至 4.28269 亿桶。[炼厂数据](https://www.ogj.com/general-interest/economics-markets/news/55427669/eia-us-refinery-rates-fall-225000-b-d)利用率 97.3%，投料约 1730 万桶/日、周减 22.5 万，汽油库存约减 50 万桶，馏分油增 440 万桶。高开工与产品分化并存，未见同钟裂解价差支持利润普涨。若船舶恢复常态，运输溢价会比补库消失得快。

[31 日仓单分片](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)的品种级前值、现值、变化分别为原油 3181000→3181000（0），铜 5965→5689（−276），烧碱 52→382（+330），PTA 1117→1117（0）。均为 Wind 的 st_stock，非逐月交割量，未统一取得交易所原表。[原油二三月](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json#L8545-L8603)收差 8.9→8，结差 9.3→6.7。当前更像重估运输而非抢近月。[二月前二十榜](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_details/part-004.json)多空均空，不能作零持仓依据。

**烧碱弱，但折价足以吸收又一次降价。** [三月烧碱 SH703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json#L19745)收 1436 元/折百吨，较五月低 28，前一天低 17，结算差却由 −24 缩至 −19。[山东主要氧化铝厂 12 月 29 日采购](https://www.100ppi.com/news/detail-20261229-6709647.html)32% 液碱降 25 到 525 元/湿吨，[山东信发 31 日 16:35 报价](https://www.100ppi.com/news/detail-20261231-6728454.html)较 29 日降 20 到 530。供需两端都在让价，但按[交割浓度规定](https://www.czce.com.cn/cn/uploadfile/2024/11/05/20241105170901759.pdf#page=1)简化折百，530/0.32＝1656.25。1436 和 1449 仅折 459.52 和 463.68，后者仍要较厂家报价跌 12.51% 才持平。地域、账期、净运费和非成交报价令它不能直接套利。

[郑商所业务规则](https://www.czce.com.cn/cn/uploadfile/2024/11/05/20241105170901759.pdf#page=1)明确一月第 15 个交易日对应的仓单注销要求。新增 330 不代表能交到三月。夜段跌 11，白天又跌 13，[三月前二十榜](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_details/part-004.json)当日空榜合计变动 +9665、多榜 +1323。同月成交却从 29 日的 415165 降至 308872，结算由 1459、1449 到 1446，跌速放慢。榜内空头有回补压力的可能，不能据榜差推市场净卖出。

**铜要等可交割货验证，不能直接空全球铜。** [白宫 12 月 30 日公告](https://www.whitehouse.gov/presidential-actions/2026/12/further-strengthening-actions-taken-to-adjust-imports-of-copper-into-the-united-states/)与[适用范围](https://www.whitehouse.gov/wp-content/uploads/2026/12/2026Copper232.prc_.ANNEX_.pdf)给出特定精炼铜进口税，2027 年 15%、2028 年 30%。[路透 31 日 11:20 GMT 附近](https://www.brecorder.com/news/amp/40456191)美铜约 5.98 美元/磅，即 13184 美元/吨，比伦铜三月 12124 高 8.74%。若伦铜不变，光补 15% 就需 6.324 美元/磅，缺约 759 美元/吨，尚未扣运保。月份、产地豁免、可交割品牌和报价时刻未配平，只能说美国产地价值上升，不足以认定全球货源都会改运美国。

[沪铜二月](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json#L3029)收 98950，三月 96580，元/吨。[31 日两月上限](https://hq.9qihuo.com/shouxufei/heyue/cu)分别为 99700、96580。三月被较窄涨停板挡住，假设同样允许约 9%，昨结 90270 可到约 98390，二月价格不变时月差只余约 560。这是可被制度解释的空间上界，开板后买盘未必跟上。反面是[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)从 5965 降到 5689，而 [SMM 31 日 17:29 库存稿](https://news.metal.com/newscontent/WMMWS2T7R7VVYC5OSXYKGY6KOSF7YZXKUKFPNAI-east-china-inventory-buildup-south-china-destocking-national-inventory-turns-to-buildup-smm-weekly-data)描述社会库存上升（标题和正文环比周期冲突，仅采方向）。总货源增、可递交货源减可以同时发生。

[一至三月](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L87)一二月收差 3520→夜末 3730→2490，二三月 1140→1250→2370。对应结差 3660→2450、1200→2980。二月夜段仅涨 170，日间涨 7100。一月仓减 15521、三月减 4357，二月加 10333。[二月多、空各前 20](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_details/part-001.json)分别增 7374、7731。两侧都增，且全月合计减，无法确认资金单边涌入。

## 5. 产业链图

**油运 → 炼厂 → 液化气，近月比远月更敏感。** [PG 二三月](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)收差从 221 到 320，结差 225 到 254，二月夜涨 51、日涨 414，仓单 7666 持平。进口运费和冬季备货均能造成近端溢价。若航路恢复但 PG 月差仍强，优先查到港和库容，不能简单空掉全部溢价。原油和三月燃油也不能按同量对冲，低硫减高硫收差 772→710，结差 764→705，运费上升没有令所有成品相对变贵。

**石脑油 → PX → PTA → 聚酯，利润改善小于价格涨幅。** [31 日行业报道](https://webnewslt1.pobo.net.cn/Data/NENG/6860545.HTML)提及 225 万和 220 万吨/年装置检修，开工 68.29%，下游进入淡季。三月 PTA 夜跌 16、日涨 402，PX 夜跌 12、日涨 528。用三手 TA703 多、两手 PX703 空各 5 吨作整数压力测试（2/3 为假设配比），[同月收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json#L36-L45)毛增 5790−5160＝630 元，原料解释约 89.1%。结算口径仅增 170 元。加工成本、汇率、库存计价、油价传递及聚酯议价都可能吃掉余量，不能直接上推企业盈利。

**电解盐 → 液碱 → 氧化铝，弱势取决于下游能再压多少。** 以最近一次再降 20，510 湿吨价仍折 1593.75 元/折百吨，显著高于三月。[广西一月采购](https://www.100ppi.com/news/detail-20261231-6728452.html)也出现折百下调，但运输半径限制跨区替代。联产品氯的价格和检修能改变生产意愿，若开工受压且仓单快速回落，低价远月反会先反弹。

**矿山 → 精铜 → 区域库存，税差首先重排交货目的地。** 美国境内生产商可能获得溢价，非美供应转向亚洲则压低远月；若亚洲可交割牌号继续流失，近月挤仓可更持久。31 日[国际铜二月](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)82400→82690→89040，与沪铜同向，税区不同，不做简单内外盘套汇。缺分企业合同、套保和净运保，暂不以公司代替期货。

## 6. 统一机会榜

现=参考价，条=条件价，分数不代表胜率

| 方向 | 总分 | 逻辑25 | 赔率25 | 催化20 | 价与波15 | 技术15 | 预期持有 | 阶段 | 工具 | 亏损封顶 |
|---|---|---|---|---|---|---|---|---|---|---|
| E2 原油补涨 | 现67/条73 | 18/18 | 14/19 | 17/17 | 10/11 | 8/8 | 至1月6日 | 待触发 | SC2702 多1 | 否 |
| D3 烧碱走弱 | 现63/条67 | 17/16 | 13/18 | 13/12 | 8/10 | 12/11 | 至1月6日 | 受限 | SH703 空1 | 否 |
| H2 沪铜月差收窄 | 现61/条71 | 17/19 | 12/18 | 14/14 | 10/11 | 8/9 | 至1月6日 | 受限 | CU2702 空1；CU2703 多1 | 否 |
| J2 PTA近强 | 现58 | 16 | 11 | 15 | 9 | 7 | 至1月6日 | 放弃 | TA702 多1；TA703 空1 | 否 |

- E2｜SC2702=573.3元/桶×1000@2026-12-31 15:00收盘｜商品2层/中｜条件价=570.1元/桶｜【E2｜触发1月4日09:00–09:05首个同秒足量双边报价，SC开盘及卖一均在566.9至570.1且三月布油买一≥90.33美元，限一手；撤销开盘越界、官方确认恢复正常通航、首报缺失或失配、未成或到时】
- D3｜SH703=1436元/吨×30@2026-12-31 15:00收盘｜商品2层/中｜条件价=1449元/吨｜【D3｜触发仅观察1月4日09:00–10:00买一首达1449；撤销先见1410或1460、仓单退回52及以下、同厂提价或到时】
- H2｜CU2702=98950元/吨×5@2026-12-31 15:00收盘；CU2703=96580元/吨×5@2026-12-31 15:00收盘｜商品2层/中｜条件价=2980元/吨｜【H2｜触发仅观察1月5日09:00–14:30，已公布4日仓单≥5965且二三月同秒可卖差首达2980、双腿开板；撤销4日开市起先触1680或3520、一二月差高于2490、缺同步或到时】
- J2｜TA702=6334元/吨×5@2026-12-31 15:00收盘；TA703=6248元/吨×5@2026-12-31 15:00收盘｜商品2层/中｜现价｜【J2｜触发仅复核1月4日开板后同秒可买差86；撤销任一腿封板、检修撤回或当日收盘】

- E2 的两层为国内日段修复、海外运输风险。海外价格与航道同源冲击只计一次。扣分在国内升水收窄和开盘跳价，条件档主要改善赔率。
- D3 的两层为同月价仓及独立采购降价。仓单因注销不加分，跌速减慢，反抽到条件价仍要防补库，逻辑与催化各降一分。
- H2 的两层为远端封板造成非对称定价、社会库存增加。若仓单恢复才改善逻辑，确认也少一天。内外税差不加分。
- J2 有二月相对三月的收盘升水及独立检修支持，价格和限幅效应不重复计。[二月、三月均收在各自上限](https://hq.9qihuo.com/shouxufei/heyue/TA)，收差 86 连续两日不动，结差 80 降至 54。按[每手 5 吨](https://fee.suiqierdong.com/czce/ta/)，以 86 加当日收结差约 32、取整至 120 作有利情景，回 54 认错，至 6 日 14:50，四次各一跳 40 加费资 20。净 +110/原地−60/−220 元，保本 98，盈亏比 0.50，门槛 66.67%。[31 日结算提示](https://www.zjncf.com.cn/customer/info/6510.html)只确认二月为首次单边市，三月收在上限不证明封单。[按公司 17%/13%](https://www.bocifco.com.cn/info.aspx?cid=3&id=124)二月、三月结算 6086、6032 合计占用约 9094 元，二月跌 9%、三月涨 6% 同幅模拟一、两板亏 4768、9179 元。近月可能买不到、未来检修期限未定，放弃，不另设条件分。

## 7. 最多三张完整研究／交易卡

**【E2】二月原油多一手，最多持有至 1 月 6 日 14:50。** 取二月因[一月合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/contract_meta.json#L10821-L10881)已到期且末日仅 6 手。二月 [31 日成交 109298 手、持仓 25259 手](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json#L8545)，最后交易日 1 月 29 日。假设同周内只补一半到 580.9 比完全补齐更可信，依据是运费冲击仍在，但国内二三月差和美国库存均不配合。若持续绕航且二三月差也扩大，才上调完全传导的权重。

首笔只用第 1 章的【E2】。以交易所开盘成交、连续交易首组带秒戳买卖盘及海事官方通报判定，缺任一腿不补等，不参加集合竞价。先查合约条款、官方通航信息，若已恢复正常则撤。只按首次合格卖一作限价，未即成撤，不能先挂低价承接跳空。区间下沿取 30 日结算，跌破意味着国内折价异常，上沿取该价与 31 日收盘中点。若开 569、卖 570、布油买 90.33 可参与，若直接开 580 放过。持有后遇正常通航官宣、成交 ≤559.1（失守 31 日结算）或 ≥588.5 即按最早一项退出，余仓到时平，不加仓、不展期。下表假设恰能平在情景价。

| 买价，元/桶 | 净保本 | 全补588.5 | 半补580.9 | 回573.3 | 止损559.1 | 跳至549 | 净赚/净亏 · 两状态保本胜率 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 573.3 参考 | 573.9 | +14600 | +7000 | −600 | −14800 | −24900 | 0.99 · 50.34% |
| 570.1 条件上沿 | 570.7 | +17800 | +10200 | +2600 | −11600 | −21700 | 1.53 · 39.46% |

净元/手＝价差×[1000 桶](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_terms.json)减 600，双边各两跳共 400、[隔夜往返费用](https://fee.suiqierdong.com/ine/sc/)按 40、资金及误差预留 160。平价出一律损失费用。按[能源中心 6 月 23 日通知](https://www.shfe.com.cn/publicnotice/notice/202606/t20260623_832249.html)及[10 月后续调整范围](https://www.shfe.com.cn/publicnotice/notice/202610/t20261030_833906.html)，压力取普通保证金 16%、板幅 14%，结算占用 89456 元。[中银国际期货 31 日结算起](https://www.bocifco.com.cn/info.aspx?cid=3&id=124)客户标准 24%，同结算需 134184 元，条件上沿名义 570100 元。按 559.1 连续下移一、两板且不能平，参考价亏约 9.31、16.04 万，首板已超过交易所一般标准、二板也超过该公司示例，须备追加资金，未计临时扩板、强平和流动性消失。实际条款如有变化重算，不照搬。

**为何不提前拿。** 从 573.3 到 580 可能错过 6700 元毛利，但不是休市内可挣的钱。追到 580，半补只赚 300 元，回到 559.1 亏 21500 元。即使布油较 88 涨到 89，等比也只到约 579.8，追价仍净亏约 800 元。以全补及止损净额等大作敏感性标尺，分界报价 87.9 或 88.1 就把等额买点从 573.52 移到 572.86，足以翻转现价判断。若分界实际是 89，全补等额点降至 569.88，条件上沿也会失去这项优势；按 88 只补一半，等额点约 569.4，故条件价仅值得试一手，不代表正期望已证实。条件上沿若总成本加倍，全补赚 17200、止损亏 12200。没有可靠的路径概率，尤其不能把国内独弱自动解释为便宜。

**【D3】做空三月烧碱一手，研究上优于做空整条化工链。** 31 日收 1436，结 1446，持仓 288811 手。以[20 个结算日收益的年化波动 16.60%](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/market_state_latest.json#L6784)估计三日尺度，1436×16.60%×√(3/252)≈26，故测试 1410，回到 30 日收盘 1460 则认错。货源若只是注册搬家，反而容易在三个交易日内仍收 1436 附近，这是基准。若已公开同厂再降并延续登记才偏向下沿。

| 卖价，元/吨 | 净保本 | 1410 | 1436 | 1460 | 跳至1490 | 净赚/净亏 · 两状态门槛 |
|---|---:|---:|---:|---:|---:|---:|
| 1436 | 1433 | +690 | −90 | −810 | −1710 | 0.85 · 54% |
| 1449 | 1446 | +1080 | +300 | −420 | −1320 | 2.57 · 28% |

【D3】按榜中首报及撤销条件，只记恰报 1449 的买一（前结也是夜段末值），跳过不追。若先直落至 1410，放过参考价下 690 元的情景。若反弹源于真实补库，则便宜的空头入场是假象。观察假设先触止盈、止损或逻辑反转即平，最迟 1 月 6 日 14:50。[每手 30 吨、每跳 30 元](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_terms.json)，双边各一跳加费用资金 30 共 90 元。[31 日参数](https://fee.suiqierdong.com/czce/sh/)按 8% 占用约 3446/3478 元，万分之一费率约 4.31 元/边。[另一报价](https://hq.9qihuo.com/shouxufei/heyue/SH)量略有差异，以仓内 308872 手为准。按结算连续上行 7%、14.49% 情景，参考价净亏约 3427、6676 元，可能追加。[31 日结算后公司示例](https://www.bocifco.com.cn/info.aspx?cid=3&id=124)板幅 7%、客户保证金 15%，按结算需 6507 元。[末日 3 月 12 日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/contract_meta.json#L26261)，不等交割。

**【H2】同时空一手二月铜、多一手三月铜。** [二月与三月成交分别 367717、109632 手](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json#L3029-L3086)。31 日收差 2370，结差 2980。基准仍看收差附近，因为仓单紧缺和涨停截断同时存在。若交仓补回，则用[28 日 93080 减 91400](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-28.json)的 1680 作修复目标；若二月复制[30 日一二月的 3520](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)，认错平仓。按榜中【H2】只记录一组可锁的价差，二月买一减三月卖一为可卖差，反向为平仓可买差。前端一二月看同步成交，开市含夜盘连续查撤销，首触越价或不能锁组不拆腿。只用决策前已发布的仓单。观察建组后以反向可买差先触边界或仓单再降为退出，最迟 1 月 6 日 14:50。

| 卖出差，元/吨 | 净保本 | 1680 | 2370 | 3520 | 净赚/净亏 · 两状态门槛 |
|---|---:|---:|---:|---:|---:|
| 2370 | 2250 | +2850 | −600 | −6350 | 0.45 · 69.02% |
| 2980 | 2860 | +5900 | +2450 | −3300 | 1.79 · 35.87% |

每组按[每腿 5 吨](https://fee.suiqierdong.com/shfe/cu/)，净额＝5×（二月卖价−平仓买价）＋5×（三月平仓卖价−买价）−600 元。四次各两跳计 400，费用、资金及余量 200。每次只滑一跳时成本 400，参考价盈亏变为 +3050/−6150，仍弱于原油。若三月直接补涨，错过收窄的第一程；若补仓单却伴随一月再挤仓，不作均值回归。两腿收盘总名义 977650 元。[二月专门条款](https://www.shfe.com.cn/publicnotice/notice/202606/t20260630_832357.html)板幅 9%，[31 日结算后提示](https://www.zjncf.com.cn/customer/info/6510.html)三月次日扩至 10%，有利于释放被截断的远月买盘，也会放大反向损失。[中银国际期货](https://www.bocifco.com.cn/info.aspx?cid=3&id=124)两腿客户保证金 16%、17%，按结算需 156494 元，不抵扣。[渤海期货](https://www.bhfcc.com/m/p-customer-ques-deta_id_17028.html)三月为 18%，不能当成统一标准。从结算 96380、93400 反向按二月涨 9%、三月跌 10% 连续一、两板，参考价组亏约 93721、183025 元。第二板固定同幅为压力假设，实际会动态调整。即使有价差指令也可能无对手，临交割提保和错腿风险保留。

在同一 6 日退出期限，用计划止损净额作分母，现价全补原油约 0.99 倍，烧碱 0.85 倍，铜 0.45 倍，空仓增量为零。用更可信的中间情景，原油半补、烧碱和铜留在收盘值，净额除以计划损失，现价分别为 +0.47、−0.11、−0.09 倍，条件价为 +0.88、+0.71、+0.74 倍。若油的分界应是 89，半补 577.6，条件净利降至 6900 元或 0.59 倍，中间情景改为铜、碱、油。仍将油列为唯一首笔测试，因为 88 来自收盘四分钟后的直接报价且反推前结吻合，89 是故意向不利侧挪一美元的压力值；铜必须新交仓、碱要有更低实价，二者尚无可直接交易的确认。国内若因持续折价而低开，试单仍可能先碰 559.1，这正是一手试错需承担的风险。

按 27 手条件烧碱对一手条件原油，计划净亏则 11340 对 11600，前者好情景 29160，后者 17800。但前者跳到 1490 就亏 35640，高于后者回 549 的 21700。这是整数压力比较，不建议放大手数。若厂家按原口径降到约 464 且三月仍在 1449，烧碱才可能反超。若 4 日确有交仓且月差仍在 2980，铜的条件赔率也高于油，但只剩不到两个日盘，锁组失败风险高。均重估，不自动换仓。油价抬升运费和化工成本，空碱未必对冲多油，铜两端还可能同时受美元和关税扰动。只取一个方向。

## 8. 商品期权专项

**同样看多油，若计划 6 日离场，时间损耗让虚值购更挑路径。** [原油样本](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_INE_SC/part-001.json)1 月 13 日到期，560 购沽 IV 44.78/45.40%，均 45.09%，[同标的二十日结算年化](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/market_state_latest.json#L20631)38.35%。620 购 Δ +0.1985、530 沽 −0.1704 均不在 0.25±0.05 内，不报标准偏斜。590 购收 11.75、结 9.15，成交 533、持仓 354，14:59:35 买卖 11.1/12.5。

[烧碱样本](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_CZCE_SH/part-001.json)2 月 3 日到期，1440 购沽收 45/48、结 46.5/43，IV 25.73/26.58%，均值 26.155%，高于同标的结算年化 16.60%。1520 购和 1380 沽 Δ +0.2779/−0.2903，IV 28.11/26.11%，购减沽 +2.00、翼均减平值 +0.955 个百分点。1440 沽成交 382、仓 959，15:00 报 46/50。仅各一到期，不推期限斜率或全链净 Gamma。

以下按 31 日收盘支出 11750/1440 元作可比压力，另扣往返价差与费用资金 1600/150 元（覆盖当时全价差并留余量）。1 月 6 日剩 7/28 个自然日，年率 1.5%，ACT/365，Black–76 欧式近似美式期货期权，忽略提前行权、偏斜迁移和板上无报价。每格一手净元，为独立持有至该日的测试，不继承期货止损。未来权利金需重估。

| 合约 | 标的情景 | 低波 | 基准 | 高波 |
|---|---:|---:|---:|---:|
| SC2702C590，30 / 44.92 / 55% | 559.1 | −12252 | −9526 | −7170 |
| 同上 | 573.3 | −9847 | −5759 | −2793 |
| 同上 | 588.5 | −4319 | +529 | +3806 |
| SH703P1440，20 / 26.58 / 32% | 1410 | −130 | +164 | +411 |
| 同上 | 1436 | −577 | −264 | −6 |
| 同上 | 1460 | −900 | −592 | −335 |

若持至到期并现金等值平掉，前者净额为 1000×max(F−590,0)−13350，后者 30×max(1440−F,0)−1590，保本分别 603.35、1387，实物期货头寸须避免自动行权后裸露。即使油到 588.5，只要回到 30% 隐波，按模型退出约值 9.03，扣成本买价须低于 7.43 才赚钱。买油方向优先期货的窄价条件，买跌烧碱也缺足够余量。卖波动虽收时间价值，航运跳变和补库逼空可能令两边对冲均失效，均跳过。

## 9. 下一合法交易窗口风险地图

[上期所与能源中心休市安排](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834540.html)、[元旦具体时段](https://www.shfe.com.cn/publicnotice/notice/202612/t20261228_834672.html)及[郑商所通知转发](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50588)显示，12 月 31 日晚无新夜盘，1 月 1–3 日休市。沪铜、原油和烧碱等 4 日北京时间 08:55 起看集合竞价，09:00 恢复连续交易，当晚恢复适用品种夜盘。[ICE 伦敦布油交易时间](https://www.ice.com/products/219/Brent-Crude-Oil-Futures)和[节假日表](https://www.ice.com/publicdocs/futures/Christmas_And_New_Year_2026.pdf)对应周日 1 月 3 日 23:00 伦敦、北京时间 4 日 07:00 恢复布油交易。先有两小时外盘重定价，再有国内连续盘。休市期间新闻能改开盘价，不能拿假期前最后成交价补单。

国内 31 日日间已经消化铜税消息和部分能源冲击，之后新增布油上涨与 17:29 的 SMM 铜库存信息，EIA 周报此前已经公开。若原油先高开，二月多头的余量最先消失。若沪铜三月继续封板，二三月差即使极宽也不代表能收敛获利。按第 7 章只核【E2】，余者记录，不分腿追单。

## 10. 未来24小时／7天事件

- 1 日 13:01 对应美东 00:01，核进口报关适用范围。已公告税率本身不是新消息，只有豁免或延期才改变铜的分流。
- 未来 24 小时滚动看 JMIC 通报，通航实质恢复撤掉原油方向，新增绕航才支持持续风险费。4 日复核仓单、炼厂到港和检修兑现，尤看三月铜开板及烧碱新增仓单能否留存。4 日 15:05 复核欧线运价发布情况，不用盘后指标倒补盘中。
- 5–6 日复核东北玉米港口集港、降雪封路和收储公告。只有到货同步下降且远月折价消失才重审，不对未定天气报方向。6 日 23:30 为[常规 EIA 周报窗口](https://www.eia.gov/petroleum/supply/weekly/schedule.php)，晚于计划退出。若原油和馏分油转为共同去库才改变下一轮供需解释，不为等数据延期。未来七天无所选工具必须滚月的理由。

**上期跟踪**　北京时间，未标日期均为 1 月 4 日。逐项沿原触发顺序，以下复市观察均未开始，未认定成交，首触缺同步、未成或到时不延。它们都不转成本期委托。

- [08:37 原文](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T091005+0800_7f77b7959a209d8fb5dbb9c39c47c0c4/commodities.md#L74-L77)的 O1 为 SC2702C590，09:00–10:00 首次同秒期货在 (573.8,590)、期权卖一≤9.75、价差≤1.40 才合格，先到 559.1 以下含本数或 590 以上含本数、官方停火或正常通航即撤。若成原止于 7 日 14:55。通航风险仍在，时间价值削弱，降级。C1 只在 O1 未成且撤后看 CU2702P96000，SMM 当日上海一号对一月均升水公布≤2400 后，13:30–14:55 首次同秒 98000≤期货<99700、卖≤1186、买>580、差≤40，先到≤96380、连续两根五分钟收≥99700 或升水>2400 即撤。原止于 8 日 14:55。仓单下降，维持受限。
- [08:03 原文](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T084301+0800_fbb2db962a1ca2fd84390e4b4b1640a3/commodities.md)的 X1 也看 SC2702。08:55 核 JMIC 及条款，09:00–09:05 只看首报，足量卖一 566.9–568、三月布油同秒买一≥90、航道风险仍为严重、成本≤600，缺一即撤，原止于 6 日 14:55。仍是低价测试，和本期不同，分别核验。P1 只记 09:00–10:00 棕榈油 P2705 卖一减豆油 Y2705 买一首达 1305，先≤1227、缺同步或首记即止。[收差 1380](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)不证明触发。
- [07:30 原文](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T080542+0800_dd8357d81181abc9aa0121640768c948/commodities.md)的 C4 空二月多三月铜，4 日 09:00 起含夜盘查撤销，4–6 日日盘上海均升水首次公布<2250、双腿开板、同秒可卖差≥2370 且可买差<2980，须可锁组。先见买差≤1200 或≥2980、升水>3000、首触未成或 6 日 14:50 撤，若成原止于 8 日 14:50。因限价效应仍只观察。R2 菜粕 RM703 收 2127，日盘到 2135 只核当时已发仓单，先到 2108、2146 或 14:50 即止，31 日零值不前填。
- [12 月 31 日 07:44 原文](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2026/12/31/20261231T131012+0800_23541d35c7fbaedfb5fda7fe384c6804/commodities.md#L124-L126)的 N1 多两手镍 NI2702 空五手不锈钢 SS2702，按[31 日收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)算钢减 0.08 镍为 13675−0.08×112710＝4658.2，较[夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/night_session/latest.json)4844.2 缩小。仍待 4–5 日多批放行、船期及镍铁含税到港价，5 日 14:55 截止。玉米 C2703 的 K1 最低 2113 未见 2108，31 日 14:30 到期。甲醇 MA703 的 M1 夜高 3093、日高 3220、收 3218，重上 3109，首达时间未知，31 日 15:00 已结束。

## 11. 最终行动四行

A. 继续空仓，放过【E2】可能的高开，国内曲线不支持全额追涨。  
B. 【E2】仅按第 7 章首次报价条件评估试多一手，不加仓。  
C. 1 月 4 日 07:00 看布油能否守住结算，衡量国内补涨空间。  
D. 回避封板拆腿、裸卖波动和直接追空烧碱，成交或折价风险过大。

