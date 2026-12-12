# A股收盘 Radar｜半数股票收红，为什么还不能买指数

交易日 **2026 年 12 月 11 日** ｜ 北京时间信息截点 **2026 年 12 月 12 日 08:52** ｜ [权益仓 3c3277c · 15:33 发布](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/chat/radar_manifest.json) ｜ [衍生品补充 151b434 · 12 日 08:46 发布](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/radar_manifest.json)。下文均为人民币、北京时间。指数和广度取于 11 日 15:31 前后，行业、资金核对至 15:33，逐项按源日使用。

## 1. 市场判断

**继续空仓，先看周一上涨股票能否拿到一半以上成交额。** 未来一至五个交易日倾向指数震荡、行业分化，确信度中等。若 14 日收盘这个比重过半，沪深300 又收回 4,002.1 点，才考虑下一个窗口做多 2027 年 1 月沪深300期货 IF2701。若跌势扩散到科技以外，取消这个设想。[全 A 广度](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/market_breadth/trade_date=2026-12-11/part-1b0111398b051f1ad094.parquet) · [指数日线及五日均线](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet) · [实际合约](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-11/part-3253cf59e2c864dac02f.parquet)

周五的矛盾在于谁在上涨。七个主要指数全跌，个股上涨占 52.43%，这些股票的成交额仅占 37.21%。按当日总市值分为五组，最小两组共 1,420 家收红，却只占全市场成交额的 7.92%。最大一组单独占 64.97%，1,116 家仅 434 家上涨。买入按市值加权的股指，很难捕捉前两组的反弹。[逐股行情与市值](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/stock_daily/trade_date=2026-12-11/part-13707f4bb00f6ea0f982.parquet) · [分组边界](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/chat/radar_stock_candidates.json)

资金证据只到周四。周五能确认的是未平仓合约减少，无法识别周五 ETF 净创设、融资净买入或机构方向。[资金披露状态](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/chat/radar_screen.json) · [期指前日](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-10/part-e20c1d6e6dd14afe9e30.parquet) · [当日](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-11/part-3253cf59e2c864dac02f.parquet)

## 2. 市场内部发生了什么

