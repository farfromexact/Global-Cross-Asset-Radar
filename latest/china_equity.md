# A 股收盘 Radar｜调样后的第一天，谁在接力？

交易日 2026-12-14，信息截点为北京时间 2026-12-14 16:12。权益仓 [China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_screen.json) `9e8d064b1cacb3febd322cbdfa11f2059f8c2c14`，衍生品交叉核对用商品仓 [China-Commodities-Engine](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/manifest.json) `fc6079cf0f6858b3ae165259a50b0b01cf962d8c`。下文现货、期指均取日盘收盘，基差为期货减现货，单位为指数点。

## 1. 市场判断

**继续空仓。下一次收盘先看中证 500 的留样股和新入股能否一起延续上涨，再考虑 IC2701。** [全 A 有效样本](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)中 3,743/5,578 上涨，中证 500 上涨股占成交额 63.16%，高于中证 1000 的 58.84%。但[中证 500](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)收在 6,522.5034，仍低于 [12 月 8 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-08/part-0eda4559c0fb8e432a75.parquet)的 6,523.3915。[IC2701](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-14/part-477e9274c59dc36b9afa.parquet)收 6,443.6，贴水扩大到 78.9034 点，短期承接仍有疑问。

未来一至五个交易日倾向震荡修复，信心中等。中盘的参与面更好，尚缺连续推进的价格证据。资金方面能确认的是上涨股票分到更多成交，以及 12 月近月减仓被其他月份大量抵消。14 日 ETF 份额、两融和会员榜尚不足以识别新增买家。

## 2. 市场内部发生了什么

[指数收盘与同口径累计涨幅](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)于 16:02:30 前取得，表中涨跌单位为百分比。上涨股成交占比按[实际交易且有有效收益的成分股](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)计算，按个股全天涨跌给整日成交额分类，不代表主动买入金额。

| 指数 | 收盘 | 1日 | 3日 | 5日 | 20日 | 上涨／有效 | 上涨股成交占比 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 上证50 | 2795.67 | −0.14 | −0.99 | −0.94 | +1.05 | 24/50 | 38.40% |
| 沪深300 | 3998.25 | +0.21 | +0.06 | +0.10 | +0.46 | 189/300 | 57.15% |
| 中证500 | 6522.50 | +0.55 | +0.44 | +2.64 | +3.58 | 352/499 | 63.16% |
| 中证1000 | 6173.74 | +0.62 | +0.95 | +3.24 | +0.15 | 658/1000 | 58.84% |
| 科创50 | 1333.12 | −1.10 | −3.47 | +0.36 | +9.84 | 19/50 | 39.44% |

**涨幅扩散了，成交总额却在缩小。** [11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-11/part-28aa17c408dab3471f7b.parquet)至 [14 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)，全 A 成交从 17,247.15 亿降至 14,989.66 亿元，减少 13.09%。上涨股成交从 6,417.21 亿升至 8,930.69 亿元，占比从 37.21% 升至 59.58%。今天另有 1,673 跌、162 平，中位数 +0.666%，与 67.10% 的上涨占比是同一项广度证据。站在 20 日均线上方的有 4,191/5,547，站上 60 日线的只有 1,297/5,486。短期修复的广度远强于中期趋势。

[申万一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/sector_rotation/trade_date=2026-12-14/part-366c3ffa78a8c7e61db8.parquet)有 26/31 上涨，中位 +0.794%，汽车 +2.27%。电子和计算机分别跌 0.65% 和 0.08%，合计约占全 A 成交的 30.23%。扣掉两者与行业缺失股票后仍有 3,085/4,388 上涨。二级行业有 104/124 上涨，另 1 项缺收益。16:03:07 时两级行业合计 155/156 有收益和成交额，换手率缺报，未用来判断拥挤。行业成交占比不等于对指数的点数贡献。

**五日排名对起点很敏感。** [中证 1000 相对沪深 300](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/style_relative_performance/trade_date=2026-12-14/part-7d6545840845c654406c.parquet)一天领先 0.403 个百分点，五天领先 3.132 个百分点，二十天仍落后 0.316 个百分点。去掉 [8 日单日跳涨](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-08/part-0eda4559c0fb8e432a75.parquet)，从当日收盘算到今天，1000 跌 0.021%，500 跌 0.014%，300 跌 0.388%。后四天几乎没有新的 1000 对 500 优势。

### 同一批股票给出的答案

以 [11 日成分标记](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)与 [14 日逐股行情](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)按证券代码取交集，分别算留样和新入样本。固定组内只计有交易、有收益的证券，500 留样 450 只中一只停牌。没有把调样前后的两篮子股票直接相减。

