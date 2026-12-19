# A 股收盘 Radar｜上证 50 领涨，沪深 300 的活跃股却在回落

交易日 2026 年 12 月 18 日｜信息截点 2026 年 12 月 19 日 17:42 北京时间  
[权益数据](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/chat/radar_screen.json) `0177f68f106171424db6b4a0c5aa2b17205b21ab`，股指衍生品另用[商品数据](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/index_derivatives/part-001.json) `491adb0ce83fbda150bc9917c1361c164c4143f6` 交叉核对。以下为 Wind 收盘观测和据此重算的结果。

## 一、市场判断

**继续空仓。** 下次收盘看沪深 300 中调样前后都在、且两期均不在上证 50 的股票。等上涨家数和按周五成交额加权的上涨占比都过半，再把局部反弹改判为大盘股普遍修复。

周五[上证 50 涨 0.37%](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)，但[全 A 仅 1,631/5,578 家上涨](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/market_breadth/trade_date=2026-12-18/part-90eabf6e21ea12990f29.parquet)。未来一至五个交易日基准判断为市场偏弱、少数权重股相对抗跌，确信度中等。最有力的反证是大盘股在多数同行业比较中占优，但其自身多数股票仍未收涨。[周五 ETF 申赎](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/etf_flow/trade_date=2026-12-18/part-89734062d5085bf002ce.parquet)和[两融](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/margin_financing/trade_date=2026-12-18/part-2de2627feaac6efe4fe2.parquet)均待确认，尚不能把分化归因于增量买盘或资金撤离。

## 二、市场内部发生了什么

