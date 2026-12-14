# 全球跨资产 Radar｜加息周长债反弹，下一段收益还剩多少？

北京时间信息截点 2026-12-14 20:40。锁定[权益仓 9e8d064b1cacb3febd322cbdfa11f2059f8c2c14](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_screen.json)和[商品仓 fc6079cf0f6858b3ae165259a50b0b01cf962d8c](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/radar_screen.json)。北京时间当晚 20:42–21:00 查阅下列公开资料，只取截点前可见内容。海外收盘按当地日期，中国均用北京时间。

## 1. 结论

**继续空仓。** 若只追踪一笔新仓，我会等美国生产者价格公布，再检查 20 年以上美债 ETF（TLT）的买价。美联储[12 月 9 日加息 25 个基点](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)，但[30 年收益率一周已降 11 个基点](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value_month=202612)。按[12 月 11 日收盘 81.78 美元](https://www.ishares.com/us/products/239454/ishares-20-year-treasury-bond-etf)，再走出 8 个基点的有利行情也只给出约 1.21 倍净盈亏比。按[14 日 07:30 美东盘前 82.03](https://stockanalysis.com/etf/tlt/history/)测算，净盈亏比进一步降至 0.92。未来两三个美国交易日偏向长债高位震荡，确信度中等偏低。15 日数据若降温，仍须验证 81.56–81.63 美元内是否有真实卖价。涨过头、跌破支撑或收益只够回到前高，都放弃。

## 2. 全球仪表盘

**周内长债上涨主要来自实际利率下降，单看周五则容易得出另一种解释。** 美国财政部 12 月[名义曲线](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value_month=202612)与[实际曲线](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_real_yield_curve&field_tdr_date_value_month=202612)按同日同期限相减。日变对 10 日，周变对 4 日。

| 美国 12 月 11 日 | 水平 | 日变 bp | 周变 bp | 含义 |
|---|---:|---:|---:|---|
| 2 年 / 5 年 | 4.74% / 4.73% | −4 / −5 | −5 / −12 | 中段反弹也很强 |
| 10 年 / 30 年 | 4.88% / 5.26% | −5 / −4 | −13 / −11 | 超长端没有领涨 |
| 10 年 / 30 年实际 | 2.79% / 3.17% | −1 / −1 | −11 / −9 | 实际折现率下降 |
| 10 年通胀补偿近似值 | 2.09% | −4 | −2 | 周五通胀补偿降幅超过全周 |
| 30 年减 2 年 / 10 年减 2 年 | 52 / 14 bp | 0 / −1 | −6 / −8 | 曲线趋平 |

下表同样比较 11 日与 10、4 日。汇率为资讯商日线，指数为点，股票与黄金报美元。国内仓[Wind 跨市场逐项记录](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cross_asset/trade_date=2026-12-11/part-3a021ccb52f8515a5a5d.parquet)于 12 日 10:37 左右取得，归入下一 A 股会话，不能拿来解释 11 日 A 股尾盘。

| 市场 | 11 日值 | 日变 | 周变 | 解读 |
|---|---:|---:|---:|---|
| [美元指数](https://www.investing.com/indices/usdollar-historical-data) / [欧元兑美元](https://www.investing.com/currencies/eur-usd-historical-data) | 105.51 / 1.0784 | −0.16% / +0.20% | +0.58% / −0.40% | 美元周内仍强 |
| [美元兑日元](https://www.investing.com/currencies/usd-jpy-historical-data) / [离岸人民币](https://www.investing.com/currencies/usd-cnh-historical-data) | 161.39 / 6.6850 | −0.14% / +0.03% | +0.43% / +0.29% | 亚洲货币没有同步受惠 |
| [标普 500](https://fred.stlouisfed.org/series/SP500) / [纳斯达克综合](https://fred.stlouisfed.org/series/NASDAQCOM) | 7,066.17 / 23,587.96 | +0.28% / +1.09% | −3.16% / −2.48% | 周五收复部分跌幅，见[标普](https://www.investing.com/indices/us-spx-500-historical-data)和[纳指](https://www.investing.com/indices/nasdaq-composite-historical-data)日线 |
| [Cboe VIX](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv) / [债市 MOVE](https://www.investing.com/indices/ice-bofaml-move-historical-data) | 23.25 / 87.59 | −2.98 / +1.74% | +1.58 / −3.14% | VIX 变化为点，股债保护需求分化 |
| [现货金](https://www.investing.com/currencies/xau-usd-historical-data) / [WTI 连续口径](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cross_asset/trade_date=2026-12-11/part-3a021ccb52f8515a5a5d.parquet) | 3,730.74/盎司、76.95/桶 | +1.31% / −5.43% | −1.58% / −7.37% | 连续油价只作方向参照 |

权益仓 11 日 VIX 重复了[10 日的 26.23](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cross_asset/trade_date=2026-12-10/part-11e212759a6f80b3aab3.parquet)，采用 Cboe 的 **23.25**。11 日数值在北京 12 日 10:37:39 取得，已晚于[交易所常规发布时段](https://cdn.cboe.com/resources/indices/Volatility_Index_Methodology_Cboe_Volatility_Index.pdf#page=8)，沿用前值的原因未明。恐慌有所消退，但仍高于上周。Wind 的美元指数 105.4948、离岸人民币 6.6859 与表内外汇切点略有不同，不影响方向。[ICE 美高收益债利差](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)截至可核的 10 日为 376 bp，较 9 日宽 11、较 4 日宽 21。缺 11 日同步利差、全美涨跌家数和杠杆头寸，尚不能确认信用压力已经解除。

**中国股强债亦强，但近月期货相对现货转弱。** [14 日 15:00 现货与期指](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/index_derivatives/radar_latest.json)采用 12 月合约收盘减现货，日、五日变化按[同合约历史](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/index_derivatives/radar_history.json)重算。点数未年化。

| 指数 / 期指 | 现货 | 日 / 五日收益 | 期指收盘 | 基差 | 基差日 / 五日变动 |
|---|---:|---:|---:|---:|---:|
| 上证 50 / IH2612 | 2,795.67 | −0.14% / −0.94% | 2,787.8 | −7.87 | −1.33 / +10.81 |
| 沪深 300 / IF2612 | 3,998.25 | +0.21% / +0.10% | 3,989.8 | −8.45 | −0.10 / +11.65 |
| 中证 500 / IC2612 | 6,522.50 | +0.55% / +2.64% | 6,513.0 | −9.50 | −10.42 / +16.84 |
| 中证 1000 / IM2612 | 6,173.74 | +0.62% / +3.24% | 6,167.6 | −6.14 | −12.83 / +13.51 |

[国债期货 3 月合约](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/treasury_futures/latest.json)收盘每百元面值净价，括号为对[11 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/treasury_futures/snapshots/2026-12-11.json)和[7 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/treasury_futures/snapshots/2026-12-07.json)收盘的净价点变化。TS2703 两年 102.872（+0.024/+0.088），TF2703 五年 107.240（+0.055/+0.235），T2703 十年 110.665（+0.085/+0.345），TL2703 三十年 119.83（+0.34/+1.19）。没有最便宜可交割券与转换因子，不把净价点换成收益率或配平手数。

[11 日银行间加权](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/funding/latest.json) DR001/DR007 为 1.2423%/1.2778%，R001/R007 为 1.2512%/1.3152%。R007 比 DR007 高 3.74 bp，对照[10 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/funding/snapshots/2026-12-10.json)的 3.89 和[4 日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/funding/snapshots/2026-12-04.json)的 2.41，较一周前稍宽。[14 日 15:30 交易所五分钟末值](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/funding_intraday/part-001.json) GC001/GC007 为 1.030%/1.275%，不能替代当日银行间加权。股指走强尚缺全市场新增杠杆的同步印证。

## 3. 当前定价与关键分歧

**买长债是在赌通胀回落，还是在赌市场愿意用更低的实际回报持有长债？** [美联储 12 月 9 日声明](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)把政策区间调到 4%–4.25%，[同日预测表第 1 表](https://www.federalreserve.gov/monetarypolicy/files/fomcprojtabl20261209.pdf#page=2)给出 2027 年底政策利率中位数 4.6%。这是委员判断。2 年国债 4.74% 与政策中点之差 61.5 bp 还包含期限和流动性补偿，不能据此数加息次数。

按第 2 章曲线，从 8 日到 9 日，10 年名义从 5.01% 降至 4.92%，实际从 2.88% 降到 2.81%，大部分变化来自实际端。10 日到 11 日，名义回落 5 bp 中约 4 bp 来自通胀补偿。**本周只看到油价再跌还不够。** 若核心价格黏性不减，长端所需的实际回报又止跌，油价带来的好处可能只在通胀补偿里兑现。反证是中段与超长端利率继续一起下降、信用利差停止扩大，同时股票也有更多行业恢复。后一种组合更符合广泛的折现率改善。

**原油的两组证据指向不同期限。** [美国 EIA 12 月 9 日发布、截至 4 日的周表](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_NUS_W.htm)显示，剔除租区库存的商业原油由 4.22194 亿桶升至 4.24555 亿桶，汽油增加 441.5 万桶。成品端也累库，需求承接存疑，缺同步裂解价差、开工与进出口分解，不能直接推炼厂利润。[EIA 12 月 8 日展望](https://www.eia.gov/pressroom/releases/press595.php)认为中东替代运输路径有助全球补库。相反，[国内原油 SC2701、SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-005.json)收 562.8、546.4 元/桶，近月仍贵 16.4 元，结算差 13.5 元。区域交付溢价仍在，物流中断可推翻单边通缩判断。

SC2702 从前收 558.2 到[12 日 02:30 夜盘末根](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-020.json) 547.6，再到日收 546.4，跌幅约九成已在夜盘发生。[14 日美联社早盘报道](https://apnews.com/article/stocks-markets-rates-ai-oil-12f8d875dd55c856d37575647ac9437c)中布伦特由周五 84.77 反弹至 85.68 美元，美元兑日元 161.85。盘中异步价格不作套利依据。美债利率仍高有利美元持有收益，若日本收紧、日元融资反向平仓，美元兑日元可能先跌，美元兑人民币却因风险偏好下滑而升。没有借贷与远期点，无法把即期变动当作套息收益。人民币走弱还会抵消部分美元油价跌幅。

## 4. 统一机会榜

评级衡量研究优先级。五项依次为逻辑、赔率、催化、价格与期限、拥挤与技术，上限 25、25、20、15、15。按 11 日常规收盘统一评分，未把条件成交价的好处加进评分。14 日盘前的异步观测只更新取舍。

| 候选工具与方向 | 参考价及观察期 | 五项评分 | 总分 | 行动与理由 |
|---|---|---|---:|---|
| 1. 做多 [TLT](https://www.ishares.com/us/products/239454/ishares-20-year-treasury-bond-etf) 1 份 | 81.78 美元，15 日开盘后至 16 日收盘前 | 19/13/17/9/9 | 67 | 催化明确，周内涨幅已消耗空间，等第 5 章条件 |
| 2. 做多 [7–10 年美债 ETF IEF](https://www.ishares.com/us/products/239456/ishares-710-year-treasury-bond-etf) 2 份 | 每份 91.73 美元，同期 | 16/11/16/9/8 | 60 | 更直接暴露于政策路径，加息后仍有反向风险，作替代对照 |
| 3. 做多 [英伟达 NVDA](https://stockanalysis.com/stocks/nvda/history/) 1 股 | 127.53 美元，观察至 18 日常规收盘 | 不评分，缺目标价依据 | — | 现金转化优于云客户，但缺可以把存储厂指引换成其股价目标的依据 |

TLT 在相近利率敞口下占用本金少，但中段本周已跑赢超长端。两只债基都因缺少能证明单边拥挤的独立证据扣分。**去掉利率方向，最值得继续查的是算力供货商的现金回收。** 它与 A 股小盘反弹的驱动因素不同，却也怕实际利率上跳。英伟达不能用一个季度的强现金流抵消下一期库存和回款风险。黄金还需要看到投资资金回流，排在上述观察项之后。

## 5. 交易卡｜利率下行带来的利润，得从实际买价算起

**TLT 只列条件研究。** 美元现金、无杠杆。用[12 月 9–11 日 TLT 日线](https://stockanalysis.com/etf/tlt/history/)的 9 日收盘 81.07 作为失效价，跌回这里意味着 10、11 日收盘涨幅全部消失。10 日收盘 81.55 是要求保住的后一段起点。两条均为本轮判断，未证实具有统计优势。

1. [美国劳工统计局 11 月 13 日原报](https://www.bls.gov/news.release/archives/ppi_11132026.htm)显示 10 月最终需求 PPI 季调环比 +0.3%，扣食品、能源、贸易服务后 +0.5%。15 日 08:30 美东时间，只有 11 月两项均低于同口径前值才继续，修订时用同次发布前值。比较的是降温幅度，未假定市场共识。
2. 15 日 09:30 美东常规开盘后，待两只 ETF 都有开盘成交，核同一时刻的可交易报价。IEF 买一至少守住[10 日收盘 91.52](https://stockanalysis.com/etf/ief/history/)，TLT 买一不低于 81.55 且卖一不超过 81.63。按每美分一档、买卖至少差一档的普通非锁定报价研究，卖一最低 81.56。若实际价差更宽，最低卖价同步上移。只评估开盘后首次可同步核验的机会，不追单。停牌、不同步、价差推高总成本或任一门槛不符即取消。截点尚未发布数据，触发未发生。
3. 目标以**成交后**组合收益率再降 8 bp 演算，取自 8 日到 10 日 30 年利率的降幅尺度。组合有效久期 14.97 年，设成交价为 P，近似目标为 P×1.011976。忽略凸性和成分券非平行变化。止损按 81.07 计划卖出，最晚 16 日 15:50 美东退出，预留收盘前 10 分钟。计划成交不保证实现。

入场按可成交卖价，另按每份 0.03 美元预留出场价差、双边手续费与滑点，避免再扣一次入场价差。另留 0.02 覆盖两天现金机会成本与跟踪偏差，不借款。按[基金分派日历](https://www.ishares.com/us/literature/shareholder-letters/isharesandblackrocketfsdistributionschedule.pdf)，下次计划除息在 18 日，窗口内不另加派息。下表按目标向下取到美分，与计划退出二选一，未碰目标或止损就按时间退出。

| 1 份 TLT，美元 | 有利目标与净利 | 时间到、价格未动 | 计划净损 | 净盈亏比 / 两态保本胜率 |
|---|---:|---:|---:|---:|
| 14 日盘前参考 82.03 | 83.01 / +0.93 | −0.05 | 1.01 | 0.92 / 52.1% |
| 11 日收盘参考 81.78 | 82.75 / +0.92 | −0.05 | 0.76 | 1.21 / 45.2% |
| 条件成交 81.63 | 82.60 / +0.92 | −0.05 | 0.61 | 1.51 / 39.9% |
| 条件成交 81.56 | 82.53 / +0.92 | −0.05 | 0.54 | 1.70 / 37.0% |

**卖一最多只有八档。** 主观要求目标净利至少覆盖计划损失的 1.5 倍，令总成本为 c，则 0.011976P−c ≥ 1.5×(P−81.07+c)。按 c=0.05 得 P≤81.6385，与买一、卖一约束相交，满足条件的卖价是 81.56 至 81.63。这里用美分档作假设，参见[美国证交会 6 月 11 日关于报价档位的延期命令](https://www.sec.gov/files/rules/exorders/2026/34-105656.pdf#page=8)。若成本增至 0.10，理论上限 81.5545，连卖一 81.56 都只剩 1.47 倍，区间消失。若利率只降 6 bp，上限 81.47，或只回到 11 日高点 82.13，上限 81.44，两者均无解。即使判断正确，公布后直接跳涨并停在 81.78 之上也没有机会。

[10 月 2 日至 12 月 11 日的 50 根日线](https://stockanalysis.com/etf/tlt/history/)有 49 个相邻两日窗口，去掉跨 11 月 2 日及 12 月 1 日除息的两组。以首日开盘为起点，两日最高价涨幅中位数仅 0.58%，达到 1.1976% 的有 8/47，最近 19 个合格窗口有 5 个。样本重叠，包含时间退出后的最后十分钟，也未筛 PPI 或同步信号。这是可达空间的宽松对照，不能当真实胜率。**基准更倾向时间退出，赔率达标也只重估。** 若长端反跳 20 bp 且止损跳过，81.63 买入的损失约 2.49 美元。美元若对人民币再跌 1.2%，连 82.60 目标的美元净利也会被汇兑吃掉。

**用近似相同的利率风险比较替代。** 按两基金 11 日的收盘和有效久期 14.97、6.92，1 份 TLT 对 2 份 IEF 的每基点美元敏感度为 0.1224、0.1270，所占本金 81.78、183.46。各自组合平移 −8 / 0 / +8 bp，按每份 0.05 美元摩擦，连续近似净额分别为 +0.929/−0.05/−1.029 和 +0.916/−0.10/−1.116 美元。若中段降 8 bp，长端只降 7.89 bp 就接近打平。成本每份低于约 0.03624 时，同降 8 bp 的排序也翻转。空仓相对本金基准增量为零，优先于这个对曲线形状过于敏感的选择。

从周五收盘按相同幅度平移、暂忽略价差，TLT 回落到 81.56–81.63 大致需要其收益率先反弹 1.23–1.80 bp。此时 IEF 约 91.62–91.65，满足 91.52 的底线。后者只排除中段超过约 3.31 bp 的不利移动，不能证实利率开始下行。数据偏冷却同时出现这组价格，可能恰恰因为长端供给忧虑还没消失。

## 6. 黄金专题｜实际利率下行，为何黄金仍输给长债

**本周更能解释价格的是美元和投资资金需求，央行购金更适合解释长期底仓。** 4 日至 11 日，10 年实际利率降 11 bp，TLT 上涨 1.58%，而[黄金 ETF GLD](https://stockanalysis.com/etf/gld/history/)从 346.91 跌至 340.79 美元，跌 1.76%。第 2 章美元指数同期涨 0.58%。若只靠利率解释，金债反向就很难说通。单看周五，美元回落、现货金反弹 1.31%，这是支持美元渠道的一个观察，还不足以估算稳定的敏感度。

[世界黄金协会 12 月 3 日汇总](https://www.gold.org/goldhub/gold-focus/2026/12/central-bank-gold-buying-marches-october)显示，10 月央行报告净买入约 40 吨，但其[12 月 8 日月报](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)显示 11 月黄金 ETF 减持 21 吨、资金净流出 16 亿美元，COMEX 净多头减少 89 吨至 471 吨。月份和持仓定义不同，不能相减推供需。最强反证是风险抛售后去杠杆已经完成，美元不跌，金价却能重回周初以上、ETF 持仓同步回升。若只有油价抬高通胀补偿，实际利率也随之上行，黄金的避险收益可能被抵消。

国内[沪金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-001.json)由前收 789.66 到[夜盘末值](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-003.json) 802.24，再到收盘 799.68 元/克。收对收 +1.27%，结算 800.18 对 804.22 却降 0.50%，日盘本身回落 2.56 元。[同标的 2027 年 1 月 25 日到期 800 档](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_SHFE_AU/part-001.json)购沽收 29.56/29.26，成交 1,415/661 手，标示年化 IV 26.95%/26.59%，局部均值 26.77%。这不能给 3–6 个月的看涨价差估价。

若只担心通胀反复，微型黄金期货提供线性敞口，却要承受汇率与追保风险。若担心尾部冲击，同时买黄金看涨与长债看涨会付两笔时间价值，实际利率上冲时可能一起亏。缺同期可比的远月双边权利金，不能判定哪一组合便宜。做空又会暴露于官方需求和突发避险，暂时都输给空仓。

## 7. AI 专题｜同样增长，钱留在谁的账上

**本季设备供应商的现金改善更强，云客户的利润改善更快地转回设备投资。** 两家各自同季同比，单位十亿美元。微软为截至 9 月 30 日季度，英伟达为截至 10 月 25 日季度。按现金流量表扣资本性现金支出，微软扣固定资产购置，英伟达还包含无形资产，均非扣完全部融资租赁与股权激励的股东所得。

| 公司与一手原件 | 营收 | 营业利润率 | 净利 | 经营现金流 | 资本支出 | 扣支出后现金 |
|---|---:|---:|---:|---:|---:|---:|
| [微软 10 月 28 日 10-Q](https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm) | 77.673→92.279 | 48.9%→49.8% | 27.747→36.629 | 45.057→58.000 | 19.394→39.367 | 25.663→18.633 |
| [英伟达 11 月 17 日财报](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx) | 57.006→115.844 | 63.2%→66.9% | 31.910→65.287 | 23.750→48.253 | 1.637→4.422 | 22.113→43.831 |

微软经营现金增加 12.943，净利增量 8.882，折旧摊销等增量 3.597，余项净增 0.464。余项中其他长期资产多占用 5.995，其他长期负债多提供 4.717，二者之外净增 1.742。资本支出多 19.973，现金余量反降 7.030。[管理层讨论](https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm)另把其他投资现金支出增加约 6.7 归于协助采购零部件，表中没有二次扣减。云业务毛利率降至 66%，产品结构向 Azure 倾斜，不能据此推断所有软件的单位利润下降。

英伟达经营现金增加 24.503，净利多 33.377，应收与库存合计多占用 15.794，应付由消耗转为贡献、同比多 4.647，其余净增 2.273。设备及无形资产现金支出多 2.785 后仍多留 21.718。**最危险的推翻条件是下游回款变慢。** 数据中心收入达 107.6，下季指引 130±3% 指公司整体营收，且多一周。不能将环比增幅全算成芯片或网络设备单周需求。

[ASML 10 月 14 日披露](https://investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026)第三季净销售 117 亿欧元，毛利率 57.5%。设备确认销售、芯片与互联交付、机房接电、云服务计费和应用软件续费各有滞后。接电推迟可令云端先承受折旧与采购承诺，同时推迟二线配套商验收。没有逐项目上电率或二线供应商客户账期，不能把龙头营收增幅外推给整条链。

**反推价格要的现金量。** 用 11 日[微软 439.91](https://stockanalysis.com/stocks/msft/history/)与[英伟达 127.53 美元](https://stockanalysis.com/stocks/nvda/history/)，乘当季稀释加权平均股数 74.46 亿、241.86 亿作近似权益价值。若要求未来四季扣支出后现金合计达该价值的 4%，微软平均每季需 32.76，比当季高 76%，英伟达需 30.84，比当季低约 30%。改用 3%–5%，各自门槛为 24.57–40.94 与 23.13–38.56。4% 只是比较尺，未从市场倒推出唯一贴现率。

微软若保持 58 的经营现金，季度资本支出须降到 25.24 左右才能过 4% 线。英伟达若现金支出不变，经营现金较当季再少约 13 就会失去这层余量，少于本次应收和库存占用的同比增量。两个方向都能被后续现金流推翻。12 月 4–11 日英伟达、微软分别跌 8.13%、2.24%，现金改善更快的一方反而跌得更多，不能仅靠这张表做多空配对。等美光指引和下一季回款，不以行业 ETF 替代这个特定问题。

## 8. 中国股指与公司专题｜收盘强度会随名单和起点改变

**小盘有修复，尚不足以从修复推到持续领先。** [逐股数据](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)中，5,582 家剔除 4 家停牌，5,578 家有效，3,743 涨、1,673 跌、162 平。[申万一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/sector_rotation/trade_date=2026-12-14/part-366c3ffa78a8c7e61db8.parquet)31 个中 26 个上涨。按当天总市值分组，中证 500 的 499 家有效成分中 481 家落在全 A 最高五分位，中证 1000 也有 220 家。直接用全 A 最小组代替这两个指数会选错股票。

把[11 日旧成分](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)与 14 日名单依代码交叉，只替换名单，行情始终用 14 日。下表为收高于昨收家数/有效家数，括号内为这些股票占该组全天成交额的比例。

| 样本 | 中证 500 | 中证 1000 |
|---|---:|---:|
| 旧名单 | 340/499（56.79%） | 698/1,000（62.23%） |
| 共同留样 | 326/449（66.12%） | 638/900（64.53%） |
| 新名单 | 352/499（63.16%） | 658/1,000（58.84%） |

中证 500 有一只共同留样股无有效日收益。旧名单下中证 500 按成交占比落后 5.44 个百分点，新名单反领先 4.33 个点。若再换起点，按[开盘至收盘](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)计算，中证 1000 跌 0.19%、沪深 300 涨 0.13%。股票按相同跳空档位比较又会削弱这个差异。**未找到可把海外风险缓和直接转成 IC 或 IM 多头的增量证据。** 美元偏强、国内国债走强，均与短期风险偏好修复共存，不能证明增量资金已回到小盘。

[固定交割月历史](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/index_derivatives/radar_history.json)以 11 月 16 日、12 月 7、9、11 日为相应起点。[14 日期货](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)与[商品仓原件](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/index_derivatives/latest.json)的 16 张合约收盘、结算、成交、持仓逐项相同，属同源核对。下表收益均按收盘，基差用点，量仓为手。

| 12 月合约 | 现货 3/20 日 % | 期指 1/3/5/20 日 % | 当日成交 / 持仓 | 12 月合约增减 / 各月合计增减 | 1 月减 12 月 |
|---|---:|---:|---:|---:|---:|
| IH | −0.99/+1.05 | −0.19/−0.78/−0.56/+1.66 | 26,169/43,588 | −6,295/−2,187 | −22.2 |
| IF | +0.06/+0.46 | +0.21/+0.38/+0.40/+1.29 | 58,610/100,108 | −14,573/−1,598 | −31.2 |
| IC | +0.44/+3.58 | +0.39/+0.59/+2.91/+4.74 | 82,726/104,349 | −14,653/−192 | −69.4 |
| IM | +0.95/+0.15 | +0.41/+1.03/+3.47/+1.03 | 180,683/180,345 | −29,814/−2,292 | −59.6 |

近月减仓大部分被远月抵消。1 月合约贴水更深仍可能继续走阔，做多远月、做空近月会承担期限错配。若现货不变、近月贴水收敛而远月不动，这个价差反而亏损。资金也需去掉集中贡献，[11 日 ETF 估算](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)中 5 只中证 1000 产品合计约 +57.46 亿元，剔除 560010 只剩 +2.07 亿元。14 日份额与净值未同步确认，不把上日申购挪到今天。

[商品仓股指期权](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/index_derivatives/radar_latest.json)按 separate_prices_v3 收盘模型，12 月/1 月 HO、IO、MO 平值年化 IV 依次为 13.28/13.03%、17.80/17.46%、35.14/31.65%。12 月 25Δ 以两翼误差都不超过 0.05 为限。HO 两翼 0.375/−0.178，IO 为 0.213/−0.306，均不报偏斜。MO 6300 购与 6000 沽为 0.284/−0.238，购减沽 IV 为 −1.25 个百分点，1 月 6500/5800 两翼 0.267/−0.280，差 −2.23。MO 近月样本绝对 Gamma 集中在 6200，不能推做市商净头寸。结算翼缺项，未以收盘补齐。IC 没有同标的股指期权。

[权益仓 Wind 口径](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/option_expiries/trade_date=2026-12-14/part-ded9488186ebe96f5fc4.parquet)给 MO 近月 6200 档 28.62%。用相同[购沽收盘 73.6、110.2](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/index_derivatives/latest.json)，以远期 6,162.94、年利率 1.5% 和 4/365 年倒推，接近 35.14%。单把年化时间改成 6/365 年就约 28.69%。真实到期仍是 18 日。缺供应商内部参数，不能把年化值之差当成可赚的波动率差。

### 两只计算机股为何不能买成同一个故事

**数据仓全量筛选，本轮核对原始行值。** [8 个分片的筛选正文](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_stock_candidates.json)与广度匹配。有效家数中 361 家缺行业，留下 5,217 家可比。要求 8–14 日五日复合收益、相对 7–11 日均额的倍数均可算，当天成交至少 1 亿元，剩 2,642 家。对申万一级和市值组中位数都高或都低至少 5 个百分点，分别命中 131、66 家。各取成交额最大者。同属计算机和最高市值五分位，组中位数为 −0.284% 和 +0.576%。

| 14 日样本 | 收盘 / 当日涨跌 | 相对行业 / 市值组，百分点 | 成交 / 对五日均额 | 五日收益 |
|---|---:|---:|---:|---:|
| [常山北明 000158](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/01.csv#L59) | 25.18 元 / +5.71% | +5.99 / +5.13 | 103.82 亿元 / 1.12 倍 | +6.16% |
| [华胜天成 600410](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/05.csv#L421) | 23.48 元 / −7.34% | −7.06 / −7.92 | 98.42 亿元 / 0.88 倍 | −17.59% |

下表据两家公司合并三季报，单位亿元。前四列为 2026 年 1–9 月，末列为第三季度单季。经营现金扣购建长期资产支出用于比较现金压力，未扣融资活动。

| 发行人披露 | 营收 | 归母 / 扣非归母 | 经营现金 | 再扣购建支出 | 单季归母 / 扣非 |
|---|---:|---:|---:|---:|---:|
| [常山北明，10 月 28 日](https://static.cninfo.com.cn/finalpage/2026-10-28/1225628746.PDF) | 53.07 | −1.55 / −1.67 | −17.55 | −18.62 | −0.41 / −0.46 |
| [华胜天成，10 月 30 日](https://static.cninfo.com.cn/finalpage/2026-10-30/1225643798.PDF) | 38.33 | −2.59 / −2.19 | +4.31 | +1.95 | −0.14 / +0.78 |

常山北明前三季营收增 3.57%，预付、存货较年初各增约 7.39、4.97 亿元。销售收现同比少 10.90 亿，采购付现少约 2 亿，净拖累约 8.90 亿。其他经营收支合计抵回约 2.12 亿，经营净额同比减少约 6.78 亿。加上非经常收益约 0.12 亿后仍亏损。若备货较早、交付较晚，四季度回款和预付转出应跟上，这才是验证在手订单质量的办法。

华胜天成销售收现同比增加 6.06 亿，采购付现多约 0.33 亿，两项净改善 5.72 亿，余项约 +0.23 亿，经营净额由 −1.64 亿转至 +4.31 亿，公司解释为算力项目回款。合并净亏 3.50 亿，少数股东承担约 0.91 亿亏损。非流动资产处置收益 1.51 亿与金融资产相关损失约 1.70 亿大体相抵，其他非经常项及税、少数股东影响后，归母比扣非少约 0.40 亿。季度扣非转正和回款是反证，但可能是旧合同回笼，不能直接当新签项目毛利。

[常山北明](https://static.cninfo.com.cn/finalpage/2026-12-03/1225703154.PDF)与[华胜天成](https://static.cninfo.com.cn/finalpage/2026-12-03/1225704243.PDF)12 月 3 日均披露异动核查。后者称前三季向华为直接采购智算服务器不足 1,000 万元，向华为供货不足 100 万元。核验范围为这两家三季报和检得的近期异动披露，不能用它们解释 14 日单日涨跌。

若要求常态年度归母利润相当于当日总市值 402.53、257.46 亿元的 3%，两家也分别需要 12.08、7.72 亿。按前三季营收简单年化，对应约 17.1%、15.1% 的归母净利率。把收益要求降至 2%，仍要 8.05、5.15 亿。季节性会改变收入分母，未估真实公允价。**前者股价更强，后者现金恢复更好，当前两只都不入榜。** 等四季度回款和持续扣非利润同时改善再评估。公司风险用直接持股表达最纯，行业 ETF 稀释项目风险，指数期货又不能代表这两家公司。两家均未进入当日沪深 300、中证 500、中证 1000，不用个股故事替指数背书。

## 9. 未来 24 小时与 7 天风险地图

**纽约今晚就交易。** 20:40 北京时间是 14 日 07:40 美东标准时间。按[纳斯达克交易日历](https://www.nasdaq.com/market-activity/stock-market-holiday-schedule)与[12 月 6 日生效的扩时通知](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-77)，TLT、IEF 处于[日间盘前阶段](https://listingcenter.nasdaq.com/assets/rulebook/nasdaq/filings/SR-NASDAQ-2025-109_Approval.pdf#page=4)，距常规盘 110 分钟。常规盘 09:30–16:00 即今晚 22:30 至明晨 05:00。[IEF 07:26 为 91.78](https://stockanalysis.com/etf/ief/history/)，[TLT 07:30 为 82.03](https://stockanalysis.com/etf/tlt/history/)，[GLD 07:12 为 338.46](https://stockanalysis.com/etf/gld/history/)，[NVDA 07:24 为 127.41](https://stockanalysis.com/stocks/nvda/history/)，均为 14 日美东盘前记录，不能组成同步委托。

| 北京时间 | 影响取舍的新信息 |
|---|---|
| 14 日 21:00、22:30 起 | [国内夜盘时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)先观察原油是否跳空，再看美国常规盘能否延续债强股弱。若油涨且长债下跌，通胀传导风险抬高。 |
| 15 日 09:30、10:00 | [期指连续交易](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/yjs/kj/jyxl_3495/202302/P020230301605509810670.pdf#page=20)后，[国家统计局预告](https://www.stats.gov.cn/fbyg/202504/t20250417_1959355.html)将发布工业、投资、地产与零售。若生产与终端分化，优先查库存，暂缓把股指反弹看成需求确认。 |
| 15 日 21:30、22:30 | [美国 BLS 日程](https://www.bls.gov/schedule/2026/12_sched_list.htm)列 08:30 美东 PPI，已超出从截点算的首个 24 小时。数据出来一小时后才到第 5 章限定的常规盘观察点。 |
| 16 日 23:30、17 日 04:50 | [EIA 周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)按周三美东 10:30，原油与成品油同步去库会增加久期逆风。16 日美东 15:50 结束卡片观察，不跨下一轮央行会议。 |
| 17 日欧洲时段至 18 日 | [欧洲央行 17 日议息](https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html)、[日本银行 17–18 日会议](https://www.boj.or.jp/en/about/calendar/)影响欧元、日元和全球期限溢价，不预设结果。按[美财政部 11 月 4 日版日历](https://home.treasury.gov/system/files/221/Tentative-Auction-Schedule.pdf)，17 日美东拟公告 20 年期续发，拍卖为 22 日，已在本窗口之外。 |
| 18 日 05:30、15:00 | [美光 11 月 19 日通知](https://investors.micron.com/news/press-release/2026/Micron-Technology-to-Report-Fiscal-First-Quarter-Results-on-December-17-2026/default.aspx)的电话会为 17 日美国山地时间 14:30。看高带宽存储定价能否转成现金。中国 12 月[股指期货当日到期](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/index_derivatives/latest.json)，收敛和移仓不能单算风格信号。 |

若能源运输再次受阻，可能同时推高长端名义利率、打压成长估值、抬高部分运费，却让高价货物延期离港。不能把长债、科技和运价三种敞口当成天然对冲。

## 10. 最终行动四行

A. 继续空仓，长端实际利率已回落，按周五收盘和周一盘前参考价计算的剩余收益都未过门槛。  
B. 只在美国 PPI 两项均降温后按第 5 章复核 TLT，多头研究限于 81.56–81.63 美元区间。  
C. 观察 IEF 能否守住限制中段回撤的门槛、15 日中国股指日内广度及 18 日美光对需求的验证。  
D. 回避把黄金当作无条件避险、追买近月小盘期指或用英伟达单季现金流押注整条算力链。
