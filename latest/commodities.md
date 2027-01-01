# 商品 Radar｜海峡风险已经涨了多少，沪铜的月差又有多少能交易

北京时间信息截点 2027-01-01 08:37｜研究 v31，收件规则 v29。商品仓 `2f27ad5cac2c47671ef8c2c832ec4f542ad89234`。国内交易日 2026-12-31，外部原件于北京 1 月 1 日 08:38–08:49 回查。

## 1. 一句话结论

**继续空仓。** [油轮遇袭但美方协助通行的日均艘次未下降](https://www.ukmto.org/-/media/ukmto/products/update-127-jmic-advisory-31-dec.pdf?rev=b0f6f546dbb547918393696e5a1ca8dc)，[24 小时内内盘休市](https://www.ine.cn/publicnotice/notice/202612/t20261218_834539.html)；节后最易错过原油跳升，按[旧卖一 12.50](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_INE_SC/part-001.json)抢购，油到 590 仍可能净亏 2740 元。

【O1｜触发1月4日09:00至10:00首次同秒SC2702成交高于573.8且低于590、期权卖一不高于9.75且双边差不超1.40；撤销开市后先见期货不高于559.1或达到590、官方确认停火或恢复正常通航、首触未成或10:00到时】

## 2. 数据质量与覆盖数表

|范围|可用证据|影响|
|---|---|---|
|[清单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_manifest.json)和[初筛](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_screen.json)|1 月 1 日 07:01 生成，12 月 31 日日终 76 个不同品种。能化 26、有色贵金属 14、农产品油脂饲料畜牧 14、黑色建材 10、软商品及特色农产品 9、新能源材料 3。欧线按仓内标签计一次|全表筛选，换月见下。粳稻 JR 目录不可用，不把缺报价算成不涨|
|[日终合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)与[近 20 个会话字段复核](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/wind_daily/field_quality.json)|16:09 生成，795 合约；794 个当日结算待下一交易日同合约昨结交叉核，WH701 缺失。80 个检查组无已识别冲突，9 组待核|供应商值可研究，待核不等于错误。[合约目录](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/contract_meta.json)动态保证金和限板字段不全|
|[夜盘原件](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/night_session/latest.json)|12 月 30 日晚至 31 日凌晨，795 中 528 有夜盘记录，267 未交易，主力 55/76 有末值|末笔成交所在五分钟线收盘，未核为官方收盘，无逐时持仓。[上期所](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834543.html)及[能源中心](https://www.ine.cn/publicnotice/notice/202612/t20261218_834539.html)31 日晚不交易|
|[期权索引及 64 个原始分片](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/options/latest.json)|31 日 16:11，64 品种 456 合约，63 品种 374 张有成交|仅抽样，不能推出完整曲面或可成交性|

## 3. 商品仪表盘

[逐品种行](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)与[日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)、[前日同合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)、[同月历史](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/market_state_latest.json)逐项对齐。下列均为 2027 年合约；三位郑商所代码首位为年份末位。价格用原生报价，银元/千克、原油元/桶、欧线指数点，其余元/吨。变化均为百分比，仓差单位手。

|品种合约|前收→夜末→收|结算|收对收|结对结|五日结算|主力 / 各月仓差|
|---|---|---:|---:|---:|---:|---:|
|原油 SC2702|555.8→549→573.3|559.1|3.15|−1.38|−2.37|−3594 / −3222|
|液化气 PG2702|5663→5714→6128|5896|8.21|3.35|1.15|6042 / 8565|
|燃油 FU2703|3563→3567→3783|3678|6.17|1.94|1.07|14521 / 37686|
|对二甲苯 PX703|8050→8038→8566|8298|6.41|2.34|1.57|16313 / 23242|
|PTA TA703|5862→5846→6248|6032|6.58|2.34|1.79|106051 / 72668|
|顺丁胶 BR2703|17450→17080→17595|17205|0.83|−1.63|5.26|4127 / −20919|
|天然橡胶 RU2705|20650→20280→20420|20340|−1.11|−1.50|1.27|−21152 / −24565|
|铜 CU2702|91680→91850→98950|96380|7.93|5.37|5.52|10333 / −4753|
|银 AG2702|9886→9632→10113|9782|2.30|−1.19|−1.50|−26012 / −26717|
|螺纹 RB2705|2944→2934→2946|2940|0.07|0.00|−1.18|−28335 / −61311|
|铁矿 I2705|606.5→602→606.5|605|0.00|−0.33|−2.81|−1030 / 8061|
|碳酸锂 LC2705|85580→无→86200|86020|0.72|0.42|−3.52|2319 / −2573|
|棕榈油 P2705|9397→9437→9596|9488|2.12|0.86|1.45|11818 / 13331|
|豆粕 M2705|2870→2867→2884|2875|0.49|−0.03|−2.71|−35332 / −103486|
|集运欧线 EC2703|2267.5→无→2300|2303|1.43|2.45|−10.44|−205 / −1012|

**口径足以改变方向。** 75 个双有效品种，收、结收益严格反号 16 个（收正结负 14、反向 2），至少一边为零 8 个，两边非零中 16/67；另缺 1。主力和可比各月持仓反号 11/75，至少一边为零 4，非零口径 11/71，另缺 1。上日 806 张合约，退出 JR 六张和 WH 五张，无新增，795 对中 794 对仓量有效。换月三项，[顺丁胶、胶版印刷纸、不锈钢](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)原主力 BR2702、OP2702、SS2702 分别减 21,553、6691、20,841 手，新主力 BR2703、OP2703、SS2703 分别变动 +4127、+2956、−3200 手。主力增仓不证明资金净流入。

能化收涨中位 3.59%，结算仅涨 0.44%；有色贵金属为 2.15% 与 0.33%。[原油 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-020.json)较前收低 6.8、较前结 566.9 低 3.16%，之后加 24.3。[铜 01:00](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-006.json)较前收加 170、较前结 91,470 高 0.42%，之后加 7100。这些夜盘均早于日盘大涨。其余表内夜末为 30 日 23:00，银为 31 日 02:30。

## 4. 当前供需与合约定价的分歧

**油的风险是船还能不能走，价格却已为可能出事付费。** [联合海事信息中心第 127 号通报，12 月 31 日 06:00 UTC 截止，霍尔木兹段](https://www.ukmto.org/-/media/ukmto/products/update-127-jmic-advisory-31-dec.pdf?rev=b0f6f546dbb547918393696e5a1ca8dc)记录六起袭击，五起涉及油轮。27–30 日在追踪系统中没有相应的大型载货船开机记录，美方协助通行却从 24–26 日日均约 35 艘升到 39 艘。不能用关掉识别系统推算断供。另一处吉赞炼厂附近油轮遇袭使绕行也有成本。

[美国 EIA 12 月 30 日发布的 25 日当周库存](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_NUS_W.htm)商业原油由 4.23309 亿桶升至 4.28269 亿，馏分油增 438.3 万桶，反驳美国已全面短缺，但早于最新事件。[路透 31 日纽约时段](https://www.reuters.com/business/energy/oil-prices-rise-more-than-2-after-fresh-houthi-strikes-riyadh-2026-12-31/)布油 90.33 美元、涨 7.1%，WTI 80.87、涨 5.9%。两地基准和内盘月份、运费、品质不同，不能再把 7.1% 全加给 SC。按 590 仅需在 573.3 上再涨 2.91%，613.4 则需 6.99%。[二、三月收 573.3 和 565.3](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-005.json)，近月升水 8 元，前收差 8.9，未扩大。[一月合约 31 日到期](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/contract_meta.json)且仅成交 6 手，不能把一二月 −18.1 元结算差当活跃曲线。

**铜的美国溢价不能直接变成中国现货紧缺。** [白宫 12 月 30 日公告第 1、2 条](https://www.whitehouse.gov/presidential-actions/2026/12/further-strengthening-actions-taken-to-adjust-imports-of-copper-into-the-united-states/)针对附件所列精炼铜产品进入美国消费或出保税仓供消费，2027 年 1 月 1 日美东 00:01 即北京 13:01 起税率 15%，2028 年升至 30%。截点尚未生效，不能推定美国库存流出。[StoneX 12 月 31 日 16:25 GMT 报告的同表报价](https://www.stonex.com/en-gb/insights/section-232-refined-copper-tariff-what-does-it-mean-for-the-copper-market/)中，纽约三月铜 6.0865 美元/磅，伦敦三个月铜 12,529 美元/吨。按 2204.6226 磅/吨换算，升水约 889 美元/吨、7.10%，前日约 75。假设以伦铜计税，距覆盖税款还差约 990 美元/吨，未计运保、融资、品质和月份差异。新增货流往美国的激励削弱，美国已完税库存却可能留在当地。升水若覆盖税费与运输，转向亚洲的推断就失效。

[SMM 12 月 31 日 17:29 库存调查](https://news.metal.com/newscontent/WMMWS2T7R7VVYC5OSXYKGY6KOSF7YZXKUKFPNAI-east-china-inventory-buildup-south-china-destocking-national-inventory-turns-to-buildup-smm-weekly-data)显示主流地区周增 3800 吨到 5 万吨以上，华东提货放慢，但同比仍少约 19 万吨。[同日 14:16 上海现货报价](https://news.metal.com/newscontent/I44JA7BLNPOR3EFYWKQU5H3HKUTYWT6YKYKVVYQ-us-copper-tariff-shifts-lift-prices-year-end-weak-supply-demand-keeps-spot-premiums-high-and-volatile)对 CU2701 平均升水 2625 元，日增 225，区间 2250 至 3000。[Wind 品种仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)5965→5689，原生单位，不与社库吨数相加。近端仍紧，全国数据与上海升水属于同一调查机构，不能互当独立证明。

[沪铜一、二、三月收 101440、98950、96580](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-002.json)，一二月差由 3520 收到 2490，二三月差由 1140 扩到 2370。一月减仓 15,521，三月减 4357，十二个月合计从 603,376 降至 598,623。[目录原值](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_meta/part-002.json)二、三月限幅 9% 和 7%，只做诊断。三月前结 90,270 乘 1.07 向下取 10 元恰为 96,580，若按二月相对前结同涨幅，三月约 97,652，差只剩 1298。当前价差约 1072 元可能来自涨停约束。不能把买不到的远月当成可锁定收益。

## 5. 产业链图

- **油轮风险 → 原油和燃料油 → 炼厂。** 燃料油收涨 6.17% 且多月总仓增加，SC 减仓。若重质原料或船燃短缺，产品更强有理由；若只是原油风险溢价，补库后裂解价差可能回落。缺同港同质交付价，不把跨月涨幅差当作炼化利润。
- **石脑油 → PX → PTA → 聚酯。** [两个三月合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)对[前日同月](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)结算都涨 2.34%。按每吨 PTA 用 0.655 吨 PX 的敏感性假设，收盘加工差 6248−0.655×8566＝637.27，前收 589.25，增加 48.02 元。结算差 596.81 对 583.26，只增 13.55。未扣能源、辅料和税费。若终端补单不足，库存重估难持续，PTA 增仓不能确认订单。
- **进口铜 → 精炼铜杆 → 再生铜杆。** [SMM 31 日再生铜日评](https://news.smm.cn/keywords/%E6%97%A5%E8%AF%84?page=1)精废杆价差由 940 扩至 3670 元/吨，替代激励增强，但带票原料偏紧。先看实际出库和可用料，再看电解铜升水，不能凭理论价差推断需求已切换。
- **合成胶 → 轮胎 ← 天然胶。** [RU 品种仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)49,670→55,270，BR 8940 不变，均为各自 Wind 原生单位。油价上涨先推合成成本，胶种配方和采购合同限制短期替代。若天然胶仓单继续增，单凭油涨不足以做多 RU。欧线反弹与五日下滑并存，缺同航线可交付运价新证据，不能用油轮事件推导集装箱结算。

## 6. 统一机会榜

现=参考价，条=条件价，分数不代表胜率

| 方向 | 总分 | 逻辑25 | 赔率25 | 催化20 | 价与波15 | 技术15 | 预期持有 | 阶段 | 工具 | 亏损封顶 |
|---|---|---|---|---|---|---|---|---|---|---|
| O1 原油供应受阻 | 现65/条70 | 19/19 | 12/16 | 17/15 | 8/11 | 9/9 | 至1月7日 | 待触发 | SC2702C590 多1 | 是 |
| C1 沪铜溢价回吐 | 现55/条68 | 14/18 | 10/15 | 13/15 | 10/11 | 8/9 | 至1月8日 | 待触发 | CU2702P96000 多1 | 是 |

- O1｜SC2702C590=12.50元/桶×1000@2026-12-31 14:59卖一｜商品2层/中｜条件价=9.75元/桶｜【O1｜触发1月4日09:00至10:00首次同秒SC2702成交高于573.8且低于590、期权卖一不高于9.75且双边差不超1.40；撤销开市后先见期货不高于559.1或达到590、官方确认停火或恢复正常通航、首触未成或10:00到时】
- C1｜CU2702P96000=1350元/吨×5@2026-12-31 15:00卖一｜商品2层/中｜条件价=1186元/吨｜【C1｜触发1月4日SMM上海1号铜对CU2701平均升水公布且不高于2400后于13:30至14:55首次同秒CU2702不低于98000且低于99700、期权卖一不高于1186且买一高于580、双边差不超40；撤销开盘起先触96380或更低、连续两根五分钟收在99700以上、当日升水超2400、首触未成或14:55到时】

【O1】运输威胁及日盘价格反应两层，通行改善、跨期未走强和美国累库压低赔率。期权是成本约束，不能重复计为支持。仅当价格和标的同时允许时，有限损优于裸期货。【C1】国内周度累库与一二月差收窄两层，低绝对库存和上海升水反弹限制逻辑。挤仓风险仅按第 7 章列明的价格、升水条件判断。只有 O1 未成交且已撤销，C1 才能按自己从开盘起记录的全套条件独立入场，油价仍涨也不例外。O1 一旦成交，本轮不再换铜。没有历史命中率，分数只作排序。

## 7. 最多三张完整研究／交易卡

**【O1】上海原油 2027 年 2 月看涨期权，买 SC2702C590 一手。** [12 月 31 日第 4 条](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_INE_SC/part-001.json)14:59:35 买卖一 11.10/12.50 元，卖量一手；收 11.75、结 9.15、成交 533 手，IV 44.92%。以卖一衡量立即买入成本，不能假定与标的收盘同步。[期货收 573.3、高 573.8、结 559.1](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-005.json)。[期货最后交易日 1 月 29 日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/contract_meta.json)，期权 1 月 13 日到期。[能源中心期权合约](https://www.ine.cn/upload/20210611/1623405556554.pdf)每手 1000 桶，美式，每跳 0.05 元/桶即 50 元。

【O1｜触发1月4日09:00至10:00首次同秒SC2702成交高于573.8且低于590、期权卖一不高于9.75且双边差不超1.40；撤销开市后先见期货不高于559.1或达到590、官方确认停火或恢复正常通航、首触未成或10:00到时】

交易所逐笔成交与足量双边盘口按同一北京时间秒核对，缺同步不触发，撤销路径缺失则放弃。突破日高用来排除单纯在旧区间内耗时；若期货已达行权价，期权通常已太贵。官方指冲突方正式停火公告或海峡主管部门宣布正常恢复，两者之一即撤，零星护航不算。先确认后按卖一限价一次，不排队追单。入后买一先到 25.55 或跌到 0.70，或期货先跌至 559.1，或上述事件出现即尽快平；否则 1 月 7 日 14:55 平。无加仓，不留到行权。

[华金期货 12 月 28 日标准表 SC 期权](https://www.huajinqh.com/ServiceCenter/TradingGuide/26910.html)单边 40 元，往返另留 10 元占资，共 90。假定 1 月 7 日余 6 个日历日，用 800 步美式期货二叉树、年利率 1.5%、实际天数/365，模型减半档价差 0.70 后向下取一跳，最低零。下表仅在未先退出时适用。35% 是冲击退潮压力值，低于[20 日结算年化波动 38.35%](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/market_state_latest.json)。613.4 为该合约 12 月 4 日记录的前结，取作上行情景，未假定必回前高。

|1 月 7 日期货，元/桶|IV 35% 对应买一|12.50 起净额，元|9.75 起净额，元|
|---|---:|---:|---:|
|613.4|25.55|+12,960|+15,710|
|590|9.85|−2,740|+10|
|573.3|3.40|−9,190|−6,440|
|559.1|0.70|−11,890|−9,140|

目标与计划止损之比 1.09 / 1.72，两态保本 47.85% / 36.78%。跳过止损归零，买方仅付权利金，按两边费保守预算损失 12,590 / 9,840 元。前提是只持期权并按时平仓或放弃行权。到期毛支付为 1000×max(期货−590,0)，计上述费用的到期平衡点 602.59 / 599.84。转成期货后风险不再封顶。

**这笔交易最难的是同时买得起且方向成立。** 到 590、IV 35% 时 9.85 减 0.09，向下取整为 9.75；1 月 4 日开盘余约 9.25 天，期货 574、IV 42% 加半差约 9.51，向上取跳 9.55，可参与。IV 仍为 44.92% 则约 10.51，跳到 590 更约 17.52，直接放弃。若 1 月 7 日 IV 只剩 30%，590 对应买一 8.30，条件价仍亏 1540 元；若退出半差扩大到 1.40，35% 对应的最高买价降至 9.05。低价若来自停火，撤销优先。

**【C1】买一手沪铜 2027 年 2 月 CU2702P96000，等现货紧张缓解。** [12 月 31 日末条](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_SHFE_CU/part-001.json)15:00 买卖 1310/1350 元，收 1316、结 2820，成交 11,604，IV 25.23%，Δ −0.3087。按[上期所铜期权](https://www.shfe.com.cn/products/option/nonferrousmetal/cu_o/)与[当月标的参数](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_terms.json)每手 5 吨，1 月 25 日到期，美式。模型采用每吨 2 元取整假设，执行前复核。[华金 12 月 28 日 CU 期权](https://www.huajinqh.com/ServiceCenter/TradingGuide/26910.html)每边 20 元，再留 10 元占资。买方支付 6750 / 5930 元，无卖方保证金。

【C1｜触发1月4日SMM上海1号铜对CU2701平均升水公布且不高于2400后于13:30至14:55首次同秒CU2702不低于98000且低于99700、期权卖一不高于1186且买一高于580、双边差不超40；撤销开盘起先触96380或更低、连续两根五分钟收在99700以上、当日升水超2400、首触未成或14:55到时】

2400 为扣掉最近上涨 225 元后的升水，须取当日已发布的同序列，不能倒用午后公布值。期货下界约比收盘低 1%，上界取当日高。期货逐笔和期权一手可成交报价同秒验证，五分钟用整段完成线，缺撤销顺序则不做。首笔卖一限价一次。买入后买一先达 1880、跌至 580，或后续同口径平均升水达到 3000 即平，否则 1 月 8 日 14:55 退，不加仓、不行权。

沿用美式树参数，卖出用模型减 20 元半差、向下取 2 元。若铜仍为 98,950、IV 不变，4 日余 21 天卖一约 1186；跌到 98,000 反到约 1496。等消息可能错过整段下跌。8 日余 17 天，铜到 96,380、IV 不变，估计卖出约 1882，取 1880 为目标；580 为约一半权利金的主观中止线。以下净额按每手元计，目标和止损以实际买一为准。

|起价|到 1880|到 580|铜不动且同波，卖 940|跳空归零预算|净利损比 / 保本率|
|---|---:|---:|---:|---:|---:|
|1350|+2600|−3900|−2100|−6800|0.67 / 60.00%|
|1186|+3420|−3080|−1280|−5980|1.11 / 47.38%|

若 4 日直接跌到 96,380，模型买一约 2114，旧价买入理论多得 3770 元，休市无从取得。8 日跌到 98,000、IV 降至 20%，买一约 836，条件方案仍亏 1800 元。升水反强即使出现便宜期权也不做。到期支付为 5×max(96000−期货,0)，条件成本平衡点 94,804，若仅跌到 96,380 并拖到期仍会归零。

**替代工具。** [标的乘数](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_terms.json)及[合约参数](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/contract_meta.json)按同月。若用 SC2702 多一手，573.3 到 613.4、559.1，往返含费滑点按 600 元，净 +39,500/−14,800；原地 −600。按 14% 压力假设，前结连续跌一、两板相对 573.3 约损 9.31 万、16.04 万。若改空一手 CU2702，98,950 到 96,380 或 100,610（约一日波幅以上），按低费账户[费率示例](https://hq.9qihuo.com/shouxufei)与三跳等合计 250 元，净 +12,600/−8550，跳至 101,440 亏 12,700，平价 −250。若以[更高经纪费](https://www.huajinqh.com/ServiceCenter/TradingGuide/26910.html)及滑点共 500 元，前两项为 +12,350/−8800。按 9% 静态连板约亏 3.08 万、7.80 万。保证金按名义 16% 和 11% 示意约 9.17 万、5.44 万，遇扩板和追保可更高，均非确认条款。

同样限定至相应期权退出日，以最坏预算为风险分母，单手原油和铜期货仅计划止损就超过 9840 和 5980，不能用小数手缩放。空仓损益为零。即使裸空铜现价有 1.47 倍净利损比，升水未退又遇挤仓时，一次跳空便可抹去目标利润。期货、跨月和买权利金互为替代。

## 8. 商品期权专项

按[同日抽样分片](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/options/latest.json)逐腿复算。IV、Delta、Gamma 全样本分别有效 374、443、443 / 456；有成交样本三者均 374/374，成交未知 0。[原油](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_INE_SC/part-001.json)10/10 张有量，单一到期，最近收盘的 560 档购沽 IV 44.78%/45.40%，620 购 Δ 0.1985 已超 25Δ 容差，不能填标准偏斜。[铜](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_SHFE_CU/part-001.json)4/4 有量，只有 92,000、96,000 两档，同到期，最高档仍低于收盘，不能称完整平值，96,000 沽 Δ −0.3087 也超容差。对比[铜 20 日实现波动 26.66%](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/market_state_latest.json)不构成买入依据。

若原油到 590，IV 仍为 44.92% 或升到 55%，退出买一模型约 12.80 / 15.85；若标的不动，55% 也只值 8.60。铜回落至 96,380，IV 降至 20% 仅值 1452；若原地且 IV 20%，578 已穿中止线。方向、时点和降波共同决定损益。卖波动会重新暴露于停航和挤仓，跨档价差还要核两个盘口、卖方保证金与提前行权，本次不做。

## 9. 下一合法交易窗口风险地图

[上期所 12 月 28 日通知](https://www.shfe.com.cn/publicnotice/notice/202612/t20261228_834672.html)1 月 4 日 08:55–09:00 集合，晚间恢复夜盘；[能源中心](https://www.ine.cn/publicnotice/notice/202612/t20261218_834539.html)与[原油期权合约](https://www.ine.cn/upload/20210611/1623405556554.pdf)核得 4 日 09:00 起连续交易。元旦不把 30 日夜盘当新消息。集合阶段不能使用开市后报价，上午铜价先回落会使下午买沽成本上升。原油若在境外跳升后直接高开，期权限价大概率落空，放弃追价。

**上期跟踪**　[1 月 1 日 07:30 原文](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/598b1507c7a3ac4b17c2a5e67be2053760dfae91/reports/2027/01/01/20270101T080542+0800_dd8357d81181abc9aa0121640768c948/commodities.md) C4 空 CU2702 多 CU2703 未到 4–6 日窗口。原需日盘公布上海升水均值低于 2250、两腿开板、可卖差≥2370 且买差<2980；先见买差≤1200 或≥2980、升水>3000、首触未成或 6 日 14:50 即撤。因开板可能吞掉溢价，降为仅观察，不重设时限。R2 [菜粕 RM703 收 2127](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)，原无订单，4 日反弹 2135 看已披露仓单，先到 2108、2146 或 14:50 即止。[12 月 31 日 07:44 原文](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/598b1507c7a3ac4b17c2a5e67be2053760dfae91/reports/2026/12/31/20261231T131012+0800_23541d35c7fbaedfb5fda7fe384c6804/commodities.md) N1 多两手 NI2702、空五手 SS2702 也无订单。31 日收盘 112710 和 13675 对应钢减 0.08 倍镍为 4658.2，仍只在 4–5 日看放行及镍铁到港，5 日 14:55 结束。三个窗口都未开始，未推定成交。

## 10. 未来24小时／7天事件

|北京时间|什么会改变判断|
|---|---|
|1 月 1 日 13:01|精炼铜新税按公告执行已有预告，若扩大豁免或出现转运证据，重估区域溢价|
|1–3 日|看官方停火、码头实损与实际通行，只有风险升级而过船量未进一步下降，不能上调持续短缺判断|
|4–5 日日盘|按第 7 章处理报价；另看进口货到库、可交付仓单、镍铁到港和饲料订单，不能把待披露当零|
|6 日 23:30 常规时点|[EIA 发布时间表](https://www.eia.gov/petroleum/supply/weekly/schedule.php)与[下次发布日](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_NUS_W.htm)。若原油及馏分油仍累库且海运恢复，削弱原油上行；同时去库及受阻才增强|
|7 日下午|原油退出前复核剩余时间价值；铜的最迟退出在 8 日，不等交割|

## 11. 最终行动四行

A. 继续空仓，最可能错过【O1】节后上跳，境内未来 24 小时没有交易窗口。

B. 【O1】只看第 7 章首笔交集，未成交且已撤销才独立评估【C1】，两者都不加仓。

C. 1 月 4 日对照实际船只通行和近远月价差，判断风险是否传到现货。

D. 避免裸空近月铜和同时卖出原油波动，锁板时无法保证止损。
