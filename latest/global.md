# 全球跨资产 Radar｜美债收益率降了，谁的融资条件真正改善了？

北京时间信息截点 2026-12-16 16:48。Wind 收盘及同版历史取自 [China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_manifest.json) `89e0396b6ea253b31b4e0da8c57d34f92b0d01c0` 与 [China-Commodities-Engine](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/radar_manifest.json) `e4e3016ed2a8233a3b17f0cf1741eb74505e3550`，分别于 16:33、16:37 发布。中国日盘截至 16 日收市，跨市场分列实际源日。下文时刻除标注外均为北京时间。

## 1. 结论

**继续空仓。未来一到五个交易日，先等美国信用利差收窄和中国股市上涨范围扩大。** 对风险尚未普遍缓和有中等把握，对指数下一步方向把握低。美国[高收益债利差](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)在美债上涨时反而扩大。中国[逐股成交](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-16/part-cb7d044bc2b736580bb7.parquet)的表面多数只要拿掉通信一个行业就消失。明早 09:35 只评估[中证 1000 股指期权 12 月 6200 跨式组合](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/options_surface/trade_date=2026-12-16/part-988ec39f1cb6b1edae63.parquet)。若同一时刻远期偏离执行价超过 5 点、两腿合计超过 94 点，或不能同步验证，就结束当日观察。即便过关，也没有足够证据押注盘中必有大行情。

## 2. 全球仪表盘

