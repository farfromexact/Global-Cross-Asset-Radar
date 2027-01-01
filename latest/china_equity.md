# A 股收盘 Radar｜多数股票涨回来了，小盘的领先能留到第二天吗？

交易日 2026-12-31｜北京时间信息截点 2027-01-01 08:03｜[权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_manifest.json) bc99474f127b18218ab41dcd8e90dc8240766986。日线为北京时间 15:00 收盘，收盘后更新，版本于当日 16:08:51 发布。

## 1. 市场判断

**继续空仓。** [沪深 300 和中证 1000](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-31/part-da0a3d43f1964c0c534a.parquet)都涨，[全 A 4,760/5,580 家收红](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-31/part-ab7186891ad48e7c0ae6.parquet)，但后者的领先只经得住一天的检验。未来一至五日更倾向普跌后的修复，风格中性，确信度中等。[上交所](https://www.sse.com.cn/disclosure/dealinstruc/closed/c/c_20261224_10842072.shtml)和[期货市场休市安排](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50571)显示未来 24 小时境内没有交易窗口。最接近错过的一段是沪深 300 一月期货 [IF2701 从 3981.4 直上 3990.2](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)，一手扣费约 2,040 元。提前押注要承担回到 3934.2 净亏 14,760 元的风险。1 月 4 日不追高，先看相同板块内小盘能否连续占优。若同业单日优势连续出现且复利也占优，撤回“一日修复”的解释，再用当时报价评估。

资金证据只到前一天。[ETF](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-31/part-8f8f1da7c95758804c93.parquet)、[融资](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-31/part-84eed2437f67fb39b7ce.parquet)和[会员榜覆盖](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/manifest.json)都不足以指认 31 日的买方。中证 1000 期货跨月总持仓下降，允许回补解释，也允许多头减仓和换月，不能替任何一种解释盖章。

## 2. 市场内部发生了什么

**上涨很宽，修复的深度却有限。** [指数日线](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-31/part-da0a3d43f1964c0c534a.parquet)与[广度分区](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-31/part-ab7186891ad48e7c0ae6.parquet)按收盘对前收，涨股成交占比的分母是对应有效股票成交额，日线行情于 16:06 后取得。

| 指数 | 收盘 | 1／3／5／20 日收益，% | 涨／跌／平 | 涨股成交占比 | 高于 20 日线，占有效样本 |
|---|---:|---|---|---:|---:|
| 上证50 | 2817.38 | +0.80/+2.49/+2.11/−0.53 | 32/15/3 | 64.39% | 64.00%（50） |
| 沪深300 | 3985.80 | +0.89/+2.20/+1.43/−1.83 | 218/74/8 | 68.81% | 58.00%（300） |
| 中证500 | 6444.33 | +2.11/+2.10/+0.51/−2.27 | 399/94/7 | 84.68% | 51.70%（499） |
| 中证1000 | 6007.67 | +2.18/+1.86/−0.93/−4.88 | 849/134/17 | 87.19% | 38.34%（999） |
| 全 A | 个股日中位 +1.61% | — | 4760/711/109 | 79.96% | 28.67%（5550） |

[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-30/part-513d2a2c1dcde4cf5588.parquet)只有 1,365/5,577 家上涨，日中位 −1.79%。两日都有成交和收益的 5,576 家复利中位仅 +0.13%，2,851 家累计为正（绝对收益不足十亿分之一个百分点记平）。成交从 12,576 亿增至 13,184 亿元，在 5,550 个可比样本中，31 日盘中创 20 日新低的 593 家多于新高的 377 家，按收盘价比较却是 226 家新低、497 家新高。收盘明显好于盘中，仍有七成股票未收回均线。上涨比例和日中位数是同一次扩散。

换名单重做仍是中证 1000 领涨。按[12 月 11 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)成分标记，分别套在[31 日同一批行情](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)上。下表每格为上涨家数／有效家数及上涨股成交额占比。四组 14 日名单均与 31 日相同。

| 指数 | 旧样本 | 共同留样 | 新样本 | 剔除／新入家数 |
|---|---:|---:|---:|---:|
| 上证50 | 32/50，64.14% | 29/45，64.60% | 32/50，64.39% | 5/5 |
| 沪深300 | 215/300，67.91% | 195/270，67.57% | 218/300，68.81% | 30/30 |
| 中证500 | 401/500，84.55% | 360/450，85.03% | 399/500，84.68% | 50/50 |
| 中证1000 | 855/1000，87.56% | 766/900，88.46% | 849/1000，87.19% | 100/100 |

[市值与成分交集](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_screen.json)按代码计，最大 300 只与沪深 300 重合 257 只，最小千只与中证 1000 **零重合**。最小组 862/995 上涨，涨股占成交 77.83%，但站上 20 日线的只有 8.10%（分母 988）。买中证 1000 期货无法复制微盘反弹。

更严的检验是换起点。固定 31 日行业和成分，串接 [25](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-25/part-c84f0573b083767040dd.parquet)、[28](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-28/part-d11c3559882ad8e001c9.parquet)、[29](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-29/part-fe1f17ecf566f0672718.parquet)、[30](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-30/part-9fa967dc704953d91b59.parquet)、[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)有效日收益。中证 1000 对沪深 300 的成分收益中位数，单日 1.59% 对 1.15%，两日 0.92% 对 1.80%，五日 −1.12% 对 +1.22%。限制在这两组与中证 500 共同覆盖的 25 个一级行业，逐业比较两组成分收益中位数，中证 1000 胜场依次为 19、3、2。再去掉计算机、银行、有色这三个极端板块，余 22 个，胜场 **17、2、1**，行业内差值中位数 +0.28、−0.79、−2.23 个百分点。各行业等票，小样本行业可左右结果，但直接合并这 22 个行业的 819 和 244 只，单日上涨 708 和 187 只，两日收益中位数 0.64% 和 1.78%，结论相同。要求双方各至少五家后，剩 15 个行业，胜场 11、0、0。

数据仓全量筛选，本轮核对原始行值。[逐股筛选与历史窗口](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_stock_candidates.json)和[31 日股票分区](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)截至 16:06:59，含后取市值及涨跌停字段。八片按代码核对 [1](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/01.csv)、[2](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/02.csv)、[3](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/03.csv)、[4](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/04.csv)、[5](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/05.csv)、[6](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/06.csv)、[7](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/07.csv)、[8](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/08.csv)，5,587 家无重复，剔除 7 家停牌后，成交额正且日收益有效的 5,580 家与广度相符。总市值五分位按有效股分组，边界归低组，全部可比，申万一级能配对 5,216 家。再要五日复利、相对此前五日的成交额倍数可算、当日成交至少一亿元，余 2,245 家。当日相对行业和市值组中位数均领先至少 5 个百分点的 159 家，均落后至少 5 个百分点的 52 家。

两端各取成交额最大者。[紫金矿业 601899，第 358 行](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/06.csv#L358)收 27.05 元，涨 8.90%，对有色 2.18% 和第五组 1.34% 超出 6.71、7.56 个百分点，成交 130.10 亿元，为前五日均值 4.14 倍。[002086，第 616 行](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/01.csv#L616)收 5.50 元，跌 9.98%，对农林牧渔 1.22% 和第四组 1.65% 落后 11.20、11.64 个百分点，成交只有前均值的 0.68 倍。差值用原精度计算。两者五日分别 +7.94%、−27.73%，后一只只是个股异动，未凭跌幅认定公司出了问题。

紫金的成交占全 A 近 1%，但去掉有色后，中证 1000 仍有 801/946 家上涨，沪深 300 为 199/280。单一资源股难以解释整段反弹。

## 3. 最值得分辨的两种解释

**基准判断是超跌后风险回补。更强的竞争解释是增量资金已开始把仓位转向小盘。** 后者应留下跨行业的多日领先，近月贴水收敛或扩散至远月的新增承接会增加可信度。现有证据只有第一天的扩散很明确。

[申万一级 31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/sector_rotation/trade_date=2026-12-31/part-118ebf1dc415aa4d37f1.parquet)有 30/31 行业上涨，[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/sector_rotation/trade_date=2026-12-30/part-88b70a800103d5c0bef0.parquet)为 12/31。计算机 +6.16%，326/334 家上涨，占市场成交 14.10%，有色 +4.26%，131/141 家上涨，银行 −1.64%，0/42 上涨。即使剔除这三组，前述行业内结果仍然翻转，行业权重排布无法解释两日反差。

[31 日 ETF 原件](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-31/part-8f8f1da7c95758804c93.parquet)到 16:08:21 仍是 0/35 确认。[摘要](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_screen.json)把上一交易日可用数也列为零，但 [29 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-29/part-68176f4612953d168a1a.parquet)与[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-30/part-b06bd154f0f389d2a959.parquet)同代码复算，30 日份额、净值于 31 日 16:05 补取，35 只净值均有确认标记，未见折算事件标记。按份额差（份）乘 30 日单位净值（元）逐只复得估算值，合计净申购 **62.58 亿元**。部分总净资产字段与份额乘净值不符，例如 588060 分别约 82.14 亿与 192.97 亿元，未确认总资产口径，故不用它算流量占比，亦不拿这一估计确认当日买盘。

| 12 月 30 日，每组 5 只 | 估算净额，亿元 | 绝对贡献最大者及净额 | 占组内绝对额 | 去掉后净额 |
|---|---:|---:|---:|---:|
| 上证50 | 7.17 | 510050 +6.05 | 84.03% | 1.12 |
| 沪深300 | 9.29 | 159919 +4.97 | 50.51% | 4.32 |
| 中证500 | −1.93 | 159922 −2.98 | 64.09% | 1.05 |
| 中证1000 | 15.52 | 159845 +7.24 | 41.58% | 8.28 |
| 中证A500 | 1.10 | 159338 +5.79 | 35.74% | −4.69 |
| 科创50 | 20.03 | 588060 +15.86 | 72.68% | 4.17 |
| 创业板指 | 11.40 | 159915 +9.09 | 79.74% | 2.31 |

全部产品中 588060 占绝对额 17.92%，剔掉仍为 +46.71 亿。样本显示前一日已有逆势申购，无法识别最终买家。[30 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-30/part-3936515a018d1695cf71.parquet)覆盖 3,900 家，余额 20,119.97 亿元，3,899 家同样本减少 84.83 亿，买入减偿还 −84.75 亿。独立 EDB 行两融 21,809.23 亿，含融券且范围不同。[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-31/part-84eed2437f67fb39b7ce.parquet)沪深京分别为 0/1,683、0/1,860、0/357，市场两融也待报。这两组资金不能相减，更不能倒填到 30 日收盘。

[31 日 16:07 取得的期指](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)及[基差](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_basis_spread/trade_date=2026-12-31/part-727a3c03d9531f6ba30f.parquet)按 2027 年 1、2、3、6 月排序。每格为收盘减现货点数／对前日持仓变动手数，末列为四个月之和。

| 标的 | 01 | 02 | 03 | 06 | 总持仓及变化 |
|---|---:|---:|---:|---:|---:|
| 上证50 IH | −6.38/−1443 | −20.58/+325 | −26.58/−2110 | −69.98/−43 | 104110，−3271 |
| 沪深300 IF | −4.40/−1786 | −28.60/+2332 | −45.00/−2940 | −119.80/+1516 | 310546，−878 |
| 中证500 IC | −14.33/−4785 | −70.13/+1919 | −108.53/−243 | −279.73/−898 | 285025，−4007 |
| 中证1000 IM | −12.67/−6461 | −61.67/+2064 | −98.07/−14891 | −265.87/−1430 | 512652，−20718 |

IM 二月增加只抵一月降量约 32%，三月也减，不能全归于移仓。[对前日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_basis_spread/trade_date=2026-12-30/part-35208cc3cece42ad98d6.parquet)一月 IM 贴水再深 2.48 点，IF 收窄 1.72 点。近月升势没有形成一致的期货抢跑。[可核 30 日 IM2703 多空各前 20 席](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/cffex_member_positions/trade_date=2026-12-30/part-c298898902c641fa2cbe.parquet)按对应榜分别增 13,992、14,472 手，席位可交叠，不能净成机构方向，31 日榜未核得。

[权益逐合约](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-31/part-ea2aefffeafa18a28ae1.parquet)至 16:08:47 共 1,946 行，Wind IV 有效 1,797 行。按[1 月 15 日、2 月 19 日及后续期限](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/option_expiries/trade_date=2026-12-31/part-58f35b28ba687d6635c9.parquet)取最靠近现货的有效配对，年化百分数。HO、IO、MO 一月行权价依次 2800、4000、6000，平值 10.90%、14.21%、28.14%，二月 12.38%、15.57%、28.46%。对应现货 20 日实际波动 7.74%、9.21%、27.78%。一月 IO 认购／沽 Delta +0.270/−0.253，MO +0.281/−0.285，认购减认沽 IV 为 −0.21、−3.27 个百分点，HO 沽翼最近约 −0.190，绝对值未进 0.20—0.30，留空。中证 500 没有这组三种期权里的同标的合约。

对比[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/option_expiries/trade_date=2026-12-30/part-4d4a28975e89de8967f1.parquet)，MO 滚动平值从 5900 的 29.78% 降 1.64 个百分点。[固定 6000 两腿](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-30/part-0cfff43335727bb38ac0.parquet)分别降 1.28 和 1.25 个百分点。保护需求的价格仍不对称，但波动回落并非全由换档造成。IO 固定 4000 两腿反升 0.25 和 0.31 点。未见近月可核双边盘口，不能按收盘跨式成交，也不能从 PCR 识别净空。

**上期跟踪。** [12 月 31 日 07:44 原文](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/91f4ceff9096d189434c4de493efc60953f2bb12/reports/2026/12/31/20261231T131012+0800_23541d35c7fbaedfb5fda7fe384c6804/china_equity.md)已放弃一月 IF 对 IM 和单空 IM，留下同业最大对次大市值组的收盘检验。依原规则两组各至少 10 家，22 个行业中，收益中位数领先 5 个、涨股成交占比领先 8 个、同时领先 3 个。第一项都未过半，撤回偏大盘判断，旧组合不复活。

## 4. 下一次怎么验证

**1 月 4 日收盘只复核一次跨行业的两日领先。** 固定剔除计算机、银行、有色后的 22 个共同行业、31 日沪深 300 和中证 1000 名单，限两天都有有效成交和收益的股票。逐业比较两组成分收益中位数，12 月 31 日、1 月 4 日两个单日和两个日收益复利三项均由中证 1000 严格胜出才算一个延续行业。只看累计会把第一日余势误作第二日承接。若样本齐全且延续行业至少 12 个，转向短线小盘占优。若样本齐全但至多 10 个，保留修复判断。11 个或任何一组缺少有效样本就保持中性。多数门槛是本次验证条件，只作观察，收盘后才知道，不能用该收盘补做首笔。

**最强单边反例是做多一手沪深 300 一月期货 IF2701。** [12 月 31 日 15:00 收报 3981.4，结算 3979.0，低高 3934.2/3990.2](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)。[沪深 300](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-31/part-da0a3d43f1964c0c534a.parquet)站回 20 日线 3971.92，55 日线 4018.10 减现有贴水 4.40 后向下取一跳至 4013.6，作为修复目标。用 31 日低点认错，一月六日 14:55 到时退出，约三天。按[合约说明](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/bk/kj/jyxl_3494/202302/P020230306506944640628.pdf#page=29)每点 300 元，0.2 点一跳。[费率参考](https://fee.suiqierdong.com/cffex/if/)及[平今通知](https://www.ciccwmf.cn/gsgg/84910.jhtml)对应开仓加平今约 302 元。预算费用 310、双边四跳 240、资金及余量 50，合计 600 元。以 12% 作占用情景约 14.33 万元，实收另核。

| 一手多，元 | 到 4013.6 | 到 3934.2 | 到时仍 3981.4 | 跳至 3900 | 净盈亏比／二态保本率 |
|---|---:|---:|---:|---:|---:|
| 3981.4 参考 | +9,060 | −14,760 | −600 | −25,020 | 0.61／61.96% |
| 3970 对照 | +12,480 | −11,340 | +2,820 | −21,600 | 1.10／47.61% |
| 3967.6 对照 | +13,200 | −10,620 | +3,540 | −20,880 | 1.24／44.58% |

两态门槛不等于胜率。即使持至目标也可能被基差吃掉。若现货到 4018.1 而贴水扩至 35 点，期货只值约 3983.1，按参考价仍小亏。费用升至 800，3970 对照净赚／亏变为 12,280/11,540。若按昨结向下连走一、两个 10% 的极端情景，参考价损失约 12.07 万、22.81 万元，可能无法卖出并被追保。

**价格改善与趋势保留的交集太窄。** 仅在 1 月 4 日 09:30 至 10:30 观察，不下单。用交易所同秒指数 S、IF 卖一 F，要求 S≥3971.92、−6.2≤F−S≤0、3967.6≤F≤3970。前两项分别保留均线和[30 日约 −6.12 点贴水](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_basis_spread/trade_date=2026-12-30/part-35208cc3cece42ad98d6.parquet)，下沿来自均线减 4.4 向上取整，上沿约为均线减去两点往返成本。若先失守均线、贴水深于 6.2、F 低于下沿或到 3990.2、顺序不明或到时即作废。固定贴水 4.4，仅容 S 在 3972 至 3974.4，直接涨到前高全程踏空。若便宜是因为期指先跌，立即失去比较意义。

六日首小时同刻五分钟线（期／现，[24](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_intraday_5m/trade_date=2026-12-24/part-77a1f18a0d4a4fe16bef.parquet)/[24](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/index_intraday_5m/trade_date=2026-12-24/part-c6a75ed5d838cab3292a.parquet)、[25](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_intraday_5m/trade_date=2026-12-25/part-337153f51bf937f0df36.parquet)/[25](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/index_intraday_5m/trade_date=2026-12-25/part-7c7194665e4eab4fbf37.parquet)、[28](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_intraday_5m/trade_date=2026-12-28/part-2553a4d026745cb895e1.parquet)/[28](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/index_intraday_5m/trade_date=2026-12-28/part-ba163d3323e3f25187ed.parquet)、[29](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_intraday_5m/trade_date=2026-12-29/part-f8e87fc0d3479eb83225.parquet)/[29](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/index_intraday_5m/trade_date=2026-12-29/part-b5e4426c74681ed47eee.parquet)、[30](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_intraday_5m/trade_date=2026-12-30/part-c0e4d2a634651aa76ca3.parquet)/[30](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/index_intraday_5m/trade_date=2026-12-30/part-4d5a530699efb4f2d2e1.parquet)、[31](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_intraday_5m/trade_date=2026-12-31/part-2c6f2de8bead5b46cf0c.parquet)/[31](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/index_intraday_5m/trade_date=2026-12-31/part-e33022e326d0623238c9.parquet)）中，59/72 个收盘贴水深于 6.2，每天至少一次，最小单根期货振幅 2.6 点也大于 2.4 点窗口。31 日仅 1/12 越界，近期确有改善，但五分钟收盘无法证明先后和可买价。若真出现急跌，必须按新基差和剩余时间重新估值，旧价不再适用。

**多 IF2701、空中证 1000 一月 IM2701 各一手也不稳。** 按 IF 每点 300 元、[IM 每点 200 元](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/l6qSBL4l8kHvTpes.pdf#page=1)及[IM2701 费用参照](https://fee.suiqierdong.com/cffex/im/)，组合值 D＝300×IF−200×IM，31 日 −4,580 元。若回到 [30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-30/part-8fbea87f5ca3baa2bd31.parquet) +9,480、[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet) −15,460 或[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet) −31,700，扣 1,200 元（预留两腿手续费 620、滑点 400、资金 180）依次 +12,860、−12,080、−28,320 元。静态现货下若贴水都收敛，毛损约 1,215 元。两腿名义本金相近，但上述六日剔午休、隔夜的 276 组五分钟差分，D 与 IM 变化相关约 −0.94，实质仍大量承担小盘上涨风险。

同样在 1 月 6 日 14:55 衡量，按每 1,000 元情景下行（单边至 3934.2、配对至 25 日价差）折算，单边到目标净得约 614 元，配对回 30 日约 1,065 元，空仓零。若只回到 31 日前高，3970 和 3967.6 两种等待情形也只赚 5,460 和 6,180 元，均不足以抵一次止损。配对的好结果又需要刚被撤回的大盘优势重新出现。没有独立的扩差依据，不给配对方向总分。
