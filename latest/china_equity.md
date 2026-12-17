# A 股收盘 Radar｜多了 1,213 家上涨，中证 1000 只多了 7 家

交易日 **2026-12-17**｜信息截点 **2026-12-17 18:52 北京时间**｜Wind 日盘，[权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/chat/radar_screen.json) `5feb58eb90ba487a6b487e3d8532302277dbb1f4`；股指交叉核对用 [商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/index_derivatives/index.json) `daccc1373d757dc8bb27e0f2d3e389f6b5689d01`。

## 一、市场判断

**继续空仓。** 如果想买的是今天显著好转的那批小股票，买中证 1000 会买错一篮子。等明天收盘看：剔除电子、通信后，调样前后都在中证 1000 里的 778 家，能否有至少 390 家上涨，而且这些股票按当天和前一日成交额计算的占比均过半。

**今天的事实。** 全 A 上涨家数从 [1,513](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/market_breadth/trade_date=2026-12-16/part-2cc7ad7fcbd3d4a799e7.parquet) 增到 [2,726](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/market_breadth/trade_date=2026-12-17/part-9cfa4687869a92f1a5ce.parquet)。按 [12 月 16 日](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/stock_daily/trade_date=2026-12-16/part-68dd7873cff080cf2df3.parquet) 的有效股票总市值排序，固定最小两个五分位的 2,231 家（最高约 40.28 亿元），[今天](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/stock_daily/trade_date=2026-12-17/part-06568ebabf549eefbafc.parquet) 全有成交，391 家上涨变成 1,348 家。净增 957 家，占全 A 增量的 **78.90%**，却只占今日成交的 **8.71%**，与今天中证 1000 的成分交集为 **零**。即使拿掉北交所，这组仍有 1,183/1,901 上涨。其余股票只有 1,378/3,346 上涨。这里比的是两天涨家数的净差，不是有 957 家连续流入资金。

**未来 1–5 个交易日（12 月 18–24 日）。** 更像小市值先修复、指数继续分化。若只排跟踪顺序，1000 在 300 之前；对相对强弱把握中等，对 1000 绝对上涨把握较低。前者有多日价格和均线支持，后者尚缺多数成分的参与。也不反手空：只要集中在少数股票的成交能撑住指数，做空一样可能亏。

**资金只证实到昨天。** [12 月 16 日的五只中证 1000 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/etf_flow/trade_date=2026-12-16/part-69e6c14fff3a363e11b5.parquet) 均有净申购，合计估计 70.17 亿元；[今天的份额与净值](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/etf_flow/trade_date=2026-12-17/part-dbd15c18087e8e334968.parquet) 仍未确认。既不能把昨天的份额变动当作今天买盘，也不能把期指减仓当作机构出逃。

## 二、市场内部发生了什么

[指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/index_daily/trade_date=2026-12-17/part-05744a7f42301cf2842c.parquet) 7/7，最晚 18:23:53 取得；全 A 广度最晚 18:24:04，逐股行情与分组相关字段最晚 18:24:32。均为北京时间，取得时间不等于收盘时已知。下表“涨额占比”指当日上涨股票的全部成交额占该组有效成交额，不是主动买入比例。

| 12 月 17 日 | 指数收盘点位／日涨跌 | 涨／跌／平 | 个股收益中位数 | 涨额占比 |
|---|---:|---:|---:|---:|
| 全 A，5,577 家 | 不适用 | 2,726／2,615／236 | 0.00% | 52.46% |
| 当日总市值最小 1,000 家，998 家有效 | 不适用 | 588／344／66 | +0.28% | 57.85% |
| 中证 1000 | 6,203.24／+0.17% | 381／586／33 | −0.32% | 53.09% |
| 沪深 300 | 3,992.54／−0.07% | 109／182／9 | −0.30% | 52.99% |

全 A 成交 13,604.15 亿元，较昨天 14,107.79 亿元少 3.57%。上证综指 −0.17%、上证 50 −0.19%、中证 500 −0.39%、科创 50 −0.27%，创业板指 +0.31%。1000 自身的涨家只从 374 增到 381，站上 20 日线的比例反从 80.06% 降到 78.06%（两天各 998 家可算），仍显著高于 300 的 47%（141/300）。真正在修复的最小千家却有 **8 家涨停、17 家跌停**，中证 1000 是 14 比 1。押前者的反弹和买后者的指数，连要承担的尾部风险都不同。

