# A 股收盘 Radar｜小盘反弹最广，为什么期指选不出同一个赢家

交易日 2026-12-31　·　北京时间信息截点 2027-01-01 10:06　·　[权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_manifest.json) `bc99474f127b18218ab41dcd8e90dc8240766986`　·　[股指交叉核对](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_manifest.json) `2f27ad5cac2c47671ef8c2c832ec4f542ad89234`。取两仓截点前可见修订，未使用元旦盘中价。

## 市场判断

**继续空仓。** 未来 24 小时没有境内入场窗口，最可能错过的是节后中证 500 一月期货 IC2701 高开续涨。用[12 月 31 日收盘 6430、日高 6459](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)作参照，一手重试日高扣费后赚 5,300 元，回到[前收 6291.6](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-30/part-8fbea87f5ca3baa2bd31.parquet)则亏 28,180 元。若以更低价格重试且期现同步转强，才值得改判。开高直接越过日高就放弃这段收益。

未来 1–5 个交易日，我更倾向普涨后分化，对小盘连续领涨的确信较低。**上涨最广的是中证 1000，站回中期均线的比例却仍落后。** 期指有减仓，前日小盘 ETF 也有净申购，两者都无法证明 31 日由新增资金主导。[上交所 12 月 23 日公告](https://www.sse.com.cn/disclosure/announcement/general/c/c_20261223_10841920.shtml)及[中金所 12 月 28 日通知转载](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50592)明确 1 月 1–3 日休市，4 日恢复，期指连续交易从北京时间 09:30 看起。

## 市场内部发生了什么

[指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-31/part-da0a3d43f1964c0c534a.parquet)约 16:06 取数，[全 A 广度](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-31/part-ab7186891ad48e7c0ae6.parquet)取至 16:06:29。[逐股原件](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)剔除 7 家停牌，5,580 家有效，涨 4,760、跌 711、平 109。上涨占 85.30%，收益中位数约 +1.615%，合为一条证据。上涨股成交 10,542.37 亿，占 13,183.94 亿元的 79.96%。有 20 日均线的 5,550 家仅 28.67% 在其上方。

| 现货指数 | 收盘点 | 1日 / 3日 / 5日 / 20日收益 % | 上涨家数 / 有效 | 上涨股成交额占比 | 站上20日线占比 / 有效数 |
|---|---:|---:|---:|---:|---:|
| 上证50 | 2817.38 | +0.80 / +2.49 / +2.11 / −0.53 | 32/50 | 64.39% | 64.00% / 50 |
| 沪深300 | 3985.80 | +0.89 / +2.20 / +1.43 / −1.83 | 218/300 | 68.81% | 58.00% / 300 |
| 中证500 | 6444.33 | +2.11 / +2.10 / +0.51 / −2.27 | 399/500 | 84.68% | 51.70% / 499 |
| 中证1000 | 6007.67 | +2.18 / +1.86 / −0.94 / −4.88 | 849/1000 | 87.19% | 38.34% / 999 |

多日按[同版收盘序列 cash_market](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/index_derivatives/radar_history.json)分别从 12 月 30、28、24、3 日计算。将起点逐天向前挪到 [12 月 2 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-02/part-7efcc7103a8e42f6600e.parquet)，共 21 个相互重叠的窗口，1000 对 500 只赢了最近一天，对 300 也只在 7 日和 30 日两个起点胜出。这是起点敏感性，不能当作未来胜率。

**换名单不翻转。** 按[12 月 11 日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14 日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)与 31 日行情按代码匹配，新名单与 31 日相同。下表全部使用同一天的有效回报及成交，格内为上涨数/有效数和上涨股成交额占比。总市值最小 1000 家仅 995 家有效，其中 862 家上涨，成交占比 77.83%，与中证 1000 的名单交集为零。市值最大 300 家也仅 257 家属于沪深 300。

| 指数 | 旧名单 | 共同留样 | 新名单 | 新入 | 剔除 |
|---|---:|---:|---:|---:|---:|
| 50 | 32/50 · 64.14% | 29/45 · 64.60% | 32/50 · 64.39% | 3/5 · 61.85% | 3/5 · 50.18% |
| 300 | 215/300 · 67.91% | 195/270 · 67.57% | 218/300 · 68.81% | 23/30 · 80.89% | 20/30 · 76.92% |
| 500 | 401/500 · 84.55% | 360/450 · 85.03% | 399/500 · 84.68% | 39/50 · 82.03% | 41/50 · 82.23% |
| 1000 | 855/1000 · 87.56% | 766/900 · 88.46% | 849/1000 · 87.19% | 83/100 · 79.20% | 89/100 · 80.04% |

[申万一级 31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/sector_rotation/trade_date=2026-12-31/part-118ebf1dc415aa4d37f1.parquet)有 30/31 上涨，五日仅 12/31。计算机 +6.16%、有色 +4.26%，银行 −1.64%。即使从行业有效股票中去掉计算机和有色，仍有 3975/4741 上涨，涨股成交占 75.35%。剔除这两类和银行后，1000、500、300 的上涨股成交占比分别为 85.65%、81.11%、70.91%。行业轮动解释了领涨幅度，解释不了普涨。

[数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_stock_candidates.json)。8 份明细共 5587 个唯一代码，与广度一致，行情最晚取至 16:06:59。市值齐全，缺行业 364 家，双可比 5216 家。要求五期收益和前五日成交均额完整、日成交至少一亿元，剩 2245 家。当日同时跑赢或落后行业与市值五分组中位数至少 5 个百分点的各有 159、52 家。[紫金矿业 601899](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/06.csv#L358)涨 8.90%，超两组 6.71、7.56 个百分点，成交为前五日均值 4.14 倍。[002086](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/01.csv#L616)跌 9.98%，落后 11.20、11.64 个百分点。两端都有极端行情，紫金的大市值异动尤其不支持把普涨全归入微盘行情。

## 最值得分辨的两种解释

**更可能是前期跌幅大的股票集中修复，最强对手是持续的小盘配置已经开始。** 按[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-30/part-9fa967dc704953d91b59.parquet)与[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)配对，1000 前跌 641 家中 586 家收涨、收益中位数约 +2.00%，其余 359 家中 263 家上涨、中位数 +0.81%。持续配置则能说明小盘成交覆盖和连续两天的 ETF 申购，但应当能经得起换成同月期指的检验。

[31 日期货](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)、[基差](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_basis_spread/trade_date=2026-12-31/part-727a3c03d9531f6ba30f.parquet)和[另一仓 16 个合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/index_derivatives/latest.json)的重合收、结、量、仓一致，按现货与期货同收盘比较，基差为期货减现货，手数是单边统计口径。

| 2027年1月 | 收 / 结 | 成交 / 持仓（手） | 基差点 / 日变点 | 1、2、3、6月逐月仓变 | 四个月份合计仓变 |
|---|---:|---:|---:|---:|---:|
| IH2701 | 2811 / 2810.4 | 14613 / 23758 | −6.38 / −3.20 | −1443 / +325 / −2110 / −43 | −3271 |
| IF2701 | 3981.4 / 3979 | 32234 / 63575 | −4.40 / +1.72 | −1786 / +2332 / −2940 / +1516 | −878 |
| IC2701 | 6430 / 6436.8 | 39781 / 60779 | −14.33 / +5.45 | −4785 / +1919 / −243 / −898 | −4007 |
| IM2701 | 5995 / 6004.6 | 71382 / 115439 | −12.67 / −2.48 | −6461 / +2064 / −14891 / −1430 | −20718 |

1000 现货领先 500 约 0.0755 个百分点，IM2701 昨收至今收 +2.1434%，反倒落后 IC2701 的 +2.1998%。每腿百万元等名义的理论多千空五，从现货毛赚 755 变成期货毛亏 564 元。实做一手对一手敞口不同，价差从 −422.4 到 −435 点，按每点 200 元毛亏 2520 元。IC 四个月份合计成交增 13,586 手，IM 减 21,610 手。IM 其他月份未接住减仓，但[五日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)总仓仍增 33,497 手。[30 日会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/cffex_member_positions/trade_date=2026-12-30/part-c298898902c641fa2cbe.parquet)只含 13 合约各两份前 20，IM2701 多、空榜增 6905、5290 手。[31 日未有可比席位行](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/manifest.json)，不能据此确认是谁回补。

**把可核实的资金日期向前退一天。** [31 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-31/part-8f8f1da7c95758804c93.parquet)35 只确认 0 只。[摘要](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_screen.json)前期可用数也为零，和原件有冲突。逐只使用[29 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-29/part-68176f4612953d168a1a.parquet)、[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-30/part-b06bd154f0f389d2a959.parquet)份额之差乘 30 日单位净值，35 只均可还原，30 日输入 31 日 16:05 补核。未见折算事件标志，折算比例为空。下列是源日估算，绝对额占比以各组绝对申赎和作分母，每组 5 只。

| 跟踪 | 12/30净额，亿元 | 绝对贡献最大单只及净额 | 绝对额占比 | 剔除后亿元 |
|---|---:|---:|---:|---:|
| 50 | +7.17 | 510050 +6.05 | 84.0% | +1.12 |
| 300 | +9.29 | 159919 +4.97 | 50.5% | +4.32 |
| 500 | −1.93 | 159922 −2.98 | 64.1% | +1.05 |
| 1000 | +15.52 | 159845 +7.24 | 41.6% | +8.28 |
| A500 | +1.10 | 159338 +5.79 | 35.7% | −4.69 |
| 科创50 | +20.03 | 588060 +15.86 | 72.7% | +4.17 |
| 创业板 | +11.40 | 159915 +9.09 | 79.7% | +2.31 |

千指组[29 日对 28 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-28/part-c7b5763727cbede9f90d.parquet)也净申购 16.21 亿，剔最大仍有 8.09 亿，是风格转向最有力的反证。500 的赎回剔最大就变号。[30 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-30/part-3936515a018d1695cf71.parquet)3900 家余额 20119.97 亿，3899 家共同样本减 84.83 亿，买入减偿还为 −84.75 亿。独立 EDB 两融余额 21809.23 亿，较[前日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-29/part-a9385bcf9360f99365b2.parquet)减 79.06 亿。[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-31/part-84eed2437f67fb39b7ce.parquet)逐股 0/3900，独立总额也无值。尚不能把 30 日的 ETF 承接外推给 31 日的主动账户。

[Wind 期权](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/option_expiries/trade_date=2026-12-31/part-58f35b28ba687d6635c9.parquet)1946 张样本有 1797 个有效 IV，[18 个有效盘口](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-31/part-ea2aefffeafa18a28ae1.parquet)全属 ETF，三组股指期权均缺。1 月 15 日到期 HO、IO、MO 按最近现货执行价的配对均值为 10.90%、14.21%、28.14%。MO 固定 6000 从[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-30/part-0cfff43335727bb38ac0.parquet)29.405% 降至[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-31/part-ea2aefffeafa18a28ae1.parquet)28.14%，滚动平值则从 5900 的 29.78% 降至 28.14%。6200 购和 5800 沽实际 Δ 为 +0.2814、−0.2848，购减沽 −3.27 个百分点。保险费回落，左尾仍贵。IC 没有上述同标的期权，510500 的 1 月 27 日期权另有到期与跟踪误差。

## 下一次怎么验证

**1 月 4 日收盘只看一个主问题，1000 对 500 的优势能否同时留在现货和同月期货里。** 固定 12 月 30 日收盘起点，分别计算两指数和 IM2701、IC2701 至 4 日的累计收益差。两差均正且 4 日当天两差也均正才上调小盘延续判断，只有累计双正只提升工具偏好，均负则偏向 500，异号仍视作修复。零是相对收益转正的自然边界。这个收盘观察只改变工具偏好，最早下一交易日重估，不用收盘信号倒买当天。

**提前参与的代价。** 统一按一手、1 月 6 日 14:50 退出，取[IC](https://fee.suiqierdong.com/cffex/ic/)和[IM](https://fee.suiqierdong.com/cffex/im/)12 月 31 日第三方参数，每点 200 元，开加平今约 325、303 元，隔夜约 59、55 元，含资金和费用缓冲统一预算 420 元、两跳 80 元，共 500 元，均以 31 日日高为好情景、30 日收盘为反弹失效点。这是持有期内路径测试，触及失效先退出。

| 多一手 | 参考价 | 重试日高 / 退回前收，净元 | 等到30日日高且逻辑尚存时的对照 | 同样两端净元 |
|---|---:|---:|---:|---:|
| IC2701 | 6430 | +5300 / −28180 | 6358.8 | +19540 / −13940 |
| IM2701 | 5995 | +6300 / −25660 | 5954 | +14500 / −17460 |

固定 31 日基差，IC 回 6459 要现货 6473.33。若只重试[31 日日高 6463.4177](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-31/part-da0a3d43f1964c0c534a.parquet)，理论净赚约 3317 元，未取整。现价净赚/净亏各 0.188、0.246，旧高入场各 1.402、0.830。现价两状态保本胜率约 84.2%、80.3%，等到旧高约 41.6%、54.6%，均无胜率估计。按同额计划风险，现价 IM 稍优，回到旧高 IC 更好。平价退出都亏 500，净保本要涨 2.5 点，按 0.2 点刻度需至少 2.6 点。IC 收盘名义 128.6 万，按 12% 占用 15.432 万，若跳至 6200 亏 46,500 元。以结算 6436.8 连续下移 10%、19% 压力约亏 12.79、24.37 万，非实际板价或损失上限。

若 4 日开盘直接上涨，没拿到的是开盘第一段。回踩源自正常换手且 500 现货未跌破[12 月 30 日收盘 6311.3856](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-30/part-77ca1abda4142ad774cb.parquet)、IC 贴水不深于 31 日的 14.33 点（IC 6358.8 时现货须在 6311.3856 至 6373.13 之间），才有重新估价理由。若因整体折价或失守前收才回落，放弃低价情景。盘中缺少能把两种原因分开的独立优势，以上仅作比较，不留挂单、不开替代仓、不加仓。

**上期跟踪**　以下都是原观察，1 月 4 日开市前均未触发，有委托条件者首触未成即撤，所有项目缺同步或越时即撤，不推定有仓位。

- [07:30 的 I3](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T080542+0800_dd8357d81181abc9aa0121640768c948/china_equity.md) 原看 IM2703，4 日 09:35–10:30 首次卖一 5860–5865，同时中证 1000 至少 5950、基差不低于 −110。开盘起先见期指 ≤5832 或 ≥5977、现指 <5950 即撤。按[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-30/part-9fa967dc704953d91b59.parquet)和[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)固定 641 家前日下跌股，仅 298 家两日累计严格转正，占前日金额 41.15%。维持降级，4 日收盘仍按原三日转正金额过半检验。
- [08:03 的 I1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T084301+0800_fbb2db962a1ca2fd84390e4b4b1640a3/global.md#L103)按[原观察](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T084301+0800_fbb2db962a1ca2fd84390e4b4b1640a3/china_equity.md)只跟踪 IF2701，4 日 09:30–10:30 卖一 3967.6–3970，300 至少 3971.92、基差 −6.2 至 0。先失均线、基差深于 −6.2、卖一低于区间或达 3990.2 终止。原 22 个共同行业剔除三行业后的检验沿用原样本定义，31 日、4 日和两日复合中位数均由千指领先的行业至少 12 个才上调，10 个及以下仍看修复，11 个或缺组中性。
- [08:37 的 A1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T091005+0800_7f77b7959a209d8fb5dbb9c39c47c0c4/china_equity.md) 同为 IF2701，4 日 09:35–10:30 首次卖一 3965–3967.4、同时 300 至少 3971.92、卖一减指数至少 −8。先见 ≤3944.4 或 ≥3995.2 即撤。保留为大盘对照，原 4 日收盘看千指站上 20 日线占比过半且超过 300，低于 38.34% 下调，其余混合。三个收盘检验都没有提前发生。
