# A 股收盘 Radar｜半天的增仓，能推翻一天的减仓吗？

交易日 2026-12-31　北京时间信息截点 2027-01-01 19:30  
[权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_manifest.json) `bc99474f127b18218ab41dcd8e90dc8240766986`，12 月 31 日 16:08 发布。[股指核对仓](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_manifest.json) `2f27ad5cac2c47671ef8c2c832ec4f542ad89234`，1 月 1 日 07:01 发布。采用上述版本可见修订值。

## 1. 市场判断

**继续空仓。** 最容易错过的是中证 1000 在节后继续跑赢。12 月 31 日普涨，午后股指期货确有增仓，但反弹尚未把多数前日输家带回起点。未来一至五个交易日更偏向超跌修复，确信中等。若 1 月 4 日收盘，12 月 30 日下跌的 641 家中证 1000 成分股能按金额和家数同时收复失地，再考虑提高小盘权重。

[上交所 12 月 23 日公告](https://www.sse.com.cn/disclosure/announcement/general/c/c_20261223_10841920.shtml)和[中金所 12 月 28 日通知转发](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50592)均明确 1 月 1–3 日休市，未来 24 小时没有本地入场窗口。4 日 09:30 才恢复连续交易。若按[IM2703 收盘 5909.6](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)假设试多一手，重试当日高 5945 只得 35.4 点，退回前收 5781.8 则丢 127.8 点。按[200 元/点](https://www.bocifco.com.cn/info.aspx?cid=3&id=124)、往返费滑与资金 600 元，净 +6,480／−26,160 元，保本率 80.15%。高开直接放弃这段。涨到前高是短线参照，维持止损和费用，目标须到 6043.4 才能令两端净额相等。若持至 1 月 8 日 14:55 仍在入价，净亏 600 元。

## 2. 市场内部发生了什么

**多数股票反弹，但千指前日下跌组中，两日翻正股票仅占该组[30 日成交额](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-30/part-9fa967dc704953d91b59.parquet)的 41.15%。** [同日指数](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-31/part-da0a3d43f1964c0c534a.parquet)和[广度分区](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-31/part-ab7186891ad48e7c0ae6.parquet)取 15:00 收盘，相关快照 16:06 取得。上涨额指上涨股票成交额占有效成交额，20 日均线有效家数，50 和 300 为全体，500 为 499，千指为 999，最小市值千家为 988。

| 样本 | 收盘点位 | 日／3日／5日／20日收益，% | 上涨数／有效数 | 上涨额占比 | 20日线上占比 |
|---|---:|---|---:|---:|---:|
| 上证50 | 2817.38 | +0.80／+2.49／+2.11／−0.53 | 32/50 | 64.39% | 64.00% |
| 沪深300 | 3985.80 | +0.89／+2.20／+1.43／−1.83 | 218/300 | 68.81% | 58.00% |
| 中证500 | 6444.33 | +2.11／+2.10／+0.51／−2.27 | 399/500 | 84.68% | 51.70% |
| 中证1000 | 6007.67 | +2.18／+1.86／−0.935／−4.88 | 849/1000 | 87.19% | 38.34% |
| 全A | — | 日中位 +1.615 | 4760/5580 | 79.96% | 28.67% |

[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-30/part-513d2a2c1dcde4cf5588.parquet)全 A 仅 1365/5577 上涨，20 日线上 20.47%。31 日成交 13,183.94 亿元，增加 4.83%，涨停／跌停 81／30，20 日新高／新低仍为 377／593，均线与极值有效 5550 家。千指单日领先 300 达 1.289 个百分点，五日反落后 2.368 点。分母改变也重要，最小市值千家与中证 1000 代码交集为零，862/995 上涨但只有 8.10% 在 20 日线上。最大 300 家和沪深 300 仅重合 257 家。

[12 月 11 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)与[14 日成分](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)分别固定在[31 日同一逐股行情](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)，以下按旧名单、共同留样、新名单给出上涨数与上涨额占比。31 日名单与 14 日一致。50 每向更换 5 家、300 换 30、500 换 50、1000 换 100。重算后排序未变。

| 指数 | 旧 | 留样 | 新 |
|---|---|---|---|
| 50 | 32/50 · 64.14% | 29/45 · 64.60% | 32/50 · 64.39% |
| 300 | 215/300 · 67.91% | 195/270 · 67.57% | 218/300 · 68.81% |
| 500 | 401/500 · 84.55% | 360/450 · 85.03% | 399/500 · 84.68% |
| 1000 | 855/1000 · 87.56% | 766/900 · 88.46% | 849/1000 · 87.19% |

[申万一级 31 行](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/sector_rotation/trade_date=2026-12-31/part-118ebf1dc415aa4d37f1.parquet)中 30 涨，五日仅 12 涨。[前日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/sector_rotation/trade_date=2026-12-30/part-88b70a800103d5c0bef0.parquet)只有 12 涨。计算机 +6.16%（326/334）、有色 +4.26%（131/141）、银行 −1.64%（0/42）。同时去掉这三个行业，保留未分类股票（500 中有 1 家），千指、500、300 仍分别 744/874、354/450、187/244 上涨，上涨额占比 85.65%、81.16%、70.91%。所以当天的扩散确实存在。

反过来固定[30 日下跌股](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-30/part-9fa967dc704953d91b59.parquet)，连乘两天有效收益，绝对值小于千万分之一视为持平，以 30 日成交额固定加权。千指 **298/641** 严格翻正，占损失组金额 **41.15%**。500 为 147/237、50.27%，300 为 53/93、38.42%。抄底反弹的赢家和修复最完整的赢家不同。若要跟踪修复，先看 500。千指现货日涨多 0.0755 个百分点，而一月 IM 按[同合约前收](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-30/part-8fbea87f5ca3baa2bd31.parquet)反少涨 0.0564 个百分点。另一个问题是扩散失败时能否做空小盘相对大盘，选 300 作对照，因其站上均线占比比 500 高，且与千指风格更远，见第 4 节。

**逐股异常。** 数据仓全量筛选，本轮核对原始行值。[筛选与分片](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_stock_candidates.json)按 16:06:59 前取得的行情，8 份 CSV 共 5587 行，剔停牌 7 家，涨跌平 4760／711／109 与广度相符。行业缺 364，市值有效 5580。12 月 25–31 日五个交易日收益有效 5569，量比以此前五日均额为分母。可比行业、市值五分位及历史完整且当日成交至少一亿元共 2245 家，当日同时偏离两组中位数至少 5 个百分点，正 159、负 52。各取成交最大者。

- [紫金矿业 601899，第 358 行](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/06.csv#L358)收 27.05 元，+8.90%，超行业／规模 6.71／7.56 点，五日超 7.76／7.48 点。成交是前五日均值的 4.14 倍。资源板块有强个股，但剔除有色后广度仍在。
- [002086，第 616 行](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/01.csv#L616)收 5.50 元，−9.98%，两组相差 −11.20／−11.64 点，五日 −24.62／−26.42 点，量比 0.68。只标记个股尾部，不从单日异常推导全行业或公司盈利。两线索均不据此开个股仓。

## 3. 最值得分辨的两种解释

**空头回补可以解释上午，解释不了整个下午。** [两仓交叉核对](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/index_derivatives/latest.json)的 16 个期指合约与[权益日线](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)收盘、结算、成交、持仓一致。[三月基差](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_basis_spread/trade_date=2026-12-31/part-727a3c03d9531f6ba30f.parquet)均为期货收盘减现指。按 1、2、3、6 月排列，持仓变化单位手。

| 品种 | 三月收／结 | 基差点 | 各月持仓日变 | 合计 |
|---|---|---:|---|---:|
| IH | 2790.8／2792.6 | −26.58 | −1443／+325／−2110／−43 | −3271 |
| IF | 3940.8／3944.2 | −45.00 | −1786／+2332／−2940／+1516 | −878 |
| IC | 6335.8／6347.8 | −108.53 | −4785／+1919／−243／−898 | −4007 |
| IM | 5909.6／5920.8 | −98.07 | −6461／+2064／−14891／−1430 | −20718 |

[30 分钟记录](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_intraday_30m/trade_date=2026-12-31/part-e8882337a1c9ce977165.parquet)显示 IM2703 在 10:00–11:00 涨 94.8 点、减 9360 手，13:30–15:00 却涨 72.8 点、增 12225 手，最后半小时回吐 14.8 点又增 5031 手。四个月合计 11:30 为 487882 手，15:00 达 512652，午后净增 24770。全天二月增仓只抵消其余三月合计减仓 22782 手的 9.06%。单靠移仓解释不了午后净增，但也可能是新增套保和新多同时进场。三月贴水由[前日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-30/part-8fbea87f5ca3baa2bd31.parquet) 97.59 点扩到 98.07 点，折现货比例却由 1.660% 缩至 1.632%。[前日会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/cffex_member_positions/trade_date=2026-12-30/part-c298898902c641fa2cbe.parquet)覆盖 13 约，多空前 20 各自求和，IM2703 多增 13992、空增 14472。31 日无同日榜，不能据总仓认定机构回补或净空。

**新增买盘的最强证据仍有一天时差。** [摘要](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_screen.json)的前日可用数为零，但[30 日原件](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-30/part-b06bd154f0f389d2a959.parquet)在 31 日 16:05 补齐 35 只确认净值，与[29 日份额](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-29/part-68176f4612953d168a1a.parquet)逐只相减乘当日净值，净申购估算 62.58 亿元。无折算事件标记，折算率栏空，未另作调整。[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-31/part-8f8f1da7c95758804c93.parquet)份额与净值沿用、确认 0/35，不作零流量。以下每指数五只，最大项按绝对额排序，集中度分母为绝对额之和。

| 30日跟踪样本 | 净额，亿元 | 最大贡献及占比 | 去掉后净额 |
|---|---:|---|---:|
| 上证50 | +7.17 | 510050 · 84.0% | +1.12 |
| 沪深300 | +9.29 | 159919 · 50.5% | +4.32 |
| 中证500 | −1.93 | 159922 · 64.1% | +1.05 |
| 中证1000 | +15.52 | 159845 · 41.6% | +8.28 |
| 中证A500 | +1.10 | 159338 · 35.7% | −4.69 |
| 科创50 | +20.03 | 588060 · 72.7% | +4.17 |
| 创业板 | +11.40 | 159915 · 79.7% | +2.31 |

[融资 30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-30/part-3936515a018d1695cf71.parquet)3900 家余额 20,119.97 亿元，[与 29 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-29/part-a9385bcf9360f99365b2.parquet)共同 3899 家减少 84.83 亿，买入减偿还 −84.75 亿。独立 EDB 两融为 21,809.23 亿。[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-31/part-84eed2437f67fb39b7ce.parquet)沪深北 1683／1860／357 家均未匹配，也无独立 EDB 行。这些数据支持前日 ETF 逆向承接与去杠杆并存，无法确认次日资金延续。

[Wind 1 月 15 日期权](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/option_expiries/trade_date=2026-12-31/part-58f35b28ba687d6635c9.parquet)以现货最近有效配对为准。HO 2800、IO 4000、MO 6000 平值 10.90%、14.21%、28.14%。IO 25Δ 两翼 +0.270／−0.253，购减沽 −0.21 点；MO +0.281／−0.285，−3.27 点。HO 沽 −0.190 越界。[MO 同执行价](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-31/part-ea2aefffeafa18a28ae1.parquet)购沽均值由[前日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-30/part-0cfff43335727bb38ac0.parquet) 29.405% 降至 28.14%，千指 20 日实现 27.78%。对冲溢价仍偏下行，不能用隐波回落断定方向。IC 无对应的上述期权。

## 4. 下一次怎么验证

**4 日收盘主看千指前跌组的修复。** 固定 30 日下跌的 641 家和当天成交额，连乘 30 日、31 日和 4 日收益，累计严格转正的金额占比和家数均过半才把判断上调到延续。半数是本次多数门槛。两者都不过半维持修复，混合或缺行情不升级。这是观察指标，不触发委托，收盘后才知道的结果不能倒用收盘价。

一月沪深 300 期货 IF2701 多一手、中证 1000 期货 IM2701 空一手，仅作比较。按[中银国际期货 12 月 31 日结算表](https://www.bocifco.com.cn/info.aspx?cid=3&id=124)各 300、200 元/点，均 0.2 点一跳，[1 月 15 日到期](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)。定义 D＝IM−1.5×IF，入场看 IM 买一减 1.5 倍 IF 卖一，退出看相反盘口。两腿名义 119.44 万和 119.90 万元接近，千指 20 日实现波动约为 300 的三倍，不能称风险中性。

[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)、[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)、[29 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-29/part-53e7ae4a8c07e82437db.parquet)、[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-30/part-8fbea87f5ca3baa2bd31.parquet)、[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)收差依次 158.5、77.3、67、−47.4、22.9 点。目标回 30 日，止损用 24 日高差作主观边界。双腿往返预算 1,400 元，含手续费及平今预留 800、各次两跳共 400、资金 200。现差下一组到目标净赚 12,660，止损亏 28,520，0.44 倍，二状态保本率 69.26%。等 67 才有 +21,480／−19,700，1.09 倍、47.84%。IF 3981.2 配 IM 6038.8 可得 67。若只回 22.9，现价亏 1,400、条件价赚 7,420。1 月 8 日 14:55 前退出，不展期。以 31 日结算、两腿各 14% 不抵扣估占用 335,247 元，同日反向各 10% 的一轮／两轮极端压力，现价约亏 24.35／48.30 万，条件价 23.47／47.42 万。按相同幅度复合、不取整，跳空及追加保证金可早于平仓。

仅当 4 日收盘千指站上 20 日线的比例仍不足半数、300 过半，才在 5 日 09:30–10:30 记录首个同步可卖差 67–77.3。4 日起先触 −47.4 或 158.5、广度不符、缺同步或到时撤。直接回落会错过收敛，若突破来自小盘扩散，旧均值已失效。收盘结果最早次日使用。两腿同向上涨也可能因 IM 涨得更多而赔钱，放弃首笔。

**上期跟踪**　[1 日 10:06 收盘研究](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/efe6a5f1d0d79e42ae845814fb309d223b9720df/reports/2027/01/01/20270101T104214+0800_aea2937fd04694943c2a3a5814daae1d/china_equity.md)以 30 日为基点，4 日收盘只查千对五百单日、累计的现指与一月期指四项差。四项同正才上调延续，只有累计双正只提高工具偏好，均负偏五百，混合保留修复。现货和期指仍分歧。以下原观察未到窗口，均未触发，缺同秒、首触未成或到时即止，不推定持仓、不延期。

- [07:30 原 I3](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/efe6a5f1d0d79e42ae845814fb309d223b9720df/reports/2027/01/01/20270101T080542+0800_dd8357d81181abc9aa0121640768c948/china_equity.md)，4 日 09:35–10:30 看 IM2703 首次卖一 5860–5865、现指至少 5950、基差至少 −110。开盘先见期货≤5832 或≥5977、现货跌破 5950 即撤。原 641 家三日翻正金额过半仍待收盘，维持降级。
- [08:03 原 I1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/efe6a5f1d0d79e42ae845814fb309d223b9720df/reports/2027/01/01/20270101T084301+0800_fbb2db962a1ca2fd84390e4b4b1640a3/china_equity.md)，4 日 09:30–10:30 看 IF2701 卖一 3967.6–3970、300 至少 3971.92、基差 −6.2 至 0。先失均线、基差更深、卖一低于区间或到 3990.2 即撤。剔计算机、银行、有色后的原 22 个共同行业，31 日、4 日及两日累计的成分中位数均由千指领先才记一次，至少 12 个上调，≤10 仍看修复，其余中性。
- [08:37 原 A1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/efe6a5f1d0d79e42ae845814fb309d223b9720df/reports/2027/01/01/20270101T091005+0800_7f77b7959a209d8fb5dbb9c39c47c0c4/china_equity.md)，4 日 09:35–10:30 看 IF2701 首次卖一 3965–3967.4、300 至少 3971.92、基差至少 −8，先见期货≤3944.4 或≥3995.2 撤。千指站上 20 日线占比过半且高于 300 才上调，低于 38.34% 下调。现阶段两个 IF 条件只留比较。
