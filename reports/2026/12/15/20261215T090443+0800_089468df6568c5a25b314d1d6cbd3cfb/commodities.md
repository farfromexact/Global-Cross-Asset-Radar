# 商品 Radar｜铝锭在去库，为什么二月加工价差还不能买？

北京时间信息截点为 2026 年 12 月 15 日 08:38。使用 [China-Commodities-Engine](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/radar_manifest.json) 提交 `fc1fcf413fd30e74c89f8d3f04248661b12daa00`。日盘为 12 月 14 日，随后夜盘归属 15 日。公开资料于 15 日 08:39—08:54 查阅。

## 1. 一句话结论

**继续空仓。** 铝锭去库，二月铝减两倍氧化铝价差却在等到收复昨结时已不合算。等下一次加工开工与库存同向改善再估价，社库和仓单齐增就取消。

## 2. 数据质量与覆盖数表

[全品种初筛](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/radar_screen.json)用于发现异常。[相邻交易日同代码对照](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/commodity_context.json)和各品种行情支持判断涨跌究竟来自哪段交易，无法证明是谁在加仓。

|来源|本次可核范围|对判断的影响|
|---|---|---|
|[14 日期货与质量](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-001.json)、[字段复核](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/overview.json)|806 份合约，77 个品种，主力有成交 72 个，5 个换月。20 个交易日、80 组结算检查，未解冲突 0，待后值验证 6 组|零成交主力保留在全表，不能按静止价格推算低风险。没有后续昨结的值仍待核|
|[15 日夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-001.json)|500 份有夜盘记录，306 份无夜间交易记录。主力有末值 55/77，最晚 02:30，07:34 生成|最后有成交的已完成五分钟线，未经交易所终盘确认。22 个主力不填零，夜盘持仓未知|
|[14 日期权](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/options_quality/part-001.json)|64 个品种共 458 腿，IV、Delta、Gamma 各有效 359、446、446。361 腿有成交，对应 359、361、361，成交量未知 0|可以核局部行权价，无法推整条曲面和全市场仓位|
|[合约参数](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/contract_meta/part-001.json)及外部调查|14 日 Wind 目录有原始乘数，标准化字段不齐。SMM 铝库存至 14 日，开工调查至 10 日|参数另核交易所和期货公司。库存早于夜盘，不能拿它解释全部隔夜变化|

## 3. 商品仪表盘

下表按板块列出 13 个代表。价格单位按合约报价，金为元/克，银为元/千克，原油为元/桶，欧线为指数点，其余为元/吨。日、五日均为**本合约结算对结算**，五日从 7 日起算。[收盘、昨结、月度持仓及夜盘明细](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/commodity_context.json)配合[五日结算收益](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/radar_screen.json)使用，参见[铜和黄金同合约历史](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/market_state/part-013.json)。持仓为手，先主力后可比月份合计。

|品种及主力|14 日收盘 / 结算|日 / 五日 %|持仓变动|夜盘末值|
|---|---:|---:|---:|---:|
|[铝 AL2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-001.json)|18,860 / 18,975|−2.01 / −6.71|+11,411 / +18,302|18,875|
|[氧化铝 AO2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/market_state/part-012.json)|2,628 / 2,622|−0.30 / +1.35|+2,724 / −2,625|2,632|
|[铜 CU2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-002.json)|91,020 / 91,640|−1.27 / −1.87|+4,242 / +24,960|89,690|
|[金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-003.json)|799.68 / 800.18|−0.50 / −0.36|+1,751 / +8,057|792.06|
|[银 AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-001.json)|10,227 / 10,290|−2.62 / −4.59|−6,930 / −2,486|9,927|
|[原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-005.json)|546.4 / 544.7|−5.02 / −6.84|+6,306 / +4,759|543.3|
|[甲醇 MA703，2027 年 3 月](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-009.json)|3,002 / 3,043|−4.73 / −0.23|+91,990 / −46,762|2,983|
|[乙二醇 EG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/market_state/part-007.json)|4,671 / 4,731|−4.79 / −5.57|+27,549 / +27,685|4,698|
|[螺纹 RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-003.json)|2,938 / 2,950|−1.07 / −2.80|+140,823 / +108,893|2,948|
|[铁矿 I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-006.json)|619 / 625.5|−2.04 / −3.84|+52,682 / +61,436|623.5|
|[碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/market_state/part-010.json)|85,060 / 84,800|+4.28 / +1.31|+4,541 / −18,377|无记录|
|[棕榈油 P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/market_state/part-009.json)|8,918 / 8,872|−0.43 / −0.52|+24,584 / +21,827|8,920|
|[集运欧线 EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/market_state/part-011.json)|3,609 / 3,601.5|+1.69 / +8.74|−1,182 / −97|无记录|

