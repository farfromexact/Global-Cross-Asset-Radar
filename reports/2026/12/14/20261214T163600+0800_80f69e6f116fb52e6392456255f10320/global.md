# 全球跨资产 Radar｜风险资产有反弹，追价还差多少空间？

北京时间信息截点 2026-12-14 16:12。权益仓 [China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_screen.json) `9e8d064b1cacb3febd322cbdfa11f2059f8c2c14`，商品仓 [China-Commodities-Engine](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/manifest.json) `fc6079cf0f6858b3ae165259a50b0b01cf962d8c`。公开原件于北京时间 12 月 14 日 16:13–16:29 检索，按实际公开日期和可见时刻截断。下文海外日变取当地上一交易日，周变取五个交易日，百分点与基点分别标注。

## 1. 结论

**继续空仓。未来两个交易日，先判断中国中盘股的反弹能否越过 12 月 8 日收盘，并传到次月期货。** [中证 500](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)五日涨 2.64%，但剔除[第一天](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-08/part-0eda4559c0fb8e432a75.parquet)之后四天几乎原地踏步。[IC2701 收盘](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-14/part-477e9274c59dc36b9afa.parquet)贴水反而扩大。海外科技回暖、原油下跌提供了有利背景，未能证明风险偏好已经全面转强。

基准判断是局部修复，确信度中等。只保留 IC2701 做多的条件研究。15 日收盘若新老两组股票都过半上涨、指数站回 6523.3915 上方且贴水不扩大，16 日再看价格。缺一项或修复过快导致赔率不足就取消。最迟 17 日退出，不把短线判断拖到 12 月股指交割日。

## 2. 全球仪表盘

### 折现率下来了，美元仍高于一周前

