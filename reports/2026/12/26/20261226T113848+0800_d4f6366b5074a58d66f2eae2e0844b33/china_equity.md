# A 股收盘 Radar｜拿掉金融股，沪深 300 还领先吗？

交易日 2026-12-25 ｜ 北京时间截点 2026-12-26 11:18 ｜ [权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json) `829da495c419dbd1eb55c688723b79f736f6e917`，Wind 收盘数据及同版重算。

## 市场判断

**继续空仓。只考虑周一反弹到 6020–6040 后试空一手中证 1000 股指期货 2027 年 1 月合约 IM2701。** [周末休市](https://www.citicsf.com/e-futures/content/000509/819778)，未来 24 小时没有可成交窗口。最容易错过的是周一直接破低。按[周五收盘 5904.8](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)模拟，追空到 5890 扣成本只赚 1,460 元，涨到 6080 却亏 36,540 元。周一若先打到这两个价位中的任一个，就不再做这笔。最脆弱的假设是反弹仍会遇到抛压，成交后若一手可买回的卖一达到或超过 6080，认错离场。

[全 A 只有 735/5577 家上涨](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-25/part-dfd280a3da56dd1c4cc1.parquet)，连[沪深 300 也跌了 0.68%](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-25/part-aaeb32b1aa31691f9796.parquet)。未来一至五个交易日，我更倾向于反弹难以扩散，确信度中等。大盘股今天较抗跌，但剔除银行和非银金融后，沪深 300 上涨股的成交额占比反而低于中证 1000，押注持续的大小盘轮动把握更低。[25 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-25/part-e11449a5a1e5eea1a860.parquet)和[融资](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-25/part-4ffa9f0c5898de86e011.parquet)都不能确认当日资金方向，不能从成交活跃直接推断资金出逃。

## 市场内部发生了什么

下表按[25 日指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-25/part-aaeb32b1aa31691f9796.parquet)和[广度原件](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-25/part-dfd280a3da56dd1c4cc1.parquet)列示，收益相对前收。涨股金额占比用上涨股票全天成交额除以同组有收益且有成交的股票成交额。指数收益按指数口径，成分股中位数等权。

| 样本 | 收盘点位及日涨跌 | 上涨家数／有效 | 个股中位数 | 涨股金额占比 |
|---|---:|---:|---:|---:|
| 全 A | — | 735/5577 | −3.21% | 24.50% |
| 上证 50 | 2751.70，−0.27% | 21/50 | −0.30% | 42.00% |
| 沪深 300 | 3902.84，−0.68% | 109/300 | −0.44% | 31.33% |
| 中证 500 | 6317.77，−1.46% | 153/500 | −0.94% | 27.92% |
| 中证 1000 | 5930.48，−2.21% | 198/1000 | −2.05% | 26.36% |
| 当日总市值后 1000 | — | 33/996 | −4.24% | 5.97% |

[周四](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-24/part-d5434910042db23b2ee1.parquet)还有 2943/5573 家上涨，涨股金额占 64.12%。周五全 A 成交 12,350 亿元，5551 只具备 20 日可比数据的股票里，2759 只收盘创 20 日低点，只有 22.09% 在 20 日均线上方。[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/sector_rotation/trade_date=2026-12-25/part-7ed6f3ef07e242d88909.parquet) 31 个行业中 26 个下跌，电子跌 3.89%，仅 20/496 家上涨。行业指数收红的家电、食品饮料、交通运输里，上涨家数也不到一半。只有银行 32/42 和非银金融 46/78 过半。全层级 156 行中缺一行收益，一级齐全，换手率均缺报。

**调样和行业构成会一起改变答案。** 按[25 日逐股数据](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)，市值前 300 与沪深 300 只重合 257 家，后 1000 与中证 1000 重合为零。用最小市值组来判断 IM，会把上涨比例从 19.80% 压成 3.31%。取[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)的成分标记，后者与 25 日名单相同。固定 25 日报价和有效交易过滤，旧名单、共同留样、新名单分别重算。下表每格为“上涨家数／有效家数，涨股金额占比”，末列单独剔除两个金融行业。

| 指数 | 旧名单 | 留样 | 新名单 | 剔除成分 | 新入成分 | 去金融后旧／留／新金额占比 |
|---|---:|---:|---:|---:|---:|---:|
| 沪深 300 | 122/300，35.68% | 109/270，35.29% | 109/300，31.33% | 13/30，45.47% | 0/30，0% | 25.79%／24.83%／21.61% |
| 中证 1000 | 196/1000，25.64% | 184/900，25.98% | 198/1000，26.36% | 12/100，22.91% | 14/100，28.97% | 25.09%／25.35%／25.83% |

完整名单下沪深 300 的金额优势从 10.05 个百分点缩至 4.97 个。去金融后旧名单还领先 0.70 个点，新名单已落后 4.22 个点。沪深 300 新入的 30 家合计贡献了 342.50 亿元成交，无一上涨，显著拉低了比例。去金融后，新名单涨股家数仍是 70/254 对 184/972，但对应金额只有 570.16/2638.37 亿元对 665.29/2575.93 亿元。更多股票抗跌与活跃股票更强，在这里给出了相反答案。这个对照只隔离成分变化，不能当成旧指数回报。

**起点也重要。** 从[18 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)到[24 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-24/part-fbeaa4e0ae6144c75a5a.parquet)，中证 1000 跌 1.07%，沪深 300 跌 1.53%。25 日一天前者落后 1.53 个百分点，才让[五日差](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/style_relative_performance/trade_date=2026-12-25/part-e4fb3e3592007e106d9e.parquet)变为 −1.06 个百分点，20 日仍领先 3.07 个百分点。把周五外推成已经持续数周的风格切换，依据不足。

**两只异动股票恰好分属两边。** [数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_stock_candidates.json)。8 片合计 5585 个不重复代码，剔除 8 只停牌，涨／跌／平 735／4788／54 与全 A 一致。按当日申万一级和正总市值五分位分别取中位数，363 家缺行业，可双重比较 5214 家。五日复合收益用 [21 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-21/part-b04149733ce6b4027766.parquet)、[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-22/part-1860b5dc9c4bc4655679.parquet)、[23 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-23/part-a25d5872c14bd86ca26f.parquet)、[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-24/part-f296029ef7f5a8928fbc.parquet)和[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)，成交额倍数以[18 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)至 24 日的前五个交易日为基期，两个历史指标各有 5568 家有效。再要求当日成交至少 1 亿元，双重可比且历史齐全者 2279 家。单日同时领先或落后两组至少 5 个百分点的各有 130 和 139 家，按成交额各取首位。

- 中证 1000 的 [002268.SZ，第 90 行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/02.csv#L90) 涨 5.16%，高于计算机和市值最高组 8.00、6.21 个百分点。五日涨 3.55%，分别领先 5.89、4.91 个点，但成交仅为前五日均值的 1.00 倍。
- 沪深 300 的 [603893.SH，第 245 行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/07.csv#L245) 跌 10.00%，落后电子和市值最高组 5.26、8.95 个点。五日跌 9.29%，相对电子只落后 0.34 个点，相对市值组落后 7.93 个点，成交为前五日均值的 1.20 倍。

两只都在最高市值五分位。将二者一同拿掉，去金融后的涨股金额占比仍是沪深 300 的 22.06% 低于中证 1000 的 24.22%。即使另将[前收待核的 9 个代码](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json)从原去金融样本剔除，仍为 21.63% 对 25.83%。单股异动不足以把资金转向某个指数的说法坐实。

## 最值得分辨的两种解释

**更可能是广泛下跌，金融权重暂时托住了大指数。** 如果资金已持续从中小盘转向大盘，去掉金融后沪深 300 的活跃股票也应领先，且申购应有多只产品接力。第一条被截面数据否定。第二条只有前一天的有限支持。最强反证来自中证 1000 自身，它在[23 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-23/part-6d4708d26001555ba754.parquet)仅 13.9% 的成分股上涨，次日就反弹到 58.8%，极低广度也可能很快反转。

**申赎能确认到周四。** [25 日分区](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-25/part-e11449a5a1e5eea1a860.parquet)的 35 只份额和净值全部重复前值，确认标记均为 0.0，状态待披露，申赎未知。[摘要](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json)对 24 日也显示可用 0 只，原因不同。[汇总程序](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/equity_research.py#L95-L103)严格要求布尔值 `True`，而[23 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-23/part-6d2c8c6874ca4e734798.parquet)与[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-24/part-51948924956957e9fdd5.parquet)原件的确认值均是浮点数 1.0。[采集程序](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/equity_collect.py#L407-L418)要求跨日确认，24 日份额和净值于 25 日 16:08:47 补取。逐只按份额差（份）乘 24 日净值（元／份），35 项均与原件估算相符。折算字段空，事件标记为空，普通与复权净值变动一致。若后续确认折算或源日修正，相关估算撤回。下表单位亿元，每组 5 只，集中度为最大一只绝对额占组内绝对额之和。

| 跟踪指数 | 24 日净申赎 | 最大贡献及代码 | 集中度 | 剔除后净额 |
|---|---:|---:|---:|---:|
| 上证 50 | −0.71 | 510050，−1.25 | 68.0% | +0.54 |
| 沪深 300 | +31.45 | 510300，+29.39 | 89.6% | +2.05 |
| 中证 A500 | −3.75 | 563360，−1.80 | 35.2% | −1.95 |
| 科创 50 | +62.89 | 588080，+75.06 | 86.0% | −12.17 |
| 中证 1000 | +11.59 | 159845，+28.18 | 62.1% | −16.59 |
| 中证 500 | −8.76 | 510500，−7.12 | 77.9% | −1.64 |
| 创业板指 | −1.21 | 159948，−1.07 | 35.9% | −0.14 |

中证 1000 净申购高度依赖单只，沪深 300 剔除最大一只仍为正，但金额很小。[24 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-24/part-cd1031951364772e5f2c.parquet)在 25 日 16:08:55 补齐，沪深北 1681、1860、357 家，共 3898 家融资余额 20,451.83 亿元，同样本较[23 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-23/part-0091b2cd4d454a43cc4c.parquet)减 13.97 亿元，买入减偿还为 −14.01 亿元。独立 EDB M0075992 行是市场两融余额 22,137.35 亿元，日减 5.38 亿元。中证 1000 连续可比的 931 家，[23 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-23/part-a25d5872c14bd86ca26f.parquet)融资余额较[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-22/part-1860b5dc9c4bc4655679.parquet)减 14.38 亿元，[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-24/part-f296029ef7f5a8928fbc.parquet)反弹只增 0.86 亿元，借钱接盘的力度有限。25 日逐股三市匹配均为零，也没有独立 EDB 行。

**期指增仓，贴水却在缩小。** [25 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)与[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)逐一核对 16 个合约，无新增、退出。下表每月依次为收盘点数、[期货收盘减现货收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_basis_spread/trade_date=2026-12-25/part-33d4c579ff0fb71ad3d6.parquet)的点数、当日持仓变化手数，最右为全月份总持仓及日变动。

| 品种 | 2701 | 2702 | 2703 | 2706 | 总持仓／变动 |
|---|---:|---:|---:|---:|---:|
| IF | 3885／−17.84／+2282 | 3860／−42.84／+956 | 3837／−65.84／+4433 | 3758.8／−144.04／+1166 | 290540／+8837 |
| IH | 2742／−9.70／−19 | 2722／−29.70／+173 | 2706.4／−45.30／+2862 | 2660／−91.70／−10 | 94503／+3006 |
| IC | 6287.8／−29.97／+2343 | 6230.2／−87.57／+659 | 6181.6／−136.17／+5099 | 6015.6／−302.17／+2202 | 275868／+10303 |
| IM | 5904.8／−25.68／+5235 | 5854.8／−75.68／+1678 | 5807.2／−123.28／+18956 | 5643／−287.48／+4713 | 509737／+30582 |

IM 四个月同增，单纯移仓解释不了总增量。IM2701 贴水从[前日 45.37 点](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_basis_spread/trade_date=2026-12-24/part-2eafcbd770039b63c814.parquet)收至 25.68 点，期货比现货抗跌。[25 日会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cffex_member_positions/trade_date=2026-12-25/part-c374cf10bc90ae0325c0.parquet)只覆盖 1、3、6 月各合约多空各前 20 席。与[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cffex_member_positions/trade_date=2026-12-24/part-a72fc7d5fdda89351c4d.parquet)按席位匹配，两天均入双榜的 IM2701 共 13 席，合计多减空的差额减少 1135 手，IM2703 共 15 席却增加 636 手。不能据此认定机构单边开空或集中回补。IM2703 成交 193140 手，比 1 月的 61221 手更多，但贴水深 97.60 点，做短期回落还要承担更多期限价差风险。

**期权保护偏贵，涨价幅度容易看错。** 比较[24 日期权链](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-24/part-555ec03de6923816fb59.parquet)与[25 日期权链](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)，统一 2027 年 1 月 15 日到期，Wind 小数 IV 乘 100，平值用最近现货的有效购沽配对均值。[25 日期限表](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet)中 HO、IO、MO 有效 IV 分别为 28/32、42/46、54/54，平值 2750、3900、5900 的 IV 分别为 10.61%、14.71%、30.19%。MO 的[前日平值](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-24/part-e0d90cd892d4c4433033.parquet)是 6100、28.59%，若固定 5900 比较，两腿均值却从 30.235% 微降至 30.19%。

按认购减认沽、实际 Delta 离 ±0.25 各不超过 0.03 比较，MO 从 6300 购／5700 沽（+0.2693／−0.2346）的 −4.19 个百分点变为 6200 购／5600 沽（+0.2549／−0.2392）的 −5.05 个点。固定后两腿，前日已是 −5.20 个点，当时 Delta 为 +0.3516／−0.1811，不能称为当时的 25 Delta。下行保护仍贵，但不能把换执行价造成的变化当成新一轮恐慌。两日上述各腿都有成交，均无有效双边盘口，不能按收盘价推断当下可成交。

## 下一次怎么验证

**下次收盘只盯去金融后的中证 1000 上涨股成交额占比。** 固定 25 日的 972 家，按同样交易过滤，周四为 76.37%，周五为 25.83%。周一若超过一半，说明活跃成分多数成交发生在上涨股票上，撤回反弹难扩散的判断。若仍不及三分之一，维持原判断。介于其间或覆盖不齐则降低确信。两条线是本期观察门槛，只用于更新研究判断。收盘后才能核实，不能拿来决定当天是否开仓，也不改动已成交单的退出规则。

**一手能承受多少试错。** 按中金所 [2026 年休市通知](https://www.citicsf.com/e-futures/content/000509/819778)（2025 年 12 月 17 日，中信期货转载）及[竞价时段](https://www.citicf.com/e-futures/csc/question/6)，12 月 28 日 09:25 起申报，09:29–09:30 撮合。只在北京时间 09:30–11:30、13:00–14:30 尝试一次。

【A1｜触发12月28日连续交易至14:30首次一手可卖价6020–6040；撤销入场前当日成交≤5890或≥6080、顺序不明、首次未成或到时】

从集合竞价成交起连续记录逐笔，撤销优先。可卖价指足一手的买一，首次符合时按该价限价卖出，未成即撤，不追单、不加仓。成交后监控可买回一手的卖一，首次到 5890 以下或 6080 以上（均含边界）就买回，最迟 12 月 29 日 14:55 退出，以实际成交计。无报价或跳空时止损不能封顶。未来路径尚未发生。

[周四收 6019、高 6077.8](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)，[周五开 6020、高 6077、低 5883.4](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)。反弹重回周五开盘附近才有足够下行空间，止损设在两日高点外，目标放在周五低点上方。6040 封顶让止损至少留 40 点，比[周五 48 根五分钟线](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-25/part-337153f51bf937f0df36.parquet)振幅的九成分位 35.02 点稍宽。14:30 截止给当日留半小时反应，次日退出把风险限于一次隔夜。价格和时限都是研究假设。

按 [IM 合约表](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf#page=1)每点 200 元，每跳 0.2 点即 40 元。[东亚期货 12 月 18 日费表](https://www.eafutures.com/sxfbz.html)开仓万分之 0.92，平今万分之 9.2，申报每笔 1 元。按 6020 开、6080 平今共约 1232 元，连滑点等往返预算 1500 元，隔夜也按同一高预算比较。实际成本超预算或条款无法核实就不参与。[同公司保证金表](https://www.eafutures.com/bzjbz)所列交易所 12%、公司最多再加 3 个百分点，6020 一手名义 120.40 万元，估计占用 14.45 万至 18.06 万元，独立于盈亏。静态表未注明生效日，下单前重核。

| 空一手，入场价 | 到 5890 净赚 | 到 6080 净亏 | 净盈亏比 | 两状态保本胜率 |
|---|---:|---:|---:|---:|
| 5904.8，收盘参考 | 1460 元 | 36540 元 | 0.04 | 96.16% |
| 6020，条件下沿 | 24500 元 | 13500 元 | 1.81 | 35.53% |
| 6040，条件上沿 | 28500 元 | 9500 元 | 3.00 | 25.00% |

若以净盈亏比至少 1.5 为主观底线，卖价减 5890 再扣 7.5 点，至少要达到 6080 减卖价再加 7.5 点的 1.5 倍。最低 6011.6，和计划区间有交集。若止损改在[周三高点](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet)附近的 6120，最低升至 6035.6，6020 入场只剩 1.14 倍。保本胜率没有经过历史校准。

从 6020 卖出，时间退出若仅回到 5985，净赚 5500 元，对 13500 元止损的保本门槛升至 71.05%。若持平损失 1500 元，若跳至[周一 21 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-21/part-1ce7968d62562ffeaf3d.parquet) 6225.8 才能平仓，净亏 42660 元。即使现货跌 20 点，只要期指贴水从 25.6 点收至零，期货还会涨 5.6 点，空头净亏 2620 元。同样在 5985、6225.8 平仓，若从 5904.8 追空，净亏分别为 17540、65700 元。

**和另外两种做法比较。** 若用一手[IF2701](https://www.bocifco.com/newsinfo.aspx?cid=4&id=42089)多头对冲一手 IM2701 空头，每组损益为 100 元乘以价差（3×IF−2×IM）的变化，再扣两腿 3000 元。假设能同时以 3907 和 6020 建仓，起点 −319，回到[23 日收盘差](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet)附近 −175 净赚 11400 元，等风险止在 −424 净亏 13500 元。两腿名义接近，但未对冲波动差，且去金融后相对强弱不稳。若对齐同一 IM 买回时点，只有 IF 比入场上涨超过 5 点才能覆盖额外 1500 元，银行单独走强可能做到这一点，但两腿同步成交没有保证，不做组合。另一种做法是空仓，盈亏为零，放弃周一直接下跌时从收盘参考到首个目标的 1460 元，也避开追空反弹的 36540 元计划损失。若周末出现足以改变交易安排的公告，先重核时钟和条款，无法确认就放弃。

A1 按逻辑、赔率、催化、价格与期限、技术五项，收盘参考为 16、2、10、4、10，合计 **42**。按 6020 条件价为 16、18、10、10、10，合计 **64**。主扣分来自融资滞后、缺少独立下跌催化，以及贴水收敛和超跌反弹风险。证据可信度中等，执行待触发。若下一次反弹没有给出这口价，就接受没有交易。

**上期跟踪。** [26 日 07:21 原稿 I1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/01fad0935089fa4e918650e3e36bbdb746f21e75/reports/2026/12/26/20261226T074340+0800_48a985377c4819bb44632196dbde3a72/china_equity.md)是 28 日 09:30 起 IM2701 先到 5985，含触价当根在内首次五分钟收回其下，下一根可卖 5970–5984.8 才试空。先触 5883.4 或 6019、确认后下一根结束或 11:30 未成即撤，当日 14:55 退出。此时尚未开市，未触发、未见撤销。方向保留，旧单降为观察，不并行执行。按本期同一费用 1500 元，旧单 5970 入、目标 5883.4、止损 6019 的净利损是 15820／11300，只有 1.40 倍。若能卖到 5984.8 则达 2.25 倍。新案用连续两日高点认错，改善最差入价，但放弃只反弹到 5985 的路径，也多承担隔夜风险。原定 28 日收盘复看[周四](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-24/part-f296029ef7f5a8928fbc.parquet)上涨、[周五](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)两日累计为负的 381 家中证 1000 成分，至少 191 家收复周三水平就削弱延续判断。到时如与行业检验相反，保留整体偏弱、放弃强化风格判断。辅助核恢复者占这组周五成交额是否过半。此为解释指标，不追加下单条件。