| 当日指数 | 留样上涨／有效 | 新入上涨／有效 | 留样收益中位数 | 新入收益中位数 |
|---|---:|---:|---:|---:|
| 沪深300 | 182/270 | 7/30 | +0.53% | −0.97% |
| 中证500 | 326/449 | 26/50 | +0.86% | +0.25% |
| 中证1000 | 638/900 | 20/100 | +0.82% | −1.16% |

1000 留样上涨数由 401 升至 638。新入股弱会不会只因行业不一样？取当天同时有新入与留样的 23 个一级行业，共 100 只新入和 812 只留样。把各行业留样上涨率按新入家数重新加权，得到 64.78%，实际新入只有 20%，且 23 个行业全低于各自对照。再按前一日行业相同、市值在 0.8 至 1.25 倍内、11 日收盘是否等于当日最高价相同来配对，76 只有可比股，58 只跑输，逐只减去匹配组收益中位数后的差值中位 −1.63 个百分点。对照可重复使用，一天的截面还分不开此前涨幅、调样与被动资金冲击。

[市值分组](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_screen.json)也容易造成误读。总市值最小 1,000 家与中证 1000 当天交集为零，最大 300 家与沪深 300 仅重合 260 家。不能用最小市值组的上涨率替代 IM 的现货依据。

### 逐股异常对盘面的含义

[数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_stock_candidates.json)。八份 CSV 共 5,582 个不重复代码，与广度一致，剔除停牌 4 家；5,578 家有效，361 家缺行业，5,217 家同时有申万一级和市值五分位对照。五日收益按 8–14 日五个交易日连乘，成交倍数对 7–11 日均值。历史齐全且成交至少 1 亿元的双可比样本 2,642 家，单日同时高于或低于两组中位数至少 5 个百分点的分别为 131 和 66 家。

