# 商品 Radar｜新糖压低现货，顺丁涨在近月

北京时间信息截点 2026-12-26 12:53，研究 v30，收件规则 v29。[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/radar_screen.json) `a88f05855f61130293ab3aefbbdf7b037d889bec`。时刻均为北京时间。

## 1. 一句话结论

**继续空仓。** [新糖到货](https://www.msweet.com.cn/eportal/ui?articleKey=3230852&columnId=2590629&pageId=2590581)、[广西成交下移](https://www.hisugar.com/home/articleContent?id=2026122516232554211101)支持空郑糖五月，夜末追空到 5077 净赚 380 元，认错亏 430。24 小时内休市，周一最可能错过直接下跌。只在近月仍弱时卖远月反弹。

【S2｜触发28日09:00至10:00首次五月买一5131–5135且一月卖一≤5077；撤销日盘先见五月成交≤5090或≥5158、一月成交≥5086、证实主产区大面积冻损、记录不全、首次未成或到时】

## 2. 数据质量与覆盖数表

|数据|实际覆盖和时点|能回答的问题|
|---|---|---|
|[日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)及[前日](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/snapshots/2026-12-24.json)|12 月 25 日 16:09 出表，24、25 日各 806 合约，按所、品种、月份全部配对，零新增退出，持仓齐|[77 品种](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/radar_screen.json)均有同约日收和日结序列。[20 日质检](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/overview.json)80 组无未解错配，9 组待后日昨结核对|
|[夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)|25 日晚至 26 日 02:30，归 28 日，05:46 生成。806 中 499 有末根、307 未见夜间成交，主力 55/77 有值|末个有成交五分钟收盘，非官方结算。无夜持仓，不能推新开方向|
|[期权](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/options/latest.json)、[条款](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/contract_terms.json)|25 日 64 品种 452 合约，抽样自 5094 目录。77 个主力有乘数，静态跳价 19 日复核|[逐月目录](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/contract_meta.json)并未完整标准化费率和限幅，按准确月份另核。未使用 11 月旧交叉行情|
|实货与海外|下文标明观测期和发布日，26 日午间查阅|区域成交、产品仓单、企业库存分开使用，仓单为 Wind，未以交易所原表确认单位或单日增量|

仓外另查[11 月新增品种](https://www.cifcm.cn/yjzx/qhgc/202612/03/2128403399731851265.html)及[12 月 18 日上市的瓦楞原纸](https://www.shfe.com.cn/publicnotice/spotlight/202612/t20261221_834573.html)。[九期量化 26 日合约表](https://hq.9qihuo.com/shouxufei)列葵油 SO705 9550、氢氧化锂 LI2706 76080、瓦楞原纸 CM2705 2632，另有纤维板 FB2703 1092.5、胶板 BB2709 147.5 和 L2702F、PP2702F、V2702F 8760/9240/5098。按原生报价，更新时间不代表成交同步。分别待核到港、正极订单、废纸成本、板材成交与带 F 合约的交割约束，不拼入 77 个品种窗口。

## 3. 商品仪表盘

[全表](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/commodity_context.json)按同一主力月份比较，[五日](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/market_state_latest.json)以 18 日结为基准，不接连续合约。日收／结对各自前值，增仓为手，夜末栏对 25 日收盘。沪铜次日 01:00、金银原油 02:30，余下有夜值者均为 25 日 23:00。金元/克，银元/千克，原油元/桶，欧线指数点，其余元/吨。

|品种|日收／结|收涨跌%／结涨跌%|五日结%|主力／各月增仓|夜末／涨跌%|
|---|---:|---:|---:|---:|---:|
|白糖 SR705|5101/5105|−0.58/−1.03|−1.79|34595/37195|5119/+0.35|
|棉花 CF705|14555/14810|−3.70/−2.44|−3.39|103871/98322|14520/−0.24|
|豆粕 M2705|2911/2917|−1.12/−1.29|+0.73|−70709/−67623|2918/+0.24|
|顺丁 BR2702|17310/17115|+1.91/+2.82|+1.27|8126/16637|17780/+2.72|
|天胶 RU2705|20255/20265|−0.42/+0.90|−0.32|−4764/−5270|20545/+1.43|
|原油 SC2702|568/567.1|0/−0.98|−2.51|472/1685|573.1/+0.90|
|低硫 LU2702|4320/4397|−3.72/−3.49|−5.03|2995/12682|4465/+3.36|
|燃料油 FU2703|3624/3602|+0.83/−1.02|−1.80|5634/4949|3700/+2.10|
|铁矿 I2705|625.5/621.5|+1.05/−0.16|−0.56|−6646/−12968|628.5/+0.48|
|螺纹 RB2705|2973/2965|+0.51/−0.34|+0.20|−2137/−8213|2978/+0.17|
|碳酸锂 LC2705|84640/86120|−2.35/−3.41|−6.17|9247/−518|无末值|
|铜 CU2702|92830/92040|+1.04/+0.77|+0.97|1261/560|93590/+0.82|
|金 AU2702|781.72/783.96|−0.85/+0.44|−1.70|−3317/−1839|787.50/+0.74|
|银 AG2702|10035/10137|−1.00/+2.07|−2.07|−10774/−11334|10281/+2.45|
|集运欧线 EC2703|2403.5/2442.5|−0.78/−5.02|+0.43|2665/−926|无末值|

收盘与结算严格反号 22/77，任一为零 8 个（收 7、结 6），两者均非零时 22/69。主力与同约各月增仓反号 10/77，5 个同时为零，非零中 10/72，均无缺失。唯一换主力的国际铜 BC2702 增 1556、原 BC2701 减 4700、合计减 3100。菜籽 RS 月差换对。六组仅有色贵金属结算涨跌中位数为正（+0.435%），银的日收方向却相反。锂与集运均不可把主力增仓当全曲线新增风险。

按实际顺序，白糖 5131→5101→5119，日盘 −30、夜段 +18，对结 +14。顺丁 16985→17310→17780，+325 再 +470，对结 +665。棉花 15115→14555→14520，−560 后只再跌 35，对结 −290。夜段在日盘之后，28 日日盘尚未发生。

## 4. 当前供需与合约定价的分歧

**白糖的主要分歧在五月要保留多少升水。** [泛糖 24 日](https://www.hisugar.com/home/articleContent?id=2026122417321116292902)与[25 日](https://www.hisugar.com/home/articleContent?id=2026122516232554211101)广西主流成交 5076→5034 元/吨，周五报价仍见 5120–5150，报价不能替代成交。[前日](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/snapshots/2026-12-24.json)到[25 日日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)，一月收 5086→5060，五月 5131→5101，五月减一月 45→41。[23:00 夜盘末根](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)两者分别反弹 17、18 至 5077、5119，差为 42。五月对广西成交的粗差扩至 85，含地区、品质、税运、时间差，不能当可锁定基差。若一月守 5077、五月继续贵 42，空五月只能亏成本。要赚到 5077，须一月跟跌至约 5035，或五月升水被压掉。前者接近已见的广西成交，后者缺少持有成本消失的依据。

[Wind 仓单分片](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/futures/part-019.json)白糖产品行 25 日原生值 11022、前值 5722，差 5300；[24 日快照](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/snapshots/2026-12-24.json)前值仍是 5722。[期弈雷达逐日表](https://www.qyld.info/variety-detail/SR/quotes)列 23、24、25 日为 5722、10022、11022，故单日增量可能只有 1000。仅采信两日增加 5300 个原生单位，不换吨，不判定集中注册时点。仓单增加支持可交割货变多，也可能只是旧货注册。五月增仓 34595，一月减 10094，六个月合计仍增 37195，移仓解释不完。价格与量仓算一层，区域成交与到货线索保守合计一层。

**顺丁橡胶紧在眼前，二月还要涨多少才补得上？** [上期所日盘合约行](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/futures/part-002.json)和[夜盘 93–95 行](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/night/part-004.json)显示，一、二、三月日收 17640/17310/16930，夜末 18235/17780/17300，各涨 595/470/370。二月日增仓 8126，三月增 6329，全月增 16637，夜间无持仓值。近端拉动确有延续，不能直接判定夜间是空头回补。二月夜量 197795 手，24 个五分钟时段有交易。[上期所 12 月 24 日公告](https://www.shfe.com.cn/publicnotice/newsrelease/202612/t20261224_834627.html)从 28 日交易日起仅列三、四、六月做市，[上周期](https://www.shfe.com.cn/services/trading/marketmaker/202611/t20261124_834194.html)还列二月。夜盘已属新周期，成交活跃仍不能保证退出深度。

[华泰期货 25 日早报](https://finance.sina.com.cn/money/future/fmnews/2026-12-25/doc-inkfiepr7209744.shtml)列高顺开工率 66.62%，贸易商库存 3880 吨、企业 19400 吨，分别降 460、300；[盘后更新](https://finance.sina.com.cn/money/future/fmnews/2026-12-25/doc-inkfivmf6524885.shtml)仍指原料检修和部分企业降负，同时轮胎开工走弱。[国泰君安期货 25 日据隆众等测算](https://finance.sina.com.cn/money/future/fmnews/2026-12-25/doc-inkfirau0840303.shtml)，23 日企业与社会仓合计 3.31 万吨，周增 0.61%，样本并非上述两项简单相加。完全成本估 18826，按现货亏 1126，倒算现货约 17700。按夜价卖货还差 1046 才覆盖成本，原料等总成本回落 5.56% 就可抹平。成本线不是可成交底价。仓单[原生值](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/futures/part-019.json)仍为 8930。量价与曲线合并一层，产能与原料约束一层，库存方向冲突不加分。

## 5. 产业链图

**甘蔗 → 糖厂 → 仓单。** [沐甜 21 日](https://www.msweet.com.cn/eportal/ui?articleKey=3230852&columnId=2590629&pageId=2590581)报广西已有 69 厂开榨，同比持平，日榨能力 54.8 万吨，少 0.8 万吨。供应增加是季节交付，不能当同比丰产。[25 日行业汇总](https://webnewslt1.pobo.net.cn/Data/FARMING/6855772.HTML)列榨季至 11 月产 167、销 44 万吨，同比分别多 21、9，产销差多 12 万吨，但累计进口少约 58.58 万吨。两项的简单合计反为少 46.58 万吨，未算期初库存和消费，不能给远月全年过剩结论。[巴西 Conab 22 日](https://www.gov.br/conab/pt-br/assuntos/noticias/producao-de-cana-deve-chegar-a-694-2-milhoes-de-toneladas-na-safra-2026-27-aponta-conab)预计制糖量降 4.4% 至 4223 万吨，国际价格与进口利润可能反向支撑远期。因此只研究三天新糖压力。

**丁二烯 → 顺丁 → 轮胎。** 二月相对三月从 380 扩到 480 元，一月相对二月从 330 扩到 455。原料紧令加工亏损的供应商有减产动机，若轮胎企业无法转嫁，成本上涨反会压低采购量。天胶五月夜段 +1.43% 低于顺丁二月，月份、配方和交割不同，不能用同比例手数复制替代利润。

**燃料油强于低硫，先把月份配平。** [低硫 LU](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/futures/part-004.json)主力二月、[燃料油 FU](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/futures/part-002.json)主力三月。直接相减 4465−3700＝765，掺入 FU 二三月差 68。按相同的 24 日结、25 日结、日收、23:00 末笔，[LU](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/night/part-011.json) 减 [FU](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/night/part-008.json) 二月为 867→726→626→697，三月 826→730→645→710。三月从 24 日收盘算，LU 4406→4410，FU 3594→3700，收窄主要靠高硫走强。若三月回 645，[空 LU](https://www.ine.cn/upload/20211018/1634548472970.pdf#page=1)、[多 FU](https://www.shfe.com.cn/products/futures/energyandchemical/fu_f/standard_fu/202312/t20231205_327331.html)各一手 10 吨毛利 650 元，假设四边滑点与费用共 200 则净 450，回 730 亏 400。两月回到 726/730 就撤回弱势判断。日内反弹已收掉大半跌幅，缺同口径船燃成交、炼厂出率及运费推动，放弃，先看复市后实货高低硫价差。

**棉花 → 轧花 → 纱厂。** [统计局 25 日 15:00](https://www.stats.gov.cn/sj/zxfb/202612/t20261225_1966157.html)公布产量 658.4 万吨、同比 −0.9%，不能解释公布前的大跌。[期货日报当日上午引行业调查](https://qhweb.eastmoney.com/news/202612253964202841.html)显示销售进度慢于加工，高品质紧与总库存压力可并存。[各月](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)一月减仓 21791、五月增 103871，五月持仓变化标准分 3.12。[夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)一月 15205 与五月 14520 差 685，低于日收差 730。近弱、远端跌势减速，等新棉销售和可交割品质分布，放弃跟空。

**航次 → 结算运价 → 到期。** [EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)仅成交 27 手，收 2862.5、结 2859.5。[交割规则](https://www.shfe.com.cn/products/futures/index_f/ec_f/manual/202511/P020251118364288519657.pdf#page=36)取最后三个公布值平均，[航交所 14、21 日](https://www.sse.net.cn/index/scfisTrace)欧线 2497.00、2900.68，[28 日](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)最后一值须达 3×2862.5−2497−2900.68＝3189.82，较上一值再涨 9.97% 才覆盖收盘价，结算口径为 3180.82，均未扣费。[周一 15:05](https://www.sse.net.cn/files/pdf/buildingRule.pdf#page=6)发布晚于收盘，不能看到定盘后再交易当月。一月结 3768，春节前订舱提价不等于已离港实现，不用三月大跌替它定价。

**上期跟踪。** [12 月 26 日 11:18 的 S1、B1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/1d638719b39f98ca6f2c135cd4649c0746d26c42/reports/2026/12/26/20261226T113848+0800_d4f6366b5074a58d66f2eae2e0844b33/commodities.md) 同限 28 日日盘、最迟 30 日 14:55 退出。SR705 空 5155–5160，先见≤5077 或≥5198 撤。BR2702 多 17320–17350，先见≤17050 或≥17900 撤。两项日盘尚未开始，均未触发、未见撤销，原日盘结束即失效。前者若按原目标 5077、失效 5198、费用 40，5155 入场净利 740 对净损 470，但要涨 36 才能参与，糖价已可能随近月一起修复。后者须回吐至少 430，若三月不动，二三月差只余至多 50，原来拿来支持买入的近端强势会消失。两案降为观察，不滚期。

[26 日 07:21 的 C1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/1d638719b39f98ca6f2c135cd4649c0746d26c42/reports/2026/12/26/20261226T074340+0800_48a985377c4819bb44632196dbde3a72/commodities.md) 多 CU2701 空 CU2702 各一手，只限 28 日 09:00 至 10:15 前同步买差 2770–2800、往返≤80 元/吨，先见可卖差≤2690、25 日 14:29 后新一轮上海平水铜成交对一月升水低于 3850 且到货恢复、或到时即撤，按原案最迟 29 日退出。[日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)收差 2860，[夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json) 01:00 差 96760−93590＝3170，同刻国际铜 87210−84170＝3040。两个市场近端都贵，税制不同不直接相减。未到窗、未核见联合反证，保留原时限观察，末笔不能证明两腿成交。

## 6. 统一机会榜

现=参考价，条=条件价，分数不代表胜率

| 方向 | 总分 | 逻辑25 | 赔率25 | 催化20 | 价与波15 | 技术15 | 预期持有 | 阶段 | 工具 | 亏损封顶 |
|---|---|---|---|---|---|---|---|---|---|---|
| S2 新糖供应压价 | 现63/条71 | 18/18 | 12/19 | 13/13 | 10/13 | 10/8 | 至30日14:55 | 待触发 | SR705 空1 | 否 |
| B2 顺丁供应收缩 | 现60/条62 | 17/15 | 10/17 | 14/12 | 8/11 | 11/7 | 至30日14:55 | 放弃 | BR2702 多1 | 否 |

- S2｜SR705=5119元/吨×10@2026-12-25 23:00末笔五分钟收盘｜商品2层/中｜条件价=5131–5135元/吨｜【S2｜触发28日09:00至10:00首次五月买一5131–5135且一月卖一≤5077；撤销日盘先见五月成交≤5090或≥5158、一月成交≥5086、证实主产区大面积冻损、记录不全、首次未成或到时】
- B2｜BR2702=17780元/吨×5@2026-12-25 23:00末笔五分钟收盘｜商品2层/中｜条件价=17640元/吨｜【B2｜触发仅研究17640且二三月差>380；撤销本期不下单，28日10:00结束观察】

白糖有成交价下移和交付进度支撑，方向强过顺丁。条件价改善，但反弹本身削弱技术分。顺丁现价动量较好，回落若来自原料转松则直接失去供应依据，条分只测原料约束仍在的情景。低硫相对价值没有独立的下一段利润来源。商品两项实际各按两层、中等可信度，期权与夜盘不重复记分。

## 7. 最多三张完整研究／交易卡

**【S2】只卖五月，观察一月。** 供应释放支持近端偏弱，霜冻导致的短期抢收可能增加供应，也可能因糖分损失而压低最终产量。真正不利的是一月已率先收回失地。以[24 日收盘 5131、结算 5158](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/snapshots/2026-12-24.json)为回抽起点与失效点，5135 为起点上方四跳的主观容差。用夜末一月价 5077 作为五月目标情景。只看 28 日日盘最初一小时，阈值见【S2】。5131 较夜末高 12，约为夜盘振幅 25 的一半，且高于夜高 5122，不能预设成交。若一月不动，五月需升水至少 54，若两月齐涨 12，一月达 5089 就已撤销。这是等远月偏贵，放弃整条曲线的反弹。

自 09:00 起逐笔看有一手深度、同秒更新的五月买一和一月卖一，首个合格报价按买一限价卖，未即成撤回。撤销优先。冻损只认省级农业部门或主产糖企对多个主产县减产的公开确认，局部预报仅观察。入场后用一手卖一≤5077 止盈、≥5158 止损，或一月成交≥5086、同级冻损确认时立即买回，最晚 30 日 14:55 开始平。早退按实价算。持仓中近月先强、五月仍在 5131 时退出约亏 40。无加仓。

[白糖合约资料](https://gffcc.com/h5/wzxqh5?articleid=505366&code=zzspjys)及[逐月参数](https://fee.suiqierdong.com/czce/sr/)，10 吨/手，跳 1 元即 10 元。按[期商费表](https://www.eafutures.com/sxfbz.html)双边 16、滑点两跳 20、资金 4，往返共 40 元。[第三方板价](https://www.9qihuo.com/shouxufei/SR)参考上限 5361、保证金 6%，[期商示例](https://www.eafutures.com/bzjbz)按 13% 预留，条件价 5131 名义 51310 元，保证金约 6670 元。提高至 20% 约增 3592 元，另备浮亏。

|空一手，净元|目标 5077|失效 5158|净比／保本|时间退出 5119|跳至 5198|
|---|---:|---:|---|---:|---:|
|参考 5119|+380|−430|0.88 / 53.09%|−40|−830|
|条件 5131|+500|−310|1.61 / 38.27%|+80|−710|
|条件 5135|+540|−270|2.00 / 33.33%|+120|−670|

若只回到 5101，5131 卖净赚 260，低于计划损失。成本翻倍时到 5077 净 460 对 350。若两月等跌，直接空五月赚钱，卖五月买一月却不赚钱。反之，五月只涨 2、一月涨 20 才轮到价差占优。近月临近交割，放弃两腿。若开盘不回抽直接到日低 5090，从 5119 模拟最多先取 250，空仓放弃这段，也避开先涨回 5158 的 430。若按首板 5361、次日再涨 8% 压力假设，参考亏 2460/6749，5131 亏 2340/6629，次日幅度仅作冲击测试。

**【B2】追涨与等回撤均放弃。** [合约](https://www.shfe.com.cn/products/futures/energyandchemical/br_f/standard_br_f/202312/t20231205_327333.html) 5 吨/手，跳 5 元即 25 元。按[开平费](https://fee.suiqierdong.com/shfe/br/)与[期商表](https://www.eafutures.com/sxfbz.html)较高情形预留 20、滑点三跳 75、资金 5，合计 100。二月日收 17310 是夜间溢价全部消失的失效点，目标 18235 借一月夜价测算强延续。若一月不动，要求一二月差从 455 归零；若差不变，一月得再涨到 18690。更保守的是只重访二月夜高 17825。

|多一手，净元|强延续 18235|跌到 17310|净比／保本|时间退出 17780|跳到日低 16950|
|---|---:|---:|---|---:|---:|
|参考 17780|+2175|−2450|0.89 / 52.97%|−100|−4250|
|对照 17640|+2875|−1750|1.64 / 37.84%|+600|−3550|

两种入价只回 17825 分别净赚 125/825，回到 17700 则 −500/+200。28 日 09:00–10:00 用一月日收 17640 作二月回落对照，三月不动则月差 340，已低于日收 380。若要求二月买一减三月卖一仍大于 380，二月卖一 17640 时三月卖一最多 17255，且买卖价差会进一步收紧约束。三月单独走弱也能满足价差，不能证明二月要涨。假想成交后按二月买一先到 18235 或 17310 退出，价差退回 380 或以下提前退出，未到则 30 日 14:55 平。前表假定没有先触发价差退出。

[交易所 7 月 8 日通知](https://www.shfe.com.cn/publicnotice/notice/202607/t20260708_832506.html)与[25 日合约对照](https://hq.9qihuo.com/shouxufei)支持按一般保证金 12%、限幅 10% 压测，参考名义 88900 元、保证金 10668。按[风险办法](https://www.shfe.com.cn/regulation/exchangerules/otherrules/202606/t20260622_832192.html)首板 15400、续跌 13% 测试，参考亏 12000/22010，17640 亏 11300/21310，若保证金按原名义提至 15% 另需 2667。两案止损均不封顶，封板、追加保证金及无法退出可同时发生。均为人民币、期内无展期。保本只算目标与止损两态，原价平各亏成本。

以单手风险为限，统一按不超过 2450 元计划损失、同一退出日比较，未用额度持现金，空仓为零，不按赔率放大手数。

## 8. 商品期权专项

[64 品种抽样](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/options/latest.json)中，IV、Delta、Gamma 各自为 354/452、438/452、438/452，有成交为 354/355、355/355、355/355，零量 97、未知 0。单一到期不能给期限结构。以 25 日日终供应商字段为准，日结与夜价不可拼接。

[顺丁二月 1 月 25 日到期](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/options_SHFE_BR/part-001.json) 6 腿中 5 腿有量且有 IV，18400 沽零量无 IV。标的结 17115，17200 购沽收 770/662、结 691/776，IV 36.11%/36.21%，高于[同约二十日实现波动](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/market_state/part-013.json) 26.15%。18400 购 Δ +0.290、16000 沽 −0.229，满足 ±0.05，购减沽为 35.17−40.05＝−4.88 点，局部蝶差 1.45 点。夜价已近 17800，不能沿用原平值。若仅按日收模拟买 17200 购卖 18400 购，净支 468 点，持至到期不计成本保本 17668，最多毛赚 732 点，最多损失 468 点，分别乘 5。美式短腿提前行权会产生期货风险。缺夜后同刻权利金，不能据此成交。

[糖五月 4 月 13 日到期](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/options_CZCE_SR/part-001.json)只采 5100 购沽，均有量，IV 10.79%/11.16%，均值 10.98%，高于同约实现 8.23%。按沽收 119.5，到期标的 5077 仅付 23，毛亏 965 元/手，平或涨至 5100 以上亏 1195。三天内快速下跌伴波升才可能靠重估弥补时间损耗，平盘及天气风险消退压波都不利，卖波则暴露跳空。[棉花](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/options_CZCE_CF/part-001.json) 4 腿中 3 腿有量，14200 购缺 IV。以上不推全链和做市商仓位，缺同步重估价不报提前退出收益，保留期货。

## 9. 下一合法交易窗口风险地图

[郑商所休市安排](https://www.hongtaqh.com/wsyyt/ywgg/202512/20251218_11350.html)、[白糖时段](https://gffcc.com/h5/wzxqh5?articleid=505366&code=zzspjys)、[上期所休市表](https://www.shfe.com.cn/services/calenderandholidays/holiday/)与[交易时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)对应 28 日周一 09:00 日盘。[夜盘品种的集合竞价](https://www.citicf.com/e-futures/csc/question/6)已于 25 日晚发生，周六、周日晚上无补场。开盘跳过区间不追，未触及撤销线只在首次回到区间并满足全部条件时参与。下单前复核有效合约、当日限幅、保证金、手续费、交易状态及足额双边深度，不能满足预算即放弃。夜末的铜和能源不同步，尤其 SC2701 末笔 22:45 与 SC2702 02:30 不可组成价差。海外圣诞后流动性恢复可能令持仓间相关性突变，不叠加。

## 10. 未来24小时／7天事件

- 26–27 日，查[广西 24 日气象预报](https://www.hisugar.com/home/articleContent?id=2026122414273122891594)所指 26–28 日局部霜冻是否出现跨县实害，区分抢收与糖分损失。27 日 09:30 [工业效益](https://www.stats.gov.cn/sj/fbrc/bnxxfb/)若显示下游利润率企稳，减弱轮胎端需求拖累的假设，不能单靠总量推订单。
- 28 日核新糖实成交、预报转仓单、原料复产，欧线定盘在收市之后。30 日 14:55 前述交易到期退出，[EIA 周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)常规北京时间 23:30，若原油与馏分油同去库再查炼厂利润。
- 31 日 09:30 制造业 PMI，若交货加快、订单反弱，工业品涨价更难传导。近月原油链接近最后交易日，[上期所 31 日晚不开夜盘](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834543.html)，不得把流动性风险拖到假期。

## 11. 最终行动四行

A. 继续空仓，接受【S2】白糖五月从夜价直接下跌而错过的风险。  
B. 只按【S2】等周一首小时的五月相对高价，先撤销后判断，首笔一手，不加仓。  
C. 28 日复看广西主流成交和交货节奏，用来判断新糖压力是否延续。  
D. 回避【B2】追多和欧线末日押注，前者需供应紧张继续扩散，后者定盘太晚。
