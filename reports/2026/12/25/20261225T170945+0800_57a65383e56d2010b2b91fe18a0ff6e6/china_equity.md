# A 股收盘 Radar｜沪深300的防守有多宽

交易日 2026-12-25（周五）｜北京时间信息截点 2026-12-25 16:38。China-Equity-Engine [829da495c419dbd1eb55c688723b79f736f6e917](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json) 于16:11:46发布。数据为 Wind，指数、广度、行业分别取至16:09:28、16:09:36、16:09:55。午后走势仅用已结束的行情。

## 1. 市场判断

**继续空仓。** 未来1至5个交易日，我偏向大盘相对抗跌，绝对方向偏弱，确信中等。最想承担的风险是买一手沪深300股指期货 IF2701、卖一手中证1000股指期货 IM2701。两者[15:00收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)分别为3885.0、5904.8点。从这里再做一遍今天的防守交易，若只回到[13:45价差高点](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-25/part-337153f51bf937f0df36.parquet)，扣费赚3,320元，计划亏损却有15,180元。只有价差回落、真实成分仍显示防守，才值得试。

[全A上涨735/5577，20日收盘新低2759/5551](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-25/part-dfd280a3da56dd1c4cc1.parquet)。小盘确实弱。最值得质疑的是这种差异明天还能持续多少。剔除两类金融股后，300的上涨股成交占比反而落后4.22个百分点。[今天35只ETF均待披露](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-25/part-e11449a5a1e5eea1a860.parquet)，没有证据把防守归为新增资金。

