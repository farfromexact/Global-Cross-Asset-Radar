# 全球跨资产 Radar｜实际利率回落，风险买盘接住了吗？

北京时间信息截点为 2026-12-13 00:26。采用 [Equity 固定版本](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/chat/radar_screen.json) `f75d578d313f60b9cbe690aadd82fd199fc42e05` 与 [Commodities 固定版本](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/radar_screen.json) `a4914369983c7700cd5045065bd28ee6ffd5ea1e`。国内为 12 月 11 日日盘和随后截至 12 日 02:30 的夜盘，海外按当地日期。公开原件于北京时间 12 月 13 日 00:28–00:44 检索，仅纳入截点前已公布内容。

## 1. 结论

**继续空仓。** 未来一至五个交易日，我更倾向于跌后的局部修复，信心中等。是否考虑做多，取决于成交活跃的股票能否从日内反弹变成收盘上涨。中证 1000 中，按[前一日市值和成交额](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet)分层后选出的高成交组只有 [133/500 只跑赢昨收](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-11/part-4019cb2d7dd95e9414ac.parquet)，同时[美债实际利率下降](https://www.federalreserve.gov/releases/h15/)也没阻止[高收益债利差扩大](https://fred.stlouisfed.org/data/BAMLH0A0HYM2)。辅助观察信用和期现基差。若 14 日收盘三组广度都过半，15 日国内数据发布后再检验中证 1000 股指期货 IM2701 的买价。任何一组不达标、行情断档或价格跳过窗口，本次放弃。

## 2. 全球仪表盘

**债券一周的涨幅主要来自实际利率，周五最后一段来自通胀补偿。** 美债单位为年率%，变化为基点。周五财政部动态表未能直接显示当日行值，采用 [12 月 11 日名义](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202612)与[实际](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_real_yield_curve&field_tdr_date_value_month=202612)的[日表转录](https://www.treasuryratewatch.com/daily/)，用[联储 H.15 至 10 日](https://www.federalreserve.gov/releases/h15/)、[圣路易斯联储 11 日利差](https://fred.stlouisfed.org/series/T10Y2Y)及[通胀补偿](https://fred.stlouisfed.org/series/T10YIE)复核。约美东 15:30 指示报价拟合，变化对 10 日及 4 日。

| 美国曲线 | 12 月 11 日 | 日变 | 周变 | 含义 |
|---|---:|---:|---:|---|
| 2 年 / 5 年 | 4.74 / 4.73 | −4 / −5 | −5 / −12 | 中段回落更快 |
| 10 年 / 30 年 | 4.88 / 5.26 | −5 / −4 | −13 / −11 | 长端仍要额外补偿 |
| 5 / 10 / 30 年实际 | 2.64 / 2.79 / 3.17 | 0 / −1 / −1 | −9 / −11 / −9 | 黄金的周度机会成本下降 |
| 5 / 10 年名义减实际 | 2.09 / 2.09 | −5 / −4 | −3 / −2 | 同时含通胀风险及流动性溢价 |
| 10 减 2 / 30 减 2 | 14 / 52 bp | −1 / 0 | −8 / −6 | 长短利差收窄 |

[12 月 9 日美联储](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)加息 25 bp 至 4%–4.25%，[经济预测](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)把 2027 年末适宜政策利率中位数从 4.1% 上修到 4.6%，核心 PCE 从 2.5% 上修至 2.7%。2 年比 10 日有效联邦基金利率 4.14% 高 60 bp。不能把它直接换算成加息次数，[联储零息模型](https://fred.stlouisfed.org/series/THREEFYTP10)最新可核的 4 日十年期限溢价仍有约 90 bp，日期和债券口径都不允许从周五平价收益率直接扣除。[12 月 10 日劳工统计局](https://www.bls.gov/news.release/archives/cpi_12102026.htm)公布的 11 月 CPI 环比 −0.1%，能源 −4.6%，核心 +0.2%，发生在决议之后。

[财政部 11 月 2 日融资估计](https://home.treasury.gov/news/press-releases/sb0675)四季度净市场化私人融资 6,180 亿美元，下一季度 8,000 亿，期末现金目标也升 1,500 亿。不能将差额全当作久期供给。12 月 [7 日三年](https://fiscaldata.treasury.gov/static-data/published-reports/auctions-query/results/R_20261207_3.pdf)、[8 日十年](https://fiscaldata.treasury.gov/static-data/published-reports/auctions-query/results/R_20261208_2.pdf)、[10 日三十年](https://fiscaldata.treasury.gov/static-data/published-reports/auctions-query/results/R_20261210_3.pdf)拍卖分别 580、390、220 亿美元，中标 4.819%、4.977%、5.300%，投标倍数 2.74、2.64、2.57。15 日合计 1,190 亿毛结算，缺拍前同券利率，不用倍数横比判定需求。

| 风险与外汇 | 11 日参考 | 日 / 周变化 | 读法 |
|---|---:|---:|---|
| [美元指数 DXY](https://www.investing.com/indices/usdollar-historical-data) / [欧元兑美元](https://www.investing.com/currencies/eur-usd-historical-data) | 105.51 / 1.0784 | −0.15% / +0.58% 及 +0.20% / −0.40% | 美元周强日弱 |
| [美元兑日元](https://www.investing.com/currencies/usd-jpy-historical-data) / [离岸人民币](https://www.investing.com/currencies/usd-cnh-historical-data) | 161.39 / 6.6850 | −0.14% / +0.43% 及 +0.03% / +0.29% | 人民币折算稍抵美元商品跌幅 |
| [标普 500](https://fred.stlouisfed.org/data/SP500) / [纳斯达克综合](https://fred.stlouisfed.org/data/NASDAQCOM) | 7,066.17 / 23,587.96 | +0.28% / −3.16% 及 +1.09% / −2.48% | 16:00 美东收盘，科技反弹更快 |
| [Cboe VIX](https://www.cboe.com/tradable-products/vix) / [MOVE 二手日表](https://www.investing.com/indices/ice-bofaml-move-historical-data) | 23.25 / 87.59 | −2.98 / +1.58 点及 +1.50 / −2.84 点 | 股债波动不同步 |
| ICE [高收益](https://fred.stlouisfed.org/data/BAMLH0A0HYM2) / [投资级](https://fred.stlouisfed.org/data/BAMLC0A0CM)期权调整利差 | 376 / 97 bp，至 **10 日** | +11 / +28 bp 及 +2 / +4 bp，对 9 日和 3 日 | 低评级承压较多，尚缺周五信用收盘 |

外汇采用英为财情同站日表显示值复算，无统一官方收盘。欧央行[11 日参考汇率](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261211.pdf)欧元兑美元 1.0820 属更早取样。美国利率中点比[欧央行存款利率](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261029~9a493adf17.en.html)和[日银隔夜目标](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261030a.pdf)高 162.5、287.5 bp，按 7/365 折算仅 3.12、5.51 bp，汇率一周波幅足以淹没这部分静态利差。实际套息还要看远期点。

[权益仓跨市场原表](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/cross_asset/trade_date=2026-12-11/part-3a021ccb52f8515a5a5d.parquet)12 日 10:37 补到标普 7,066.17、美债 4.74% 和 4.88%，但 VIX 连续两日填 26.23。11 日用交易所 23.25，[26.23 归 10 日](https://fred.stlouisfed.org/series/VIXCLS)。同表 DXY 105.4948、离岸 6.6859 与上表截时不同。美国周五收盘只能用于下个 A 股窗口。[NYSE 当周市场回顾](https://e.nyse.com/mac-desk-weekly-recap)显示标普各板块周跌，周五又有 Russell 调样，成交放大不能直接归因于杠杆回补。

**油价回落，近月仍有供应溢价。** [CME 12 月 11 日第 239 期初报能源表](https://www.cmegroup.com/daily_bulletin/current/Section61_Energy_Futures_Products.pdf)显示，WTI 原油 CL2701 结算 77.20 美元/桶，日跌 5.75%，较[4 日同月 83.15](https://www.dtnpf.com/agriculture/web/AG/news/world-policy/article/2026/12/04/oil-snaps-4-week-decline-supply-stay)周跌 7.16%，2 月和 6 月各 76.55、73.65。纽约布伦特合约 BZ2702 报 84.77，日跌 6.00%，2 月减 6 月从 6.10 缩至 5.41，2 月减同月 WTI 从 8.91 缩至 8.22。按[同月 3∶2∶1 毛裂解](https://www.cmegroup.com/articles/2024/trading-crack-spreads.html)，14 × (2 × 2.3574 + 3.2083) − 76.55 = 34.37 美元/桶，仅回落 0.53。汽柴油跌幅对炼厂利润的冲击小于单看油价所暗示的程度。

[美国能源信息署 12 月 9 日周表](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm)截至 4 日商业原油增 236.1 万桶，战略储备减 338.6 万桶，两者合并降 102.5 万桶。炼厂开工 97.7%，汽油、馏分油增 441.5、589.4 万桶。[12 月 8 日展望](https://www.eia.gov/outlooks/steo/report/global_oil.php)估算 11 月中东停产 320 万桶/日，同时预计全球四季度累库逾 120 万桶/日。油轮通行受限与其他地区供给增加可以并存。若原油合计转增且成品继续累库，近远月差再缩，才强化持续抑制通胀的判断。国内[77 个仓内品种日结与夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_context.json)中 55 个主力有夜价，33 跌 21 涨 1 平，夜盘用最后一根有成交的五分钟线收价对日收，归 14 日。国际油价结算和国内夜价不能拼成同步套利。

**中国四组指数都跌，近月基差却分成两组。** 11 日 15:00 [现货](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)和[期货收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)以点计，基差用期货减现货，[同月基差率](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_basis_spread/trade_date=2026-12-11/part-91dfdd7f0bcf094cf80a.parquet)为基差除现货。按 [Wind 到期表](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/analysis/option_expiries/trade_date=2026-12-11/part-8427856c9649ee54bb8f.parquet)列最近月及次月平值年化 IV。

| 现货与 1 / 3 / 5 / 20 日收益（%） | 收盘 | 12 月合约收 / 结 | 基差点 / % | 12 月 / 1 月 IV |
|---|---:|---:|---:|---|
| 上证 50　−0.83 / −0.74 / −0.82 / +0.88 | 2799.54 | IH 2793.0 / 2793.4611 | −6.54 / −0.234 | HO 11.24 / 12.56% |
| 沪深 300　−0.68 / −0.60 / −0.40 / −0.66 | 3989.75 | IF 3981.4 / 3984.4844 | −8.35 / −0.209 | IO 15.66 / 17.24% |
| 中证 500　−1.14 / −0.56 / +1.12 / +0.33 | 6486.88 | IC 6487.8 / 6489.9622 | +0.92 / +0.014 | 无同标的股指期权 |
| 中证 1000　−0.84 / −0.63 / +1.09 / −3.48 | 6135.91 | IM 6142.6 / 6141.8 | +6.69 / +0.109 | MO 31.98 / 32.65% |

[中金所国债期货 11 日主力](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/treasury_futures/part-001.json) TS、TF、T、TL 均为 2703，依次收 102.848、107.185、110.580、119.490，较昨结 +0.030、+0.080、+0.085、+0.250 **净价点**，持仓变动 +505、−2,444、−4,006、−4,368 手。没有最便宜可交割券及 DV01，不能把净价当收益率或直接配平久期。[回购日表](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/funding/part-001.json) DR001/007 为 1.2423%/1.2778%，R001/007 为 1.2512%/1.3152%，七天非银可参与市场与存款类机构市场差 3.74 bp。交易所 GC001/007 报 1.075%/1.28%，前者日降 23 bp，DR007 仅降 0.06 bp。长债走强与隔夜宽松都没有给出全面资金冲击的证据。

## 3. 当前定价与关键分歧

**债市在定价下一段加息，同时降低了长期实际回报要求。** [芝商所 11 日联邦基金期货初报](https://www.cmegroup.com/daily_bulletin/current/Section10_Interest_Rate_Futures_Continued.pdf#page=1)给出 2027 年 1、2、8、12 月结算 95.835、95.660、95.315、95.400。按[合约规则](https://www.cmegroup.com/rulebook/CBOT/III/22.pdf)用 100 减报价，隐含月均有效利率分别为 4.165%、4.340%、4.685%、4.600%。对照[下次例会](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)，假设 1 月前 27 天维持 4.14%、末 4 天升到 4.34%，月均 4.1658%，能解释 1 月报价。它没有给出确定的加息概率，12 月均值也不能等同年末目标中点。

**分歧在于风险折价何时收回。** 10 日十年实际利率降 1 bp，标普却跌 2.91%，高收益利差扩大 11 bp。4 至 10 日，[BB 级利差](https://fred.stlouisfed.org/series/BAMLH0A1HYBB)从 210 升至 227 bp，[B 级](https://fred.stlouisfed.org/series/BAMLH0A2HYB)从 388 升至 417 bp，即使不看最低评级也成立。11 日标普仅收回前日损失的 19.60 ÷ 211.50 = 9.27%。最有力的相反情景是油价下降、信用快于股票修复。若下一可比高收益利差回到 9 日的 365 bp 以内，标普收复当日 7,258.07，再把局部反弹上调为风险修复。利差数据为美国 10 日观测、北京 11 日晚才更新，不能假设 A 股收盘时已知。

对中国而言，人民币走弱略抵输入成本下降，[国家统计局 12 月 9 日](https://www.stats.gov.cn/sj/zxfb/202612/t20261209_1966049.html)公布 11 月工业购进价环比 +0.4%、出厂价 −0.3%。两套权重不同，不能相减当作利润率。IM 有机会的情形是成交活跃股先修复、贴水不再扩张。若只靠贴水缩小，即使 1 月合约追到现货，离目标仍有距离。

## 4. 统一机会榜

各分项依次为逻辑、赔率、催化、价格、拥挤，上限 25、25、20、15、15。分数只排研究顺序，现价均无新仓。

| 候选工具与方向 | 截点前参考价 | 持有期 | 五项评分与总分 | 当前判断 |
|---|---|---|---|---|
| 中证 1000 修复，买 1 手 IM2701 | [11 日收 6084.4 点](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet) | 条件成立后至 17 日 | 17/12/15/10/7=61 | 唯一保留的条件研究，暂不买 |
| 黄金上行，买 1 手 OG2704 看涨 3800，卖 1 手同月看涨 4000 | [11 日两腿结算差 77.10 美元/盎司](https://www.cmegroup.com/daily_bulletin/current/Section64_Metals_Option_Products.pdf#page=31) | 7 日重估 | 14/11/11/8/7=51 | 官方需求与基金方向分化，放弃 |

IM 领先靠调样后可迅速验证和贴水缓冲。日内波动很容易穿透计划止损，且持仓下降不能证明卖压出尽，压低赔率与拥挤分。即便未来宽度通过，按最贵可接受价重新计算后赔率仍薄。黄金有官方增持和宏观事件，但一周平盘的时间损耗、美元偏强及持仓拥挤风险限制吸引力。两个分数不能换成胜率或叠加仓位。

## 5. 最多三张完整研究／交易卡

### IM2701 的价格需要现货配合

[11 日 1 月收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_basis_spread/trade_date=2026-12-11/part-91dfdd7f0bcf094cf80a.parquet)较现货低 51.51 点，较[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_basis_spread/trade_date=2026-12-10/part-97ad2baf46ce08c5e198.parquet)的 −78.50 已修复 26.98 点。若现货不动，买期货在 17 日前赚到的取决于贴水缩小多少，不保证收敛。选择 1 月是为了避开 12 月合约交割周，1 月合约最后交易日为 2027 年 1 月 15 日，代价是基差可能重新扩大。

| 项目 | 只供未来检验的条件 |
|---|---|
| 前置观察 | 14 日收盘按第 8 章真实新名单、留任名单和固定活跃组统计，分别至少 501、451、251 只上涨。数据须在次日观察前齐备，任何一项失败或未能判定均放弃。 |
| 价格 | 15 日统计局 10 时数据正常发布后，仅看 10:05–10:30。以交易所逐笔期货卖一 F 和最新中证 1000 指数 S 同秒配对，至少可买 1 手。S ≥ 6150，F 在 6100–6120，F−S 在 −60 至 −45。首次全部符合才评估限价买入，未成交不补，收盘统计本身不触发。 |
| 取消与退出 | 当天自开盘起若先有买一 ≤6060 或 ≥6220、数据中断、同秒无法核验、参数无法确认或往返成本预估超 5 点，取消。入场后买一首次 ≤6060 或 ≥6220 即退出，先到者优先，最晚 17 日 14:50 清仓。若持有期内已公布的收盘数据表明新篮与留任股均失守半数，下一可交易时点提前退出。 |
| 价位依据 | [10 日 1 月高点 6225.4](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-10/part-b88d9cadf0fa8f61fbf4.parquet)下取整作目标。[9 日收 6044.8](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-09/part-3910d764813358ab4ac8.parquet)上方留约 15 点作失败线。价格带围绕 [8 日收 6119.8](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-08/part-62a8fbc9fc7256fc122f.parquet)与 10 日收 6109.6，基差带围绕 8 日及 11 日收盘。这些是主观验证线。 |

三个价格条件合起来，S 只能在 **6150–6180**，F 须落在 max(6100, S−60) 至 min(6120, S−45) 内且符合 0.2 点报价格。若贴水固定在 51.5113，S 只能在 6151.51–6171.51。若仍贴水 45–60 点，要到 6220，S 得涨到 6265–6280。强势跳过价格带会错过机会，接受这一结果。当前无未来时序记录，条件尚未触发。

按[合约细则](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/l6qSBL4l8kHvTpes.pdf#page=1)每点 200 元。假设正常跨日手续费、滑点及短期保证金资金成本合计 2–5 点（每手预算 400–1,000 元，含按年化 3% 占用 18.36 万元两天约 30 元，其余覆盖费滑）。同日退出需另核平今费，若超预算则按实扣除，表中按 5 点计算，到期前平仓不展期。中性退出取 6100–6120 中点，三种情景均假设事前没有更早退出。价格下限用于排除修复失败，上限用来控制目标前剩余空间。

| 买价 | 先到 6220 | 到时仍在 6110 | 先到 6060 | 成本后保本 |
|---|---:|---:|---:|---:|
| 6084.4，仅用周五收盘对照 | +26,120 元 | +4,120 元 | −5,880 元 | 6089.4 |
| 6100，条件下沿 | +23,000 元 | +1,000 元 | −9,000 元 | 6105 |
| 6120，条件上沿 | +19,000 元 | −3,000 元 | −13,000 元 | 6125 |

若费用仅 2 点，各损益格多 600 元。最贵入场净盈亏比降至 1.46，只有盈亏两端时至少需 40.63% 的目标先达率才保本，尚无校准支持。按 [8 日现货](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/index_daily/trade_date=2026-12-08/part-0eda4559c0fb8e432a75.parquet)与期货收盘，S 为 6175.06、F 为 6119.8，次日最高仅 6104、最低 5969。这是价格带的反例，不能复原未来的先后触发。[4 日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-04/part-a7523ba1302d3d4af738.parquet)及[7 日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-07/part-55df58ac6f17c5f256bb.parquet)至 11 日最小日内高低差也有 135 点，40–60 点止距很脆弱。宽度未确认时，回到区间中部比顺利上冲更适合作为预算基准。

**方向对也可能亏。** 假设 S=6160、F=6110 买入，退出回到 10 日实见组合 S=6188.10、F=6109.6，现货涨 28.10 点，期货净亏 480–1,080 元。对照[广发中证 1000 ETF 560010](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)收 2.564 元，以相同约 122.2 万元名义买 476,600 份，若跟踪无偏且折溢价不变，现货同幅上涨，扣往返 5–15 bp 后约赚 3,700–5,000 元。但从 6160 跌到 6110 会亏约 1.05万–1.18 万元，且[股票 ETF 实行 T+1](https://www.sse.com.cn/assortment/fund/etf/question/)，新买份额无法当天直接卖出。ETF 回避贴水风险但占用更多现金。空仓两条路径均为零，当前更优。

[中信期货对 14 日的示例](https://www.citicsf.com/e-futures/content/000205/827475)为 15% 保证金、10% 限幅。若 15 日不变，一手约占 18.30万–18.36 万元，实际逐日重核。从 6120 买入后若跳到 11 日开盘 5987.4 才平，按 5 点费用亏 27,520 元。假定以前结等于 6120 起算，连续一、二次跌停的价格损失约 12.24 万、23.26 万元，尚未计摩擦、追加保证金和无法平仓，计划止损不封顶。若同时做空铝近远月差，需求下行可能打击股指，交割货源收紧又可令近月逆势走强，两个仓位可能同亏。缺乏稳定的对冲比率，不合并承担。


## 6. 黄金专题

**金价跌幅与实际利率走低并存，美元走强和此前的基金赎回是两种可能解释。** [纽约黄金 GC2702 在 11 日结算](https://www.cmegroup.com/daily_bulletin/current/Section62_Metals_Futures_Products.pdf#page=2) 3,743.70 美元/盎司，日跌 2.10 美元，较[路透 4 日所报同月结算](https://hk.marketscreener.com/news/gold-heads-for-second-weekly-gain-as-weak-us-jobs-data-eases-higher-rate-worries-ce7851d2dc89f122) 3,783.30 跌 1.05%。当周十年实际利率降 11 bp，美元指数涨 0.58%。单凭实际利率做多解释不了这组价格，也不能把黄金视为一定在股票下跌时赔付的保险。

[外汇局 12 月 7 日表](https://www.safe.gov.cn/safe/file/file/20261207/71f73273dba2417b9a5006302505d1d1.pdf)列中国官方黄金储备 10 月末 7,830 万、11 月末 7,894 万盎司，增加约 19.91 吨，美元账面价值却下降。[世界黄金协会 12 月 8 日](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)统计 11 月全球实物支持黄金 ETF 净流出 16 亿美元，持仓降 21 吨至 4,254 吨。这两组持有人不同，不能相减当作全球需求。[CFTC 截至 8 日、11 日公布的纯期货表](https://www.cftc.gov/dea/futures/other_sf.htm)代码 088691，管理资金多 124,338 手、空 25,487 手，净多 98,851 手，周增 6,557 中近半来自减空 3,043 手。它也没有观测到周五的行为。

**把一周判断放进三个月以上的工具。** [芝商所 11 日第 239 期初报第 64 节第 31 页](https://www.cmegroup.com/daily_bulletin/current/Section64_Metals_Option_Products.pdf#page=31)的 2027 年 4 月黄金看涨期权 OG，3 月 24 日到期。买 3800、卖 4000 各一手，按 190.80 与 113.70 结算，净支出 7,710 美元，标的 GC2704 结算 3,774.50。[每手 100 盎司](https://www.cmegroup.com/market-regulation/files/gold-futures-and-options-fact-card.pdf)，到期每组毛损益为 100 × {max(F−3800,0) − max(F−4000,0) − 77.1}，保本 3,877.10，下限 −7,710、上限 +12,290 美元。[美式行权会产生期货](https://www.cmegroup.com/rulebook/COMEX/1a/115.pdf)，需处理提前指派、拆腿和保证金。上述边界假设完整配对到期及及时处理期货。

若按 11 日结算建模、18 日退出，以期货美式二叉树 600 步、年率 4%、ACT/365、剩余 103 天降至 96 天，两腿反推 IV 各 25.565% 与 25.325%。假设一组往返摩擦 200 美元、七天资金成本 5.91 美元，费用上下浮动 100 美元等额改变结果。下表为美元，横向是两腿年化 IV 同幅改变，未假设周末可成交。

| GC2704 一周变动 | IV 降 5 个百分点 | 不变 | 升 5 个百分点 |
|---|---:|---:|---:|
| +3% | +1,553 | +1,490 | +1,425 |
| 持平 | −611 | −258 | −46 |
| −3% | −2,636 | −1,945 | −1,485 |

上涨时卖出的高执行价腿也在增值，所以波动率上升未必增加价差收益。事件后 IV 回落五点时，标的约需上涨 0.86% 才够一周成本。初始两腿 Delta 差 0.1481，相当于 14.81 盎司。最小整数替代为 1 手 10 盎司的微型黄金 MGC2704，同结算价，假设往返 20 美元，三种价格路径做多约 +1,112 / −20 / −1,152 美元，做空次序相反，现金占用及跳空风险与价差不同。金价和长债看涨可能一起被实际利率上升打击，长债看跌又挡不住流动性抛售。缺合适的同步对冲价格，不组双腿。等下一周美元回落时金价能否收复 3,783.30、[IAU 的 11 日 459.63 吨](https://www.ishares.com/us/products/239561/ishares-gold-trust-fund)能否同向增加，否则保留空仓。

## 7. AI专题

**芯片销售还在增长，云厂商能留下多少现金才决定下一段投入是否容易维持。** 单季合并数据为百万美元，左本期、右上年同期，现金余量统一按经营现金减现金购建。不同公司的财季并未对齐，不把销售与采购直接相抵。

| 发行人及披露日 | 收入 | GAAP 营业利润 | 经营现金 | 购建 | 现金余量 |
|---|---:|---:|---:|---:|---:|
| [英伟达，11 月 17 日，至 10 月 25 日](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx) | 115844 / 57006 | 77520 / 36010 | 48253 / 23750 | 4422 / 1637 | 43831 / 22113 |
| [微软，10 月 28 日，至 9 月 30 日](https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm) | 92279 / 77673 | 45915 / 37961 | 58000 / 45057 | 39367 / 19394 | 18633 / 25663 |
| [迈威尔，12 月 1 日，至 10 月 31 日](https://www.sec.gov/Archives/edgar/data/1835632/000110465926133342/tm2630233d4_425.htm) | 3155.2 / 2074.5 | 643.9 / 357.8 | 775.5 / 582.3 | 181.5 / 73.5 | 594.0 / 508.8 |

英伟达[补充表](https://investor.nvidia.com/files/doc_financials/2027/Q327/Supplemental-Financial-Information-NVDA-2027-Q3.pdf)显示经营现金增加 24,503，等于净利润增 33,377，加非现金等调整 1,463，扣营运资产负债多占用的 10,337，其中应收多占 12,469。经营现金占收入仍约 41.65%。表中购建含无形资产，再扣相关本金 54 后，公司口径自由现金为 43,777。下季按公司收入指引 130,000 上下 3%、毛利率 71%–72%、费用约 11,000，营业利润约 78,531–85,408，低端只多 1,011。若毛利率 71.5%，持平只需收入约 123,804。风险在毛利和回款能否同时守住。[12 月 9 日提交的 10-Q 第 4 项](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)披露利益冲突申报等控制重大缺陷，管理层称补充程序未发现由此造成的历史及当季财报错报。治理折价和经营恶化应分开检验。

微软经营现金同比增 12,943，现金购建却增 19,973，余量少 7,030。资本开支不变时，经营现金要到 65,030 才能恢复去年同期余量。按[微软 10 月 28 日披露](https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast)，Azure 与 Microsoft 365 云收入增量合计 14,865，其余净减 259。若剔除应收回收这项正贡献，两期余量约 1,529 和 9,173，这只是到账节奏敏感性，不是假定客户违约。[电话会](https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1)含租赁的资本开支不能再从经营现金中全额扣一次。

二线、设备和电力也有不同的兑现速度。迈威尔数据中心业务收入增 1,132.5，其他业务合计减 51.8，含交换、互连与存储，现金余量只增 16.75%，去年出售业务收益干扰净利同比。[阿斯麦 10 月 14 日](https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/pressreleasefinancialresul.htm)新光刻机销售从二季度 86 台升至三季度 113 台，收入 93.26 亿升至 116.62 亿欧元。[伊顿 11 月 3 日](https://www.sec.gov/Archives/edgar/data/1551182/000155118226000037/etn09302026exhibit99.htm)美洲电气滚动订单有机增 39%，销售有机增 22%，营业利润率 29.8%，以 1243/4172 对 1034/3410 复算却同比降约 53 bp。订单转化和产能成本决定谁受益。

最能检验估值的是[博通 12 月 9 日财报](https://www.sec.gov/Archives/edgar/data/1730168/000173016826000089/avgo-11012026x8kxex99.htm)。四季度半导体收入 26,534、基础软件 8,908。环比总收入增 19.77%，营业利润从 15,955 升至 19,436。经营现金仅增 92，净利增 2,631，被应收、存货、应付三项合计拖累 3,823，其余净增 1,284。购建增 413，现金余量反降 321 至 13,344。若应收占用仅与前季相同，余量可到 16,684，所以下季回款比订单标题更能推翻悲观解释。

[ProShares 11 日持仓表](https://www.proshares.com/our-etfs/leveraged-and-inverse/tqqq)的博通持股市值除股数为 350.80 美元，仅作估值代理。全年摊薄每股收益 9.31 美元，对应 37.68 倍。按全年自由现金 45,281 和加权摊薄股数 4,883 百万股粗算，现金收益率 2.64%。若要求 3% 且股数不变，需要 51,389 百万美元，增长 13.49%。这是估值敏感性，不能当作市场一致预期。[SMH 12 月 10 日成分](https://www.vaneck.com/us/en/investments/semiconductor-etf-smh/holdings/)中英伟达、博通、阿斯麦、迈威尔合计 30.82%，不能用这个组合单独押注回款改善。

下一项验证是[甲骨文 12 月 14 日美股盘后业绩](https://investor.oracle.com/investor-news/news-details/2026/Oracle-Sets-the-Date-for-its-Second-Quarter-Fiscal-Year-2027-Earnings-Announcement/default.aspx)。[9 月 10 日上季原表](https://www.sec.gov/Archives/edgar/data/1341439/000119312526387905/orcl-ex99_1.htm)经营现金 23,103，含重大融资成分的客户预收 11,363，购建 28,499，差额 −5,396。若机械扣除这笔预收，差额为 −16,759。云收入增长且同口径缺口缩小，才会弱化对外部融资的担心。只过收入指引，不足以买入整条产业链。


## 8. 中国股指与公司专题

**收盘弱，日内修复强。** [指数表](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)与[广度表](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/market_breadth/trade_date=2026-12-11/part-28aa17c408dab3471f7b.parquet)显示，全 A 上涨 2925/5579，贡献的成交额仅 37.21%。按当日总市值最小的千只与中证 1000 无一重合。前者 642/999 上涨，后者 422/1000。按[10 日市值](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet)把后者分为五组，各取成交额较高的 100 只，高额组占[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-11/part-4019cb2d7dd95e9414ac.parquet)成交 78.12%，仅 133/500 上涨，低额组 289/500。再按当天开盘缺口在各市值组内分五档，档内按前日成交额切半，差距就从 31.2 缩至 7.2 个百分点。低开与这部分差异密切相关，不能据此认定日内持续抛售。

根据[中证指数 11 月 27 日调整名单第 3–5 页](https://oss-ch.csindex.com.cn/notice/20261127153013-%E9%99%84%E4%BB%B6%EF%BC%9A%E9%83%A8%E5%88%86%E6%8C%87%E6%95%B0%E6%A0%B7%E6%9C%AC%E8%B0%83%E6%95%B4%E5%90%8D%E5%8D%95.pdf#page=3)和[生效日说明](https://www.chnfund.com/article/ARf1deb632-d01f-5119-1d9f-3a257578160c)，100 只调出股仅 21 只涨，100 只调入股有 47 只涨。900 只留任股中，757 只收在开盘之上，但仅 401 只涨过昨收。用新名单回看是 448/1000，仍不足一半，不能把它当成周五的官方指数收益。14 日用实际名单看新篮 ≥501、留任 ≥451、上述固定高额组 ≥251 只同时上涨。若原有其他组不变，留任高额股要从 125 升到 243，才补得上调出高额股中仅 8 只上涨的缺口。三项衡量一次扩散，不作为三条独立利多。

[一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/sector_rotation/trade_date=2026-12-11/part-ee857c33d304c63cd304.parquet) 20/31 上涨。电子、计算机和通信跌 2.64%、2.30%、1.65%，合计占全 A 成交约 41%。剔除三者，原高额组仅 117/330 涨，仍非全面修复。按[两日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/etf_flow/trade_date=2026-12-10/part-c1f342987e91011d44f7.parquet)[份额](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)增量乘已确认净值，35 只 ETF 估算净申购 204.13 亿元，最大一只 560010 占绝对额 26.77%，其余 34 只净额 148.75 亿。但同标的五只中它占绝对额 96.39%，剔除后只剩 2.07 亿。调样换仓、实物申购和主动增配均能留下份额增长；[融资余额](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/margin_financing/trade_date=2026-12-11/part-f0bef18125b1f86ec0c2.parquet)仅沪市 1,682 只共同样本减少 7.41 亿，深、北未匹配。没有识别投资者身份的证据。

**固定 2612，避免把换月收益当成风格。** [11 月 13 日次月](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_history/part-021.json)、[12 月 4 日](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_history/part-040.json)、[8 日](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_history/part-042.json)、[10 日](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_history/part-045.json)与[11 日](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_history/part-046.json)均取同合约收盘。下表量仓均为手，月差为一月减十二月。[两仓逐合约](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_derivatives/part-001.json)核对 16 个收、结、成交和持仓，及[近月基差率](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_derivatives/part-005.json)小数转百分数，均与 Wind 权益表相符，同源只计一次。

| 期指 | 1 / 3 / 5 / 20 日收盘收益 % | 近月成交 / 持仓 | 四个月份总持仓及日变 | 月差点 |
|---|---|---:|---:|---:|
| IH2612 | −0.77 / −0.46 / −0.23 / +2.18 | 36480 / 49883 | 107994，−4223 | −26.0 |
| IF2612 | −0.63 / −0.34 / +0.32 / +0.63 | 71132 / 114681 | 299462，−9523 | −30.6 |
| IC2612 | −0.81 / −0.23 / +2.04 / +1.77 | 102292 / 119002 | 296321，−21589 | −67.8 |
| IM2612 | −0.46 / −0.48 / +1.93 / −2.14 | 223143 / 210159 | 531633，−27378 | −58.2 |

IM 的四个月份分别减 26,947、增 1,327、减 2,726、增 968 手，余三月净减 431 手。近月从[贴水 17.10 点](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_basis_spread/trade_date=2026-12-10/part-97ad2baf46ce08c5e198.parquet)到升水 6.69 点。[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/cffex_member_positions/trade_date=2026-12-10/part-64e79858337aa9ca0e6e.parquet)和[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/cffex_member_positions/trade_date=2026-12-11/part-477282881eeae894a320.parquet)均进入近月多空前二十的 15 家会员，多头少 17,515、空头少 22,333 手，回补与多头退出并存。五日中证 1000 相对沪深 300 领先 1.49 个百分点，20 日却落后 2.82。做多 IM 对空 IF 还引入两个基差和风格暴露，缺稳定对冲比率。空 12 月买 1 月则在交易贴水变化，两腿到期不同，调样后仍可能再次走阔。人民币略弱、国内债券走强都不足以单独支持加仓小盘。

[11 日期权面](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/options_surface/trade_date=2026-12-11/part-1c182eae40b79bd4e0b0.parquet)共 2188 张合约记录，IV 有效 2004，双边盘口有效仅 17。12 月 18 日 MO 的 6100 购沽收 135.6 和 91.6。固定行权价的 Wind IV 均值从[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/options_surface/trade_date=2026-12-10/part-0dc885ac1513283b7765.parquet) 33.175% 降至 31.98%，滚动平值从[6200 的 33.15%](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/analysis/option_expiries/trade_date=2026-12-10/part-43831e975e1199f1a7a5.parquet)降到 6100 的 31.98%。6300 购与 5900 沽 Delta 为 +0.2985 和 −0.2069，认购 IV 减认沽 IV 为 31.64%−35.62%=−3.98 个百分点。固定两腿前日差 −1.82，变化中 1.83 点来自上翼下降，0.33 点来自下翼上升。6500 两边合计持仓 18,608 手居首，无法据此确定做市商净 Gamma。

[另一套收盘模型](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_radar/part-001.json)采用 separate_prices_v3，收盘和结算分列。MO2612 的 14 腿样本缺 6300 购，6400 购 Delta 0.1935 超出 0.05 容差，平值 33.20% 但不报标准偏斜。HO、IO 近月收盘模型也缺合格双翼。MO2701 的 6500 购、5700 沽收盘 Delta 为 +0.2745、−0.2615，[结算](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_derivatives/part-005.json)为 +0.2736、−0.2626，偏斜分别 −5.01、−4.66 个百分点，同向但不拼接。中证 1000 按[同版历史序列](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_history/index.json)收盘对数收益、样本标准差及 252 日年化，20 日实现波动 49.62%，近五日仅 31.03%。拿前者对比一周 IV 容易高估买波动的优势。买 6100 跨式按收盘合计要付 227.2 点，到期忽略费用须结算低于 5872.8 或高于 6327.2。温和反弹可能仍亏，放弃。

### 同一行业里的反向异常

[数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/chat/radar_stock_candidates.json)。八个分片 5,583 家查重一致，4 家停牌，5,579 家有效，行业与市值均可比 5,218 家。要求成交至少一亿元、7–11 日五日连乘收益和此前五日均额可得，剩 2,628 家。日涨跌同时偏离申万一级及市值五分位等权中位数至少五个百分点，正 99、负 67 家。取各方向成交最大者，恰好都属计算机 335 家和市值最高一组 1,116 家，日中位数各 −1.11%、−0.49%。报价及标记最晚补至 12 日 10:36:57。

| 股票 | 11 日收 / 成交亿元 | 日收益与超行业 / 超市值组 | 五日收益与超行业 / 超市值组 | 相对前五日均额 |
|---|---:|---|---|---:|
| [电科网安 002268](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/chat/stock_rows/02.csv#L91) | 24.58 / 31.88 | +5.04%，+6.15 / +5.53 点 | +45.36%，+45.17 / +43.84 点 | 1.10 倍 |
| [华胜天成 600410](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/chat/stock_rows/05.csv#L422) | 25.34 / 132.25 | −8.95%，−7.84 / −8.46 点 | −7.85%，−8.04 / −9.37 点 | 1.21 倍 |

差值单位为百分点。[电科网安 12 月 10 日异动公告](https://static.cninfo.com.cn/finalpage/2026-12-10/1225717006.PDF)明确抗量子密码新业务尚无收入。[10 月 30 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-30/1225645380.PDF)前三季收入 6.46 亿元，毛利 3.32 亿降到 2.42 亿，毛利率 43.82% 降到 37.50%，研发费用少 0.51 亿。归母亏损 2.13 亿，扣非亏损 2.32 亿。经营现金净额从 −2.63 亿降到 −5.41 亿，流入多 0.72 亿，采购和其他经营付款分别多 2.80、1.91 亿，职工及税费少付 1.21 亿。购建再用 0.46 亿。备货若不能转成交付、回款，股价在提前支付技术商业化的收益。

[华胜天成 12 月 3 日公告](https://static.cninfo.com.cn/finalpage/2026-12-03/1225704243.PDF)提示亏损风险，但[10 月 30 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-30/1225643798.PDF)给出了反证。前三季收入增 20.83% 至 38.33 亿元，毛利从 3.76 亿升至 4.25 亿，毛利率却从 11.86% 降至 11.09%。公允价值变动收益同比少 6.42 亿、投资收益多 1.55 亿，均为税前项目，不直接等于归母变化。累计归母从赚 3.58 亿变亏 2.59 亿，扣非亏 2.19 亿，第三季度单季扣非却赚 0.78 亿，含激励成本调整。累计销售回款增 6.06 亿，其他流入净少约 0.17 亿、总付现少约 0.06 亿，经营现金从 −1.64 亿升至 4.31 亿，扣购建 2.36 亿后余 1.95 亿。回款提速与盈利能力恢复需要分别验证。

按两者市值 207.86 亿、277.85 亿和假设 3% 股东现金回报门槛，各需可持续年现金 6.24 亿、8.34 亿元。合并经营现金减购建既非股东全部可分配现金，也不能将前三季线性年化。两份公告都早于 11 日，不能解释当天具体买卖。前者等订单、毛利与回款，后者等剔除激励调整后连续盈利且不靠旧项目集中回款。若备货继续吃掉现金或回款逆转，撤销观察。行业 ETF 和股指期货无法单独表达上述两种现金流，直接持有又承担估值和事件风险，两只都不新开仓。

## 9. 未来24小时／7天风险与下一窗口地图

未来 24 小时为周日，未核到足以替代周一市场检验的定时发布。重点防运输中断和政策消息造成跳空。以下为北京时间，事件意外以价格与已披露指引为基准。

| 时间 | 事件与判断变化 |
|---|---|
| 14 日 07:50、09:30、10:00、22:30 | [日银短观](https://www.boj.or.jp/en/about/calendar)先影响日元。[A 股日历](https://www.sse.com.cn/disclosure/dealinstruc/closed/c/c_20251222_10802510.shtml)与中金所股指期货进入周一连续交易，按新样本观察。[NYSE Arca 隔夜时段](https://www.nyse.com/publicdocs/nyse/markets/nyse-arca/rule-interpretations/2026/Extended_Hours_Trading_%28Arca_Equities%29_%2811.10.2026%29.pdf#page=2)10 时开始，常规美股 22:30 开盘，隔夜深度不能替代常规盘口。 |
| 15 日 00:30、06:00、09:30、10:00、21:30 | [美国 13 周国库券竞标](https://fiscaldata.treasury.gov/static-data/published-reports/auctions-query/announcements/A_20261210_2.pdf)及当日长券缴款，观察短端压力。甲骨文电话会后看回款。[统计局房价与经济运行](https://www.stats.gov.cn/sj/fbrc/bnxxfb/)若延迟公布，放弃当日观察窗口。[美国 PPI](https://www.bls.gov/schedule/2026/12_sched_list.htm)服务黏性若伴两年回到 4.83%，防政策重估。 |
| 16 日 21:30、22:15、23:30 | [美国零售](https://www.census.gov/economic-indicators/calendar-listview-2026.html)、[工业生产](https://www.federalreserve.gov/newsevents/2026-december.htm)与[EIA 库存](https://www.eia.gov/petroleum/supply/weekly/schedule.php)。消费弱且信用继续走宽偏需求冲击，油品累库要与裂解和月差同看。 |
| 17 日 21:15–21:45，18 日 | [欧央行决议及记者会](https://www.ecb.europa.eu/press/calendars/weekly/html/index.en.html)中间有美国进出口物价，归因须分时段。18 日日银决议时刻待定，若日元急升并伴信用恶化，防套利平仓。[国内 12 月股指期货到期](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_derivatives/part-001.json)与美国衍生品到期放大流动性噪声。 |

## 10. 最终行动四行

A. 继续空仓，成交活跃股和信用尚未共同确认修复。  
B. IM2701 只在 14 日三组广度均过半后，于 15 日数据发布后按第 5 章核价，跳过区间则放弃。  
C. 观察高收益利差能否回到 365 bp 以内，以及标普能否收复 7,258.07。  
D. 回避 OG2704 看涨价差和只凭历史波动高就买入的 MO2612 跨式。
