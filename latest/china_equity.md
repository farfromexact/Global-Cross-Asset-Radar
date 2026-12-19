# A 股收盘 Radar｜上证50相对抗跌，不等于权重普涨

北京时间信息截点：2026-12-19 09:56（锁定至 09:56:36）。观察交易日 12 月 18 日；China-Equity-Engine `d58f861bab227e6ed94448fbb331cb0598d5e5f8`，18:06:11 发布，逐股行情字段最晚取得 18:04:13，不把收盘后的信息归因到盘中。

## 1. 市场判断

继续空仓，等下一次收盘确认跌势是否在股票层面收窄。未来 1–5 个交易日基准是**小盘修复比权重弱，但也不追多权重**。上证50上涨不能替代多数股票转强，海外反弹也不自动支撑国内小盘。确认了价格、广度、交割及基差；没有确认当日机构方向、ETF净申赎或融资净流出。

## 2. 市场内部发生了什么

| 12 月 18 日 | 收盘 / 日涨跌 | 区分力 |
|---|---:|---|
| 上证综指／上证50 | 3619.74 +0.10%／2782.57 +0.37% | 指数抗跌，不见权重普涨 |
| 沪深300／中证500／中证1000 | 3990.70 −0.05%／6477.87 −0.89%／6130.16 −1.18% | 中证1000减300：1日 −1.13pp，5日 −0.12pp，20日 +7.61pp |
| 科创50／创业板指 | 1343.90 +0.28%／2338.39 −1.19% | 科技内部不是一起涨 |
| 全A有效样本 | 1631涨、3727跌、220平／5578 | 29.24% 上涨；中位 −0.658%；上涨股成交额占 33.77%，不是资金净额 |