[指数收盘及收益](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)覆盖 7/7 个指数，18:03:30 取齐。广度用[18 日逐股交易状态、涨跌幅和成交额](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)，行情字段最晚 18:04:13 取得。下表把[11 日旧成分](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、两期交集和[14 日新成分](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)都放在 **18 日同一盘面**。每格依次为上涨家数／有效家数、上涨股成交额占有效总成交额。指数点位和收益取实际指数序列，未模拟旧名单的权重收益。

| 指数 | 收盘点位 | 当日／五日涨跌 | 旧名单 | 留样 | 新名单 |
|---|---:|---:|---:|---:|---:|
| 上证 50 | 2,782.57 | +0.37%／−0.61% | 33/50，65.18% | 30/45，65.07% | 32/50，59.85% |
| 沪深 300 | 3,990.70 | −0.05%／+0.02% | 135/300，37.46% | 122/270，37.33% | 132/300，36.75% |
| 中证 1000 | 6,130.16 | −1.18%／−0.09% | 245/1,000，25.45% | 223/900，26.35% | 238/1,000，24.85% |

三个指数依次各换入、换出 5、30、100 只，新入上涨 2、10、15 只，剔除股上涨 3、13、22 只。换样没有改变当天排序。按总市值另排，前 300 只与沪深 300 重合 259 只，末 1,000 只与中证 1000 **零重合**。中证 1000 不能代表最小市值股票。末 1,000 只中有 285/998 家收涨。

**沪深 300 的相对优势有多宽？** 从 270 只留样中再去掉两期任一曾在上证 50 的 53 只，余 217 只。[17 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/stock_daily/trade_date=2026-12-17/part-3ff0da1d27a2beb9998b.parquet)至 18 日，上涨家数从 75 增至 87，涨股成交额却从 1,430.91 亿跌至 560.23 亿元，占比由 59.05% 降至 25.22%，低于中证 1000 留样的 26.35%。原先上涨的 75 只中，54 只转为下跌或持平，它们周五成交 1,068.60 亿元。反向转涨的 66 只仅成交 394.28 亿元。家数改善掩盖了交投活跃股的转弱。

**换权重会翻转相对名次，但改变不了弱势。** 以 17 日成交额给两组加权，周五涨股占比分别为 24.05% 和 20.89%。按 18 日成交额各去掉前五只则为 33.41% 和 22.08%。前五只占两组成交额的 24.52% 和 7.61%。为避免等量剔除对小样本影响过大，改为各去掉约 5% 家数（11、45 只），仍为 33.37% 和 21.57%。因此，谁的涨股成交占比更低没有稳健答案，双方都远低于一半。

[全 A](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/market_breadth/trade_date=2026-12-18/part-90eabf6e21ea12990f29.parquet)成交 1.356 万亿元，上涨股占 33.77%，个股收益中位数 −0.66%。[申万一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/sector_rotation/trade_date=2026-12-18/part-0acd43a16efa5fa31fa9.parquet)31 个中 22 个下跌，全部有报价，156 行中唯一缺价的是二级林业。即便去掉跌幅最大的通信、汽车和机械设备，余下股票仍仅 1,416/4,623 家上涨，涨股成交占 38.04%。交通运输涨 0.99%、86/125 家上涨，通信跌 1.72% 却仍有五日涨幅 3.81%，是局部轮动叠加普遍走弱。

**逐股线索。** 数据仓全量筛选，本轮核对原始行值。[筛选原件](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/chat/radar_stock_candidates.json)标记 `computed`，与广度 `matched`。8 份 CSV 共 5,583 个不同代码，剔除停牌 5 家，涨／跌／平为 1,631／3,727／220。有效样本均有正市值，361 家缺申万一级，余 5,217 家可双向比较。五日连乘收益有效 5,574 家，此前五日成交额倍数有效 5,573 家。两项齐、两组可比且当日成交至少 1 亿元的 2,433 家中，单日相对申万一级、总市值五分位组中位数均高或均低至少 5 个百分点的有 122、82 家。各取成交额最大一只。

- [688347.SH，第 20 行](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/chat/stock_rows/08.csv#L20)收 190.30 元，成交 54.89 亿元，涨 4.84%，较电子和市值第五组高 6.30、5.40 个百分点。五日跌 5.34%，反而落后 5.51、4.88 个百分点。
- [002086.SZ，第 616 行](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/chat/stock_rows/01.csv#L616)收 6.20 元，成交 41.43 亿元，跌 8.28%，较农林牧渔和第四组低 7.90、7.32 个百分点。五日涨 3.68%，仍领先 6.68、4.39 个百分点。

按 12 月 [11](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)、[15](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/stock_daily/trade_date=2026-12-15/part-3d6f669c840ced57e432.parquet)、[16](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/stock_daily/trade_date=2026-12-16/part-68dd7873cff080cf2df3.parquet)、[17](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/stock_daily/trade_date=2026-12-17/part-3ff0da1d27a2beb9998b.parquet) 日成交均值，两者周五分别为 1.19、0.97 倍。以 14—18 日复算五日相对方向，两端分别只有 10/122、25/82 家在两组上都与单日相反。两只成交额最大的线索恰好均属此类。优先核查 688347，单凭这次反转不选股入仓。

## 三、最值得分辨的两种解释

**解释一是前期落后股反弹，上证 50 暂时避开了普遍回落。** [上证 50 的 45 只留样](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)中，14—17 日累计不涨的 28 只周五有 22 只上涨，涨股成交占 80.59%。此前已涨的 17 只仅 8 只延续，成交占 40.22%。这种强势更像前期落后者修复，五日指数仍落后沪深 300。

**解释二是大盘风格已经向更多行业扩散。** 在上述 217 只与中证 1000 留样中，按 18 日申万一级配对，共有 25 个行业、两边分别覆盖 217、850 只。大盘组上涨率胜出 23 个行业，双方各至少 5 只时仍赢 14/16。这是最强反证。但大盘组自身上涨率过半的行业只有 9/25，五日累计上涨率胜出的只有 11/25。用今天的固定样本事后回看，[12 月 7 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/stock_daily/trade_date=2026-12-07/part-ae853f10c395d42a6285.parquet)也曾赢 24/25，[次日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/stock_daily/trade_date=2026-12-08/part-454bc7f8dddc91d65c65.parquet)只赢 2/25。那次大盘组自身上涨家数反从 122 增至 158。相对领先可以在绝对改善时消失，不能据此追涨。

**中证 1000 的中期优势也有起点效应。** 按“1000 累计收益减 300 累计收益”，[17 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/index_daily/trade_date=2026-12-17/part-05744a7f42301cf2842c.parquet)至 18 日滚动 20 日领先从 4.26 扩至 7.61 个百分点。固定[11 月 19 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/wind_market_pack_20261201/parquet/index_daily/trade_date=2026-11-19/part-00000.parquet)收盘为起点，只更新终点，领先反而缩至 3.07。起点改为[11 月 20 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/wind_market_pack_20261201/parquet/index_daily/trade_date=2026-11-20/part-00000.parquet)，移出当天 1000 跌 4.89%、300 跌 0.76% 的冲击，才加回 4.54 个百分点。再看十日窗口，从[12 月 4 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/index_daily/trade_date=2026-12-04/part-a6c63cf6f8fa52ce41fd.parquet)算领先 1.37 个百分点，只提前到[3 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/index_daily/trade_date=2026-12-03/part-4c52e9a00d3a994ca764.parquet)便落后 1.23。当天大盘抗跌可信，持续风格切换证据不足。

**资金证据只能推到 17 日。** 18 日 18:05 的 ETF 样本 35 只均待确认，不能把重复份额当零申赎。[16 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/etf_flow/trade_date=2026-12-16/part-69e6c14fff3a363e11b5.parquet)至[17 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/etf_flow/trade_date=2026-12-17/part-21839b79c0d6e5a8f786.parquet)的份额差乘 17 日单位净值，35 只均确认且无折算事件标记，18 日 18:02 补齐。合计估算净申购 56.70 亿元，588080 占绝对额 35.74%，剔除后余 23.52 亿元。下表每组 5 只，集中度为最大一只的净额绝对值占组内绝对额之和。

| 跟踪指数 | 净申购估算，亿元 | 最大单只及净额，亿元 | 集中度 | 剔除后，亿元 |
|---|---:|---:|---:|---:|
| 上证 50 | −0.71 | 510050　−0.90 | 81.0% | +0.19 |
| 沪深 300 | +27.09 | 510300　+27.87 | 96.5% | −0.77 |
| 中证 1000 | −6.80 | 512100　−8.25 | 85.0% | +1.45 |
| 中证 500 | +2.53 | 512500　+5.66 | 60.0% | −3.13 |
| 中证 A500 | −4.20 | 159352　−1.33 | 31.6% | −2.87 |
| 科创 50 | +38.04 | 588080　+33.18 | 87.2% | +4.86 |
| 创业板指 | +0.74 | 159915　+0.83 | 56.5% | −0.10 |

沪深 300 和中证 1000 各去一只就同时反向，不能认定资金在全面调仓。[17 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/margin_financing/trade_date=2026-12-17/part-f8c091039a2843dbfdb5.parquet)于 18 日 18:03 取得，3,896 只融资余额 20,676.84 亿元，较[16 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/margin_financing/trade_date=2026-12-16/part-0f9dd210b1fa3bfdccdc.parquet)同样本增 30.10 亿元，买入减偿还也约 30.10 亿元，原值相差 13 元。独立 EDB 行 M0075992 的市场两融余额为 22,328.88 亿元。18 日逐股融资有效 0/3,896，另查市场两融行也未列出。融资样本不能外推整个市场。

**交割与波动率都不足以证明单边撤退。** 对照[17 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/futures_daily/trade_date=2026-12-17/part-a7c6d05d2c7bb42df15d.parquet)与[18 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)同合约持仓，按 IF、IH、IC、IM 顺序，2612 到期归零，分别减少 42,598、22,331、39,973、74,782 手。2701、2703、2706 合计分别增加 21,520、12,025、30,832、63,355 手。远月净增量分别抵消近月减量的 51%、54%、77%、85%，不能从净变化识别实际移仓笔数。[18 日会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/cffex_member_positions/trade_date=2026-12-18/part-36ccc58b9391d7d9ef4c.parquet)中，IH2701 多、空各自前 20 名分别增 4,651、5,102 手，双方同增与换月相容，不能识别最终持有人。两仓 16 份日盘合约收盘、结算、成交及持仓一致。

[18 日收盘减现货](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/futures_basis_spread/trade_date=2026-12-18/part-6c67a65a29957c9e32b0.parquet)，IF、IH、IC、IM 的 2701 基差各为 −24.90、−15.97、−49.47、−39.16 点。最值得比较的上证 50 即便再涨 0.10%，若 IH2701 基差回到[17 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/futures_basis_spread/trade_date=2026-12-17/part-5a64a36afd7ffdefe472.parquet)的 −20.64 点，期货相对 2,766.6 点收盘仍会跌约 1.88 点，未计成本。现货要涨约 0.168% 才抵消这次假设的基差回撤。没有证据保证贴水会在一至五日内收敛，放弃追多。

[18 日期权链](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/options_surface/trade_date=2026-12-18/part-3d7d84f580851501962b.parquet)于 18:06 取齐。[期限表](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/analysis/option_expiries/trade_date=2026-12-18/part-57ff0ce18e876b4a1a1e.parquet)显示，2027 年 1 月 15 日到期 HO、IO、MO 有效 Wind IV 各 31/32、46/46、54/54 份。取距现货最近的有效购沽配对，执行价 2800、4000、6100，平均 IV 为 11.58%、15.53%、29.10%。按绝对 Delta 距 0.25 不超过 0.05，HO 缺合格认购翼。IO 的购 4100（+0.2350）与沽 3850（−0.2539）IV 差为 −0.71 个百分点。

中证 1000 的认沽相对认购溢价更高，但未必继续扩大。[17 日](https://github.com/farfromexact/China-Equity-Engine/blob/0177f68f106171424db6b4a0c5aa2b17205b21ab/data/options_surface/trade_date=2026-12-17/part-171e1493729d1cf6af5e.parquet)到 18 日固定 MO 购 6500、沽 5800，购减沽 IV 从 29.08%−32.20% 收窄到 28.48%−31.28%，差值 −3.12→−2.80 个百分点，实际 Delta 从 +0.276/−0.241 到 +0.217/−0.276。18 日滚动选购 6400（+0.277）则为 −3.01。[商品仓模型 17 日](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/index_history/part-051.json)和[18 日](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/index_history/part-053.json)各取 14 份样本，Black-76 收盘模型取购 6500 不变，沽从 5900 换到 5800，两翼 Delta 从 +0.276/−0.297 变为 +0.217/−0.276，差值反从 −2.10 到 −2.69。选腿和模型不同，不能把两条序列拼成恐慌加深的证据。

## 四、下一次怎么验证

按[上交所 2026 年休市安排](https://www.sse.com.cn/disclosure/announcement/general/c/c_20251222_10802507.shtml)和[沪](https://one.sse.com.cn/onething/gptz/)、[深](https://docs.static.szse.cn/www/lawrules/rule/trade/current/W020260424690713155663.pdf#page=7)竞价时段，下一窗口为 12 月 21 日周一，09:15 开始集合竞价。等 15:00 收盘并取得当日逐股有效涨跌幅，只看前述固定 217 只。以 18 日成交额冻结权重，避免当日放量的几只股票改变分母。

**本期用双过半检验扩散。** 样本齐全时至少 109 只上涨，且其 18 日成交额合计超过 2,221.28 亿元的一半。相对周五需净增至少 22 家，上涨股对应的冻结成交额须净增超过约 550.41 亿元。假设原 87 只继续涨，成交前五只全部翻红、其余状态不变，也只有 92 家、49.74%。同样新增 22 家，若均为原非涨股中成交额最小的一批，权重仅 27.11%，换成最大的一批则达 70.57%。只盯龙头或只数家数都可能误判。

两项都过半，撤回局部反弹判断，重新评估沪深 300。两项都不过半，维持偏弱判断。只过一项或收盘数据不齐，保留分歧、不建仓。过半是本次研究设定的多数门槛，没有经验证的交易胜率。即使确认扩散，也不能以确认前的收盘价假设成交。
