# 全球跨资产 Radar｜油价下跌给了喘息，买盘能否扩散？

北京时间信息截点 **2026 年 12 月 12 日 08:52** ｜ [权益仓 3c3277c](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/chat/radar_manifest.json) ｜ [商品及金融衍生品仓 151b434](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/radar_manifest.json)。国内收盘为 11 日，周五商品夜盘归 14 日。美国周五收市对应北京时间 12 日清晨。公开资料查阅于 08:53—09:17，仅采用截点前发布的行情和原件。未注明币种的国内金额为人民币，收益率变化用基点，股票收益及波动率用百分比。

## 1. 结论

**继续空仓。12 月 14 日收盘，若全 A 上涨股票成交占比超过 50%，沪深300 收回 4,002.1 点，才在次日数据公布后有条件做多 IF2701。** 若跌势扩展到科技以外或期货跳过买入区，放弃。周五上涨股票占 52.43%，却只占 37.21% 成交；沪深300 收在 3,989.75，低于五日均线。未来一至五日偏向分化震荡，确信度中等。[广度](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/market_breadth/trade_date=2026-12-11/part-1b0111398b051f1ad094.parquet) · [指数日线](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet) · [期货](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-11/part-3253cf59e2c864dac02f.parquet)

本轮的主变量是风险资产反弹能否从少数板块扩散。辅助观察美国实际利率与信用利差。美国周五[纳斯达克综合指数反弹 1.09%](https://www.reuters.com/world/china/global-markets-wrapup-1-2026-12-11/)，[罗素2000 仍跌约 0.3%](https://apnews.com/article/33be69a04075b597a0b49321d8698ea1)。利率回落可以提振高估值资产，企业融资风险却未同步解除。[美国高收益债利差](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)截至周四仍在走阔。由此得到的是等待现货确认的理由，尚不足以押注新一轮普涨。

## 2. 全球仪表盘

**美债整条曲线下移，短端仍保留加息定价。** 下表名义收益率用 Investing.com 美国交易日 12 月 11 日历史日值，日比 10 日，周比 4 日，均为同源基准券报价。实际利率另列美联储最近可核的同日配对数据，避免混合估值时刻。

| 美国利率 | 水平 | 日变化 | 周变化 | 信号 |
|---|---:|---:|---:|---|
| [2 年](https://www.investing.com/rates-bonds/u.s.-2-year-bond-yield-historical-data) | 4.761% | −1.0 | −4.5 | 政策敏感端仍高 |
| [5 年](https://www.investing.com/rates-bonds/u.s.-5-year-bond-yield-historical-data) | 4.741% | −3.4 | −11.8 | 中段对增长更敏感 |
| [10 年](https://www.investing.com/rates-bonds/u.s.-10-year-bond-yield-historical-data) | 4.894% | −3.5 | −12.8 | 周内明显回落 |
| [30 年](https://www.investing.com/rates-bonds/u.s.-30-year-bond-yield-historical-data) | 5.279% | −2.3 | −9.9 | 长期融资成本仍高 |
| 30 年减 2 年 | +51.8 bp | −1.3 | −5.4 | 牛平，长端降幅大于短端 |
| [10 年实际，12 月 10 日](https://fred.stlouisfed.org/series/DFII10) | 2.80% | −1 | 较 4 日 −10 | 实际贴现率从高位回落 |
| [10 年盈亏平衡通胀，11 日](https://fred.stlouisfed.org/series/T10YIE) | 2.09% | −4 | 较 4 日 −2 | 市场通胀补偿下降 |

[美联储 11 日 H.15](https://www.federalreserve.gov/releases/h15/)同口径数据到 10 日，2、5、10、30 年依次为 4.78%、4.78%、4.93%、5.30%。4 日至 10 日，十年名义下 8 bp，实际下 10 bp，通胀补偿反升 2 bp。11 日补偿才转弱。若把前段利率下行全归因于油价，会错过实际利率变化。周五路透截取的十年收益率 4.881% 与日表略异，不跨源相减。

[12 月 9 日美联储声明](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm?v=2)加息 25 bp 至 4.00%—4.25%，[经济预测](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)的 2027 年末政策利率中位数 4.6%。[路透 11 日转述 LSEG](https://www.reuters.com/world/china/global-markets-wrapup-1-2026-12-11/)至明年 11 月约计入 45 bp 加息，期限与年末预测略异。二者都指向仍有紧缩压力。十年期限溢价的[联储模型估计](https://fred.stlouisfed.org/series/THREEFYTP10)截至 4 日为 0.9048 个百分点，更新慢，不能据此分解周五。按[财政部四季度暂定拍卖表](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf)，30 年券 10 日续发、15 日结算，20 年券 17 日公告、22 日才拍。未核到当场投标尾差，不推断需求强弱。

**美元周内仍强，股票反弹缺少信用市场同步确认。** 外汇取供应商 11 日日线，美元指数为现货指数，汇率变化按表中报价方向。股指取当地 11 日收盘。信用和黄金波动指标保留源日。

| 市场 | 最近值 | 日变动 | 周变动或最近可比变化 | 解释 |
|---|---:|---:|---:|---|
| [美元指数 DXY](https://www.investing.com/indices/usdollar-historical-data) | 105.49 | −0.17% | +0.56% | 单日降温 |
| [欧元兑美元](https://www.investing.com/currencies/eur-usd-historical-data) | 1.0784 | +0.20% | −0.40% | 周度美元强势未消 |
| [美元兑日元](https://www.investing.com/currencies/usd-jpy-historical-data) | 161.37 | −0.15% | +0.42% | 套息承担日元急升风险 |
| [美元兑离岸人民币](https://www.investing.com/currencies/usd-cnh-historical-data) | 6.6855 | +0.03% | +0.29% | 美元下跌并未明显带动人民币升值 |
| [标普500](https://apnews.com/article/33be69a04075b597a0b49321d8698ea1) | 7,066.17 | +0.28% | −3.16% | 跌后仅收回少量失地 |
| [纳斯达克综合指数](https://indexes.nasdaq.com/Index/Overview/COMP) | 23,587.96 | +1.09% | −2.48% | [周度点数与前收](https://apnews.com/article/33be69a04075b597a0b49321d8698ea1)显示科技相对强 |
| [日经225](https://indexes.nikkei.co.jp/nkave/archives/summary?dt=20261211&idx=nk225)／[韩国综合](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/cross_asset/trade_date=2026-12-11/part-8249e29fdd6947bcb793.parquet) | 57,564.61／5,064.32 | −3.76%／−5.36% | −3.97%／−3.38% | 亚洲已先消化美股周四抛售 |
| [VIX 日表](https://www.investing.com/indices/volatility-s-p-500-historical-data?cid=1096487) | 23.25 | −2.98 点 | +1.58 点 | 波动回落，仍高于上周 |
| [美高收益债 OAS，10 日](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) | 376 bp | +11 bp | 较 4 日 +21 bp | 信用风险补偿升高 |
| [黄金 ETF 波动率 GVZ，10 日](https://fred.stlouisfed.org/series/GVZCLS) | 30.90 | +0.97 点 | 较 4 日 +0.64 点 | 避险期权成本有压力 |

[美联储 H.15](https://www.federalreserve.gov/releases/h15/)4 日至 10 日的十年收益率四个相邻变动为 0、0、−9、+1 bp，样本日标准差 4.69 bp。短样本主要由一日驱动，仅作债券已实现波动参照。未核得同日 MOVE 收盘。标普和 VIX 没有从[编制机构](https://www.spglobal.com/spdji/en/indices/equity/sp-500/)及[交易所动态页](https://www.cboe.com/tradable_products/vix/)提取到同日完整价格，采用上述日表和媒体收盘，并用[标普](https://fred.stlouisfed.org/series/SP500)、[VIX](https://fred.stlouisfed.org/series/VIXCLS)前收复算。日经由编制方复核，韩国使用 Wind。资产间相关性可能随冲击切换，仅凭这周无法判断被迫去杠杆规模。

[10 日中美十年利率](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/cross_asset/trade_date=2026-12-10/part-11e212759a6f80b3aab3.parquet)为 1.5245% 和 4.93%，美国高约 341 bp。长端差是汇率压力背景，外汇持有收益还要按短端融资和远期点计算。日元升值若迫使套息仓位缩减，会抵消美债上涨对科技的帮助。人民币偏弱则缓冲美元油价下跌对国内进口成本的影响。

**油跌的通胀利好最直接，黄金反弹力度还不足以证明避险地位强化。** [路透 11 日结算报道](https://www.reuters.com/world/middle-east/oil-falls-after-us-house-vote-curb-iran-war-netanyahu-ouster-2026-12-11/)的布伦特、WTI 期货为 84.77、77.20 美元／桶，分别跌 6.00%、5.75%。[路透黄金报价](https://www.reuters.com/world/india/gold-heads-weekly-loss-firm-dollar-fed-tightening-outlook-2026-12-11/)在纽约 14:03 为 3,726.90 美元／盎司，日涨 1.2%，这是盘中现货。国内从[77 个品种](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/radar_screen.json)筛到 72 个结算可比品种，29 涨、36 跌、7 平，广期所五个缺当日结算。下表为准确月份，5 日同合约，夜间末值均为北京时间 12 日 02:30 已成交五分钟线。

| 国内商品 | 11 日结算／收盘 | 日／五日结算变动 | 夜间末值及相对日收 |
|---|---:|---:|---:|
| [原油 SC2702，元／桶](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-005.json) | 573.5／558.2 | [−1.24%／−3.92%](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-012.json) | [547.6，−1.90%](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-020.json) |
| [黄金 AU2702，元／克](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-001.json) | 804.22／789.66 | [−1.25%／+0.23%](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-013.json) | [802.24，+1.59%](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-003.json) |
| [白银 AG2702，元／千克](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-001.json) | 10,567／10,199 | [−3.44%／−2.40%](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-012.json) | [10,339，+1.37%](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-001.json) |

**国内长债走强，银行资金成本平稳，股指近月贴水收敛。** [11 日现货](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)、[分月收盘](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-11/part-3253cf59e2c864dac02f.parquet)、[收盘基差](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_basis_spread/trade_date=2026-12-11/part-dd61aaa7b756f433821c.parquet)、[近月期权计算样本](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_radar/part-001.json)如下，基差为期货减现货，IV 为 12 月 18 日到期年化平值。

| 指数及对应工具 | 现货点位 | 日／五日收益 | 2612 收盘／基差 | 对应期权 IV |
|---|---:|---:|---:|---:|
| 上证50 IH | 2,799.54 | −0.83%／−0.82% | 2,793.0／−6.54 | HO 11.63% |
| 沪深300 IF | 3,989.75 | −0.68%／−0.40% | 3,981.4／−8.35 | IO 16.27% |
| 中证500 IC | 6,486.88 | −1.14%／+1.12% | 6,487.8／+0.92 | 无同标的股指期权 |
| 中证1000 IM | 6,135.91 | −0.84%／+1.09% | 6,142.6／+6.69 | MO 33.20% |

[11 日国债期货](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/treasury_futures/part-001.json)取 2703，净价为每百元面值，括号内是收盘减前结算。2 年 TS 102.848（+0.030）、5 年 TF 107.185（+0.080）、10 年 T 110.580（+0.085）、30 年 TL 119.490（+0.250）。净价点数不能直接比较收益率弹性，缺最便宜可交割券和 DV01，不配利率对冲手数。

[回购日终](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/funding/part-001.json)中存款类机构加权 DR001 为 1.2423%（日 −0.10、五日 +1.89 bp），DR007 为 1.2778%（−0.06、+0.04 bp），全市场 R007 为 1.3152%（−0.21、+1.37 bp），两种七天利率差 3.74 bp。交易所 GC001 收 1.075%（−23、−3 bp），GC007 为 1.28%（−2.5、−1 bp）。期限和市场分层没有支持普遍融资紧张的解释，不能从回购利率反推净投放。

## 3. 当前定价与关键分歧

**布伦特原油下跌 6%，能否让加息预期真正转向？** [IEA 12 月 11 日月报](https://www.iea.org/reports/oil-market-report-december-2026)估计 11 月海上库存减少 9,500 万桶，陆上增加 5,700 万桶，净减 3,800 万桶。欧洲和新加坡汽油裂解价差转负，炼化利润走弱。霍尔木兹通行约 1,180 万桶／日，供给仍易受扰动。[EIA 12 月 9 日周报](https://ir.eia.gov/wpsr/summary.txt)截至 4 日，美国商业原油加 240 万桶，汽油、馏分油分别加 440 万、590 万桶，但炼厂开工率已达 97.7%。陆上更易取得原油与全球供应仍受约束可以同时成立。

[国内原油 1 月减 2 月](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/futures/part-005.json)从日收 11.0 扩至[夜间 12.2 元／桶](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-020.json)。[路透提及的美国立法动向与以色列政局变化](https://www.reuters.com/world/middle-east/oil-falls-after-us-house-vote-curb-iran-war-netanyahu-ouster-2026-12-11/)可能影响风险溢价，实际新增装运仍待证实。油价下降减轻输入性通胀，若原因主要是终端需求变差，信用与盈利反会承压。因此不把做空油、买长债和买成长股当作三份独立证据。

**美股已经消化了多少坏消息？** [标普 9 日至 10 日](https://fred.stlouisfed.org/series/SP500)跌 211.50 点，11 日只收复 19.60 点，约 9.3%。信用利差仍高于月初。若十年实际利率保持在 2.80% 附近或更低、信用利差退回 365 bp 内、同时小盘停止落后，才会提高对广泛反弹的确信。若债涨与信用继续走阔同现，优先考虑增长担忧。两条观察线分别取自最新值和 9 日，不是历史最优阈值。

## 4. 统一机会榜

**IF2701 排第一。** 其成败可以直接由国内现货和成交分布检验，原油还多一层突发供应风险。评分按现有参考价格衡量，最高分依次为 25、25、20、15、15，不换算为胜率。

| 顺位 | 候选合约与方向 | 参考价与持有期 | 逻辑 | 赔率 | 催化 | 价格 | 拥挤 | 总分 | 现价吸引力与行动 |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | 沪深300期货 IF2701 做多 1 手 | [11 日收 3,950.8 点](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-11/part-3253cf59e2c864dac02f.parquet)，1—3 个交易日 | 18 | 12 | 14 | 10 | 10 | 64 | 现货承接不足，等扩散后回试 |
| 2 | 上海原油 SC2702 反弹受阻做空 1 手 | [12 日 02:30 为 547.6 元／桶](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-020.json)，2—5 个交易日内 | 17 | 10 | 14 | 8 | 8 | 57 | 升水未退，放弃低位追空 |

IF 受益于承接从小市值向权重股扩散，且避开 12 月交割。周五收盘仍较现货贴水 38.95 点，不能保证短持期兑现，现价赔率只给 12。统计数据和换月给出验证期，但成交集中、持仓收缩，尚无新增多头证据。SC 仅有价格量仓和炼化库存两层偏空，期限结构给出相反信号；海外与夜盘重复，不再加分。两项在“供应改善、风险偏好回升”时可能同时受益，供应冲击则可能同时亏损，不叠加。

## 5. 完整研究／交易卡

**首选 IF2701 的前提是权重股恢复承接。** 以 3,950.8 直接买，回到[前收 3,978.2](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-10/part-e20c1d6e6dd14afe9e30.parquet)毛利 8,220 元，回到周五低点 3,902.4 毛亏 14,520 元。眼下没有承担这种风险的必要。等待后买入价可能更高，换来的是更明确的失效点。[周五高低、成交与到期](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-11/part-3253cf59e2c864dac02f.parquet) · [12 月 10 日区间](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-10/part-e20c1d6e6dd14afe9e30.parquet)

| 时点 | 条件和取舍 |
|---|---|
| 14 日收盘 | 上涨股成交占比超过 50% 且沪深300 收回 4,002.1。若全 A 与剔除电子、计算机、通信后的占比均低于 45%，取消 |
| 15 日 10:00 宏观数据后 | 现货守住前述位置，期货回试周五高点 3,961.2 上方并守稳，只在 3,962—3,970 考虑买入 1 手。无回试或直接高开远离区间则放弃 |
| 退出 | 3,940 低于周五开盘 3,942.2，作为价格止损。若现货收回失败且成交再次倒向下跌股，提前退。4,018 略低于周四高点 4,019.2，全退。最迟 17 日 14:45 退出 |
| 工具 | IF2701 于 2027 年 1 月 15 日到期，无需展期。成交 10,931 手、持仓 26,495 手，流动性低于 2612。1 月贴水若扩大，现货涨幅不能全拿到 |

[中金所合约资料](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/bk/kj/jyxl_3494/202302/P020230306506944640628.pdf#page=29)列每点 300 元、最小 0.2 点。[11 日逐月公开参数汇编](https://chinaexchangecirculars.com/zh/parameters/cffex/if/)列 IF2701 保证金 12%、通常限幅 10%，[中金财富期货 10 日表](https://www.ciccfutures.com.cn/bzjjzdtb/93713.jhtml)列 IF 15%。按买入上限 3,970，名义 119.10 万元，两种保证金占用约 14.29 万、17.87 万。每手假设往返手续费、滑点和融资合计 240—600 元，相当于 0.8—2 点，覆盖平今较高成本的常规情景。盈亏平衡在 3,970.8—3,972，额外滑点一跳损失 60 元。

| 先发生的退出情景 | 退出点位 | 一手成本后损益 |
|---|---:|---:|
| 权重股加入、反弹至目标 | 4,018 | +13,800 至 +14,160 元 |
| 轮动延续、时间退出恰好平盘 | 3,970 | −600 至 −240 元 |
| 承接落空、按计划退出 | 3,940 | −9,600 至 −9,240 元 |
| 跳空，假设到周五低点才能退 | 3,902.4 | −20,880 至 −20,520 元 |

中性情景权重更高，因为科技以外的上涨股仅勉强拿到过半成交。用假设前结算 3,970 演示，按每日 10% 连续下限结算，一次、两次浮亏分别约 11.91 万、22.63 万元。保证金率另升 5 个百分点，在原价多占用 59,550 元。实际限价用真实前结算，止损受跳空和排队影响。比起多 IM，IF 的波动更小、与权重回补更匹配。比起 IO 看涨期权，期货不付时间价值，代价是跳空损失没有合约上限。当前空仓新增损益为零，优于提前埋伏。

**次选 SC2702 只研究反弹后卖出。** 547.6 距夜低 535.7 仅 11.9 元，反弹至日收就会逆行 10.6 元，空头赔率接近一比一。仅在 14—15 日日盘进入 555—558、未站回 558.2 后转弱，且 1 减 2 月不高于 11、2 减 3 月不高于 4.1 元／桶，考虑一手卖出，低于 555 不追。按 555 计算，回到 536 全退，升至 565 或第一段升水重回 12.2 以上先退，供应中断撤销。最迟 18 日 14:45 退出。[合约规格](https://www.ine.cn/products/futures/energyandchemical/sc_f/manual/202101/W020250324349116728488.pdf#page=72) · [限幅与保证金](https://www.shfe.cn/publicnotice/notice/202606/t20260623_832249.html) · [11 月 9 日合约资料，1 月底到期](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/contract_meta/part-005.json)

按每手 1,000 桶、全程摩擦 500—1,500 元，目标净赚 17,500—18,500 元，平盘损失摩擦，止损净亏 10,500—11,500 元。16% 保证金参考 88,800 元。若按 555 起算连续两次 14% 上限结算，浮亏约 16.63 万元。近端货源紧使反弹不能忽视。现有报价未给买入看跌替代方案足够优势，供给缓解未验证前仍选空仓。

## 6. 黄金专题

**目前更像实际利率、美元与流动性共同作用下的反弹。** 11 日纽约金价盘中回升，沪金 AU2702 夜间收复日盘大部分跌幅，仍低于日结。若仅靠避险需求就能解释，难以同时说明为何美股大跌时黄金也曾遭遇减仓。[路透金市 12 月 11 日](https://www.reuters.com/world/india/gold-heads-weekly-loss-firm-dollar-fed-tightening-outlook-2026-12-11/) · [沪金 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/night/part-003.json)

中期买盘确实存在。[世界黄金协会 12 月 3 日统计](https://www.gold.org/goldhub/gold-focus/2026/12/central-bank-gold-buying-marches-october)显示 10 月央行净购约 40 吨。相反，[12 月 8 日 ETF 月报](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)显示 11 月全球实物支持 ETF 流出约 16 亿美元，持有量减少 21 吨至 4,254 吨，COMEX 总净多减少 89 吨至 471 吨。月度资金数据无法解释某一晚的全部涨幅。风险在于现金需求上来时，黄金也可能被卖出。若实际利率回升、美元重上周四高位，黄金仍守住反弹且 ETF 恢复流入，才会提高对独立避险买盘的判断。

[沪金 2027 年 1 月 25 日到期的 16 份期权样本](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/options_SHFE_AU/part-001.json)对应 AU2702，[808 平值附近 IV 约 27.89%](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/options_surface/part-005.json)，高于[同一月份 RV20 的 25.14%](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/market_state/part-013.json)。隐含溢价会消耗缓慢上涨的收益，现有期限也短于三至六个月。三至六个月看涨价差可以减轻时间损耗，但放弃上方大涨，未核得同期限双腿可比成本，不沿用一月报价。微型黄金期货更直接，却需承担美元和跳空损失。黄金看涨配长债看涨在实际利率下行时可能一起盈利，通胀再起则可能同时损失权利金。反向开空还要面对官方需求。现阶段空仓更合适。

## 7. AI 专题

**芯片交付已经带来现金，算力采购方的现金回报却没有同比例增长。** 下表按单季、合并口径比较，各列均为当期／去年同期，单位百万美元。两家公司财季末不同，不能把销售和采购直接配对。

| 公司与季度 | 收入 | 营业利润 | 经营现金流 | 现金资本支出等 | 扣除后现金 |
|---|---:|---:|---:|---:|---:|
| [英伟达 NVDA，10 月 25 日止，11 月 17 日发布](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/) | 115,844／57,006 | 77,520／36,010 | 48,253／23,750 | 4,476／1,661 | 43,777／22,089 |
| [微软 MSFT，9 月 30 日止，10 月 28 日发布](https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast/) | 92,279／77,673 | 45,915／37,961 | 58,000／45,057 | 39,367／19,394 | 18,633／25,663 |

英伟达按公司自由现金流定义扣除设备与无形资产购买及相关本金。数据中心收入 1,076 亿美元，单季 GAAP 毛利率 74.8%。经营现金流同比多 245.03 亿，净利润多 333.77 亿，应收与存货增量分别多占用 124.69 亿、33.25 亿，其余非现金调整与营运项目合计贡献 69.20 亿。现金回报仍强，但应收回款要跟上。下一季指引收入 1,300 亿美元上下 3%，多一周，GAAP 毛利率 71%—72%，且未假设中国数据中心计算收入。[公司现金流表与指引](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/)支持放量同时单位利润承压的可能。

微软 Azure 收入增 48%，Microsoft 365 商用云按报告口径增 17%。总毛利多 89.29 亿美元，费用增 9.75 亿，营业利润多 79.54 亿，但综合毛利率约从 69.05% 降至 67.79%。经营现金多 129.43 亿，现金购建固定资产多 199.73 亿，差额减少 **70.30 亿**。投入占经营现金从 43.0% 升至 67.9%。GAAP 净利还受 OpenAI 投资由上年净损转为本期净收益影响。现金购建口径未计未起租租赁，[微软 10-Q](https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm)列未开始租赁约 3,646 亿美元，部分有前置条件。把总承诺当即期支出会过度悲观，忽略租约又高估现金自由度。

设备与供电并未普遍转弱。[ASML 10 月 14 日](https://investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026)三季度销售额 117 亿欧元、毛利率 57.5%。[Vertiv 10 月 28 日三季披露](https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/)净销售额同比增 61%，供电和散热需求有支撑。英伟达披露了网络互联部署，却未在本次核验材料中拆出同口径网络现金利润。若新机房利用率快速提升，云端资本开支高峰可能先于收入和现金兑现，这是最强反证。

市场分歧在新增收入能否覆盖新增折旧、能源和融资成本。缺少同一截点可复核的远期估值和一致预期，不能据此宣称芯片便宜或云厂商被高估。直接多芯片空云同时承担不同的产品周期与市场敏感度，两只半导体 ETF 也未核成分权重和净因子暴露。暂不做配对或付费押注财报跳空，先看下一家云厂商对现金转化的解释。

## 8. 中国股指与公司专题

**本周小盘相对修复，周五成交重心仍在下跌股。** 下表收益以百分比列示，顺序均为 1、3、5、20 个交易日，指数和固定 2612 合约均收盘比收盘。11 月 13 日取当日 2612 合约，未拼接 2611。成交、持仓、日变化单位手，跨期为 2701 减 2612，单位点。[现货](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet) · [11 日分月](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_derivatives/part-001.json) · [10 日](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_history/part-040.json) · [8 日](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_history/part-038.json) · [4 日](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_history/part-036.json) · [11 月 13 日](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_history/part-021.json)

| 组合 | 现货收益 | 2612 收益 | 2612 成交／持仓 | 近月／四个合约合计持仓日变动 | 跨期 |
|---|---|---|---:|---:|---:|
| 上证50／IH | −0.83、−0.74、−0.82、+0.88 | −0.77、−0.46、−0.23、+2.18 | 36,480／49,883 | −4,967／−4,223 | −26.0 |
| 沪深300／IF | −0.68、−0.60、−0.40、−0.66 | −0.63、−0.34、+0.32、+0.63 | 71,132／114,681 | −11,429／−9,523 | −30.6 |
| 中证500／IC | −1.14、−0.56、+1.12、+0.33 | −0.81、−0.23、+2.04、+1.77 | 102,292／119,002 | −17,793／−21,589 | −67.8 |
| 中证1000／IM | −0.84、−0.63、+1.09、−3.48 | −0.46、−0.48、+1.93、−2.14 | 223,143／210,159 | −26,947／−27,378 | −58.2 |

IM2612 基差一日从 −17.10 回到 +6.69 点，四个合约合计持仓 531,633 手，其余三个合约合计少了 431 手。即便有移仓，单靠转仓解释不了总降幅。到期收敛、空头回补和多头退出可以同时发生。[权益仓基差](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_basis_spread/trade_date=2026-12-11/part-dd61aaa7b756f433821c.parquet) · [前日实盘](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-10/part-e20c1d6e6dd14afe9e30.parquet)。[10 日会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/cffex_member_positions/trade_date=2026-12-10/part-64e79858337aa9ca0e6e.parquet)只有当日 15 个合约的多空各前二十席位，11 日缺有效榜单，无法从持仓还原机构净买卖。

[12 月和 1 月期权样本](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_radar/part-001.json)，每个品种每个到期 14 份，合计 84 份。结算字段全为 0，实际均采用收盘价。按购沽平价推算远期，假设年化利率 1.5%，用 Black-76 反推，81 份有有效 IV。对照第 2 章，1 月 15 日 HO、IO、MO 平值 IV 为 13.13%、17.44%、33.20%。25 Delta 同侧绝对偏差上限 0.05，1 月 MO 的 5,700 沽与 6,500 购分别为 −0.262 和 +0.275，沽比购贵 5.01 个波动率点。HO 同口径仅贵 0.17 个点。IO 沽绝对 Delta 0.302，越界不报；12 月三组都缺合格双翼。[IO 与部分 HO](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_derivatives/part-001.json) · [HO 与 MO](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_derivatives/part-002.json) · [MO 续片](https://github.com/farfromexact/China-Commodities-Engine/blob/151b434e8e142d865e34f15e789ff87530f1fdcc/data/chat/index_derivatives/part-003.json) · [权益仓到期覆盖](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/analysis/option_expiries/trade_date=2026-12-11/part-f7545b8f966e47d04e97.parquet)。十二月 MO 样本绝对 Gamma 峰在 6,200，[权益仓分执行价双边持仓合计](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/options_surface/trade_date=2026-12-11/part-9672d5aadd23240ee740.parquet)最高却在 6,500。指标和范围不同，两者都不能用来预言做市商买卖。若波动回落，即使指数小涨，短期买购也可能被时间和 IV 损耗抵消。

[周五逐股](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/stock_daily/trade_date=2026-12-11/part-13707f4bb00f6ea0f982.parquet)与[一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/sector_rotation/trade_date=2026-12-11/part-07801c2b84985b03bc15.parquet)显示，31 个行业 20 涨，但电子、计算机、通信三组 952 家占成交 40.99%，其中上涨股只占该组金额 17.48%。其余股票对应 50.91%，刚过半。这是集中度分解，不能当作三行业拖累指数的点数。人民币略弱，国债偏强，回购稳定，均没有直接证实股票新增资金。[10 日 35 只 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/etf_flow/trade_date=2026-12-10/part-c1f342987e91011d44f7.parquet)较[9 日](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/etf_flow/trade_date=2026-12-09/part-9c6e685fe2971eaffc4e.parquet)有 23 只份额增加、11 只减少、1 只不变。依[权益仓的份额单位与折算说明](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/wind_market_pack_20261201/quality_report.md)，用份额变化乘当日未复权净值，样本净创设估算 43.59 亿元。同期[融资买入减偿还](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/margin_financing/trade_date=2026-12-10/part-7ebd1d1969c86c550555.parquet)约 67.17 亿元。全 A 快照 5,583 家，融资余额有值 3,896 家，实际查询家数未填。[11 日两类仍待确认](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/chat/radar_screen.json)，不能借用前一天解释周五。

### 同属计算机，市场给出了相反的价格

数据仓全量筛选，本轮核对原始行值。按[同批筛选明细](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/chat/radar_stock_candidates.json)，5,583 家剔除 4 家停牌，状态、有效收益及正成交均合格的 5,579 家中，2,925 涨、2,479 跌、175 平。5,218 家可同时和当日申万一级、总市值五分位比较。12 月 7—11 日五日复合收益可算、此前五个交易日均有有效成交且当日不低于 1 亿元的可比池为 2,628 家。日收益同时高出或低于两组等权中位数至少 5 个百分点的分别为 99 和 67 家，各取成交额最大者。历史窗口起点见[4 日原件](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/stock_daily/trade_date=2026-12-04/part-101f1f568377acbaff2c.parquet)。

| 公司 | 11 日收盘及五日 | 日涨跌 | 相对行业／市值组，百分点 | 成交额／前五日均额倍数 |
|---|---|---:|---:|---:|
| [电科网安 002268](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/chat/stock_rows/02.csv#L91) | 24.58 元，+45.36% | +5.04% | +6.15／+5.53 | 31.88 亿元／1.10 |
| [华胜天成 600410](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/chat/stock_rows/05.csv#L422) | 25.34 元，−7.85% | −8.95% | −7.84／−8.46 | 132.25 亿元／1.21 |

**电科网安的溢价要靠新业务从试验转向收款。** [12 月 10 日异常波动公告](https://static.cninfo.com.cn/finalpage/2026-12-10/1225717006.PDF)在周五前已经披露，抗量子密码新业务尚无收入。按 9 日股价 22.51 元、公司披露静态市盈率 330.06 倍不变的盈利分母，周五约 360 倍，不能用行业热度替代兑现。[10 月 30 日三季报](https://disc.static.szse.cn/disc/disk03/finalpage/2026-10-30/8c9e86c0-f14f-444a-ba96-579504ef93b1.PDF)显示，前三季营收 6.46 亿元，毛利从 3.32 亿降到 2.42 亿，归母亏损 2.13 亿，扣非亏损 2.32 亿。毛利减少约 0.90 亿，其他费用、损益和归属项目合计抵回约 0.90 亿，归母净利同比只改善约 62 万元。经营现金流由 −2.63 亿降至 −5.41 亿，收款多 0.25 亿、采购多付 2.80 亿，其余净流出多 0.22 亿。扣除长期资产购建 0.46 亿后净流出约 5.87 亿。备货若转交付会改善回款，若验收拖延就继续占款。等待披露可计量订单、毛利与回款，不追涨，也不因静态倍数高直接做空。

**华胜天成的下跌也不能单凭亏损解释。** [10 月 30 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-30/1225643798.PDF)显示前三季收入 38.33 亿，毛利由 3.76 亿增至 4.25 亿。归母由盈利 3.58 亿转亏 2.59 亿，其中合并资产减值损失约 5.39 亿，公司解释涉及子公司持有的 GDYN。毛利增量约 0.49 亿，归母减少 6.18 亿，两者之间约 −6.66 亿包含减值、投资、税和少数股东等影响，减值不能直接按税后归母全额扣除。单季扣非净利 0.78 亿而归母为 −0.14 亿。前三季经营现金由 −1.64 亿升至 4.31 亿，销售收款多 6.06 亿，采购多付 0.33 亿，其他净贡献约 0.23 亿，扣购建 2.36 亿后约余 1.95 亿。公司称算力项目回款改善，但单次回款不代表持续利润。[11 月 28 日披露](https://big5.sse.com.cn/site/cht/www.sse.com.cn/disclosure/listedinfo/announcement/c/new/2026-11-28/600410_20261128_ZYOS.pdf#page=3)还区分了从华为采购与向其供货。周五市值约 277.85 亿，约为前三季收入的 7.25 倍，未年化。若后续回款持续且经常利润转正，会推翻悲观解释。若资本开支和应收重新吞噬现金，估值仍脆弱。

两家公司都缺少可把量价、产品组合、汇率及套保逐项映射到新增利润的披露。只核了上述公司与相关公告，没有足够证据证明某一公告直接导致周五异动。行业 ETF 会稀释公司兑现差异，股指更难代表两家相反的现金轨迹；独立个股均暂不入榜。

## 9. 未来24小时／7天风险与下一窗口地图

**先看周末信息是否推翻供应预期，再看周一承接和周二现金流指引。** 时间均为北京时间，固定日程以主办机构为准。

| 时间 | 风险来源 | 对本期判断的影响 |
|---|---|---|
| 至 13 日 08:52 | 海湾运输与政策突变，无确定发布时间 | 实际断运会同时伤害油空与风险资产反弹。只有政治表态不继续加码 |
| 14 日 09:00／09:30 起 | [商品时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)、[上交所日历](https://www.sse.com.cn/disclosure/dealinstruc/closed/c/c_20251222_10802510.shtml)与[期指时段](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/bk/kj/jyxl_3494/202302/P020230306506944640628.pdf#page=29) | [上证50、科创50各换 5 只样本，11 日收市后生效](https://big5.sse.com.cn/site/cht/www.sse.com.cn/market/sseindex/diclosure/c/c_20261127_10839235.shtml)。避免把被动调仓当长期资金，收盘再用全 A 验证 |
| 15 日 06:00 | [甲骨文 12 月 7 日公告](https://investor.oracle.com/investor-news/news-details/2026/Oracle-Sets-the-Date-for-its-Second-Quarter-Fiscal-Year-2027-Earnings-Announcement/)，美国中部 14 日 16:00 电话会 | 若合同增长有预付款及回款配合，缓释现金压力。若融资先增、收入继续推迟，降低科技反弹预期 |
| 15 日 10:00／21:30 | [统计局 11 月经济数据](https://www.stats.gov.cn/sj/fbrc/bnxxfb/)、[美国劳工统计局 11 月 PPI](https://www.bls.gov/schedule/2026/12_sched_list.htm) | 国内终端销售能否跟上生产决定权重股承接。美国若非能源价格仍强，油跌不足以扭转紧缩预期 |
| 15 日美东结算日／17 日美东公告日 | [美国财政部拍卖日历](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf)，北京时间当日晚至次日凌晨重点复核 | 看长端是否独立走弱，区分供给与通胀冲击，不预设拍卖结果 |
| 16 日 23:30 | [EIA 常规发布](https://www.eia.gov/petroleum/supply/weekly/schedule.php) | 成品去库且炼厂高开工会削弱原油偏空论据 |
| 17—18 日／18 日 15:00 | [日本央行议息](https://www.boj.or.jp/en/mopo/mpmsche_minu/m_ref/mref250731a.pdf)，结果时刻不预设；[国内 2612 期指到期](https://github.com/farfromexact/China-Equity-Engine/blob/3c3277ce10b4d2d309a6f58fdba57e71c6d53327/data/futures_daily/trade_date=2026-12-11/part-3253cf59e2c864dac02f.parquet) | 日元快速升值会冲击套息。近月升贴水与未平仓量容易受交割干扰，跨期交易不抢最后收敛 |

## 10. 最终行动四行

A. 继续空仓，当前股指未获足够成交支持，油价也没有给出宽裕的追空空间。  
B. 榜1 IF2701 仅在周一现货与成交共同确认、周二数据后回试守稳时考虑做多，按第 5 章退出。  
C. 先看 15 日甲骨文现金承诺与美国价格数据，再看信用利差能否回到 365 bp 内。  
D. 回避直接追空 SC2702、在交割周押注 IM 近月升水持续，以及用无收入题材替代公司盈利。