**美债反弹，高收益债截至 14 日的收益率却高于 8 日。** 市场时点按当地日期。美国市场采用 12 月 15 日当地日终，日变对 14 日、周变对 8 日。除另注外，取[权益仓 Wind 逐行数据](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/cross_asset/trade_date=2026-12-15/part-39c993eebbf0b341a74a.parquet)的 close、1 日及 5 日变化，16 日北京时间 16:30 取得。美债另核[12 月 15 日财政部数据转录](https://www.bondstats.org/daily/2026-12-15/)、[FRED 实际利率历史至 14 日](https://fred.stlouisfed.org/series/DFII10)及[盈亏平衡通胀](https://fred.stlouisfed.org/series/T10YIE)。外部原件于 16 日 16:50–17:01 查阅，只取截点前已公布值。

| 市场 | 水平 | 日变 | 周变 | 对风险判断的影响 |
|---|---:|---:|---:|---|
| 美债 2 / 5 / 10 / 30 年 | 4.67 / 4.66 / 4.84 / 5.24% | −5 / −4 / −2 / 0 bp | −16 / −19 / −17 / −14 bp | 5 年领涨，长端融资成本仍高 |
| 30−2 / 10−2 年 | 57 / 17 bp | +5 / +3 bp | +2 / −1 bp | 陡峭化主要是单日现象 |
| 10 年实际 / 通胀补偿 | 2.77 / 2.07% | −1 / −1 bp | −11 / −6 bp | 15 日实际值用名义利率减通胀补偿反推 |
| 美元指数 / 美元兑离岸人民币 | 105.8153 / 6.7065 | −0.10 / +0.12% | +1.03 / +0.47% | 美元周强，输入成本抵消部分油价跌幅 |
| 欧元兑美元 / 美元兑日元 | 1.0733 / 162.04 | −0.20 / +0.11% | −1.04 / +0.86% | 取欧洲央行参考汇率，日元按交叉盘换算 |
| [标普500](https://fred.stlouisfed.org/series/SP500) / [纳斯达克100](https://indexes.nasdaq.com/index/History/NDX) | 6,893.46 / 25,728.48 | −1.30 / −0.86% | −5.01 / −3.61% | 科技相对抗跌，绝对回撤仍在 |
| 股票波动率 VIX / [债券波动率 MOVE，行情商转录](https://macromoveanalytics.com/volatility/move-index) | 25.40 / 92.60 | +0.79 / +0.24 点 | +3.57 点 / 未核 | 两项同升，点值不可直接比 |
| 纽约原油 CL / 纽约黄金 GC 连续收盘 | 76.12 美元/桶、3,724.9 美元/盎司 | −1.54 / +1.04% | −7.49 / −1.55% | 同一周油金同跌，最后一天才分化，连续价不作合约报价 |

欧洲央行[8 日](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261208.pdf)、[14 日](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261214.pdf)、[15 日](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261215.pdf)参考价中，末日每欧元 173.92 日元除以 1.0733 得 162.04，与纽约收盘异步。[美联储 12 月 9 日加息 25 bp 至 4%–4.25%](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm?v=2)，[2027 年末政策利率预测中位数](https://www.federalreserve.gov/monetarypolicy/files/fomcprojtabl20261209.pdf)为 4.6%，不能当作市场隐含路径。相对[欧央行 10 月 29 日存款利率](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261029~9a493adf17.en.html)和[日银 10 月 30 日隔夜目标](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261030a.pdf)，美元政策中点高 162.5、287.5 bp。利差支持持有美元，实际套息取决于融资和远期点。同期美中十年国债收益率差仍有 333.9 bp，周缩 12.49 bp，人民币对美元却周度走弱，不能只凭利差收窄押注外资回流。

**用信用债二级市场的融资条件做反证。** 对齐 12 月 8 日至 14 日，[美国十年国债](https://fred.stlouisfed.org/series/DGS10)从 5.01% 降至 4.86%。 [ICE 高收益债有效收益率](https://fred.stlouisfed.org/series/BAMLH0A0HYM2EY)与[投资级](https://fred.stlouisfed.org/series/BAMLC0A0CMEY)在 8→14 日分别由 8.47% 升至 8.54%、5.95% 降至 5.86%。两者久期不同，再看期权调整利差，[高收益](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)由 360 升至 385 bp，[投资级](https://fred.stlouisfed.org/series/BAMLC0A0CM)由 95 升至 101 bp。高收益债整体承压，但[BB](https://fred.stlouisfed.org/series/BAMLH0A1HYBB)由 214 升至 236 bp，[CCC 及以下](https://fred.stlouisfed.org/series/BAMLH0A3HYC)由 1,359 升至 1,374 bp，最低评级组并未领跌，不支持直接押注违约潮。信用序列在 FRED 15 日更新，只覆盖至 14 日，无法据此判断 15 日资金流或杠杆平仓。若高收益利差回到 9 日的 365 bp 以内、实际利率未反弹且股价修复，才重估风险偏好。只见利率下降，也可能是需求预期转弱。

**石油库存的地点比总量更有用。** [IEA 12 月 11 日月报](https://www.iea.org/reports/oil-market-report-december-2026)估计 11 月全球可观察库存减少 3,800 万桶，海上却减少 9,500 万桶，倒算陆上增加 5,700 万桶。霍尔木兹海峡流量约 1,180 万桶/日，全球供应环比降 230 万桶/日，运输中断仍会抬升近端价格。但欧洲和新加坡汽油裂解价差转负、炼利走弱，IEA 预计四季度需求同比降 270 万桶/日。上海原油[逐月结算](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-005.json)与[12 月 16 日合约对照](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/commodity_context.json)中，SC2702 收 538.8 元/桶，较前收跌 1.23%，结算 534.7，较前结跌 1.67%。SC2701 结算仍高 18.6 元。近端供应风险与远端需求降温能同时存在，不能将海上去库全算成消费。若陆上和成品油库存也同步去化且裂解走强，才上调通胀反弹风险。

**中国的短钱没有发出同等强度的警报。** [中国股指现货](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/index_daily/trade_date=2026-12-16/part-12b29378ba150f550e55.parquet)与[期货逐月行情](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/futures_daily/trade_date=2026-12-16/part-bacaca3f57b78a472308.parquet)均取 16 日收盘。[基差](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/futures_basis_spread/trade_date=2026-12-16/part-1f9125acdd74dec4acd3.parquet)按期货减现货，已用[另一仓同源逐合约记录](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_derivatives/part-001.json)核对 16 个合约的收盘、结算、成交与持仓，基差率统一换算到百分数。下表成交、持仓及其日变为四个月合计，单位手。收益按同一现货指数收盘计算，单位 %。

| 现货与 12 月期指 | 现货点位 | 1 / 3 / 5 / 20 日收益 | 期指收盘 / 结算 | 基差点数 / 比例 | 1 月减 12 月 | 成交 / 持仓 / 持仓日变 |
|---|---:|---|---|---|---:|---|
| 上证 50 IH2612 | 2777.63 | −0.01 / −0.78 / −1.63 / +0.47 | 2770.2 / 2774.0 | −7.43 / −0.268% | −18.6 | 49237 / 104223 / −1244 |
| 沪深 300 IF2612 | 3995.20 | +0.10 / +0.14 / −0.02 / +0.29 | 3996.0 / 3999.4 | +0.80 / +0.020% | −34.0 | 123568 / 300138 / +2793 |
| 中证 500 IC2612 | 6562.12 | +0.08 / +1.16 / +1.05 / +4.46 | 6575.0 / 6576.0 | +12.88 / +0.196% | −60.2 | 202722 / 302526 / +3250 |
| 中证 1000 IM2612 | 6192.54 | −0.05 / +0.92 / +1.25 / +2.31 | 6201.4 / 6203.8 | +8.86 / +0.143% | −52.0 | 402538 / 543733 / +7401 |

[Wind 期权到期月表](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/analysis/option_expiries/trade_date=2026-12-16/part-5717846b590e5dd2af58.parquet)按最接近现货的有效配对执行价取两腿均值。12 月 18 日／1 月 15 日的上证 50（HO，2800）、沪深 300（IO，4000）、中证 1000（MO，6200）隐波依次为 12.39%／12.80%、15.31%／16.44%、28.82%／30.01%。IC 没有上述同标的期权。三个市场均不能直接用这条期限曲线断言近月便宜，尤其 MO 只剩两天。

[16 日国债期货](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/treasury_futures/part-001.json)按 2027 年 3 月合约、每百元面值净价列收盘及对昨结点数。两年 TS2703 为 102.868（−0.012），五年 TF2703 为 107.255（+0.010），十年 T2703 为 110.695（+0.020），三十年 TL2703 为 119.460（−0.410）。超长端单独承压。缺可交割券久期及转换因子，不折成收益率或配对手数。

[回购完整日值](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/funding/part-001.json)仍是 15 日，[同日变化](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/cross_asset/trade_date=2026-12-15/part-39c993eebbf0b341a74a.parquet)显示银行间存款类 DR001／DR007 为 1.2336%／1.2765%（+0.29／−0.46 bp），全市场 R001／R007 为 1.2494%／1.3130%（−0.20／−0.66 bp），均为日加权。交易所 GC001／GC007 收 0.965%／1.195%（−6.5／−8 bp）。七天 R 减 DR 仅 3.65 bp，无法凭前日短端解释当日长债下跌。[16 日同属亚洲收盘](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/cross_asset/trade_date=2026-12-16/part-e5d47c343fbad34b210d.parquet)的韩国综合指数 5039.69（+0.59%，五日 −4.20%）、日经 225 指数 58033.11（−0.28%，五日 −2.23%）也没有给出一致方向。使用 Wind 对应源日，未独立取得日韩及中国全部编制机构的收市文件。

## 3. 当前定价与关键分歧

**股票回撤需要多大的现金流下修才能解释？** 把观察期统一到 12 月 8—14 日，[标普 500](https://fred.stlouisfed.org/data/SP500)从 7257.08 到 6984.58，跌 3.75%，同期 10 年美债收益率下降 15 bp。用永续模型把初始折现率减长期增长率假设为 5%，增长率固定。若下一期股利不变，股票风险溢价须增加约 34.5 bp 才能复原这段跌幅。若溢价固定，则下一期可分配现金须下修 6.64%。初始差改为 4%—6%，两条解释分别变成增加 30.6—38.4 bp 或下修 6.16%—7.36%。这些是等价解释，信用利差无法识别股权溢价。先看信用能否修复，再看云厂商预收款以外的经营现金是否跟上。

**方向不清也不等于该买波动。** [12 月 15 日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/options_surface/trade_date=2026-12-15/part-b27ffb77d0539c84b7fd.parquet)到[16 日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/options_surface/trade_date=2026-12-16/part-988ec39f1cb6b1edae63.parquet)，同一 MO2612 的 6200 认购和认沽从 80.0 + 78.4 跌至 63.8 + 65.8 点，合价跌 18.18%，Wind 固定腿平均隐波还从 28.76% 升到 28.82%。海外消息在下一次开盘前就可能被吸收。若开盘跳过最有价值的一段，盘中只剩耗时。反过来，若市场开得平、信用与股价继续背离，才值得检验日内波幅能否超过报价要求。

## 4. 统一机会榜

| 候选工具与方向 | 16 日收盘参考 | 比较期 | 五项评分与总分 | 当前取舍 |
|---|---|---|---|---|
| 中证 1000 双买 MO2612-C-6200 与 MO2612-P-6200 各 1 手 | 63.8 + 65.8 点 | 17 日 09:35 至 14:55 | 未评分。方向分化支持凸性，但催化多在盘前，近月价格耗时快，持仓峰不证明对冲方向，缺位移胜率 | 只评估价格，拒绝按旧收盘追买 |
| 沪金买入 AU2702C848 一手 | [9.20 元/克](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_SHFE_AU/part-001.json) | 同一日内窗口 | 未评分。实际利率回落支持黄金，但美元仍强，日内催化弱，价差宽、成交少，赔率依赖隐波 | 仅作不同驱动的对照 |

空仓在该窗口交易损益为零，两项都没有验证后的正期望，故逻辑、赔率、催化、价格、拥挤五维不强行合计。去掉权益风险后，最有力的备选是黄金，风险金额与一组跨式接近，但最需要的美元走弱可能在夜盘先兑现。美债与信用债相对价值还需信用久期及同期可交易报价，无法把两条指数收益率直接配成交易。美国信用分化降低国内追多优先级，却没有增加做空中证 1000 的把握。

## 5. 一张研究卡｜多大的波动才买得起？

**先复原价格，再把时钟拨到可交易时段。** [中金所合约资料第 11 页](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/yjs/kj/jyxl_3495/202302/P020230301605501986986.pdf#page=11)给出 MO 每点 100 元，[中信建投期货 12 月 10 日到期提示](https://cfc108.com/zxjtqh/2026-12/10/article_2026121013504137110.shtml)确认 18 日到期。采用[收盘模型](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_derivatives/part-005.json)的平价远期 6197.39、固定无风险利率 1.5%、Black–76、自然日 2/365 和同一执行价两腿平均隐波 35.40%，重估得到 129.6 点。若沿用 Wind 的 28.82%，仅得 105.52 点。这个差来自模型假设敏感性，不能套取。后面一律沿用前者时钟。

假设每组往返成本共 2 点，含四次单腿费用合计 80 元、冲击和滑点 119 元、资金占用 1 元，均为研究预算。费用参照[华金期货 2025 年 7 月 25 日费率表示例](https://www.huajinqh.com/UserFiles/upload/file/20250724/%E6%89%8B%E7%BB%AD%E8%B4%B9%E6%A0%87%E5%87%86%E8%A1%A820250725.pdf#page=1)，不声称实际费率。下表仅回答假如能从 16 日收盘持有至 17 日 15:00 的问题。持有一组，单位元，列为退出隐波。

| 远期相对 6197.39 的位移 | 30% | 35.4% | 45% |
|---|---:|---:|---:|
| −150 点 | +2561 | +3038 | +4249 |
| −100 点 | −1474 | −614 | +1179 |
| 0 | −5391 | −3994 | −1509 |
| +100 点 | −1763 | −834 | +1064 |
| +150 点 | +2161 | +2711 | +4052 |

隐波不变，约需下移 109.46 点或上移 113.13 点才保本。远期不动则隐波要升到约 50.83%。这段损益无法在收盘后买到。

**实际窗口只做一次条件测试。** 17 日 09:35 用 6200 两腿同一时标盘口，按 6200 加上认购减认沽的价差乘以 exp(0.015×剩余年数) 推算远期。用购卖一减沽买一取上界、购买一减沽卖一取下界，两端都要落在带内。远期在 6195—6205、两腿卖价合计不高于 94 点才重评。先确认再查下一条可成交报价，缺同步记录、任一腿不足一手、跳出范围或成本超限即取消，不留单腿。成本预算在卖一之外保留双腿冲击及退出价差，避免用中价假装能退出。开盘后五分钟用于避开集合竞价，带宽取执行价间隔的 5%，均为本次假设。尚未到验证时点，条件只用于研究。

- 从 09:35 到次日 15:00 尚有 29 小时 25 分。保持 35.4% 隐波，理论合价在 101.47—101.59 点，**即使完全平开也不合格**。只有隐波先回到约 32.75%—32.79% 以下且价差够窄才可能满足，若为 30%，模型约 86 点。30% 参考 1 月模型隐波附近，45% 为压力测试，均非预测。
- 假定只在 14:55 退出，剩 24 小时 5 分。用半个[14 日现货真实波幅均值 200.37 点](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/index_daily/trade_date=2026-12-16/part-12b29378ba150f550e55.parquet)取整设 100 点位移对照，日内振幅不保证定时位移。按买价上限 94、退出隐波 30%，远期 6100 时两腿 7.55 + 107.55，净赚约 1911 元。6300 时 107.92 + 7.93，净赚约 1985 元。6200 时各 38.91，净亏约 1819 元。用较小盈利与平盘计划亏损比，赔率 1.05，二状态保本胜率 48.8%。按该隐波和成本，保本要求远期不高于 6131.34 或不低于 6267.36。中途冲高回落照样按时间退出，满额买入没有额外盘中止损，平盘情景不代表最坏损失。
- 为使该比值至少为 1，净权利金上限为两种退出估值均值减成本，即 94.46 点，取整从严为 94。若退出隐波再低 2 个百分点，上限降至 90.41，原赔率降到 0.69。成本升至 4 点，原上限降至 92.46。未验证有近一半的概率达到目标，因此只观察。

买方占用权利金至多 9400 元，外加费用，无卖方保证金。跳空后折返、连续封板或失去流动性均可令退出失败。若被迫留至到期，按最后两小时指数均值 J 估算，每组净损益约为 100 ×（abs(J−6200) − 96）元，以绝对值计算，同一成本预算下约 6104 和 6296 保本，最差约损 9600 元。实际行权门槛和结算收费另计。卖出跨式的尾部及追加保证金风险不适合为赚这一天时间价值而承担。

**相同窗口、相近权利金，换成黄金是否更好？** [沪金 2027 年 2 月 848 看涨](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_SHFE_AU/part-001.json)于 1 月 25 日到期。[一手对应 1000 克](https://www.shfe.com.cn/content/2019_gold_option/manual.pdf#page=8)。16 日收 9.20、结 12.38 元/克，成交 73 手，14:59:50 买卖各一手报 8.82／9.56。按[期货收盘 796.96](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/commodity_context.json)、40 天、1.5% 利率、1600 步美式期货期权树，从收盘反推波动率 25.36%（独立校准，区别于供应商的 25.13%）。若标的与波动率都不变，17 日 09:35 理论中价约 9.00，和当日真实报价须分开。往返按两端各半个历史价差再加 0.02 费用及资金成本，共 0.76 元/克。

以中价 9.00 和期货 796.96 为起点，14:55 期货涨 1%／持平／跌 1%，隐波不变，模型净损益约 +1242／−824／−2581 元。沿用 16 日收盘假设买入则各少 200 元。若隐波降两个百分点，前一组变成 −494／−2398／−3996 元。即使方向正确，隐波只需降约 1.42 个百分点就会吃完 1% 涨幅的收益。按 9 元中价及全程预算，买方权利金及费用风险约 9760 元，行权转为期货后另需保证金。若开盘已经上涨，不能同时沿用 9 元中价和此前涨幅。金价与波动率路径都需押对，放弃该替代。两种期权买方组合都受事件后隐波回落影响，可能同时亏损，不把黄金当作跨式的对冲，也不叠加两笔风险。若增长预期突然下修，[多晶硅 PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/futures/part-011.json) 多头还可能与权益同跌，日内跨式若已退出就不能提供保护，不能把三个窗口的收益相加。

## 6. 黄金专题

**金价暂时更像在交易美元和实际利率的短线缓和，持续避险买盘还缺验证。** 美元周涨、纽约金周跌。15 日美元转跌、纽约金反弹，但[沪金夜盘和日终](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/report/part-019.json)的 2027 年 2 月合约 AU2702 从 16 日 02:30 的 803.36 元/克回到 15:00 的 796.96 元，较昨收 798.66 跌 0.21%。[结算 798.28 对昨结 795.82](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/commodity_context.json)反而涨 0.31%。2 月持仓减 3,707 手，4 月增 2,300 手，1 月增 1,433 手。排除新增 3 月和退出 12 月，七个可比月份合计仅减 301 手。单月减仓对空头回补的支持很弱。

[外汇局 12 月 7 日官方储备表](https://www.safe.gov.cn/en/file/file/20261207/98745280e8cf40f4a831a96e7230f13b.pdf?n=pdf)显示中国 11 月黄金储备由 7,830 升至 7,894 万盎司，增加约 19.9 吨，接近[世界黄金协会 12 月 8 日统计](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)的全球实物黄金 ETF 当月减持 21 吨。两类持有者只是量级可比，不能推断直接承接。[12 月 14 日周报](https://www.gold.org/download/file/21479/WMM_14_Dec_2026_False_claims.pdf)显示截至 11 日一周 ETF 流入、纽约期金净多增加，伦敦金 PM 仍跌 0.9%，这也是对需求托底论最直接的挑战。

[沪金 2027 年 1 月 25 日到期期权](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/options_SHFE_AU/part-001.json)16 个样本中 13 个有成交及 Wind IV。800 看涨和看跌 IV 均值 24.88%，接近[近 20 日结算实现波动率](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/report/part-019.json)25.05%。848 看涨与 752 看跌的实际 Delta 为 +0.2424、−0.2476，IV 差 25.13%−27.36%=−2.23 个百分点，保护下行更贵。历史波动和未来保险期限不同，不能据接近判定波动率便宜。

若实际利率继续下行、美元走弱，金价仍无法收复本次夜盘末价，放弃追多。若金价转强、ETF 持续流入而实际利率不降，独立避险需求的解释才更强。3–6 个月看涨价差能限定权利金损失，但本次近月样本不能给远月定价。[微型黄金期货 MGC 每手 10 盎司](https://www.cmegroup.com/content/dam/cmegroup/market-regulation/files/gold-futures-and-options-fact-card.pdf)，承担汇率、跳空与追加保证金风险。黄金叠加长债看涨期权在实际利率上行时可能双亏。外部检索未获得可靠数据来同步估值这些期限与组合，反向做空又面临官方增持与供应冲击，维持空仓。

## 7. AI 专题

**暂不追买云厂商，也不因负现金流做空。** 甲骨文提前交付机房，加快了收入确认和设备付款。要判断回报，首先得知道现金由谁垫付、何时要退。下表为各公司最近披露单季与上年同期，单位亿美元，左为本期，右为同期。营业利润取 GAAP，经营现金流简称 CFO。

| 公司、季末及原件发布日期 | 收入 | 营业利润 | CFO | 购建现金支出 |
|---|---:|---:|---:|---:|
| [英伟达 NVDA，10/25，11/17](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/) | 1158.44 / 570.06 | 775.20 / 360.10 | 482.53 / 237.50 | 44.22 / 16.37 |
| [超威半导体 AMD，9/26，11/3](https://ir.amd.com/news-events/press-releases/detail/1303/amd-reports-third-quarter-2026-financial-results) | 133.77 / 92.46 | 28.32 / 12.70 | 12.02 / 17.88 | 6.48 / 2.58 |
| [甲骨文 ORCL，11/30，12/14](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/default.aspx) | 220.89 / 160.58 | 74.30 / 47.31 | 64.07 / 20.66 | 308.25 / 120.33 |

**芯片卖得快，利润增速还要扣除日历影响。** 英伟达购建含无形资产，公司另扣本金0.54后自由现金流437.77。AMD按持续经营计算，CFO减购建仅5.54，去年同期15.30。当季净利24.28，应收和存货占用49.23，应付增加23.13，其余净调整13.84（含客户认股权证非现金影响11.79），得到12.02。若新品备货转成回款，今天的差距会收窄。

[英伟达12/9提交的10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)确认下季14周、本季13周。按11/17指引中点，收入1300环增12.2%，周均只增4.2%。毛利率取71.5%、营业费用110，周均营业利润反降1.8%。保持本季周均水平需要收入1321.44，仍在公司1261至1339指引内。故单看总收入创新高，无法区分利润加速与多一周交付。

**云端回款决定资本开支能否自我支撑。** 甲骨文云收入同比增加63.51，其他业务合计减少3.20。营业利润率由29.5%升到33.6%，但利息多4.74、非经营收益少23.30（上年出售Ampere股权有约27税前收益）、所得税费用多10.72及优先股股息多0.81，抵消营业利润增量26.99，普通股股东可得净利减少12.58。

[甲骨文12/15的10-Q，附注1、采购义务表与现金流量表](https://www.sec.gov/Archives/edgar/data/1341439/000119312526497485/orcl-20261130.htm)披露，截至11月的半年CFO同比多193.04，其中客户预付款相关负债净增贡献118.67，折旧多42.70，净利多6.56，余项净增25.11。受美国新规影响，待退预付款流动65、非流动68，属于期末存量，不能全扣进下半年。报告由[SEC于美东12/15 16:10接收](https://www.sec.gov/Archives/edgar/data/1341439/000119312526497485/0001193125-26-497485-index.htm)，当日常规收盘无法验证对这份文件的反应。

按公司全年开支900至950、已付593.24、下半年自由现金流约负50倒推，下半年CFO需256.76至306.76。如果剔除该项预收后，经营净现金流维持上半年的176.43，差额为80.33至130.33。供应商贷款不能计入CFO。

**这个差额可能大幅收窄。** [甲骨文6/22披露的上财年10-K](https://www.sec.gov/Archives/edgar/data/1341439/000119312526277521/orcl-20260531.htm)显示，全年CFO为319.77，扣同类预收45.92和上半年CFO 102.06（该项预收为零），得下半年171.79。若今年下半年CFO剔除预收后也比上半年多69.73，仍差10.60至60.60。若复制去年的增长比例，剔除预收后的CFO可达296.97，即使该项净预收为零，全年开支不超过940.21就能达到目标。只有一年可比，不能认作稳定季节性。下一季应先核剔除预收后的CFO与实际退款，再核开支降速。

以当季增发价116美元和公司全年调整后每股收益指引下限8.10美元作静态参照，约14.3倍。增发价并非现价，缺可核的交易所收盘及一致预期，无法确认折价。

设备和网络仍有交货支持。[阿斯麦 ASML 10/14](https://www.investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026)披露三季度新光刻机销量从上季86台升至113台，[Arista Networks ANET 11/3](https://investors.arista.com/Communications/Press-Releases-and-Events/Press-Release-Detail/2026/Arista-Networks-Inc--Reports-Third-Quarter-2026-Financial-Results/)季收入同比增58.5%。甲骨文披露吉瓦级园区提前投产，基础设施云收入增146%，应用云仅增10%。截至11月底，本财年剩余半年有94.12的无条件采购等义务到期，含部件与供电安排，不能全部归入电费。若上架快于客户使用，硬件供应商可以先兑现，电费和折旧则留在云厂商。

## 8. 中国股指与公司专题

**先拿掉通信和电子，再决定要不要买大盘。** [16 日全 A](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-16/part-cb7d044bc2b736580bb7.parquet)仅 1513／5576 家收涨，上涨股成交占 52.39%。相对[15 日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-15/part-3d6f669c840ced57e432.parquet)成交多 502.80 亿元，其中两行业增加 876.65 亿元，其余减少 373.85 亿元。[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/sector_rotation/trade_date=2026-12-16/part-c580f60742147b7e1ec4.parquet)只有 8／31 个行业收涨。只去通信，上涨股成交占比已降至 49.56%。两行业全去掉，余 1150／4959 家收涨，成交占比 45.04%。这里计算成交集中程度，未获得指数权重贡献点数。

[市值最小千股](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_screen.json)与中证 1000 交集为零。将[调样前](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[调样后](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)的名单固定在 16 日逐股行情上，沪深 300 与中证 1000 分别换入、换出各 30 和 100 只。按旧名单、共同留样、新名单，沪深 300 上涨家数依次 115/300、107/270、121/300，上涨股成交占比 57.96%、58.87%、58.62%。中证 1000 为 367/1000、327/900、374/1000，成交占比 56.65%、55.99%、55.82%。名单变化没有翻转排序。剔两行业后，分别剩 82/235 和 271/848 家上涨，成交占比却变为 47.79% 和 52.38%。再剔后者成交前三只，只余 49.11%。两边都缺稳健风格优势。

[15 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/etf_flow/trade_date=2026-12-15/part-71205832ff2929116aa0.parquet)样本按同一产品份额变动乘单位净值，35 只估算净申购 77.32 亿元。其中中证 1000 五只合计 +24.61 亿，560010 一只占绝对额 83.8%，去掉后仅 +3.26 亿。[两日相同 3896 家融资余额](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/margin_financing/trade_date=2026-12-15/part-fed9c4137fbc09a9859d.parquet)反而减 6.23 亿元。16 日[净申赎](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/etf_flow/trade_date=2026-12-16/part-2538384fa1ea5f81d1b0.parquet)可估 0/35，[融资](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/margin_financing/trade_date=2026-12-16/part-075e4805b221539576e8.parquet)可核 0/3896。离岸人民币周弱、境内回购平稳，均不能代替当日买盘。下个收盘若剔两行业后的上涨家数及上涨股成交占比都过半，只重评扩散，连续两个收盘保持才撤销集中判断。

**近月升水没有消除跨月风险。** 对照[15 日持仓](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/futures_daily/trade_date=2026-12-15/part-ae874f924e64a849fc8e.parquet)，IM2612 减 27657 手，但 IM2701／2703／2706 分别增 17651／15933／1474 手，净增 7401 手。今日[会员空头前二十](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/cffex_member_positions/trade_date=2026-12-16/part-aa332bb8a125e5dae78e.parquet)在 12 月减 22745 手，其余三月合计增 32529 手。席位和客户不可配对。做空 1 月合约要面对 43.14 点贴水，若现货跌 15 点而贴水收窄 20 点，期货反涨 5 点。买 1 月卖 12 月押注月差回升，还会遇到近月按两小时均价交割，不能假设同刻平仓。单边、跨期与多 IF 空 IM 都不占优。

[收盘模型的 12 月和 1 月](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_radar/part-001.json)均以平价远期选腿。MO 平值 35.40%／30.85%，与 Wind 所示期限斜率正好相反。模型按自然日，Wind 未取得完整计时约定，两者不能拼接。12 月 6300 购、6100 沽实际 Delta 为 +0.272、−0.276，认购减认沽的 RR25 为 −0.96 个百分点，两翼均值减平值为 +0.85 个百分点。[结算另算](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_derivatives/part-005.json)两翼 +0.272、−0.275，RR25 为 −1.04 个百分点。HO、IO 近月模型认购翼离 0.25 超过 0.05，不报标准偏斜。

同为 separate_prices_v3 收盘序列，[15 日](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_history/part-049.json)与[16 日](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_history/part-050.json)的 MO2612 样本皆含 6200 平值，隐波 35.32%→35.40%，但前一日两翼 Delta 为 +0.314、−0.307，均不合格，无法比较 RR 变化。MO2701 的滚动认购翼由 6600 换到 6500。固定 6500 购和 5800 沽，[Wind 前日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/options_surface/trade_date=2026-12-15/part-b27ffb77d0539c84b7fd.parquet)与[当日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/options_surface/trade_date=2026-12-16/part-988ec39f1cb6b1edae63.parquet) Delta 各为 +0.281／−0.261 与 +0.275／−0.255，RR 从 −3.27 收窄至 −2.73 个百分点。12 月 Wind 全部 90 份中，6500 双边持仓最高 15541 手。[模型 14 个执行价与方向组合](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_derivatives/part-003.json)的[绝对 Gamma 峰](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/chat/index_radar/part-001.json)却在 6200。两个峰均不能推断做市商净头寸或结算落点。

### 两个成交异常，检验两种现金流解释

**数据仓全量筛选，本轮核对原始行值。** [12 月 16 日筛选记录](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_stock_candidates.json)的八份明细共 5582 个唯一代码，16:31:30 前取得，剔除 6 只停牌，涨／跌／平 1513／3944／119 与[市场广度](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/market_breadth/trade_date=2026-12-16/part-2cc7ad7fcbd3d4a799e7.parquet)一致。市值五分组可比 5576 只，申万一级同时有效 5216 只。再要求成交至少 1 亿、12 月 10—16 日五日收益及对前五日均额倍数有效，余 2373 只。相对行业与市值组单日均高至少 5 个百分点 123 只，均低至少 5 个百分点 61 只。各取成交额最大一只，以下公司金额除股价外以人民币亿元计。

**中际旭创（300308.SZ）有利润增长，但回款检验更难。** [第 383 行](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/stock_rows/03.csv#L383)收 445 元，成交 206.26 亿，为前五日均额 1.43 倍。单日 +6.41%，超通信／同市值组 6.14／6.80 个百分点，五日分别超 10.12／9.09 个百分点。[公司 12 月 15 日澄清](https://static.cninfo.com.cn/finalpage/2026-12-15/1225726724.PDF)涉及管理层传闻，未提供新订单，不能据此上调盈利。

[10 月 30 日三季报第 2、5、7—13 页](https://static.cninfo.com.cn/finalpage/2026-10-30/1225643953.PDF)显示，第三季收入 277.69、归母 85.87、扣非 90.18，股权投资公允价值损失减少归母约 4.4。前三季收入 695.47、归母 222.38、扣非 221.10，累计非经常收益净额 1.28。高速模块放量，缺同品价格与数量拆分，汇兑损失约 13.87 已在账内，不重复加回。经营现金 80.08 减购建支出 91.61 后为 −11.52。合并净利 240.95 超经营现金 160.87，年初至今应收账款增 110.32、存货增 111.97、应付账款增 66.48，三项净占用约 155.81，差 5.06。加应收票据、应收款项融资并减应付票据变动，差变为 6.74。预付另增 14.33，仍有税费、非现金损益等未分离，余额桥只检验量级。

最有力的反证来自[上年同期报表第 6—9 页](https://static.cninfo.com.cn/finalpage/2025-10-31/1224773075.PDF)。应收账款／前三季收入从 26.77% 降至 24.89%，存货／同期成本从 73.58% 降至 64.05%。经营现金／合并净利虽从 72.06% 降至 33.24%，两项期末资产相对业务量却都下降，不能据此做空需求。

按[注销完成公告](https://static.cninfo.com.cn/finalpage/2026-12-07/1225712494.PDF)的总股本 11.7226 亿股，把 A 价套用于全部股份作每股情景，并非 A、H 两地实际市值。[12 月 15 日购回披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1215/2026121500510.pdf)及[报表转录](https://www.cfi.net.cn/p20261215002007.html)显示 A 股库存 816162 股。剔除库存后按 445 元折合 5212.91 亿，若只愿按全年归母的 20 倍付价，第四季需赚 38.27 亿。压到 15 倍就需 125.15 亿，超过第三季。倍数是敏感性假设，关键风险在估值和现金兑现。等销售回款跟上且库存相对成本未转升，再评直接持股。

**常山北明（000158.SZ）可能在年末扭亏，仍难靠季节性解释现价。** [第 59 行](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/stock_rows/01.csv#L59)收 20.39 元，单日 −10.02%，较计算机／同市值组落后 9.89／9.63 个百分点，五日落后 17.96／20.17 个百分点，成交仅前五日均额 0.70 倍。[12 月 5 日异动公告](https://static.cninfo.com.cn/finalpage/2026-12-05/1225708933.PDF)披露昇腾服务器占前三季采购额 2.30%，无法从采购占比推得利润。

[10 月 28 日三季报第 2—10 页](https://static.cninfo.com.cn/finalpage/2026-10-28/1225628746.PDF)第三季收入 16.10、归母 −0.41，前三季 53.07、−1.55，扣非 −1.67，非经常收益 0.12，含政府补助。合并净利 −1.57、经营现金 −17.55，购建支出另 1.07。按未取整数，现金缺口 15.97，应收增 0.88、存货增 4.97、应付减少 5.39，三项占用 11.24，差 4.73。计入上述票据变化后差达 9.91，预付另增 7.39。公司解释现金同比走弱主要因订单预收减少，不能把缺口全算成坏账。

[2025 年报第 8 页，4 月 3 日发布](https://static.cninfo.com.cn/finalpage/2026-04-03/1225077614.PDF#page=8)显示去年第四季归母 1.89、扣非 1.27、经营现金 14.95。原样重演，全年分别约 +0.34、−0.40、−2.60。按当前 325.96 亿市值和假设的 30 倍全年利润，第四季归母需 12.41 亿，约为去年同期的 6.57 倍。等验收、扣非与回款同时改善再改判。两家公司都不入榜。行业 ETF 不能单独捕捉回款差异，期指主要承担市场风险，直接持股还要承受事件跳空，现阶段空仓更合适。

## 9. 未来24小时／7天风险与下一窗口地图

- **16 日晚**，截点为纽约 03:48、芝加哥 02:48。微型金按上引 CME 常规时段处于交易时段，距北京时间 17 日 06:00 暂停交易尚有 13 小时 12 分钟。[美国 11 月零售](https://www.census.gov/economic-indicators/calendar-listview-2026.html)于 21:30 公布，[纽交所常规盘](https://www.nyse.com/trade/hours-calendars)纽约 09:30–16:00 对应 22:30 至次日 05:00。零售弱而信用走阔，防范盈利下修。零售强而实际利率上行，防范估值压力。信用数据滞后，不能在开盘即确认。[EIA 周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)常规时点为 23:30，重点看原油去库是否伴随成品油累库。
- **国内交易窗口**。按上期所[时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)及[休市表](https://www.shfe.com.cn/services/calenderandholidays/holiday/)，黄金 16 日 21:00—17 日 02:30 属 17 日交易日，日盘 09:00 起。美方数据公布时黄金已交易，不能把这段损益给次日买家。按[中金所年度安排，京报网 2025 年 12 月 17 日转载](https://news.bjd.com.cn/2025/12/17/11469627.shtml)及合约时段，股指期权无夜盘，17 日 09:30—11:30、13:00—15:00 交易，18 日临近交割，按第 5 章的观察时钟处理。17 日收盘的广度无法用在当日上午。
- **17–18 日**，[欧央行利率决议](https://www.ecb.europa.eu/press/calendars/weekly/html/index.en.html)17 日 21:15，[日本央行会议](https://www.boj.or.jp/en/mopo/mpmsche_minu/index.htm)17–18 日，结果无固定分钟。若日元急升且股波放大，先重估融资交易平仓风险。汇率单动不等于杠杆踩踏。
- **22 日纽约交易日**，[美国财政部 11 月 4 日融资计划](https://home.treasury.gov/news/press-releases/sb0678)列 12 月 20 年债增发 130 亿美元，[暂定拍卖表](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf)列 17 日公告、22 日拍卖，北京时间关注 23 日凌晨，确切时点以公告为准。若长端独自上行，须区分供给折让与增长重估，[美联储 Kim–Wright 模型](https://fred.stlouisfed.org/series/THREEFYTP10)15 日更新，10 年零息债期限溢价从 8 日的 89.71 bp 降至 11 日的 84.74 bp，至此仍在压缩，之后不能用曲线斜率代填。

## 10. 最终行动四行

A. 继续空仓，信用与市场广度均不足以支持普遍加风险。  
B. 17 日 09:35 仅在远期落在 6195—6205、两腿卖一合价不超过 94 点且同步有量时复核 MO2612 双买，按第 5 章取消条件处理。  
C. 观察美国零售公布后的利率和信用，17 日收盘再查剔除通信、电子后的上涨家数与成交占比。  
D. 回避把 AU2702C848 当作无条件保护，也不押注 6200 必然成为指数结算点。

