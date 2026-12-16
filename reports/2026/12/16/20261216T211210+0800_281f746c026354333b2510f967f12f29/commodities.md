# 商品 Radar｜欧线涨价要兑现多少，才撑得住 12 月合约？

北京时间截点：2026-12-16 20:53。商品仓 China-Commodities-Engine 固定提交 `e4e3016ed2a8233a3b17f0cf1741eb74505e3550`（16:37:57）。公开资料于北京时间 20:56–21:06 回查，只取截点前已发布的信息，不含今晚新盘。

## 1. 一句话结论

**继续空仓。** [欧线首期定盘](https://www.sse.net.cn/index/scfisTrace)已知，但 [EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-004.json) 空头要在末次定盘前就等到大部分溢价消失；12 月 21 日只重算，不凭一个偏弱读数开仓。

## 2. 数据质量与覆盖数表

能看清涨跌和换月，却不能把一个月的流动性或另一个月的交割价借过来。

|范围|能确认的事实|判断边界|
|---|---|---|
|[12 月 16 日日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/radar_screen.json)、[合约明细](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/index.json)|15:00 收市，16:31 期货、16:37 汇总；77 个品种、806 份合约，按同一合约算收益。黑色建材 10、有色贵金属 14、能源化工含航运 26、新能源 3、农牧油脂 14、软商品等 10|7 个主力变更，13 组近次配对变化；5 日比较不是连主收益|
|[相邻交易日](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/commodity_context.json)、[15 日修订快照](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/snapshots/2026-12-15.json)|20 增、20 退；786 个共同合约的昨结和持仓增量均对上。15 日 17:01:44 版本 PS2704、LC2705 有原始零值标记，但有效结算已是 32,170、84,720|[字段核验](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/field_quality/part-001.json)中 16 日结算没有下一日昨结可比，不等于缺失；不把修订值倒填到当时盘中|
|[归 16 日夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-001.json)|15 日晚至 16 日凌晨，08:19 汇总；513 份有成交、293 份记无夜间成交；主力 55 个有价、22 个无价|用最后有成交的已完成 5 分钟线，不称官方夜收；无夜间持仓，不分解多空|
|[期权抽样](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_quality/part-001.json)|16 日 16:32；64/64 个计划品种，452 份均有源日，有成交 339、零成交 113、成交量未知 0|有报价不等于同步，且 54 份的到期日有疑，见第 8 章|
|产业和海外|12 月 14 日离港结算指数、11 日订舱与硅料周度资料、11 月马棕月报、12 月美国能源展望|下文分别标明，预报不是实绩，报价不是交割价|

## 3. 商品仪表盘

新能源三项结算齐涨，持仓方向却分裂：多晶硅各月合计增仓，工业硅反而大减。以下是 16 日主力，价格为人民币元/吨，黄金元/克、原油元/桶、集运指数点；收涨对前收，结涨对昨结，5 日对 12 月 9 日同月结算。持仓变化单位手，末列为主力 / 两日共有月份合计。[收盘与持仓](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/commodity_context.json)；[五日算法](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-001.json)及[同月历史](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-010.json)。

|板块／品种|合约|收 / 结|收涨 %|结涨 %|5 日结涨 %|持仓变化|
|---|---|---:|---:|---:|---:|---:|
|航运 欧线|[EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-011.json)|3749 / 3700.5|2.08|1.54|9.37|−21 / +925|
|能源 原油|[SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-005.json)|538.8 / 534.7|−1.23|−1.67|−7.75|+2202 / +801|
|燃料油|[FU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-013.json)|3439 / 3408|−1.49|−2.41|−11.09|+7967 / +1181|
|化工 苯乙烯|[EB2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-007.json)|8417 / 8359|0.86|0.92|−2.92|+14781 / +7156|
|新能源 多晶硅|[PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-011.json)|33460 / 33735|3.59|4.86|10.62|+16086 / +22587|
|碳酸锂|LC2705|89220 / 88020|4.77|3.90|5.19|+23413 / +5440|
|工业硅|[SI2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-012.json)|8415 / 8365|2.12|2.20|0.36|−34188 / −88283|
|黑色 焦煤|[JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-006.json)|1384 / 1373.5|1.95|2.39|2.01|+37545 / −759|
|螺纹钢|[RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-014.json)|2961 / 2963|0.41|0.75|−1.95|−24114 / −45996|
|有色 铜|[CU2701](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-002.json)|91500 / 90700|1.67|1.13|−3.24|−10170 / −13036|
|贵金属 黄金|[AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-001.json)|796.96 / 798.28|−0.21|0.31|−1.52|−3707 / −301|
|油脂 棕榈油|[P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-007.json)|9058 / 8945|1.86|0.81|3.76|+40575 / +37846|
|豆油|[Y2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-008.json)|8186 / 8148|−0.13|−1.01|−1.15|+26952 / +15861|
|特色农品 红枣|[CJ705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/report/part-016.json)|5180 / 5180|−1.05|−1.99|−6.41|+9844 / +15837|

[逐品种复算](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/commodity_context.json)：收盘口径 45 涨、27 跌、5 平，结算 51 涨、19 跌、7 平；严格反号 13/77，至少一项为零 7、缺失 0。主力持仓 49 增、23 减、5 平，可比月合计 35 增、37 减、5 平；反号 22/77，含零 5、缺失 0。苯乙烯原主力 EB2701 减 4,298 手；焦煤虽没换主，JM2701 减 43,760 手，不能把五月增仓当成全市场新多。欧线增量有 901 手在三月，不在一月。

夜盘把方向改写了几次。下表为前收 → 夜末 → 日收，括号为两段增量，最后一列是夜末相对前收 / 前结。时间为北京当地日期。

|合约与夜末时点|价格路径|夜末变化 %|
|---|---|---:|
|[SC2702，16 日 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-020.json)|545.5 → 527.6 → 538.8（−17.9、+11.2）|−3.28 / −2.98|
|[AU2702，16 日 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-003.json)|798.66 → 803.36 → 796.96（+4.70、−6.40）|+0.59 / +0.95|
|[JM2705，15 日 23:00](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-010.json)|1357.5 → 1358.5 → 1384（+1、+25.5）|+0.07 / +1.27|
|[EB2702，15 日 23:00](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-006.json)|8345 → 8309 → 8417（−36、+108）|−0.43 / +0.31|

黄金夜涨日吐，结算上涨掩盖收盘下跌；苯乙烯连夜盘的涨跌方向都取决于参照。原油两个基准均跌，但多数跌幅已在日盘收复。

## 4. 当前供需与合约定价的分歧

**12 月空头赌的是涨价兑现不够快，而不是运费下跌。** [上期能源标准合约（2 月 10 日）](https://www.shfe.com.cn/regulation/ineregulation/businessmethods/others/202308/t20230811_800624.html)、[交割细则第 218 条（7 月 25 日版）](https://www.shfe.com.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)与[上海航交所发布日历（2025 年 12 月 5 日）](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)确定，正常发布下 EC2612 于 12 月 28 日现金交割，按当日及之前两次指数的均值。[编制说明](https://en.sse.net.cn/indices/intro_scfistt.htm)按上海**实际离港**周采样，周一 15:05 发布。

- [EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-004.json) 16 日收、结均 2,834 点；[12 月 14 日实值](https://www.sse.net.cn/index/scfisTrace) 2,497。设 21 日公布 X（14–20 日离港）、28 日公布 Y（21–27 日离港）。交割锚 F＝(2,497＋X＋Y)/3。忽略成本与风险溢价，X＋Y 须达 6,005，平均 **3,002.5**；等速路径每周要涨 12.94%。按最近一周 2,497/2,268.80 的未取整比例连涨两期，F 仅 2,756.57，但这不是预测。
- **转化速度不稳定。** [上航交所周报 12 月 4 日](https://finance.sina.com.cn/roll/2026-12-05/doc-inkazwav4784797.shtml)和[11 日](https://finance.sina.com.cn/roll/2026-12-12/doc-inkcvtyv5949457.shtml)（新浪次日转载）：欧线 20/40 尺即期运价周增分别 7.7%/8.5%、13.2%/15.9%；紧接的周一结算指数从 2,190.87 到 2,268.80 再到 2,497，周增 3.56%、10.06%。结算涨幅与同周两种订舱涨幅的比值从 42%–46% 跳到 63%–76%。船期和箱型不同，不是固定传导系数。
- **反证：提价覆盖末周。** MSC 远东至北欧 20/40 尺公告价从[11 月 11 日公布、12 月1–14 日](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-nwc-mediterranean-and-black-sea)的 3,220/4,600 美元升至[11 月 25 日公布、12 月 15–31 日](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-north-europe-mediterranean-and-black-sea)的 3,920/5,600 美元，均涨 21.74%。X 跨越生效日，Y 整周覆盖。只作比例压力：若 Y 比 2,497 高同样幅度，即 3,039.83，而不是在 X 上再涨一遍，则 X 为 2,700–2,730 时 F 为 2,745.61–2,755.61。即使无退出溢价，目标 2,750 也要求 X≤2,713.17。单家挂牌不等于提单；[Drewry 12 月 10 日](https://www.drewry.co.uk/maritime-research-opinion-browser/world-container-index-assessed-by-drewry)上海至鹿特丹 40 尺现货涨 6% 至 4,244 美元，并提示欧洲拥堵，美元价不能直换点数。

## 5. 产业链图

**航运｜订舱涨幅 → 离港结算 → 分月定价。** [EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-004.json) 收 3,749，比十二月贵 915 点；[达飞 12 月 15 日](https://www.cma-cgm.com/news/5737/fak-rates-from-asia-to-north-europe?cat=prices-surcharges)亚洲至北欧 4,050/7,000 美元从明年 1 月 1 日装船生效，不能进入十二月；[同日旺季附加费](https://www.cma-cgm.com/news/5736/pss-from-asia-to-north-europe?cat=prices-surcharges)只适用于有效期超过 30 天的协议，中国出运还可能已含在海运费里。不能再给每个现货箱加 1,000 美元/TEU。一月更活跃，却不是十二月错价的替身。

**光伏｜减产预期 → 库存 → 利润。** [Wind 仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-018.json)按品种原生单位，15→16 日多晶硅 10,940→11,280（+340），工业硅 3,977 不变，碳酸锂 12,846→10,407（−2,439）；不是全产业库存，未换算成吨。[PS2701/04](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-011.json) 收 35,065/33,460，差 1,605 元/吨。[Mysteel 12 月 11 日](https://list1.mysteel.com/zhishi/djglsc.html)N 型致密料均价、现金和生产成本为 36、34.1、42.6 元/公斤。四月期货比这条旧现金成本线还低 640 元/吨，能解释减产预期，不能当同质基差或价格底。

[大全能源 10 月 28 日三季报第 6 页](https://static.cninfo.com.cn/finalpage/2026-10-28/1225630951.PDF#page=6)是反例：三季度产 53,469 吨、销 46,910 吨，产销差仍为 +6,559 吨；按不含税均价 27.75 减单位现金成本 31.56，乘实际销量约 −1.79 亿元，改用单位销售成本 39.76 则约 −5.63 亿元。是产品价差，不等于现金流或归母净亏 4.11 亿元，后者还受存货减值影响。按公司四季度产量指引 3.5 万–4.5 万吨，若销量不变才可能消化约 1,910–11,910 吨；销量低于当季产量则重新累积。等成交、去库同时出现，不追四月。

**能源｜远期累库与眼前缺货可以共存。** [EIA 12 月展望第 5 页](https://www.eia.gov/outlooks/steo/archives/dec26.pdf#page=5)估计四季度全球日均累库超 120 万桶，运输受阻仍可抬高近端。[SC2701/02](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-005.json) 昨收 560/545.5，[02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/night/part-020.json) 547.4/527.6，今收 555.9/538.8；一减二从 14.5→19.8→17.1 元/桶。Wind 仓单 3,181,000 不变。近月减仓 3,109 手，二月增 2,202 手，换月也可扭曲曲线；等近差收窄且进口到货改善，不能看见远月跌就追空近月。

**油脂｜减产并未变成去库。** [马棕局 11 月表](https://bepi.mpob.gov.my/stat/web_report1.php?val=202675&val1=11)（[12 月 10 日已见披露](https://www.citicsf.com/e-futures/content/000508/827435)）：产量环比少 274,134 吨，出口少 280,921 吨，总库存反增 78,491 至 3,701,181 吨。其他流量不变，要止住同等累库，月出口需从 1,431,132 增至 1,509,623 吨。[P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-007.json) 减 [Y2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-008.json) 收盘差 872 元/吨，前收差 696；国内仓单棕油 1,901 不变、豆油 24,910→21,910。产地高库存不等于中国可交割货充足，缺同船期到岸成本和港库验证，不押价差继续扩张。

## 6. 统一机会榜

两项只观察。比较窗口为 12 月 22–25 日，16 日 15:00 收盘参考。

|研究顺序及方向|参考点位|逻辑 / 赔率 / 催化 / 价格 / 拥挤|总分与取舍|
|---|---:|---|---|
|1. 空 EC2612 一手|2,834|三期均值 / 收敛待证 / 21 日定盘 / 门槛高 / 量 205|不评分：两种涨价传导已令目标翻转，当前不建仓|
|2. 空 EC2701 一手|3,749|回吐预期 / 止损过窄 / 十二月数据仅间接相关 / 一月新运价尚待兑现 / 日量 12,838|不评分：没有同期限下行锚，不替代近月|

价、差同源，船公司提价不是看空证据；空仓损益为零，无追保。

## 7. 最多三张完整研究／交易卡

### EC2612：为什么算得出赔率，仍撤回开仓方案

**仅作压力算例。**[15 日](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/snapshots/2026-12-15.json)收 2,853.5、结 2,852；[16 日](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-004.json)收/结均为 2,834，分别跌 0.68%/0.63%，持仓减 29 至 1,033 手。

假定 21 日 15:05 正常公布 X＝2,700–2,730（周增约 8.1%–9.3%，较上一期放慢），22 日 09:00 起首次可核的连续竞价双边盘，一手可卖 E＝2,820–2,834。以 16 日高点 2,850.5 附近的 2,850 为主观风险线，目标 2,750，最迟 25 日收市前买回；先触及风险线就退出，不滚月、不等 28 日。数据修正、样本延期、成本超限、不同步或无法退出均取消推演，X 与 E 尚未发生；日线不证明成交顺序。

 按 Y＝1.10X，F＝2,722.33–2,743.33；相对 F 的入场溢价 76.67–111.67 点。若 25 日买回价为 F＋b，要见 2,750，须满足 **2.10X＋3b≤5,753**。X＝2,730 时只能剩 6.67 点溢价；四个端点所需压缩比例 (E−2,750)/(E−F) 为 71.67%–92.65%。25 日连周末离港数据都没有。末周涨幅改为 11%，即使 b＝0，X 上限也降至 2,726.54；若 X＝2,730，F＝2,752.43。反过来，X 弱、期货立即跟跌到 2,800，方向对却已经没有入场余地。

每点 50 元、每跳 0.5 点。参照[海证期货 2024 年 8 月 22 日费率通知](https://hicend.com.cn/h5/CommonArticleDetail/12093)，普通开平各万六、平今万十二，按约 2,820 点隔夜往返约 169 元，日内约 254 元。取手续费预留 260、退出冲击等 200、资金占用 40，合计 **500 元/手＝10 点**，并非实报。空头净额＝50×(E−买回价−10)。人民币计价，不换月。

|卖价情景|目标 2,750|时间退出示例 2,800|风险线 2,850|跳至 2,900|净盈亏比 / 两态保本率|
|---|---:|---:|---:|---:|---:|
|2,834 仅当前参考|+3,700|+1,200|−1,300|−3,800|2.85 / 26%|
|2,820 确认后假设|+3,000|+500|−2,000|−4,500|1.50 / 40%|

2,820 空、2,815 平仍亏 250 元；用 1.5 倍主观盈亏比要求，往返成本 c 点时 E≥2,810＋c。15 点成本把区间压至 2,825–2,834，超过 24 点则为空；保本率不代表真实胜率。若仅剩 20 点溢价、X＝2,730 且 Y 涨 10%，估算买回约 2,763.5，按 2,820 只净赚 2,325 元，盈亏比降至 1.16；若能卖到 2,834，仍净赚 3,025 元，相当于计划净损 1,300 元的 2.33 倍。目标未触及不等于没有赔率；撤回是因为高卖价、提前收敛和顺利退出三者同时出现尚缺依据。

[上期能源 9 月 21 日通知](https://www.shfe.com.cn/publicnotice/notice/202609/t20260921_833507.html)与[12 月 16 日 Wind 原始参数](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/contract_meta/part-005.json)支持用 20% 限幅、22% 保证金做压力；[兴证期货 11 月 27 日表](https://www.xzfutures.com/article/10126883/index.html)列 23 日结算起交易所提至 30%。2,820 点不动，占用从 31,020 升至 42,300 元，实际可能更高。若以 2,820 为基数连续上冲 20% 一次、两次，毛损约 28,200、62,040 元；第二次按 30% 另需保证金约 60,912 元。情景忽略扩板和取整，风险线不保证能平。

**更活跃的替代也不够好。** 同四日窗口空一手 EC2701，以 3,749 作比较、成本 12 点（同费率更高名义与冲击预留），想把计划净损也限在 2,000 元，反向只能走 28 点至 3,777，远小于[同月结算波动](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-011.json)折算的日尺度约 76 点。若回到本日结算 3,700.5 净赚 1,825 元，回前结 3,644.5 才有 4,625 元；不动则亏 600 元，跳涨 100 点亏 5,600 元。十二月离港走弱并不保证一月回前结，两笔空头还会同受港口拥堵冲击，不叠加。

## 8. 商品期权专项

**有成交的样本都有 IV，不等于都能用于定价。** [Wind 抽样质量](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_quality/part-001.json)与[逐系列选择记录](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_index/part-001.json)分开看，三项顺序始终是 IV、Delta、Gamma。

|范围|分母|IV|Delta|Gamma|
|---|---:|---:|---:|---:|
|全部抽样|452|339|436|436|
|有成交|339|339|339|339|
|剔除下述日历疑点后全部|398|287|382|382|
|剔除后有成交|287|287|287|287|

[郑商所 703 系列](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/report/part-024.json)及[尿素](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/report/part-025.json)共 10 个品种，FG、MA、OI、PK、RM、SF、SH、SM、TA、UR 分别 6、8、8、4、10、2、6、2、4、4 份，都写 2027 年 2 月 11 日到期，其中 52 份有成交。该日落在[国务院 11 月 5 日公布的春节假期](https://chinajob.mohrss.gov.cn/h5/c/2026-11-09/635850.shtml)。保留行情，暂停这些系列的期限和希腊值判断，待交易所逐合约日历，不自行改期。其余 398 份也仅排除了这一处冲突。原样本里 414 份曾有双边报价，不是同一时刻的可成交组合。

**原油方向即使看对，也可能付掉全部波动收益。** [SC2702 期权](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_INE_SC/part-001.json)以 1 月 13 日为样本到期，符合[上期能源合约](https://www.shfe.com.cn/upload/20210810/1628562594419.pdf)交割前月倒数第 13 个交易日的常规推算。530 认购/认沽各一手，收价 29.45/20.20，结算 30.05/25.35，合计分别为 49.65/55.40 元每桶；最后盘口时点分别 14:59:54 和 14:59:04，不能当同步净价。Wind IV 41.58%/41.22%，简单均值 41.40%，高于[同合约 20 日结算收益年化波动](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-012.json) 33.21%。后者是过去的样本标准差乘 √252，不是未来一个月的承诺。按绝对 Delta 在 0.20–0.30 的筛选容差，580 购 +0.2805、495 沽 −0.2231，购减沽 IV 为 41.19%−43.18%＝−1.99 波动率点。单到期、非插值，不能推期限斜率或净 Gamma。

若只研究至 12 月 23 日，以期货收盘 538.8、执行价 530、剩余 28→21 个自然日、零利率和共同波动率作 Black-76 重估。忽略美式提前行权及偏斜，起始模型合计 49.37 元/桶。下表为两腿理论合价相对该起点的变化，未扣摩擦；不是拿模型平仓价减异步收价。每组对应 1,000 桶。

|标的变动|IV 31.4%|IV 41.4%|IV 51.4%|
|---|---:|---:|---:|
|跌 10%|+0.17|+5.91|+12.93|
|不变|−16.50|−6.46|+3.64|
|涨 10%|+15.88|+20.57|+27.01|

若油价跌 10% 而 IV 回落 10 点，往返摩擦超过 0.17 元/桶就吃尽理论收益。改用期货不付时间价值，却承担供应中断跳空；卖跨式则暴露双侧尾部。单独看持到期的内在价值，若假设能付 49.65 元，未扣费两端为 480.35 和 579.65，不代表七天退出边界。

[多晶硅 PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_GFEX_PS/part-001.json)只见 3 月 5 日一组到期，符合[广期所说明第 55 问](https://www.gfex.com.cn/gfex/djgcpjt/202412/8d772a1c60c7412fa9de15ed228db70c/files/52ded080cb7640d8bc2a969f17ee7dbd.pdf#page=37)的常规日期。33,500 购沽 IV 32.31%/35.19%，均值 33.75%，对[过去 20 日](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/market_state/part-010.json) 32.10%；38,000 购和 31,000 沽 Delta +0.2622/−0.2911，同一容差内购减沽 +3.23 点。但两翼日量仅 23/28 手，平值两腿收价合计 4,086、结算合计 4,590 元/吨，差 504 元；报价口径的影响太大，不根据两翼高低追买看涨。

## 9. 下一合法交易窗口风险地图

[上期所交易时间](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)与[2026 休市安排](https://www.shfe.com.cn/services/calenderandholidays/holiday/)显示，截点时 16 日 15:00 日盘已结束，今晚 20:55 起夜盘集合申报，21:00 起连续交易归 17 日；燃料油至 23:00、铜至 01:00、原油和黄金至 02:30。**欧线没有夜盘**，最早 17 日 08:55 集合申报、09:00 连续交易。21 日 X 公布时也已收市，首个连续竞价判断点是 22 日 09:00，不能按 21 日收盘成交。

[上期所 11 月 24 日公布的 12 月做市安排](https://www.shfe.com.cn/services/trading/marketmaker/202611/t20261124_834194.html)只列 EC2701/03/04、SC2702–06，不含 EC2612 和 SC2701。不代表后两者无人报价，但近月退出风险相同，不能拿远月盘口替代。达飞公告早于本日日盘，不能再当夜间新增利多。日盘后至截点，同口径新离港结算及可直接折算 SC 到岸价的境外同步报价，外部检索未获得可靠数据。

## 10. 未来24小时／7天事件

- **16 日 23:30**：[EIA 周度石油报告](https://www.eia.gov/petroleum/supply/weekly/schedule.php)按美国东部标准时间周三 10:30 换算。若商业原油与成品油同增且国内近差收窄，才更支持弱势延续；单周美国累库不能替代中国到港。
- **17 日 21:30 常规时点**：[美国农业部出口销售](https://apps.fas.usda.gov/info/factsheets/expsls.pdf#page=2)周四美东 08:30。若美豆对华净售增加，仍须用装船和中国压榨确认，才能解释豆油端供给；不直接当棕油库存。
- **18 日 09:00、21:00**：[上期所 11 月 30 日公告说明](https://www.shfe.com.cn/publicnotice/spotlight/202612/t20261201_834299.html)，瓦楞原纸期货、期权先后上市，后者归 21 日交易日；不计入 16 日覆盖。**18 日通常 15:00** 看[上海航交所订舱运价](https://www1.sse.net.cn/index/scfiintronew.jsp)：两箱型再度双位数上涨，将削弱末周仅涨 10% 的假设。
- **21 日 15:05、22 日、23 日结算**：依次看第二次定盘、定盘后首个独立报价和保证金调整。真正改变选择的是第 7 章的联合约束及可平仓证据。最后一次 28 日发布，在这七天之外。

## 11. 最终行动四行

A. 现在做什么：继续空仓，欧线末周运价和提前退出溢价任一偏高，都足以吃掉目标空间。  
B. 等条件的候选：EC2612 空头仅作观察，21 日公布 X 后按第 7 章重估，22 日若已低于 2,820 或退出成本超限就取消原算例。  
C. 继续观察：18 日查欧线两种箱型报价，21 日查离港兑现，获实证前不假设溢价提前消失。  
D. 应回避的新仓：不用 EC2701 代空十二月，也不把原油隔夜大跌当买跨式的充分理由。

