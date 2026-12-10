# 全球跨资产 Radar｜加息后美债走强，A 股反弹还差多少才算收复？

北京时间信息截点 **2026-12-10 15:44**。本期锁定 [GPT 规则 a8dfaba](https://github.com/farfromexact/AI-prompt-repository/blob/a8dfaba78a5194d745082ee456cfcee55c90b38f/compiled/human_readable/radar_run.md)、[权益仓 d855f8f](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/chat/radar_screen.json) 与 [商品及衍生品仓 522acac](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/radar_screen.json)。中国用 10 日收盘，美股用纽约 9 日收盘，海外公开资料在北京时间 15:46 至 15:57 回查，仅纳入截点前已发布内容。

## 1. 结论

**继续空仓，等 12 月 11 日收盘再决定是否做多中证1000股指期货 IM2701。** 对未来一至三个交易日，我倾向反弹还有空间，但延续性只有中低把握。按 [9 日逐股行情](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/stock_daily/trade_date=2026-12-09/part-1c40504f6cb0a5351487.parquet)与 [10 日逐股行情](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/stock_daily/trade_date=2026-12-10/part-cb055d91dbd41d0d6d92.parquet)配对，12 月 9 日收跌的 4,463 只里，今天 3,932 只上涨，真正收复跌幅并转正的只有 1,615 只。明收至少 2,232 只转正，且 [IM2701 收复今天高点 6,225.4](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_daily/trade_date=2026-12-10/part-1874862556efb2370b8a.parquet)、基差恢复至[昨天约 −71.12 点](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_basis_spread/trade_date=2026-12-09/part-0cbe90f1733651602be6.parquet)或以上，才考虑下个交易日回踩短多。未过关就取消本次入场计划。

[美联储 12 月 9 日声明](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)加息 25 基点至 4.00%–4.25%。[同期预测](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)把 2027 年末政策利率中位数由 4.1% 提到 4.6%，但[路透当日收盘报道](https://www.reuters.com/world/china/global-markets-global-markets-2026-12-09/)显示美债收益率回落，美股收平。这个组合削弱了因加息直接做空风险资产的理由。它仍解释不了为什么 A 股午后新增头寸时，小盘期货反而比现货更弱。

## 2. 全球仪表盘

**美债长端反弹，美元没有普遍升值。宏观压力缓解可以支撑估值，但还缺信用和股票内部的同步确认。**

美债用纽约 12 月 9 日固定期限曲线，与 8 日、2 日比较。美国财政部[名义](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202612&type=daily_treasury_yield_curve)与[实际](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202612&type=daily_treasury_real_yield_curve)网页在本次读取中只显示加载框。9 日取 [Helious 的财政部曲线转录](https://helious.io/rates)及 [Portfolio Terminal 的实际利率序列](https://portfolio-terminal.com/markets/10-year-tips-real-yield)，历史基准由 [美联储 9 日 H.15，数据至 8 日](https://www.federalreserve.gov/releases/h15/)和 [FRED 实际利率](https://fred.stlouisfed.org/series/DFII10)核对。路透纽约尾盘十年券为 4.931%，交易时点和插值口径有别。

| 美债期限 | 9 日年率或利差 | 一日变化 | 五个交易日变化 | 读法 |
|---|---:|---:|---:|---|
| 2 年 | 4.78% | −5 bp | −8 bp | 仍高于当前政策区间上沿 53 bp |
| 5 年 | 4.78% | −7 bp | −13 bp | 中段跟涨 |
| 10 年 | 4.92% | −9 bp | −15 bp | 久期资产贴现压力下降 |
| 30 年 | 5.31% | −7 bp | −11 bp | 长端供给考验仍在 |
| 10 年实际 | 2.81% | −7 bp | −10 bp | 解释名义日降幅的大部分 |
| 10 年通胀补偿近似值 | 2.11% | −2 bp | −5 bp | 名义减实际，含流动性和风险补偿 |
| 10 年减 2 年 | 14 bp | −4 bp | −7 bp | 长端下行更多 |
| 30 年减 2 年 | 53 bp | −2 bp | −3 bp | 曲线仍正斜率 |

[美联储三因子期限溢价模型的可读快照](https://fred.stlouisfed.org/graph/?g=1CtyM)中，11 月 20 日为 0.8888%，不能拿来分解议息日的 9 bp。按[财政部 11 月再融资声明](https://home.treasury.gov/news/press-releases/sb0678/)、[拍卖日程](https://home.treasury.gov/system/files/221/Tentative-Auction-Schedule.pdf#page=1)与 [12 月融资表](https://home.treasury.gov/system/files/221/TBACRecommendedFinancingTableByRefundingQuarter-11042026.pdf#page=1)，10 年和 30 年续发分开进行。[拍卖结果汇编](https://saferate.com/treasury/auctions/)显示 8 日 390 亿美元 10 年券最高中标收益率 4.977%，10 日还有 220 亿美元 30 年券，长端有独立于政策利率的供给风险。

| 市场 | 截点前观察 | 日变动与比较 | 主要含义 |
|---|---|---|---|
| [新华社 10 日转引的纽约 9 日尾市](https://m.thepaper.cn/newsDetail_forward_34664895) | 美元指数 104.654，欧元兑美元 1.0881，美元兑日元 161.17 | 美元指数 −0.09%，另两对前值 1.0864、160.80 | 美元兑日元仍强，缺同期远期点，套息净收益和头寸规模均未确认 |
| [财联社 10 日 05:59](https://cj.sina.com.cn/articles/view/2868676035/aafc85c3020020f2d) | 美元兑离岸人民币 6.6744 | 人民币升 5 点 | 中国输入性成本缺少当晚汇率放大的证据 |
| [9 日美联社](https://apnews.com/article/462bbf048c25bf89daa57e629a7ef3ca)与 [Nasdaq 经 FRED 发布](https://fred.stlouisfed.org/series/NASDAQCOM) | 标普500 7,258.07，纳综 24,063.38，罗素2000 2,734.85 | +0.01%、+0.16%、约 +0.7%。标普较[2 日](https://fred.stlouisfed.org/series/SP500)仍低 1.93% | 标普盘中跌约 1.4% 后收回，不能拿盘中低点代表日终 |
| [MOVE 历史行情](https://ca.investing.com/indices/ice-bofaml-move-historical-data)、[VIX](https://fred.stlouisfed.org/series/VIXCLS)及[美高收益债利差](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) | 9 日 MOVE 88.74，8 日 VIX 21.83、信用利差 360 bp | MOVE 日降 5.10%、2 日为 89.43。后两者日降 1.43 点、3 bp，均高于 2 日的 18.21、348 bp | 信用与股波数据早一日，未验证会后全面平静 |
| [路透 9 日原油](https://www.reuters.com/business/energy/oil-edges-lower-us-crude-fuel-inventories-rise-2026-12-09/)与[黄金](https://www.reuters.com/world/india/gold-subdued-us-fed-rate-decision-looms-2026-12-09/) | 布伦特 89.70、WTI 82.01 美元/桶，现货金 16:13 美东 3,834.65 美元/盎司 | 油分别 −1.16%、−0.34%，现货金 +2.1%，美黄金 2 月期货结算 3,801.8、+0.1% | 黄金现货时点和期货结算不同，价差不能直接当期限结构 |
| [中国 10 日日终曲线](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-016.json) | 原油 SC2702 收 581.5、结 580.7 元/桶，黄金 AU2702 收 814.50、结 814.42 元/克 | 结对前结 +0.19%、+0.47%。同合约五日[油](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-012.json) −5.33%、[金](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-013.json) +3.68% | 周内方向分化，通胀交易难以解释两者 |

中国股指按 [现货收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/index_daily/trade_date=2026-12-10/part-e317fad50c468efc0208.parquet)、[中金所期指 16 个合约](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/index_derivatives/part-001.json)及[前日](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_daily/trade_date=2026-12-09/part-3910d764813358ab4ac8.parquet)计算。基差均为期货收盘减指数收盘，跨期为 2701 减 2612，单位为点。实际利率和国债期货净价的量纲不同。

| 现货与代码 | 收盘及日涨幅 | 2612 收盘 / 基差 | 2701 收盘 / 跨期 | 四个月成交 / 持仓 / 日增，手 |
|---|---:|---:|---:|---:|
| 上证50 IH | 2,822.84，−0.03% | 2,814.6 / −8.24 | 2,788.4 / −26.2 | 51,840 / 112,217 / +9,455 |
| 沪深300 IF | 4,016.95，+0.53% | 4,006.6 / −10.35 | 3,978.2 / −28.4 | 125,874 / 308,985 / +16,276 |
| 中证500 IC | 6,561.45，+1.04% | 6,541.0 / −20.45 | 6,470.4 / −70.6 | 209,700 / 317,910 / +24,503 |
| 中证1000 IM | 6,188.10，+1.18% | 6,171.0 / −17.10 | 6,109.6 / −61.4 | 429,978 / 559,011 / +33,434 |

[近月期权样本](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/index_radar/part-001.json)的上证50 HO、沪深300 IO、中证1000 MO 平值隐波分别为 12.85%、16.91%、35.29%。IM 相对 IH 的价格弹性和持仓增长不能直接等同于更有吸引力的多头赔率。

[国债期货 10 日收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/treasury_futures/part-001.json)按每百元面值较前结算的净价变化，二年 TS2703 为 102.820（+0.022），五年 TF2703 为 107.120（+0.060），十年 T2703 为 110.515（+0.110），三十年 TL2703 为 119.260（+0.490）。四者同涨，久期不同，缺最便宜可交割券与 DV01，不能按点数判断收益率曲线陡平。

[9 日银行间加权利率](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/funding/part-001.json) DR001、DR007、R007 分别为 1.2394%、1.2753%、1.3063%，日变 +0.19、−0.73、−0.29 bp，五日 +0.50、−2.12、−2.25 bp。七天非银可参与的广口径与存款类利差约 3.10 bp。[10 日 15:20 交易所五分钟末值](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/funding_intraday/part-001.json)上海 GC001、GC007 为 1.335%、1.305%，深圳隔夜 1.340%。只能说未观察到跨市场一致的资金骤紧，不能从这里推算央行投放或权益增量资金。

## 3. 当前定价与关键分歧

**第一处分歧是美国加息对亚洲风险偏好的约束。** 预测表中，明年核心 PCE 从 2.5% 调至 2.7%，实际增长从 2.4% 调至 2.5%。较高的名义利率并未伴随大幅下修增长。2 年美债高于当前政策区间，说明持有短债已能获得一部分利率补偿。两年券覆盖多个政策期，没有同期限隔夜指数掉期报价，不能把价差机械换算为加息次数。若 CPI 后实际利率反弹、美元对人民币也明显走强，中国成长股的折现率和进口成本会同时承压。反过来，若实际利率继续下降但信用利差扩大、美股小盘转弱，应把解释从通胀缓和改为增长风险。

**第二处分歧更直接。小盘现货上涨时，持有至 1 月的风险仍有人愿意折价转让。** [IM 半小时行情](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_intraday_30m/trade_date=2026-12-10/part-edc7bb0ae2089ce740e5.parquet)与[同刻中证1000](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/analysis/index_intraday_30m/trade_date=2026-12-10/part-9738445c1fbe7a40ff05.parquet)显示，11:30 到 15:00，IM2701 跌 90.4 点，现货跌 75.09 点，贴水从 63.18 扩至 78.50 点。四个月份合计持仓从 517,524 增至 559,011 手，午后净增 41,487 手。期货买卖双方同时开仓才会增加总持仓，无法确定谁是主动方。方向多头可能确实接住了套保盘，若如此，下一次广度扩散应伴随贴水收窄。单看持仓增加就买入，等于提前假定承接成功。

**油价暂时不支持再做一笔通胀加速交易。** [美国能源信息署 12 月 9 日发布的 4 日当周数据](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm)显示，商业原油与汽油库存分别增加 236.1 万和 441.5 万桶，日产原油上升 12.7 万桶；[炼厂投料](https://www.eia.gov/dnav/pet/pet_pnp_wiup_dcu_nus_w.htm)仅增 3.7 万桶/日。库存增加有供应原因。若汽油销售跟不上加工，裂解利润先收窄，才可能压低原油需求。同日裂解利润与运费的外部检索未获得可靠数据。[国内 1 月相对 2 月](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-016.json)结算升水从 10.4 降到 10.0 元/桶，仍保留近端紧张补偿。若运输受阻再推高升水，外盘库存的利空会被削弱。[国内 77 个品种](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/radar_screen.json)仅 16 个五日结算上涨，暂不把一天的 45 个上涨合约当全球再通胀信号。

## 4. 统一机会榜

**只有等现货修复后买入股指这一种表达入榜。** 分数评估条件成立后的研究价值，不代表胜率。空仓是当前首选。

| 排名 | 工具与方向 | 10 日 15:00 参考 / 条件价 | 持有期 | 逻辑 | 赔率 | 催化 | 价格 | 拥挤 | 总分 | 行动 |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | 做多中证1000期货 IM2701 一手 | 6,109.6 / 6,225.4 点 | 1–3 个交易日 | 18 | 16 | 14 | 10 | 8 | 66 | 等收盘确认和回踩 |

广度有明确分母、下一次验证只隔一个交易日，因此逻辑和催化分较高。代价在于确认比当前参考价高 115.8 点，且日内回吐与贴水扩大限制赔率、价格和拥挤三项。假设从今天收盘直接买，先回到当日低点 6,004.6 的风险为 105 点，回到高点仅 115.8 点，按下节成本净赚 22,760 元对净亏 21,400 元，约 1.06 倍，缺乏追入理由。

黄金的全球资金证据有时滞，油的交付区域不同，AI 个股还承受披露风险。甲醇的[三月](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-008.json)对[五月升水](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/futures/part-009.json)可反映国内供应预期，[隆众资讯 9 日港存，经东方财富刊发](https://finance.eastmoney.com/a/202612093951069522.html)却显示华东累库，不宜拿它表达全球总需求。上述选择均不如 IM 的同一批股票、同一合约容易验证。若同时持有国内周期品和小盘股，人民币走弱与融资条件收紧可能令两者一起亏损。

## 5. 最多三张完整研究／交易卡

### IM2701 条件多头

收益来源是修复从率先回升的股票扩散至原先下跌的多数股票，辅以贴水收敛。**只要两者仍背离，空仓就比押注基差自行修复更好。** 一月合约避开 [12 月 18 日近月到期](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/index_derivatives/part-001.json)，但当日成交仅 30,102 手，远低于 IM2612 的 242,252 手。真实滑点可能超过下表假设。

| 决策项 | 一手方案 |
|---|---|
| 验证日 | 11 日收盘第 1 章三项同时满足。固定 4,463 只中无有效数据者不算成功，缺失足以改变门槛时不启动。过半是研究判据，未经回测校准。 |
| 顺序 | 仅 14 日有效。价格先在 6,225.4 上方，再回踩该位，首根触及该位的完整 15 分钟线收回其上，随后限价 6,225.4 等再成交。未回踩、已失守或跳空远离均放弃。 |
| 失效 | 入场后触及 6,109.6 计划离场。若收盘复核发现下跌组转正数又不足半数，或贴水超过 78.50 点，则下一可交易时段退出，价格止损优先。 |
| 止盈与时间 | 以高低差 6,225.4 − 6,004.6 = 220.8 点投射，目标 6,446.2。目标仅作上行情景，最迟 16 日尾盘平仓，不跨到期、不滚动。 |
| 占用与摩擦 | [合约表，期货公司留档](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf#page=1)每点 200 元，最小变动 0.2 点，名义 124.508 万元，约定最低保证金 8% 对应 99,606.4 元。[12 月 9 日合约参数转录](https://chinaexchangecirculars.com/zh/parameters/cffex/im/)显示 IM2701 为 12%，对应 149,409.6 元。按[中金财富期货 7 日表](https://www.ciccfutures.com.cn/bzjjzdtb/93700.jhtml)的 15% 假设占用 186,762 元，实际费率、限仓和保证金须交易前重核。 |

按非平今每手往返费用假设 80 元、合计滑点 1.2 点即 240 元、三日资金及杂费预留 80 元，基准总成本 400 元。退出净额为（退出点位 − 6,225.4）× 200 − 400。按上述 9 日参数，平今费率为万分之 2.3，较普通平仓多万分之 2.07，同价约多 258 元。日内止损宜按较高成本预算。以总成本 250–850 元做敏感性测试，低成本时净额比表内高 150 元，高成本时低 450 元，保本需上涨 1.25–4.25 点。

| 一至三日内的退出情景 | 退出点位 | 成本后每手损益 |
|---|---:|---:|
| 修复加速，触及测算目标 | 6,446.2 | +43,760 元 |
| 基准，广度改善但价格横盘至退出 | 6,225.4 | −400 元 |
| 突破失败，回到本日收盘 | 6,109.6 | −23,560 元 |

原下跌组仍有近三分之二未转正，且日高回落，横盘比直达目标更适合做预算基准。上行对计划损失约 1.86 倍。若只有止盈和止损两种路径，保本需约 35% 成功率，实际有横盘、跳空及成交选择偏差，未证实能达到。按入场点近似前结、连续两个常规 10% 跌停测算，一板损失约 124,508 元，两板约 236,565 元，未计扩板、取整与费用。保证金可能上调，无法平仓会追加资金。只做国内人民币单腿，仍有海外隔夜跳空风险。

同样持有三日，IM2612 较活跃，但临近交割时基差收敛会混入方向收益。做多 IM、做空 IF 又要求相对强势持续，五日风格差尚不支持，等名义也无法消除波动率差异。买认购虽可限定权利金损失，却要跨过时间损耗和事件后隐波下跌。若股市反弹与信用走弱同时出现，保留现金更合算。

## 6. 黄金专题

**目前更像实际利率回落叠加此前减仓后的反弹。** 纽约现货涨 2.1% 时美元指数只小幅下跌，十年实际利率下降 7 bp。与此同时，[同一个沪金合约](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/market_state/part-013.json)五日上涨、二十日仍跌 5.53%。[沪金夜间最后一根五分钟线](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/night/part-003.json)在北京时间 02:30 报 813.24 元/克，早于联储决议，不能用这段涨幅证明加息利多黄金。

[世界黄金协会 11 月 3 日季报](https://www.gold.org/news-and-events/press-releases/central-bank-buying-and-etf-inflows-support-gold-demand-q3)估算三季度央行等官方机构净购 321 吨。[12 月 8 日月报](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)却显示 11 月全球实物黄金 ETF 流出约 16 亿美元，持仓减少 21 吨，COMEX 总净多头减少 89 吨至 471 吨。官方配置提供中期支撑，月度数据没有证明本周又有持续净买入。若实际利率回升、美元走强时金价仍坚挺，且 ETF 持仓连续回补，才提高避险需求在解释中的权重。

[AU2702 期权的 1 月 25 日到期样本](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/options_SHFE_AU/part-001.json)中，816 档看涨、看跌供应商隐波均值 27.275%，仅比结算口径二十日实现波动约 26.14% 高 1.14 个波动点。872 看涨及 768 看跌 Delta 为 +0.259、−0.263，认购减认沽隐波 −0.64 个点。零结算字段排除，异步盘口不能锁定跨式成本。这个期限不足三个月。三至六个月看涨价差能限制权利金，但外部检索未获得同期限可靠双边数据；微型黄金期货保留线性回撤与美元敞口，叠加长债认购又重复承担实际利率反弹风险。卖空黄金则逆着当前利率变化。暂时空仓，先看 CPI 与长债拍卖。

## 7. AI专题

**芯片供应商的现金回报确实在增长，云厂商要先承担建设成本。今天新增的风险来自财务控制可靠性。** [美国证监会收件记录](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/0001045810-26-000101-index.html)显示，英伟达 NVDA 在纽约 9 日 16:41 才提交季报，已过美股常规收盘。[10-Q 第四项](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)披露管理层利益冲突沟通、举报升级等控制存在重大缺陷，此前对 1 月 25 日财务报告内部控制有效性的结论不再可靠。公司同时表示未因此造成以往及本季财务报表错报。前者可抬高投资人要求的风险补偿，后者限制了直接下调历史利润的理由。当天常规收盘表现无法验证市场对这份文件的最终判断。

下表为单季、百万美元，箭头从上年同期指向本期。取[英伟达 11 月 17 日业绩及单季现金流](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx)与[微软 10 月 28 日财报](https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast)。投资支出分别用购建固定及无形资产和购建固定资产现金额。扣除后余额未调整租赁与股权投资，两家公司只比较各自同比。

| 公司及季末 | 收入 | 营业利润 | 经营现金流 | 现金投资支出 | 扣后余额 |
|---|---:|---:|---:|---:|---:|
| NVDA，10 月 25 日 | 57,006 → 115,844 | 36,010 → 77,520 | 23,750 → 48,253 | 1,637 → 4,422 | 22,113 → 43,831 |
| 微软 MSFT，9 月 30 日 | 77,673 → 92,279 | 37,961 → 45,915 | 45,057 → 58,000 | 19,394 → 39,367 | 25,663 → 18,633 |

英伟达毛利增加 44,827，营业费用增加 3,317，营业利润增加 41,510。净利 65,287 减应收占用 18,052、库存占用 8,148，加应付贡献 4,424 及其余净调整 4,742，得到经营现金流 48,253。扣投资后同比仍增长 98.2%。公司下季收入指引中点 130,000、毛利率 71%–72%，以 71.5% 算毛利 92,950，较本季 86,676 只多 7.2%，慢于收入增长 12.2%。若再发生回款拖延，收入达标仍可能伴随现金回报不及预期。

微软云收入增长 30%，Azure 增长 48%，商业 Microsoft 365 云收入按报告口径增长 17%。净利 36,629 加折旧摊销等 11,744、应收变化 17,104，其余合计 −7,477，得到经营现金流 58,000。经营现金流多出 12,943，现金投资多出 19,973，扣后反而少 7,030。净利还受 OpenAI 投资影响，不能把净利增长全部外推到软件。若投资维持本季水平，经营现金流需达到 65,030 才能恢复去年同期的扣后余额。

我会先检验数据中心上电、组网到软件收费的时间差。设备和网络厂商在交付时受益，若电力接入推迟，已付款的服务器暂时创造不了足够租金，云厂商承担折旧与低利用率，下一轮才可能压低二线供应商订单。反证是用量快速增长吸收闲置容量，微软现金回收再快过资本支出。现有两份报表不能验证每个二线供应商的订单、利润或公允倍数。没有可核的同日一致盈利预期、ETF 实际权重及同期限期权价格，暂不把“多芯片空云”当成现金流因子的纯交易。先等内控修复及下一季营运资本，避免把治理折价和盈利下修混为一谈。

## 8. 中国股指与公司专题

**三天的相对强势尚未扭转二十天的弱势。** 将现货和 2612 合约各自对齐前 1、3、5、20 个交易日收盘，跨月不拼主力。表内顺序均是 1 / 3 / 5 / 20 日，持仓和成交量为相对基日之差，基差为期减现。引用[当日指数](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/index_daily/trade_date=2026-12-10/part-e317fad50c468efc0208.parquet)、[当日期货](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_daily/trade_date=2026-12-10/part-1874862556efb2370b8a.parquet)，以及 12 月 9 日[现](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/index_daily/trade_date=2026-12-09/part-7962f04287cde6c513b8.parquet)与[期](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_daily/trade_date=2026-12-09/part-3910d764813358ab4ac8.parquet)、7 日[现](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/index_daily/trade_date=2026-12-07/part-d1939f77696f206d52d0.parquet)与[期](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_daily/trade_date=2026-12-07/part-55df58ac6f17c5f256bb.parquet)、3 日[现](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/index_daily/trade_date=2026-12-03/part-4c52e9a00d3a994ca764.parquet)与[期](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/futures_daily/trade_date=2026-12-03/part-4fec1db5ae17a81610ff.parquet)、11 月 12 日[现](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/wind_market_pack_20261201/parquet/index_daily/trade_date=2026-11-12/part-00000.parquet)与[期](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-12/part-00000.parquet)。

| 品种 | 现货收益 % | 2612 收益 % | 2612 基差变动，点 | 2612 持仓变化，手 | 2612 成交变化，手 |
|---|---|---|---|---|---|
| IH | −0.03 / 0.03 / −0.34 / 1.83 | 0.18 / 0.40 / 0.19 / 2.75 | 5.85 / 10.44 / 15.00 / 24.43 | 4,790 / 2,432 / 520 / −7,597 | 7,078 / 3,902 / 7,258 / 4,821 |
| IF | 0.53 / 0.57 / −1.06 / −0.67 | 0.80 / 0.82 / −0.72 / 0.10 | 10.70 / 9.76 / 13.78 / 31.18 | 3,560 / −11,982 / −15,206 / −51,004 | 21,640 / 3,526 / 19,929 / 2,080 |
| IC | 1.04 / 3.25 / −0.50 / −0.65 | 1.02 / 3.36 / −0.44 / 0.04 | −1.29 / 5.89 / 3.86 / 45.30 | 6,341 / −9,157 / −13,263 / −34,095 | 22,453 / 9,645 / 23,675 / 3,085 |
| IM | 1.18 / 3.48 / −2.02 / −5.35 | 1.09 / 3.53 / −1.97 / −4.77 | −5.77 / 2.55 / 3.90 / 40.34 | 10,971 / −20,486 / −27,839 / −52,001 | 30,241 / 5,612 / 31,091 / 35,740 |

IM2701 收盘近 1、3、5 日涨跌 +1.07%、+3.63%、−2.00%，持仓分别增加 6,406、12,603、19,856 手，二十个交易日前未上市。IM2612 五日减仓 27,839 手，但 2701、2703、2706 同期分别增 19,856、32,900、17,834 手，合计净增 42,751 手。今日四个月份同时增仓，简单平近开远解释不了总量，新增对冲和方向交易可以并存。IF2612 贴水收窄 10.70 点而 IM2612 扩大 5.77 点，暂不把小盘反弹外推成跨风格趋势。买一月卖十二月还会交易近月到期收敛，偏离上述修复逻辑。

[全 A 广度](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/market_breadth/trade_date=2026-12-10/part-41f348d64c13ba4dc766.parquet)显示，5,583 只中剔除 3 只停牌，5,580 只有效，4,671 涨、786 跌、123 平。成交 16,786.54 亿元，较[9 日](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/market_breadth/trade_date=2026-12-09/part-3b2a531dea154fe34a78.parquet)增 17.29%。按日收益连乘，昨天收跌且今天反弹的 3,932 只中，171 只刚好回本，2,146 只仍亏。中证1000 内部 777 只昨日下跌股仅 251 只累计转正，比例 32.30%，比全市场更弱。[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/sector_rotation/trade_date=2026-12-10/part-9c6ca251726295bfe4f1.parquet)有 29/31 上涨，美容护理、社会服务、商贸零售分别涨 3.91%、3.57%、3.00%，由消费服务领涨。只有 13 个行业五日翻红，这些行业收益不能替代指数权重贡献。

[权益仓份额抽验说明](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/wind_market_pack_20261201/quality_report.md)配合 [8 日](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/etf_flow/trade_date=2026-12-08/part-3161ee825fb11f89daa7.parquet)、[9 日 ETF 分区](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/etf_flow/trade_date=2026-12-09/part-9c6e685fe2971eaffc4e.parquet)，以场内份额差乘未复权净值，35 只基金估算净申购 25.61 亿元，其中 5 只中证1000 产品合计净赎回 40.20 亿元。仅限抽验单位覆盖的这一口径。[10 日份额与净值待披露](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/etf_flow/trade_date=2026-12-10/part-c1856454bc3a7013b908.parquet)，商品仓未验证单位的 ETF 字段没有参与计算。人民币大致稳定、国债走强与银行间资金平稳给风险修复留出空间，均不能证明哪类机构今天在买股票。

### 期权保护的价格

[84 份期权报价第一片](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/index_derivatives/part-001.json)、[第二片](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/index_derivatives/part-002.json)及[第三片](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/index_derivatives/part-003.json)的结算字段均为零，改用收盘，按[第四片的平价远期及 Black–76 模型](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/index_derivatives/part-004.json)复算，固定利率 1.5%，12 月 18 日、1 月 15 日到期，各系列各月 14 份。表中风险逆转为最接近 25 Delta 的认购减认沽隐波，绝对 Delta 容差 0.05，单位为波动率百分点。样本不代表整条链。

| 系列 | 12 月 / 1 月 ATM IV | 12 月 / 1 月风险逆转 | 两月样本绝对 Gamma 首位执行价 |
|---|---:|---:|---:|
| HO | 12.85% / 12.83% | 近月沽仅 −0.135，远月购仅 0.188，均弃用 | 2,800 |
| IO | 16.91% / 17.99% | +0.89 / 远月购 0.186，弃用 | 4,000 |
| MO | 35.29% / 33.77% | −0.77 / −3.94 | 6,200 |

MO 近月 6,400 购和 6,000 沽实际 Delta +0.255 与 −0.287，远月 6,700 购和 5,800 沽为 +0.208 与 −0.296，后两者接近容差边缘。远月保护贵的方向可观察，差额不够精确，不做跨期套利。[昨日样本](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/index_history/part-039.json)近月 ATM 为 37.86%，今日下行约 2.58 个点，执行价与剩余天数都在变。[盘口时戳未经验证](https://github.com/farfromexact/China-Commodities-Engine/blob/522acacc1523e2db837aa184a930e6daac8672e6/data/chat/index_books/part-002.json)，绝对 Gamma 不含交易商方向。中证500 的 IC 没有同标的上述股指期权，使用 MO 会混入风格误差。

### 两家异常股的现金含量

**数据仓全量筛选，本轮核对原始行值。** [同批计算结果](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/chat/radar_stock_candidates.json)的八片共 5,583 行，广度匹配。行业缺失 360 只，行业与总市值五分位双可比 5,220 只。要求 12 月 4 日至 10 日五日收益和相对前五日均额均可算，当日成交至少 1 亿元，剩 2,545 只。日涨幅同时高于或低于两组中位数至少 5 个百分点，正向 118、负向 21，各取成交最大者。财务数字均为人民币，前三季度累计与单季分开，两份近期公告早于今天，不能认定为今日异动原因。

**香农芯创（300475.SZ）有利润兑现，定价关键在存储涨价结束后还能留住多少毛利。** [原始第 536 行](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/chat/stock_rows/03.csv#L536)报 110.65 元，涨 8.08%，比电子行业和最大市值组中位数分别高 6.97、7.33 个百分点，五日涨 12.95%，成交 72.78 亿元，为前五日均值 1.58 倍。[公司 10 月 27 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-27/1225626580.PDF#page=1)显示三季度归母 16.99 亿元，前三季收入 1,064.26 亿元、归母 53.40 亿元、扣非 52.93 亿元。九个月毛利从 8.27 升至 105.88 亿元。按去年 3.13% 毛利率计算，收入规模扩大贡献 25.08 亿元，其余 72.52 亿元来自毛利率升至 9.95%，含售价、采购时滞与品类变化，无法分成独立销量与单价贡献。

销售回款 1,039.17 亿元减采购付现 995.16 亿元，加其他经营净流入约 10.37 亿元，经营净现金 54.38 亿元，扣长期资产购建后余 54.21 亿元。但预付、存货和短贷较年初分别增加约 88.41、43.07、120.45 亿元。[12 月 2 日担保公告](https://static.cninfo.com.cn/finalpage/2026-12-02/1225702729.PDF#page=1)的 161.91 亿元是对子公司的担保合同额，无逾期，不能再加到合并债务。以当日总市值 520.47 亿元除九个月归母约 9.75 倍，不能直接当作全年市盈率。若收入不变、毛利率回落 3 个百分点，毛利就少 31.93 亿元。等预付转销、库存周转和现金回收共同验证后，才值得承担直接持股的价格周期风险。行业 ETF 会稀释分销价差暴露，IM 也不能替代。

**拓维信息（002261.SZ）的一日弱势还没有推翻其五日相对强势。** [第 84 行](https://github.com/farfromexact/China-Equity-Engine/blob/d855f8ffe1036b62cde4ca150af37051a4524864/data/chat/stock_rows/02.csv#L84)报 32.01 元，跌 5.30%，低于计算机和最大市值组 6.49、6.04 个百分点，成交 102.17 亿元、约前五日均额 0.98 倍，五日仍涨 3.66%。[10 月 26 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-26/1225618507.PDF#page=1)显示，三季度归母 3,013 万元，前三季收入 24.22 亿元，毛利率从 17.63% 至 17.74%，归母 9,935 万元而扣非仅 1,122 万元，差额 8,813 万元中单项应收减值准备转回约 8,011 万元，后者为税前项目。销售收现同比多 2.53 亿元，采购付现多 6.56 亿元，其他净变化约 −0.74 亿元，经营净现金从 7.76 降至 2.99 亿元，扣购建后约 2.51 亿元。

[公司 12 月 3 日异动公告](https://static.cninfo.com.cn/finalpage/2026-12-03/1225704459.PDF#page=1)说明 AI 与鸿蒙相关业务的盈利规模仍有不确定性。403.88 亿元市值相当于前三季归母约 407 倍，定价依赖今后规模化。若新订单能转为收款且扣非利润连续改善，今天的下跌可能只在消化前期涨幅。没有该证据，既不为主题买股，也不拿行业 ETF 做空公司的特有估值。

## 9. 未来24小时／7天风险与下一窗口地图

**北京时间 10 日晚的通胀数据与次日凌晨的美债供给先后到来，境内股指只能在隔夜后重新定价。** 预期以市场反应核实，无可靠一致值的事件不设虚构的预期差。

| 北京时间 | 信息与市场 | 会改变什么 |
|---|---|---|
| 12 月 10 日 21:30 | [美国劳工统计局 11 月 CPI](https://www.bls.gov/schedule/2026/12_sched_list.htm) | 核心价格偏强且实际利率、美元同步上行时，降低追逐黄金和高估值股的意愿。若收益率不升，保留韧性解释。 |
| 10 日美东白天至 11 日凌晨 | [路透 9 日报道的英伟达闭门听证安排](https://www.reuters.com/world/china/global-markets-global-markets-2026-12-09/)，具体时刻及公开范围待核 | 只处理具名公开披露，重点区分出口约束、内控整改和收入修正。 |
| 11 日 02:00 | [30 年美债续发，时间据拍卖汇编](https://www.insiderfinance.io/treasury-auction-schedule) | 若长端独升、短端稳定，先检验供给吸收；全曲线上移则警惕政策再定价。 |
| 11 日 09:30–11:30、13:00–15:00 | [中金所合约交易时段](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf#page=1)与 [2026 年休市安排转述](https://xinwen.bjd.com.cn/content/s694261fbe4b0687a288e73a7.html) | 股指无夜盘，开盘跳涨不构成验证。等收盘按第 5 章判断。 |
| 15 日 21:30，16 日 23:30 | [美国 PPI](https://www.bls.gov/schedule/2026/12_sched_list.htm)及 [EIA 周报正常时刻](https://www.eia.gov/petroleum/supply/weekly/schedule.php) | 生产端压力若与油品去库同时出现，再检验通胀回升。不会为等周报延长股指持有期。 |

## 10. 最终行动四行

A. 继续空仓，12 月 9 日下跌股仅约三分之一转正，午后 IM 增仓伴随贴水扩大。  
B. 榜1 IM2701 只在 11 日收复家数、合约价格、基差共同确认后，按第 5 章等 14 日回踩做多。  
C. 10 日 21:30 起观察美国实际利率与人民币，11 日收盘复核固定的 4,463 只股票。  
D. 回避追买黄金波动率、孤立押注英伟达调查结果或用行业指数替代个股风险。
