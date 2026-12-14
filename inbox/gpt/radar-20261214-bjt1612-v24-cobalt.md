<!-- radar:global -->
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

<!-- radar:commodities -->
# 商品 Radar｜油价跌得快，欧线运价涨得够不够？

北京时间信息截点 2026-12-14 16:12。[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/manifest.json) `fc6079cf0f6858b3ae165259a50b0b01cf962d8c`。采用 12 月 14 日收盘批次，公开资料于北京时间 16:13–16:26 检索，限截点前已发布的观测。合约价格均按国内交易所原报价，持仓按手。

## 1. 一句话结论

**继续空仓。** 原油近端仍有溢价，欧线盘后涨价也未证明期货高估。等 21 日第二期指数，再按次日 EC2612 买一价重估，成本吃掉余量就放弃。

## 2. 数据质量与覆盖数表

| 范围 | 实际可见数据 | 能回答的问题 |
|---|---|---|
| [日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/radar_screen.json)与[跨月明细](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/commodity_context.json) | 14 日 15:00，16:09:21 汇编。77 个品种，806 个合约 | 同月结算价可比较。主力换月 5 个，近次月组合变更 16 个，不直接拼曲线 |
| [前一交易日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/snapshots/2026-12-11.json)及[字段复核](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/field_quality/part-001.json) | 11 日快照于 12 日补核，806 个合约逐一对齐，无新增退出，14 日昨结全部吻合 | 上一批 31 处差异分属商品期权 19 处、股指期货 12 处。14 日日终结算尚待下一交易日印证 |
| [最近夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-001.json) | 11 日晚至 12 日凌晨，归 14 日。806 份中 526 份有夜间交易记录，280 份无夜间交易，主力有记录 55/77 | 取最后有成交的完整五分钟线，不能代替交易所正式夜收，缺持仓时不推断方向 |
| [仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-019.json)、[现货代理](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-020.json)与[市场状态](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-001.json) | 各有 76 个品种的仓单、代理记录，历史窗口覆盖 20 个交易日 | 仓单按各品种 Wind 原单位比较。现货地区、等级、交割地和税费未齐，不用代理价做可交割基差 |
| [商品期权](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_index/part-001.json) | 14 日 16:04 批次，64 个品种，458 份抽样合约 | 只能比较局部波动率，分母和报价时间见第 8 章 |

外部的船后结算、周度库存和旬度流通价都比期货慢。以下分别标出观察期，尤其不把 15:05 才可见的数字塞进 15:00 的定价。

## 3. 商品仪表盘

[77 品种初筛](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/radar_screen.json)有 13 涨、56 跌、8 平。剔除主力无成交的 JR、PM、RI、WH、ZC 后，按仓库分类，能源与化工组含集运，25 个里 23 个结算下跌，中位 −3.85%。其余 47 个里 33 个跌，中位 −0.43%。改用同合约收盘对前收，分别为 22 个和 26 个下跌，中位 −2.32% 和 −0.21%。**能化领跌经得住换口径，跌幅大小却不能直接用于追空。**

表中价格为收盘／结算，收益是当前准确月份结算对昨结和对 7 日结算，持仓变化为主力／全月。取自[郑商所](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/report/part-017.json)、[化工](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/report/part-018.json)、[大商所与广期所](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/report/part-019.json)、[上期所与能源中心](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/report/part-020.json)及[逐月对照](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/commodity_context.json)。除原油元/桶、沪金元/克、集运指数点外，价格单位为元/吨。

| 品种与月份 | 收／结 | 日变 | 五日 | 持仓变化，手 |
|---|---:|---:|---:|---:|
| [原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-005.json) | 546.4 / 544.7 | −5.02% | −6.84% | +6306 / +4759 |
| [对二甲苯 PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-009.json) | 7744 / 7774 | −4.89% | −3.67% | +33349 / +30028 |
| [乙二醇 EG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-006.json) | 4671 / 4731 | −4.79% | −5.57% | +27549 / +27685 |
| [甲醇 MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-009.json) | 3002 / 3043 | −4.73% | −0.23% | +91990 / −46762 |
| [精对苯二甲酸 TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-011.json) | 5660 / 5714 | −4.19% | −2.02% | +8574 / −84468 |
| [铁矿石 I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-006.json) | 619 / 625.5 | −2.04% | −3.84% | +52682 / +61436 |
| [螺纹钢 RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-003.json) | 2938 / 2950 | −1.07% | −2.80% | +140823 / +108893 |
| [沪铜 CU2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-002.json) | 91020 / 91640 | −1.27% | −1.87% | +4242 / +24960 |
| [沪金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-001.json) | 799.68 / 800.18 | −0.50% | −0.36% | +1751 / +8057 |
| [碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-011.json) | 85060 / 84800 | +4.28% | +1.31% | +4541 / −18377 |
| [多晶硅 PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-011.json) | 32330 / 32200 | +2.84% | +3.45% | +2483 / −104 |
| [豆粕 M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-007.json) | 2877 / 2895 | −0.82% | −0.07% | +83041 / +65574 |
| [集运欧线 EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-004.json) | 3609 / 3601.5 | +1.69% | +8.74% | −1182 / −97 |

