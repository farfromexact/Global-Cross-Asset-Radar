# 全球跨资产高风险机会雷达｜晚间版 · 周末

**2026 年 12 月 26 日星期六，北京时间 10:03。今天没有值得立即开仓的机会。** 下周有两笔值得冒险的条件交易。先看油轮风险有没有传到 WTI 近月，再看稳市信号能否修复中证 1000 的市场宽度。前者考虑微型原油看涨价差，后者只在反弹失守后买入 MO 看跌价差。合计首笔最多损失净值 0.65%。未确认有在手仓位，按空仓评估新增风险。

**先核前序。** 相对[今早 07:21 版](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/421e0c6c0a58115a75c488c90891042ac2342728/latest/global.md)，中国股指和美国市场均无新成交。保留反弹失败时偏空小盘的判断，撤下裸空 IM 的方案。把稳市政策和周末能源运输威胁一起纳入跳空压力测试。相对[昨日 16:38 版](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/421e0c6c0a58115a75c488c90891042ac2342728/reports/2026/12/25/20261225T170945%2B0800_57a65383e56d2010b2b91fe18a0ff6e6/global.md)，郑棉 CF705 在 25 日夜间（归属 28 日交易日）开 14510、最高 14540、低 14435、末值 14520 元/吨，开盘即低于撤销线 14555，也没到 14810，旧单到此结束。[夜盘汇总](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/report_input_latest.json) [明细](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json) [9 月 5 日晚报](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/bdc543fe096c57f432c7b8a889c2b2f131e2755a/reports/2026/09/2026-09-05_evening.md)的大盘相对强势可重验，9 月合约、非农情景与当时金价锚均已过期。

## 一、今日一句话结论

**混合状态。美股走强、波动率回落，海运风险却上升，A 股小盘普跌而 IM 贴水收窄。先等油价确认，MO 沽差只等反弹失败。**

## 二、隔夜／国内市场仪表盘