美国数据以 12 月 11 日为终点。2 年和 10 年与 [Wind 11 日源值](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cross_asset/trade_date=2026-12-11/part-3a021ccb52f8515a5a5d.parquet)相符，11 日其余期限取[Kitalpha 转录的美财政部曲线](https://dwkitalpha.com/markets/yield-curve/)和[实际利率转录](https://dwkitalpha.com/markets/inflation-linked/10-year-real)，前日及前周与[美联储 11 日发布的 H.15](https://www.federalreserve.gov/releases/h15/)核对。名义减实际仅作通胀补偿近似。

| 指标 | 最新 | 日变 | 周变 | 读取含义 |
|---|---:|---:|---:|---|
| 美债 2 年 | 4.74% | −4bp | −5bp | 短端降幅有限 |
| 5 年 | 4.73% | −5bp | −12bp | 腹部周内修复 |
| 10 年 | 4.88% | −5bp | −13bp | 日、周驱动有别 |
| 30 年 | 5.26% | −4bp | −11bp | 仍有较高长端补偿 |
| 30 减 2 年 | 52bp | 0bp | −6bp | 10 减 2 年为 14bp |
| 10 年实际 | 2.79% | −1bp | −11bp | 周内折现压力缓和 |
| 10 年名实差 | 2.09% | −4bp | −2bp | 周五名义利率下行主要来自这一项 |

[美联储 12 月 9 日](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)加息 25bp 至 4%–4.25%，[经济预测](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)给出的 2027 年末联邦基金利率中位为 4.6%。这是官员判断。没有本截点同口径的隔夜指数掉期与期限溢价拆分，不能把长端下行全部归于降息押注。国债交收也会占用中介资金。

### 股票与信用尚未给出同一个信号

[12 月 4 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cross_asset/trade_date=2026-12-04/part-df355d7908d6d8c01bba.parquet)、[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cross_asset/trade_date=2026-12-10/part-11e212759a6f80b3aab3.parquet)、[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cross_asset/trade_date=2026-12-11/part-3a021ccb52f8515a5a5d.parquet)为可比源日。11 日数据于 12 日 10:37 取得，归入 14 日 A 股可见集。日韩用 [14 日 16:04:37 已取收盘](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cross_asset/trade_date=2026-12-14/part-47647ea3b766e275b0cf.parquet)，周基准为[7 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cross_asset/trade_date=2026-12-07/part-1fdbfe1dc4d0b2aba2e0.parquet)。其余海外市场未使用下一个美股交易日价格。

| 市场及源日 | 当前 | 日变 | 周变 | 对判断的影响 |
|---|---:|---:|---:|---|
| 美元指数 11 日 | 105.4948 | −0.17% | +0.52% | 一天回落未扭转周强 |
| [欧元兑美元](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html) 11 日 | 1.0820 | −0.32% | +0.18% | 参考时点不同于纽约收盘 |
| [美元兑日元交叉价](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-jpy.en.html) 11 日 | 161.20 | +0.002% | +0.09% | 174.42 除以 1.0820，防日本政策意外 |
| 美元兑离岸人民币 11 日 | 6.6859 | +0.04% | +0.30% | 人民币略弱，进口成本下降打折 |
| 标普 500／[纳斯达克 100](https://indexes.nasdaqomx.com/Index/overview/NDX) 11 日 | 7066.17 / 26312.85 | +0.28% / +1.28% | −3.16% / −2.17% | 周五集中在科技 |
| [日经 225](https://indexes.nikkei.co.jp/nkave/archives/data?list=225)／[韩国综合](https://www.yna.co.kr/view/AKR20261214127900008) 14 日 | 58683.56 / 5131.24 | +1.94% / +1.32% | −1.58% / −1.78% | 韩国按 Wind 与韩联社核对 |
| WTI／纽约黄金连续 11 日 | 76.95 美元/桶 / 3753.4 美元/盎司 | −5.43% / +1.30% | −7.37% / −1.75% | 油的跌幅远超其他风险品 |
| 纽约铜连续 11 日 | 5.4885 美元/磅 | −0.29% | −3.31% | 周期品没有普遍确认 |
| [VIX 11 日](https://www.cboe.com/tradable-products/vix/) | 23.25 | −2.98 点 | +1.58 点 | 恐慌减轻，周内仍上升 |
| [MOVE 11 日，二手历史](https://www.investing.com/indices/ice-bofaml-move-historical-data) | 87.59 | +1.50 点 | −2.84 点 | 债券日波动压力上升 |
| [美国高收益债 OAS，10 日](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) | 376bp | +11bp | 较 4 日 +21bp | 滞后一天，未证实信用跟随 |

VIX 在权益仓 11 日重复了 [10 日的 26.23](https://fred.stlouisfed.org/series/VIXCLS)，本处取 Cboe 11 日正式值。美元指数与欧元参考价的取样时刻不同。美元短端高位可能支持持有收益，但缺同期远期点与融资报价，无法把静态利差换算为净套息。未核得同窗美国全市场广度和杠杆资金净调整，不能由指数差额推断仓位。

### 中国权益、国债与回购

[股指现货](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)、[各月期指](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)和[期权期限表](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/option_expiries/trade_date=2026-12-14/part-ded9488186ebe96f5fc4.parquet)均为 14 日。期指取 2612，基差为期货收盘减现货，IV 为 Wind 现货就近平值双腿均值。国债取 [2703 收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/treasury_futures/part-001.json)，与 [11 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/treasury_futures/snapshots/2026-12-11.json)及 [7 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/treasury_futures/snapshots/2026-12-07.json)同月收盘比，变动单位是百元净价点。

| 工具 | 收盘 | 日变 | 五日变 | 基差／解释 |
|---|---:|---:|---:|---|
| 上证50 / IH | 2795.67 / 2787.8 | 现货 −0.14% | −0.94% | −7.87，HO2800 IV 10.81% |
| 沪深300 / IF | 3998.25 / 3989.8 | +0.21% | +0.10% | −8.45，IO4000 IV 14.50% |
| 中证500 / IC | 6522.50 / 6513.0 | +0.55% | +2.64% | −9.50，无同标的中金所期权 |
| 中证1000 / IM | 6173.74 / 6167.6 | +0.62% | +3.24% | −6.14，MO6200 IV 28.62% |
| TS2703 | 102.872 | +0.024 | +0.088 | 短端跟涨 |
| TF2703 | 107.240 | +0.055 | +0.235 | 五年期走强 |
| T2703 | 110.665 | +0.085 | +0.345 | 十年期同向 |
| TL2703 | 119.830 | +0.340 | +1.190 | 长端价格弹性较高 |

[11 日银行间日加权](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/funding/part-001.json)的隔夜、7 天、14 天 DR 为 1.2423%、1.2778%、1.2897%，R 为 1.2512%、1.3152%、1.3713%，R 减 DR 分别 0.89、3.74、8.16bp，日变 −1.19、−0.15、+2.71bp。与[7 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/funding/snapshots/2026-12-07.json)比，14 天分层从 4.71 扩至 8.16bp，同期 TL2703 涨 0.85 点。[14 日 15:30 交易所五分钟末价](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/funding_intraday/part-001.json)沪为 1.030%、1.275%、1.295%，深为 1.015%、1.250%、1.285%，不能替代当天银行间加权或央行投放。

TL 各月总持仓 231,477 手，少 1,523 手，拆开却是共同 03、06 增 2,007 手、2612 退出 3,905 手、2709 新增 375 手。03 减 06 收盘价差 0.25 缩至 0.15，按结算均为 0.17。缺少最便宜可交割券、转换因子和每基点价值，不能由净价直接推断曲线斜率，也不据此给股指配一手长债。

## 3. 当前定价与关键分歧

**第一，股票反弹是否有信用支持。** 美债十年实际利率一周降 11bp，纳指和黄金仍周跌，美元反升。周五单日名义收益率下行 5bp 中约 4bp 来自通胀补偿，不能把科技反弹全归于实际利率。即使剔除二手实际利率，标普周跌、滞后信用走宽与波动率分化仍在。若下一批可比高收益利差回到 9 日的 365bp 或更低、标普跟上科技，才提高外部风险偏好修复的权重。若实际利率回到 2.90% 附近或信用继续走宽，先撤去这层支持。

**第二，低油价是通胀缓解还是需求压力。** [中国 77 品种](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/radar_screen.json)中 56 个结算下跌，跌幅前 15 全属能化，但[各月持仓合计](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/commodity_context.json)只有 4 个增加。上海原油 [SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-005.json) 从前收 558.2 至 546.4 元/桶，[周六 02:30 夜盘末值](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-020.json)已到 547.6。01 对 02 收盘升水从 11 扩至 16.4，02 对 03 却从 4.3 缩至 4.0。[外盘分月二手报价](https://whittakertec.com/futures/crude-oil/)中 11 日 WTI 1 月、2 月为 77.20、76.55 美元/桶，近月仍高 0.65，连续合约不能替代这对报价。

[EIA 12 月 9 日](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)显示 4 日当周商业原油多 236.1 万桶，计入战略储备反少 102.5 万桶，汽油和馏分油库存增加。8 日[美湾汽油](https://www.eia.gov/dnav/pet/hist/EER_EPMRU_PF4_RGC_DPGD.htm)、[柴油](https://www.eia.gov/dnav/pet/hist/EER_EPD2DXL0_PF4_RGC_DPGD.htm)、[库欣原油](https://www.eia.gov/dnav/pet/hist/RWTCD.htm)按三桶油产两桶汽油一桶柴油，毛裂解代理为 (2×2.479+3.217)×14−84.21=30.24 美元/桶，较 1 日少 6.25。跨地区且未扣运费、加工费，早于 11 日下跌。[IEA 11 日月报](https://www.iea.org/reports/oil-market-report-december-2026)估算 11 月海上库存少 9,500 万桶而陆上多 5,700 万桶。眼前到货和后续运输风险可以共存。若油价再跌并伴随信用走阔，需求担忧可能压过通胀缓解对股票的好处。

## 4. 统一机会榜

以 14 日收盘为参考。逻辑、赔率、催化、价格、拥挤上限分别为 25、25、20、15、15。只比较下一个验证窗口至 17 日的研究价值。分数不表示胜率。

| 候选工具与方向 | 参考价与期限 | 五项评分及总分 | 当前吸引力与行动 |
|---|---|---|---|
| 中证500期货 IC2701 做多一手 | 6443.6，验证后至 17 日 | 19/15/13/10/8=65 | 参与面较整齐，价格尚未确认，等第 5 章 |
| 中证1000期货 IM2701 做多一手 | 6108.0，同一退出日 | 16/12/13/9/7=57 | 新入股偏弱，贴水扩大更快，不追 |

[500 的上涨股占成交额 63.16%，1000 为 58.84%](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)。两者同受调样后价格发现和近月到期影响，催化给相同分数。IC 的当日高低区间提供较好的计划赔率，且留样和新入同向。两者都因总成交下降、资金未确认和贴水走弱扣分。商品单边无法单独验证通胀交易，黄金与科技共受实际利率冲击，均未形成更有把握的跨资产组合。

## 5. 最多三张完整研究／交易卡

### IC2701 做多一手，等一次有价格约束的确认

[14 日 IC2701](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)成交 15,512 手、持仓 27,430 手，日内 6389.8–6539.6，结算 6438.6，2027 年 1 月 15 日到期。用次月避开本周五的 2612 到期，仍承担换月与贴水风险。[合约每点 200 元、每跳 0.2 点](https://www.bocifco.com/newsinfo.aspx?cid=4&id=42644)。上沿和下沿只是当日实际交易区间，作为两日内重测的技术情景。没有假定一定回到高点。

| 时点 | 必须同时成立的条件 |
|---|---|
| 15 日收盘数据齐后 | 锁定 [11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和 [14 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)成员，500 留样 450 只、新入 50 只中，分别按当日有交易有收益者计算，上涨均须过半。现货 S 高于 6523.3915，期货收盘减 S 不低于 −78.9034 |
| 16 日 09:35 | 仅复核一次交易所同步指数和次月有效卖一，要求一手以上、同秒可核，仍满足现货与基差两条件。按实际可买价 E 重算。异步、超价、缺字段或信号未确认均取消 |
| 持有与退出 | 只研究一手限价，不隔夜挂单。成交后核实际基差，偏离即按可成交价退出。买一先触 6389.8 止损、先至 6539.6 止盈，未触则 17 日 14:55 退出。16 日收盘留样上涨未过半则下一可交易时点提前退出，路径以先发生者为准 |

假设整段往返成本 4 点即 800 元，其中手续费及可能平今加收预算 400 元、滑点 360 元、保证金资金成本 40 元。它是压力假设，临场须按实际费率和深度重算。按净收益至少为计划损失的 1.25 倍，(6539.6−E−4)/(E−6389.8+4) ≥ 1.25，得 E ≤ 6452.3778。又因 E=S+基差，E>6444.4881。取整后只剩 **6444.6–6452.2** 共 39 档，且 S 必须在 **(6523.3915, 6531.1034]**，每一档另须 E≥S−78.9034。限价只能保证上限，买到更低也可能代表基差已破坏。

锁住当前现货，任何价都不能通过。锁住当前基差仍有交集，例如 S=6526、E=6449、基差 −77。若直接恢复到 [11 日基差 −66.8816](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-11/part-dbad8ec53d1eb997200f.parquet)，指数过线就要求 E>6456.5099，**反弹越顺，这一笔越可能买不到**。放弃追价。若成本变 6 点，上限降到 6450.2；12 点无解。现阶段未来窗口未到，不能认定触发。

| 假设买价 | 先到目标净损益 | 时间退出在 6443.6 | 先到止损净损益 |
|---|---:|---:|---:|
| 6443.6，旧收静态比较 | +18400 元 | −800 元 | −11560 元 |
| 6444.6，可行下沿 | +18200 元 | −1000 元 | −11760 元 |
| 6452.2，可行上沿 | +16680 元 | −2520 元 | −13280 元 |

盈亏平衡是 E+4。若 6449 买入，现货从 6526 涨到 6536，基差从 −77 扩至 −89，期货反落到 6447，净亏 1,200 元。当前四日横盘与贴水走扩，使时间退出比无条件重测高点更值得防范。若在同一窗口以 [IM2701](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)旧收 6108 测试其日高 6194.4、低 6044.8，同 4 点成本和 200 元/点，净额 +16,480／−13,440 元，盈亏比仅 1.23。两手名义不同，比较一手计划损失相近的情景，不能当同风险对冲。空仓相对损益按零，不承担共同跳空。

按[中金财富期货 12 月 10 日示例](https://www.ciccfutures.com.cn/bzjjzdtb/93713.jhtml)的 15% 保证金和 10% 板幅作压力，6452.2 对应名义约 129.04 万元、保证金约 19.36 万元。以今日结算为冲击锚，若从计划上沿遇一、两个连续 10% 下跌，未计费用损失约 13.15 万、24.74 万元。未来实际限价基准和经纪要求会变，停板、隔夜跳空与追保会突破计划止损。当期费率、保证金或报价条件未核就不执行。

## 6. 黄金专题

**周五有美元走弱的支持，一周尺度却看不到持续买盘。** [黄金连续合约](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cross_asset/trade_date=2026-12-11/part-3a021ccb52f8515a5a5d.parquet)从 [10 日 3705.4](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cross_asset/trade_date=2026-12-10/part-11e212759a6f80b3aab3.parquet)反弹到 3753.4 美元/盎司，仍低于 [4 日 3820.1](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cross_asset/trade_date=2026-12-04/part-df355d7908d6d8c01bba.parquet)。实际利率周降并未带来金价周涨。若美元转弱后仍过不了 3820.1，避险买盘解释不足；若美元继续走强且黄金跌破 3705.4，取消短线追多设想。连续价只作观察线。

[世界黄金协会 12 月 3 日](https://www.gold.org/goldhub/gold-focus/2026/12/central-bank-gold-buying-marches-october)统计 10 月央行净购 40 吨，[12 月 8 日 ETF 报告](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)显示 11 月实物黄金 ETF 反流出 16 亿美元、少 21 吨至 4,254 吨。期间和主体不同。[CFTC 8 日持仓、11 日发布](https://www.cftc.gov/dea/futures/deacmxlf.htm)标准黄金期货非商业多 210,058、空 49,798，净多 160,260 手，周增 9,022 手，未平仓 352,525 手。已有多头使再遇实际利率上行时更脆弱。

[GVZ 10 日 30.90](https://fred.stlouisfed.org/series/GVZCLS)不能给三至六个月看涨价差定价。同期可比期权净支出外部检索未获得可靠数据，暂不定腿。微型黄金期货没有时间损耗但承受双向跳空；金与长债看涨组合可能同时受实际利率上行打击。反向做空也有运输和避险风险。等价格与 ETF 流向相互验证。

## 7. AI专题

**英伟达经营现金翻倍，经营现金与净利润之比却从 74.43% 略降至 73.91%，云厂商新增经营现金还没有填满新建投入。** 下表取各自刚公布的单季，同公司同比，单位百万美元。两家报告期错开，不能当作同一订单的收付款。

| 公司与期末 | 收入，上年→本期 | 营业利润 | 经营现金流 | 购建支出 | 扣后现金 |
|---|---:|---:|---:|---:|---:|
| [英伟达，10 月 25 日，11 月 17 日披露](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx) | 57006→115844 | 36010→77520 | 23750→48253 | 1637→4422 | 22089→43777 |
| [微软，9 月 30 日，10 月 28 日披露](https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast) | 77673→92279 | 37961→45915 | 45057→58000 | 19394→39367 | 25663→18633 |

英伟达购建含无形资产，按公司定义再扣相关本金 24→54。净利增加 33,377，应收、存货分别多占 12,469、3,325，应付改善 4,647，其余净增 2,273，合计经营现金增 24,503。GAAP 毛利率 73.4% 升至 74.8%。下季收入指引中点 130,000，不含中国数据中心计算收入。若费用 11,000，毛利率 71.5%，营业利润约 81,950；跌到约 68.09% 才会降到本季水平。收入、毛利率和营运资本要分开检验。

[12 月 11 日股价转录](https://stockanalysis.com/stocks/nvda/history/) 127.53 美元，以当季稀释加权股数 24,186 百万股近似，季度自由现金流机械年化收益率 5.68%。若买入股权 15,696 减卖出 2,253 的净投入也每季持续，余下现金年化仅 3.93%。只要重复约 46%，这一现金率就低于 4.88% 的美债十年收益率。股权换来了资产，不能把它当费用或直接认定为客户融资。该比较只检验再投资对现金余量的敏感性，未给股票风险和增长定价。

微软 Azure 增长 48%，商业 Microsoft 365 云收入增 17%。经营现金增 12,943，购建支出却多 19,973，差 7,030，简式自由现金流降 27.4%。设备、网络、电力和数据中心先占用资本，软件付费与云利用率决定回收。对二线设备及网络商，订单增速还要经过交付、验收和回款，缺独立权重和同口径现金流时不构造两只 ETF 的多空。下一验证是甲骨文现金回款及美光量价，若上游预期下修、云端回款也放缓，就要从估值压力改判为盈利风险。

## 8. 中国股指与公司专题

**选 IC 的依据在参与面，不能仅凭五日动量选 IM。** [全 A 广度](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)为 3743 涨、1673 跌、162 平，有效 5578 家，总成交 14,989.66 亿元，较[上个交易日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-11/part-28aa17c408dab3471f7b.parquet)少 13.09%。[一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/sector_rotation/trade_date=2026-12-14/part-366c3ffa78a8c7e61db8.parquet) 26/31 上涨，汽车涨 2.27%，电子与计算机下跌，合计占全市场成交约三成。[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和 [14 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)成分对齐，500 留样 326/449、新入 26/50 上涨；1000 留样 638/900、新入仅 20/100。后者按新入股行业分布重权留样仍应有 64.78% 的上涨率，行业构成解释不了差距。市值最小 1,000 家与中证 1000 零重合。

下表以 [14 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_history/part-047.json)对照 [11 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_history/part-046.json)、[9 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_history/part-044.json)、[7 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_history/part-041.json)、[11 月 16 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_history/part-022.json)，期指固定 2612。[现货](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)与期货均为收盘累计变化，单位 %；成交和持仓为当日四个月合计，跨月为 2701 收盘减 2612。

| 品种 | 现货 1、3、5、20 日 | 期货 1、3、5、20 日 | 成交／持仓，手 | 总持仓日变 | 跨月点数 |
|---|---|---|---:|---:|---:|
| IH | −0.14 / −0.99 / −0.94 / +1.05 | −0.19 / −0.78 / −0.56 / +1.66 | 47696 / 105807 | −2187 | −22.2 |
| IF | +0.21 / +0.06 / +0.10 / +0.46 | +0.21 / +0.38 / +0.40 / +1.29 | 110375 / 297864 | −1598 | −31.2 |
| IC | +0.55 / +0.44 / +2.64 / +3.58 | +0.39 / +0.59 / +2.91 / +4.74 | 162138 / 296129 | −192 | −69.4 |
| IM | +0.62 / +0.95 / +3.24 / +0.15 | +0.41 / +1.03 / +3.47 / +1.03 | 350169 / 529341 | −2292 | −59.6 |

[两仓 16 份合约](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_derivatives/part-001.json)当日收、结、量、仓一致，基差率先把小数转百分数。11 日[旧股指结算有 12 项差异](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/field_quality/part-001.json)，[权益 16:04:48 修订版](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-11/part-c33289464c7aefec38fb.parquet)已与今昨结对齐，保留同收比较。IC2612、IM2612 减 14,653、29,814 手，后续三月分别增 14,461、27,522 手。仅从移仓规模不能判断多空。[14 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-14/part-0106a326a19b34bb879b.parquet)可估申赎 0/35，前一日[样本净申购估算](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet) 204.13 亿元，其中 1000 五只的 57.46 亿元有 96.39% 来自 560010。[两融](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-14/part-e0bbf447bc34f5ebca22.parquet)当天待披露，最近[11 日 3896 家](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-11/part-3142659cbf4148f23de3.parquet)融资余额减少 68.94 亿元。资金、人民币和回购均未给出新的强确认。

[权益期权面](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-14/part-5a0d81ad0dc14f59da17.parquet)与[商品逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_derivatives/part-003.json)交集同一收盘价，却不能合并 IV。MO2612 固定 6200 双腿 Wind 均值从[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-11/part-1c182eae40b79bd4e0b0.parquet) 31.275% 到 28.62%；现货最近平值从 6100 换到 6200，31.98% 到 28.62%。[商品模型](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_radar/part-001.json)两日均按收盘分开估计，滚动平值 33.20% 到 35.14%，当日远期 6162.94、余 4/365 年、假设利率 1.5%，结算双翼不可用。1 月商品选 6100 得 31.65%，Wind 选 6200 得 30.16%。差额不能跨模型套利。

[商品模型逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_derivatives/part-003.json) 12 月 C6300、P6000 的 Delta 为 +0.2843、−0.2381，按 ±0.05，认购减认沽为 −1.25 个波动率百分点，双翼平均减平值为 +1.18；上期双翼不齐，不引用跨日偏斜变化。6200 是该 14 腿样本的绝对 Gamma 峰，样本持仓沽购比 0.65，而[权益 90 腿](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/option_expiries/trade_date=2026-12-14/part-ded9488186ebe96f5fc4.parquet)为 0.74，均不能识别做市商净方向。再按[同一现货历史](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_history/part-022.json)计算，20 日对数收益样本标准差乘以 √252 为 48.48%，近五日仅 27.09%，剔除 4 个绝对对数收益大于 4% 的交易日后为 28.48%。删去大波动只作敏感性检验，无法据此预测下一周，IV 低于 20 日历史值也不够支持买波动。近月看涨 6200 从 85.2 跌到 73.6，标的上涨仍可损失权利金。IC 没有同指数期权，换成 MO 会引入新股分组差异和波动率风险。跨期同样混入交割、分红与对冲需求，优先等单腿价格。

### 同行业的两端为什么不构成配对交易

[数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_stock_candidates.json)。16:03:02 前取得 5582 行，八份明细逐股去重，停牌剔除 4 家。5578 家有正成交及收益，5217 家行业、市值均可比。以当日申万一级及总市值五分位的等权中位数为对照，要求 8–14 日五日复合收益、7–11 日成交均值齐备、当日成交至少 1 亿元。2642 家过筛，单日相对两组同超 +5 或同低于 −5 个百分点的有 131、66 家。各取成交额最大者，均为计算机、最高市值组，两组基准 −0.2841%、+0.5755%。

[常山北明 000158](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/01.csv#L59) 收 25.18 元，成交 103.82 亿元，日涨 5.71%，高于行业与市值组 5.99、5.13 个百分点。五日涨 6.16%，成交为前五日均值 1.12 倍。[10 月 28 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-28/1225628746.PDF)显示，前三季度收入 53.07 亿元、毛利 6.27 亿元，毛利率 11.12% 升至 11.81%，归母 −1.55 亿元、扣非 −1.67 亿元。经营现金 −17.55 亿元，同比少 6.78 亿元，其中销售收现少 10.90 亿，采购少付 2.00 亿，其余净抵 2.12 亿，公司解释主要是订单预收减少。扣购建现金后约 −18.62 亿，较同期 −20.84 亿改善来自购建支出下降。[半年报](https://static.cninfo.com.cn/finalpage/2026-08-29/1225529718.PDF)扣除后，单三季度经营现金约 −4.18 亿，归母 −0.41 亿。

[12 月 5 日公告](https://static.cninfo.com.cn/finalpage/2026-12-05/1225708933.PDF)称前三季昇腾服务器采购占总采购 2.30%。仅将公告所引 4 日行业滚动市盈率 57.60 倍当历史情景，14 日市值 402.53 亿要对应全年归母 6.99 亿，四季度需约 8.54 亿，已超过前三季全部毛利。四季度验收可能集中，仍须同时看到回款和利润兑现。该倍数不代表实时公允价值。

[华胜天成 600410](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/05.csv#L421) 收 23.48 元，成交 98.42 亿元，日跌 7.34%，低于两组 7.06、7.92 个百分点。五日跌 17.59%，成交仅为前五日均值 0.88 倍。[10 月 30 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-30/1225643798.PDF)显示，前三季收入 38.33 亿元、毛利 4.25 亿，毛利率 11.86% 降至 11.09%。合并净亏 3.50 亿，扣少数股东净亏 0.91 亿后归母 −2.59 亿、扣非 −2.19 亿，投资减值不能全额加回归母。经营现金 +4.31 亿，同比多 5.95 亿，其中销售收现多 6.06 亿，其他净减约 0.11 亿；扣购建后余 1.95 亿。单季经营现金 +1.96 亿，扣非 +0.78 亿含激励成本调整，非经常损益约 −0.93 亿使归母仍为 −0.14 亿。[12 月 3 日公告](https://static.cninfo.com.cn/finalpage/2026-12-03/1225704243.PDF)称特定智算服务器直接采购不足千万元、供货不足百万元，不能代表全部算力业务。

两份公告都早于今天。涨得多的一家回款更弱，跌得多的一家现金改善但有投资资产重估风险。反做也受验收季节性、融券和一次性损益制约。行业 ETF 会同时稀释两种差异。下一次看年报的项目回款、毛利与减值，两个直接股票均不入榜。

## 9. 未来24小时／7天风险与下一窗口地图

- 今晚 21:00 [国内原油、黄金夜盘](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)，22:30 [纽约常规交易](https://www.nyse.com/trade/hours-calendars)开始。15 日 06:00 [甲骨文业绩会](https://investor.oracle.com/events-and-presentations/event-details/2026/Q2-FY27-Earnings/default.aspx)检验云订单与现金投入。若回款落后于资本承诺，不能把上游订单直接外推为全行业收益。
- 15 日 09:30 为[中金所日盘](https://www.citicsf.com/e-futures/content/000509/819778)下一窗口。14 日美东短券拍卖，15 日 3、10、30 年券交收，17 日为 20 年与 5 年 TIPS [暂定公告日](https://home.treasury.gov/system/files/221/Tentative-Auction-Schedule.pdf)，留意融资压力与实际利率同升。
- 15 日 21:30 [美国 PPI](https://www.bls.gov/schedule/2026/12_sched_list.htm)，16 日 23:30 [EIA 周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)。若上游价格压力再起，或能源去库伴随美元上行，下调反弹延续的判断。
- 17 日 21:15 [欧洲央行决议](https://www.ecb.europa.eu/press/calendars/weekly/html/index.en.html)，18 日 05:30 [美光业绩会](https://investors.micron.com/news/press-release/2026/Micron-Technology-to-Report-Fiscal-First-Quarter-Results-on-December-17-2026/default.aspx)，[日本央行 17–18 日开会](https://www.boj.or.jp/mopo/mpmsche_minu/m_ref/mref250731a.pdf)，结果时刻未定。日元急升可能引发套息平仓。18 日国内 2612 到期。若信用与美元同时收紧，IC、科技和黄金可能共同受损，不把三者当独立风险预算。

## 10. 最终行动四行

A. 继续空仓，四日指数停滞且次月贴水扩大。  
B. 等 IC2701 在 15 日通过参与面、指数和基差复核，16 日只按第 5 章价格交集复评。  
C. 继续观察美国信用利差是否回到 365bp 或更低，以及云厂商现金回款能否跟上扩建。  
D. 回避追 IM2701、凭波动率模型差异买跨式，或同时叠加科技和黄金的实际利率风险。

