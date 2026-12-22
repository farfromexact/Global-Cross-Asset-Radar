# A 股收盘 Radar｜大盘今天抗跌，周一的反弹还剩多少？

交易日 2026-12-22｜信息截点 2026-12-22 17:09 北京时间｜规则 v26｜[权益仓 d73629571a339ffa89026d5ff4606518b606ef1b](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/radar_manifest.json) · [商品仓 c2e8fc2079d1c41e4d5cea33f4b19664395dfae6](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/radar_manifest.json)

## 1. 市场判断

**继续空仓，等周三收盘看有多少股票能保住周一的涨幅。** 今天[全 A 有 4404／5575 只下跌](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/market_breadth/trade_date=2026-12-22/part-c96102e1fc8edd395996.parquet)，[沪深300 跌 0.78%，中证1000 跌 2.02%](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-22/part-1ac3be613721ad8d3d97.parquet)。把周一和周二合起来看，剔除通信、电子、计算机和未分类股票后，周一上涨且两天都有有效行情的 3558 只股票中，仍有 2416 只保住了部分涨幅。[周一逐股行情](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-21/part-b04149733ce6b4027766.parquet) · [周二逐股行情](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-22/part-9544c0211ed84319800a.parquet)

未来一至五个交易日倾向**震荡偏弱，确信度中等**。多数行业内部已经走弱，但上周五以来的涨幅仍有相当部分保留，追空依据也弱。大盘相对抗跌更适合解释今天的盘面，换到两日窗口优势就消失。今天的 [ETF 申赎](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/etf_flow/trade_date=2026-12-22/part-a8d46651b7ab1fd6b6c4.parquet)与[两融](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/margin_financing/trade_date=2026-12-22/part-007f23001cb087c46e83.parquet)均待披露，尚不能把跌势归为资金持续撤离。若上述 3558 只中保住涨幅的降至半数或以下，才把判断下修为持续走弱。

## 2. 市场内部发生了什么

[收盘价和日收益](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-22/part-1ac3be613721ad8d3d97.parquet)于 16:36 取得。[广度](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/market_breadth/trade_date=2026-12-22/part-c96102e1fc8edd395996.parquet)按当日实际成分计，上涨成交占比是上涨股成交额除以有效股总成交额。两日收益从 [12 月 18 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)起算，五日从 [15 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-15/part-ac92909773405e7d0513.parquet)起算。

| 指数或样本 | 收盘点位 | 当日 | 两日 | 五日 | 当日上涨／有效 | 上涨成交占比 |
|---|---:|---:|---:|---:|---:|---:|
| 上证50 | 2765.18 | −0.04% | −0.63% | −0.46% | 27／50 | 40.83% |
| 沪深300 | 3956.55 | −0.78% | −0.86% | −0.87% | 146／300 | 32.05% |
| 中证500 | 6485.18 | −1.32% | +0.11% | −1.09% | 162／499 | 30.47% |
| 中证1000 | 6132.67 | −2.02% | +0.04% | −1.02% | 196／999 | 22.43% |
| 全 A 个股中位数 | — | −1.47% | +0.35% | −0.95% | 1081／5575 | 28.33% |

全 A 两日、五日分别取 5574、5572 只逐日有效股票。五日用 [16 日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-16/part-68dd7873cff080cf2df3.parquet)、[17 日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-17/part-3ff0da1d27a2beb9998b.parquet)、[18 日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)、21 日和 22 日逐股收益连乘后取中位数。[周一](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/market_breadth/trade_date=2026-12-21/part-1713defff43b98fb776c.parquet)上涨 4714 只，周二成交额从 1.37 万亿增至 1.44 万亿元，站上 20 日线的比例却从 74.89%（5551 只有效）降至 58.27%（3234／5550）。卖压扩散得很快，价格尚未普遍跌破这条均线。

**按旧名单，沪深300 会有过半股票上涨。** 按总市值排序，前 300 与沪深300 重合 260 只，后 1000 与中证1000 重合为零。市值最小一组只有 112／997 上涨，比中证1000 更弱。将 [11 日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14 日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)和两者的交集都套在 [22 日同一批成交股](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-22/part-9544c0211ed84319800a.parquet)上，新名单与 22 日相同。以下各格依次为上涨家数／有效家数、上涨成交占比。

