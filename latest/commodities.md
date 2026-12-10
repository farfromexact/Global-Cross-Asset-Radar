# 商品 Radar｜甲醇三月合约走强，华东库存还在增加

北京时间信息截点 2026-12-10 15:44。行情截至 12 月 10 日 15:00，锁定 [商品仓 522acacc1523e2db837aa184a930e6daac8672e6](https://github.com/farfromexact/China-Commodities-Engine/commit/522acacc1523e2db837aa184a930e6daac8672e6) 与 [GPT 规则 a8dfaba78a5194d745082ee456cfcee55c90b38f](https://github.com/farfromexact/AI-prompt-repository/blob/a8dfaba78a5194d745082ee456cfcee55c90b38f/compiled/human_readable/radar_run.md)。公开资料于北京时间 15:46—15:54 查阅，仅采用截点前已经发布的信息。

## 1. 一句话结论

**继续空仓。** [甲醇港口去库集中在华南，华东反而累库](https://finance.eastmoney.com/a/202612093951069522.html)。等甲醇 [MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-008.json) 回踩后收复 3130 元/吨且[三五月差](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-009.json)仍达 205 再考虑做多，先跌至 3104 则取消。

## 2. 数据质量与覆盖数表

这次反弹的广度超过了持续性。按[全品种筛选](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/radar_screen.json)逐行核算，77 个代表合约日结算上涨 45、下跌 26、持平 6，过去五日为 16 涨、56 跌、5 平。**当天上涨的 45 个合约中有 30 个五日仍跌**。这限制了买入整个商品板块的理由。

| 范围 | 已核数据 | 本期用途与限制 |
|---|---|---|
| 期货 | [12 月 10 日 Wind 日终](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-001.json)共 806 份合约、77 个品种，[历史窗口](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-001.json)自 11 月 13 日至今，前结算再向前一日 | 烧碱、尿素、工业硅主力换月，均锁当期合约回看。16 组近次月配对切换，5 个品种无有效配对。五个广期所品种缺严格连续的 20 日波动，本篇不补值。 |
| 昨夜 | [12 月 9 日开盘、归属 10 日](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/night/part-001.json)，806 份中 507 份有夜间成交记录，299 份无夜间成交记录 | 使用最后有成交的已完成五分钟线，未核作交易所正式收盘。持仓变化用当日日终减前日日终，不分配给夜盘。 |
| 交割与现货 | [品种仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-018.json)和[基差代理](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-019.json)各 76 条，均按各自口径 | 仓单按供应商原单位看变化，代理缺完整品质、地域及交割成本。港口、社会库存和美国周报分列。 |
| 期权 | [12 月 10 日样本](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/options_quality/part-001.json)覆盖 64 个系列、472 份合约，121 份有 IV，436 份有双边报价 | [局部平值可读 17 组](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/options_surface/part-001.json)，供应商标记偏斜可读 8 组，仍须逐腿验 Delta。没有完整可执行曲面，异步盘口只作摩擦参考。 |

## 3. 商品仪表盘

**甲醇与橡胶走强，铝和碳酸锂仍弱。** 表内价格均为 12 月 10 日结算，日、五日分别相对 12 月 9 日、3 日同一合约结算。除标注外为元/吨，持仓变化为当月合约手数。点击合约查日线，点击五日收益查同月序列。

| 板块 | 品种与合约 | 结算价 | 日变化 | 五日变化 | 最值得核对的变化 |
|---|---|---:|---:|---:|---|
| 能化 | 甲醇 [MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-008.json) | 3116 | +1.76% | [+0.32%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-002.json) | 增 96491，收盘 3180 |
| 能化 | 合成橡胶 [BR2702](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-002.json) | 16295 | +0.99% | [+3.89%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-013.json) | 增 13817，收盘 16585 |
| 能化 | 原油 [SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-005.json) | 580.7 元/桶 | +0.19% | [−5.33%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-012.json) | 1 月升水仍有 10 元/桶 |
| 金属 | 铝 [AL2702](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-001.json) | 19800 | −1.20% | [−4.83%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-012.json) | 增 40833，收盘 19710 |
| 金属 | 氧化铝 [AO2702](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-001.json) | 2608 | +0.54% | [−0.80%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-012.json) | 品种仓单减 5399 原单位 |
| 贵金属 | 黄金 [AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-001.json) | 814.42 元/克 | +0.47% | [+3.68%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-013.json) | 增 8476，20 日仍跌 5.53% |
| 新能源 | 碳酸锂 [LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-011.json) | 83060 | −0.74% | [−5.31%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-010.json) | 增 15785，1 月减 18650 |
| 黑色 | 螺纹钢 [RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-003.json) | 3010 | −0.40% | [−1.41%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-014.json) | 增 58615，收盘 2995 |
| 建材 | 纯碱 [SA701](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-010.json) | 961 | −0.52% | [−5.51%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-004.json) | 减 10439，收盘 960 |
| 农产品 | 棕榈油 [P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-007.json) | 8767 | +1.69% | [−2.93%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-009.json) | 增 2659，收盘 8900 |
| 农产品 | 豆粕 [M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-007.json) | 2932 | +0.69% | [−0.24%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-008.json) | 增 128349，1 月减 113559 |
| 农产品 | 苹果 [AP705](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-008.json) | 4806 | −0.58% | [−10.39%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-001.json) | 增 8403，五日跌幅最大 |
| 航运 | 集运指数欧线 [EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-004.json) | 3458.5 点 | +2.22% | [+3.07%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-011.json) | 3 月仅 2024 点 |

跨月汇总会改变判断。碳酸锂[12 个合约前日持仓](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/night/part-011.json)合计 610769 手，今日 611438 手，只增 669 手。豆粕 [8 个月份](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/night/part-012.json)增加 47082 手，棕榈油 [12 个月份](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/night/part-014.json)反减 12785 手。用单月增仓判断方向，容易把换月和展期一并算进去。

[上海航运交易所 12 月 7 日公布的欧线结算运价指数](https://www.sse.net.cn/index/scfisTrace)从 2190.87 升至 2268.80 点，周涨 3.56%。一月期货较这一滞后现货指数高 52.44%，较三月贵 1434.5 点。装运季节与运力调度可能抬高单月，当前溢价要求实际运价大幅跟进。两者结算窗口不同，不能直接锁定利润。苹果需要核对冷库出货与可交割果价，纯碱要看厂家去库能否传到近月升水。外部检索未获得可从原件复核的这两项可靠数据，暂不据跌幅追空。

## 4. 当前供需与合约定价的分歧

**港口总量去库，三月合约却比近月涨得多。** [隆众资讯 12 月 9 日 14:31，经东方财富刊发](https://finance.eastmoney.com/a/202612093951069522.html)的甲醇港存为 61 万吨，周减 1.77 万吨。华南减少 2.32 万吨，华东增加 0.55 万吨。福建阶段性缺船可解释一部分下降。[同日 10:17 的太仓早盘](https://qhweb.eastmoney.com/news/202612093950972842.html)商谈为每吨 3680—3700 元，与今天三月结算相隔一个交易日，不能相减当作可兑现基差。

[一月减三月](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-008.json)的结算升水从 277 缩到 213 元/吨，[三月减五月](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-009.json)却从 189 扩至 205。若新增信息仅是眼前港口缺货，更难解释一月结算下跌 10 元而三月涨 54 元。市场更像在给冬季供应恢复推迟定价，另一种解释是近月持仓迁往三月。区别在于后续华东提货能否持续快于到货，以及三月相对五月能否守住这次新增升水。港口去库与太仓报价同出一家机构，实体证据只算一层且方向混合。

**沪铝的弱势有实物反证。** [上海有色网 12 月 9 日 09:37，经东方财富刊发](https://qhweb.eastmoney.com/news/202612093950944489.html)显示三地铝锭社会库存降至 30.2 万吨。[一月对二月升水](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-001.json)从 465 降到 400 元/吨，仍为正值。若近端继续去库且升水重新扩大，追空二月面临交割品紧张的反向风险。若社会库存转增而价差继续收缩，才更接近现货转松。

## 5. 产业链图

**甲醇到聚烯烃，原料上涨正在考验下游接货能力。** [聚丙烯 PP2701](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-007.json)结算 9268 元/吨，涨 77 元，[MA701](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-008.json)跌 10 元。只看同月方向，外采甲醇制烯烃的短期原料压力缓解。但三月甲醇对五月若继续升水，下游销售跟不上就会压低采购和开工，并反过来削弱甲醇。丙烯、乙烯等联产品定价与真实料耗未齐，无法把这两个价格直接换成吨利润。

**几类橡胶价格同步上涨，可能有共同的成本驱动。** [BR2701 对 BR2702](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-002.json)结算升水从 355 缩到 305 元/吨，[20 号胶 NR2702](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-004.json)和[天然橡胶 RU2705](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-003.json)分别结算 17280、20075 元/吨，[五日涨幅为 3.26% 与 2.40%](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/radar_screen.json)。[合成胶 12 个月合计](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/night/part-004.json)增仓 20529 手，但[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-018.json)中合成胶持平、天然胶增加 1000 原单位。若轮胎开工与成品出货同步提升，需求解释增强。若只有丁二烯涨、近月升水继续缩，合成胶生产者可能同时面临售价上涨和加工利润下降。缺当期可比原料成交，暂不做多合成胶、做空天然胶。

**电解铝收入与原料成本方向相反。** 同为二月，铝结算跌 240 元/吨，氧化铝涨 14 元/吨。按假设每吨耗用 1.9 吨氧化铝、电价与其他成本不变，未锁价冶炼环节的单位价差收缩约 266.6 元。氧化铝[仓单减少](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-018.json)与成本端相符，但原料库存和长协可能延后确认。若电力成本同步下降或供给收缩带动铝升水回升，这一推算会高估实际损失。未验证具体公司的自给率和套保，不用股票替代。

**美国库存增加压低远端紧张预期，国内近月仍有溢价。** 美国能源信息署 12 月 9 日公布的[12 月 4 日当周库存](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)中，商业原油增加 236.1 万桶、汽油增加 441.5 万桶。同期[产量与炼厂投料](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm)分别增加 12.7 万和 3.7 万桶/日。供给上升也能造成累库，成品油继续累库才可能经裂解利润压低采购。[SC2701 对 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-005.json)结算升水仅从 10.4 缩至 10 元/桶，国内原油仓单持平。运输、油种和汇率均可能阻断传导，等近月升水连续收窄和到港改善再研究空头。

## 6. 统一机会榜

**只有甲醇回踩值得设置条件，收盘价追入不合算。** 五项按逻辑 25、赔率 25、催化 20、价格 15、拥挤 15 排列，总分仅表示研究优先级。

| 顺位 | 方向与工具 | 12 月 10 日 15:00 参考及拟入价 | 持有期 | 逻辑 | 赔率 | 催化 | 价格 | 拥挤 | 总分 | 行动 |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | 多甲醇 MA703 一手 | 收 3180，条件价 3130 元/吨 | 1—3 个交易日 | 18 | 17 | 10 | 10 | 8 | **63** | 只观察回踩，放弃高开追涨 |

量仓与期限提供两层支持，分数上限 69。第一层是[三月成交 1221452 手](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-008.json)，[量能高于 20 日均值约 2.68 个样本标准差](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-002.json)。以[前日各月持仓](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/night/part-012.json)对照[当日近四月](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-008.json)与[其余八月](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-009.json)，12 个月合计从 2259902 增至 2352346 手，净增 92444 手。三月增 96491 手、一月减 54170 手，移仓解释不了全部变化，也无法识别净买方。第二层是三月相对五月走强，一三价差收缩削弱这一信号。仓单持平，区域去库分化，进口、国际映射和期权都不另加方向分。

逻辑扣分来自华东库存反证。赔率只在回踩后改善，下一轮正式港存可能晚于退出时间，催化分只计近两日到货和价差验证。终盘距日高仅 2 元，追涨者若撤退容易放大回撤，价格与拥挤均扣分。合成胶缺原料与轮胎端的同步确认，沪铝空头受制于近月升水，均不如甲醇容易从下一次月差和现货报价验证。

## 7. 最多三张完整研究／交易卡

### 甲醇 MA703 回踩后做多

收盘高于结算 64 元，而[同月 20 日结算波动率](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-002.json)为 27.24%，按 252 天折算一天约 53.5 元/吨。若从 3180 追到[二月合约收盘 3245](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-008.json)这一乐观参照，每手扣成本赚 610 元。跌回 3104 则亏 800 元。二月价格不能充当三月公允价。当前空仓比追涨更合理。

| 决策项 | 一手条件方案 |
|---|---|
| 观察期 | 只在 12 月 11 日交易日内有效，含 10 日夜盘。先核当日限幅、保证金及最小开仓量，若不允许一手则放弃。 |
| 顺序与价格 | 先回到 3116—3124 元/吨，即 12 月 10 日结算到[昨夜末值](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/night/part-012.json)之间。再向上收复 3130，同步 MA703 减 MA705 至少 205 元/吨。按 3130 限价买一手，成交不到不追。 |
| 取消或退出 | 先跌至 3104 或以下即取消。入场后若价格不高于 3104，或三五月差不高于 189，任一条件先满足即退出。3104 略低于[12 月 3 日结算 3106](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-002.json)，189 是昨日结算月差。若华东到货增加且现货走弱，提前撤销或退出。 |
| 止盈与时限 | 3180 退出，目标为重测本日收盘。若均未触发，最晚 12 月 15 日日盘收盘前平仓，不展期、不进入交割。 |

按[郑商所 2024 年 2 月 6 日细则](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207154824122.pdf)每手 10 吨、每跳 1 元/吨。[11 月 9 日合约档案](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/contract_meta/part-010.json)与 [CEC 转录的 12 月 9 日参数](https://chinaexchangecirculars.com/zh/parameters/czce/ma/)均见 7% 与 ±6%，仅作压力基准。按开平各万一约 6.3 元、双边共两跳 20 元、资金及额外摩擦约 13.7 元，合计暂取每手 40 元。若总成本为 30—70 元，盈亏平衡为 3133—3137。按 7% 与假设经纪端 12% 估算占款分别为 2191 和 3756 元。

| 退出路径 | 元/吨 | 每手扣 40 元后 |
|---|---:|---:|
| 华东报价坚挺，先重测前高区域 | 3180 | +460 元 |
| 升水未破，但计划退出时仍盘整，按情景价退出 | 3140 | +60 元 |
| 跌破前期结算区，按计划退出 | 3104 | −300 元 |
| 跳空至 12 月 9 日结算才成交 | 3062 | −720 元 |

基准偏盘整，因一月并未跟涨，库存下降又集中在华南。以 3116 为结算锚，假定连续按 6% 下跌且无法退出，一板、两板相对入场的浮亏约 2010、3767 元，未计取整、扩板、上调保证金和额外滑点。持仓可能需追加资金，止损不封顶。替代做法是买三月、卖五月各一手，价差每扩大 1 元赚 10 元。若按收盘差 229 入场，退到 205 就亏 240 元另加两腿费用。该组合会在远端同步走强时丢掉方向收益，暂不采用。

## 8. 商品期权专项

**甲醇暂用期货作条件表达，黄金也没有足够理由立即买波动。** [甲醇期权原始八份报价](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/options_CZCE_MA/part-001.json)中，MA703C3100、P3100 结算分别为 182、160 元/吨，IV 和 Delta 未给出。两腿到期字段同为 2027 年 2 月 11 日，落在[国务院办公厅 11 月 5 日公布的春节假期](https://www.zhangye.gov.cn/zyszfxxgk/zfwj_5652/zfwj/aztfl_8925/zhzw_8927/202611/t20261116_1607507.html)内，需等交易所日历核准，暂停用该日期反推波动及定价。认购即便方向正确，也可能在回踩入场后因时间损耗和波动回落跑输期货。

[沪金 AU2702 期权](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/options_SHFE_AU/part-001.json)的 2027 年 1 月 25 日系列，按结算 814.42 元/克取 816 档，看涨、看跌 IV 分别 26.89%、27.66%，平均 27.275%，比同月 20 日实现波动高约 1.14 个点。两翼限定绝对 Delta 距 0.25 不超过 0.02，872 看涨为 0.2592，768 看跌为 −0.2629，前者 IV 减后者为 −0.64 个波动点。[沪铝](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/options_SHFE_AL/part-001.json)的 19000 看跌为 −0.2892，[合成胶](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/options_SHFE_BR/part-001.json)的 17800 看涨为 0.2943，均超容差，不照搬[系统偏斜](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/options_surface/part-005.json)。每品种只读到单一到期，无法比较期限斜率。

黄金样本结算字段为零，予以隔离。816 看涨 14:59:51 报 29.88/32.04，看跌 14:59:03 报 30.76/32.88 元/克。两腿异步，合计买卖价差示意已有 4.28 元/克。以下仅检验波动路径，按期货收盘 814.5、平坦波动 27.275%、利率假设 1.5%、美式期货期权二叉树 800 步，买 816 看涨和看跌各一份，初始理论合计 62.88 元/克。五个自然日后剩余 41 天，假定未提前行权，列理论市值变动，不含实际交易摩擦。

| 退出 IV | 标的跌 3% | 标的不变 | 标的涨 3% |
|---|---:|---:|---:|
| 22.275% | −10.73 | −14.37 | −10.31 |
| 27.275% | −0.82 | −3.50 | +0.12 |
| 32.275% | +9.36 | +7.37 | +10.74 |

**到期支付另算。** 持至到期且不提前行权，毛支付为期货价与 816 之差的绝对值。按理论支出静态保本约为 753.12 或 878.88 元/克。短持五天即使上涨 3%，波动不变也很难覆盖进出摩擦。缺乏足以支撑持续升波的新增信息，暂不买跨式。跳空与流动性骤降又使裸卖的尾部代价难以控制。

## 9. 下一合法交易窗口风险地图

12 月 9 日 23:00，[MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/night/part-012.json)和[BR2702](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/night/part-004.json)末根五分钟线分别为 3124、16310，至日盘收盘又涨 56、275 元/吨。12 月 10 日 01:00，[AL2702](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/night/part-002.json)为 19985，之后再跌 275 元/吨。02:30，[SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/night/part-020.json)报 577.5 元/桶、[AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/night/part-003.json)报 813.24 元/克。上述变化已经进入本交易日，昨夜美国库存发布不能重复用作今晚催化。

按[郑商所休市通知，金瑞期货 2025 年 12 月 19 日转发](https://jrapp.jrqh.com.cn/detail/7573)、[甲醇交易时段](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207154824122.pdf)、[上期所](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)与[上期能源交易时间](https://www.ine.cn/services/calenderandholidays/tradinghours/)，12 月 10 日周四 21:00 开始的是 **12 月 11 日交易日**。甲醇、合成胶至 23:00，铝至次日 01:00，黄金、原油至 02:30，欧线集运指数 11 日 09:00 才开始连续交易。夜间到港传闻若导致甲醇跳过触发区，不追。原油海外跳涨会抬高化工共同风险，不能再叠加多只合约当作分散。

## 10. 未来24小时／7天事件

| 北京时间 | 验证与应对 |
|---|---|
| 12 月 10 日 21:30 | [美国劳工统计局 11 月 CPI](https://www.bls.gov/schedule/2026/12_sched_list.htm)在夜盘中公布。若美元与美债实际利率同时上行，先防金属及能化流动性恶化。甲醇因数据跳过条件价就放弃。 |
| 12 月 11 日 01:00 | [美国农业部 WASDE 发布日历](https://usda.azureedge.us/about-usda/general-information/staff-offices/office-chief-economist/commodity-markets/wasde-report)列美东 10 日中午。若大豆期末库存上修而豆粕近月升水仍扩，优先核对国内压榨和到港。下修且升水走强才支持供给重新趋紧。 |
| 12 月 11 日日盘至 15 日 | 核太仓实盘成交、华东到货、下游装置与 MA 三五月差。若到货恢复仍维持高升水，需求解释增强。只有远月涨而现货走弱，则按第 7 章撤销。 |
| 12 月 16 日白天 | 按上次周报节奏复查隆众港口库存，确切时刻待确认。华东也去库才增强下一轮交易理由，不能为等周报延长本卡。 |
| 12 月 16 日 23:30 | [美国能源信息署周报日程](https://www.eia.gov/petroleum/supply/weekly/schedule.php)为周三美东 10:30。若原油与汽油继续累库、国内近月仍高升水，维持区域分化解释。两地同时转松才考虑追踪原油空头。 |

## 11. 最终行动四行

A. 继续空仓，甲醇三月收盘已经超过本日结算一个历史日波动尺度。  
B. 只等 MA703 回踩后收复 3130、三五月差至少 205，按第 7 章研究一手多单。  
C. 12 月 11 日核华东到货与太仓成交，若到货增加且现货走弱则撤销。  
D. 回避追空近月沪铝和买入沪金跨式，前者仍有近月升水，后者短期波动收益难抵摩擦。