**行业分布也不是普涨。** [申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/sector_rotation/trade_date=2026-12-17/part-2ea7f7945841605446c8.parquet) 31 个指数仅 8 个收红，12 个行业的上涨股过半；二级林业Ⅱ缺涨跌幅，不混入分母。通信 +1.53%（88/122 涨），电子 +0.48%（297/495 涨），传媒 −0.91%（34/129 涨）。只剔通信，全 A 涨额占比就由 52.46% 降到 49.42%；只剔电子仍有 50.55%。按昨日名单把两者都剔除，其余固定 4,959 家全有有效收益，2,341 涨、2,392 跌、226 平，涨额 4,159.82/9,019.49 亿元，**46.12%**。比昨天的 23.19% 涨家占比好得多，但两项都未过半。

**数据仓全量筛选，本轮核对原始行值。** [筛选正文](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/chat/radar_stock_candidates.json) 标记 computed、广度 matched。逐片核字节与 SHA-256，8 片 CSV 合计 5,582 个不重复代码，剔 5 家停牌，涨跌平与成交总额对上。5,577 家有市值组，360 家无一级行业，能同时比两组的有 5,217 家。五日收益连乘 12 月 11、14–17 日收益率，成交额倍数为当日金额除以前五交易日均额，分别 5,573、5,572 家可算。两项均齐、两组可比且当日成交至少 1 亿元的 2,247 家中，同时跑赢两组当日中位数至少 5 个百分点的 131 家，同时跑输的 37 家；各取成交额最大者。