距截点24小时内没有境内股指期货交易。周末可能失去的是周一的入场价。若两腿开市就重回周五盘中最强价差，空仓少拿毛差4,320元，但已无法按周五收盘新建仓。按[常规时段](https://futures.cmschina.com/main/busihall/transaction/riskmanage/tradingtime/index.shtml)，最早连续交易时点为[中金所2026年日历（中信期货转发）](https://www.citicsf.com/e-futures/content/000509/819778)下的12月28日09:30，具体研究窗口见第四节。

## 2. 市场内部发生了什么

[指数日线](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-25/part-aaeb32b1aa31691f9796.parquet)按前收计算，[广度](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-25/part-dfd280a3da56dd1c4cc1.parquet)按当日有效个股统计。表末列以同一范围内有收益的股票成交额为分母，不能据此认定净买入。

| 指数 | 收盘点 | 1日 / 5日 / 20日，% | 上涨家数 | 个股中位，% | 上涨股成交占比 |
|---|---:|---:|---:|---:|---:|
| 上证50 | 2751.70 | −0.27 / −1.11 / −2.93 | 21/50 | −0.30 | 42.00% |
| 沪深300 | 3902.84 | −0.68 / −2.20 / −3.94 | 109/300 | −0.44 | 31.33% |
| 中证500 | 6317.77 | −1.46 / −2.47 / +0.07 | 153/500 | −0.94 | 27.92% |
| 中证1000 | 5930.48 | −2.21 / −3.26 / −0.88 | 198/1000 | −2.05 | 26.36% |
| 全A | — | — | 735/5577 | −3.21 | 24.50% |

**前一天量缩，尾部已经先走弱。** [23日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-23/part-6d4708d26001555ba754.parquet)至[24日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-24/part-d5434910042db23b2ee1.parquet)，成交从13,190亿降至12,058亿元，上涨股从717/5575升至2943/5573，20日收盘新低却从791/5552增至979/5550。今天成交回升2.42%到12,350亿元，近一半可比股创收盘新低，只有22.09%在20日均线上。表面缩量包含两种行为，指数修复和弱股继续下探。今天后者占了上风。

[申万一级31个行业](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/sector_rotation/trade_date=2026-12-25/part-7ed6f3ef07e242d88909.parquet)有26个下跌。电子跌3.89%、通信跌3.51%，过去五日分别跌9.54%、12.25%。非银金融涨0.82%、银行涨0.75%，家电仅涨0.0005%。[逐股剔除电子与计算机](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)后还有645/4746上涨，中位数−3.05%。这一检验保留未分行业者，依然足以排除只有科技股下跌的说法。

**数据仓全量筛选，本轮核对原始行值。** [筛选及六个源分区](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_stock_candidates.json)覆盖5585只，8个分片按代码无重复。剔8只停牌后，735涨、4788跌、54平。市值五分位可比5577只，申万一级可比5214只，缺行业的363只不进双重比较。五日取21日至25日复合收益，量比取今日成交额除以18日至24日五个交易日均额，两项各5568只有效。再要求两类同行可比、成交至少1亿元，剩2279只。单日同时领先或落后两组中位数至少5个百分点的各有130、139只，各核成交额最大者。

- [电科网安 002268，02.csv 第90行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/02.csv#L90)涨5.16%，比计算机和同市值组高8.00、6.21个百分点，五日分别领先5.89、4.91个百分点。成交约等于此前五日均值。个股的逆势不足以证明行业反转。
- [瑞芯微 603893，07.csv 第245行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/07.csv#L245)跌10%，比电子与同市值组低5.26、8.95个百分点，但五日仅落后电子0.34个百分点。对它的解释更依赖观察窗口，不能用单日跌停推断新增公司利空。

## 3. 最值得分辨的两种解释

**第一种解释是大盘多数成分都相对抗跌。第二种解释是金融股撑起了成交优势，指数的领先会很快回吐。** 目前前者更能解释家数，后者对是否愿意追价更重要。

把[12月11日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)按代码对齐，新名单与[25日实际标记](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)相同。固定25日有交易、有收益且成交额为正的股票，重算如下。最右列按当日申万一级去掉银行与非银后另算。

| 名单 | 沪深300涨股 / 有效 | 中证1000涨股 / 有效 | 上涨股成交占比，300 / 1000 | 剔金融后，300 / 1000 |
|---|---:|---:|---:|---:|
| 旧 | 122/300 | 196/1000 | 35.68% / 25.64% | 25.79% / 25.09% |
| 留样 | 109/270 | 184/900 | 35.29% / 25.98% | 24.83% / 25.35% |
| 新 | 109/300 | 198/1000 | 31.33% / 26.36% | 21.61% / 25.83% |

300调入30只中零上涨，成交342.50亿元，剔除30只里13只涨。1000调入和剔除各100只，分别14、12只涨。换样使两指数成交占比差从10.05缩至4.97个百分点，剔金融时更从+0.70翻成−4.22。后者仍有70/254对184/972上涨。共同留样内，两组各至少5只的16个行业中，300有15个行业的收益中位数更高。真实指数包含金融，这项反证削弱的是延续性，保留了今天的防守结论。

市值前300与沪深300相交257只，末1000与中证1000交集为零。末组33/996涨不能拿来给IM定方向。[18日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)起算到[24日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-24/part-fbeaa4e0ae6144c75a5a.parquet)，300相对1000还落后0.46个百分点，到25日改为领先1.06个百分点。若拉至20日又落后3.07个百分点。今天的横截面不足以支持持续一个月的风格轮动。

**资金能证实的上限。** [24日ETF原件](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-24/part-51948924956957e9fdd5.parquet)的35只份额及净值在25日16:08补齐，事件标记无异常。用份额变动乘净值估算，35只净申购91.49亿元。下表每组5只，金额为亿元，集中度等于最大单只绝对贡献除以组内绝对额之和。25日35只未确认，不能平移。

| 跟踪指数 | 净额 | 最大贡献及代码 | 集中度 | 剔除后 |
|---|---:|---|---:|---:|
| 上证50 | −0.71 | 510050 −1.25 | 68.0% | +0.54 |
| 300 | +31.45 | 510300 +29.39 | 89.6% | +2.05 |
| 500 | −8.76 | 510500 −7.12 | 77.9% | −1.64 |
| 1000 | +11.59 | 159845 +28.18 | 62.1% | −16.59 |
| 科创50 | +62.89 | 588080 +75.06 | 86.0% | −12.17 |
| 中证A500 | −3.75 | 563360 −1.80 | 35.2% | −1.95 |
| 创业板指 | −1.21 | 159948 −1.07 | 35.9% | −0.14 |

[24日融资](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-24/part-cd1031951364772e5f2c.parquet)同样本3898只余额20,451.83亿元，日减13.97亿元，买入减偿还为−14.01亿元。独立EDB两融合计22,137.35亿元，包括融券。[25日沪深北逐股余额](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-25/part-4ffa9f0c5898de86e011.parquet)分别覆盖0/1681、0/1860、0/357，该日分区尚无独立总额行。尚不能判断今天有无集中强平。

**期货没有显示简单的换月。** [25日四个月持仓变化](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)按2701、2702、2703、2706排列，IF为+2282、+956、+4433、+1166手，IM为+5235、+1678、+18956、+4713手。两个品种总持仓都增。以收盘减现货，[1月基差](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_basis_spread/trade_date=2026-12-25/part-33d4c579ff0fb71ad3d6.parquet)为−17.84、−25.68点。[中金所会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cffex_member_positions/trade_date=2026-12-25/part-c374cf10bc90ae0325c0.parquet)16:11取得，IM2701多空两榜各前20席分别增4694、5525手，按同时上榜14席算净变−986手，3月同时上榜16席却是+792手。席位不等于最终客户。

[24日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-24/part-555ec03de6923816fb59.parquet)与[25日Wind逐腿](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)显示，1月15日到期的MO平值从6100换到5900，IV均值28.59%升到30.19%，固定5900则从30.235%降到30.19%。[当日按到期日汇总](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet)的HO、IO平值为10.61%、14.71%，IC无同标的中金所期权。MO当日6200购和5600沽的Delta为+0.2549、−0.2392，购减沽为−5.05个百分点。前日同两腿为+0.3516、−0.1811，均超出25Δ±0.05，不能把滚动偏斜加深全算成抢购保护。用MO买跌还须跑赢时间损耗，无法隔离大小盘相对收益。

## 4. 下一次怎么验证

**主观察只选一项。** 12月28日收盘，固定25日两份成分及行业标记，剔银行与非银，用当日有效涨股成交占比再算300减1000。零是排序翻转线。转正说明防守扩展，继续为负且1000连上涨家数占比也反超，就撤回相对偏多300的判断。结果分裂或覆盖不全，保留低确信判断。它只影响后续判断，不给上午的交易补票。

**下一次可承担的风险。** 只研究周一日内多1手IF2701、空1手IM2701。按[合约乘数及跳点](https://futures.cmschina.com/plat_files/upload/png_upload/20240311/202403111710135189153.pdf)定义组合价 S＝300×IF−200×IM，单位元，买入取IF卖一与IM买一，退出取反向盘口。名义116.55万对118.096万元，接近等金额，仍有行业和市场敏感度差异。[24日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)至25日，S从−31,700到−15,460，多腿亏6,600、空腿赚22,840。现货复刻赚18,782.49，基差吃掉2,542.49。上证50更抗跌，但按[IH2701收盘2742点](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)算，一手82.26万元，配一手IM留下35.836万元名义净空，IF组合仅1.546万元。若只空IM，反弹[24日的64.6点](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)即毛亏12,920元，风险更依赖市场整体方向。

- 开仓仅看一次。12月28日10:00，按同步行情和25日名单，以当日已交易且有有效涨跌的真实成分累计成交额计算，要求300的上涨股成交占比仍高于1000。若两组行情不全或不领先就撤。通过后只在10:00至10:05等两腿足量、同步、可锁定的 S 在−22,500至−21,600元，最多一组。盘初到成交前若可平价已≤−29,640或≥−11,140，或窗口结束，取消。不能锁两腿就放弃。两项分别约束防守是否仍在和买价是否值得，未来先后顺序目前未知。
- 成交后按可平价首次到−11,140止盈，跌至−29,640止损，余仓14:55退，不加仓。目标取周五最好的5分钟收盘价差，止损取周五收盘再走一遍[23日至24日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet)的−14,180元。盘初观察半小时和五分钟限时均是本次执行假设。若IM仍为5904.8，IF为3863.2可得−22,000，价差有交集，实际还须成分条件成立。
- [IF](https://chinaexchangecirculars.com/zh/parameters/cffex/if/)与[IM](https://chinaexchangecirculars.com/zh/parameters/cffex/im/)12月24日参数转录按开仓万分之0.23、平今万分之2.3，名义近似不变合计594元。四次单腿各一跳合计200元，余206元预留加佣和资金占用，全程取1,000元，压力1,200元。按两腿各12%未抵扣约占28.16万元，实盘先核当日费率、限幅与交易时段。以下均为一组，参考收盘不代表成交。

| 买入S，元 | 目标净利 | 计划净损 | 净盈亏比 / 二态保本胜率 | 14:55回到−15460 |
|---|---:|---:|---:|---:|
| −15460 | 3320 | 15180 | 0.22 / 82.05% | −1000 |
| −22500 | 10360 | 8140 | 1.27 / 44.00% | +6040 |
| −21600 | 9460 | 9040 | 1.05 / 48.86% | +5140 |

二态门槛不代表胜率。压力成本下等盈亏要求 S≤−21,590元，按20元组合步幅向下取整。在−21,600买入时，压力净利9,260元、净损9,240元，全程再多花10元就只剩一比一。因此实际预计总成本高于1,200元即放弃。下界限制回撤深度，约为前一日逆向变化的一半。若反弹只到周五收盘，限价入场也仅赚5,140至6,040元。周五09:40的五分钟价差已经越过未来撤销线，即便随后回到区间，也不能当作策略盈利样本。若S在−22,000入、跳到周五09:40的−34,080才可平，净亏13,080元。即使300相对跑赢，贴水变化或一腿未成交也能亏钱。极端情况下以上日结算为基准，IF连续下限、IM连续上限，每日各按10%且结算跟随限价，从周五收盘参考起一轮、两轮约亏23.46万、46.97万元，保证金可追缴。限价条件只是控制第一笔的代价。若真实防守没有延续，便宜也不做。
