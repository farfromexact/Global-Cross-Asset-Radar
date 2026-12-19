# A 股 Radar｜大小盘差距并非调样，先看交割后的第一天

交易日：2026-12-18。北京时间信息截点：2026-12-19 10:05（锁至 10:05:46）。China-Equity-Engine `d58f861bab227e6ed94448fbb331cb0598d5e5f8`；商品衍生品对照 `64d30240868fd4710a7bd513c1725624373a648b`。股指用 12 月 18 日收盘，商品夜盘交易日不替代指数日期。

## 市场判断

继续空仓，等中证1000固定周五名单在周一收盘能否恢复参与。不追上证50，也不凭交割日收弱追空 IM。未来 1–5 个交易日权重相对抗跌、小盘可能继续偏弱，确信度中低；1000 相对300五日仅落后 0.12pp，20 日仍领先 7.61pp。看到价格、宽度和期指月份变动，不知道机构净卖出。

仓内 12 月 18 日 35 只 ETF 有份额或净值字段，但 0/35 可核该日净申赎，不能用成交额代填；逐股融资 0/3896，Wind EDB 市场总额未提供。同一比较组 12 月 17 日融资增加 30.10 亿元，是旧日数据。[ETF](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/etf_flow/trade_date=2026-12-18/part-89734062d5085bf002ce.parquet) · [两融](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/margin_financing/trade_date=2026-12-18/part-2de2627feaac6efe4fe2.parquet)

## 市场内部发生了什么

| 12 月 18 日 | 收盘及日变化 | 有效成分上涨或成交占比 |
|---|---|---|
| 上证综指 | 3619.74、+0.10% | — |
| 上证50 | 2782.57、+0.37% | 32/50，上涨股成交占 59.85% |
| 沪深300 | 3990.70、−0.05% | 132/300，36.75% |
| 中证500 | 6477.87、−0.89% | 148/499，23.33% |
| 中证1000 | 6130.16、−1.18% | 238/1000，24.85% |
| 全 A | 等权中位 −0.658% | 1631 涨、3727 跌、220 平；成交 1.35638 万亿元、上涨股占 33.77% |

[指数](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet) · [广度](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/market_breadth/trade_date=2026-12-18/part-90eabf6e21ea12990f29.parquet)。[申万行业原件](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/sector_rotation/trade_date=2026-12-18/part-0acd43a16efa5fa31fa9.parquet)一级 22/31 下跌，通信 −1.72%、汽车 −1.58%、机械 −1.48%，运输 +0.99%、银行 +0.46%。科创50 +0.28% 与电子指数 −0.73% 共存；五个市值组中位数全负，最小组 −0.50%、最大组 −0.55%、第二大组 −0.97%，不是越小跌得越多。

**固定行情重算调样。** 将 [12/11 旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、共同留样和 [12/18 新名单](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)套相同 12/18 个股收益、成交额与有效过滤。沪深300 上涨比例 45.00%／45.19%／44.00%，上涨股成交额占 37.46%／37.33%／36.75%；中证1000 为 24.50%／24.78%／23.80% 和 25.45%／26.35%／24.85%，排序不翻。1000 新入 15/100 涨、剔除 22/100 涨，只压低总体 0.70pp。市值前300与沪深300重合259，中证1000与市值末1000零交集。不能以 IM 代全市场微盘。[调样原件](https://oss-ch.csindex.com.cn/notice/20261127153013-%E9%99%84%E4%BB%B6%EF%BC%9A%E9%83%A8%E5%88%86%E6%8C%87%E6%95%B0%E6%A0%B7%E6%9C%AC%E8%B0%83%E6%95%B4%E5%90%8D%E5%8D%95.pdf) · [分组摘要](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json)

**逐股初筛没有新仓。** 八份 CSV 字节与 SHA-256 一致，实算 5583 唯一代码、5 停牌、5578 有效，5217 有双重同业；成交及历史过滤池 2433，双超额门槛正负 122/82。五日 12/14–18，成交量基线用 11、14–17 日。[筛选与原始行清单](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_stock_candidates.json)。[688347 华虹宏力](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/08.csv#L20) 190.30 元 +4.84%，相较行业和市值组 +6.30/+5.40pp，但五日 −5.34%、行业 +0.17%，又是沪深300新入样本，不能指作被动净买入。[002086 东方海洋](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/01.csv#L616)日跌 8.28%、五日涨 3.68%，成交仅相对此前五日均额 0.97 倍。两者不是持续信号。

## 最值得分辨的两种解释

广泛风险收缩比「只是调样或电子拖累」更贴合。剔除电子仍仅 1527/5083 涨，较全市场提高约 0.8pp；旧名单和留样不翻。反方是交割与获利回吐，所以不会自动成为新空头趋势。IM 12/1/3/6 月持仓变动 −74782/+22726/+33819/+6810，合计 −11427；存续增量/到期减少 84.7% 不是同账户滚仓率。[期指原始](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet) 与[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/index_derivatives/part-001.json) 16 只同日收、结、昨结、量仓一致（同源 Wind）。IF/IH/IC/IM 1 月收 3965.8/2766.6/6428.4/6091，对现货基差 −24.90/−15.97/−49.47/−39.16 点。IM2701 多空两份前20名榜分别增 19319/18690 手，样本不同，不能直接相减当机构方向。[席位原件](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/cffex_member_positions/trade_date=2026-12-18/part-36ccc58b9391d7d9ef4c.parquet)

[Wind 逐腿](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/options_surface/trade_date=2026-12-18/part-3d7d84f580851501962b.parquet) MO 1／2 月同 6100 配对均值 29.10/29.21%；两翼实际 Delta 1 月 +.2765/−.2755、2 月 +.2680/−.2561，RR C−P 约 −3.01/−4.06pp，说明这组保护报价相对贵，不代替方向。HO1 月认购最近 +.1862 未达到 ±.05 容差，不报 RR。[商品模型](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/index_radar/part-001.json)同执行价 1／2 月 29.46/27.90%，期限斜率翻转，远期/模型不一致，不将两仓拼成可做价差；交割日旧 2612 不作 IV 开仓依据。

## 下一次怎么验证

周一 12/21 15:00，用固定周五中证1000名单。若上涨超过半数且这些股票贡献至少半数有效成交额，撤销延续偏弱、转中性；若上涨不多于 238 只且现货收低于周五低 6105.12，再研究空头；混合继续空仓。停牌或缺列用当日可比分母并披露，门槛不是交易模型。下一次日盘 09:30 开，不能用周一收盘才见的触发模拟周一收成交。

IM2701 周五 6091。假设空头目标现货 6000、期货归零基差；失效现货回周四收盘 6203.24、贴水仍39.16，乘数200元/点、每手往返摩擦假设500，净利 17,700、净亏约15,116 元，1.17R、两状态保本约46.1%；若失效时贴水也收零，约亏22,948 元，跳空可能更大。要有2R须空在至少6111.89，与现货低于6105.12才确认、且期货不转升水无交集。若目标到达时贴水仍39.16，最低卖价降至6098.83，说明真正敏感的是目标期基差。现货方向猜对仍可因基差路径损失，条件未成不下单。