**最小市值组强于大盘，中证1000成分股的多数仍在下跌。** 两种分类的结果相差很大。下表以周五收盘比前收，成交占比按范围内上涨股票的全天成交额除以该范围成交额。[指数](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet) · [分组家数、金额和中位数](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/market_breadth/trade_date=2026-12-11/part-1b0111398b051f1ad094.parquet) · [上交所 12 月 11 日周报，综指收盘按整数列示](https://www.sse.com.cn/aboutus/mediacenter/conference/c/10840556/files/ec1a2394d70745ccb69961d6e5d2b836.pdf)

| 范围 | 收盘点位及日涨跌 | 上涨家数／有效收益家数 | 上涨股成交占比 | 个股收益中位数 |
|---|---:|---:|---:|---:|
| 全 A | 成交 17,247.15 亿元 | 2,925／5,579 | 37.21% | +0.17% |
| 当日总市值最小 1,000 家 | — | 642／999 | 72.45% | +0.85% |
| 中证1000（000852） | 6,135.91，−0.84% | 422／1,000 | 31.13% | −0.27% |
| 中证500（000905） | 6,486.88，−1.14% | 226／499 | 30.55% | −0.13% |
| 沪深300（000300） | 3,989.75，−0.68% | 104／300 | 34.96% | −0.63% |
| 上证50（000016） | 2,799.54，−0.83% | 14／50 | 33.68% | −0.72% |
| 科创50（000688） | 1,347.97，−2.82% | 18／50 | 25.27% | −1.65% |

全 A 下跌 2,479 家，平盘 175 家。较[周四](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/market_breadth/trade_date=2026-12-10/part-41f348d64c13ba4dc766.parquet)，成交额增加 2.74%，上涨股成交占比却从 74.96% 降至 37.21%。个股中位数与过半上涨描述同一个现象。更有力的中期反证是，5,549 家有足够历史的股票中，站上 20 日均线的比例从 58.93% 升至 66.03%。这说明前期修复还在，滚动均线本身也会移动。[中证1000减沪深300](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/analysis/style_relative_performance/trade_date=2026-12-11/part-c6cc9cf4b5c5026750d4.parquet)按 1、5、20 日分别为 −0.17、+1.49、−2.82 个百分点，最近一周相对回升尚未扭转月度落后。

**把电子、计算机、通信拆出来看。** [申万一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/sector_rotation/trade_date=2026-12-11/part-07801c2b84985b03bc15.parquet)31 个中 20 涨 11 跌。电子 −2.64%、计算机 −2.30%、通信 −1.65%，轻工制造 +1.31%、社会服务 +1.30%、家电 +1.25%。按当日行业代码重算[周五个股](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/stock_daily/trade_date=2026-12-11/part-13707f4bb00f6ea0f982.parquet)，前三个科技行业 952 家中仅 215 家上涨，占全 A 成交额的 40.99%，组内上涨股票只拿到 17.48% 的成交额。其余 4,627 家相应为 50.91%，再剔除行业缺失的 361 家仍为 51.05%。与[周四](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/stock_daily/trade_date=2026-12-10/part-51ed9fec1591bec64d54.parquet)各自当日样本的 72.77% 和 76.77% 比，两边都有退潮。三行业解释了周五最明显的集中压力，其他行业也只有微弱优势。行业选择来自当日弱势和成交集中度，属于事后分解，未按指数权重归因。

**数据仓全量筛选，本轮核对原始行值。** 5,583 家剔除 4 家停牌，要求状态已知、有成交、收益有效。申万一级和市值五分位都可比的有 5,218 家。12 月 7—11 日复合收益、前五交易日有效成交均额均齐，当日成交至少 1 亿元，剩 2,628 家。日收益相对两组等权中位数同向偏离至少 5 个百分点，正向 99 家、负向 67 家，各方向按成交额取最大一例。[筛选规则、8 片明细与历史分区](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/chat/radar_stock_candidates.json) · [12 月 4 日基期](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/stock_daily/trade_date=2026-12-04/part-101f1f568377acbaff2c.parquet) · [当日](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/stock_daily/trade_date=2026-12-11/part-13707f4bb00f6ea0f982.parquet)

两只都在计算机和最大市值五分位，中位数分别 −1.11% 和 −0.49%。[电科网安 002268，第 91 行](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/chat/stock_rows/02.csv#L91)收 24.58 元，日涨 5.04%，相对两组 +6.15、+5.53 个百分点，五日 +45.36%，成交 31.88 亿元、为前五日均额 1.10 倍。[华胜天成 600410，第 422 行](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/chat/stock_rows/05.csv#L422)收 25.34 元，日跌 8.95%，相对两组 −7.84、−8.46 个百分点，五日 −7.85%，成交 132.25 亿元、为均额 1.21 倍。这种分化削弱了用单一行业消息解释行情的说服力。[电科网安 12 月 10 日公告](https://static.cninfo.com.cn/finalpage/2026-12-10/1225717006.PDF)称抗量子密码新业务尚无收入。[华胜天成 10 月 30 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-30/1225643798.PDF)显示算力项目回款与累计亏损并存。均未取得足以改变盈利预测的新增订单证据，两家只观察。

## 3. 最值得分辨的两种解释

**首选解释是科技集中回撤，其他行业的承接也在减弱。竞争解释是市场整体去杠杆刚开始。** 后者可以解释成交增加、股指下跌、未平仓合约减少。它还需要看到非科技股票的成交也持续向下跌一侧集中。现有期指证据能排除“全部是简单移仓”的说法，却无法单独识别谁在退出。

按收盘计算基差，定义为期货减现货，跨期为 2701 减 2612，单位点。手数为相对 10 日的变动，其他三个合约指 2701、2703、2706 合计。[11 日合约](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-11/part-3253cf59e2c864dac02f.parquet) · [10 日合约](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-10/part-e20c1d6e6dd14afe9e30.parquet) · [基差](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_basis_spread/trade_date=2026-12-11/part-dd61aaa7b756f433821c.parquet) · [前日基差](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_basis_spread/trade_date=2026-12-10/part-7fd79e33029d5534963f.parquet)

| 2612 合约 | 收盘 | 前日→本日基差 | 跨期 | 近月持仓变化 | 其他三个合约合计变化 | 四个合约合计变化 |
|---|---:|---:|---:|---:|---:|---:|
| IH 上证50 | 2,793.0 | −8.24 → −6.54 | −26.0 | −4,967 | +744 | −4,223 |
| IF 沪深300 | 3,981.4 | −10.35 → −8.35 | −30.6 | −11,429 | +1,906 | −9,523 |
| IC 中证500 | 6,487.8 | −20.45 → +0.92 | −67.8 | −17,793 | −3,796 | −21,589 |
| IM 中证1000 | 6,142.6 | −17.10 → +6.69 | −58.2 | −26,947 | −431 | −27,378 |

IM 远月逐项为 +1,327、−2,726、+968 手。有移仓的可能，同时存在其他平仓。临近 12 月 18 日到期，贴水收敛与空头回补都能解释近月相对坚挺。IM 当批权益结算价空缺，比较统一用收盘。[12 月 10 日已披露的中金所会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/cffex_member_positions/trade_date=2026-12-10/part-64e79858337aa9ca0e6e.parquet)覆盖 15 个合约，多空各前 20 名。IM2612 多头榜多仓增加 10,277 手，空头榜空仓增加 10,312 手，席位可能重叠。据[权益仓原始清单](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/manifest.json)，11 日会员分区未取得有效行，不能把周四榜单挪到周五。

**期权显示小盘的下行保护更贵。** [权益仓到期汇总](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/analysis/option_expiries/trade_date=2026-12-11/part-f7545b8f966e47d04e97.parquet)的 12 月 HO、IO、MO 分别有 40、68、90 个持仓观测，IV 有效数均为零。[逐合约](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/options_surface/trade_date=2026-12-11/part-9672d5aadd23240ee740.parquet)可见 MO 十二月持仓在 6,500 点合计 18,608 手。波动率改用[衍生品仓的期权样本](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_radar/part-001.json)，每个品种每个到期 14 份，合计 84 份。结算字段全为 0，实际均采用收盘价。按购沽平价推算远期，假设年化利率 1.5%，用 Black-76 反推，81 份有有效 IV。[IO 与部分 HO](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_derivatives/part-001.json) · [HO 与 MO](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_derivatives/part-002.json) · [MO 续片](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_derivatives/part-003.json)。12 月 18 日／1 月 15 日平值年化 IV 依次为 HO 11.63%／13.13%、IO 16.27%／17.44%、MO 33.20%／33.20%。MO 一月 5,700 沽和 6,500 购的 Delta 为 −0.262 与 +0.275，在绝对 0.25 ± 0.05 内，沽减购贵 5.01 个波动率点。十二月认购最近值仅 0.193，舍弃该月标准偏斜。IC 没有这三类中的直接对应期权。付费保护需求可以和低仓位共存，持仓峰值也无法判定做市商方向。

**钱从哪里来仍有一天时差。** [10 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/etf_flow/trade_date=2026-12-10/part-c1f342987e91011d44f7.parquet)35 只的份额和净值源日均已确认。对照[9 日](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/etf_flow/trade_date=2026-12-09/part-9c6e685fe2971eaffc4e.parquet)，23 只份额增加、11 只减少、1 只不变，均无折算或异常标记。按[权益仓的份额单位与折算说明](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/wind_market_pack_20261201/quality_report.md)，以份额差（份）乘未复权净值（元／份）逐只复算，样本估算净创设 43.59 亿元，其中跟踪科创50的产品约 15.59 亿元。最近披露净资产并非每日更新，不能据此还原投资者当日现金流。[10 日两融](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/margin_financing/trade_date=2026-12-10/part-7ebd1d1969c86c550555.parquet)全 A 快照 5,583 家，融资余额有值 3,896 家，查询家数未填。融资余额约 20,686.26 亿元，余额增量与买入减偿还分别约 67.17 亿元，两数相差 24 元。市场两融合计另为 22,361.74 亿元。[11 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/etf_flow/trade_date=2026-12-11/part-6f301ea463020b247476.parquet)净值源日确认 0／35，[融资](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/margin_financing/trade_date=2026-12-11/part-b6c44402220d8d27a3a8.parquet)未齐。这些数据不能证明周五有新增承接。

## 4. 下一次怎么验证

**12 月 14 日收盘先看一个指标，按同口径重新计算上涨股成交占比。** 一半是成交多数的自然分界，45% 是为本次决策预留的缓冲，均未经回测。上证50和科创50各换 5 只样本，[上交所 11 月 27 日公告](https://big5.sse.com.cn/site/cht/www.sse.com.cn/market/sseindex/diclosure/c/c_20261127_10839235.shtml)规定 11 日收市后生效，因此周一优先比较全 A，再看成分股。

- 若全 A 超过 50%，且沪深300收回周五五日均线 4,002.1，才把 IF2701 列入做多候选。该合约周五收 3,950.8、高 3,961.2，较现货贴水 38.95 点。15 日[统计局 10:00 数据](https://www.stats.gov.cn/sj/fbrc/bnxxfb/)后，只有现货仍守住该线、期货回试 3,962—3,970 守稳才考虑，触及 3,940 退出，目标 4,018，最迟 17 日 14:45 离场。若直接跳过区间不追。[12 月 10 日高点 4,019.2](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-10/part-e20c1d6e6dd14afe9e30.parquet)是目标参照。按 3,970 买入、[每点 300 元](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/bk/kj/jyxl_3494/202302/P020230306506944640628.pdf#page=29)、往返总成本假设 240—600 元，每手到目标净赚 13,800—14,160 元，按止损价退出净亏 9,240—9,600 元，跳空时损失可能更大。
- 若全 A 低于 45%，且剔除上述三行业后也低于 45%，改判为普遍走弱，撤销多头候选。回补与换月尚难分开，暂不反手追空。
- 两项冲突，或只见近月升水而现货成交分布没有改善，继续空仓。周一结果只决定是否值得再看，周末没有成交假设。