跌幅最大的 15 个全在能化组，主力增仓 7 个，但各月合计增仓只有原油、PX、乙二醇和纯苯 4 个。全表有 26 个品种主力与总持仓变化反号。乙二醇新主力增加 27,549 手，旧主力 EG2701 减少 25,715 手，其余月份合计仍增 25,851 手。甲醇 MA701 则减 143,588 手。两者都不能只读主力。

另有 16 个品种结算与收盘收益异号。[黄金](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-001.json)相对前收 789.66 涨 1.27%，相对前结 804.22 跌 0.50%。EC2701 对[前收](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/snapshots/2026-12-11.json) 3636 跌 0.74%，与表中的上涨并不矛盾。

## 4. 当前供需与合约定价的分歧

### 欧线提价很大，下一周需要兑现多少？

[EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-004.json) 15:00 收 2876、结 2881，成交 109 手、持仓 1,134 手。[上海航运交易研究所（筹）当期欧线指数](https://www.sse.net.cn/index/singleIndex?indexType=scfis)为 2497，周增 10.1%。按[6 月 18 日 V5.0 编制规则](https://www.sse.net.cn/cninfo/notice/index/202606/P020260618663282893229.pdf#page=9)，周一 15:05 发布，采上周实际离港航次的船后结算价。本期对应 7–13 日，不能用来解释 15 日才生效的提价，也无法按已知 2497 的条件卖在旧收盘价。

[最后交易日为 28 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/contract_meta/part-005.json)。按[发布日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)及[上期能源交割细则第 218 条](https://www.shfe.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)，正常交割取 14、21、28 日三期算术平均。以 2876 倒算，后两期平均须为 **(3×2876−2497)÷2 = 3065.5**，高于首期 22.77%；用结算价算是 3073。若后两期周增相同，每周须约增 14.48%。这只是交割等价门槛，里面没有剥离流动性和风险溢价。

最强反证来自船司。[MSC 11 月 11 日价表](https://www.msc.com/ja/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-nwc-mediterranean-and-black-sea)与[11 月 25 日新价表](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-north-europe-mediterranean-and-black-sea)显示，远东至北欧 20 英尺和 40 英尺普通箱报价从 3,220/4,600 美元升至 3,920/5,600 美元，均一次性上调 21.74%。新价 15 日生效，21 日样本只部分覆盖，28 日才覆盖完整一周。

单一船司多港报价不能直接换算上海结算指数。仅作压力检验，若一次涨幅完全传导并维持，后两期均为 3039.83，交割映射 2858.88，旧收只剩 17.12 点毛差。若第二期到该水平，第三期再涨 1.69% 即吃掉毛差。反过来，[马士基 11 月 16 日公布的航线调整](https://www.maersk.com/news/articles/2026/11/16/structural-changes-ae1-ae2-ae3-gemini-trans-suez)要分批实施，靠泊安排无法证明交割前可售舱位已增加。

### 中国原油跌了，最紧的月份却相对更强

[SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-005.json)前收 558.2、前结 573.5。[12 日 02:30 最后五分钟线](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-020.json)为 547.6，较两者分别低 1.90% 和 4.52%。14 日收 546.4，相对周五前收只跌 2.11%。全程 11.8 元跌幅已有 10.6 元、约 90% 在夜段完成。夜段 66 根记录成交 62,533 手，没有可用持仓序列。

对比[前收和前结](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/snapshots/2026-12-11.json)、[夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-020.json)与[日盘三个月份](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-005.json)，01 减 02、02 减 03 两个相邻价差揭示了不同的交付压力。按前收、夜末、今收，前者 11→12.2→16.4，后者 4.3→4.1→4.0 元/桶。改按前结到今结，前者 11.8→13.5，后者 7.3→4.2。01 减仓 2,773 手，02 增 6,306 手，20 个月合计 55,213→59,972 手。近端溢价只在最前段加强，单押普遍短缺和追空整个曲线都缺证据。

## 5. 产业链图

**原油、炼化与聚酯。** [IEA 12 月 11 日月报](https://www.iea.org/reports/oil-market-report-december-2026)估算 11 月全球供应环比减少 230 万桶/日。海上库存减少 9,500 万桶，陆上反增 5,700 万桶。货物到岸缓解眼前紧张，却可能减少后续在途供给。[EIA 12 月 9 日周报](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)显示，截至 4 日美国商业原油增 236.1 万桶，战略储备减 338.6 万桶，汽油、馏分油增 441.5 万、589.4 万桶。成品油积压对加工意愿不利。国内 [SC 仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-019.json) 为 3,181,000，较 11 日持平。PX 和 TA 同月都跌，按每吨 PTA 消耗 0.655 吨 PX 的情景，703 结算价差 5714−0.655×7774≈622 元/吨，未扣能源和费用，不能当净利。TA 仓单 15,915→15,255，若继续下降，原料跌价可能先改善加工余量。

**矿石与钢材。** [铁矿与螺纹仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-019.json)分别从 4,800 到 5,100、47,558 到 49,058。两者均降价增仓，矿弱于钢。[国家统计局 14 日 09:30 发布的 12 月上旬流通价](https://www.stats.gov.cn/sj/zxfbhjd/202612/t20261214_1966062.html)中，20 毫米 HRB400E 螺纹 3,129.5 元/吨，较 11 月下旬跌 0.2%。5 月期货反映更远需求，不能把两价相减当同日可交割利润。矿价下行可能减轻钢厂成本，焦炭和成材去库若不配合，钢厂利润未必扩大。

**锂盐、硅料与下游。** [锂盐仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-019.json) 13,098→13,328，主力价涨、全月减仓。[LC2701 对 02](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-011.json) 仍高 1,520 元/吨，[PS2701 对 02](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-016.json)却低 40 元/吨。同一份统计局旬报里，磷酸铁锂跌 0.1%，致密料持平于 41 元/千克。近端补库、减仓反弹均能解释盘面。若锂盐仓单连续下降且五月相对一月走强，再提高中期需求回升的权重。

**豆粕与饲料。** [M2701 对 03](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-014.json)结算高 15 元/吨，5 月又比 3 月低 234 元。同期统计局豆粕旬价涨 1.7% 至 3,215.7 元/吨。近端偏紧与远期供应缓解可以同时出现。若到港、压榨及厂库不能验证宽松，不能把远月折价当作继续做空的理由。不同时间和交割等级的价格仅作方向对照。

## 6. 统一机会榜

按 14 日日盘参考价评估，五项依次为逻辑、赔率、催化、价格、拥挤，上限 25、25、20、15、15。分数只表示研究优先级。

| 候选工具与方向 | 参考价与期限 | 五项评分及总分 | 现价判断与行动 |
|---|---|---|---|
| 集运欧线 EC2612 空 1 手 | 15:00 收 2876，测至 12 月 28 日 | 18/9/17/8/5=57 | 只重估。15:05 后没有同条件成交证据，完全传导后仅余 17.12 点，20 点总摩擦即可吃掉毛差 |

价格与薄量合并为一层，船后结算和船司提价是同一运价机制下的正反证，不重复计算，至多两层、上限 69。三次定盘规则清楚，故逻辑和催化较强。余量可能小于总摩擦，薄量又使退出困难，赔率和拥挤项低。能化方向有共振，SC2702 的夜盘已计入大部分跌幅、近月仍强，继续追空缺乏新的交付依据。其他月份或期权会改变风险来源，不据此提高分数。

## 7. 最多三张完整研究／交易卡

### 欧线 EC2612 空头只保留重估条件

[合约](https://www.shfe.cn/products/futures/index_f/ec_f/standard_ec_f/202605/t20260511_831624.html)每点 50 元，半点一跳，现金交割。下表仅测从旧收持有到交割、未提前止损的假设。总摩擦按 20 点即 1,000 元/手，含开仓费用、资金、交割费和价格偏差的压力预算。实际合同尚未确定，不能把交割情景当作随时可兑现的退出价。

| 后两期路径 | 三期交割映射 | 旧收空 1 手净损益 |
|---|---:|---:|
| 连续两周各涨 10.1% | 2757.69 | +4916 元 |
| 单次提价全传导后持平 | 2858.88 | −144 元 |
| 连续两周各涨 15% | 2890.28 | −1714 元 |
| 连续两周各涨 20% | 3029.69 | −8685 元 |

中间情景依据已排期的一次调价，不假设每周重涨，也不赋概率。总摩擦取 10、20、30 点，净额约 +356、−144、−644 元。[中银国际期货 11 月 24 日公示](https://www.bocifco.com/newsinfo.aspx?cid=7&id=49925)非日内按成交额万分之 24，若提前双边交易且两价均约 2876，仅手续费即 13.80 点；若持至交割，按开仓费加实际交割费另算，不能再加一笔平仓费。

**可观察的下一步。** 21 日 15:05 记第二期为 P₂。22 日连续交易开始后取有一手深度的同步买一 E，成本 C 以点计，末期保本线为 3(E−C)−2497−P₂。若只能假设末期持平，P₂=2800 且 C=20，则 E 必须大于 2719，最少 2719.5；若 E 已掉至 2700，交割映射 2699，运价即使不再涨仍亏 950 元。若还要扛住末期续涨 16% 的主观压力，门槛升至 2868.33，至少 2868.5。固定 E=2700 时，两条要求没有交集。价格每先跌 1 点，末期容许值就少 3 点。

这道门槛只决定是否值得重新研究。第二期延迟、难以约束末期涨幅、深度不够、费用或持仓权限不明、提价兑现超过假设，均取消。没有可靠提前退出和止损路径，当前不建仓。28 日停盘后才知正常第三期，无法看完终值再止损。较活跃的 EC2701 成交 15,454 手，却不含本期交割样本；卖近买远还引入 1 月需求风险。相同等待期内空仓净损益按零，优于承担无法管理的末次定盘。

[9 月 21 日通知](https://www.shfe.com.cn/publicnotice/notice/202609/t20260921_833507.html)与[14 日参数原值](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/contract_meta/part-005.json)对应 20% 板幅、22% 保证金。按结算 2881，名义 144,050 元，22% 约 31,691 元；[临交割规则](https://www.shfe.cn/regulation/ineregulation/businessmethods/riskcontrol/202607/t20260721_832649.html)末日前第二个交易日起最低 30%，等价 43,215 元，需考虑前一日结算追保。以结算为起点，一次、两次同幅不利冲击约损 28,810、63,382 元，未计扩板、流动性消失及交割偏差。保证金不能封顶损失。

## 8. 商品期权专项

[64 组抽样](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_index/part-002.json)逐份统计，458 份中 IV、Delta、Gamma 分别有效 359、446、446；361 份有成交的合约中分别为 359、361、361，成交量未知 0。缺 IV 的两只有量合约为 [PD2702-P-220](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_GFEX_PD/part-001.json) 和 [FU2701P5000](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_SHFE_FU/part-001.json)。[局部平值可用 56 组](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_surface/part-001.json)，全曲面和执行就绪均为零。要求有量、有 IV，双翼绝对 Delta 离 0.25 均不超过 0.02，仅 10 组通过；收紧至 0.01 余 4 组，放宽到 0.025 有 14 组。

[SC2702 美式期权](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_INE_SC/part-001.json) 2027 年 1 月 13 日到期。以标的结算 544.7 就近取 540，认购、认沽 IV 43.12%、42.88%，均值 43.00%，高于[同合约 20 日结算收益年化波动](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/report/part-020.json) 35.37%。C600 Delta 0.2531、P510 为 −0.2741，后者超出 0.02 容差。认购减认沽 −0.11 个波动率百分点只算邻点差。没有同标的第二个可比到期。

540 双买按两腿收盘 30.80 加 24.25 为 55.05 元/桶，结算相加却是 63.35。两腿最后卖价 32.85 和 25.30 的时间分别为 14:59:48 和 14:59:33.5，不能认定可同时成交。若静态以 55.05 支出持至到期，忽略费用，支付为到期标的与 540 的绝对差，保本 484.95 和 595.05。以下改看持有三天。用零利率 Black–76 欧式近似，不计提前行权和对冲，起点 F=546.4、剩 30/365 年、IV 43%，模型 53.64 元/桶。三天后余 27 天，重新估值如下。

| 标的期货 | IV 35% | IV 43% | IV 51% |
|---|---:|---:|---:|
| 530 | 41.40 | 50.53 | 59.70 |
| 546.4 | 41.56 | 50.92 | 60.29 |
| 563 | 45.82 | 54.67 | 63.72 |

平盘同波动约损 2.72 元/桶；跌到 530 同时降波，反而损 12.24 元/桶。实际权利金、费用和美式行权会改变结果。买波动需要更大实现幅度，卖波动则暴露于供应中断跳空，当前都不优于空仓。

相较之下，[LC2705，2027 年 4 月 8 日到期](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_GFEX_LC/part-001.json)的 C102000 与 P75000 为 +0.2447、−0.2456 Delta，IV 41.32% 和 39.17%，差 +2.15 个百分点。成交仅 12 对 436 手。即使双翼符合标准，也推不出全链多头拥挤。

## 9. 下一合法交易窗口风险地图

[交易时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)与[休市安排](https://www.shfe.com.cn/services/calenderandholidays/holiday/)下，14 日 21:00 至 15 日 02:30 为 SC、AU 下一夜盘，归 15 日。[SC2702 到期参数](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/contract_meta/part-006.json)与[6 月 23 日交易所通知](https://www.shfe.com.cn/publicnotice/notice/202606/t20260623_832249.html)对应 14% 板幅、16% 一般保证金，按每桶计算的跌幅不能视作每手损失上限。EC 仅日盘，15 日 08:55 竞价、09:00 连续。此前夜间跌幅已在 14 日日盘体现，不重复计作今晚催化。若夜间油价跳升，同时前两个价差都扩大，应先撤回供给宽松推断。若只有 01 走强，继续区分临近交割与普遍供给问题。

## 10. 未来24小时／7天事件

- **15 日**，北欧新报价生效，询价与实际装船分开看。若可售舱位未显著回升，不能仅凭报价高于旧指数做空。
- **16 日 23:30**，[EIA 常规周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)。若商业油和两类成品油转为同步去库，且中国 02 对 03 溢价恢复，削弱追空依据。若库存继续增加而前端价差同步收窄，才重新研究空头。
- **17 日起**，EC2612 进入最后交易日前第七个交易日的限仓阶段，一般客户单向上限按规则降至 360 手。**21 日 15:05** 核第二次定盘。24 日起再降至 120 手，虽在七天以外，已影响持有选择。若交易所临时调整，以新公告为准。

## 11. 最终行动四行

A. 继续空仓，原油近端结构分化，集运欧线缺少盘后可成交的安全余量。  
B. 等 EC2612 第二次定盘后按第 7 章重估，买一落到压力情景保本线或以下就放弃。  
C. 继续观察 16 日美国成品油库存与 SC 两段月差是否同步。  
D. 回避把主力增仓读成全品种新增空头，也回避仅凭历史波动较低卖出原油期权。

<!-- radar:free -->
# Free Report｜清算所少收了六千万美元，券商能少垫多少？

北京时间信息截点 2026-12-14 16:12。仅用公开原件，未使用行情数据仓。12 月 14 日北京时间 16:13 起检索，按文件发布日期限定信息范围。

假设一家券商向清算所少交 6,000 万美元，自己只少垫 120 万。另一家交给清算所的钱一分没少，却能少垫 3,920 万。两种结果都符合下文假设。区别在于原先可以抵减多少客户准备金，以及整张准备金计算表离零还有多远。

这会改变看待年末美债流动性的方式。清算所公布的净额节省可以很大，交易商愿意增加的报价规模却可能很小。**要判断谁能多接一笔交易，先看保证金在清算所与存款银行之间怎么移动。**

## 年末到底改变了什么

[美国证监会（SEC）2025 年 2 月 25 日延期公告](https://www.sec.gov/newsroom/press-releases/2025-43-sec-extends-compliance-dates-provides-temporary-exemption-rule-related-clearing-us-treasury)与[实施日历](https://www.sec.gov/featured-topics/treasury-clearing-implementation)将合格美债现券和回购的合规日分别定为 2026 年 12 月 31 日和 2027 年 6 月 30 日。[11 月 25 日获批的 FICC 规则第 4–7 页](https://www.sec.gov/files/rules/sro/ficc/2026/34-106992.pdf#page=4)约束净额结算会员提交符合条件的交易，现券范围包括涉及交易商间经纪商和特定经纪交易商对手的交易，另有例外。不能把两类期限合并，也不能假定所有买方年底同时缴款。

实际出资还有第二道约束。按 [SEC 交易与市场部 2025 年 8 月 6 日问答](https://www.sec.gov/rules-regulations/staff-guidance/trading-markets-frequently-asked-questions/frequently-asked-questions-treasury-clearing-rule-15c3-3a)，券商收取客户现金初始保证金，要在客户准备金公式中计入贷项。符合条件的清算保证金可以作为第 15 项借项，抵减在银行隔离存放的金额。

[SEC 2026 年 3 月 18 日批准令第 5 页注 20](https://www.sec.gov/files/rules/sro/ficc/2026/34-105046.pdf#page=5)记录了两种起点。FICC 对部分未隔离的代理清算汇总账户按客户组合净额计量，对受保荐会员及隔离间接参与人按总额计量。逐笔报送交易与合并计量风险可以同时发生。

[11 月 4 日附条件豁免令第 16–18 页](https://www.sec.gov/files/rules/exorders/2026/34-106821.pdf#page=16)允许满足条件的券商在客户汇总账户净额交存时抵减。对符合条件、已由合格机构清算、结算并完成合约更替的客户美债交易，第 15 项取三者最小值，即客户相关保证金实收、清算所要求额和实际交付的合格担保品。清算所仍可按总额或净额计算。清算机构须相应修规，券商须留存记录、执行书面控制并符合其余适用条件。交易提交规则获批，无法单独证明任何券商已享受此项豁免。

## 两条路径不能相加

以下是稳态算例，单位为百万美元。银行隔离资产也可以是合格证券，本例两处均用现金。只看可退现金初始保证金，忽略逐日盯市、证券折价和存款冗余。假定券商采用替代净资本法，满足每日计算条件并选择[借项总额扣减 2% 的规定，SEC 2025 年 6 月 25 日第 3 页](https://www.sec.gov/files/rules/final/2025/34-103320.pdf#page=3)。客户现金 100，其他项目净影响为零。净额要求与实交均假设为 40，这是组合风险抵销情景，豁免本身没有规定降幅。

| 起点或结果 | 客户交来 | 清算所实收 | 第 15 项 | 银行隔离存款 | 两处占用 | 超出客户现金 |
|---|---:|---:|---:|---:|---:|---:|
| A 原来逐户交存，可抵减 | 100 | 100 | 100 | 2 | 102 | 2 |
| B 原来净额交存，券商垫付且不可抵减 | 100 | 40 | 0 | 100 | 140 | 40 |
| C 净额交存，符合豁免 | 100 | 40 | 40 | 60.8 | 100.8 | 0.8 |
| D 在 C 基础上退客户 60 | 40 | 40 | 40 | 0.8 | 40.8 | 0.8 |

A 转 C 时，清算所少收 60，银行隔离存款多出 58.8，净节省 1.2。B 转 C 则少占用 39.2。两条路径代表不同起点。把扣减率改成 3%，相应结果为 1.8 和 38.8。从 C 转 D，客户拿回了 60，券商仍需补足 0.8。买方的流动性改善和券商的资产负债表空间应分别估算。

## 哪类券商受益更大，答案可以反转

[客户准备金公式第 16 项](https://www.govinfo.gov/content/pkg/CFR-2025-title17-vol4/xhtml/CFR-2025-title17-vol4-sec240-15c3-3a.html)只要求存放贷项超过可计借项的差额。设 X 为含上述客户现金在内的全表贷项，减去其他合格借项的 98%，D 为本例第 15 项。银行要求为 **max(0, X − 0.98D)**。比较 A、B、C 时固定 X。

| X | A 两处占用 | B 两处占用 | C 两处占用 | A 转 C 节省 | B 转 C 节省 |
|---:|---:|---:|---:|---:|---:|
| 100 | 102 | 140 | 100.8 | 1.2 | 39.2 |
| 60 | 100 | 100 | 60.8 | 39.2 | 39.2 |
| 2 | 100 | 42 | 40 | 60 | 2 |

**分界在 60。** 当 X 介于 0 与 98，两条路径节省额之差等于 60 减 X。若其他合格借项已接近抵完贷项，原来交总额的券商反而可能释放更多资金。后两行比较全表两处现金占用，不能再把其中任一行单独解释为这批客户可以提走的钱，更不能算作利润或净资本增量。

## 下次询价时该核实什么

对同一券商、同一组合，比较切换前后的第 15 项、银行实际存款和日内最大垫款，再看同期限同规模的可成交报价。如果清算所少收而银行存款几乎等额增加，日终腾出的空间有限。如果清算所追缴先于客户付款，日内峰值可能比日终占用更有约束力，哪怕日终只省 1.2，交易商仍可能愿意报更大的量。

从现券合规日到明年一季度，若原先可抵减且远离零下限的券商也普遍出现峰值融资下降、报价规模扩张，我会提高日内时序的解释权重。目前没有足够的券商配对账单和账户适用比例，不能把示例汇总成全市场资金释放量，也没有依据由此单押年末回购利差收窄。

<!-- radar:china_equity -->
# A 股收盘 Radar｜调样后的第一天，谁在接力？

交易日 2026-12-14，信息截点为北京时间 2026-12-14 16:12。权益仓 [China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_screen.json) `9e8d064b1cacb3febd322cbdfa11f2059f8c2c14`，衍生品交叉核对用商品仓 [China-Commodities-Engine](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/manifest.json) `fc6079cf0f6858b3ae165259a50b0b01cf962d8c`。下文现货、期指均取日盘收盘，基差为期货减现货，单位为指数点。

## 1. 市场判断

**继续空仓。下一次收盘先看中证 500 的留样股和新入股能否一起延续上涨，再考虑 IC2701。** [全 A 有效样本](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)中 3,743/5,578 上涨，中证 500 上涨股占成交额 63.16%，高于中证 1000 的 58.84%。但[中证 500](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)收在 6,522.5034，仍低于 [12 月 8 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-08/part-0eda4559c0fb8e432a75.parquet)的 6,523.3915。[IC2701](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-14/part-477e9274c59dc36b9afa.parquet)收 6,443.6，贴水扩大到 78.9034 点，短期承接仍有疑问。

未来一至五个交易日倾向震荡修复，信心中等。中盘的参与面更好，尚缺连续推进的价格证据。资金方面能确认的是上涨股票分到更多成交，以及 12 月近月减仓被其他月份大量抵消。14 日 ETF 份额、两融和会员榜尚不足以识别新增买家。

## 2. 市场内部发生了什么

[指数收盘与同口径累计涨幅](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)于 16:02:30 前取得，表中涨跌单位为百分比。上涨股成交占比按[实际交易且有有效收益的成分股](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)计算，按个股全天涨跌给整日成交额分类，不代表主动买入金额。

| 指数 | 收盘 | 1日 | 3日 | 5日 | 20日 | 上涨／有效 | 上涨股成交占比 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 上证50 | 2795.67 | −0.14 | −0.99 | −0.94 | +1.05 | 24/50 | 38.40% |
| 沪深300 | 3998.25 | +0.21 | +0.06 | +0.10 | +0.46 | 189/300 | 57.15% |
| 中证500 | 6522.50 | +0.55 | +0.44 | +2.64 | +3.58 | 352/499 | 63.16% |
| 中证1000 | 6173.74 | +0.62 | +0.95 | +3.24 | +0.15 | 658/1000 | 58.84% |
| 科创50 | 1333.12 | −1.10 | −3.47 | +0.36 | +9.84 | 19/50 | 39.44% |

**涨幅扩散了，成交总额却在缩小。** [11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-11/part-28aa17c408dab3471f7b.parquet)至 [14 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)，全 A 成交从 17,247.15 亿降至 14,989.66 亿元，减少 13.09%。上涨股成交从 6,417.21 亿升至 8,930.69 亿元，占比从 37.21% 升至 59.58%。今天另有 1,673 跌、162 平，中位数 +0.666%，与 67.10% 的上涨占比是同一项广度证据。站在 20 日均线上方的有 4,191/5,547，站上 60 日线的只有 1,297/5,486。短期修复的广度远强于中期趋势。

[申万一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/sector_rotation/trade_date=2026-12-14/part-366c3ffa78a8c7e61db8.parquet)有 26/31 上涨，中位 +0.794%，汽车 +2.27%。电子和计算机分别跌 0.65% 和 0.08%，合计约占全 A 成交的 30.23%。扣掉两者与行业缺失股票后仍有 3,085/4,388 上涨。二级行业有 104/124 上涨，另 1 项缺收益。16:03:07 时两级行业合计 155/156 有收益和成交额，换手率缺报，未用来判断拥挤。行业成交占比不等于对指数的点数贡献。

**五日排名对起点很敏感。** [中证 1000 相对沪深 300](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/style_relative_performance/trade_date=2026-12-14/part-7d6545840845c654406c.parquet)一天领先 0.403 个百分点，五天领先 3.132 个百分点，二十天仍落后 0.316 个百分点。去掉 [8 日单日跳涨](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-08/part-0eda4559c0fb8e432a75.parquet)，从当日收盘算到今天，1000 跌 0.021%，500 跌 0.014%，300 跌 0.388%。后四天几乎没有新的 1000 对 500 优势。

### 同一批股票给出的答案

以 [11 日成分标记](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)与 [14 日逐股行情](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)按证券代码取交集，分别算留样和新入样本。固定组内只计有交易、有收益的证券，500 留样 450 只中一只停牌。没有把调样前后的两篮子股票直接相减。

| 当日指数 | 留样上涨／有效 | 新入上涨／有效 | 留样收益中位数 | 新入收益中位数 |
|---|---:|---:|---:|---:|
| 沪深300 | 182/270 | 7/30 | +0.53% | −0.97% |
| 中证500 | 326/449 | 26/50 | +0.86% | +0.25% |
| 中证1000 | 638/900 | 20/100 | +0.82% | −1.16% |

1000 留样上涨数由 401 升至 638。新入股弱会不会只因行业不一样？取当天同时有新入与留样的 23 个一级行业，共 100 只新入和 812 只留样。把各行业留样上涨率按新入家数重新加权，得到 64.78%，实际新入只有 20%，且 23 个行业全低于各自对照。再按前一日行业相同、市值在 0.8 至 1.25 倍内、11 日收盘是否等于当日最高价相同来配对，76 只有可比股，58 只跑输，逐只减去匹配组收益中位数后的差值中位 −1.63 个百分点。对照可重复使用，一天的截面还分不开此前涨幅、调样与被动资金冲击。

[市值分组](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_screen.json)也容易造成误读。总市值最小 1,000 家与中证 1000 当天交集为零，最大 300 家与沪深 300 仅重合 260 家。不能用最小市值组的上涨率替代 IM 的现货依据。

### 逐股异常对盘面的含义

[数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_stock_candidates.json)。八份 CSV 共 5,582 个不重复代码，与广度一致，剔除停牌 4 家；5,578 家有效，361 家缺行业，5,217 家同时有申万一级和市值五分位对照。五日收益按 8–14 日五个交易日连乘，成交倍数对 7–11 日均值。历史齐全且成交至少 1 亿元的双可比样本 2,642 家，单日同时高于或低于两组中位数至少 5 个百分点的分别为 131 和 66 家。

两侧成交额最大的线索恰好都在计算机和最大市值五分位。[常山北明 000158](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/01.csv#L59) 涨 5.71%，高出两组 5.99 和 5.13 个百分点；[华胜天成 600410](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/05.csv#L421) 跌 7.34%，低 7.06 和 7.92 个百分点。二者五日收益分别为 +6.16% 和 −17.59%，当天成交仅为各自前五日均值的 1.12 和 0.88 倍。两家公司早在[12 月 5 日](https://static.cninfo.com.cn/finalpage/2026-12-05/1225708933.PDF)和[12 月 3 日](https://static.cninfo.com.cn/finalpage/2026-12-03/1225704243.PDF)就提示特定合作业务影响有限。分化足以否定“整条算力链一起走强”，不足以确认当天出现新订单。

## 3. 最值得分辨的两种解释

**更有力的解释是卖压缓和后资金重新分布。竞争解释是新买盘正推动趋势启动。** 前者能解释整体缩量、上涨股成交增多和新老样本分化。后者的有力证据是留样股的反弹也出现在大盘，沪深 300 固定 270 只中上涨数从 90 增至 182。检验新增买盘，必须离开涨跌幅本身。

**ETF 和融资还不能给当天背书。** [14 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-14/part-0106a326a19b34bb879b.parquet) 截至 16:04:05，35 只份额、净值均与上期相同，源日未确认，可估净申赎 0 只。[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-10/part-c1f342987e91011d44f7.parquet)至[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)按份额变化乘 11 日净值复算，35 只无异常事件标记的样本估净申购 204.13 亿元，绝对额合计 206.88 亿元。560010.SH 增 21.60 亿份乘 2.564 元，贡献 55.38 亿元，占绝对额 26.77%，余 34 只净增 148.75 亿元。单看跟踪中证 1000 的五只，57.46 亿元中它占 96.39%，其余四只仅 2.07 亿元。全样本有广度，细分样本高度集中。

[14 日两融](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-14/part-e0bbf447bc34f5ebca22.parquet) 沪深北按上期 1,682、1,859、355 家计算，均无可用融资余额。[11 日汇总](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-11/part-3142659cbf4148f23de3.parquet)于今天 16:02:18 补核，3,896 家[连续样本](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet)融资余额 20,617.31 亿元，较上日少 68.94 亿元，买入减偿还与余额变化相差 73 元。另列全市场两融余额 22,267.59 亿元，含融券且范围不同。

**期指近月减仓主要有移仓量级的解释。** [14 日逐月](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)与[11 日修订版](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-11/part-c33289464c7aefec38fb.parquet)按同一合约比较。下表四个月均按 2612、2701、2703、2706 排列，基差来自[期货收盘减指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-14/part-477e9274c59dc36b9afa.parquet)。

| 品种 | 四个月收盘 | 四个月持仓日变，手 | 合计日变 | 四个月基差，点 |
|---|---|---|---:|---|
| IH | 2787.8 / 2765.6 / 2717.6 / 2665.2 | −6295 / +1464 / +2132 / +512 | −2187 | −7.87 / −30.07 / −78.07 / −130.47 |
| IF | 3989.8 / 3958.6 / 3904.4 / 3816.0 | −14573 / +4239 / +5824 / +2912 | −1598 | −8.45 / −39.65 / −93.85 / −182.25 |
| IC | 6513 / 6443.6 / 6329.2 / 6140.2 | −14653 / +4828 / +4496 / +5137 | −192 | −9.50 / −78.90 / −193.30 / −382.30 |
| IM | 6167.6 / 6108 / 5996.4 / 5817.2 | −29814 / +13323 / +9295 / +4904 | −2292 | −6.14 / −65.74 / −177.34 / −356.54 |

IC 后三月增加 14,461 手，抵消近月减仓的 98.69%，IM 同口径为 92.31%。[11 日基差](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-11/part-dbad8ec53d1eb997200f.parquet)至今，IC2701 和 IM2701 分别走弱 12.02、14.23 点。两仓 [16 份合约](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_derivatives/part-001.json)当日收、结、量、仓一致。11 日股指旧结算有 [12 处差异](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/field_quality/part-001.json)，权益版今天 16:04:48 已补核，和 14 日昨结一致，跨日均用收盘。[14 日会员榜未验证](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/manifest.json)，[11 日榜单](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cffex_member_positions/trade_date=2026-12-11/part-477282881eeae894a320.parquet)仅 15 个合约、缺 IH2701。IM2612 多空前二十同现的 16 席净变化 +6,231 手，仍净空 1,639 手，跨月席位与客户不一，不能认定今天空头集中回补。

**指数涨了，看涨期权却跌了。** [11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-11/part-1c182eae40b79bd4e0b0.parquet)至[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-14/part-5a0d81ad0dc14f59da17.parquet)，中证 1000 涨 37.83 点，12 月 18 日到期的 MO2612-C-6200 收盘从 85.2 降至 73.6 点。固定 6200 看涨、看跌 Wind IV 均值由 31.275% 降至 28.62%；[滚动平值](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/option_expiries/trade_date=2026-12-11/part-8427856c9649ee54bb8f.parquet)从 6100 换到 6200，31.98% 降至 [28.62%](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/option_expiries/trade_date=2026-12-14/part-ded9488186ebe96f5fc4.parquet)，1 月平值 30.16%。近月 C6300、P6000 的 Delta 为 +0.2846、−0.2378，距目标不超过 0.05，认购减认沽 IV 为 −1.10 个百分点。容差收紧至 0.03 即缺认购。IO4000、HO2800 平值为 14.50%、10.81%，近月均缺合格双翼，IC 无同标的中金所股指期权。

另一组估计提示谨慎。[相同的 6200 两腿收盘价](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_derivatives/part-003.json)在商品仓按平价远期与实际剩余日历时间计算，[MO 近月平值](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_history/part-047.json)反由[上期](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_history/part-046.json) 33.20% 升至 35.14%，14 日结算两翼缺失。两种模型选腿和时间口径不能拼接，当前更可靠的是固定腿权利金实际下跌。6200 跨式两腿收盘相加 183.8 点，每组 18,380 元，到期结算须低于 6,016.2 或高于 6,383.8 才能覆盖静态权利金，尚未计费。[盘口时钟](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_books/part-002.json)未证同步，不能据此追买波动。

## 4. 下一次怎么验证

**主观察是 12 月 15 日收盘中证 500 的扩散能否持续。** 固定上述 450 只留样和 50 只新入，按同样交易过滤，两组有效上涨率均须超过一半。半数代表多数参与，是本次检验线。若仅留样维持，仍按轮动处理。若留样也失守，取消本轮偏多观察。样本未齐时不判通过。

两项辅助条件是中证 500 收盘高于 8 日的 6,523.3915，以及 IC2701 收盘基差不低于 −78.9034。现货过线同时贴水不再扩大，才值得检查下一窗口的成本。只要有一项缺失或不满足，本次不建仓。IM 的新入样本若恢复过半且 1 月贴水改善，可重评相对强弱，不自动改做 IM。

即使通过，15 日收盘后才知道结果。16 日 09:35 只复核一次同步指数和期货报价。以 [IC2701 在 14 日的低点 6389.8 作止损、高点 6539.6 作目标](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)，往返总成本按 4 点、计划盈亏比至少 1.25，候选买价仅 6444.6–6452.2，且同步现货必须在 (6523.3915, 6531.1034] 内，实际买价减指数不低于 −78.9034。[每点 200 元，每跳 0.2 点](https://www.bocifco.com/newsinfo.aspx?cid=4&id=42644)。上限买入参考计划损失 13,280 元，目标净收益 16,680 元，先到目标或止损即退出，若 16 日收盘留样上涨未过半，下一可交易时点退出，最迟 17 日 14:55 退出。报价异步、跳过区间、成本上升破坏赔率或无法按条件退出，均放弃新仓。跳空可令实际损失更大。当前尚未进入验证窗口。