| 样本 | 旧名单 | 留样 | 新名单 | 剔除 | 新入 |
|---|---|---|---|---|---|
| 沪深300 | 155／300，36.44% | 144／270，36.20% | 146／300，32.05% | 11／30，43.00% | 2／30，1.52% |
| 中证1000 | 210／999，23.50% | 191／899，25.32% | 196／999，22.43% | 19／100，11.44% | 5／100，4.45% |

沪深300 新入的 30 只成交 469.37 亿元，只有 7.15 亿元落在上涨股上。换掉旧样本使上涨股从过半变成不足半数。即使剔除当天最强的银行、食品饮料，沪深300 仍有 113／267 上涨，中证1000 为 176／967，但上涨成交占比只剩 24.16% 对 21.91%，差距从 9.62 缩到 2.26 个百分点。

**换起点，谁更强就不同了。** 从[周一收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-21/part-bf7a01518952a4e77f9e.parquet)看，沪深300 领先 1.24 个百分点。往前多算一个交易日，反而落后 0.90 个百分点。仍固定周二成交额，按两日累计收益为正重算，旧名单、留样、新名单的沪深300 与中证1000 的上涨率之差分别为 3.94、2.83、−0.39 个百分点。新名单下，两日上涨股占周二成交的 38.01% 对 53.78%。[五日领先仅 0.14 个百分点，二十日落后 5.94 个百分点](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/analysis/style_relative_performance/trade_date=2026-12-22/part-099b941b3f46dbac1976.parquet)。样本替换能翻转接近持平的家数排名，解释不了两日的成交差距，旧名单也只有 43.92% 对 51.76%。在两个指数各有至少 5 只有效股的 18 个申万一级行业里，沪深300 单日上涨率在 17 个行业占优，换成两日只剩 10 个。

**同属沪深300，两只异常股走向相反。** [数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/radar_stock_candidates.json)。8 份 CSV 共 5583 个不同代码，剔除 8 只停牌后均有成交和有效日收益，1081 涨、4404 跌、90 平，逐股行情最晚取得于 16:37。总市值五分组覆盖 5575 只，申万一级缺 361 只。另要求五日收益与[15 日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-15/part-3d6f669c840ced57e432.parquet)至 21 日的日均成交额可算、当天成交至少一亿元，剩 2393 只。日收益同时高于或低于行业及市值组中位数至少 5 个百分点的各有 111、109 只，分别取成交额最高者。