表内为已发生的价格和模型读数，信号栏为判断。日期按交易地，日、周变化依次对上一完整交易日和一周前同日，特殊基准另注。美股 24 日美东 13 时早收，25 日圣诞休市，能源和贵金属采用 24 日结算。无 26 日欧美实时价格。[美股日线](https://stockanalysis.com/etf/qqq/history/) [CME 假日安排](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/christmas-holiday-settlement-times-2026.pdf#page=1) WindPy 历史核价表（本地底稿 Wind_20261217_24.csv） [权益仓跨资产原件](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)

| 市场 | 最新 | 单日 | 一周 | 当前信号 | 数据日与属性 |
|---|---:|---:|---:|---|---|
| 美国 2 年 / 5 年 | 4.85% / 4.86% | −1 / −1 bp | +4 / +4 bp | 短中段仅差 1 bp | 12/24，财政部名义曲线 |
| 美国 10 年 / 30 年 | 5.04% / 5.43% | +1 / +1 bp | +5 / +5 bp | 长端走弱 | 同上 |
| 10 减 2 / 30 减 2 / 30 减 5 年 | 19 / 58 / 57 bp | 各 +2 bp | 各 +1 bp | 日内陡化，周变化小 | 12/24，曲线相减 |
| 5 / 10 / 30 年实际利率 | 2.70% / 2.87% / 3.27% | 各 +1 bp | −1 / +1 / +3 bp | 高贴现率仍压久期 | 12/24，TIPS 实际曲线 |
| 5 / 10 / 30 年 BEI 代理 | 2.16% / 2.17% / 2.16% | −2 / 0 / 0 bp | +5 / +4 / +2 bp | 一周短端通胀补偿升得更多 | 12/24，名义减实际 |
| 美元指数 DXY | 106.1144 | −0.20% | +0.05% | 长端升、美元日跌 | 12/24，Wind 收盘 |
| EUR/USD、USD/JPY | 1.0710、161.82 | +0.22%、−0.06% | −0.13%、+0.42% | 日元加息后一周仍弱 | 12/25，东京 17 时即北京 16 时中点 |
| USD/CNH | 6.6809 | −0.42% | −0.48% | 离岸人民币强于 A 股 | 12/24，Wind 日线 |
| 纳斯达克综合 / QQQ | 25187.15 / 680.84 | +0.63% / +0.53% | +3.14% / +2.02% | 指数修复 | 12/24，指数及 ETF 常规收盘 |
| SOXX / SMH | 141.76 / 448.65 | −0.96% / −0.67% | −4.72% / −4.19% | 两种芯片组合均掉队 | 12/24，ETF 收盘 |
| 软件 IGV / 长债 TLT | 104.87 / 79.67 | +1.25% / −0.28% | +3.63% / −1.13% | 软件强势不能靠债券反弹解释 | 12/24，ETF 收盘 |
| WTI / Brent 2027 年 2 月 | 80.93 / 90.80 美元/桶 | −0.36 / +0.15 美元 | +0.02 / +1.14 美元 | 跨区价差 9.87 美元 | 12/24，固定月结算 |
| 现货金 XAU/USD | 3639.72 美元/盎司 | +0.45% | −1.50% | 美元回落有帮助 | 12/24，场外日线参考 |
| COMEX 金 2027 年 2 月 | 3646.70 美元/盎司 | +28.10 美元 | −87.90 美元 | 周跌 2.35% | 12/24，Wind 与 CME 活跃月结算 |
| VIX / MOVE | 14.82 / 82.73 | −0.86 / −2.32 点 | −5.56 / −5.11 点 | 避险成本同时降 | 12/24，指数收盘 |
| 油 ETF 波动率 OVX / 金 ETF 波动率 GVZ | 36.79 / 25.59 | −1.25 / −1.37 点 | −3.51 / −2.06 点 | 周末前两类保险均降价 | 12/24，Wind 指数收盘 |
| 美国高收益债 OAS | 355 bp | −3 bp | −34 bp | 信用风险溢价仍在收缩 | 12/23，ICE/FRED，对 22、16 日 |
| 日经 225 | 60245.04 | −0.61% | −0.39% | 亚洲未同步 | [12/25 东京收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-25/part-5e5a355ca849eb418f64.parquet) |

**报价核对。** [美国财政部名义](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve)与[实际曲线](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?page=11&type=daily_treasury_real_yield_curve)取 17、23、24 日行。[欧洲与日元汇率](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261225.pdf#page=1)用日银买卖价均值，对[24 日](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261224.pdf#page=1)及[18 日](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261218.pdf#page=1)，25 日美元兑日元双边 161.75–161.89，点差远大于 24 日的 0.02。美元指数另见[新华社纽约尾市 106.091](https://www.xinhuanet.com/fortune/20261225/8927c2c3e6054eb287b21b9e28ee59e2/c.html)，[离岸人民币另一供应商](https://www.investing.com/currencies/usd-cnh-historical-data)为 6.6814，不混算变化。ETF 使用未经分红复权的[QQQ](https://stockanalysis.com/etf/qqq/history/)、[SOXX](https://stockanalysis.com/etf/soxx/history/)、[IGV](https://stockanalysis.com/etf/igv/history/)、[TLT](https://stockanalysis.com/etf/tlt/history/)收盘价，SMH 用 Wind。风险值核对[Cboe](https://www.cboe.com/tradable-products/vix/?trk=article-ssr-frontend-pulse_little-text-block)、[MOVE](https://www.eoddata.com/stockquote/INDEX/MOVE.htm?e=INDEX&s=MOVE)、[FRED 信用](https://fred.stlouisfed.org/data/BAMLH0A0HYM2)、[原油波动率](https://fred.stlouisfed.org/graph/?g=lfjA)和[黄金波动率](https://fred.stlouisfed.org/graph/?f_link_type=f_linkinlinenote&g=mYIG)，FRED 若停在 23 日，24 日以 Wind 为准。

[两油与黄金 24 日结算](https://static.cdsb.com/micropub/Articles/202612/357b14b6fa947d5b4182f025868ad3ca.html)分别核对[WTI 2 月](https://finance-nimbus-production.finance.yahoo.com/quote/CLG27.NYM/history/)、[Brent 2 月](https://7fx.net/news/brent-wti-settlement-december-17-2026/)和[现货金](https://www.investing.com/currencies/xau-usd-historical-data)。17 日 WTI 1 月 81.51 已经换月，同月比较用 2 月 80.91。黄金 17 日[新华财经](https://www.cnfin.com/dz-lb/detail/20261218/4510727_1.html)报活跃月收 3714.20，Wind 的 GC.CMX 收盘相同，[结算为 3734.60](https://finance.yahoo.com/quote/GC%3DF/history/?frequency=1d)。24 日 Wind 收盘 3651.50 对结算 3646.70。收盘对收盘为 +0.28% / −1.69%，两套序列分开比较。Wind 指定代码 CLG27、CLH27 连续六天返回 50.30、50.47，与其他来源冲突，已剔除。

### 价格中已经包含什么

**利率。** [联储 12 月 9 日加息至 4.00%–4.25%](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm?v=2)，[2027 年底中位数 4.6%](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)。[11 月 PCE 同比 3.8%](https://www.bea.gov/data/personal-consumption-expenditures-price-index)，[路透 23 日引 FedWatch](https://virginiabusiness.com/sticky-us-inflation-keeps-fed-on-track-for-2027-rate-hikes/?taid=6b2d79c92716c60001defd7c)显示当时 1 月再加 25 bp 约 85%，3 月再加的概率过半。2 年比政策中点高 72.5 bp，含不同时间的预期和风险补偿。[纽约联储 ACM 转引](https://en.macromicro.me/charts/131971/mei-guo-10-nian-qi-gong-zhai-qi-xian-yi-jia-gu-ji-ACM)截至 18 日估计 10 年期限溢价 64 bp，另一个[综合模型](https://streetstats.finance/rates/term-premiums)23 日为 96 bp，模型不同，不能据此认定上升 32 bp。

[22 日 130 亿美元 20 年债拍卖](https://www.newsquawk.com/headlines/us-sells-usd-13bln-of-20-year-bonds-tails-01bps)中标 5.440%，比发行前收益率高 0.1 bp，投标倍数 2.80，交易商承接 6.3%。[下周 2、5、7 年合计 1830 亿美元](https://financeintime.com/news/2026/12/25/the-last-week-of-2026-brings-183-billion-of-note-sales-and-the-fed-s-minutes)是总发行，均于美国 31 日结算。若 5 年拍弱却 30 年不动，30 减 5 年会收窄。眼下不能直接押财政压力令曲线变陡。若连续两场尾差超过 1 bp 且长端实际收益率独升，再审视长债保护，未核可交割券与 DV01 前不配线性手数。

**汇率。** [日银隔夜目标约 1.5%](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf#page=1)，相对美国中点仍差 262.5 bp。按简单年息估算，空美元多日元一周成本约 161.82×2.625%×7÷365＝0.081 日元/美元，未含掉期基差。[CFTC 日元期货](https://www.cftc.gov/dea/futures/deacmesf.htm)截至 21 日非商业多 162988、空 145476，净多 17512 手，较 16 日增加 12688 手。日元有已进场的多头，遇偏温和的日银摘要可能回吐。缺可核的外汇 25Δ 风险逆转和场外杠杆，不能把套息利差当拥挤度。

**流动性。** [24 日 VIX 期限结构](https://www.optionsanalysissuite.com/market/vix-term-structure)为 9 日 11.71、30 日 14.82、3 个月 18.71、6 个月 21.14。[Cboe 1、2、3 月标准期货结算](https://www.cboe.com/markets/us/futures/market-statistics/settlement/futures/daily)18.5566、19.5977、20.1106。最近月比现货贵 3.74 点，买 VIX 期货已付出部分风险回归成本。假日压缩短端，跨年后隐波不必像现货一样便宜。[纽约交易所涨跌比 3.97，创新高与新低 74 比 77，纳斯达克 3144 涨、1446 跌](https://www.marketscreener.com/news/wall-street-ends-higher-on-christmas-eve-on-trade-optimism-megacap-gains-ce7959dbdb8df321)，宽度修复仍需新高确认。按[20 日收益](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)近似趋势，纳指 100 +7.51%、美元 +2.24%、WTI 主力 −4.18%、黄金主力 +1.76%。这只给 CTA 的可能方向。[盘前第三方模型](https://spxgammaedge.substack.com/p/dealer-gamma-hits-a-two-month-high)估 SPX 正 Gamma 偏高，缺收盘做市净敞口和 CTA 实仓，不据此裸卖假期波动。

### 中国收盘与主力基差

[权益现货](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json)、[期货逐合约](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)、[期权仓官方日行情](https://github.com/farfromexact/China-Options-Engine/blob/7da8736b4808821e2b321cc18f19a11f18fbc1f2/data/latest.json)均为 12 月 25 日日盘。四组 3 月合约成交与持仓均居首，1 月成交居次。IF 与 IM 持仓次席是 6 月。下表基差＝期货收盘减现货，变化按点。现货用期权仓两位小数，1、5 日对 24、18 日，IV 取[结算历史](https://github.com/farfromexact/China-Options-Engine/blob/7da8736b4808821e2b321cc18f19a11f18fbc1f2/data/radar_history.json)同一 1 月到期，变化为波动率百分点。

| 现货／主力／波动率 | 最新 | 单日 | 一周 | 当前信号 | 时间属性 |
|---|---:|---:|---:|---|---|
| 上证 50 / IH2703 | 2751.70 / 2706.4 | −0.27% / 0.00% | −1.11% / −0.73% | 期指抗跌 | 25 日 15:00 收盘 |
| IH 基差 / HO 1 月 ATM | −45.30 / 10.63% | +7.52 / −0.13 | +10.87 / −1.43 | 防御，保护价格回落 | 收盘基差 / 结算模型 |
| 沪深 300 / IF2703 | 3902.84 / 3837.0 | −0.68% / −0.48% | −2.20% / −1.95% | 居中 | 25 日 15:00 收盘 |
| IF 基差 / IO 1 月 ATM | −65.84 / 14.76% | +8.06 / −0.31 | +11.66 / −1.26 | 未买起普遍避险 | 收盘基差 / 结算模型 |
| 中证 500 / IC2703 | 6317.77 / 6181.6 | −1.46% / −1.25% | −2.47% / −2.20% | IC 贴水 −136.17，日收窄 15.68，周收窄 21.10 | 25 日 15:00 收盘 |
| 中证 1000 / IM2703 | 5930.48 / 5807.2 | −2.21% / −1.84% | −3.26% / −2.90% | 现货卖压更重 | 25 日 15:00 收盘 |
| IM 基差 / MO 1 月 ATM | −123.28 / 30.28% | +24.89 / +0.64 | +26.48 / +0.82 | 贴水收窄与左翼变贵并存 | 收盘基差 / 结算模型 |

## 三、相比昨天真正发生了什么变化

1. **油价有两条运输风险，先分清事发时间和报道时间。** [英国海事贸易行动办公室 270-26 号警告](https://www.ukmto.org/-/media/ukmto/products/20261225-ukmto_warning_270_26.pdf?rev=56a8685a8e0d4a2591d908f74bd964ea#page=1)记录 25 日北京 20:30 沙特朱拜勒东北 66 海里一艘油轮据报中弹，火已扑灭，人员安全。另据[路透 25 日报道](https://new.streetinsider.com/Reuters/Vessel%2Bwas%2Bstruck%2Bat%2BYemens%2BRas%2BIsa%2Bport%2C%2BYemeni%2Bgovernment%2Bmilitary%2Bsources%2Bsay/27514759.html)，也门拉斯伊萨港有燃料卸货船遇袭。[26 日 09:09 央视消息转引](https://m.nbd.com.cn/articles/2026-12-26/4688026.html)提到胡塞方面威胁沙特红海港口。后者的报道晚于今早基准，事件本身发生在 25 日。两地、两条消息，未核到出口码头停摆、可量化减供或海峡关闭。上海原油夜盘在这次晨报消息之前已结束。
2. **原油近端偏紧，库存没有给追涨背书。** [上海原油日收](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)到[26 日 02:30 夜盘末根](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)，SC2702 从 568 到 573.1、SC2703 从 564.3 到 568.2，2 减 3 月由 3.7 扩至 4.9 元/桶。[WTI 2、3、6 月](https://whittakertec.com/futures/crude-oil/)参考 80.93、80.03、76.78。[CME 2 减 3 月](https://www.cmegroup.com/markets/energy/crude-oil/light-sweet-crude/settlements?ds_medium=cpc&videoId=6375328619112)从 0.84 到 0.90 美元，跨大西洋差异比美国本地短缺突出。[同月 3∶2∶1 裂解](https://whittakertec.com/futures/3-2-1-crack-spread/)按（2×2.4223＋3.1708）×42÷3−80.93＝31.29 美元/桶。两张汇总表标 25 日，按假期沿用值处理。核对 CME 的[汽油](https://www.cmegroup.com/markets/energy/refined-products/rbob-gasoline/settlements?videoId=6390435045112)、[馏分油](https://www.cmegroup.com/markets/energy/refined-products/heating-oil/settlements?redirect=%2Ftrading%2Fenergy%2Frefined-products%2Fnew-york-harbor-ulsd.html&videoId=6394175671112)结算，前日按 2.4803、3.2949、81.29 算得 34.29，裂解单日压缩 3 美元。[EIA 原表](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)截至 18 日一周商业原油、汽油、馏分油分别增加 82.8、87.7、166.1 万桶，合计 +336.6 万桶。含战略储备原油减少 283.3 万桶，来自战略库存减 366.1 万桶。[全美周度供需表](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm)开工率 96.9%→98.2%，加工 1748.3 万桶/日，采用同一张全国表。[沙特能源部长 15 日表态](https://www.businesstimes.com.sg/companies-markets/energy-commodities/oil-extends-decline-surplus-concern-outweighs-hormuz-shipping-risk/)将新配额与安全问题挂钩，产能、配额、实际出口须分开看。
3. **对中美贸易和芯片管制要分开定价。** [24 日商务部](https://www.mofcom.gov.cn/syxwfb/art/2026/art_53ed777ad568450b8ea17c31a795f9f1.html)确认部分经贸安排延到 2027 年 7 月 10 日。[总统拟签署芯片限制法案](https://www.investing.com/news/stock-market-news/what-has-trump-said-on-bill-passed-by-congress-to-restrict-chinas-access-to-ai-chips-5104063)，[商务部 25 日 19:51 表示将反制](https://www.mofcom.gov.cn/syxwfb/art/2026/art_9c02d085f8f9496fbd75a9a66b6f3790.html)。截点前只确认签署意向，未确认最终生效条款、日期与企业损失。SOXX 一周落后 QQQ 6.73 个百分点，但英伟达上涨 2.95%。这更像行业内部重估，未见全链条订单同时塌缩。
4. **大盘防御有据，追空的损益变坏。** [23 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/chat/radar_screen.json)、[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/radar_screen.json)、[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json)全 A 上涨分别 717、2943、735 家。周五 IM2703 增仓 18956 手，现货比期货多跌约 25 点。[证监会 25 日](https://www.csrc.gov.cn/csrc/c100028/c7680206/content.shtml)披露与央行等讨论完善稳市机制、优化汇金功能和增量政策，[全国财政工作会议](https://zcpgzx.mof.gov.cn/szyw/202612/t20261225_4007371.htm)提出扩大内需和稳就业，[26 日 08:32 新华财经](https://m.cnfin.com/yw-lb/zixun/20261226/4514192_1.html)汇总了上述政策。立场与[中央经济工作会议解读](https://www.csrc.gov.cn/csrc/c100028/c7677394/content.shtml)连贯，不能把新闻汇总当成第二次刺激，更不能凭它确认某账户买入。等反弹后检验家数，可同时压低买沽成本。
5. **昨天看到的利率陡化缺乏长端通胀接力。** 30 年减 5 年名义日增 2 bp，实际利差不动，变化来自 5 年 BEI 下滑。按周看，30 年减 5 年实际利差扩大 4 bp，而 BEI 差收窄 3 bp。市场尚未给出油运事件已传导到长期通胀的证据。头寸安排应先验证原油月差，再看下周拍卖和实际收益率。

## 四、机会排行榜

下表为条件满足时的主观排序。分数衡量相对吸引力，不代表成功概率。**今日无新增交易，保留现金和已有观察仓**。中国股指有一个合格的条件方案，尚未到达试仓价。各地当前休市，条件仅供重开后人工核对。

| 排名与方向 | 逻辑 /25 | 赔率与凸性 /25 | 催化 /20 | 价格与波动 /15 | 拥挤与技术 /15 | 总分 | 工具、预计持有期及阶段 | 最大损失有限 |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 1 海湾运输中断风险上升 | 20 | 21 | 19 | 10 | 10 | **80** | 2 月微型 WTI 83/89 看涨价差，1–5 个交易日，观察→条件试仓 | 是，含预算摩擦每组 160 美元 |
| 2 中证 1000 反弹后再弱 | 21 | 19 | 16 | 11 | 10 | **77** | 1 月 MO 5900/5600 看跌价差，1–4 个交易日，观察→条件试仓 | 是，每组 8200 元 |
| 3 芯片弱势扩散至美股大盘科技 | 17 | 18 | 16 | 10 | 8 | **69** | 1 月 QQQ 670/645 看跌价差，2–6 个交易日，观察 | 配对完整时是，每组 580 美元，须管理指派 |

**取舍。** 油的催化最直接，但 WTI 受美国库存缓冲，只有美国月差也扩大才买。MO 有真实的宽度恶化，稳市风险和昂贵左翼压低分数。QQQ 整体仍强，信用收窄，只有跨板块传染才值得买保险。黄金缺独立强势，日元缺净空挤压，长债等拍卖，均未入榜。铜 1 减 2 月从日收 2860 到夜末 3170 元/吨，[两腿已同时重定价](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)，不把交割紧张等同全面再通胀。

## 五、前三名交易卡

**共同约束。** 入场均指两腿同到期、同数量且同时可成交，按买腿卖一减卖腿买一再计双边费用、滑点和换汇准备。首笔只可在合约实际挂牌、两腿均有连续双边报价时进行。以下净支出上限含这些预留，止盈按扣费后可平回收额，失效和撤单优先。若无法核清深度、保证金、风险汇率或两腿能否同步成交，放弃。所有价位为研究阈值。情景计算（本地底稿 pricing.py）采用 Black-76，按自然日/365、美元年息 4.125%、人民币 1.5%，折现后看涨价为 exp(−rT)×[FΦ(d₁)−KΦ(d₂)]，d₁＝[ln(F/K)＋σ²T/2]/(σ√T)，d₂＝d₁−σ√T。沽价由平价求得。各腿分别用其假设 IV 再作差。ETF 和美式金期权只作欧式近似，忽略提前行权。没有实时组合报价，也没有历史胜率。

### 1. 油价只买已传到美国近端的运输风险

**为什么值得等。** 24 日油波下降，假期又出现两处运输威胁。若近月实物溢价上行而买权仍温和，风险可能尚未充分进入期权。反面情形是风险只体现在 Brent 和运费，WTI 一直受累库压制。核[微型原油合约](https://www.cmegroup.com/articles/faqs/micro-wti-crude-oil-options-faq.html)、[交易时间](https://www.cmegroup.com/markets/energy/crude-oil/micro-wti-crude-oil/specs/options)和[到期表](https://www.cmegroup.com/markets/energy/crude-oil/micro-wti-crude-oil/calendar/options)，2 月月权于美国 2027 年 1 月 14 日到期，欧式现金结算，100 桶/张。每组买 83 看涨并卖 89 看涨各一张。

- **首笔。** 28 日 07:00 常规重开后先看半小时。07:30–11:30 内，2 月 WTI 连续两根 15 分钟收在 81.40–82.00，且 2 减 3 月两次均至少 1.10 美元。81.40 略高过 23 日结算 81.29，仍在 24 日高点 81.43 附近，月差较假日前增加 0.20。若新消息明确港口和装船正常或停火，取消。若首波已到 22 日结算 84.34，或 2 月先跌破 24 日低点 80.24，或到时未满足，一律取消。
- **付价与分批。** [USO 1 月 15 日](https://optionskew.com/options/USO)对应 24 日截面 ATM 31.01%，25Δ 沽/购 32.39%/31.81%，购减沽 −0.58 点，OVX 36.79。两者都是代理。按 80.93、从 24 日结算到期 21 天、平坦 IV 31.01%/36.79%/42%，价差估 1.23/1.43/1.57 美元每桶。按触发区 81.50、17 天和 36.79%，估 1.46，买卖腿 Delta 约 +0.42、+0.14，组合 +0.28。实付上限 **1.60**，含至少 0.10 预算摩擦。先用净值 0.35% 风险。若再有可核减运且月差 ≥1.35 持续 30 分钟，仍能在原价带和上限内，才补至 0.75%，否则不加。
- **兑现和认错。** 可回收 2.20 平半，3.80 全平，分别接近假设余 14 天、IV 36%/38%、WTI 84.34/89 的模型值 2.19/3.87。若 15 分钟收破 80.24、月差 ≤0.70 持续半小时、运输风险解除、组合回收 ≤0.80，任一即退。EIA 前未见实物流失至少减半，最迟 2027 年 1 月 4 日 23:30 退出。仅一组则首目标清仓。
- **风险。** 上限价下，到期保本 84.60，净收益上限 440 美元，最大损失 160 美元。到期即使回到 84.34，仍亏 26 美元，须按提前退出估值管理。初始正 Delta、正 Gamma、正 Vega、负 Theta，接近上腿时 Gamma 和 Vega 可翻负。最坏是跳涨后装船未减、隔夜宣布降级，方向和波动率同时回落。下一周航运通报和 EIA 库存是催化，装船和库存都不支持时不展期。

### 2. 买 MO 看跌价差，等政策反弹没能带动多数股票

**为什么换工具。** [周五中证 1000](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-25/part-dfd280a3da56dd1c4cc1.parquet)仅 198 家上涨，空头有基础，但 IM2701 贴水还可继续收敛。以周五 5904.8 空到 5883.4，按 200 元/点、假设往返 3 点，净赚 3680 元。反弹至 6019 则亏 23440 元。若只跌回前低，收盘追价不合算。相比之下，若反弹后较高的 5600 沽 IV 还在，卖出下腿能降低买保护的成本。[中金所期权参数](https://futures.hnchasing.com/cx-website/sys/common/static/temp/C00872331F805EBE1C3922D4E7EF3377.pdf#page=4) [期指乘数](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/yjs/kj/jyxl_3495/202302/P020230301605501986986.pdf#page=11)

- **结构。** 2027 年 1 月 15 日到期，买 5900 沽、卖 5600 沽各一张，欧式现金结算，每点 100 元。[25 日官方结算](https://github.com/farfromexact/China-Options-Engine/blob/7da8736b4808821e2b321cc18f19a11f18fbc1f2/data/latest.json)分别为 165.4、70.2，差 95.2 点，存档盘口跨价 166.8−70.0＝96.8，均高于预算，不能视作周一报价。[Wind 期权明细](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)两腿 Delta −0.4748/−0.2392，净 −0.2356，Gamma 约 +0.0003，Vega 差 +1.2467、Theta 差 −0.7920，按供应商点值口径。5900 沽 IV 30.19%，5600 沽 33.67%。
- **首笔。** 28 日 09:30 开始计，IM2701 先交易到 5990 以上，10:15 至 11:25 之间首根 5 分钟线收回 5960–5985，同时中证 1000 现货在 6000 下，成分股较前收上涨占比 ≤35%，沪深 300 上涨占比至少高 10 个百分点。下一根 5 分钟内只验一次。缺同期成分数据、入场前先触及 5883.4 或 6065、5600 沽 IV 减 5900 沽 IV 小于 2 点、超时任一发生即撤。5990–6000 是周五前 30–45 分钟失守区，35% 较周五明显修复但仍不足以构成多数，均为主观阈值。
- **预算。** 假定此时 MO 合成远期 5980，余 18 天，两腿 IV 30.3%/33.8%，估净价 76.88，Delta 约 −0.41 和 −0.18。只在合计 **≤82 点** 时用净值 0.30% 风险，至少留 3 点摩擦。首笔后不加仓，若已跌破前低就接受踏空。到期保本 5818，最大损失 8200 元，最大净收益 21800 元，均按上限。未保护的单腿不留仓。
- **退出。** 净回收 120 点先平一半，157 点清仓，一组在首目标全退。以余 12 天、IV 30%/33.5% 模拟，远期 5800/5700 对应 122.57/157.58，若仅回到 5900 约 90.22，IV 降 5 点时仅 82.36，方向猜中也可能几乎白做。IM2701 一根 5 分钟收回 6019、千指上涨家数过半、组合回收 ≤45 点或稳市措施显著扩大，任一即退出。两日未再测周五低点也退，最迟 31 日 14:45 平仓。工业利润、政策落实和 PMI 为催化。主要风险是隔夜政策跳涨和隐波下移，接近 5600 后正 Gamma 保护递减。

### 3. QQQ 买沽需要软件也转弱

**分歧。** 芯片和软件已走反向，若芯片限制外溢到云商回款，QQQ 近月可能补跌。若软件继续上涨，单空指数会付错保险费。暂不授予首笔，只有周一重看宽度、价格和期权后才可升级。

- **结构与估计。** 2027 年 1 月 15 日买 670 沽、卖 645 沽各一张。[链上两档](https://chartexchange.com/symbol/nasdaq-qqq/optionchain/?date=20270115)最后成交日停在 23 日，8.46−3.58＝4.88 美元，不能当 24 日可成交价。[24 日到期截面](https://optionskew.com/zh/options/QQQ)显示 22 天远期 681.67、ATM IV 16.68%，25Δ 沽/购 19.48%/14.95%，左尾偏贵。按两腿 IV 18%/21%，估 4.49 美元。若重开后远期 677.26、余 18 天，估 5.14，Delta 约 −0.39/−0.14，净 −0.24，初始正 Gamma、正 Vega、负 Theta。两腿均再贵 2 点则估 5.58。
- **升级条件。** 28 日 23:00–次日 00:30 连续两根 15 分钟 QQQ 收在 675–677.26、SOXX 低于 140.67、IGV 低于 103.58，且纳斯达克下跌家数超过上涨。任何一项未满足、开盘先跳至 667.39 以下、VIX 已过 20 或芯片限制明确缓和即放弃。三个价格分别检验 QQQ 能否守住前收、芯片是否破周四低位和软件是否吐回周四涨幅。
- **风险与退出。** 升级后只做一次净值 0.25%，不加。每股限 5.80 美元，至少留 0.20 给摩擦。标准 100 股配对经济最大损失 580 美元，保本 664.20，净收益上限 1920 美元。[美式指派规则](https://www.nasdaq.com/articles/market-services/from-index-investing-to-index-options-a-beginners-guide)意味着短腿可能提前带来每组 64500 美元接股义务，未备资金或无法同步处置即不做。可回收 8 美元平半、13.50 美元清仓，一组首目标即退。按余 15 天、IV 18%/21%，远期 667/650 时约值 7.86/14.04 美元。QQQ 15 分钟收回 680.84、软件和芯片共同收复周四收盘或回收 ≤3 美元即退。催化是芯片政策、国债拍卖、联储纪要。纪要前先减半，最迟 1 月 5 日 23:30 清仓。最坏是跳空利好令两个板块一同反弹、保险费快速归零。

**组合预算。** 单笔试仓承担净值 0.25%–0.75%，确认仓 0.75%–1.50%，同主题总上限取 2.5%，不放宽到 3%。实际初始预算为油 0.35%、中国 0.30%，若 QQQ 另获准试仓共 0.90%，油补足后最高 1.30%。三者都可能受能源通胀、出口管制和风险偏好冲击，按全额合并，不用历史相关性抵扣。若账户已有同向仓位先扣掉其压力损失。组数按可用预算除以含成本最大损失向下取整，美元头寸按不利汇率换算，最小一组超限就不做。

## 六、黄金专项跟踪

**财政、通胀与货币政策信用风险的期权属性减弱，尚未失效。** [现货](https://www.investing.com/currencies/xau-usd-historical-data)日涨 0.45%，同时美元跌 0.20%、10 年实际利率升 1 bp。单日能扛利率，仍受美元帮助。过去一周美元几乎持平，10 年实际利率只升 1 bp，金却跌 1.50%，[长债 ETF](https://stockanalysis.com/etf/tlt/history/)跌 1.13%。金、债同弱，当前先看真实持有成本和美元，其次才看信用需求。联储刚加息，传统降息预期也缺乏验证。

30 年名义周升 5 bp，其中实际 +3、通胀补偿 +2。信用利差收窄支持增长尚稳，20 年拍卖也未失灵。实际融资成本升高对长久期不利，但暂不能归为财政失信引发的无序抛售。若拍卖连续偏弱、实际长端上升而金与美元同步走强，才把政策信用升为主因。

**谁在买。** [全球央行 10 月净买约 40 吨](https://www.gold.org/goldhub/gold-focus/2026/12/central-bank-gold-buying-marches-october)。[中国官方储备](https://www.safe.gov.cn/en/file/file/20261207/98745280e8cf40f4a831a96e7230f13b.pdf?n=pdf#page=1)10 月底 7830 到 11 月底 7894 万盎司，增 64 万盎司，按每盎司 31.1035 克折 19.91 吨。两者月份不同。[全球黄金 ETF](https://www.gold.org/download/file/21490/WMM_21_Dec_2026_Twice_the_fun.pdf#page=16)截至 18 日一周增 4.2 吨、净流入约 5.36 亿美元，[SPDR](https://www.cngold.org/c/2026-12-25/c10967997.html)23、24 日均为 1036.93 吨。[CFTC 分项期货](https://www.cftc.gov/dea/futures/other_sf.htm)21 日标准黄金管理资金多 129294、空 23643，净多 105651 手，较 16 日减 1259，占未平仓 370718 手约 28.5%，折合名义金 328.6 吨。[报告于美东 23 日公布](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm?page=1)，不含周五新闻。央行买盘慢，最新 ETF 未加速，投机仓已有相当多头。

**曲线和波动。** [CME 24 日结算](https://www.cmegroup.com/markets/metals/precious/gold/settlements?videoId=6382903062112)2、4、6 月分别 3646.7、3676.5、3708.6 美元/盎司。远月升水，不能用现货挑 6 月执行价。[沪金日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/report_input_latest.json)AU2702 收 781.72，[26 日 02:30 夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)报 787.50，04/06 月 789.38/791.12 元/克。[日盘 AU2702 期权](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/options/latest_shards/2026-12-25/SHFE/AU.json.gz)784 购/沽 IV 22.43%/22.32%，824 购 Δ +0.221、IV 22.87%，752 沽 Δ −0.272、IV 23.31%，近似购减沽 −0.44 点，非精确等 Delta。夜盘涨约 0.74% 之后不能沿用日盘希腊值。[GLD 5 月 21 日截面](https://optionskew.com/es/options/GLD)按 24 日余 148 天，ATM 24.38%，25Δ 购/沽 24.63%/24.95%，价差 −0.32 点。GVZ 25.59 反映更短期限。未核到同期 COMEX 双边期权链。

### 重算三种表达，均未到入场时点

1. **中期主方案。** [6 月标准金期权](https://www.cmegroup.com/markets/metals/precious/gold/calendar/options?videoId=6390645142112)美国 5 月 25 日到期，离 12 月 24 日有 152 天。[每张 100 盎司](https://www.cmegroup.com/markets/metals/precious/gold/specs/options?videoId=6374185538112)。暂用 GLD 24.38% 平波动率，F＝3708.6，T＝152/365。按未折现远期 Delta 求 K＝F×exp[σ²T/2−Φ⁻¹(Δ)σ√T]。0.35、0.15 对应 3989、4420，先查 **4000/4400 看涨价差**。按第五节模型（本地底稿 pricing.py）折现 Delta 约 +0.338/+0.154，估 121.20−43.93＝77.27 美元/盎司。IV 20%/29% 得 62.10/89.30，单独把上腿加 2 点得 65.46。只在现货日收重过 3695.18，10 年实际利率 ≥2.87%、DXY ≥106.11 且 SPDR 持金恢复增加时重新计算。届时合约须挂牌、两腿仍接近目标 Delta，含成本 ≤80 才考虑净值 0.25% 试仓。按上限亏损 8000 美元，保本 4080，净利上限 32000。该上限只适用于配对完整且及时处理行权的情形。若现货收破 3606.56 或价差回收减半即退，回收 140/220 分批退，最迟美东 4 月底前平，短腿提前指派与转成期货的风险必须能处理。
2. **突破确认。** 观察 6 月标准金 24 日高栏 3737.7 带 B 标记，取整 3740 做验证线。若已通过上段信用检验，6 月[微型金](https://www.cmegroup.com/markets/metals/precious/e-micro-gold/specs)连续两根 30 分钟线收在 3740 上，再回测守住才评估单手日内确认，3800 以上放弃。每手 10 盎司，名义上限 3.8 万美元。跌破 3683.8 立即止损，3850 或当日结算前退出。最差入价到止损约 1162 美元，跳空 5%/10% 为 1900/3800 美元，实际亏损可能更多。假设保证金 10%/20% 需 3800/7600 美元，另备追保，实际以经纪商为准。若 10% 压力已超净值 0.75% 或无法持续盯盘就不用期货，当前不启用。
3. **长债保护。** 需金价条件先成立、两场美债尾差均超 1 bp 且 30 年收益率突破 5.46%。届时以 TLT 79.67 为起点重查 3–6 个月 78/73 看跌价差，优先 −0.35/−0.15 Delta，最多付宽度三成即 1.50 美元/股，风险 0.25%，不与微型金同加。若收益率回到 5.35% 以下、黄金条件失效或组合回收减半即退，回收 3 美元或余期 30 天退。缺真实偏度、分红与报价，暂不配。若长端上涨纯由实际利率推动，黄金会受伤，若衰退使长债反弹，沽差可能归零。与油、美元、通胀相关敞口合并计损，不给对冲折扣。

## 七、AI 股票专项跟踪

**主因是资本开支回款分化和行业估值重排。** 指数在反弹，半导体 ETF 却在下跌。显著的负自由现金流出现在先建机房的环节。现有公告仍显示芯片销售、网络和设备需求在扩张，信用与 VIX 也未提示普遍强制去杠杆。

| 环节 | 截点前财报与指引，金额为十亿美元，另注除外 | 哪个变量会推翻判断 |
|---|---|---|
| 芯片与定价权 | [英伟达 11 月 17 日 FY27 三季报](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx)营收 115.844，去年 57.006。营业利润 77.520 对 36.010，利润率 66.9% 对 63.2%。经营现金流 48.253 减设备与无形资产 4.422 得简化 FCF 43.831，去年 23.750−1.637＝22.113 | 下季收入指引 130±3%，已排除中国数据中心计算收入。毛利率从约 74.8% 指向 71%–72%。中值推毛利 92.95，高于本季 86.676。在 71.5% 下收入跌至约 121.23 才会使毛利环比不增 |
| 芯片与网络 | [博通 FY26 四季度](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-fourth-quarter-and-fiscal-year-2026)AI 半导体收入 22.3，同比 +245%，下一季指引 26，集团 FCF 13.3 | 网络和定制芯片不能按总收入分别加总。看下一季能否兑现和应收周转 |
| 设备与存储 | [ASML 三季度](https://www.investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026)销售 117 亿欧元，其中装机服务及升级 33 亿欧元。[美光 12 月 17 日](https://investors.micron.com/news/press-release/2026/Micron-to-Invest-25-Billion-in-Marcy-New-York-for-its-First-U-S--Advanced-Packaging-Site-for-High-Bandwidth-Memory/default.aspx)拟为纽约 HBM 先进封装投入 250 亿美元 | 升级业务有在用设备支撑，远期扩产要看实际投产进度、良率与订单取消 |
| 电力与冷却 | [Vertiv 三季度](https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/)有机销售同比约增 55% | 负荷接入、供电和客户融资若推迟，远期订单对估值的支撑先下滑 |
| 云与商业化 | [Alphabet 三季度](https://abc.xyz/investor/events/event-details/2026/2026-Q3-Earnings-Call-2026-Ujou16CTw9/default.aspx)云收入 30.7，同比 +103%。资本支出 51.4，技术设施投入中约 65% 是服务器和网络，FCF −9.1，受 TPU 备货和欧盟罚款影响 | 看剔除一次性影响后，云利润和回款能否覆盖新折旧 |
| 基建与软件 | [甲骨文 12 月 14 日 FY27 二季度](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/default.aspx?trk=public_post_comment-text)收入 22.1、云 14.3，分别 +38%/+80%。IaaS +146%，SaaS +10%。经营现金流 6.4、FCF −24.4，反推资本支出约 30.8 | 提前交付令支出前移。全年支出指引 90–95，净现金支出约 70，后半年 FCF 预计约 −5，观察客户预付和供应商融资兑现 |

**估值与隐含风险。** [英伟达 17 至 24 日收盘](https://stockanalysis.com/stocks/nvda/history/?t=daily)从 137.77 到 141.83。冻结最新季稀释 EPS 2.70，单季简单年化市盈率 12.76→13.13 倍，[滚动市盈率](https://stockanalysis.com/stocks/nvda/statistics/)为 15.24 倍。用当季稀释加权 241.86 亿股近似，按美元与十亿股口径，简单年化现金收益率为 4×43.831÷(24.186×141.83)＝5.11%，只略高于 10 年美债。现金流强仍需增长兑现。[向 SEC 提交的财务说明](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm)披露俄亥俄项目分期生效的担保上限 1050 亿美元。担保是潜在信用敞口，不能当已实现亏损，也说明芯片商并未完全隔绝客户融资风险。

**为什么不直接追多软件、追空芯片。** IGV/SOXX 一周比价回报＝(104.87/141.76)÷(101.20/148.78)−1＝+8.76%。[IGV](https://optionskew.com/options/IGV)和[SOXX](https://optionskew.com/options/SOXX)30 天 IV 从 30.86%/52.45% 到 25.94%/44.28%，25Δ 购减沽为 −1.57/−6.07 点。芯片跌而 ATM IV 仍降，左尾保护相对昂贵。软件并非纯现金流资产，空芯片还会空掉盈利龙头。若甲骨文下修回款而英伟达毛利仍守上表门槛，再测多后者、空前者的 Beta 配比。若预付款改善或担保上升，撤掉该观察。近期没有核实到可隔离的财报前后波动率跳变，不做卖近买远。若软件也掉头，只按第三张卡重新评估大盘科技沽差。

## 八、中国 50／300／1000 专项跟踪

**更适合把 IM 当作下行信号，用 MO 限损，77 分排全球第二。** 大盘相对小盘的优势已延续一周，20 日结果仍显示小盘相对更强。IH 的抗跌集中在金融，IF 下跌但保护价格也在下行，两者都不足以单独做多。IM 方向最清楚，却有政策跳空、缩贴水、早盘空头回补三重风险。只保留第二张卡的反弹失败方案。

### 先统一交易日和价格口径

以下取北京 12 月 25 日日盘。以[商品仓 Wind 股指序列](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/radar_history.json)定交易日，再将[期权兼容仓历史](https://github.com/farfromexact/China-Options-Engine/blob/7da8736b4808821e2b321cc18f19a11f18fbc1f2/data/radar_history.json)和原始快照按日期连接。1、3、5、20 个交易日分别回到[12 月 24 日](https://github.com/farfromexact/China-Options-Engine/blob/7da8736b4808821e2b321cc18f19a11f18fbc1f2/data/snapshots/2026-12-24.json)、[22 日](https://github.com/farfromexact/China-Options-Engine/blob/7da8736b4808821e2b321cc18f19a11f18fbc1f2/data/snapshots/2026-12-22.json)、[18 日](https://github.com/farfromexact/China-Options-Engine/blob/7da8736b4808821e2b321cc18f19a11f18fbc1f2/data/snapshots/2026-12-18.json)、[11 月 27 日](https://github.com/farfromexact/China-Options-Engine/blob/7da8736b4808821e2b321cc18f19a11f18fbc1f2/data/snapshots/2026-11-27.json)，与[25 日](https://github.com/farfromexact/China-Options-Engine/blob/7da8736b4808821e2b321cc18f19a11f18fbc1f2/data/latest.json)比较。同月合约不切主连。历史表近 21 个交易日内缺 11 月 30 日、12 月 10、17、23 日，直接退 20 条会落到 11 月 20 日。日线以收盘对收盘，不套用相对昨结的涨跌幅。多周期变化均为现在减当时，收益率用比值减一。四数并列依次为 **1 / 3 / 5 / 20 日**。计算脚本（本地底稿 derivs.py） 分表（本地底稿 tables.py） 交叉检查（本地底稿 check.py）

### 期指量价、期限与风格

[权益日线](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)和期权仓 16 个合约的收、结、量、持仓、日增仓逐项一致。成交和持仓均为手，成交变化比较两个单日，持仓变化是两端净差。

| 合约 | 收盘 | 收益率 % | 成交 | 成交变化 | 持仓 | 持仓变化 |
|---|---:|---|---:|---|---:|---|
| IH2703 | 2706.4 | +0.00/−0.32/−0.73/−2.47 | 24858 | +6457/+1935/+1067/+4268 | 56961 | +2862/+1641/+1237/+23175 |
| IH2701 | 2742.0 | −0.02/−0.38/−0.89/−2.63 | 11037 | +642/−627/−3703/+6972 | 22207 | −19/−456/+1446/+18337 |
| IF2703 | 3837.0 | −0.48/−1.12/−1.95/−4.27 | 44816 | +7573/−7711/−7988/−9957 | 150770 | +4433/−162/+4791/+49917 |
| IF2701 | 3885.0 | −0.56/−1.29/−2.04/−4.15 | 24334 | +1300/−2918/−8333/+13444 | 64469 | +2282/+383/+1450/+52661 |
| IC2703 | 6181.6 | −1.25/−2.50/−2.20/+0.45 | 76902 | +8102/−6096/−12007/+18635 | 150389 | +5099/+378/−4997/+62834 |
| IC2701 | 6287.8 | −1.27/−2.45/−2.19/+0.36 | 30349 | +6565/−6280/−12013/+20636 | 62974 | +2343/+115/−2066/+54026 |
| IM2703 | 5807.2 | −1.84/−3.05/−2.90/+0.30 | 193140 | +17977/−3196/−8621/+103213 | 264488 | +18956/+11157/+4084/+129777 |
| IM2701 | 5904.8 | −1.90/−3.19/−3.06/+0.02 | 61221 | +2325/−6932/−21689/+41420 | 115544 | +5235/+1150/−5900/+98886 |

按持仓看，IF2706 收 3758.8、日跌 0.46%、成交 6833、持仓 69173、增 1166，基差 −144.04 点、简单年化 −7.70%。IM2706 相应为 5643.0、−1.76%、33851、122576、+4713、−287.48 点和 −10.11%。IH、IF、IC、IM 的 2 月收盘依次为 2722.0、3860.0、6230.2、5854.8，6 月为 2660.0、3758.8、6015.6、5643.0。四条曲线都向下。

下表用收盘基差，点数为期货减现货。年化＝(期货/现货−1)×365/剩余自然日，1、3、6 月余 21、84、175 天。未调股息、融券成本、保证金占用和跟踪误差。

| 品种 | 1 / 3 月基差 | 年化 % | 1 月基差变化 | 3 月基差变化 | 1 减 3 月 | 变化 | 3 减 6 月 | 变化 |
|---|---|---|---|---|---:|---|---:|---|
| IH | −9.70 / −45.30 | −6.13 / −7.15 | +6.92/+3.08/+6.27/+8.98 | +7.52/+4.88/+10.87/+14.38 | 35.6 | −0.6/−1.8/−4.6/−5.4 | 46.4 | +3.8/−1.4/−3.0/+7.0 |
| IF | −17.84 / −65.84 | −7.94 / −7.33 | +4.66/+3.11/+7.06/−7.98 | +8.06/+10.31/+11.66/−10.78 | 48.0 | −3.4/−7.2/−4.6/+2.8 | 78.2 | −1.4/−2.2/−7.4/+4.6 |
| IC | −29.97 / −136.17 | −8.25 / −9.37 | +13.08/+9.81/+19.50/+18.46 | +15.68/+8.81/+21.10/+23.26 | 106.2 | −2.6/+1.0/−1.6/−4.8 | 166.0 | −7.6/−6.8/−7.0/−12.6 |
| IM | −25.68 / −123.28 | −7.53 / −9.03 | +19.69/+7.79/+13.48/+53.43 | +24.89/+19.39/+26.48/+70.03 | 97.6 | −5.2/−11.6/−13.0/−16.6 | 164.2 | −8.0/−12.4/−12.8/−16.4 |

IM 两段跨期价差一周都压缩约 13 点。即便对空头而言，1 月的贴水负担已小于 3 月，仍隐含 25.68 点收敛成本。若现货不变、贴水收完，一手空头损失 5136 元。若反向买期货卖篮子，借券与分红都要付，缺可锁券源与分红预估，不把年化负基差当无风险收益。IM 3 月贴水收窄 24.89 点中，现货跌 133.89，期货跌 109。期指跌得较少足以产生这个结果。

| 3 月合约收盘收益率差，百分点 | 1 日 | 3 日 | 5 日 | 20 日 |
|---|---:|---:|---:|---:|
| IF 减 IH | −0.48 | −0.80 | −1.21 | −1.79 |
| IM 减 IF | −1.36 | −1.93 | −0.95 | +4.57 |
| IM 减 IH | −1.84 | −2.73 | −2.16 | +2.78 |

**相对价值。** 多 IH 空 IM 最能表达近期分化，多 IF 空 IM 手数更小，风险都不独立于 MO。[指数期货乘数](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/yjs/kj/jyxl_3495/202302/P020230301605501986986.pdf#page=11)按 IH/IF 每点 300 元、IC/IM 每点 200 元。3 月多 1 IF 对空 1 IM 的名义为 115.11 对 116.14 万元。多 10 IH 对空 7 IM 约 811.92 对 813.01 万元。IF/IH 中若偏向 50，多 17 IH 对空 12 IF 约 1380.26 对 1381.32 万元，合约数大。即使第一组用假设 15% 双边保证金且无优惠，约占 34.69 万，若多腿跌 5%、空腿涨 5%，约亏 11.56 万，跳空和临时提保可令损失更大。现货对数收益相关（本地底稿 supplement.py）1000 对 50 从 20 日 +0.23 变 5 日 −0.75，对 300 从 +0.89 变 +0.96。按 20 日数据，1000 对 300 的简单回归 Beta 约 0.889×32.14/9.12＝3.13，等名义配对还留下大量市场风险。只监测比价，不开相对价值仓。

### 周五有多少股票参与了反弹

[市场宽度](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-25/part-dfd280a3da56dd1c4cc1.parquet)和[25 日逐股](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)、[24 日逐股](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-24/part-f296029ef7f5a8928fbc.parquet)按 25 日成分对齐。最后一栏用两日收益率连乘，统计周四上涨者中周五已跌破周三收盘的数量。复算（本地底稿 cross.py）

| 样本 | 涨 / 跌 / 平 | 成交额，亿元 | 上涨股成交占比 | 中位涨跌 | 20 日收盘新低 / 可算 | 隔日跌穿 / 周四上涨 |
|---|---:|---:|---:|---:|---:|---:|
| 50 | 21 / 28 / 1 | 882.71 | 42.00% | −0.30% | 17 / 50 | 9 / 19 |
| 300 | 109 / 183 / 8 | 3054.81 | 31.33% | −0.44% | 92 / 300 | 67 / 143 |
| 500 | 153 / 334 / 13 | 2025.97 | 27.92% | −0.94% | 156 / 499 | 130 / 241 |
| 1000 | 198 / 785 / 17 | 2619.78 | 26.36% | −2.05% | 395 / 999 | 381 / 588 |
| 全 A | 735 / 4788 / 54 | 12349.95 | 24.50% | −3.21% | 2759 / 5551 | 不跨不同股票池外推 |

[申万一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/sector_rotation/trade_date=2026-12-25/part-7ed6f3ef07e242d88909.parquet)31 个中 26 个跌。电子跌 3.89%，一周跌 9.54%，成交占全市场 21.10%。银行和非银分别涨 0.75% 和 0.82%。剔除这两类后，50/300/1000 中上涨分别为 10/38、70/254、184/972，上涨成交占比变为 24.84%、21.61%、25.83%。金融解释了相当一部分大盘成交优势。成交占比不能直接换成对指数的点数贡献。千指周四反弹股中约 65% 一天内吐光涨幅，尾部更差，市值最小千股仅 33 涨、961 跌，仍有 6 家无有效收益。周一若仅大盘金融拉升，小盘难以受益。若小盘上涨家数过半，放弃偏空。

**资金的时间差。** [24 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-24/part-51948924956957e9fdd5.parquet)35 只净值已确认，按份额变化估算，50、300、500、1000 组净申赎约 −0.71、+31.45、−8.76、+11.59 亿元。[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-25/part-e11449a5a1e5eea1a860.parquet)35 只确认数为零，流量未知。期权仓 25 日腾讯口径 510050、510300、510500、512100 的总份额逐一等于权益仓 24 日数。以 510300 为例，股份增量 7.335 亿乘周五市价 3.978 得约 +29.18 亿，不能再算一笔周五流入。[24 日两融](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-24/part-cd1031951364772e5f2c.parquet)3898 家融资余额 20451.83 亿元、融券 224.75 亿元，可比融资净流出 13.97 亿元。[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-25/part-4ffa9f0c5898de86e011.parquet)无有效余额。[中金所排名](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cffex_member_positions/trade_date=2026-12-25/part-c374cf10bc90ae0325c0.parquet)IM2703 多单榜前 20 增 15763 手，空单榜前 20 增 15300 手。名单可能交叠，不能以两数之差断言机构净方向，更不能推断政策性资金净买卖。

**资金面和政策。** [25 日回购](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/report_input_latest.json)DR007 1.3009%，日 +5.36、周 −3.84 bp。R007 1.3973%，日 +5.89、周 +5.06 bp。两者利差从一周前 0.74 到 9.64 bp。GC007 1.440%，日 −1.5、周 +8 bp。跨年非银融资压力高于银行。[25 日债市](https://www.cls.cn/detail/2573075)逆回购与 MLF 合计净回笼 2405 亿元，北京 16:30 十年活跃券 260016 为 1.530%（+1.1 bp），30 年 1.925%（+0.2 bp）。10 年、30 年期国债期货主力分别收 110.450、119.260，日跌 0.06%、0.18%。离岸人民币前日偏强，外汇端压力并未同步加重。[11 月制造业 PMI](https://www.stats.gov.cn/sj/sjjd/202611/t20261130_1965954.html)49.4，大企业 49.6、小企业 47.8。[社融存量](https://news.10jqka.com.cn/20261214/c682857456.shtml)同比 +7%，实体人民币贷款 +4.5%，政府债 +14.3%。[前 11 月地产投资](https://www.stats.gov.cn/zwfwck/sjfb/202612/t20261215_1966081.html)同比 −22.1%。财政扩内需、[稳市机制讨论](https://www.csrc.gov.cn/csrc/c100028/c7680206/content.shtml)有助压低跳水概率，向小企业需求和回款传导仍有时滞。

### 早盘 30–45 分钟与收盘验证

[25 日期货五分钟](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-25/part-337153f51bf937f0df36.parquet)、[指数五分钟](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/index_intraday_5m/trade_date=2026-12-25/part-7c7194665e4eab4fbf37.parquet)均按区间终点，四组 1 月、3 月及现货各 48 根。10:00 至 10:15，IH2703 从 2722.8 升至 2724.0，IF 从 3862.4 降至 3859.4，IC 从 6263.6 降至 6231.6，IM 从 5886.6 降至 5846.4。9:40 至 13:45，IH/IM 比价由日内低点到高点，收盘略回落。趋势由小盘下跌主导，时间上早于收盘后政策消息。

| 时刻 | IM2701 | 该合约持仓 | 中证 1000 | 收盘基差或时点差 |
|---|---:|---:|---:|---:|
| 周四收盘 | 6019.0 | 110309 | 6064.37 | −45.37 |
| 10:00 | 5993.6 | 105515 | 6034.38 | −40.78 |
| 10:15 | 5953.6 | 105628 | 5998.80 | −45.20 |
| 13:45 | 5884.4 | 109029 | 5922.34 | −37.94 |
| 15:00 | 5904.8 | 115544 | 5930.48 | −25.68 |

IM2701 开 6020。前 30 分钟价跌减仓，包含平仓，无法靠持仓识别哪方主动。10:15 现货跌穿 6000，期货继续走低，持仓才微增。IM2703 持仓从前收 245532 降至 10:15 的 233494，收升至 264488。午后新开仓与对冲增加更可信，单纯空头回补不能解释全天。13:45 后 IM2701 回升 20.4 点，现货只回 8.14 点，约 60% 来自贴水收窄。若尾盘追反转，买到的现货修复很少。反过来，早盘跌势虽延续，也没充分理由隔周末裸空。

### 指数期权四周期检查

下列用 2027 年 1 月 15 日同一期权系列，优先中金所结算、缺失才看收盘。五日各标的共 15 组在快照与历史中核对一致。22 日全链 664/668，缺 HO2703 的 2475、2950 购沽四腿，未波及 1 月。25 日 672/672。IV 按 %，变动、RR、BF 按波动率百分点。RR25＝25Δ 购减沽，BF25＝两翼均值减 ATM。原始值先算后四舍五入，表中可能差 0.01。

| 系列 | 指标 | 当前 | Δ1 日 | Δ3 日 | Δ5 日 | Δ20 日 |
|---|---|---:|---:|---:|---:|---:|
| HO | ATM | 10.63 | −0.13 | −1.16 | −1.43 | −7.17 |
| HO | 25Δ 购 | 11.01 | −0.28 | −0.67 | −0.77 | −7.49 |
| HO | 25Δ 沽 | 11.11 | −0.15 | −1.03 | −1.71 | −6.79 |
| HO | 10Δ 购 | 12.14 | −0.24 | −1.22 | −1.04 | −8.61 |
| HO | 10Δ 沽 | 12.38 | +0.32 | −0.55 | −1.59 | −6.75 |
| HO | RR25 | −0.10 | −0.13 | +0.36 | +0.95 | −0.70 |
| HO | BF25 | 0.43 | −0.09 | +0.31 | +0.18 | +0.03 |
| IO | ATM | 14.76 | −0.31 | −0.78 | −1.26 | −7.18 |
| IO | 25Δ 购 | 15.12 | −0.13 | −0.52 | −0.96 | −8.40 |
| IO | 25Δ 沽 | 15.73 | −0.10 | −0.62 | −1.10 | −5.95 |
| IO | 10Δ 购 | 16.25 | −0.03 | −0.26 | −1.55 | −10.40 |
| IO | 10Δ 沽 | 17.48 | −0.68 | −1.33 | −1.65 | −5.31 |
| IO | RR25 | −0.61 | −0.03 | +0.09 | +0.14 | −2.45 |
| IO | BF25 | 0.67 | +0.19 | +0.21 | +0.23 | +0.01 |
| MO | ATM | 30.28 | +0.64 | +1.57 | +0.82 | −12.24 |
| MO | 25Δ 购 | 28.66 | +0.24 | +0.89 | −0.01 | −15.43 |
| MO | 25Δ 沽 | 33.81 | +1.13 | +2.96 | +2.23 | +0.42 |
| MO | 10Δ 购 | 29.87 | +0.82 | +1.99 | +0.47 | −15.33 |
| MO | 10Δ 沽 | 37.98 | +1.77 | +3.73 | +2.32 | −4.45 |
| MO | RR25 | −5.14 | −0.89 | −2.07 | −2.24 | −15.85 |
| MO | BF25 | 0.95 | +0.05 | +0.35 | +0.28 | +4.73 |

| 系列 | 量仓与沽购比 | 当前 | Δ1 日 | Δ3 日 | Δ5 日 | Δ20 日 |
|---|---|---:|---:|---:|---:|---:|
| HO | 成交 | 17715 | +2411 | +999 | +6354 | +11654 |
| HO | 持仓 | 35922 | +516 | +4098 | +9111 | +29074 |
| HO | 成交 PCR | 0.577 | +0.002 | −0.024 | −0.066 | −0.003 |
| HO | 持仓 PCR | 0.625 | +0.005 | −0.049 | −0.106 | −0.425 |
| IO | 成交 | 54300 | +12140 | −4871 | +9142 | +31253 |
| IO | 持仓 | 101482 | +1252 | +9924 | +27407 | +82408 |
| IO | 成交 PCR | 0.610 | +0.030 | −0.102 | −0.027 | +0.039 |
| IO | 持仓 PCR | 0.579 | −0.016 | −0.046 | −0.083 | −0.357 |
| MO | 成交 | 299842 | +63395 | +42018 | +81002 | +236618 |
| MO | 持仓 | 204310 | +13420 | +35619 | +54652 | +161738 |
| MO | 成交 PCR | 0.965 | +0.082 | +0.095 | +0.224 | +0.347 |
| MO | 持仓 PCR | 0.691 | −0.046 | −0.111 | −0.162 | −0.171 |

**判断。** HO 的远虚沽日涨 0.32 点，但五日仍降 1.59，不能认定避险全面升温。IO 两翼总体回落，购增仓 1435 手、沽减 183 手。MO 25Δ 沽五日涨 2.23、购几乎不动，10Δ 沽单日涨 1.77。成交 PCR 上升，持仓 PCR 反降，因购增 10913 手、沽仅增 2507。日内对冲换手比单边买沽囤仓更符合数据，无法辨认所有主动买卖。11 月 27 日 IM2701 收 5903.8，较前结 5367.2 接近涨 10%，当日 MO 远期比期货结算高 91.59 点。20 日 RR 的大跌包含上次极端右翼的消退和期限缩短。

**价格口径敏感性。** [买卖中价](https://github.com/farfromexact/China-Options-Engine/blob/7da8736b4808821e2b321cc18f19a11f18fbc1f2/data/radar_latest.json)过滤极宽价差后，1 月 HO/IO/MO 平值 IV 为 10.60/14.74/30.41%，RR 为 −0.22/−0.64/−4.97。[权益仓收盘估计](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet)为 10.61/14.71/30.19%，RR −0.31/−0.61/−5.05。定性一致。[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-24/part-555ec03de6923816fb59.parquet)到[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)，MO 平值从 6100 一档购沽均值 28.59% 移到 5900 的 30.19%。固定 5900 则 30.235%→30.19%，固定 5600 沽 33.50%→33.67%。市场走到了左翼，保护成本上升有一部分是档位变化。商品仓 14 腿收盘模型给出 28.984%→30.282%，其部分翼缺失，不填零。权益仓 1 月 MO 成交/持仓 298976/205176 与上表有差，故主表量仓始终用期权仓，权益仓限用于交叉验证和逐腿风险。

### 期限、Gamma 迁移和合成远期

下表 Gamma 取 1 月同一行权价的绝对敞口峰值，括号为每变动 1% 的模型量级，亿元。按当前、1、3、5、20 日前排列，期限差同序。仅能描述集中位置，客户和做市商净正负未知。

| 系列 | 1 / 2 / 3 / 6 月 ATM IV % | 1 月减 3 月，点 | Gamma 首峰及规模 |
|---|---|---|---|
| HO | 10.63 / 11.54 / 13.19 / 13.77 | −2.56 / −2.09 / −1.71 / −1.43 / +1.48 | 2750(2.38) / 2750(2.25) / 2800(2.08) / 2800(1.67) / 2800(0.16) |
| IO | 14.76 / 15.09 / 16.33 / 17.04 | −1.57 / −1.38 / −1.12 / −1.23 / +1.91 | 4000(5.81) / 4000(6.36) / 4000(5.76) / 4000(3.92) / 4000(0.36) |
| MO | 30.28 / 27.78 / 27.59 / 27.59 | +2.69 / +2.49 / +1.99 / +1.18 / +5.49 | 6200(5.25) / 6200(5.65) / 6200(5.35) / 6200(4.48) / 5500(0.46) |

HO 峰从 2800 降到 2750，最接近现货。IO 峰仍在 4000，MO 主峰仍在上方 6200，第二峰 6000 约 4.60 亿元。MO 收盘已离开主峰，不能用 6200 机械预测回归。

下面比较期权仓合成远期与同到期期货结算，差为前者减后者，历史列为当日差值，单位均为点。

| 系列 | 当前合成 / 期货结算 | 当前差 | 1 日前 | 3 日前 | 5 日前 | 20 日前 |
|---|---|---:|---:|---:|---:|---:|
| HO2701 | 2745.13 / 2745.40 | −0.27 | 1.10 | 2.90 | 5.96 | 12.63 |
| HO2703 | 2710.95 / 2710.60 | 0.35 | 1.93 | 5.07 | 7.05 | 9.90 |
| IO2701 | 3890.19 / 3892.80 | −2.61 | 0.47 | 1.54 | 10.36 | 19.81 |
| IO2703 | 3845.67 / 3842.80 | 2.87 | 4.14 | 4.82 | 16.51 | 24.21 |
| MO2701 | 5911.92 / 5909.60 | 2.32 | −1.98 | −5.40 | 7.10 | 91.59 |
| MO2703 | 5817.00 / 5806.60 | 10.40 | 0.88 | 2.45 | 17.60 | 66.86 |

**实际能否锁住。** 用逐执行价复核（本地底稿 supplement.py），K＋exp(rT)×(购−沽)近似合成远期。IO 3 月 3800 至 4000 五档最后成交对 IF 收盘的差额中位数 8.22→13.17 点。25 日 3900 档以 96.0、147.2、年率 1.5%、84 天算 3848.62，比 IF 收高 11.62。要卖合成、买期货，按可见购买一 95 和沽卖一 154 重算只剩 3.80，五档中位数只余 1.73，且没扣期货买价和费用。盘口各仅一张，同档须三组期权才配一手 IF，收盘也不同步。MO2703 合成差从 0.88 到 10.40 需复核盘口。两者都不列套利单。

### 现货波动、ETF 替代与结构选择

实现波动率（本地底稿 supplement.py）以指数收盘对数收益样本标准差乘 √252 算。5 / 10 / 20 日分别为上证 50 的 3.68 / 4.64 / 5.07%，沪深 300 的 5.92 / 5.68 / 9.12%，中证 500 的 22.31 / 16.73 / 25.13%，中证 1000 的 33.51 / 24.13 / 32.14%。1 月 HO、IO、MO 的 IV 减 20 日实现为 +5.56、+5.64、−1.86 点。换 10 日后 MO 还贵 6.15 点，方向判断比单纯买波动更重要。

[权益仓 ETF 期限表](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet)与[逐腿计算](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)。1、2、3 月到期分别为 27、24、24 日，下表除期限外均为 1 月系列。Gamma 为按执行价汇总的首峰，箭头指周四到周五。缺失不做插值。

| ETF | ATM IV 1 / 2 / 3 月 % | RV20 % | RR25 | 成交 / 持仓 PCR | 成交 | 持仓及日变 | Gamma 峰 |
|---|---|---:|---:|---|---:|---:|---|
| 510050 | 10.55 / 12.00 / 13.69 | 7.86 | −0.58 | 0.818 / 0.929 | 328099 | 697036，+21350 | 2.85→2.85 |
| 510300 | 14.87 / 15.74 / 16.64 | 7.90 | 缺 | 0.809 / 0.895 | 286065 | 555582，+22427 | 4.1→4.0 |
| 159919 | 14.46 / 15.64 / 16.73 | 8.29 | −0.85 | 0.509 / 0.590 | 31669 | 51820，+5039 | 4.2→4.3 |
| 510500 | 26.57 / 27.29 / 27.04 | 23.15 | −2.56 | 0.962 / 0.947 | 774275 | 636224，+37159 | 6.5→6.5 |

**交易选择。** IC 只用 510500、IO 或 MO 代理，后两者分别有大盘风格与小盘左尾偏差。ETF 与指数到期还错开 12 天，跨事件数量、派息和交收方式都不同。500 ETF 沽翼较千指便宜，但 500 的隔日跌穿比例也较低，不能按同一风险定价。

- **长短 Gamma。** HO 和 IO 的 IV 高过近期实现，假期短 Gamma 的尾部损失仍大。有限损失铁蝶在政策跳涨时也会打到翼端，不开。MO 方向用竖式沽差，卖出较贵的下腿，限制净 Vega 与时间损耗。止盈提前于 5600，接近下腿时 Gamma、Vega 均可翻负。
- **日历、对角与蝶式。** MO 1–3 月远期波动粗算 √[(84×27.59²−21×30.28²)/63]＝26.63%。卖近买远能卖到倒挂，但短近月 Gamma 正对周末和 PMI，长远月 Vega 无法精确对冲。反做承担近月损耗和远月尾部，均放弃。5900/5700/5500 对称沽蝶需要到期靠近 5700，若直接跌穿 5500 到期保护消失。看涨价差等政策带来连续宽度修复再重估。当前唯一进入统一榜单的中国表达仍是第五节的 MO 方案。

## 九、今日事件日历

以下全部为北京时间。美国东部冬令时加 13 小时，中部加 14 小时，东京减 1 小时。未来 24 小时至 12 月 27 日 10:03，未来七天至 2027 年 1 月 2 日 10:03。下列为当时已知的安排或常规时刻推算，未使用任何后续结果。

| 时间 | 事件与证据 | 交易处理 |
|---|---|---|
| 未来 24 小时，全段 | 海湾与红海[航行通报](https://www.ukmto.org/-/media/ukmto/products/20261225-ukmto_warning_270_26.pdf?rev=56a8685a8e0d4a2591d908f74bd964ea#page=1)、装船与保险变化，芯片法案签署状态及中方回应，均无预定时刻 | 休市无法保证止损。保留现金，核对实际减运，消息重复不计第二次冲击 |
| 12 月 27 日周日 09:30 | [统计局工业经济效益](https://www.stats.gov.cn/sj/fbrc/bnxxfb/)，看前 11 月利润、应收和存货 | 周一开盘先等 45 分钟，若盈利和小盘宽度共同改善，撤销 MO |
| 28 日周一 07:00 / 07:50 | [CME 原油](https://www.cmegroup.com/markets/energy/crude-oil/micro-wti-crude-oil/specs/options)和[黄金](https://www.cmegroup.com/markets/metals/precious/gold/specs/options?videoId=6374185538112)按周日芝加哥 17:00 常规重开。[日银 12 月会议意见摘要](https://www.boj.or.jp/en/about/calendar) | 不在首笔成交追价，比较 2、3 月月差。日元若急升，先降科技和小盘合计方向风险 |
| 28 日 09:00 / 09:30 起 | 国内商品日盘、A 股与股指日盘。28–31 日早盘核对央行操作公告、R007 与 DR007，金额待定 | 先看 SC 夜盘涨幅能否保留。股指只在第五节的同步观测窗口决策 |
| 28 日 21:30 / 22:30 | [美国商品贸易与零售、批发库存初值](https://www.usbank.com/content/dam/usbank/en/documents/pdfs/corporate-and-commercial-banking/econ-weekly-pdf-12-23-26.pdf#page=8)，随后[美股常规开盘](https://www.nyse.com/trade/hours-calendars?icid=SGLPUWCENMSFATHCK02&lid=SGENCGGCGMITLForeignExchange) | 22:30 后观察芯片、软件与宽度，最早 23:00 重新评分 QQQ |
| 29 日周二 00:30 / 02:00，30 日周三 02:00 | [财政部排期](https://home.treasury.gov/system/files/221/Tentative-Auction-Schedule.pdf#page=1)与[25 日预告](https://financeintime.com/news/2026/12/25/the-last-week-of-2026-brings-183-billion-of-note-sales-and-the-fed-s-minutes)。[2 年 690 亿](https://tbilldesk.com/auctions/2026-12-28-2-year-note-91282csc6/)、[5 年 700 亿](https://tbilldesk.com/auctions/2026-12-28-5-year-note-91282csd4/)、[7 年 440 亿](https://tbilldesk.com/auctions/2026-12-29-7-year-note-91282cse2/)美元竞争投标依次截止，公告均为 23 日 | 每场前先降净久期，不预押尾差。记录发行前收益率、投标倍数与交易商分配，连续走弱才复核金债组合 |
| 29 日 22:00 | [美国 FHFA 与凯斯席勒房价](https://www.usbank.com/content/dam/usbank/en/documents/pdfs/corporate-and-commercial-banking/econ-weekly-pdf-12-23-26.pdf#page=8) | 若中段利率跳升而信用稳定，避免把地产数据单独当股市转空 |
| 30 日日盘 | [香港 12 月股指期货最后交易及指数期权到期](https://www.hkex.com.hk/-/media/HKEX-Market/Services/Circulars-and-Notices/Participant-and-Members-Circulars/HKFE/2025/MO_DT_120_25_c.pdf#page=5)，31 日最终结算 | 移仓造成的价差不计入 A 股方向验证，降低临近到期的裸露 Gamma |
| 30 日 22:45 / 23:30 | [芝加哥 PMI](https://www.usbank.com/content/dam/usbank/en/documents/pdfs/corporate-and-commercial-banking/econ-weekly-pdf-12-23-26.pdf#page=8)，[EIA 周度库存](https://www.eia.gov/petroleum/supply/weekly/schedule.php)按常规周三时点，未见特别顺延 | EIA 前若无实物流失减半油仓。原油和成品油继续累库且月差回落时退出，不裸卖波动 |
| 31 日周四 03:00 / 04:30 | [联储 12 月 8–9 日会议纪要](https://www.federalreserve.gov/newsevents/2026-december.htm)、[CFTC 持仓](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm?page=1)按公布日程 | 若 QQQ 已升级，纪要前至少减半 Delta 和 Vega，留限损价差。持仓是滞后截面 |
| 31 日 09:30 | [中国 12 月 PMI](https://www.stats.gov.cn/sj/fbrc/bnxxfb/)，重点为新订单和小企业 | 若前一日仍持 MO，先降半仓或单组平仓，数据强且宽度恢复则清仓，最晚 14:45 退出 |
| 31 日 12:00 / 12:30 及晚间 | [港股股票期权与主要股指期权、期货半日市](https://www.hkex.com.hk/-/media/HKEX-Market/Services/Circulars-and-Notices/Participant-and-Members-Circulars/SEHK/2026/MO_DT_247_26_c.pdf#page=2)，相应下午与夜间交易受限。[上期所](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834540.html)及[上期能源](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834543.html)无当晚夜盘 | 午前处理香港到期和对冲，国内商品日盘结束前检查节假日保证金，不依靠当晚补救 |
| 31 日 21:30 | [美国初请失业金](https://www.usbank.com/content/dam/usbank/en/documents/pdfs/corporate-and-commercial-banking/econ-weekly-pdf-12-23-26.pdf#page=8)，12 月 23 日调查预期 18.8 万，前值 18.1 万 | 假日周噪声高。仅在美元、短端同步反应时调整风险，不围绕单点增加 Vega |
| 1 月 1 日至 2 日 10:03 | [沪市元旦休市](https://www.sse.com.cn/disclosure/dealinstruc/closed/)、[香港假期安排](https://www.hkex.com.hk/-/media/HKEX-Market/Services/Circulars-and-Notices/Participant-and-Members-Circulars/SEHK/2026/MO_DT_247_26_c.pdf#page=2)、[美股元旦休市](https://www.nyse.com/trade/hours-calendars?icid=SGLPUWCENMSFATHCK02&lid=SGENCGGCGMITLForeignExchange)与周末 | 现金优先。保留的尾部结构按全额权利金归零做压力测试，假期无自动展期 |

**排除误报。** [联储本月日历](https://www.federalreserve.gov/newsevents/2026-december.htm)未核实七天内另有政策会议或已定的重要公开讲话。OPEC+ 未核到窗口内新配额会议，按突发消息看待。主要 AI 公司没有核实到本周新的正式财报时点，滚动财报网页缺可靠截点，不能据此卖财报波动。全国财政工作会议已作背景，未核到下一次中国重要政策会议的明确时刻。中国 CPI/PPI 本月于 9 日发布，未确认本窗口再发布或有新的社融信贷发布日期。

**窗口外的风险边界。** [ISM](https://www.ismworld.org/supply-management-news-and-reports/reports/rob-report-calendar)制造业、服务业分别排在 1 月 5、7 日 23:00。[美国劳工统计局](https://www.bls.gov/schedule/2027/01_sched_list.htm)排定 5 日 23:00 职位空缺，8 日 21:30 非农，13 日 21:30 CPI，14 日 21:30 PPI。[零售销售](https://www.census.gov/retail/release_schedule.html)1 月 15 日按常规为 21:30，[PCE](https://www.bea.gov/data/personal-consumption-expenditures-price-index)下次为 1 月 28 日，具体时分复核后再交易。按[中金所合约信息](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)与[期权到期表](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet)，1 月 15 日、2 月 19 日、3 月 19 日分别是对应股指期货交割和指数期权到期日，主要 ETF 期权下一次是 1 月 27 日。以上均在七日窗外，当前三张交易卡均计划在行权周前平仓。

## 十、今日行动清单

A. 今天可以立即建立的仓位为零，继续空仓。  
B. 只保留周一两笔条件方案，WTI 2 月 83/89 看涨价差等近月和月差同步上破，MO 1 月 5900/5600 看跌价差等 IM 反弹失败且宽度仍弱，分别限付 1.60 美元/桶、82 点。  
C. 观察软件是否补跌再评 QQQ，黄金等实际利率与美元偏强时独立突破，长债等拍卖验证。  
D. 撤销旧郑棉方案，避免裸空 IM、追油价跳空、裸卖节日波动及把合成远期账面差当成已锁定利润。