两侧成交额最大的线索恰好都在计算机和最大市值五分位。[常山北明 000158](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/01.csv#L59) 涨 5.71%，高出两组 5.99 和 5.13 个百分点；[华胜天成 600410](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/05.csv#L421) 跌 7.34%，低 7.06 和 7.92 个百分点。二者五日收益分别为 +6.16% 和 −17.59%，当天成交仅为各自前五日均值的 1.12 和 0.88 倍。两家公司早在[12 月 5 日](https://static.cninfo.com.cn/finalpage/2026-12-05/1225708933.PDF)和[12 月 3 日](https://static.cninfo.com.cn/finalpage/2026-12-03/1225704243.PDF)就提示特定合作业务影响有限。分化足以否定“整条算力链一起走强”，不足以确认当天出现新订单。

## 3. 最值得分辨的两种解释

**更有力的解释是卖压缓和后资金重新分布。竞争解释是新买盘正推动趋势启动。** 前者能解释整体缩量、上涨股成交增多和新老样本分化。后者的有力证据是留样股的反弹也出现在大盘，沪深 300 固定 270 只中上涨数从 90 增至 182。检验新增买盘，必须离开涨跌幅本身。

**ETF 和融资还不能给当天背书。** [14 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-14/part-0106a326a19b34bb879b.parquet) 截至 16:04:05，35 只份额、净值均与上期相同，源日未确认，可估净申赎 0 只。[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-10/part-c1f342987e91011d44f7.parquet)至[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)按份额变化乘 11 日净值复算，35 只无异常事件标记的样本估净申购 204.13 亿元，绝对额合计 206.88 亿元。560010.SH 增 21.60 亿份乘 2.564 元，贡献 55.38 亿元，占绝对额 26.77%，余 34 只净增 148.75 亿元。单看跟踪中证 1000 的五只，57.46 亿元中它占 96.39%，其余四只仅 2.07 亿元。全样本有广度，细分样本高度集中。

[14 日两融](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-14/part-e0bbf447bc34f5ebca22.parquet) 沪深北按上期 1,682、1,859、355 家计算，均无可用融资余额。[11 日汇总](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-11/part-3142659cbf4148f23de3.parquet)于今天 16:02:18 补核，3,896 家[连续样本](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet)融资余额 20,617.31 亿元，较上日少 68.94 亿元，买入减偿还与余额变化相差 73 元。另列全市场两融余额 22,267.59 亿元，含融券且范围不同。

**期指近月减仓主要有移仓量级的解释。** [14 日逐月](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)与[11 日修订版](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-11/part-c33289464c7aefec38fb.parquet)按同一合约比较。下表四个月均按 2612、2701、2703、2706 排列，基差来自[期货收盘减指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-14/part-477e9274c59dc36b9afa.parquet)。

| 品种 | 四个月收盘 | 四个月持仓日变，手 | 合计日变 | 四个月基差，点 |
|---|---|---|---:|---|
| IH | 2787.8 / 2765.6 / 2717.6 / 2665.2 | −6295 / +1464 / +2132 / +512 | −2187 | −7.87 / −30.07 / −78.07 / −130.47 |
| IF | 3989.8 / 3958.6 / 3904.4 / 3816.0 | −14573 / +4239 / +5824 / +2912 | −1598 | −8.45 / −39.65 / −93.85 / −182.25 |
| IC | 6513 / 6443.6 / 6329.2 / 6140.2 | −14653 / +4828 / +4496 / +5137 | −192 | −9.50 / −78.90 / −193.30 / −382.30 |
| IM | 6167.6 / 6108 / 5996.4 / 5817.2 | −29814 / +13323 / +9295 / +4904 | −2292 | −6.14 / −65.74 / −177.34 / −356.54 |

IC 后三月增加 14,461 手，抵消近月减仓的 98.69%，IM 同口径为 92.31%。[11 日基差](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-11/part-dbad8ec53d1eb997200f.parquet)至今，IC2701 和 IM2701 分别走弱 12.02、14.23 点。两仓 [16 份合约](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_derivatives/part-001.json)当日收、结、量、仓一致。11 日股指旧结算有 [12 处差异](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/field_quality/part-001.json)，权益版今天 16:04:48 已补核，和 14 日昨结一致，跨日均用收盘。[14 日会员榜未验证](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/manifest.json)，[11 日榜单](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cffex_member_positions/trade_date=2026-12-11/part-477282881eeae894a320.parquet)仅 15 个合约、缺 IH2701。IM2612 多空前二十同现的 16 席净变化 +6,231 手，仍净空 1,639 手，跨月席位与客户不一，不能认定今天空头集中回补。

**指数涨了，看涨期权却跌了。** [11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-11/part-1c182eae40b79bd4e0b0.parquet)至[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-14/part-5a0d81ad0dc14f59da17.parquet)，中证 1000 涨 37.83 点，12 月 18 日到期的 MO2612-C-6200 收盘从 85.2 降至 73.6 点。固定 6200 看涨、看跌 Wind IV 均值由 31.275% 降至 28.62%；[滚动平值](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/option_expiries/trade_date=2026-12-11/part-8427856c9649ee54bb8f.parquet)从 6100 换到 6200，31.98% 降至 [28.62%](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/option_expiries/trade_date=2026-12-14/part-ded9488186ebe96f5fc4.parquet)，1 月平值 30.16%。近月 C6300、P6000 的 Delta 为 +0.2846、−0.2378，距目标不超过 0.05，认购减认沽 IV 为 −1.10 个百分点。容差收紧至 0.03 即缺认购。IO4000、HO2800 平值为 14.50%、10.81%，近月均缺合格双翼，IC 无同标的中金所股指期权。

另一组估计提示谨慎。[相同的 6200 两腿收盘价](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_derivatives/part-003.json)在商品仓按平价远期与实际剩余日历时间计算，[MO 近月平值](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_history/part-047.json)反由[上期](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_history/part-046.json) 33.20% 升至 35.14%，14 日结算两翼缺失。两种模型选腿和时间口径不能拼接，当前更可靠的是固定腿权利金实际下跌。6200 跨式两腿收盘相加 183.8 点，每组 18,380 元，到期结算须低于 6,016.2 或高于 6,383.8 才能覆盖静态权利金，尚未计费。[盘口时钟](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_books/part-002.json)未证同步，不能据此追买波动。

## 4. 下一次怎么验证

**主观察是 12 月 15 日收盘中证 500 的扩散能否持续。** 固定上述 450 只留样和 50 只新入，按同样交易过滤，两组有效上涨率均须超过一半。半数代表多数参与，是本次检验线。若仅留样维持，仍按轮动处理。若留样也失守，取消本轮偏多观察。样本未齐时不判通过。

两项辅助条件是中证 500 收盘高于 8 日的 6,523.3915，以及 IC2701 收盘基差不低于 −78.9034。现货过线同时贴水不再扩大，才值得检查下一窗口的成本。只要有一项缺失或不满足，本次不建仓。IM 的新入样本若恢复过半且 1 月贴水改善，可重评相对强弱，不自动改做 IM。

即使通过，15 日收盘后才知道结果。16 日 09:35 只复核一次同步指数和期货报价。以 [IC2701 在 14 日的低点 6389.8 作止损、高点 6539.6 作目标](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)，往返总成本按 4 点、计划盈亏比至少 1.25，候选买价仅 6444.6–6452.2，且同步现货必须在 (6523.3915, 6531.1034] 内，实际买价减指数不低于 −78.9034。[每点 200 元，每跳 0.2 点](https://www.bocifco.com/newsinfo.aspx?cid=4&id=42644)。上限买入参考计划损失 13,280 元，目标净收益 16,680 元，先到目标或止损即退出，若 16 日收盘留样上涨未过半，下一可交易时点退出，最迟 17 日 14:55 退出。报价异步、跳过区间、成本上升破坏赔率或无法按条件退出，均放弃新仓。跳空可令实际损失更大。当前尚未进入验证窗口。
