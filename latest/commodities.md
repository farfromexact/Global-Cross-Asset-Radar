# 商品 Radar｜甲醇结算领涨，为什么收盘后不追多

北京时间信息截点为 2026-12-12 22:57。采用 [China-Commodities-Engine 固定版 a4914369983c7700cd5045065bd28ee6ffd5ea1e](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/radar_manifest.json)，日盘为 12 月 11 日，周五晚至周六凌晨的交易计入 12 月 14 日。公开资料于 12 月 12 日 22:59—23:11 回查，仅使用截点前已发布内容。

## 1. 一句话结论

**继续空仓。** 甲醇 MA703 结算领涨，收盘和夜盘却都下跌，港口去库又集中在华南。周一只在三月合约反弹失败且近月升水回落时考虑做空，近端再紧就放弃。[价格及月份](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_context.json) · [隆众资讯，12 月 9 日](https://finance.eastmoney.com/a/202612093951069522.html)

## 2. 数据质量与覆盖数表

| 范围 | 本期可用证据 | 判断边界 |
|---|---|---|
| [日盘与历史](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/radar_screen.json) | 77 个品种、806 份期货，逐行检查六组产品、4 个主力换月标记和 10 个曲线换对标记。各用当前合约自身的历史 | 20 日窗口截至 12 月 11 日，5 个主力当天零成交，结算持平不能视作供需均衡 |
| [分月持仓](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_context.json) | [10 日快照](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/snapshots/2026-12-10.json)和 11 日 806 个合约均可配对，无进出和持仓缺项 | 匹配的是合约，不跟踪同一交易人的移仓 |
| [夜盘记录](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-001.json) | 806 份中 526 份有成交记录，280 份标记无夜盘成交。77 个主力中 55 个有末值 | 采用最后一根有成交的完整五分钟线，最晚 12 日 02:30。无夜盘持仓，不推断开平仓 |
| [结算复核](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/field_quality/part-001.json) | [期货字段](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-021.json)更新至 12 日 10:50。11 日期货 806 份有结算，尚无下一交易日昨结反核。商品期权 428 份有结算、38 份缺失 | 待核不同于错价，原始零结算不参与定价 |
| [商品期权](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/options_quality/part-001.json) | 11 日 64 品种、466 份样本中，IV、Delta、Gamma 有效数依次 381、438、439。有成交的 381 份三者均为 381，成交量未知 0 份 | 每品种仅抽样一个系列，不能构造期限结构或认定全市场对冲方向 |

港口、产量、海外库存来自各机构发布，按各自观测期使用。仓单不能代替社会库存，供应商基差缺少交货条款时不作交易信号。

## 3. 商品仪表盘

**最有用的变化是收盘表现比结算排名弱得多。**[全表](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/radar_screen.json)按结算比前结算为 30 涨、40 跌、7 平，按同月收盘比前收为 12 涨、59 跌、6 平。30 个结算上涨的品种里有 22 个收盘低于前收。按仓库含集运欧线的能化组，26 个里结算涨 16 个，收盘却跌 23 个。有夜盘末值的 23 个里，20 个低于当日日收。即使剔除集运、零成交的动力煤和组内两个换月主力，剩余 22 个里仍有 21 个收盘下跌，夜盘可比的 21 个里有 18 个低于当日日收（其中 17 个日收本就低于前收）。全市场可比夜盘则为 33 跌、21 涨、1 平。[同月两套基准及夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_context.json)

下表为 11 日结算和收盘，日、五日均按同合约结算比较。除注明外，单位为元/吨。持仓为该月较 10 日增减，单位为手。合约链接指向日盘原始行。结算收益见[甲醇、苹果](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/report/part-016.json)、[大商所](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/report/part-018.json)、[能源中心及金属](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/report/part-019.json)与[钢材](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/report/part-020.json)。

| 品种及月份 | 结算 / 收盘 | 日 / 五日 | 该月增减仓 |
|---|---:|---:|---:|
| 甲醇 [MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-009.json) | 3194 / 3149 | +2.50% / +3.07% | +76,045 |
| 原油 [SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-005.json)，元/桶 | 573.5 / 558.2 | −1.24% / −3.92% | +4,672 |
| 苯乙烯 [EB2701](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-005.json) | 8799 / 8621 | +0.42% / +1.75% | −43,615 |
| 丁二烯橡胶 [BR2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-002.json) | 16600 / 16265 | +1.87% / +7.34% | +5,048 |
| 铝 [AL2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-001.json) | 19365 / 19225 | −2.20% / −6.06% | +19,662 |
| 氧化铝 [AO2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-001.json) | 2630 / 2626 | +0.84% / +0.08% | +7,595 |
| 白银 [AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-001.json)，元/千克 | 10567 / 10199 | −3.44% / −2.40% | +8,474 |
| 钯 [PD2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-011.json)，元/克 | 210.95 / 213.45 | −5.64% / −7.15% | −571 |
| 铂 [PT2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-012.json)，元/克 | 314.60 / 317.25 | −5.21% / −3.47% | −100 |
| 碳酸锂 [LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-011.json) | 81320 / 83720 | −2.09% / −3.76% | +11,112 |
| 铁矿石 [I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-006.json) | 638.5 / 633.5 | −1.08% / −2.67% | +43,461 |
| 螺纹钢 [RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-003.json) | 2982 / 2969 | −0.93% / −2.52% | +75,832 |
| 棕榈油 [P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-007.json) | 8910 / 8838 | +1.63% / +0.25% | −16,197 |
| 苹果 [AP705](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-008.json) | 4812 / 4817 | +0.12% / −7.28% | +7,988 |
| 集运欧线 [EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-004.json)，点 | 3541.5 / 3636 | +2.40% / +4.89% | +796 |

[苯乙烯](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-006.json)和[丁二烯橡胶](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-004.json)23:00 分别为 8359、15955，较日收跌 3.04%、1.91%，周内强势不足以抵御当晚能化重估。白银[夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-001.json)反弹到 10339，仍低于结算。铂钯无对应夜盘末值，不能照搬白银反弹去抄底。锂五月增仓但各月合计减 5,508 手，等仓单与远月同步验证。苹果五日跌幅和棕榈油单日涨幅均突出，缺可比交割果率和出口增量支持，不做方向外推。

## 4. 当前供需与合约定价的分歧

**甲醇要分清三个问题。港口哪里缺货，哪个月份相对更弱，最新价格离前低还有多远。** [隆众资讯 12 月 9 日发布，东方财富转载](https://finance.eastmoney.com/a/202612093951069522.html)显示，样本港库降 1.77 万吨至 61 万吨。华南减少 2.32 万吨，华东却增加 0.55 万吨。若剔除华南去库，港口样本就会转为累库。江苏局部提货改善仍是空头需要尊重的反证。

[隆众资讯 12 月 11 日周评，新浪转载](https://finance.sina.com.cn/money/future/roll/2026-12-11/doc-inkcufxm4876826.shtml)报国内周产 210.87 万吨、产能利用率 91.47%，华东甲醇制烯烃（MTO）亏损，北方雨雪抬升汽运成本。同一周评估计周进口仅 8.1 万吨，环比降 48.08%，这是做空面临的主要反证。它与 9 日港库报告的显性外轮 8.01 万吨统计范围未必相同，两者不相加。产地供应充足与沿海到货紧张可以同时发生。[太仓 12 月 10 日报价](https://qhweb.eastmoney.com/news/202612113953034764.html)为 3685 元/吨（隆众 11 日晨报），只说明沿海货源昂贵。与周五夜盘月份、时点和交货条件不同，不能相减当套利空间。

| 甲醇两腿价差，元/吨 | 10 日结算 | 11 日结算 | 11 日收盘 | 11 日 23:00 |
|---|---:|---:|---:|---:|
| MA701 − MA703 | 213 | 155 | 179 | 196 |
| MA703 − MA705 | 205 | 247 | 253 | 223 |
| MA701 − MA705 | 418 | 402 | 432 | 419 |

由[一月](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-008.json)、[三月和五月](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-009.json)、[同刻夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-012.json)逐腿相减。23:00 三个月分别为 3253、3057、2834。日收至夜末，一三走阔 17 元、三五收窄 30 元，一五反而收窄 13 元。**三月相对两边更弱，整条曲线没有一起变紧。** MA612 日成交仅 43 手，其对一月的结算升水不代表三月能获得同等支撑。

[MA703 日夜原件](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-012.json)显示夜盘 24 根五分钟线全部有成交，合计 1,055,225 手，开 3115、高 3124、低 3029、末 3057。连最高价都低于日收，排除单笔尾价造成整段下跌的解释。日收 3149 较前收 3180 跌 0.97%，夜末又跌 2.92%，相对日结 3194 跌 4.29%，后两数不能叠加。

[同月核对](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_context.json)显示三月主力未切换，持仓增 76,045 手，但一月减 114,821 手，12 个月从 2,352,346 降至 2,308,391 手，净减 43,955 手。移仓足以解释相当部分单月增量，也可能有新仓，无法由净数辨别具体交易者。若到港持续偏少且华东转去库、三五重回 253 以上，就要撤回三月相对疲弱的判断。

## 5. 产业链图

**煤制甲醇 → 港口 → 烯烃。** 高开工让内地有货可运，运价上升拖慢套利，沿海采购成本先由下游毛利吸收。[11 日仓单记录](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_details/part-003.json)与前次同为 4,988 个原始计量单位，缺少分库变化，不能替代港口样本。[郑商所 2024 年 2 月 6 日业务细则](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207154824122.pdf)规定非通用仓单、基准库汽车板含税交货，货到指定地点前费用由注册人负担。[2026 年 11 月 6 日新版](https://www.czce.com.cn/cn/content_file/flfg/zcjywgz/pzxz/2026/11/c82b1ca79d25459bb3536cf5693c6a22.pdf)适用于 2711 及以后月份。运力恢复可能先压低沿海溢价，若运输持续受限且装置提高采购，则三月空头承担补库挤压。

**原油 → 炼厂 → 化工品。** [IEA 12 月 11 日月报](https://www.iea.org/reports/oil-market-report-december-2026)中，11 月全球可观察库存减少 3800 万桶，水上减少 9500 万桶，陆上反增 5700 万桶，但陆上仍比战前低 4.19 亿桶。同期供给月降约 230 万桶/日，炼厂加工量增 140 万桶/日，欧洲和新加坡汽油裂解价差转负。炼厂多加工并不等于终端能消化，成品利润压力会反过来压制采购。[美国 EIA 12 月 9 日数据](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=W&n=PET&s=WCESTUS1)显示截至 4 日商业原油周增 236.1 万桶，时间和范围不同，不再叠加到全球变化里。

国内 SC2701 减 SC2702 从[收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-005.json)的 569.2−558.2＝11.0 走到[02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-020.json)的 559.8−547.6＝12.2 元/桶。二月较收跌 1.90%、较结跌 4.52%，一月却相对抗跌。近月实货约束限制追空，油价下跌为聚烯烃替代路线降本，会进一步削弱外购甲醇的支付能力。运费与原料供给各异，不据此断言甲醇与油价由同一事件驱动。

**氧化铝 → 电解铝。** [二月铝与氧化铝夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-002.json)01:00 分别为 18965、2629 元/吨，较日收 −1.35%、+0.11%。按固定耗用量，销售端跌价同时原料反升，压缩未锁价冶炼利润。但[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_details/part-001.json)铝由 26552 降至 26403，氧化铝从 191728 增至 192030，仅看各自方向恰好反向。若近端铝持续去库，成品价格可能回升。未核实电价、长协及实际单耗，直接做空铝、多氧化铝难复制企业利润。

**铁矿 → 钢厂 → 螺纹。** [东亚期货 12 月 11 日周报转引钢联样本](https://www.eafutures.com/storage/file/20261211/b3fd434050cc4163f733aa8f37888c03.pdf)显示 247 家钢厂日均铁水周增 1.62 至 226.80 万吨，螺纹厂库增 2.31 万吨。复产先支撑矿耗，成材出货决定能否持续。[铁矿](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-009.json)与[螺纹](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-018.json)23:00 分别为 635.5 和 2962 元/吨，较收 +0.32%、−0.24%。若厂库继续增加，利润约束可能促使钢厂减产，不能直接外推矿强钢弱。

**集运欧线 → 运价兑现。** [上海航交所 12 月 7 日欧洲航线结算运价指数](https://www.sse.net.cn/index/scfisTrace)为 2268.80 点，较 11 月 30 日涨 3.56%。[EC2701 与 EC2703](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-004.json)结算相差 1435.5 点，一月已反映较强的短期运力或装运压力。周度指数与一月交割窗口不同，不能把两者之差当作可收取的贴水。若后续提价未进入实际结算，追多一月将面对预期回落。

## 6. 统一机会榜

本期只保留一个能把产业判断和可承受价差联系起来的方向。分项上限依次为 25、25、20、15、15，评价最近参考价的研究优先级。

| 排位与工具 | 参考价、时点及期限 | 逻辑 | 赔率 | 催化 | 价格 | 拥挤 | 总分 | 当前行动 |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 · 反弹失败后空甲醇 MA703（2027 年 3 月） | [11 日 23:00 末值](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-012.json) 3057 元/吨，最多 3 个交易日 | 18 | 7 | 11 | 6 | 9 | 51 | 不追空，等待第 7 章条件 |

两层证据偏空。第一层是三月跌破日盘低点并弱于一月和五月，第二层是华东累库叠加下游利润压力。月差在此用来辨别同一次价格冲击，不能再给一层支持。油价只作背景，期权不支持方向。供应仍受运输制约，下次港库可能更新但时间未定。持仓有移仓干扰，夜末离低点仅 28 元，主要扣在赔率和价格。

若第 7 章条件全满足，以 3100 重新衡量为 19、18、11、10、10，合计 68，仍属观察级。较高入场价改善空间，近月溢价回落缓和挤压风险，尚不能证明供需已转宽。原油仍有近月支撑，直接空一月甲醇更暴露于交割约束，空三月多五月则要支付两腿成本，且三五价差已缩 30 元。三者都没有胜过等待。

## 7. 最多三张完整研究／交易卡

**甲醇 MA703 反弹失败空，先看支撑来自哪里。** 夜价已回到[12 月 7—9 日结算区间](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-002.json) 3050—3071，弱势延续与沿海买盘托底均说得通。更可信的基准是这一带先反复。直接在 3057 承担跳空，跌到 3011 净赚 370—420 元/手，反抽到 3150 净亏 970—1020 元/手。继续空仓盈亏为零，也保留等待反弹的选择。

| 要素 | 本期条件，价格均为元/吨 |
|---|---|
| 工具与窗口 | 仅 12 月 14 日日盘观察，MA703 空 1 手，10 吨，最小变动 1 元/吨，参数依据见[郑商所细则](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207154824122.pdf) |
| 先后顺序 | 先反弹至 3116—3124（10 日结算至夜盘高），再回落至 3100—3110，且同时可比的 MA701−MA703 不高于 179、MA703−MA705 不高于 223，才考虑卖出。按不利端 3100 估算 |
| 放弃与失效 | 先上破 3124、未反弹即下破 3029、条件未齐或错过区间，均取消。入场后触及 3150（11 日收盘上方一跳）即退出。若一三回到 196 以上且三五回到 253 以上，或确认到港骤减并出现华东去库，提前退出 |
| 目标与时限 | 3011 对应 12 月 1 日结算，须再破夜低。触及退出，否则最晚 16 日日盘收市前平仓，不展期、不进入交割 |

[11 月 9 日合约参数](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/contract_meta/part-010.json)已经滞后。[CEC 12 月 11 日交易参数转录](https://chinaexchangecirculars.com/zh/parameters/czce/ma/)列一般保证金 7%、限幅 6%、开平各万一。其三月持仓比 Wind 多 2 手，量仓统一取 Wind，不拼接。14 日有效标准、指令限制及可成交深度须再核，未核前仅作条件研究。按 3194 日结算，保证金约 2236 元/手，经纪商可加收。正常往返预算 40—90 元/手，含约 6 元交易所费用、双边合计 2—6 跳滑点及约 14—24 元佣金、资金成本等预留。

| 自 3100 卖出后先发生的情形 | 每手净损益 |
|---|---:|
| 顺利，下破夜低后在 3011 回补 | +800 至 +850 元 |
| 僵持，16 日在 3100 附近按原价平 | −90 至 −40 元 |
| 失败，反抽至 3150 且正常止损 | −590 至 −540 元 |

盈亏平衡买回价为 3091—3096，按实际费用确定。上述情景互斥，提前退出按实际价格重算。若受运输中断冲击封板，以 3194 为基数机械上浮 6%，一板约亏 2856 元/手。假设首板结算在高位、第二日扩大至 9%，两板约亏 5903 元/手，均未计费用和取整。若第一板后保证金升至 15%，占用约 5078 元/手，另有盯市亏损。以上为压力假设，实际规则和结算可变，无法平仓时损失可继续扩大。

## 8. 商品期权专项

**甲醇期权暂时不能为期货方案锁定风险。** [MA703 样本](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/options_CZCE_MA/part-001.json)中 8 份有 6 份成交。以日结 3194 最近的 3200 档为例，Wind 认购、认沽 IV 分别为 34.31%、34.12%，均值约 34.22%。[同月 20 个结算收益](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-002.json)样本标准差乘 √252 为 27.98%。最接近 −0.25 的认沽 Delta 为 −0.1887，距离 0.0613 超过 0.05，不报标准偏斜。更关键的是，样本到期日写为 2027 年 2 月 11 日，落在[国务院办公厅 11 月 5 日公布的 2 月 5—13 日春节假期](https://www.zhangye.gov.cn/zyszfxxgk/zfwj_5652/zfwj/aztfl_8925/zhzw_8927/202611/t20261116_1607507.html)内。未核得交易所调整后的日期，不能沿用该剩余期限给期权估价，也不能靠两种波动率之差卖波动。

原油能较清楚地展示方向判断与权利金的冲突。[SC2702 日终抽样](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/options_INE_SC/part-001.json)有 10 份、9 份成交。按结算 573.5 最近的 570 档，认购、认沽 IV 均值 41.72%，[同月 20 日实现波动](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-012.json)为 31.99%。610 购与 520 沽的 Delta 为 +0.2678、−0.2704，两翼均合格，购减沽 IV 为 43.05%−43.07%＝−0.02 个百分点。该期限样本没有明显看跌倾斜。夜末标的已降至 547.6，日盘平值和两翼不能照搬。

**以 SC2702P550 测试买入保护的成本。** 日收 24.15 元/桶、结算 21.95，两者都早于夜盘跌势。按[上海国际能源交易中心 2021 年 6 月原油期权合约](https://www.ine.cn/upload/20210611/1623405556554.pdf)，每手 1000 桶、美式行权。按样本 2027 年 1 月 13 日到期，与一月倒数第 13 个常规交易日相符。以 547.6、该档日盘 IV 42.16%、剩余 32 日，采用 1200 步期货美式二叉树、年利率假设 1.5%，得到约 28.50 元/桶的理论参考。下表为 12 月 16 日剩余 28 日时的模型价值，非市场报价。

| 退出标的，元/桶 | IV 降至 32% | 维持 42.16% | 升至 52% |
|---|---:|---:|---:|
| 520 | 37.53 | 42.69 | 47.96 |
| 547.6 | 20.60 | 26.75 | 32.69 |
| 575 | 9.82 | 15.55 | 21.30 |

假设总成本另加 1—3 元/桶（双边价差、滑点、费用及持有成本），净损益等于表值减实际权利金和成本再乘 1000。若按理论价 28.50 买入，若标的平盘、事件消退使 IV 降至 32%，约亏 8900—10900 元/手。即便跌至 520，若波动回落，支付的权利金加成本仍须低于 37.53 才盈利。到期每桶毛支付为 max(550−到期标的价，0)，与中途估值分开。行权转成期货后另有保证金风险。没有可确认的事件幅度和同步报价，暂不买入，也不裸卖以承受跳空。

## 9. 下一合法交易窗口风险地图

[郑商所 2025 年 12 月 17 日休市通知转载](https://info.texnet.com.cn/detail-1062304.html)、[能源中心休市安排](https://www.ine.cn/services/calenderandholidays/holiday/)及当批交易日历对应的下一窗口为 **12 月 14 日周一 09:00**，甲醇和原油接续已发生的夜盘。甲醇 23:00 已停止交易，原油继续至次日 02:30。两者不能视为同刻定价。

[新华社 12 月 12 日 04:35 收盘报道](https://www3.xinhuanet.com/20261212/54cf862f174547bf8ada2ab1c5fb7437/c.html)给出的 11 日纽约一月原油为 77.20 美元/桶，跌 5.75%，布伦特二月为 84.77 美元/桶，跌 6.00%。[路透 11 日报道](https://www.reuters.com/world/middle-east/oil-falls-after-us-house-vote-curb-iran-war-netanyahu-ouster-2026-12-11/)列出降温预期及需求担忧。海外整日变动与国内夜盘部分重叠，不能把跌幅再扣一遍。没有同步汇率、品级和运费，无法由布伦特直接推出 SC 开盘价。若政策逆转或运输中断造成跳空，第 7 章条件不成立就不追。

## 10. 未来24小时／7天事件

| 北京时间 | 可能改变行动的结果 |
|---|---|
| 至 13 日 22:57 | 观察海湾装运中断、国内雨雪封路和运费。仅有政治表态不足以确认供货恢复，若有实际运输中断则暂停空头计划 |
| 14 日 09:30、15 日 10:00 | [国家统计局 2026 发布安排](https://www.stats.gov.cn/sj/fbrc/bnxxfb/)列上旬生产资料价格和 11 月工业、能源、地产数据。若化工价格强且终端改善，削弱需求疲弱解释。旬均价不能匹配周五时点基差 |
| 14 日内 | [上海航交所 2025 年 12 月 5 日公告](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)安排更新欧线指数。若较 2268.80 回落，削弱一月高溢价依据。同日为按郑商所第十个交易日规则推算的 MA612 最后交易日，避开临近交割的异常价差 |
| 16 日前后 | 按隆众周频留意华东库存和外轮到港，具体发布时间未确认。华东转降且到港持续受阻比全国单独去库更不利于空头 |
| 16 日 23:30 | [EIA 周报日程](https://www.eia.gov/petroleum/supply/weekly/schedule.php)为美国东部周三 10:30。若商业原油去库且成品同降、近端升水仍扩，降低油价下跌延续判断。不为等待数据延长甲醇持仓 |

## 11. 最终行动四行

A. **继续空仓**，MA703 夜末 3057 离低点近，沿海供应又有反向风险。  
B. 榜 1 只在 14 日日盘反弹失败且两段月差满足第 7 章时考虑空 MA703，缺一则放弃。  
C. 观察 16 日前后华东库存与到港，若同步转紧则撤销空头假设。  
D. 回避交割月 MA612、期限有疑问的甲醇期权，以及把国外整日跌幅重复计入的 SC2702 追空。
