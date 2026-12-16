# A 股收盘 Radar｜上涨股占了过半成交，拿掉通信或电子就不成立

交易日：2026 年 12 月 16 日，15:00 收盘｜信息截点：北京时间 2026-12-16 20:53。权益仓 `89e0396b6ea253b31b4e0da8c57d34f92b0d01c0`（16:33 发布），商品仓 `e4e3016ed2a8233a3b17f0cf1741eb74505e3550`（16:37 发布，仅交叉核验股指）。均为 Wind 日终数据，非盘中可成交报价；未取得可独立核对当日四指数点位的交易所原始文件。

## 1. 市场判断

**继续空仓。12 月 17 日收盘先看通信、电子之外的股票，能不能同时拿回上涨家数和上涨股成交额的多数。** 今天沪深 300 涨 0.10%，中证 1000 跌 0.05%，全 A 却只有 27.13% 的股票上涨。上涨股占了 52.39% 的成交额，只剔除通信就降到 49.56%，只剔除电子也降到 49.30%。这不是普涨，也不是一只龙头独撑。见[指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/index_daily/trade_date=2026-12-16/part-12b29378ba150f550e55.parquet)、[全 A 广度](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/market_breadth/trade_date=2026-12-16/part-2cc7ad7fcbd3d4a799e7.parquet)及[逐股分组与八份明细索引](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_stock_candidates.json)。

未来一至五个交易日，基准判断是**反弹中的分化，不追大盘，也不因小票普跌就做空中证 1000**，把握中等偏低。换成两日，两个指数的内部强弱就会倒过来。[当日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/etf_flow/trade_date=2026-12-16/part-2538384fa1ea5f81d1b0.parquet)的份额与净值未完成源日配对，[融资](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/margin_financing/trade_date=2026-12-16/part-075e4805b221539576e8.parquet)也只到前一天，不能把今天的集中成交说成机构净买入或撤资。

## 2. 市场内部发生了什么

[12 月 16 日指数](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/index_daily/trade_date=2026-12-16/part-12b29378ba150f550e55.parquet)按收盘对昨收、五日对 12 月 9 日收盘；[广度](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/market_breadth/trade_date=2026-12-16/part-2cc7ad7fcbd3d4a799e7.parquet)只计有交易及有效收益的股票。上涨股成交占比是这些股票的全天成交额占样本成交额的比例，不是买入额。

| 样本 | 收盘点位 | 当日 / 五日 | 上涨 / 有效 | 上涨股成交占比 |
|---|---:|---:|---:|---:|
| 上证 50 | 2,777.63 | −0.01% / −1.63% | 24/50 | 51.61% |
| 沪深 300 | 3,995.20 | +0.10% / −0.02% | 121/300 | 58.62% |
| 中证 500 | 6,562.12 | +0.08% / +1.05% | 175/499 | 57.62% |
| 中证 1000 | 6,192.54 | −0.05% / +1.25% | 374/1,000 | 55.82% |
| 创业板指 | 2,359.21 | +1.29% / +2.38% | 63/99 | 79.08% |
| 全 A | 不适用 | 当日个股中位数 −0.84% | 1,513/5,576 | 52.39% |

[前一天](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/market_breadth/trade_date=2026-12-15/part-2793adad609d462d0ce0.parquet)全 A 上涨 2,147/5,578，今天少了 634 家，成交额反而从 13,605 亿元升至 14,108 亿元。[申万一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/sector_rotation/trade_date=2026-12-16/part-c580f60742147b7e1ec4.parquet)有 8/31 个指数上涨，仅通信、电子、煤炭内部过半股票上涨。通信涨 2.69%，72/122 家上涨；电子涨 0.53%，291/495 家上涨。两者合计成交 4,698 亿元，67.11% 来自上涨股。剔除这两组，余下 4,959 只有 1,150 只上涨，上涨股成交仅 4,238/9,410 亿元（45.04%）；再剔除 360 只缺行业的股票，仍仅 44.99%。只去掉成交第一的中际旭创，全市场这一比例仍有 51.68%。