- [东山精密 002384.SZ，第 200 行](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/chat/stock_rows/02.csv#L200)：81.84 元，+6.12%，成交 137.71 亿元，前五日均额的 2.01 倍，五日 +9.96%。相对电子 +5.65、相对最大市值组 +6.58 个百分点。它在 300、不在 1000；剔掉它，300 涨额占比从 52.99% 减至 51.28%，仍过半。
- [常山北明 000158.SZ，第 59 行](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/chat/stock_rows/01.csv#L59)：18.40 元，−9.76%，成交 76.98 亿元，前五日均额的 0.86 倍，五日 −27.56%。计算机个股中位数 +0.82%、最大市值组 −0.46%，分别落后 10.58、9.30 个百分点。两个样本都没法代表中证 1000，前者也不足以独自解释大盘的成交集中。

## 三、最值得分辨的两种解释

第一种解释是**小股票在指数外反弹，指数内上涨集中在少数放量股**。最有力的反驳是：1000 的趋势其实还在，资金先通过 ETF 进场，成分股只是暂时没跟上。区分这两种解释，最有效的是把名单、权重和起点依次固定下来。

### 把今天的价格放回调样前的名单，排名就翻了

以 [12 月 11 日](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet) 的 Wind 成分标记划分旧、新样本，14 日和 17 日名单一致。所有组都只代入 17 日同一批有效收益和成交额。每格依次列 **上涨家数／有效家数；涨额占比**。这是把今天的行情套回不同名单，不是重编指数收益。

| 口径 | 中证 1000 | 沪深 300 |
|---|---:|---:|
| 旧名单 | 385/1,000；52.32% | 101/300；53.12% |
| 留样 | 337/900；51.98% | 95/270；53.90% |
| 调出 | 48/100；54.39% | 6/30；24.41% |
| 调入 | 44/100；60.30% | 14/30；46.52% |
| 新名单 | 381/1,000；53.09% | 109/300；52.99% |

1000 的涨家占比始终略高，但按成交额看，旧名单落后 0.80 个百分点，留样落后 1.92 个百分点，只有新名单领先 **0.09** 个百分点。再保留新名单和今天的涨跌符号，仅把权重换成昨天的成交额，1000 变成 **44.74%**，300 为 **49.36%**。成交向当天赢家集中的现象是真的，不能据此断言昨天活跃的资金都在买进。总市值前 300 与沪深 300 也只重合 260 家。

### 少算一天，是谁改变了结论？

[1000 减 300](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/analysis/style_relative_performance/trade_date=2026-12-17/part-e8b3b5bad1de98af6126.parquet) 的 1、3、5、10、20 日累计收益差依次是 +0.24、+0.62、+0.85、**−0.12**、+4.26 个百分点。十日从 [12 月 3 日的 6,315.79 和 4,059.93](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/index_daily/trade_date=2026-12-03/part-4c52e9a00d3a994ca764.parquet) 起算，两者分别跌 1.78%、1.66%。相对趋势有支持，但也有一段两个都跌、1000 跌更多的窗口。

对上述 4,959 家取六天收益都完整的 4,956 家，逐日连乘涨跌幅，百分数四舍五入到八位后再判断正负。昨天五日累计为正的有 **3,441** 家；只拿掉 [12 月 10 日](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet) 那天，剩下 11、14、[15](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/stock_daily/trade_date=2026-12-15/part-3d6f669c840ced57e432.parquet)、16 日，已降到 **2,300**；再加今天，回升至 **2,361**。保留 10 日并加今天则是 **3,443**。所以五日上涨面跌破一半，主要是起点滚动，不能说今天有一千多家股票转弱。反过来，1000 留样剔电子、通信后的 778 家，五日有 408 家上涨，若从 14 日收盘起算，仅 289 家上涨。**旧涨幅还在，不等于正在扩散。**

### 资金：不是所有 ETF 申购都靠一只撑起来

[12 月 15 日](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/etf_flow/trade_date=2026-12-15/part-71205832ff2929116aa0.parquet) 至 [16 日](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/etf_flow/trade_date=2026-12-16/part-69e6c14fff3a363e11b5.parquet) 份额逐只相减（份）乘 16 日单位净值（元），35/35 与仓内估值相符，17 日 18:23:18 前取得。[折算与净值检查](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/equity_features.py#L184-L199) 中折算字段为空而非确证为零，16 日无事件标志，未触发净值跳变保护。下表每组 5 只，金额为亿元，集中度为最大单只绝对额除以组内绝对额之和。

| 跟踪指数 | 净申赎估计 | 绝对贡献最大产品／有符号金额 | 集中度 | 其余四只 |
|---|---:|---:|---:|---:|
| 上证 50 | −0.06 | 510100／−0.08 | 66.97% | +0.01 |
| 沪深 300 | +9.92 | 510310／+4.49 | 39.98% | +5.44 |
| 中证 A500 | −6.46 | 159352／−2.59 | 31.16% | −3.87 |
| 科创 50 | +33.42 | 588080／+34.59 | 95.39% | −1.16 |
| 中证 1000 | +70.17 | 560010／+39.45 | 56.22% | +30.72 |
| 中证 500 | +42.67 | 159922／+23.80 | 55.77% | +18.87 |
| 创业板指 | −4.96 | 159915／−3.09 | 51.99% | −1.87 |

科创 50 移除一只就翻负，1000 却不是。560010 新增 15.24 亿份 × 2.5886 元，拿掉后其余四只仍全正。合计 35 只净增约 144.71 亿元，剔 560010 余 105.26 亿元。它支持“申购并不依赖单只产品”，不能识别最终持有人或套保腿。17 日 18:25:52，35 只份额与净值全与前日相同、来源确认 0/35，全有待披露标志，故不是零申赎。

[16 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/margin_financing/trade_date=2026-12-16/part-0f9dd210b1fa3bfdccdc.parquet) 于 17 日 18:23:30 前取得。沪深北逐股余额可比 1,681、1,859、356 家，共 3,896 家，融资余额 20,646.74 亿元；与 15 日同股比减少 362,049,331 元，买入减偿还为 −362,049,330 元，两者差 1 元。独立 EDB M0075992 行的市场**两融**余额为 22,300.75 亿元，不能拿两数之差推算融券。[17 日](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/margin_financing/trade_date=2026-12-17/part-aea0639137639d17fc32.parquet) 对应逐股匹配均为 0，EDB 行也未到，不能验证今天有杠杆跟进。

### 临近交割，先看同合约，再谈方向

[16 日](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/futures_daily/trade_date=2026-12-16/part-bacaca3f57b78a472308.parquet) 与 [17 日](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/futures_daily/trade_date=2026-12-17/part-a7c6d05d2c7bb42df15d.parquet) 同代码核对。下表按 2612／2701／2703／2706 排列；基差是 [期货收盘减现货收盘](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/futures_basis_spread/trade_date=2026-12-17/part-5a64a36afd7ffdefe472.parquet)，非结算。18:24:43 前取得，和 [商品仓日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/index_derivatives/part-001.json) 16/16 收盘、结算、成交、持仓一致，商品主力基差率的小数乘 100 才可与权益百分数比。两仓同源，只计一次。

| 品种 | 各月收盘基差（点） | 各月持仓日变动（手） | 四个月总持仓／变动（手） |
|---|---|---|---:|
| IF | +2.86／−29.34／−86.14／−173.14 | −25,003／+9,950／+7,843／+1,712 | 294,640／−5,498 |
| IH | −5.24／−20.64／−63.44／−111.84 | −10,563／+3,109／+2,106／−114 | 98,761／−5,462 |
| IC | +14.59／−36.61／−141.01／−318.01 | −30,240／+8,206／+8,486／−965 | 288,013／−14,513 |
| IM | +6.76／−33.44／−140.04／−318.84 | −58,631／+13,366／+13,265／+1,327 | 513,060／−30,673 |

按日成交最大选月，IM 从 2612 换到 2703。连续拼接会把 [昨天](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/futures_basis_spread/trade_date=2026-12-16/part-1f9125acdd74dec4acd3.parquet) 的 +8.86 点变成今天的 −140.04 点，像是突然转空。其实昨天 2703 已经贴水 150.14 点，同一合约反而**收窄 10.10 点**。相对 2612，其余三个月净增 27,958 手，相当于近月减仓的 47.68%，不是实际移仓比例。[当日会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/cffex_member_positions/trade_date=2026-12-17/part-1695367d98f2cabf41f4.parquet) 最晚 18:25:46 取得，IM2612 多、空各前 20 席报告变动 −46,296、−46,183 手；两榜同时出现的 16 席的多仓变动减空仓变动为 −668 手，无法证明单边空头回补。

[30 分钟期指](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/futures_intraday_30m/trade_date=2026-12-17/part-cc6a76ddf119a144c78c.parquet) 和 [对应现货](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/analysis/index_intraday_30m/trade_date=2026-12-17/part-01232354ddf387ab3175.parquet) 给了更强的反证：11:30 到 15:00，IM 四个月总持仓从 493,314 回到 513,060 手，1000 却从 6,210.09 滑至 6,203.24；IM2701 相对现货的贴水由 45.29 缩到 33.44 点。下午有增仓、有贴水修复，但现货并未同步上行。半小时端点不证明盘中先后或谁主动下单。

### 期权：斜率能翻，风险不一定翻

[Wind 逐腿](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/options_surface/trade_date=2026-12-17/part-171e1493729d1cf6af5e.parquet) 最晚 18:26:19 取得，2,196 张中 1,981 张有 IV，`us_impliedvol` 乘 100 为百分数。按有效配对中最接近现货的执行价，[12 月／1 月](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/analysis/option_expiries/trade_date=2026-12-17/part-00863a1a7bbad7eaad19.parquet) 平值 IV：HO 2750 为 12.07%／12.05%，IO 4000 为 15.69%／16.30%，MO 6200 为 28.74%／29.41%。[昨日期限表](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/analysis/option_expiries/trade_date=2026-12-16/part-5717846b590e5dd2af58.parquet) 的 HO 近月滚动行权价为 2800；若固定 2750 才是 [12.28%](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/options_surface/trade_date=2026-12-16/part-988ec39f1cb6b1edae63.parquet) 到 12.07%。IC 不借用其他标的的偏斜。

MO 近月有效 IV 89/90，C6300 的 Δ 为 +0.2315，最近的 P6100 为 −0.1893，偏离 0.25 达 0.0607，超出 [0.05 容差](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/wind_market_pack_20261201/process/enhanced_build.py#L75-L89)，所以没有可靠的近月 25Δ 风险逆转。1 月有效 54/54，C6500（+0.2763）29.08% 减 P5800（−0.2406）32.20% 为 −3.12 个百分点；下翼更贵，不给出指数方向。

两仓 98 个重叠合约的收盘、量、仓一致。用同一组 [MO 6200 收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/index_derivatives/part-003.json)，近／次月购沽分别为 49.2/42.4、190.8/226.8 点。[商品仓模型](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/index_derivatives/part-005.json) 以 15:00 为时点、利率假设 1.5%，Black–76 多档平价远期 6,207.40／6,162.80，对应购沽 IV 均值 35.28%／30.01%，与 Wind 的期限斜率相反。把远期统一改成同档平价反推，按 1/365、29/365 得 35.30%／30.01%；换成假设的 1/242、20/242 得 28.74%／29.43%。总方差 σ²T 分别仍约 0.000341、0.00716。计时就足以翻转年化斜率，这不是对 Wind 算法的认定，更不是日历套利。权益仓中这四腿均无有效盘口，商品仓 [近月](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/index_books/part-001.json)、[次月](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/index_books/part-002.json) 的 15:39:12 厂商时钟未经验证。

[12 月 18 日到期通知](https://cfc108.com/zxjtqh/2026-12/10/article_2026121013504137110.shtml) 与 [中金所交割规则](https://policy.mofcom.gov.cn/claw/clawContent.shtml?id=100444) 指向最后两小时指数算术均价，不是最后一笔。即使能按两腿历史收盘合计 91.6 点买到 6200 跨式，未计费的盈亏平衡点也要看交割均价 6,108.4 和 6,291.6。假设下午第一、第二小时均价分别 6,200 和 6,320，收在 6,320，交割取 6,260；每组按 [100 元/点](https://jrj.wuhan.gov.cn/ztzl_57/xyrd/dcczbsc/202207/t20220720_2009481.shtml) 反亏 3,160 元。用收盘计算会误报盈利 2,840 元。

## 四、下一次怎么验证

**主观察只看同一篮子的扩散。** 12 月 18 日收盘，冻结上述 900 家留样中按今天申万一级剔除电子、通信后的 **778 家**。今天 270 家上涨，涨额占 47.86%；按昨日成交额固定权重，只有 40.58%。明天若至少 390 家较当日有效前收上涨，且这些股票分别占这组 18 日和 17 日成交额的比例均严格大于 50%，才把“局部反弹”改为“指数内扩散”。多数门槛是本期验证条件，不是经回测的入场信号。停牌或缺报不换股，不足以确认的一律待定。只过家数或只过成交额，都继续等。

**再看两个问题。** 若扩散同时伴随 1000 收盘高于今天的 6,203.24 且日收益跑赢 300，才把相对偏好升级为绝对方向的研究对象；若只是 300 跌得更多，不升级。17 日 ETF 数据补齐后，去掉最大绝对贡献者仍净申购，才支持份额增加有延续性；若转负或缺报，撤掉资金解释，不否认已经发生的价格变化。

**为什么最强替代仍不如空仓？** 要的是指数参与，先研究五只中成交最大的 [南方 512100](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/etf_flow/trade_date=2026-12-17/part-dbd15c18087e8e334968.parquet)（2.531 元、30.84 亿元），不先加杠杆。用昨天收盘至今天收盘作同额对照，并非成交回测：按昨现货 × 200 元约 123.85 万元，配 489,900 份 ETF，[2.528](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/etf_flow/trade_date=2026-12-16/part-69e6c14fff3a363e11b5.parquet) 到 2.531 毛增 1,469.70 元；一手 IM2701 从 6,149.4 到 6,169.8 毛增 4,080 元，里面 **1,939.06 元来自贴水收窄**。若每边假设损失一个最小价位，ETF 吃掉 979.80 元，期指吃掉 80 元，均未计另付佣金。若现货再涨 10 点、贴水反向扩大 12 点，IM 反亏 400 元再加费用。ETF 没有这一腿，却跟不到指数外的 2,231 家，而且有 [T+1 及价位约束](https://www.sse.com.cn/assortment/fund/etf/question/)，[场内收费以券商为准](https://www.sse.com.cn/disclosure/fund/announcement/c/new/2026-11-30/512100_20261130_SFMY.pdf#page=3)。没有可靠的确认后报价、折溢价和可验证的收益空间，两者都只观察。

[交易日历](https://www.sse.com.cn/disclosure/dealinstruc/closed/c/c_20251222_10802510.shtml) 下今晚无股指夜盘，12 月 18 日 [ETF 开盘集合竞价](https://www.sse.com.cn/lawandrules/sselawsrules2025/stocks/exchange/c/c_20260424_10816482.shtml) 09:25 撮合、IM 09:30 开始交易。本次要求完整日终分区到齐，不抢周五收盘或盘后定价；若周末前核齐，最早 12 月 21 日开市重新询价。届时 2612 已不存在，条件通过也不自动建仓。

