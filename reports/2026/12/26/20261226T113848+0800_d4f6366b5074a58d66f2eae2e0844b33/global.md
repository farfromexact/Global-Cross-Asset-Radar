# 全球跨资产 Radar｜白糖和股指，各自该等哪一口价？

北京时间信息截点 2026-12-26 11:18（周六）｜研究 v29，收件规则 v29  
Wind 固定版本为[权益仓 829da495c419dbd1eb55c688723b79f736f6e917](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json)与[商品仓 a88f05855f61130293ab3aefbbdf7b037d889bec](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/radar_screen.json)。日盘截至 25 日，夜盘观测至 26 日 02:30，归属 28 日。外部资料于北京时间 26 日 11:19 起回查，仅以截点前已发布信息立论。

## 1. 结论

**继续空仓。下一窗口首选郑糖 2027 年 5 月 SR705 反弹后空一手，最多三个交易日。** [广西主流成交](https://www.hisugar.com/home/articleContent?id=2026122516232554211101)降至 5034 元/吨，[可交割供应的两日变化](https://www.qyld.info/variety-detail/SR/quotes)也偏空，但[周五夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)5119 离目标已经很近。扣费后，按参考价赚 380 要冒 830 元计划损失，等到 5155 则变为赚 740、亏 470。把握中等，疑点是低温会否中断新糖供应。未来 24 小时没有境内交易窗口，最容易错过周一直接下跌。

【S1｜触发12月28日日盘可卖价5155–5160；撤销入场前成交价≤5077或≥5198，或当日日盘结束】

## 2. 全球仪表盘

**美股反弹时，中国小盘仍在下跌。** 下表周变动取 12 月 17 日至 24 日，利率变动为基点，价格变动为百分比。

| 美国与美元资产 | 最近值 | 日变动 | 周变动 | 读法 |
|---|---:|---:|---:|---|
| [美债 2、5、10、30 年，24 日曲线](https://globalcharts.com/markets/bonds/) | 4.85%、4.86%、5.04%、5.43% | −1、−1、+1、+1 | +4、+4、+5、+5 | 30 减 2 为 58bp，日增 2，周增 1 |
| [10 年实际](https://investordeskpro.com/data/c/rates)／[盈亏平衡通胀](https://fred.stlouisfed.org/series/T10YIE) | 2.87%／2.17% | +1／0 | +1／+4 | 周内名义上行以通胀补偿为主 |
| [美元指数、美元兑离岸人民币](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet) | 106.1144、6.6809 | −0.20、−0.42 | +0.05、−0.48 | 美元周内近乎持平，人民币升值 |
| [标普500、纳斯达克100](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet) | 7430.93、28003.51 | +0.71、+0.50 | +3.26、+2.18 | 反弹并未集中在科技龙头 |
| [VIX](https://www.cboe.com/tradable-products/vix/)／[MOVE 转引](https://macromoveanalytics.com/volatility/move-index) | 14.82／82.73 | −5.48、−2.72 | −27.28／未核 | 股债隐含波动同步降温 |
| [高收益](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)／[投资级](https://fred.stlouisfed.org/series/BAMLC0A0CM)美元债期权调整利差，23 日 | 355／96bp | −3／−1 | 不混用日期 | 暂不支持信用挤兑 |
| [WTI、COMEX 黄金连续收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)，美元/桶、美元/盎司 | 80.63、3651.5 | −0.68、+0.28 | −0.67、−1.69 | 金价周跌幅难仅用实际利率解释 |

曲线为 Treasury 数据转载，2、10 年与 Wind 相符。[美联储 H.15](https://www.federalreserve.gov/releases/h15/)核 17 日实际 2.86%，可读表仅至 22 日。[新华财经 25 日所报纽约尾盘](https://finance.eastmoney.com/a/202612253964173949.html)四期限为 4.855%、4.864%、5.030%、5.434%，5 年日变动方向有别，保留曲线口径。10 减 2 为 19bp。12 月 9 日[美联储加息 25bp 至 4%–4.25%](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)，[委员预测](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)明年底中位数 4.6%。2 年高出政策区间中点 72.5bp，包含路径和期限补偿，不能直接换算加息次数。[纽约联储模型](https://www.newyorkfed.org/research/data_indicators/term-premia-tabs)同日分项未核，不把长端差额全归财政供给。

[标普编制方](https://www.spglobal.com/spdji/en/indices/equity/sp-500/)动态页未稳定返回点值，采用 Wind。[纳指官网](https://indexes.nasdaq.com/index/History/NDX)页头变化 127.79 点与[FRED 两次收盘](https://fred.stlouisfed.org/series/NASDAQ100)之差 138.47 冲突，按 27865.04 至 28003.51 复算。[美股 24 日 13:00 早收](https://www.nyse.com/trade/hours-calendars)，[美债建议 14:00 收盘](https://www.sifma.org/resources/general/holiday-schedule)，均为美东时间。[CME 25 日无新结算](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/christmas-holiday-settlement-times-2026.pdf#page=1)。[日经 225](https://indexes.nikkei.co.jp/nkave/archives/summary?dt=20261225&idx=nk225)25 日收 60245.04，[日跌 0.61%、五日跌 0.39%](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-25/part-5e5a355ca849eb418f64.parquet)。

[欧洲央行 24 日参考价](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html)一欧元兑 1.0695 美元、173.21 日元，[纽约尾市](https://www1.xinhuanet.com/fortune/20261225/8927c2c3e6054eb287b21b9e28ee59e2/c.html)为 1.0710 美元，美元兑日元 161.86。[日本银行 25 日](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261225.pdf)东京 17 时双边中点为 1.0710、161.82，对[24 日](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261224.pdf)变动 +0.22%、−0.06%，对[18 日](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261218.pdf)为 −0.13%、+0.42%。美中十年期名义利差按[24 日中债 1.5367%](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)算约 350bp。美元长端收益较高仍未抵住人民币升值，未核远期点，不把利差计作套息净收入。

**原油有近端溢价，汽油库存却没有显示抢货。** [路透 24 日](https://www.reuters.com/business/energy/oil-prices-drop-supply-fears-recede-after-trump-rules-out-immediate-iran-action-2026-12-24/)布伦特、WTI 期货结算 90.80、80.93 美元/桶，美国暂缓对伊朗立即动武，运输中断仍属风险情景。WTI 与 Wind 连续收盘相差 0.30，不能充当月差。[上海原油](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)SC2701、2702 结算 586、567.1 元/桶，近高 18.9。夜末分别在 22:45 和次日 02:30，不能算同步可交易差。[EIA 23 日周报](https://ir.eia.gov/wpsr/summary.txt)截至 18 日炼厂开工 98.2%，投料较上周增加 31.3 万桶/日。[明细](https://www.eia.gov/dnav/pet/PET_SUM_SNDW_DCUS_NUS_W.htm)商业原油反增 82.8 万桶，汽油增 87.7 万桶，含战略储备下降 283.3 万桶源于储备减少 366.1 万桶。高负荷可能压低成品利润。缺同地裂解价差和运费，若供应受阻且成品去库才上调通胀冲击。

| 中国 12 月 25 日 | 收盘或年率 | 变化与含义 |
|---|---|---|
| [上证50、沪深300、中证500、中证1000](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-25/part-aaeb32b1aa31691f9796.parquet) | 2751.70、3902.84、6317.77、5930.48 | 日跌 0.27%、0.68%、1.46%、2.21%，跌幅向小盘扩大 |
| [3 月期指 IH、IF、IC、IM](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)对现货 | −1.65%、−1.69%、−2.16%、−2.08% | 四者均较[前日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)贴水收窄，不能认定期货领跌 |
| [1 月 HO、IO、MO 平值 IV](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet) | 10.61%、14.71%、30.19% | 中证 1000 保险价格对行权价敏感 |
| [TS、TF、T、TL 2703](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/treasury_futures/latest.json) | 102.790、107.050、110.450、119.260 | 收盘减昨结 −0.030、−0.040、−0.065、−0.220 净价点，四者均减仓，长债未对冲股票下跌 |
| [隔夜、7、14 天回购](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/funding/latest.json) | DR 1.2125/1.3009/1.3015%，R 1.2573/1.3973/1.5052%，GC 1.300/1.440/1.385% | R 减 DR 为 4.48、9.64、20.37bp，跨年资金分层，GC 是交易所收盘 |

R、DR 用银行间加权利率。[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)7 天 R 减 DR 为 9.11bp，25 日只多 0.53bp。比起全市场融资冻结，更接近长一点的资金偏贵。DR001 两日同值，其他期限有变。没有可核最便宜可交割券和 DV01，不按净价跌幅给套保手数。

**Human Attention Radar｜人类注意力雷达**

回查[百度](https://top.baidu.com/board?tab=realtime)、Google Trends [美国](https://trends.google.com/trending?geo=US&hl=en-US)／[德国](https://trends.google.com/trending?geo=DE&hl=de)／[日本](https://trends.google.com/trending?geo=JP&hl=ja)／[巴西](https://trends.google.com/trending?geo=BR&hl=pt-BR)24 小时榜、[GitHub](https://github.com/trending)和[Hacker News](https://news.ycombinator.com/front?day=2026-12-25)。美德日另看 4 小时，美巴看 7 天。11:19–11:20 的滚动榜没有 11:18 存档，不能证明截点排名或加速。多地同场球赛合并剔除。

日本「ゆうちょ銀行 不正アクセス」读时显示 2 万以上、增幅 1000%，仅用于找线索。[日本邮储银行 25 日公告](https://www.jp-bank.japanpost.jp/aboutus/press/2026/pdf/pr26122501.pdf)确认 24 日暂停国际汇款网站，涉及 379 名汇款人及 360 名收款人，未证实非法汇款。假设额外损失 1 亿日元，为[11 月 13 日披露半年单体手续费等净收益 857 亿日元](https://www.jp-bank.japanpost.jp/aboutus/press/2026/pdf/pr26111306.pdf)的 0.12%，只是规模检验。[7182](https://finance.yahoo.co.jp/quote/7182.T/history)25 日跌 0.83%，落后[东证指数](https://finance.yahoo.co.jp/quote/998405.T/history)约 0.46 个百分点，但收盘在[共同社 23:20 报道](https://www.kumanichi.com/articles/2073213)之前，不能算充分反应。28 日东京开盘若波及存款服务且可核净损失显著高于市值折损，才重估空头。若恢复且影响局限于该网站，放弃。

## 3. 当前定价与关键分歧

**首要问题是供应压力能否持续到远月。** [郑糖 1、3、5 月夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)分别 5077、5097、5119 元/吨。5 月相对 1 月多 42 元，简单按四个月年化 2.48%，回到 5155 而近月不动则为 4.61%。这包含库存、融资与季节价差，不能据此锁定套利。[沐甜 21 日](https://www.msweet.com.cn/eportal/ui?articleKey=3230852&columnId=2590629&pageId=2590581)记录广西 69 家开榨，[25 日调查](https://www.hisugar.com/home/articleContent?id=2026122516232554211101)主流成交降 42 元，但广糖一级报价仍达 5120–5150。若远月反弹只回到卖方报价而采购有限，空头有理由再试。

[Wind 仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)和[第三方日期表](https://www.qyld.info/variety-detail/SR/quotes)把 24 日分别列为 5722、10022，不能声称一天增 5300。只用[23 日](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/snapshots/2026-12-23.json)至 25 日的 5722→11022，同单位增加 5300，可能有旧存货转注册。现货跟跌、曲线、增仓分开描述，不反复计分。[广西低温预报](https://www.hisugar.com/home/articleContent?id=2026122414273122891594)和[巴西 Conab 22 日预计产糖减少 4.4%](https://www.gov.br/conab/pt-br/assuntos/noticias/producao-de-cana-deve-chegar-a-694-2-milhoes-de-toneladas-na-safra-2026-27-aponta-conab)是反证。若近月随 5 月同涨 36 元，两者差仍只有 42，若砍运中断而广西成交回到 5076 以上，压价解释降级。这些观察不充当额外开仓条件。

**交货紧张也不能直接解读为内需复苏。** [沪铜 1 月减 2 月](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)从 95690−92830＝2860 扩至[夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)96760−93590＝3170。国际铜同期 86170−83430＝2740 变为 87210−84170＝3040。按[保税净价](https://www.shfe.com.cn/content/2020-BC/manual.pdf#page=10)及[13% 税率](https://shanghai.chinatax.gov.cn/sjtax/ztzl/yshj/ldjj/202412/t474700.html)作粗略对照，沪铜月差减 1.13 倍国际铜月差，从 −236.2 到 −265.2 元/吨。保税侧也很陡，品牌与交割库不同，不能做无风险回归。[SMM 25 日](https://news.metal.com/newscontent/KIF3YRVLTLPLAAS6MZHXSNT3KFLVPHU7TCDMW5A-year-end-available-supplies-continue-to-tighten-shanghai-spot-copper-premiums-surpass-4000-yuanmt-smm-shanghai-spot-copper)见上海平水铜成交升水 4050–4100 元，但[保税区库存](https://news.metal.com/newscontent/H4LUCL4UJGFXHQV6PIZLEZAMM2RCNS7I4LWFFYI-import-arbitrage-window-remains-open-spot-copper-liquidity-weak-smm-yangshan-copper-weekly-review)一周增加 1900 吨。先看新增到货能否压低升水。

## 4. 统一机会榜

现=参考价，条=条件价，分数不代表胜率。以区间不利端核算。空仓损益为零，单独作比较。

| 方向 | 总分 | 逻辑25 | 赔率25 | 催化20 | 价与波15 | 技术15 | 预期持有 | 阶段 | 工具 | 亏损封顶 |
|---|---|---|---|---|---|---|---|---|---|---|
| S1 新糖供应压价 | 现61/条75 | 19/19 | 8/18 | 15/15 | 8/12 | 11/11 | 最多3个交易日 | 待触发 | SR705 空1 | 否 |
| B1 顺丁成本支撑 | 现53/条72 | 18/18 | 5/18 | 13/13 | 5/11 | 12/12 | 最多3个交易日 | 待触发 | BR2702 多1 | 否 |
| A1 小盘反弹承压 | 现42/条64 | 16/16 | 2/18 | 10/10 | 4/10 | 10/10 | 最多2个交易日 | 待触发 | IM2701 空1 | 否 |

- S1｜SR705=5119元/吨×10@2026-12-25 23:00夜盘末根五分钟收盘｜商品2层/中｜条件价=5155–5160元/吨｜【S1｜触发12月28日日盘可卖价5155–5160；撤销入场前成交价≤5077或≥5198，或当日日盘结束】
- B1｜BR2702=17780元/吨×5@2026-12-25 23:00夜盘末根五分钟收盘｜商品2层/中｜条件价=17320–17350元/吨｜【B1｜触发12月28日日盘可买价17320–17350；撤销入场前成交价≤17050或≥17900，或当日日盘结束】
- A1｜IM2701=5904.8点×200@2026-12-25 15:00收盘｜非商品/中｜条件价=6020–6040点｜【A1｜触发12月28日连续交易至14:30首次一手可卖价6020–6040；撤销入场前当日成交≤5890或≥6080、顺序不明、首次未成或到时】

【S1】胜在实物开榨与可交割供应能落到短期报价，冻害扣分。【B1】的原料约束更容易被轮胎需求走弱抵消。两笔商品都将相关的量仓与曲线证据合并，另计实体供需。【A1】广度很弱，但贴水缩窄，扣在反弹风险与缺乏持续资金证据。若顺丁先跌回 17320–17350 而糖仍低于 5155，顺丁在可执行价格上反超。两笔同时满足优先糖，不叠加。

海外最强备选是多标普、空纳百。按[同一收盘序列](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)，标普五日领先 1.08 个百分点，二十日却落后 4.06 个百分点。实际利率只升 1bp，难证成长股将持续跑输。未取得[两条微型期指](https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp-500/specs)同到期同步有效报价，不拿指数替期指定价。下次检验拍卖后实际利率抬升时，纳百是否再度落后。

## 5. 最多三张完整研究／交易卡

**三笔只取一笔，不加仓、不展期。** 28 日商品日盘先开，满足条件先到先选，同刻依次为糖、顺丁、股指。首笔成交停止其余方案。核验实际限幅、保证金、开仓权限及费用，成本后目标净利至少为计划净损的 1.5 倍。逐笔先看撤销，空单看足一手买一，多单看卖一，平仓反向。先后无法还原、条款或成本预算无法确认均不做。收盘价和[最后有成交五分钟线](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)只用于模拟，未发生的周一行情均未触发。

| 每手损益单位为人民币元，依第 4 章触发与撤销 | 【S1】郑糖空 | 【B1】顺丁橡胶多 | 【A1】中证1000期货空 |
|---|---:|---:|---:|
| [合约乘数](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/contract_meta.json)／[股指条款](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf) | [10 吨](https://www.czce.com.cn/cn/uploadfile/2022/08/31/20220831173953727.pdf#page=1) | [5 吨](https://www.shfe.com.cn/regulation/exchangerules/productrules/202512/t20251231_829967.html) | 200 元/点 |
| 参考→条件不利端 | 5119→5155 | 17780→17350 | [5904.8](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)→6020 |
| 目标／认错，触界先平 | ≤5077／≥5198 | ≥17900／≤17050 | ≤5890／≥6080 |
| 时间退出，北京时间 | 30 日 14:55 | 30 日 14:55 | 29 日 14:55 |
| 往返成本预算 | 40 | 100 | 1500 |
| 参考价净赚／净亏 | 380／830 | 500／3750 | 1460／36540 |
| 参考净比／两状态保本 | 0.46／68.60% | 0.13／88.24% | 0.04／96.16% |
| 条件价净赚／净亏 | 740／470 | 2650／1600 | 24500／13500 |
| 条件净比／两状态保本 | 1.57／38.84% | 1.66／37.65% | 1.81／35.53% |
| 到时间退出时持平 | −40 | −100 | −1500 |
| 不利跳空假设与条件价净损 | 5255，1040 | 16500，4350 | 6225.8，42660 |

**糖为什么要等。** [24 日结算 5158、25 日低点 5090](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)与[18 日结算 5198](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/market_state_latest.json)界定反弹和认错位置。目标借用 1 月夜末，先要跌穿 5090。费用假设为手续费、滑点、资金占用 10＋20＋10 元。若要求净比至少 1.5，卖价最低为 (5077＋1.5×5198)÷2.5＋4＝5153.6，按整跳取 5154。若只回到 5090，5155 入场净赚 610，净比降至 1.30。若成本翻倍，至少 5158 才够。以 5155 成交，时间退出回到 5119 净赚 320。24 小时内没有可成交损失，周一若由 5119 直接回到夜低 5097，放弃的这段净值为 180 元，不能拿目标利润当等待成本。

**顺丁为什么排第二。** [24 日丁二烯出厂价 15850 元/吨](https://finance.sina.com.cn/money/future/fmnews/2026-12-25/doc-inkfiepr7209744.shtml)，假设单耗 1.00–1.05，17350 只余约 708–1500 元覆盖加工、运费和利润。[检修与降负](https://finance.sina.com.cn/money/future/fmnews/2026-12-25/doc-inkfivmf6524885.shtml)支持这一传导，但仓单 8930 未降，成本可能先由胶厂承担。2 月减 3 月由 380 扩至 480，2 月夜涨 470。入场靠近日高 17340 与夜低 17320，止损在结算 17115 下方，目标假设突破夜高 17825 后再走 75。预算 15＋75＋10 元。若仅回到 17780 就退出，净赚 2050。原料降价 500 或轮胎减产都不利。两笔商品费用同翻倍时顺丁 17350 仍有 1.50 倍，优于糖 5155。

**股指空单必须把贴水算进去。** [前收 6019、两日高点 6077.8 和 6077](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)及[周五低点 5883.4](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)对应反弹区间、止损与略高于低点的目标。28 日从竞价成交起监控，09:30–11:30、13:00–14:30 只在首次匹配时按买一限价，未成即撤。[费率参考](https://www.eafutures.com/sxfbz.html)按开仓万分之 0.92、最贵平今 9.2 加申报费，6020→6080 约 1232 元，余 268 覆盖摩擦。若认错放到 6120，净比跌至 1.14。若只回到 5985 时间退出，净赚 5500。假使现货跌 20 点但贴水收回 25.6 点，空单仍亏 2620 元。

[九期量化 26 日 02:31 参考表](https://hq.9qihuo.com/shouxufei)给糖、顺丁 6% 和 12%，按条件报价示例保证金 3093、10410 元。[IM 按 12% 情景](https://www.eafutures.com/bzjbz)为 144480 元。糖涨到 5361、顺丁跌到 15400，分别亏 2100、9850。若第一板即结算、次日幅度假设扩大至 8%、13%，两板亏约 6389、19860。IM 以结算 5909.6 为锚，连续两次假定涨 10% 且按板价结算，第一板约亏 9.76 万，两板约 22.76 万。实际以交易所调整和成交价为准，提保与连续无对手会增加资金需求。

按每 100 元计划损失折算，糖、顺丁、IM 目标净利约 157、166、181，表内跳空分别亏 221、272、316。冲击幅度不同，仅检查尾部。若节前去杠杆，三笔各到止损合计损失 15570 元。若宏观反弹使糖与股指到止损，顺丁即便到目标也仍合亏 11320 元。三者相关性可变，不把多空相反当成对冲。空仓各情景均为零。保本比不含中间退出，也没有经历史验证。

**上期跟踪。** [26 日 07:21 原案 I1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/01fad0935089fa4e918650e3e36bbdb746f21e75/reports/2026/12/26/20261226T074340+0800_48a985377c4819bb44632196dbde3a72/global.md)限 28 日 09:30 起 IM2701 先触 5985，含当根首个五分钟收回其下，下一根卖 5970–5984.8。先触 5883.4 或 6019、确认后下一根结束或 11:30 仍未成即撤，14:55 平。周末未触发、未撤销。按本期成本重计，下沿到 5883.4 净赚 15820，回 6019 亏 11300，净比 1.40，上沿可达 2.25。保留方向，旧案降为观察，不与【A1】连做。新案放弃只反弹到 5985 的路径，换取靠近两日高点的认错位置，代价是隔夜风险。28 日收盘复核[周四](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-24/part-f296029ef7f5a8928fbc.parquet)涨、[周五](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)完全回吐且倒跌的 381 家中证 1000 成分，若至少 191 家收复周三水平，削弱弱势延续假设。

## 6. 黄金专题

**美元金周跌并非实际利率单独驱动，人民币投资者又少了一层汇率保护。** 以[美元金连续价和美元兑离岸人民币](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)相乘，日变化为 1.002774×0.995797−1＝−0.14%，五日为 −2.16%。[沪金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)收 781.72、结 783.96 元/克，[次日 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)回到 787.50，仍低于[前收 788.42](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/commodity_context.json)。不同合约、市场和时刻，不能据此认定境内外套利。

[世界黄金协会 12 月 3 日](https://www.gold.org/goldhub/gold-focus/2026/12/central-bank-gold-buying-marches-october)报 10 月央行净购 40 吨，[12 月 8 日](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)报 11 月全球实物 ETF 减 21 吨、COMEX 净多减少 89 吨。[21 日周报](https://www.gold.org/download/file/21490/WMM_21_Dec_2026_Twice_the_fun.pdf#page=15)已见资金阶段性回流，不能把月度减仓外推到周五。短期更像避险溢价回吐，若美元及实际利率再升而黄金仍能突破前高，同时 ETF 连续增加，则转向实物配置主导。

[23 日 GVZ](https://fred.stlouisfed.org/series/GVZCLS)为 26.96。[25 日沪金期权 16 份](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/options/snapshots/2026-12-25.json.gz)指向 2027 年 1 月 25 日到期，784 购沽 IV 22.43%／22.32%，824 购和 752 沽 Delta +0.221／−0.272，购减沽 −0.44 个波动率点。不能据此给 3–6 个月看涨价差定价。后者适合有目标上限的反弹，平盘耗时与事件后降波都伤净值。[微型黄金](https://www.cmegroup.com/markets/microsuite/metals)每手 10 盎司，方向错 100 美元即损失 1000 美元，未计汇率和交易成本。若通胀再升，长债看涨与黄金看涨可同亏。缺两种远期权利金，实际利率也未加速，不买组合、不追空。

## 7. AI专题

**本季卖芯片和买芯片的企业，收入与利润都在增长，扩张后留下的现金却向相反方向走。** 下表取各自最近已披露单季，同比从左到右，单位十亿美元。现金余量统一按经营现金流扣现金购建支出，英伟达含无形资产，不当作公司自定义自由现金流。

| 财报与季末 | 营收 | 营业利润率 | 净利润 | 经营现金流 | 购建支出 | 现金余量 |
|---|---:|---:|---:|---:|---:|---:|
| [微软 10 月 28 日披露，9 月 30 日](https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast) | 77.673→92.279 | 48.87%→49.76% | 27.747→36.629 | 45.057→58.000 | 19.394→39.367 | 25.663→18.633 |
| [英伟达 11 月 17 日披露，10 月 25 日](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/) | 57.006→115.844 | 63.17%→66.92% | 31.910→65.287 | 23.750→48.253 | 1.637→4.422 | 22.113→43.831 |

微软 Azure 收入增加 10.781，Microsoft 365 云增加 4.084，两项合计比集团新增的 14.606 多 0.259，其余业务合计为负。OpenAI 投资影响从减利 3.086 变成增利 0.207，解释净利润增量中的 3.293。经营现金多 12.943，现金建设支出却多 19.973，留下 7.030 缺口。若支出不降，经营现金还得比本季高 12.1% 才回到上年同期余量。若支出再升一成，则要多 10.967。融资租赁与设备到货时点会改变这个门槛。

英伟达数据中心收入约 107.6，应收与存货占用合计从 10.406 提至 26.200。净利润增加 33.377，扣去两项新增占用 15.794，尚余 17.583，经营现金实际增加 24.503，差额 6.920 中应付改善贡献 4.647，其余调整净贡献 2.273。若客户从订货转向消化库存，先看应收与存货是否继续跑赢回款。

二线设备和网络厂先看验收及回款，电力约束看能否按期通电，云和软件看利用率与每席付费。上游确认收入时下游未必已上线。若扩建后现金缺口收窄，供应商相对优势会减弱。未核到同截点两股估值、二线订单和相关 ETF 当日权重，无法判断资本支出差异是否已经计价，不据此配对或买期权。

## 8. 中国股指与公司专题

**跌势横跨行业，但用沪深 300 做多腿会重新引入金融股风险。** [现货](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-25/part-aaeb32b1aa31691f9796.parquet)、[1 月同合约](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)比较以 25 日收盘为终点，起点分别为[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)、[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)、[18 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)与[11 月 27 日同月合约](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/radar_history.json)。按收盘比值，变动为 %。期货基差按期货减现货，月差按 1 月减 3 月，单位点。

| 现货／期货 | 现货 1/3/5/20 日 | 期货 1/3/5/20 日 | 1 月收盘／基差／月差 | 1 月成交／持仓／四个月合计增仓，手 |
|---|---|---|---|---|
| 上证50／IH2701 | −0.27/−0.49/−1.11/−2.93 | −0.02/−0.38/−0.89/−2.63 | 2742/−9.70/35.6 | 11037/22207/+3006 |
| 沪深300／IF2701 | −0.68/−1.36/−2.20/−3.94 | −0.56/−1.29/−2.04/−4.15 | 3885/−17.84/48.0 | 24334/64469/+8837 |
| 中证500／IC2701 | −1.46/−2.58/−2.47/+0.07 | −1.27/−2.45/−2.19/+0.36 | 6287.8/−29.97/106.2 | 30349/62974/+10303 |
| 中证1000／IM2701 | −2.21/−3.30/−3.26/−0.88 | −1.90/−3.19/−3.06/+0.02 | 5904.8/−25.68/97.6 | 61221/115544/+30582 |

[商品仓同一日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/latest.json)16 份合约收盘、结算、成交及持仓与权益仓相符。IM2701 增 5235，3 月增 18956，合计增仓不等于净空。若卖 IM 再多一手 IF，按每腿往返 1500，同一退出时点须 IF 较入场再涨超过 5 点才比单空好。[18 日至今](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)一比一组合毛赚 13000，单空 37240，差在多腿损失 24240。共同反弹时多腿能保护，风格反转则双输。

[全 A](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-25/part-dfd280a3da56dd1c4cc1.parquet)上涨 735/5577，涨股成交额只占 24.50%。[市值末千](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json)与中证 1000 零交集，分别涨 33/996、198/1000。按[11 日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14 日调样](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)后复核[25 日价格](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)，沪深 300 对中证 1000 的涨股金额占比，旧样本 35.68% 对 25.64%，新样本 31.33% 对 26.36%。剔除[银行和非银金融](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/sector_rotation/trade_date=2026-12-25/part-7ed6f3ef07e242d88909.parquet)后，旧、留样、新名单之差依次 +0.70、−0.52、−4.22 个百分点。新样本 21.61% 对 25.83%，但上涨家数 70/254 对 184/972 仍是大盘占优。可以说金融权重托底，不能据成交额单项排除局部轮动。

[25 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-25/part-e11449a5a1e5eea1a860.parquet)确认 0/35，[融资](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-25/part-4ffa9f0c5898de86e011.parquet)也未齐。用[23 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-23/part-6d2c8c6874ca4e734798.parquet)到[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-24/part-51948924956957e9fdd5.parquet)确认份额差乘 24 日净值逐只复算，35 项均匹配明细，摘要布尔筛选遗漏前日浮点确认值。中证 1000 五只估算净申购 11.59 亿元，剔除 159845 后为 −16.59 亿元，不能给周五买盘背书。

**滚动平值变贵，固定执行价并没有。** [权益仓 24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-24/part-555ec03de6923816fb59.parquet)到[25 日 Wind 链](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)，1 月 15 日 MO 平值从 6100 换成 5900，IV 从 28.59% 到 30.19%，固定 5900 两腿均值却从 30.235% 到 30.19%。25 日 6200 购、5600 沽 Delta +0.2549、−0.2392，购减沽 IV 为 −5.05 个百分点，前日这两腿不满足 25Δ。1、2、3 月[平值](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet)为 30.19%、29.36%、28.37%，近端保险最贵。中证 500 的 IC 不能用 MO 无误差替代。

[商品仓模型](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/radar_latest.json)与[历史](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/radar_history.json)两日均为 separate_prices_v3，按收盘平价远期、假设利率 1.5% 拟合，1 月 HO、IO、MO 各抽 14 份。24→25 日滚动平值依次 10.76→10.64%、15.09→14.76%、28.98→30.28%，25 日结算口径 10.63%、14.76%、30.29%。HO、IO 收盘双翼 Delta 分别 +0.233/−0.260、+0.227/−0.260，购减沽 −0.37、−0.75 个点。[MO 沽腿 5700](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/latest.json)收盘 −0.306，结算 −0.307，距目标超 0.05，不报该模型标准偏斜。6200 样本 Gamma 集中不能推出做市商方向。[盘口](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/books/latest.json)未核时，不按日收买保护。

**数据仓全量筛选，本轮核对原始行值。** [八片逐股数据](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_stock_candidates.json)合计 5585 个不同代码，8 只停牌，735 涨、4788 跌、54 平。5577 家有市值，363 家缺可比行业。5214 家可按申万一级与市值五分位双重比较，要求当日成交至少一亿元且 21–25 日复合收益和相对此前五日均额可算，余 2279 家。单日同时偏离两组中位数至少 5 个百分点，向上 130 家、向下 139 家，各取成交额第一核查。两者都不建仓。

- [电科网安 002268，第 02 片第 90 行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/02.csv#L90)收 28.55 元，涨 5.16%，超计算机和同市值组 8.00、6.21 个百分点，成交仅为前五日均值 1.00 倍。[12 月 22 日异动公告](https://static.cninfo.com.cn/finalpage/2026-12-22/1225737093.PDF#page=1)未确认未披露重大事项。[10 月 30 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-30/1225645380.PDF#page=1)单季收入 1.77 亿、归母亏 0.42 亿，累计收入 6.46 亿、归母亏 2.13 亿、扣非亏 2.32 亿，非经常项约 0.19 亿，含政府补助 0.094 亿。经营现金流 −5.41 亿，比归母低 3.28 亿。同比经营流入多 0.72 亿，采购和其他经营支出多 2.80、1.91 亿，职工与税费少付约 1.21 亿，净恶化 2.78 亿。存货较年初多 4.96 亿，备货需由验收回款验证。市值 241.43 亿，若用假设 40 倍年利润检验，需赚约 6.04 亿，第四季需约 8.17 亿，不能由异动推出。
- [瑞芯微 603893，第 07 片第 245 行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/07.csv#L245)收 213.21 元，跌 10%，落后电子和同组 5.26、8.95 个百分点，但五日只落后行业 0.34 个百分点。[10 月 27 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-27/1225627336.PDF#page=1)单季收入 15.73 亿、归母 4.73 亿，累计收入 44.49 亿、归母 13.32 亿、扣非 13.01 亿，非经常项净额 0.31 亿。经营现金流 8.82 亿，比归母少 4.50 亿。同比流入多 13.74 亿，采购多付 11.13 亿，职工多付 1.60 亿，其他净支出增约 0.66 亿，现金流仅多 0.35 亿。扣购建后从 6.94 亿降至 5.48 亿。市值 902.72 亿，同一假设下全年需赚 22.57 亿，末季需 9.25 亿，近第三季两倍。

40 倍仅用于反推。同期采购支出与归母利润的差不能全分摊到存货，以上分解的是现金流同比变化。截点前外部检索未获得可靠数据证明两家公司 25 日有足以重置利润的新公告。要改判，前者看结转与回款，后者看端侧芯片出货能否变成经营现金，若再见收入快于回款则放弃追涨或抄底。行业 ETF 可减个股风险但无法锁定这两项兑现，也未核实时点权重。指数只能表达市场扩散，当前空仓更合算。

## 9. 未来24小时／7天风险与下一窗口地图

**截点为纽约 25 日 22:18。到北京时间 27 日 11:18，以上方案均无交易窗口。** 不假设已有仓位。以下按北京时间，未列明确共识的事件只判断方向。

| 时间 | 验证与动作 |
|---|---|
| 26–27 日 | 关注蔗区霜冻是否真的打断供应、油运是否实际受阻。天气预报本身不增加仓位，若跳过原失效价即撤。 |
| 28 日清晨至 08:00 | [CME 假期表](https://www.cmegroup.com/trading-hours)后按芝加哥周日 17:00 常规复市对应北京 07:00，逐品种开盘须再核。[东京](https://www.jpx.co.jp/corporate/about-jpx/calendar/index.html)[09:00 当地](https://www.jpx.co.jp/equities/trading/domestic/01.html)看邮储相对银行股表现。[伦敦金属交易所](https://www.lme.com/en/trading/trading-venues/trading-times)28 日休市，沪铜缺伦铜同步验证。 |
| 28 日 09:00 起 | [白糖](https://www.czce.com.cn/cn/uploadfile/2023/04/27/20230427112409129.pdf#page=6)和[上期所](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)日盘 09:00–10:15、10:30–11:30、13:30–15:00。股指按[中金所安排](https://www.citicsf.com/e-futures/content/000509/819778)与第 5 章。收盘后看剔金融的中证 1000 涨股成交占比能否重返一半，改变观点，不追认成交。 |
| 28 日 22:30 | [纽约现货](https://www.nyse.com/trade/hours-calendars)当地 09:30 开市。若美元与实际收益率同升，重点检验科技相对收益。 |
| 美东 28、29 日，跨北京次日 | [财政部计划](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf#page=1)先拍 2、5 年再拍 7 年，31 日结算。若尾差走阔且实际利率上行，削弱科技股、黄金反弹解释。核实际公告，不假定场次时分。 |
| 30 日 14:55、23:30 | 两张商品卡先按时退场。[EIA 常规发布时间](https://www.eia.gov/petroleum/supply/weekly/schedule.php)为美东周三 10:30，若高负荷下原油与成品同时去库，上调供应收紧风险。 |
| 31 日 03:00 及日盘后 | [美联储纪要](https://www.federalreserve.gov/newsevents/2026-december.htm)对应美东 30 日 14:00，看加息分歧是否大于点阵图所示。[上期所节前安排](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834543.html)当晚无夜盘，不把退出延到元旦。 |

## 10. 最终行动四行

A. 继续空仓，最可能错过【S1】白糖直接下跌，5119 追空的目标净利不足计划损失一半。  
B. 【S1】【B1】【A1】只按第 4、5 章先满足者试一手，同刻按榜序，不加仓。  
C. 28 日观察广西真实成交与砍运情况，区分短时抢收和持续供应损失。  
D. 回避追跌中证 1000、追买沪铜近月溢价及用单次热搜做空日本邮储。