**数据仓全量筛选，本轮核对原始行值。** [筛选及 12 月 9 日至 16 日源表](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_stock_candidates.json)最晚行情字段取得于 16:31:30，八份 CSV 共 5,582 个不同代码，去掉 6 家停牌，涨、跌、平为 1,513、3,944、119 家。行业与市值组同时可比 5,216 家；有五日收益、前五日均成交额可比且当日成交至少 1 亿元的 2,373 家中，日收益同时跑赢或跑输申万一级与总市值五分位组中位数至少 5 个百分点的分别为 123、61 家。两边成交第一都在最高市值组：

- [中际旭创 300308.SZ](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/stock_rows/03.csv#L383)收 445 元，涨 6.41%，超通信、同市值组 6.14、6.80 个百分点；五日涨 10.01%，成交额为此前五日均值的 1.43 倍。
- [常山北明 000158.SZ](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/stock_rows/01.csv#L59)收 20.39 元，跌 10.02%，落后计算机、同市值组 9.89、9.63 个百分点；五日跌 19.25%，成交额仅 0.70 倍。两只同组、方向相反，买入“大市值”并不能复制通信的强势。

## 3. 最值得分辨的两种解释

**更像此前反弹受阻，尚不足以判定小盘风格反转。** 剔除通信、电子的 4,959 家中，4,956 家有完整五日收益。按[八份 CSV 的 pct_chg、ret_5d_pct 与 sw_l1](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_stock_candidates.json)交叉统计，今天下跌的 3,698 家里，有 2,487 家（67.25%）从 12 月 9 日收盘算起仍然上涨。整个可比组五日上涨 3,441 家。这既解释了为什么今天跌得普遍，也解释了为什么追空可能太晚。

**最强反证是，大盘今天的优势经得起换名单。** [市值与成分交集](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/chat/radar_screen.json)显示，市值前 300 与沪深 300 重叠 260 家；市值后 1,000 与中证 1000 重叠 **0 家**，前者只有 136/997 上涨，不能据此做空 IM。把[12 月 11 日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14 日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)及共同成分逐码套在[16 日同一组有效行情](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-16/part-cb7d044bc2b736580bb7.parquet)上：

- 沪深 300 的旧名单、共同留样、新名单分别有 115/300、107/270、121/300 上涨，上涨股成交占 57.96%、58.87%、58.62%。调出 8/30 上涨，调入 14/30。
- 中证 1000 同口径为 367/1,000、327/900、374/1,000，占 56.64%、55.99%、55.82%。调出 40/100 上涨，调入 47/100。两项都是沪深 300 领先，调样放大了差距，没有改变方向。

**拿掉通信和电子，同日的成交优势就反转。** 在共同成分中剔除这两个行业，沪深 300 仍有 76/222 家上涨，略好于中证 1000 的 243/778 家，但上涨股成交占比变为 46.51% 对 52.78%。改用新名单剔除两行业，还是 47.79% 对 52.38%。今天能确定的是沪深 300 的上涨家数占比更高；不能确定的是，离开这两条主线，大盘仍有更广的成交支持。

**只把起点往前移一个交易日，结论就反转**。按[15 日逐股收益](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/stock_daily/trade_date=2026-12-15/part-3d6f669c840ced57e432.parquet)与 16 日连乘，以 ±0.00000001 个百分点内为平，仍用 16 日成交额作权重。共同留样中，沪深 300 两日累计上涨 94/270、占当日成交额 56.39%；中证 1000 是 377/900、60.79%。新名单也是 111/300 对 439/1,000，58.88% 对 61.51%。这检验的是累计上涨股票在今天的成交分布，不是两天资金流。指数本身，中证 1000 减沪深 300 从当日 −0.15 个百分点变为三日 +0.79、五日 +1.27、二十日 +2.02。

**资金没有给出延续的证据。** 16 日 35 只 ETF 可核申赎为 0/35，融资余额覆盖 0/3,896，独立全市场两融余额待报。最近可核的是[14 日份额](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/etf_flow/trade_date=2026-12-14/part-db31da3ca039c8f306c7.parquet)至[15 日份额及净值](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/etf_flow/trade_date=2026-12-15/part-71205832ff2929116aa0.parquet)（16 日 16:30 补齐），按份额变化乘净值估算，35 只无异常事件标记。中证 1000 五只净申购 24.61 亿元，560010 贡献 21.34 亿元，占五只绝对额之和 83.82%，剔除后 +3.26 亿元；沪深 300 五只净申购 5.24 亿元，510300 贡献 4.94 亿元，占 82.38%，剔除后 +0.30 亿元。[15 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/margin_financing/trade_date=2026-12-15/part-fed9c4137fbc09a9859d.parquet)给出相反倾向：中证 1000 同样本 931 家融资余额减 6.88 亿元，沪深 300 的 299 家增 12.15 亿元。全 A 可比 3,896 家融资余额减 6.23 亿元，与买入减偿还近似；独立 EDB 两融余额 22,310.65 亿元，含融券，不与逐股值相加。

**期货、期权都不足以替代现货确认。** [16 日期指](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/futures_daily/trade_date=2026-12-16/part-bacaca3f57b78a472308.parquet)与[15 日](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/futures_daily/trade_date=2026-12-15/part-ae874f924e64a849fc8e.parquet)按同合约核对，[商品仓同日 16 份合约](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/index_derivatives/latest.json)收盘、结算、成交、持仓均一致。沪深 300 的 IF2612 减仓 18,398 手，其余三个月份合计增 21,191 手；中证 1000 的 IM2612 减 27,657 手，其余三个月份合计增 35,058 手。远月增量足以容纳近月减量，不证明全部移仓，更不证明空头回补。[IM2701 多空前二十榜](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/cffex_member_positions/trade_date=2026-12-16/part-aa332bb8a125e5dae78e.parquet)各榜报告增量相减为 −999 手，仅看[同时上榜的 14 个席位](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/analysis/member_net_by_seat/trade_date=2026-12-16/part-00099780992f2264078f.parquet)缩至 −114 手，不能当作机构净卖出。

[1 月收盘基差](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/futures_basis_spread/trade_date=2026-12-16/part-1f9125acdd74dec4acd3.parquet)按期货减现货，IF2701 收 3,962、贴水 33.20 点，IM2701 收 6,149.4、贴水 43.14 点。即便假设到期指数与今天相同，按期货名义等额多 IF、空 IM 的理论收敛差也只有 13.66 个基点（各腿现货除期货再相减，未扣成本）；换成三月 IF2703（3,906.6）、IM2703（6,042.4），反为 −21.67 个基点。这个静态差额不是未来五天的预期收益。

[Wind 期权期限表](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/analysis/option_expiries/trade_date=2026-12-16/part-5717846b590e5dd2af58.parquet)中，中证 1000 期权 MO 的 12 月 18 日与 1 月 15 日到期、同为 6,200 点执行价，认购认沽平均 IV 分别为 28.82%、30.01%；[商品仓收盘价 Black-76 模型](https://github.com/farfromexact/China-Commodities-Engine/blob/e4e3016ed2a8233a3b17f0cf1741eb74505e3550/data/index_derivatives/radar_latest.json)为 35.40%、30.85%，连斜率都相反。保持两月各自收价、远期和利率不变，仅各加一个自然日重估，得到 28.90%、30.35%，斜率就翻了。这是模型的日期敏感性，不是对 Wind 算法的归因。[近月 6,300 购](https://github.com/farfromexact/China-Equity-Engine/blob/89e0396b6ea253b31b4e0da8c57d34f92b0d01c0/data/options_surface/trade_date=2026-12-16/part-988ec39f1cb6b1edae63.parquet)与 6,100 沽的 Wind Delta 为 +0.2725、−0.2749，认购减认沽 IV 为 −0.96 个百分点，仅说明该组认沽隐含波动率更高，不能推出方向或日历价差机会。

## 4. 下一次怎么验证

12 月 17 日 15:00 收盘后，等当日逐股数据齐全，**固定 16 日通信、电子之外的 4,959 个代码**，对各股昨收计算涨跌，未分类股票仍保留在样本内。若至少 2,480 家上涨且上涨股成交额也超过该组一半，把判断改为反弹向外扩散；只有一项过半，仍按集中行情处理。两项均未过半，先看前述 4,956 家自 12 月 9 日收盘至 17 日的累计上涨数。若降至 2,478 家或以下，即净少至少 963 家，才改判这轮修复已失去多数股票支撑。

以上是本期的多数检验，不是回测买卖点。停牌或缺值不算下跌，不缩小固定分母；缺项足以改变结果就暂不判定。收盘确认不等于能以该收盘价成交。