[指数与样本](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json) · [逐股筛选及 CSV 列表](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_stock_candidates.json)。核过 8 份 CSV 的字节哈希，重算 5583 个唯一代码，排除 5 只停牌；1.35638 万亿元成交。双同业/同市值组及 5 日、成交额合格池 2433 家，筛选五日收益和前五日量比可算、当日成交至少 1 亿、单日双超额绝对值至少 5pp，正向 122、负向 82。最高成交正线索 [华虹宏力](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/08.csv#L20) 190.30 元、+4.84%，相对两组 +6.30 / +5.40pp，但 5 日 −5.34%；负线索 [东方海洋](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/01.csv#L616) 6.20 元、−8.28%，相对 −7.90/−7.32pp，但 5 日仍 +3.68%。不像行业级领涨；没有单凭这两个日异常选股票。

## 3. 最值得分辨的两种解释

**广泛走弱、权重相对承接**胜过「只是电子拖累」：除去整个电子组，上涨仍仅 1,527/5,083＝30.04%，成交中上涨股约 34.76%；五个市值组日收益中位全负（−0.50%、−0.62%、−0.71%、−0.97%、−0.55%），小市值末组并非最差。实际沪深300成分44%上涨，按市值排的前300为46.67%，仅259只重合；中证1000实际成分23.8%上涨，与末端市值1000组（28.56%上涨，998有效）零重合。[汇总重合和源日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json) · [逐股五分组](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_stock_candidates.json)。[申万行业原始分区](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/sector_rotation/trade_date=2026-12-18/part-0acd43a16efa5fa31fa9.parquet) 一级 9 涨、22 跌，行业中位 −0.298%；交通运输 +0.99%，通信 −1.72%，汽车 −1.58%，机械设备 −1.48%。通信前一日 +1.53%，两日行业前五完全换位，佐证分化但不足以证明资金调仓。电子只有 104/495 上涨，半导体二级只有 49/182 上涨，华虹是个股异常。

在固定 12 月 18 日收益/成交额和有效过滤下，把 [12 月 11 日旧成分](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、两版共同留样、[12 月 14 日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet) 逐代码套回当日，沪深300上涨 45.00%→45.19%→44.00%，上涨股票成交额占 37.46%→37.33%→36.75%；中证1000为 24.50%→24.78%→23.80% 和 25.45%→26.35%→24.85%。上证50为 66.00%→66.67%→64.00%（65.18%→65.07%→59.85%）；中证500为 29.66%→29.84%→29.66%（25.08%→24.17%→23.33%，一只停牌剔除）。分组换样没有颠倒沪深300和中证1000，不能解释大小盘强弱。剔电子只提高约0.80pp；五日相对几乎打平、20日反向，限制了追空小盘。

**交割与再建仓是竞争解释，不是资金流结论。** 同日近月交割，IM2612减少74,782手，其他三月合计增加63,355，四月净减11,427；IF2612减少42,598手，其他三月合计增加21,520，四月净减21,078。IH/IC 四月分别净减10,306/9,141。[四个实际月份](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json)；[中金所交割公告](https://www.cffex.com.cn/cn/jystz/20261218/48968.html) 的 IM 交割参考 6138.64 不等于现金指数 6130.1591。四个仍可用 2701 日收为 IF 3965.8、IH 2766.6、IC 6428.4、IM 6091.0；期货减现货分别 −24.90、−15.97、−49.47、−39.16 点（各自点值不同），不能比较裸点值来排序。按同月收对收，1月 IF/IH/IC/IM 分别 +0.066%/+0.545%/−1.095%/−1.277%；IM 的 1 月基差 −33.44→−39.16点，IH −20.64→−15.97点。中信席位 IM2701 净额较前日 −812 手，而国泰净额 +1,277 手；榜单是席位，不是投资者身份。[期指明细](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet) · [席位原件](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/cffex_member_positions/trade_date=2026-12-18/part-36ccc58b9391d7d9ef4c.parquet) 双仓同源 Wind 的 16 份合约收盘和持仓一致；[商品仓股指分片](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/index_derivatives/part-001.json) IM2703 基差 −149.76 点，比例 −2.443%，原字段为小数。
 
[同一摘要的 Wind 期权](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json) 2,196 行中 2,068 有 IV、18 有记录盘口。仅看非交割日的同标的近月观察值：1 月 MO 选档 6100 的配对均值 29.10%，IO 4000 为 15.53%、HO 2800 为 11.58%；这是不同标的及离实值程度，不是可执行波动套利。[商品仓期权模型](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/report/part-002.json) 1月 MO 配对口径为 29.46%、模型远期 6085.90；2 月为 27.90%，而权益 Wind 2 月 29.21%。两套期限斜率不同，不能拼成波动信号。同执行价 6200 的 Wind 1月 29.41→28.55%、2月 29.52→29.01%；只看滚动平值 6200→6100 会掩盖下降。1月 MO 两翼 Delta +0.2765/−0.2755，对应 28.27%/31.28%，RR −3.01pp 是所选点近似而非严格 25Δ。 [期限与逐腿](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/options_surface/trade_date=2026-12-18/part-3d7d84f580851501962b.parquet)。到期日 2612 不用于近月风险定价。ETF 0/35 有同日经核净申赎；逐股融资 0/3896 可核同日余额，独立 EDB 总额同样未在本版确认。两者是缺测不是零流出。[资金分区与期限摘要](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json)

## 4. 下一次怎么验证

主观察：周一 12 月 21 日收盘在同样成交与收益过滤下，固定 12 月 18 日有效定义，同时看全 A 与当日中证1000。若全 A 上涨接近或超过半数、而中证1000上涨仍低于40%，只是权重相对再次胜出，不追小盘；两者均超过半数且小盘相对收益翻正，撤回「小盘修复更弱」。50%是多数参与界线，40%是本次验证门槛，不是回测信号。若广度明显改善但实际 2701 价差没确认，不抢方向；若交易所回购升而 DR007 不动，只核场所间资金差异，不从中推全市场赎回。以同时点的现货、合约和实际资金披露继续检验。