[77 个主力逐行统计](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/radar_screen.json)显示能源化工 26 个品种日结算收益中位数 −3.69%，新能源与材料仅 3 个，+2.84%。收盘对前收为 24 涨、48 跌、5 平，结算对昨结为 13 涨、56 跌、8 平，严格反号 **16/77**。主力持仓增、减、平为 45、27、5，可比月份合计为 33、39、5，严格反号 **26/77**。两组比较均无缺项，各月无新增、退出或缺仓。换月的 EG2702 要连着看，旧主力 EG2701 减 25,715，新主力增 27,549，其他月份仍净增 25,851。

隔夜更容易误读。55 个主力对日收 31 涨、24 跌，对日结 17 涨、37 跌、1 平，13 个严格反号。以实际时序拆分如下。

- [铝与氧化铝，15 日 01:00](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-002.json)。铝从前收 19,225 到日收跌 365，再回 15，夜末对收 +0.08%、对结 −0.53%。氧化铝从 2,626 先涨 2 再涨 4，夜末对收 +0.15%、对结 +0.38%。日收各 −1.90%、+0.08%，氧化铝结算仍跌。其 1 月减 7,999 手，2 月增仓不能代表全曲线。
- [甲醇，14 日 23:00](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-012.json)。3,149 → 3,002 → 2,983，日收 −4.67%，夜末对收 −0.63%、对结 −1.97%。1 月减 143,588 手，主力增仓可以与全月减仓并存。
- [铜，15 日 01:00](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-006.json)。92,180 → 91,020 → 89,690，日收 −1.26%，夜末对收 −1.46%、对结 −2.13%。同刻 2 月报 87,230，1 月对 2 月升水 2,460，日收为 2,490。铜价下行与近端相对紧张并存。12 月末笔在 00:55，不能拼作同步价差。
- [欧线 1 月与 3 月](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-004.json)前收 3,636，日收 −0.74%，结算却涨 1.69%，3 月增 1,070 手。1 月对 3 月收盘升水已达 1,431.5 点，缺同批确定的远期订舱兑现证据，不按一周涨幅追多。

## 4. 当前供需与合约定价的分歧