- [三六零 601360.SH，第 264 行](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/stock_rows/06.csv#L264)涨 5.02%，比计算机中位数 −2.96% 高 7.98 个百分点，比最高市值五分组中位数 −0.68% 高 5.70 个百分点。五日涨 14.43%，当日成交为前五日均值的 5.23 倍。但[计算机只有 43／335 上涨](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/sector_rotation/trade_date=2026-12-22/part-96c804e778056747f1b6.parquet)，难以代表全行业转强。
- [中际旭创 300308.SZ，第 383 行](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/stock_rows/03.csv#L383)跌 9.91%，比通信中位数 −4.09% 低 5.82 个百分点，比同一市值组低 9.23 个百分点。五日跌 4.01%，成交仅为前五日均值的 1.15 倍。通信有 116／122 下跌，个股跌幅特殊，下跌方向却很普遍。两条线索都不足以支持单股新仓。

## 3. 最值得分辨的两种解释

**科技股急跌能解释大盘承压，但回吐已扩散至多数行业。** [申万一级指数及其成分](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/sector_rotation/trade_date=2026-12-22/part-96c804e778056747f1b6.parquet)于 16:37 取得，全表 156 行中一行缺涨跌幅，一级 31 个齐全。通信跌 6.35%、电子跌 4.22%、计算机跌 2.07%，三者占全 A 成交 41.2%。沪深300 剔除三者后有 135／223 上涨，上涨成交占比也升至 60.96%。但全市场剔除同样三行业和未分类股票，余下 4262 只仍有 3212 只下跌。一级指数虽有 8 个收涨，内部涨多跌少的只有银行和食品饮料。

**资金对“连续撤离”的支持有限。** [22 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/etf_flow/trade_date=2026-12-22/part-a8d46651b7ab1fd6b6c4.parquet)截至 16:37 有 35 只份额和净值都与上日相同，确认 0／35。对 21 日，[摘要](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/radar_screen.json)的前一日可用数为零，但[21 日原表](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/etf_flow/trade_date=2026-12-21/part-1fb48573af4255d9ad5d.parquet)于 22 日 16:35 补取，35 只的 nav_source_confirmed 均为数值 1，质量列均为已核对输入。用当日份额减 [18 日份额](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/etf_flow/trade_date=2026-12-18/part-f80d9d46fecfc15e50a3.parquet)，再乘当日每份净值，逐只复算再分组，与[按指数汇总](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/analysis/etf_index_flows/trade_date=2026-12-21/part-16e59560a5fa8f9774f1.parquet)相符。折算字段为空，事件标记均空，两日净值与复权净值比值稳定。以下仅在未发生额外折算的假设下估算 21 日申赎，剔除这组估算也不改变对周二的判断。

| 跟踪样本，各 5 只 | 净申赎，亿元 | 绝对额最大产品 | 占组内绝对额之和 | 剔除后，亿元 |
|---|---:|---|---:|---:|
| 上证50 | +13.10 | 510050 | 96.1% | +0.51 |
| 沪深300 | +37.49 | 510300 | 86.4% | +5.10 |
| 中证500 | +42.03 | 510500 | 84.7% | +6.44 |
| 中证1000 | +40.16 | 159845 | 39.9% | +24.13 |
| 中证A500 | +9.84 | 159338 | 49.4% | +3.58 |
| 科创50 | +30.67 | 588000 | 67.6% | +8.57 |
| 创业板指 | −10.14 | 159915 | 66.5% | −3.13 |

周一中证1000 的申购更分散，但[18 日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)至[21 日同代码融资余额](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-21/part-b04149733ce6b4027766.parquet)中，沪深300 的 299 只增 5.08 亿元，中证1000 的 931 只减 0.58 亿元，两个渠道的指向有差异。[21 日两融原表](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/margin_financing/trade_date=2026-12-21/part-14c2ff8377433a6c5864.parquet)于次日 16:36 补取，3897 只融资余额 20652.95 亿元，同样本增 37.33 亿元，融资买入减偿还也约为 37.33 亿元，两者相差 63 元。独立 EDB M0075992 的市场两融余额为 22315.46 亿元。[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/margin_financing/trade_date=2026-12-22/part-007f23001cb087c46e83.parquet)逐股融资 0／3897，独立总额行也未见，无法判断当天杠杆增减。

**中证1000 期指减仓，移仓只能解释一部分。** 比较 [21 日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-21/part-1ce7968d62562ffeaf3d.parquet)与 [22 日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)同合约，按 2701、2702、2703、2706 顺序列持仓变化。22 日 16:37 取得，16 个合约的收盘、结算、成交和持仓与 [16:42 生成的商品仓日盘记录](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/index_derivatives/latest.json)一致。21 日新上市二月合约缺前收，不影响持仓比较。基差按[期货收盘减现货收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_basis_spread/trade_date=2026-12-22/part-b701ac296b43cea776f7.parquet)计。

| 品种 | 一月收盘／结算，点 | 一月基差，点 | 四个月持仓变化，手 | 合计变化，手 |
|---|---:|---:|---:|---:|
| IH | 2752.4／2751.4 | −12.78 | +1891、+157、+1492、+682 | +4222 |
| IF | 3935.6／3937.6 | −20.95 | +677、+987、+4617、+2070 | +8351 |
| IC | 6445.4／6455.4 | −39.78 | −2671、−6、−2720、+2289 | −3108 |
| IM | 6099.2／6105.0 | −33.47 | −5199、−484、−83、+2773 | −2993 |

IM 六月净增量相当于其余月净减量的 48%，不能把跨月净减的 2993 手也算作移仓。[22 日会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/cffex_member_positions/trade_date=2026-12-22/part-1b5b933c9d3e12fd436f.parquet)覆盖一、三、六月，每合约多空各前 20 席。IM2701 多榜减 1887 手，空榜减 3352 手，限双榜共同 14 席则分别减 1910 和 2408 手。平空与平多可以并存。相对[前一日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_basis_spread/trade_date=2026-12-21/part-d7390b9e8fe6860f0736.parquet)，IM2701 只多贴水 0.27 点，IM2703 多贴 13.47 点。远月贴水扩大，近月却没有明显的额外抛压，不能据此断言空头主导。

**中证1000 的隐含波动率上升，换执行价放大了升幅。** 用 [21 日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/options_surface/trade_date=2026-12-21/part-3ccb4d1c8c7465ce4676.parquet)与 [22 日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/options_surface/trade_date=2026-12-22/part-fb7f6ccd69dd4c887b73.parquet)同为 2027 年 1 月 15 日到期的 Wind 行权价明细，21 日 MO、IO 一月合约于当日 15:37 取得，22 日分别于 16:38 和 16:37 取得。MO2701 两天均有 54／54 个有效年化隐含波动率（IV），均有成交，按最接近现货的购沽均值，平值从 [6300 档 25.665%](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/analysis/option_expiries/trade_date=2026-12-21/part-791e27ca4b6516bf737e.parquet)移到 [6100 档 27.770%](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/analysis/option_expiries/trade_date=2026-12-22/part-849fb850908edd1ca254.parquet)，表面升 2.105 个波动率点。固定 6100，26.58% 升至 27.77%，只升 1.19 点。固定 6300 升 1.005 点。同期 IO2701 固定 3950 反降 0.275 点。

按绝对 Delta 距 0.25 不超过 0.05，MO 的 6400 购与 5800 沽分别为 +0.2604、−0.2498，购减沽 IV 为 26.95% − 29.75% = −2.80 点。[商品仓模型](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/index_derivatives/latest.json)按收盘价和远期 Delta 选腿，6100 购沽均值 28.70%，该仓距目标最近的 5900 沽 Delta 为 −0.3169，超出容差，不能拼接偏斜。保险溢价反映尾部风险，无法给出下一天的涨跌概率。

## 4. 下一次怎么验证

**只跟踪同一批反弹股能否守住涨幅。** 固定 22 日已分类且不含上述三个科技行业、21 日和 22 日均有效的 4261 只，取其中 21 日上涨的 3558 只。从 [18 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)起连乘逐日收益，累计百分数保留九位小数后判正负，用[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-22/part-9544c0211ed84319800a.parquet)与起点的复权收盘交叉核对。129 只恰好持平，直接按浮点数判正会把部分平盘误计为上涨。22 日虽有 2846 只回落，但只有 1142 只已吐尽涨幅。按[上交所 2025 年 12 月 22 日休市通知](https://www.sse.com.cn/disclosure/announcement/general/c/c_20251222_10802507.shtml)与[中金所 2025 年 12 月 17 日通知，中信期货转载](https://www.citicsf.com/e-futures/content/000509/819778)，[股指期货无夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/index_derivatives/latest.json)，下一日连续交易自 12 月 23 日 09:30 开始。等 15:00 收盘并取得逐股数据后再判。

- 累计收益仍正的降至 **1779 只或以下**，即净少至少 637 只，说明至少半数反弹已经消失，下修为持续走弱。
- 增至 **2669 只或以上**，即至少四分之三仍有收益，撤销偏弱判断，改看反弹修复。中间区间维持震荡偏弱。两条线是本期判断条件，未作历史优化。缺报价时分别按全涨、全未涨算上下界，跨线则不改判。

**为何不做多 IF、做空 IM？** [10 月 16 日以来 48 次收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/index_derivatives/radar_history.json)中，沪深300 单日领先至少 1 个百分点后，已有完整次日观测的 16 次里 9 次继续领先，五日窗口为 8／15。再要求像这次一样两日累计仍落后，次日只剩 0／2。观察期短且窗口重叠，不能把这些频数当作交易胜率。

用 22 日收盘作压力测试，多一手 [IF2701](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/bk/kj/jyxl_3494/202302/P020230306506944640628.pdf#page=29)、空一手 [IM2701](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf#page=1)，每点分别为 300、200 元，名义金额 118.07 万、121.98 万元。假定下一交易日现货均不动，两腿基差都回到 21 日点数，一月组合毛收益为 3.0925 × 300 − 0.2734 × 200 = 873 元。换成三月，按 IF2703 收 3880.4、IM2703 收 5990.0，毛收益只剩 153 元。若进出各腿各损一跳，仅滑点就是 200 元，尚未扣费。

即使给一月组合上述有利的基差变化，沪深300 不动，中证1000 只需反弹 0.071% 左右就能耗尽毛利。若两月组合的基差均回到 21 日水平，且中证1000 单独收回当天相对跌幅的十分之一，两组合分别毛亏约 652、1372 元。反过来，若基差再走一次周二的变化，即使沪深300 涨 0.05%、中证1000 不动，一月仍毛亏约 280 元。**今天的相对强度无法支持这笔价差交易，单买收于 [4.032 元的 510300.SH](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/etf_flow/trade_date=2026-12-22/part-a8d46651b7ab1fd6b6c4.parquet)还要承担市场整体下跌。** 两者都放弃。明日只改判断，不能按确认收盘价回填成交，最早也要到 24 日重新定价。
