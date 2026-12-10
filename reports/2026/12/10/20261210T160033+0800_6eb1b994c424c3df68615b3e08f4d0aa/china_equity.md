# A股收盘 Radar｜4,671只股票上涨，多少收回了昨天的跌幅？

交易日 2026年12月10日｜北京时间信息截点 2026年12月10日 15:44｜[权益数据 d855f8f](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/chat/radar_screen.json) · [股指期权 522acac](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/index_radar/part-001.json) · [研究规则 a8dfaba](https://github.com/farfromexact/AI-prompt-repository/blob/a8dfaba78a5194d745082ee456cfcee55c90b38f/compiled/human_readable/radar_run.md)

## 1. 市场判断

**空仓继续等，先看明天收盘，昨天跌过的股票能否有过半收复失地。** 未来一至五个交易日，倾向于震荡修复，对中小盘持续领涨的信心中等偏低。今天的反弹很广，但把两天连起来看，昨天的亏损并没有普遍补回。中证1000股指期货 IM2701 收于 6,109.6 点，午后持仓增加时贴水反而加深，暂不追多。[期货收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_daily/trade_date=2026-12-10/part-1874862556efb2370b8a.parquet) · [期货分时](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_intraday_30m/trade_date=2026-12-10/part-edc7bb0ae2089ce740e5.parquet) · [对应现货](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/analysis/index_intraday_30m/trade_date=2026-12-10/part-9738445c1fbe7a40ff05.parquet)

把 [12月9日逐股行情](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/stock_daily/trade_date=2026-12-09/part-1c40504f6cb0a5351487.parquet) 中下跌的 4,463 只锁定，按代码匹配 [12月10日逐股行情](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/stock_daily/trade_date=2026-12-10/part-cb055d91dbd41d0d6d92.parquet)，今天有 3,932 只反弹，占 88.1%。其中只有 **1,615 只**两日累计转正，占昨日下跌股的 **36.19%**，171 只打平，另外 **2,146 只**虽然上涨，仍未补回昨天的损失。换句话说，昨天每十只下跌股里，今天约九只反弹，约四只回到或超过原位。中证1000成分股中昨天跌的 777 只，今天反弹 647 只，两日转正仅 251 只，占 32.3%。

两日采用相同的 5,580 只有效股票，连乘 Wind 两日收益，以小数收益绝对值不超过一亿分之一视作持平，减少浮点误差造成的误读。全样本两日累计 2,599 只上涨、191 只持平、2,790 只下跌。今天可以确认成交放大和股指期货增仓，**尚无足够的同日 ETF 申赎、融资和会员持仓数据来解释这轮反弹，买方身份也无法确认**。[资金披露状态](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/manifest.json)

## 2. 市场内部发生了什么

**指数和多数股票都在反弹，最小的一组股票当日跑得最快，过去一周却仍然落后。** 指数、全A广度和逐股行情在15:27取得，申万行业在15:28取得。下表指数按收盘较前收和五个交易日前收盘计算，成分股上涨数按当日有效收益统计。[指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/index_daily/trade_date=2026-12-10/part-e317fad50c468efc0208.parquet) · [五日前收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/index_daily/trade_date=2026-12-03/part-4c52e9a00d3a994ca764.parquet) · [广度与均线](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/market_breadth/trade_date=2026-12-10/part-41f348d64c13ba4dc766.parquet) · [逐股分组](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/chat/radar_stock_candidates.json)

| 观察范围 | 收盘点位 | 当日收益 | 五日收益 | 当日上涨家数 / 有效数 |
|---|---:|---:|---:|---:|
| 上证50 | 2,822.84 | −0.03% | −0.34% | 26 / 50 |
| 沪深300 | 4,016.95 | +0.53% | −1.06% | 199 / 300 |
| 中证500 | 6,561.45 | +1.04% | −0.50% | 372 / 500 |
| 中证1000 | 6,188.10 | +1.18% | −2.02% | 784 / 1,000 |
| 创业板指 | 2,339.31 | +1.52% | −5.08% | 82 / 100 |
| 全A个股中位数 | — | +1.28% | — | 4,671 / 5,580 |

全A共 5,583 只，剔除 3 只停牌股，另有 786 只下跌、123 只平盘。上涨占比从[周二](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/market_breadth/trade_date=2026-12-08/part-d1dec4e21ca396421dfd.parquet)的 93.83% 降至[周三](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/market_breadth/trade_date=2026-12-09/part-3b2a531dea154fe34a78.parquet)的 18.35%，今天又升至 83.71%。今天成交 16,786.54 亿元，较昨天增加 17.29%，较周二增加 7.02%。真正支持持续修复的证据是，虽然今天上涨比例不及周二，站上20日均线的比例却从周二的 44.71% 提高至 58.93%（两日各 5,549 只有效）。更长周期还弱，今天仅 19.71% 站上60日均线（5,484 只有效）。

[风格差](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/analysis/style_relative_performance/trade_date=2026-12-10/part-d4e9bca6df4b2fe65416.parquet)和[指数多日收益](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/index_daily/trade_date=2026-12-10/part-e317fad50c468efc0208.parquet)同样显示期限分化。中证1000相对沪深300当日领先 0.65 个百分点，三日领先 2.90 个百分点，五日和二十日仍分别落后 0.96、4.68 个百分点。直接按今天总市值分成五组，各 1,116 只，从小到大的单日中位收益依次为 +1.78%、+1.45%、+1.28%、+0.94%、+0.75%。最小和最大组的五日中位收益却分别为 −3.70% 和 −0.47%（各 1,115 只有效）。市值分组和指数成分是两种不同的切法，不能当成两份独立资金证据。

**行业内的上涨比行业指数本身还广。** [申万一级行业分区](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/sector_rotation/trade_date=2026-12-10/part-9c6ca251726295bfe4f1.parquet)显示，31 个行业中 29 个指数上涨，全部 31 个行业内上涨股票均过半，五日累计上涨的行业指数仅 13 个。石油石化指数跌 1.74%，内部却有 32/47 只上涨。美容护理涨 3.91%、社会服务涨 3.57%、商贸零售涨 3.00%，三者五日收益也均为正。电子行业成交占全A的 28.35%，当日涨 1.21%，五日仍跌 3.36%。市场成交最活跃的领域和表现最强的领域并不重合。

**数据仓全量筛选，本轮核对原始行值。** 逐一核对[八个分片的清单、门槛和命中数](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/chat/radar_stock_candidates.json)并复算。5,580 只当日有交易、成交额为正且收益有效，均能按总市值分组，360 只缺申万一级行业，双重可比 5,220 只。另要求12月4日至10日五个交易日收益可连乘、相对此前五个交易日（12月3日至9日）成交均额的倍数可算，且当日成交至少 1 亿元，剩 2,545 只。当日同时高于两组中位数或同时低于两组中位数至少 5 个百分点的股票分别有 118 和 21 只，以下各取成交额最大的一只。

- [香农芯创 300475，明细第536行](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/chat/stock_rows/03.csv#L536)收 110.65 元，涨 8.08%，成交 72.78 亿元，为前五日均额的 1.58 倍。相对电子行业、最大市值组分别领先 6.97、7.33 个百分点，五日累计涨 12.95%。值得核查的是相对同行的持续强势能否在利润和回款中兑现。
- [拓维信息 002261，明细第84行](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/chat/stock_rows/02.csv#L84)收 32.01 元，跌 5.30%，成交 102.17 亿元，仅为前五日均额的 0.98 倍，较计算机行业、最大市值组分别落后 6.49、6.04 个百分点。其五日累计仍涨 3.66%，领先行业 6.71 个百分点。单日逆势下跌还不足以确认趋势破坏。

两只股票都处于最大市值组，同组、同行业表现都不足以解释异常幅度。筛选无法区分盈利预期变化与短期交易扰动，暂不据此建立个股头寸。

## 3. 最值得分辨的两种解释

**首选解释是前一日普跌后的修复。竞争解释是中小盘已经开始持续吸引新增买盘。** 后者有成交放大、20日均线广度改善、三日相对收益领先支撑。让人对追涨保持谨慎的，是价格修复尚未覆盖昨日大多数亏损股，且午后股指期货定价在走弱。

[当日期指](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_daily/trade_date=2026-12-10/part-1874862556efb2370b8a.parquet)与[前日同合约](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_daily/trade_date=2026-12-09/part-3910d764813358ab4ac8.parquet)按未平仓手数比较，基差统一为期货收盘减对应[现货收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_basis_spread/trade_date=2026-12-10/part-7fa36a46ed492de2a03e.parquet)，下表由[前日基差](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_basis_spread/trade_date=2026-12-09/part-0cbe90f1733651602be6.parquet)起算，点数只在同一品种内比较。

| 品种 | 2612收盘 | 2612基差，昨至今（点） | 2612 / 2701 / 2703 / 2706 持仓变化（手） | 四合约合计变化（手） | 2701减2612（点） |
|---|---:|---:|---:|---:|---:|
| IH 上证50 | 2,814.6 | −14.09 → −8.24 | +4,790 / +721 / +2,710 / +1,234 | +9,455 | −26.2 |
| IF 沪深300 | 4,006.6 | −21.05 → −10.35 | +3,560 / +2,081 / +5,607 / +5,028 | +16,276 | −28.4 |
| IC 中证500 | 6,541.0 | −19.16 → −20.45 | +6,341 / +3,078 / +10,535 / +4,549 | +24,503 | −70.6 |
| IM 中证1000 | 6,171.0 | −11.32 → −17.10 | +10,971 / +6,406 / +11,200 / +4,857 | +33,434 | −61.4 |

四个交割月同时增仓，单纯把近月平掉、等量迁到远月解释不了净增加。更关键的是[半小时持仓](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_intraday_30m/trade_date=2026-12-10/part-edc7bb0ae2089ce740e5.parquet)和[同刻指数](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/analysis/index_intraday_30m/trade_date=2026-12-10/part-9738445c1fbe7a40ff05.parquet)给出的顺序。IM 四合约合计持仓昨收 525,577 手，今天 10:30 降至 490,160 手，11:30 回到 517,524 手，收盘 559,011 手。午后增加 41,487 手时，IM2701 却从 6,200.0 跌到 6,109.6 点，基差由 −63.18 扩至 −78.50 点。新增套保、日内平仓后重建和方向仓都可能参与，全天增仓不能证明主动追多。[12月9日会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/cffex_member_positions/trade_date=2026-12-09/part-fbe1bfeeb9a65a24cefc.parquet)覆盖 14 份合约、多空各前20名，IM2612 多头榜、空头榜分别报减 18,299 和 22,722 手。10日尚无可核榜单，前日席位无法解释今天午后的交易。

**申赎和融资的最新可核日期都只到9日。** [10日35只ETF](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/etf_flow/trade_date=2026-12-10/part-c1856454bc3a7013b908.parquet)均标记等待份额与净值披露，15:28取得的二级市场成交额无法替代申赎。依据[权益仓的样本和单位说明](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/wind_market_pack_20261201/quality_report.md)，以[8日](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/etf_flow/trade_date=2026-12-08/part-3161ee825fb11f89daa7.parquet)至[9日](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/etf_flow/trade_date=2026-12-09/part-9c6e685fe2971eaffc4e.parquet)的场内份额差乘9日未复权净值，35 只固定样本均无折算或跳变警示，估算合计净申购 25.61 亿元，其中跟踪中证1000的 5 只全部净赎回，合计约 40.20 亿元。该估算沿用来源对沪深代表产品的单位抽验，仅覆盖这组基金。

[9日融资](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/margin_financing/trade_date=2026-12-09/part-630478895f1cfd9cdf01.parquet)在 5,583 只中观测到 3,896 只有效余额，查询家数栏为空。合计 20,619.08 亿元，较[8日](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/margin_financing/trade_date=2026-12-08/part-08bd887bfd6ad2b06266.parquet)增加 13.93 亿元，买入减偿还也约 13.93 亿元。同期市场两融余额 22,278.63 亿元，含融券且覆盖范围不同。[10日分区](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/margin_financing/trade_date=2026-12-10/part-5e625f76015128b3e5c5.parquet)十组均缺余额，不能视作融资归零或当日继续加仓。

**期权反映的是波动风险。** [权益仓期权行情](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/options_surface/trade_date=2026-12-10/part-6a7c8dab98ac3c7ee42d.parquet)有价格、缺供应商隐波。以[同日合约收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/index_derivatives/part-002.json)与[模型参数](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/index_derivatives/part-004.json)复核[12月18日到期样本](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/index_radar/part-001.json)，MO2612 选取14份合约，所用四腿结算字段均为零，取收盘价，平价远期 6,174.22 点，固定年利率 1.5%、期限 8/365 年，用 Black–76 反推。6,200 点认购、认沽平均隐波 35.29%。6,400 认购和 6,000 认沽的模型 Delta 分别 +0.255、−0.287，与目标绝对值 0.25 的距离均在 0.05 以内，认沽隐波高出 0.77 个百分点。两翼略偏向下行保护，既不证明价格必跌，也不能仅凭历史波动较大就买入跨式。IO、HO 分别对应沪深300、上证50，IC 没有同标的股指期权。此处只用 MO 检查中证1000的风险。

## 4. 下一次怎么验证

**12月11日收盘，主看固定的 4,463 只股票中，有多少从12月8日收盘算起累计收益严格为正。** 至少 2,232 只才过半，比今天净增加至少 617 只。继续按代码连乘9日至11日的日收益，停牌、缺值保留在分母，未能核准者不算收复。若缺值足以改变过半判断，结果按未确认处理。过半是本次用来判断典型股票是否修复的门槛，未做胜率校准。

- 若过半，同时 IM2701 收盘重回[今日高点 6,225.4](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_daily/trade_date=2026-12-10/part-1874862556efb2370b8a.parquet)或以上，收盘基差恢复到[昨日约 −71.12 点](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_basis_spread/trade_date=2026-12-09/part-0cbe90f1733651602be6.parquet)或更强，才考虑下一交易日回踩 6,225.4 附近并守住时，按一至三个交易日的短多思路评估。跳空远离参照位则放弃追价。
- 若仅期指突破而多数12月9日下跌股仍未修复，把它视为集中反弹。若股票先过半而期指的价格或基差任一项未确认，继续空仓。两项都弱则取消这一轮做多计划，保持空仓。