**铝的关键是提货会不会变成持续排产。** [SMM 12 月 14 日分地区调查及 10 日周调](https://news.smm.cn/keywords/%E9%93%9D%E9%94%AD)显示，铝锭社库 42.60 万吨，比上周一少 1.90 万吨、比上周四少 0.40 万吨，无锡反增 0.10 万吨。6063 铝棒 9.80 万吨，比上周四少 0.30 万吨。上一次下游加工龙头开工率却下降 0.1 个百分点至 61.8%。这能支持阶段补库，尚不支持终端持续放量。

同一时段的[Wind 品种仓单，14 日对 11 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-019.json)显示铝 26,403 → 27,747，氧化铝 192,030 → 192,030，铜 11,280 → 23,195。按各自原生单位列示，未与交易所仓单逐笔核同，也不能跟社会库存直接加减。铜仓单激增同时 1 月仍贵，交割集中注册是很强的竞争解释。若交割后仓单继续累积且 1 月升水仍不松，说明光看注册量不足以判定可流通货源。

[14 日铝与氧化铝逐月收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-001.json)中，1、2、3 月铝为 19,220、18,860、18,800，氧化铝为 2,628、2,628、2,640。[主力筛选记录](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/report/part-019.json)所指的[两份 2 月合约](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-001.json)成交各 406,380 和 147,098 手。每吨铝减去两吨氧化铝的报价差依次为 13,964、13,604、13,520 元。1 月已比 2 月贵 360 元。[夜末 01:00](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-002.json)两者变为 14,004 和 13,611，差距扩大至 393 元。2 月要追到 1 月的水平，若后者不动，要补回近 3%。若靠 1 月跌下来完成收敛，买 2 月并无收益。

## 5. 产业链图

**电解铝与原料。** [电投能源 4 月 9 日披露的评估材料，第 232 页](https://static.cninfo.com.cn/finalpage/2026-04-09/1225086607.pdf#page=233)中的项目 2024 年吨铝耗氧化铝 1.921 吨，预测取 1.92。按此计算，铝减原料的余额从前收 14,183.08 降至日收 13,814.24，夜末 13,821.56 元/吨。要让单位利润保持前收水平，其他成本得少 361.52 元/吨，或在氧化铝 2,632 不变时铝销售均价多兑现同等金额。电力、阳极、长协和库存结转不明，不能把余额直接当利润。即时补库利好现货，只有后续开工回升、铝锭铝棒继续去库才提高远月受益的可信度。

境外有两个容易误判的价格信号。[伦敦金属交易所 12 月 14 日第 26/298 号通知第 5—11 段](https://www.lme.com/-/media/files/news/notices/2026/12/general-updates-26-298--lme-aluminium-amendment-to-lending-rules-backwardation-cap-and-delivery-defe.pdf#page=1)从 15 日起临时将铝隔日逆价差下单上限由前营业日官方现货价的 1% 降到每日 0.5%。在累计期货头寸相对可用库存为 30% 至不足 80% 一档，首月对次月的出借升水上限为首月价的 1.5%。这是特定持仓的借出义务。若伦铝近月升水回落，应先排除规则影响。公告缺精确时刻，无法断言沪铝夜盘已吸收。

另一条是铝材采购成本。[欧委会 8 月 14 日铝业指引第 11、15、26—28 页](https://taxation-customs.ec.europa.eu/document/download/590e983b-c937-41ea-bb9f-810c29e70e1e_en?filename=Guidance+No.+5e+-+Sector-specific+guidance+document+on+aluminium.pdf#page=26)的示例原铝直接排放为 311,000/200,000 = 1.555 吨二氧化碳当量/吨，现行铝证书口径不计购电间接排放。以同一 CN 7601 10 90 编码、实际排放申报、无额外前体或原产碳价抵扣为例，[原铝与纯废铝重熔工艺基准](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32025R2620#page=61)为 1.423 和 0.091，乘[2026 年 97.5% 系数](https://taxation-customs.ec.europa.eu/document/download/3aa2c730-4f1b-4524-8f71-d9cfe4880ac7_en?filename=Guidance+No.+4+-+CBAM+calculation+of+the+free+allocation+adjustment+to+the+number+of+CBAM+certificates+to+be+surrendered.pdf#page=13)及[跨行业修正 100%](https://eur-lex.europa.eu/eli/dec_impl/2026/1862/oj/eng/pdf#page=3)。按[10 月 5 日公布的三季度证书价 82.32 欧元](https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism/price-cbam-certificates_en)做敏感性，原铝负担 13.79 欧元/吨，直接排放低八成的再生铝反为 18.30 欧元。低于 1.555 − (1.423 − 0.091) × 0.975 = **0.2563** 才占优。采购绿电能改变电费，不能单独推出这笔证书节省。没有实际供应商和合同数据，不给沪铝交易加分。

**原油与化工。** [SC2702 与 2703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/futures/part-005.json)日收 546.4、542.4 元/桶，[夜盘 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-020.json)为 543.3、539.3，月差均为 4 元。近端溢价保留，单边下跌未演变为近端独自崩落。[美国能源信息署 12 月 9 日周报](https://ir.eia.gov/wpsr/summary.txt)截至 4 日炼厂利用率 97.7%，汽油、馏分库存各增 440 万、590 万桶。高开工本身就会堆高成品库存。甲醇 1 月减 3 月日收 176 元，夜末 205 元，近月相对走强限制追空。国内煤价、进口到港和装置利润缺同口径核价，不能拿原油跌幅直接套甲醇成本。

**铁矿与钢材。** [12 月 10 日新华财经转引 Mysteel](https://www.cnfin.com/dz-lb/detail/20261210/4507205_1.html)螺纹周产 177.32 万吨，表需 179.19 万吨，相差 1.87 万吨，恰等于社库减少 4.18 减去厂库增加 2.31。表需环比少 16.61 万吨，降幅超过减产 10.52 万吨。若产量不变，再少 1.87 万吨需求便停止去库。矿石五月结算跌幅大于螺纹，可能缓冲钢厂成本，焦炭、配矿和采购滞后尚未对齐，不能给出吨钢利润。

**棕榈油。** [马来西亚棕榈油局 11 月月报](https://bepi.mpob.gov.my/ticker/infoticker.php)显示产量 187.96 万吨，环比降 12.73%，出口 143.11 万吨，降 16.41%，月末库存仍增 2.17% 至 370.12 万吨。按披露增幅倒算，多约 7.86 万吨。其他不变，出口约须多 5.5% 才能消掉本月增量。P2705 日收涨 0.91% 却结算跌 0.43%，[夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/night/part-014.json)对收仅涨 0.02%。出口若未跟上，季节性减产不足以证明国内五月紧缺。

## 6. 统一机会榜

|候选及方向|参考价、期限|五项评分与总分|当前吸引力及行动|
|---|---|---|---|
|多 2 手 AL2702，空 1 手 AO2702|15 日 01:00 各 18,875、2,632，差 13,611，最多五个日盘|总分留空，确认与赔率无交集|有近端补库证据，撤回追涨，只重估|
|多 1 手 AL2702|同刻 18,875，同期限|总分留空，铝单边方向与成本优势未获独立支持|原料若走强，单边相对占优，仍受美元和需求冲击|

按逻辑、赔率、催化、价格、拥挤依次评估。第一项能隔离部分原料风险，逻辑优于裸多。确认后收益不抵风险，下一轮开工调查才是催化，1 月强、2 月弱的定价没有改变。量仓上升无法识别方向。两项只计社会库存这一层方向支持，价格量仓、月差、海外规则及期权均不重复加分，即便后续能打分，维持一层时上限仍是 59。买 AL2701 卖 AL2702 的铝月差已经扩至 395 元，近紧兑现得更多。铜空头遇近月高升水，黄金看涨也需要美元转弱，均未提供更好的独立表达。

## 7. 最多三张完整研究／交易卡

**对二月加工价差的否决来自两条无法同时满足的条件。** 按[沪铝合约](https://www.shfe.com.cn/products/futures/metal/nonferrousmetal/al_f/manual/201909/P020240320684498511385.pdf#page=30)每手 5 吨、每跳 5 元，[氧化铝合约](https://www.shfe.com.cn/products/futures/metal/nonferrousmetal/ao_f/standard_ao_f/202312/t20231205_330053.html)每手 20 吨、每跳 1 元。最小近似组合多 10 吨铝、空 20 吨原料，按 1.92 单耗算，空头比实际需要多 0.8 吨。报价差 X = AL − 2AO，每变 1 元整组变 10 元。按 1.92 精确配比的最小组合为 25 手对 12 手，其规模不适合用来消除这点残差。

|项目|同一组合的检验|
|---|---|
|参考与确认|前收 13,973，日结 13,731，日收 13,604，夜末 13,611。原设想为 15 日日盘同档五分钟收复日结，下一笔同步可成交差（铝卖一减两倍氧化铝买一）仍须至少 13,731，失守即取消。夜末尚未收复，五分钟末值不证明可同时成交|
|目标与止损|乐观目标回前收 13,973，较温和目标 13,800 约修复一半。按当前至前收距离的一半反向设 13,430 止损，均为情景。五个日盘内未达则第五日 14:50 退出，从 15 日起算至 21 日|
|成本及占用|[中信期货 14 日发布的 15 日表](https://www.citicf.com/e-futures/content/000205/827527)两合约特别栏均为公司保证金 19%、限幅 9%。夜末名义 241,390 元，不抵扣占 45,864 元。每腿每次一跳往返共 140，假设手续费 45，按 4% 七天计息 35.18，合计上取 230 元。两跳、手续费 75 及资金成本上取 400|
|失效|开工不升、社库与仓单齐增、任一腿失去流动性或确认时已越过合算价，均不参与。不能先按夜末买入，再拿日盘确认作理由|

按往返 230 元，用 13,611 作假想入场，原料不变、铝涨 360 元时每组赚 3,370 元。若铝涨 360、氧化铝跌 1，价差恰好回到 13,973。按价差恰至目标的理论情景，净赚 3,390、止损净亏 2,040、时间退出价差不变亏 230，净比 1.66，两结果保本胜率 37.57%。若铝涨 100、氧化铝涨 60，分腿为 +1,000、−1,200，合计仍亏 430。到 13,800 仅赚 1,660，比值降为 0.81。若总成本超过 362 元，连乐观目标也低于主观要求的 1.5 倍。

设总成本为 K，目标为 T，则须有 13,430 < X ≤ (T + 1.5 × 13,430) / 2.5 − K/10。乐观目标下，正常与压力成本上界为 13,624.2 和 13,607.2，均低于确认值 **13,731**。固定 AO 为 2,632，正常成本下 AL 按跳动最大 18,885，确认至少 18,995。即使能在确认点成交，目标净赚 2,190，计划亏 3,240，比值 0.68，保本胜率 59.67%。目标至少要抬到 14,240 才合算，暂无依据。直接撤回交易。等待开工和库存同时改善后要重新估价。

同一时期，1 手铝若按相同的上涨 360、下跌 180、平盘，假设总成本 90 元，分别 +1,710、−990、−90 元，约半组风险。若原料涨 60，它避免空腿损失，却承担全部金属方向风险，没有独立理由押注全面反弹。两者均输给不承担这次事件风险的空仓基准。

极端情况下，从两腿昨结分别按铝跌、原料涨 9% 估算，夜末入场含 230 元约亏 20,827 元。次日假设各再反向 12% 扩板，约亏 48,407 元，超过起始保证金。次日幅度只作压力假设，忽略取整和结算路径，失去流动性还会造成单腿敞口与追保。两腿[目录最后交易日均为 2027 年 2 月 15 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/contract_meta/part-001.json)，本情景不展期、不进交割。

## 8. 商品期权专项

[AL2702 期权 14 日明细](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/options_SHFE_AL/part-001.json)仅 2027 年 1 月 25 日到期的 14 腿，12 腿有成交。19,000 购、沽收 478、618 元，结 558、583，Wind IV 20.88%、20.89%，高于[标的同合约二十日结算实现波动 18.02%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/market_state/part-012.json)。19,900 购 Delta 0.2227 合格，17,500 沽 −0.1935、18,200 沽 −0.3161 均超出容差，不报标准 RR25。[氧化铝](https://github.com/farfromexact/China-Commodities-Engine/blob/fc1fcf413fd30e74c89f8d3f04248661b12daa00/data/chat/options_SHFE_AO/part-001.json)同到期仅四腿，2,600 购沽 IV 16.64%、16.20%。无法据此比较期限结构。

按 14 日收盘 18,860 校准 19,000 看涨，用 Black-76 欧式近似美式，假设利率 1.5%、42 天，反解 IV 21.32%，与供应商字段分开。七天后按余 35 天、每吨往返成本假定 12 元计（14 日 14:59:58 该腿历史买卖 470/479，另留 3 元给费用和滑点），标的涨 2% 且降波 3 个点、持平同波、跌 2% 且升波 3 个点，每手分别约 +353、−295、−744 元。只涨 1% 且降波仍亏 177。到期另算，每吨为 max(铝价−19,000, 0)−490，保本 19,490。夜末已移到 18,875，不能沿用旧权利金成交。看涨对冲不了原料，单卖波动又承担跳空，暂不替换期货。

## 9. 下一合法交易窗口风险地图

[上期所 2026 年休市安排](https://www.shfe.com.cn/services/calenderandholidays/holiday/)和[连续交易时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)下，12 月 15 日周二沪铝、氧化铝 01:00 夜间时段已结束，下一段北京时间 09:00 开始，10:15 休息，10:30 复市，下午 13:30—15:00。当天 21:00 开始的下一夜归属 16 日。开盘若只有远月跳涨，优先检查期限结构和两腿深度。伦敦借出规则改变可能压缩海外近端升水，不能机械换算沪铝。美盘原油结算与国内夜末并非同一时刻，汇率、运费和油种也未对齐。

## 10. 未来24小时／7天事件

- [国家统计局 2026 年发布日程](https://www.stats.gov.cn/xw/tjxw/tzgg/202512/t20251224_1962137.html)列 15 日 10:00 公布 11 月经济运行情况。看地产施工、工业生产和投资能否同时支持用材需求。仅产量强会提高库存风险。
- [美国劳工统计局](https://www.bls.gov/schedule/2026/12_sched.htm)15 日 21:30 公布 PPI，已在国内下一夜盘内。若核心价格偏强、美元上行，铝和贵金属可能同步承压。16 日 23:30 看 [EIA 周度数据](https://www.eia.gov/petroleum/supply/weekly/schedule.php)，高开工下成品油反而明显去库才足以挑战炼化走弱判断。
- 本周余下时间复核铝锭、铝棒、加工开工和钢厂库存，海外关注伦铝借出新规落地。棕榈油看出口能否弥补当前约 7.86 万吨增量，欧线看实际出运与订舱兑现。调查与运价的新值和发布时间均不预填。

## 11. 最终行动四行

A. 继续空仓，铝的近期提货改善不足以支撑二月远端补涨。

B. 多 AL2702 空 AO2702 的原确认条件已撤回，只有开工回升且锭棒继续去库才按第 7 章重新估价。

C. 先看 15 日 10:00 的用材需求，再看下一轮开工和库存，社库与仓单齐增就取消。

D. 回避追买 AL2702 和按甲醇主力增仓追空，前者有宏观敞口，后者当日主力未切换，但 1 月减仓与 3 月增仓并存。

