# 全球跨资产 Radar｜白糖先看一月，股指先看反弹能走多远

北京时间信息截点 2026-12-26 12:53，周六。研究 v30，收件规则 v29。[权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json) `829da495c419dbd1eb55c688723b79f736f6e917`， [商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/radar_screen.json) `a88f05855f61130293ab3aefbbdf7b037d889bec`。以下时间为北京，海外观测日按当地日期。

## 1. 结论

**继续空仓。周一优先考虑做空一手郑州白糖 2027 年 5 月 SR705。** [广西主流成交](https://www.hisugar.com/home/articleContent?id=2026122516232554211101)下跌，[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/futures/part-019.json)两日增加，五月却只比一月多反弹 1 元。按[夜末 5119](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)直接卖，跌到 5077 净赚 380、回到 5158 亏 430 元。方向有中等依据，只有远月单独反弹才值得接下这笔风险，最长三个交易日。未来 24 小时三项均休市，最可能错过的是周一直接回落到 5090 的 250 元净空间。消息引发低开时无从补拿周五价格。

【S2｜触发28日09:00至10:00首次五月买一5131–5135且一月卖一≤5077；撤销日盘先见五月成交≤5090或≥5158、一月成交≥5086、证实主产区大面积冻损、记录不全、首次未成或到时】

## 2. 全球仪表盘

**美元利率高、信用尚稳，无法把 A 股弱势外推成全球去杠杆。** [纽约 24 日 13:00 早收，25 日休市](https://www.nyse.com/trade/hours-calendars?os=a)，[CME 25 日无新结算](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/christmas-holiday-settlement-times-2026.pdf#page=1)。以下取[Wind 24 日跨市场分区](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)，25 日 16:09 取得，对齐周五 A 股。[25 日分区](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-25/part-5e5a355ca849eb418f64.parquet)另有日经。

|品种与标尺|最近观测|日变 / 五日或一周变|读法|
|---|---:|---|---|
|[美债 2/5/10/30 年，24 日](https://globalcharts.com/markets/bonds/)|4.85/4.86/5.04/5.43%|−1/−1/+1/+1 bp，较 17 日 +4/+4/+5/+5 bp|10−2 为 19、30−2 为 58 bp，长端承压|
|[十年实际](https://investordeskpro.com/data/c/rates) / [盈亏平衡](https://fred.stlouisfed.org/series/T10YIE)|2.87% / 2.17%|+1 / 0 bp|实际利率解释当日名义变动|
|DXY / 美元兑离岸人民币|106.1144 / 6.6809|−0.20% / −0.42%，五日 +0.05% / −0.48%|人民币相对强，压低进口折算成本|
|美元日元 / 欧元美元，[25 日东京 17 时](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261225.pdf#page=1)双边中点|161.82 / 1.0710|[24 日](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261224.pdf) 161.92 / 1.0687，[18 日](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261218.pdf) 161.14 / 1.0724|东京时段，非纽约收盘|
|标普 500 / [纳斯达克 100](https://indexes.nasdaqomx.com/Index/History/NDX)|7430.93 / 28003.51|+0.71% / +0.50%，五日 +3.26% / +2.18%|科技未领涨，纳指前收用[同源历史](https://fred.stlouisfed.org/series/NASDAQ100)|
|[日经 225，25 日](https://indexes.nikkei.co.jp/nkave/archives/data/)|60245.04|−0.61%|亚洲未同步|
|VIX / [MOVE 转引](https://macromoveanalytics.com/volatility/move-index)|14.82 / 82.73|−5.48% / −2.72%，五日或一周 −27.28% / −5.81%|股债波动均降，幅度不同|
|[美高收益](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) / [投资级](https://fred.stlouisfed.org/series/BAMLC0A0CM) OAS，23 日|355 / 96 bp|高收益较 17 日收 16 bp|信用滞后一日，未见全面恶化|
|WTI / COMEX 金 / 铜，连续序列|80.63 美元/桶，3651.5 美元/盎司，5.5125 美元/磅|日 −0.68/+0.28/+0.07%，五日 −0.67/−1.69/+0.46%|仅作背景，不拿连续值成交|

[美联储 H.15](https://www.federalreserve.gov/releases/h15/)可核至 22 日，2/5/10/30 年为 4.85/4.86/5.02/5.41%，十年实际 2.86%。24 日用市场转录与 Wind、FRED 交叉，未称联储新发布。[9 日加息 25bp 后区间 4%–4.25%](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm?v=2)，两年高于中值 72.5bp。不能把远期政策和期限补偿的合数读成三次加息。[纽约联储模型](https://www.newyorkfed.org/research/data_indicators/term-premia-tabs)没有核到同日可用分解，月底拍卖若尾部走弱，先看供给冲击。中美十年差 5.04%−1.5367%＝350.33bp，利差没有阻止离岸人民币升值，未取同时点远期掉期，不把它当美元持有回报。[标普网页](https://www.spglobal.com/spdji/en/indices/equity/sp-500/?index=&p=)未能提取当日数值，采用 Wind，未核美股全市场广度。

**中国。** [指数](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-25/part-aaeb32b1aa31691f9796.parquet)与[3 月期货](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_basis_spread/trade_date=2026-12-25/part-33d4c579ff0fb71ad3d6.parquet)按 25 日收盘，IV 为[Wind 现货附近一月配对](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet)。

|指数|收盘／日变|三月收／结|基差点／占现货|一月 IV|
|---|---|---|---|---|
|上证50|2751.70 / −0.27%|IH 2706.4 / 2710.6|−45.30 / −1.65%|HO 10.61%|
|沪深300|3902.84 / −0.68%|IF 3837 / 3842.8|−65.84 / −1.69%|IO 14.71%|
|中证500|6317.77 / −1.46%|IC 6181.6 / 6184.6|−136.17 / −2.16%|无同标的|
|中证1000|5930.48 / −2.21%|IM 5807.2 / 5806.6|−123.28 / −2.08%|MO 30.19%|

[国债 2703](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/treasury_futures/latest.json) TS/TF/T/TL 收 102.790/107.050/110.450/119.260，结 102.782/107.025/110.440/119.210，结对昨结分别 −0.038/−0.065/−0.075/−0.270 净价点，减仓 4870/5600/8594/4285 手。缺最便宜可交割券及 DV01，不把净价点当收益率基点。[25 日回购](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/funding/latest.json)在 26 日 05:46 已更新，隔夜/7/14 天年化百分数依次为 DR 1.2125/1.3009/1.3015、R 1.2573/1.3973/1.5052、沪 GC 1.300/1.440/1.385、深 1.285/1.435/1.370。7 天 R−DR 9.64bp，上日 9.11bp。仅 DR 隔夜及深圳七天重复，无整组三期限重复。跨年分层存在，尚不能把现货普跌归为全面融资紧缩。

**Human Attention Radar｜人类注意力雷达**

过去 24 小时扫[百度](https://top.baidu.com/board?tab=realtime)、Google Trends [美](https://trends.google.com/trending?geo=US&hl=en-US)、德、[日](https://trends.google.com/trending?geo=JP&hl=ja)、印、巴西和[开发者榜](https://github.com/trending)、[HN 日榜](https://news.ycombinator.com/front?day=2026-12-25)。美区补查 4 小时与 7 天。滚动榜缺分钟级历史快照，不用取数时排名倒填截点，日区缺同口径加速度，保留一条带初见时刻的记录。

日本「ゆうちょ銀行 不正アクセス」[历史榜](https://tweetan.dtn.jp/trend/keyword/331747)当地 26 日 03:40 初见，存档最高第 2、量级栏 2000 Vol，排名非精确截点值。按一次事件计。[日本邮储银行 25 日通知](https://www.jp-bank.japanpost.jp/aboutus/press/2026/pdf/pr26122501.pdf#page=1)披露 24 日发现问题后停办该国际汇款服务，确认汇款人与收款人资料分别 379 和 360 名，未见异常汇出或其他服务受影响。按[每笔 3000 日元](https://www.jp-bank.japanpost.jp/kojin/sokin/kokusou/kj_sk_ks_websvik.html)，假设永久流失千笔，毛手续费少 300 万，仅相当于[11 月 13 日半年报第 7 页](https://www.jp-bank.japanpost.jp/aboutus/press/2026/pdf/pr26111304.pdf#page=7)合并手续费等收入 1022.64 亿日元的 0.00293%。赔付和修复支出另计。

25 日[7182](https://finance.yahoo.co.jp/quote/7182.T/history)跌 0.83%，[银行指数](https://jp.investing.com/indices/topix-banks-historical-data)跌 1.01%，相对强约 0.18 点。[共同社报道](https://kumanichi.com/articles/2073213)已是当地 23:20，行方发布时间未精确到分，这段表现不能算新闻后的定价。最强反例是声誉损失导致其他业务流失。28 日北京 08:00 [东京开盘](https://www.jpx.co.jp/equities/trading/domestic/01.html)后复核，只有出现跨业务停服、赔付义务与相对弱势才重估，单一服务恢复即放弃，不凭搜索量做空。

## 3. 当前定价与关键分歧

**白糖的主要分歧在五月要保留多少升水。** [泛糖 24 日](https://www.hisugar.com/home/articleContent?id=2026122417321116292902)与[25 日](https://www.hisugar.com/home/articleContent?id=2026122516232554211101)广西主流成交 5076→5034 元/吨，周五报价仍见 5120–5150，报价不能替代成交。[前日](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/snapshots/2026-12-24.json)到[25 日日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)，一月收 5086→5060，五月 5131→5101，五月减一月 45→41。[23:00 夜盘末根](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)两者分别反弹 17、18 至 5077、5119，差为 42。五月对广西成交的粗差扩至 85，含地区、品质、税运、时间差，不能当可锁定基差。若一月守 5077、五月继续贵 42，空五月只能亏成本。要赚到 5077，须一月跟跌至约 5035，或五月升水被压掉。前者接近已见的广西成交，后者缺少持有成本消失的依据。

[Wind 仓单分片](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/futures/part-019.json)白糖产品行 25 日原生值 11022、前值 5722，差 5300；[24 日快照](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/snapshots/2026-12-24.json)前值仍是 5722。[期弈雷达逐日表](https://www.qyld.info/variety-detail/SR/quotes)列 23、24、25 日为 5722、10022、11022，故单日增量可能只有 1000。仅采信两日增加 5300 个原生单位，不换吨，不判定集中注册时点。仓单增加支持可交割货变多，也可能只是旧货注册。五月增仓 34595，一月减 10094，六个月合计仍增 37195，移仓解释不完。价格与量仓算一层，区域成交与到货线索保守合计一层。

[截至 21 日广西开榨 69 家](https://www.msweet.com.cn/eportal/ui?articleKey=3230852&columnId=2590629&pageId=2590581)，与上年持平，日榨能力 54.8 万吨、少 0.8 万吨。眼下的卖压更像新糖逐步入市，缺少产能骤增证据。[26–28 日霜冻预报](https://www.hisugar.com/home/articleContent?id=2026122414273122891594)和[巴西 Conab 22 日估计 2026/27 榨季产糖 4223 万吨、降 4.4%](https://www.gov.br/conab/pt-br/assuntos/noticias/producao-de-cana-deve-chegar-a-694-2-milhoes-de-toneladas-na-safra-2026-27-aponta-conab)是反证。人民币偏强有利于进口，但国际供给减少和天气损失可能抵消。先看一月能否越过周四收盘。外部资料于北京 26 日本轮检索，只取 12:53 前已发布内容。

**顺丁橡胶紧在眼前，二月还要涨多少才补得上？** [上期所日盘合约行](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/futures/part-002.json)和[夜盘 93–95 行](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/night/part-004.json)显示，一、二、三月日收 17640/17310/16930，夜末 18235/17780/17300，各涨 595/470/370。二月日增仓 8126，三月增 6329，全月增 16637，夜间无持仓值。近端拉动确有延续，不能直接判定夜间是空头回补。二月夜量 197795 手，24 个五分钟时段有交易。[上期所 12 月 24 日公告](https://www.shfe.com.cn/publicnotice/newsrelease/202612/t20261224_834627.html)从 28 日交易日起仅列三、四、六月做市，[上周期](https://www.shfe.com.cn/services/trading/marketmaker/202611/t20261124_834194.html)还列二月。夜盘已属新周期，成交活跃仍不能保证退出深度。

[华泰期货 25 日早报](https://finance.sina.com.cn/money/future/fmnews/2026-12-25/doc-inkfiepr7209744.shtml)列高顺开工率 66.62%，贸易商库存 3880 吨、企业 19400 吨，分别降 460、300；[盘后更新](https://finance.sina.com.cn/money/future/fmnews/2026-12-25/doc-inkfivmf6524885.shtml)仍指原料检修和部分企业降负，同时轮胎开工走弱。[国泰君安期货 25 日据隆众等测算](https://finance.sina.com.cn/money/future/fmnews/2026-12-25/doc-inkfirau0840303.shtml)，23 日企业与社会仓合计 3.31 万吨，周增 0.61%，样本并非上述两项简单相加。完全成本估 18826，按现货亏 1126，倒算现货约 17700。按夜价卖货还差 1046 才覆盖成本，原料等总成本回落 5.56% 就可抹平。成本线不是可成交底价。仓单[原生值](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/futures/part-019.json)仍为 8930。量价与曲线合并一层，产能与原料约束一层，库存方向冲突不加分。

**原油近月贵，通胀能否接力取决于产品需求。** [12 月 23 日 EIA 周报，18 日对 11 日](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)美国商业原油 422.481→423.309、馏分油 113.340→115.001 百万桶。[炼厂原油投入](https://www.eia.gov/dnav/pet/pet_pnp_wiup_dcu_nus_w.htm) 17.170→17.483 百万桶/日，开工率 96.9%→98.2%，[汽油供应量](https://www.eia.gov/dnav/pet/PET_SUM_SNDW_DCUS_NUS_W.htm) 8.457→8.854 百万桶/日。高负荷尚未去库存，汽油消费代理改善不足以证明全桶利润修复。上海原油 2027 年一、二月 [SC2701/2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json) 25 日收盘 585.4/568 元每桶，近月贵 17.4。[夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json) 587.2 与 573.1 最后交易分别为 22:45、02:30，不能直接确认同步收窄。未核同刻裂解、航线运费或地缘事件对应的实际断运量。除非产品去库伴发近端持续走强，暂不押注能源二次推高美元通胀和长债收益率。若运输中断，橡胶原料成本与进口糖到岸成本都可能跳升。

**燃料油强于低硫，先把月份配平。** [低硫 LU](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/futures/part-004.json)主力二月、[燃料油 FU](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/futures/part-002.json)主力三月。直接相减 4465−3700＝765，掺入 FU 二三月差 68。按相同的 24 日结、25 日结、日收、23:00 末笔，[LU](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/night/part-011.json) 减 [FU](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/night/part-008.json) 二月为 867→726→626→697，三月 826→730→645→710。三月从 24 日收盘算，LU 4406→4410，FU 3594→3700，收窄主要靠高硫走强。若三月回 645，[空 LU](https://www.ine.cn/upload/20211018/1634548472970.pdf#page=1)、[多 FU](https://www.shfe.com.cn/products/futures/energyandchemical/fu_f/standard_fu/202312/t20231205_327331.html)各一手 10 吨毛利 650 元，假设四边滑点与费用共 200 则净 450，回 730 亏 400。两月回到 726/730 就撤回弱势判断。日内反弹已收掉大半跌幅，缺同口径船燃成交、炼厂出率及运费推动，放弃，先看复市后实货高低硫价差。

## 4. 统一机会榜

现=参考价，条=条件价，分数不代表胜率

| 方向 | 总分 | 逻辑25 | 赔率25 | 催化20 | 价与波15 | 技术15 | 预期持有 | 阶段 | 工具 | 亏损封顶 |
|---|---|---|---|---|---|---|---|---|---|---|
| S2 新糖供应压价 | 现63/条71 | 18/18 | 12/19 | 13/13 | 10/13 | 10/8 | 至30日14:55 | 待触发 | SR705 空1 | 否 |
| B2 顺丁供应收缩 | 现60/条62 | 17/15 | 10/17 | 14/12 | 8/11 | 11/7 | 至30日14:55 | 放弃 | BR2702 多1 | 否 |
| I2 小盘弱势延续 | 现56/条65 | 17/16 | 8/17 | 12/11 | 9/12 | 10/9 | 至30日14:55 | 待触发 | IM2701 空1 | 否 |

- S2｜SR705=5119元/吨×10@2026-12-25 23:00末笔五分钟收盘｜商品2层/中｜条件价=5131–5135元/吨｜【S2｜触发28日09:00至10:00首次五月买一5131–5135且一月卖一≤5077；撤销日盘先见五月成交≤5090或≥5158、一月成交≥5086、证实主产区大面积冻损、记录不全、首次未成或到时】
- B2｜BR2702=17780元/吨×5@2026-12-25 23:00末笔五分钟收盘｜商品2层/中｜条件价=17640元/吨｜【B2｜触发仅研究17640且二三月差>380；撤销本期不下单，28日10:00结束观察】
- I2｜IM2701=5904.8点×200@2026-12-25 15:00收盘｜非商品/中｜条件价=5956–5960点｜【I2｜触发28日09:30至10:30首次买一5956–5960且现货<5994.34；撤销当日先成交≤5883.4或≥6019、现货先达5994.34、记录不全、首次未成或到时】

**当前最强仍是 S2。** 区域成交确有让价，近强远弱的证据却还不够，尤其夜间两月几乎等幅回升。只有远月弹得更多，且近月不转强，才有理由承受天气反转。条件分改善来自售价，技术分反降，因买盘可能延续。B2 是最强的不同驱动，成本挤压已经发生，二月回落若来自需求崩落，价差仍强也救不了多单。价格改善时逻辑、催化和技术同时下调，本期不参与。

I2 的独立依据是现货反弹失败和行业扩散，贴水回收与海外信用改善压低追空价值。反弹时技术和催化各低一分，因卖压可能已释放，周一早盘仍留近三个交易日观察二次下探。S2 若因近月转强失效，I2 满足自身条件才成为首选。油品价差缺实货支持，美元长端和黄金缺同期限可验证交易成本，不能靠宏观方向挤进榜单。

## 5. 三个方案的成本与退出路径

**一次只取一手，其他资金留现金。** 同取 30 日 14:55 退出，以 24340 元作计划亏损比较上限，不把较小止损放大成多手。触发不同步时比较首个能做的方案，同时出现优先 S2，不叠仓，不加仓。空仓按增量损益零。下表均为人民币，按目标、失效或时间先到者退出，不用事后最优价。假日后若越区但没碰撤销线，只看窗口内首次重新合格报价。消息已改变供需时不能照搬旧报价。

**【S2】只卖五月，观察一月。** 供应释放支持近端偏弱，霜冻导致的短期抢收可能增加供应，也可能因糖分损失而压低最终产量。真正不利的是一月已率先收回失地。以[24 日收盘 5131、结算 5158](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/snapshots/2026-12-24.json)为回抽起点与失效点，5135 为起点上方四跳的主观容差。用夜末一月价 5077 作为五月目标情景。只看 28 日日盘最初一小时，阈值见【S2】。5131 较夜末高 12，约为夜盘振幅 25 的一半，且高于夜高 5122，不能预设成交。若一月不动，五月需升水至少 54，若两月齐涨 12，一月达 5089 就已撤销。这是等远月偏贵，放弃整条曲线的反弹。

自 09:00 起逐笔看有一手深度、同秒更新的五月买一和一月卖一，首个合格报价按买一限价卖，未即成撤回。撤销优先。冻损只认省级农业部门或主产糖企对多个主产县减产的公开确认，局部预报仅观察。入场后用一手卖一≤5077 止盈、≥5158 止损，或一月成交≥5086、同级冻损确认时立即买回，最晚 30 日 14:55 开始平。早退按实价算。持仓中近月先强、五月仍在 5131 时退出约亏 40。无加仓。

[白糖合约资料](https://gffcc.com/h5/wzxqh5?articleid=505366&code=zzspjys)及[逐月参数](https://fee.suiqierdong.com/czce/sr/)，10 吨/手，跳 1 元即 10 元。按[期商费表](https://www.eafutures.com/sxfbz.html)双边 16、滑点两跳 20、资金 4，往返共 40 元。[第三方板价](https://www.9qihuo.com/shouxufei/SR)参考上限 5361、保证金 6%，[期商示例](https://www.eafutures.com/bzjbz)按 13% 预留，条件价 5131 名义 51310 元，保证金约 6670 元。提高至 20% 约增 3592 元，另备浮亏。

|空一手，净元|目标 5077|失效 5158|净比／保本|时间退出 5119|跳至 5198|
|---|---:|---:|---|---:|---:|
|参考 5119|+380|−430|0.88 / 53.09%|−40|−830|
|条件 5131|+500|−310|1.61 / 38.27%|+80|−710|
|条件 5135|+540|−270|2.00 / 33.33%|+120|−670|

若只回到 5101，5131 卖净赚 260，低于计划损失。成本翻倍时到 5077 净 460 对 350。若两月等跌，直接空五月赚钱，卖五月买一月却不赚钱。反之，五月只涨 2、一月涨 20 才轮到价差占优。近月临近交割，放弃两腿。若开盘不回抽直接到日低 5090，从 5119 模拟最多先取 250，空仓放弃这段，也避开先涨回 5158 的 430。若按首板 5361、次日再涨 8% 压力假设，参考亏 2460/6749，5131 亏 2340/6629，次日幅度仅作冲击测试。

**【B2】追涨与等回撤均放弃。** [合约](https://www.shfe.com.cn/products/futures/energyandchemical/br_f/standard_br_f/202312/t20231205_327333.html) 5 吨/手，跳 5 元即 25 元。按[开平费](https://fee.suiqierdong.com/shfe/br/)与[期商表](https://www.eafutures.com/sxfbz.html)较高情形预留 20、滑点三跳 75、资金 5，合计 100。二月日收 17310 是夜间溢价全部消失的失效点，目标 18235 借一月夜价测算强延续。若一月不动，要求一二月差从 455 归零；若差不变，一月得再涨到 18690。更保守的是只重访二月夜高 17825。

|多一手，净元|强延续 18235|跌到 17310|净比／保本|时间退出 17780|跳到日低 16950|
|---|---:|---:|---|---:|---:|
|参考 17780|+2175|−2450|0.89 / 52.97%|−100|−4250|
|对照 17640|+2875|−1750|1.64 / 37.84%|+600|−3550|

两种入价只回 17825 分别净赚 125/825，回到 17700 则 −500/+200。28 日 09:00–10:00 用一月日收 17640 作二月回落对照，三月不动则月差 340，已低于日收 380。若要求二月买一减三月卖一仍大于 380，二月卖一 17640 时三月卖一最多 17255，且买卖价差会进一步收紧约束。三月单独走弱也能满足价差，不能证明二月要涨。假想成交后按二月买一先到 18235 或 17310 退出，价差退回 380 或以下提前退出，未到则 30 日 14:55 平。前表假定没有先触发价差退出。

[交易所 7 月 8 日通知](https://www.shfe.com.cn/publicnotice/notice/202607/t20260708_832506.html)与[25 日合约对照](https://hq.9qihuo.com/shouxufei)支持按一般保证金 12%、限幅 10% 压测，参考名义 88900 元、保证金 10668。按[风险办法](https://www.shfe.com.cn/regulation/exchangerules/otherrules/202606/t20260622_832192.html)首板 15400、续跌 13% 测试，参考亏 12000/22010，17640 亏 11300/21310，若保证金按原名义提至 15% 另需 2667。两案止损均不封顶，封板、追加保证金及无法退出可同时发生。均为人民币、期内无展期。保本只算目标与止损两态，原价平各亏成本。

【S2】若入场后 54 元的跨月差不变，一月要到 5023 才能拿满，低于广西周五成交 11 元。若一月只回 5034，五月 5088，净赚 390 元。相比之下，等五月跌回 5101 才确认新糖压价，至 5077 仅赚 200，对回到 5158 亏 610。故不等跌破，也不把基准情景定成跨月价差消失。顺丁则相反，若二月先涨至夜高再追，余下至一月夜末净 1950，对回落亏 2675，后手接力必须更强。

**【I2】中证 1000 一月期指只等卖价。** [25 日 IM2701 收 5904.8、结 5909.6](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)。[当日五分钟](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-25/part-337153f51bf937f0df36.parquet)量价均值 5955.77、午后最高 5956，允许高四点。现货以[周三收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-23/part-12236ab44f1e8c19c398.parquet)四舍五入至两位设撤销线。自当日首笔成交看撤销，撤销优先。按榜内窗口，以同秒指数和有一手深度的买一首次满足即按该价限价卖，未即成即撤。若贴水仍为 25.676，5956 对应现货 5981.676。若恢复到 45.37 则对应 6001.37，已取消。入场后按卖一≤[7 日低点 5852.2](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-07/part-55df58ac6f17c5f256bb.parquet)或≥[24 日收 6019](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)买回，未到则按时退出。

[2027 年 1 月 15 日到期](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf#page=1)，200 元/点。按[费表](https://www.eafutures.com/sxfbz.html)高费率平今计，费用预留 1240、申报 2、四跳 160、资金及余量 98，共 1500。[按 15%](https://www.eafutures.com/bzjbz)参考与 5956 占款约 17.71/17.87 万，提至 20% 另备约 6 万和浮亏。

|一手空单，净元|目标 5852.2|回到 5904.8|失效 6019|跳至 6077|连续两板压力|
|---|---:|---:|---:|---:|---:|
|参考 5904.8|9020|−1500|−24340|−35940|约 −25.07 万|
|等至 5956|19260|8740|−14100|−25700|约 −24.04 万|
|等至 5960|20060|9540|−13300|−24900|约 −23.96 万|

按昨结连续涨 10% 且首日板上结算，首板参考与 5956 分别约亏 12.07/11.04 万。若直接跌到 5883.4 就止跌，只能先见参考价空单净浮盈 2780，等至 5956 再跌到该处可取 13020，仍低于计划损失。若现货只跌 20 而贴水消失，参考空单约亏 2620。更容易发生的是再探周五低位，破位后回到月初低位还需要新的减仓压力。与 S2 共同暴露于人民币转弱或政策刺激后的风险资产反弹。BR 若因需求回落而跌也无法保护前两项。

**上期跟踪。** [12 月 26 日 11:18 的 S1、B1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/1d638719b39f98ca6f2c135cd4649c0746d26c42/reports/2026/12/26/20261226T113848+0800_d4f6366b5074a58d66f2eae2e0844b33/global.md) 同限 28 日日盘、最迟 30 日 14:55 退出。SR705 空 5155–5160，先见≤5077 或≥5198 撤。BR2702 多 17320–17350，先见≤17050 或≥17900 撤。两项日盘尚未开始，均未触发、未见撤销，原日盘结束即失效。前者若按原目标 5077、失效 5198、费用 40，5155 入场净利 740 对净损 470，但要涨 36 才能参与，糖价已可能随近月一起修复。后者须回吐至少 430，若三月不动，二三月差只余至多 50，原来拿来支持买入的近端强势会消失。两案降为观察，不滚期。

[26 日 07:21 的 C1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/1d638719b39f98ca6f2c135cd4649c0746d26c42/reports/2026/12/26/20261226T074340+0800_48a985377c4819bb44632196dbde3a72/commodities.md) 多 CU2701 空 CU2702 各一手，只限 28 日 09:00 至 10:15 前同步买差 2770–2800、往返≤80 元/吨，先见可卖差≤2690、25 日 14:29 后新一轮上海平水铜成交对一月升水低于 3850 且到货恢复、或到时即撤，按原案最迟 29 日退出。[日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)收差 2860，[夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json) 01:00 差 96760−93590＝3170，同刻国际铜 87210−84170＝3040。两个市场近端都贵，税制不同不直接相减。未到窗、未核见联合反证，保留原时限观察，末笔不能证明两腿成交。

[26 日 11:18 的 A1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/1d638719b39f98ca6f2c135cd4649c0746d26c42/reports/2026/12/26/20261226T113848+0800_d4f6366b5074a58d66f2eae2e0844b33/global.md) 为空 IM2701，28 日连续交易至 14:30 首次可卖 6020–6040，日内先成交≤5890 或≥6080、顺序不明、首次未成或超时撤销，最迟 29 日 14:55 退出。[07:21 的 I1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/1d638719b39f98ca6f2c135cd4649c0746d26c42/reports/2026/12/26/20261226T074340+0800_48a985377c4819bb44632196dbde3a72/global.md) 先摸 5985，含当根首次五分钟收回下方，下一根 5970–5984.8 卖，先到 5883.4 或 6019、下一根未成或 11:30 到期即撤，当日 14:55 平。两案均尚未到窗，未触发、无已知撤销，按原期限跟踪，不并行。前者须越过周五午后全部成交区，后者在收复午后高点后才做空。两者均降为观察。

## 6. 黄金专题

**长线官方买盘托底，短线更像在消化高实际利率和回补后的持仓。** [世界黄金协会 11 月 3 日季报](https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-q3-2026)列三季度央行净买 321.2 吨，前三季 675 吨。[12 月 8 日月报](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12?report=november2026)列 11 月全球实物 ETF 净流出 16 亿美元，持金减 21 至 4254 吨，COMEX 月末净多 471 吨。[21 日周报，第 15 页](https://www.gold.org/download/file/21490/WMM_21_Dec_2026_Twice_the_fun.pdf#page=15)截至 18 日给出净多 518 吨，周度 ETF 重现流入。频率不同，不能拿季度买盘抵消本周赎回。净多已回升，随后的五个交易日美元近乎走平、实际利率偏高，黄金却回落 1.69%。未看到信用恶化和避险买盘同时出现，价格没有给出足够的短线保护。

[24 日外盘和离岸人民币](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)折算 3651.5×6.6809÷31.1034768＝784.33 元/克。[上期所黄金期货 2027 年 2 月 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/commodity_context.json)前收、日收、夜末为 788.42、781.72、787.50，夜末比日收涨 0.74%，仍低于前收。与折算价的约 0.4% 差含时段、交割和汇率口径差。美元金涨 1% 同时美元兑人民币跌 1%，折合反而约跌 0.01%。[23 日 GVZ](https://fred.stlouisfed.org/series/GVZCLS)为 26.96，[国内一月 25 日到期的二月金 784 购](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/options_SHFE_AU/part-001.json)隐波约 22.43%，期限和标的均不等同。

若拍卖疲弱、实际利率上行而金价能在 ETF 持续流入中收复上周水平，政策信用受损的解释会变强。此时 3–6 个月牛市看涨价差可用卖出高执行价抵部分时间成本，却封住极端涨幅。微型黄金期货 MGC 直接承受回撤与汇率风险，金与长期美债双买看涨只在衰退或宽松中可能同赚，通胀反复会伤长债。反向做空又要对抗央行需求。缺三至六月同期两腿报价、长债波动和微型准确月价，不借近月 IV 估价。保留现金，所谓政策信用期权并无合同限损。

## 7. AI专题

**供应商把订单转成了现金，云厂商仍要先垫钱。** 下表均为单季 GAAP、百万美元，上年同期→本期。购建支出仅取现金流表，微软为固定资产，英伟达还含无形资产，不把两者相减当行业净利润。

|公司与期末|收入|毛利／营业利润|净利润|经营现金流|购建|经营减购建|
|---|---:|---|---:|---:|---:|---:|
|[微软，10 月 28 日披露 9 月季](https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast)|77673→92279|53630→62559 / 37961→45915|27747→36629|45057→58000|19394→39367|25663→18633|
|[英伟达，11 月 17 日披露 10 月 25 日季](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/)|57006→115844|41849→86676 / 36010→77520|31910→65287|23750→48253|1637→4422|22113→43831|

微软毛利率 69.05%→67.79%，营业利润增 7954，毛利多 8929 被费用多 975 部分抵消。经营现金增加 12943 中，净利多 8882、折旧等多 3597、投资及衍生品损益调节少 4138，余 4602 含递延税多 2118 和其他周转项。现金购建增 19973，净余下降 7030。若经营现金不变，购建须降到 32337 才能恢复同期余量。若不降，经营现金须再增 12.1%。融资租赁、机房通电到计费的时滞均使本季回报不能直接外推。

英伟达毛利率 73.4%→74.8%，营业利润增 41510。经营现金多 24503，净利多 33377，应收和存货分别多占 12469、3325，其余净增 6920，内含应付改善 4647。四季度公司展望含额外一周，收入 1300 亿美元上下 3%，不假设中国数据中心计算收入，毛利率 71%–72%。取中点，毛利 929.5 亿美元，仍超本季 866.76 亿。若毛利率 71.5%，收入约 1212.25 亿才与本季毛利持平。周数效应让总量比增速更好看，指引不等于股价共识。

设备先看扩产订单和验收，芯片和网络要看出货与应收，电力和机房受并网进度限制，云端看利用率能否覆盖折旧，软件要靠增量付费兑现。二线订单若需提前备货，毛利增长也可能耗现金。若实际利率抬升、利润预期没降，先归为估值压力。若芯片回款变差且毛利跌破上述边界，再怀疑需求。若云端现金跨过缺口，做多供应商、做空云厂商的逻辑反而削弱。未核同刻远期倍数、市场一致预期、两只可分离上述敞口的 ETF 实际成分权重和跨财报期权报价。不能从财报优劣推断一致预期落后，放弃多空组合与买波动。

## 8. 中国股指与公司专题

**国内弱点在反弹后再度跌破原位的股票，最难解释的是期货为何相对抗跌。** 按[现货](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-25/part-aaeb32b1aa31691f9796.parquet)和[同一 2701 合约历史](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/radar_history.json)，对齐[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)、[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)、[18 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)与 11 月 27 日。20 日起点用当时次月，未连换主力。均为截至 25 日收盘收益率，%。

|指数|现货 1 / 3 / 5 / 20 日|相应一月期指 1 / 3 / 5 / 20 日|[上涨数／成交占比](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)|
|---|---|---|---|
|50|−0.27 / −0.49 / −1.11 / −2.93|−0.02 / −0.38 / −0.89 / −2.63|21 / 42.00%|
|300|−0.68 / −1.36 / −2.20 / −3.94|−0.56 / −1.29 / −2.04 / −4.15|109 / 31.33%|
|500|−1.46 / −2.58 / −2.47 / +0.07|−1.27 / −2.45 / −2.19 / +0.36|153 / 27.92%|
|1000|−2.21 / −3.30 / −3.26 / −0.88|−1.90 / −3.19 / −3.06 / +0.02|198 / 26.36%|

[两仓 16 个合约](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/latest.json)逐一对过[收、结、量、仓](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)，一致。下表均为 25 日，按 2027 年 1、2、3、6 月顺序。[基差](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_basis_spread/trade_date=2026-12-25/part-33d4c579ff0fb71ad3d6.parquet)为期货收盘减现货，单位点，持仓单位手。

|品种|四个月基差|各月增仓|合计量／持仓／增仓|
|---|---|---|---|
|IH|−9.7 / −29.7 / −45.3 / −91.7|−19 / 173 / 2862 / −10|40341 / 94503 / 3006|
|IF|−17.8 / −42.8 / −65.8 / −144.0|2282 / 956 / 4433 / 1166|78588 / 290540 / 8837|
|IC|−30.0 / −87.6 / −136.2 / −302.2|2343 / 659 / 5099 / 2202|123958 / 275868 / 10303|
|IM|−25.7 / −75.7 / −123.3 / −287.5|5235 / 1678 / 18956 / 4713|293937 / 509737 / 30582|

IM 三月合约成交 193140 手，持仓 264488 手。增仓主要在三月，四个月都增，不能只用移仓解释。[会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cffex_member_positions/trade_date=2026-12-25/part-c374cf10bc90ae0325c0.parquet)为 12 合约各自多空前二十，IM 一月双榜重合 14 席的多减空日变动合计 −986，三月 16 席反为 +792，未见一致加空。指数下跌时一月贴水却由[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet) 45.37 点（[现货 6064.3711](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-24/part-fbeaa4e0ae6144c75a5a.parquet)）收至 25.68 点。三月对一月又低 97.6 点，做空三月要多承担贴水收敛风险。

IM 一月 20 日贴水由 79.11 收到 25.68，能解释为何标的跌、期货却微涨。多一手[沪深 300 一月 IF2701](https://www.bocifco.com/newsinfo.aspx?cid=4&id=42089)配空一手 IM，名义 3885×300 对 5904.8×200，1.5 IF−IM 从 −158.5 到 −77.3，风格差已走出 81.2 个 IM 点。两腿预留 3000，IF 自身还要涨超 5 点才胜过单空，波动和行业并不中性。人民币升值、国债期货跌、跨年非银溢价仅小幅扩大，难以确认外资撤退或系统性融资挤压。

**换一批股票检验。** [24 日逐股](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-24/part-f296029ef7f5a8928fbc.parquet)和[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)，全 A 周五 735 涨、4788 跌、54 平，上涨占 13.18%。[行业](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/sector_rotation/trade_date=2026-12-25/part-7ed6f3ef07e242d88909.parquet)中银行和非银涨 0.75% 和 0.82%，电子跌 3.89%。市值最小千只与中证 1000 交集为零。取[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)及 25 日成分，后两者相同，固定周五成交。300 旧、共同、新样本上涨数为 122/300、109/270、109/300，上涨股成交占比 35.68%、35.29%、31.33%。1000 分别 196/1000、184/900、198/1000，25.64%、25.98%、26.36%。剔金融后两指数为 21.61% 对 25.83%，排序翻转。剩余 23 个共同行业等权则为 36.18% 对 28.20%，配对风险集中于行业权重。

周四上涨的 588 家中证 1000 成分有 381 家到周五跌破周三收盘，两日收益连乘，距 1 不足 10⁻⁸ 当平。合计成交 969.59 亿元，占成分交易 37.01%，其中电子 84 家。沪深 300 同口径失守 67/143，明显少于 381/588。28 日收盘若至少 191 家收复，撤回反弹易失败的解释。按周五成交额加权恢复过半方说明大额成交也修复，另看剔金融后 1000 上涨股成交额能否过半。均仅供复判。[证监会 25 日通报](https://www.csrc.gov.cn/csrc/c100028/c7680206/content.shtml)涉及增量政策与稳市机制，[报道时间 19:27](https://api3.cls.cn/share/article/2573220?app=&os=CailianpressWeb&sv=845)晚于收盘，缺分指数规模。

[25 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-25/part-e11449a5a1e5eea1a860.parquet)确认 0/35。[24 日已披露份额变动乘净值](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-24/part-51948924956957e9fdd5.parquet)，300/1000 各五只净估 +31.45/+11.59 亿元，去除绝对贡献最大者 510300/159845 后仅余 +2.05/−16.59 亿。[融资 24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-24/part-cd1031951364772e5f2c.parquet)可比 3898 家余额变动 −13.97 亿，[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-25/part-4ffa9f0c5898de86e011.parquet)尚缺。都无法识别周五最后的买方。

[Wind 期限表](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet)按最近现货的有效购沽配对，年化百分数，1 月 15 日／2 月 19 日上证 50 HO 为 10.61/11.86、沪深 300 IO 为 14.71/15.83、中证 1000 MO 为 30.19/29.355。近月两翼实际 Δ 分别约 +.232/−.260、+.227/−.261、+.255/−.239，均在 0.05 容差内，购减沽 RR25 为 −0.31、−0.61、−5.05 个百分点。IC 无同标的中金所期权。MO 一月持仓 PCR 0.692，不给它方向解释。

**认沽权利金普涨，固定档隐波的涨幅却远小于滚动平值。** [24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-24/part-e0d90cd892d4c4433033.parquet)到 25 日，MO 一月平值从 6100 移到 5900，IV 看似从 28.59% 升至 30.19%。[原腿前日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-24/part-555ec03de6923816fb59.parquet)与[当日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)对齐，5900 购沽平均从 (30.35＋30.12)/2＝30.235% 到 30.19%，6100 从 28.59% 到 28.80%。固定 6200 购减 5600 沽由 −5.20 收至 −5.05，前日 Δ 为 +.352/−.181，不能称固定 25Δ。同月匹配的 27 档认沽收价全涨，26 档有双日 IV，其中 22 档上升。5900 沽权利金 124.2→165.4，IV 30.12%→30.19%，5600 沽 IV 33.50%→33.67%。滚动 RR 从 −4.19 变 −5.05，包含了换档。

另以商品仓 [separate_prices_v3 历史](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/radar_history.json)按远期选档，一月 MO 平值收盘口径 6100 档 28.984%→5900 档 30.282%，当日结算 30.287%。[原腿](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/latest.json) 5700 沽收／结 Δ 约 −.306/−.307，均超容差，放弃该模型的 RR 与蝶式波动。样本 Gamma 集中在 6200 无法识别做市商方向，[126 条盘口](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/books/latest.json)时间未验证。两套算法分开看。

同一退出日若改买 MO2701-P-5900 一张，按[收价](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)165.4 点×100 加往返 300 元（费用 120、价差 180），不行权放弃时最多损失 16840 元，低于 24340 预算。[远期模型](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/radar_latest.json)输入 5911.21、年化 IV 30.282%、利率假设 1.5%，Black-76 以 21/365 年回代 165.40。假设远期与 IM 同点变动，30 日剩 16 天，IM 跌 52.6、横盘、涨 114.2 点的净损益为 +178、−2468、−7216 元。第一种若波降至 26% 则 −1907，升至 34% 则 +1992。判断方向正确仍可能亏。若等到 5956 必须按届时权利金重算。另看 1 月 15 日到期，指数结算 5852.2 时内在价值仅 47.8 点，扣成本亏 12060 元。

**股票异动能否单独买卖？** [数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_stock_candidates.json)。8 个 CSV 分块合计 5585 家，8 家停牌，行业可比 5214 家，有五日收益 5568 家。对 12 月 21–25 日收益、[前五日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)成交均值均可算、当日成交≥1 亿元且有行业和总市值五分位参照的 2279 家，分别与两组当日中位数比较，双超 5 个百分点 130 家，双低 5 点 139 家。以成交额最大的正负各一例核查，计算五日复利和相对行业强弱。

[电科网安 002268，第 90 行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/02.csv)收 28.55，+5.157%，减计算机 −2.844% 和最高市值组 −1.049%，超额 +8.001、+6.205 点。五日 +3.555%，超行业 5.888 点，成交仅为此前五日均额 1.000 倍。[瑞芯微 603893，第 245 行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/07.csv)收 213.21，−10%，相对电子和同市值组差 −5.259、−8.951 点。五日 −9.288%，仅比电子弱 0.341 点，成交 1.197 倍。前者是局部强势，后者的五日结果更像行业共振。

仅对这两家公司在截点前的公开披露作检索。下列财务金额为百万元人民币，归母及扣非均用归属上市公司股东口径。

- [电科网安 12 月 22 日异动公告](https://static.cninfo.com.cn/finalpage/2026-12-22/1225737093.PDF#page=1)明确抗量子密码新业务尚未贡献收入。[10 月 30 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-30/1225645380.PDF#page=1)单季收入 177.26、归母 −41.66，前三季收入 645.79、归母 −212.66、扣非 −231.93，非经常损益约 19.26。同比收入少 111.52，成本仅少 21.81，毛利少 89.71，归母反而改善 0.62，毛利以下净抵补约 90.33，其中销售、管理、研发费各少 56.78、32.67、50.86，余项合计抵消约 49.98。经营现金 −262.76→−540.50，流入多 72.49、流出多 350.23，采购多付 280.14。[长期资产购建](https://static.cninfo.com.cn/finalpage/2026-10-30/1225645380.PDF#page=1) 50.47→46.21，经营减购建 −586.71。市值 241.43 亿元约为九个月收入 37.4 倍。需看到订单交付、验收回款覆盖备货，单靠主题无法补亏，也不逆势做空。
- [瑞芯微 10 月 27 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-27/1225627336.PDF#page=1)单季收入 1572.88、归母 473.24，前三季收入 4449.41、归母 1332.27、扣非 1300.96，非经常损益 31.30。[同期报表](https://static.cninfo.com.cn/finalpage/2026-10-27/1225627336.PDF#page=12)显示收入增 41.64%，成本 1829.16→2386.43，毛利率约 41.8%→46.4%。归母多 552.69，经营现金仅多 34.99 至 882.29，流入多 1373.99、流出多 1339.00，其中采购多付 1112.79。存货较年初多 629.94，购建 153.77→334.07，经营减购建 693.54→548.22。[11 月 19 日说明会通知](https://static.cninfo.com.cn/finalpage/2026-11-19/1225677786.PDF#page=1)不提供新订单量。市值 902.72 亿约为九个月归母的 67.8 倍。端侧新品放量若带来回款，可改变跌停后的选择，若备货快于销售则继续拖累现金。

两个比值均未年化。无法再把量、售价、汇率与套保分别分配到新增毛利，未解释部分留在残差。前者等待业务收入，后者等库存消化。行业 ETF 会稀释前者的特定兑现风险，后者五日相对电子差距小，缺直接持股优势，也没有证据支持追空整个电子板块。指数风险留给 I2，暂不持股。

## 9. 未来24小时／7天风险与下一窗口地图

**最早的宏观信息在周日，最早的国内试单在周一。** 结果均无经核实的独立一致预期，以下检验市场所体现的方向，不以发布日期当意外。

|北京时间|事件或会话|对决策的影响|
|---|---|---|
|26 日至 27 日 12:53|[27 日 09:30 规模以上工业企业利润](https://www.stats.gov.cn/sj/fbrc/bnxxfb/)、广西低温进展|若收入、利润率同修复，弱需求解释减分，单月基数改善不够。冻害取证见 S2|
|28 日 07:50、08:00|[日本央行意见摘要](https://www.boj.or.jp/en/about/calendar)、[东京开市](https://www.jpx.co.jp/equities/trading/domestic/01.html)，当地 08:50、09:00|日元若快速走强且股市同步弱，才提高跨市场减险权重。邮储跟银行板块比|
|28 日 09:00|[郑商所白糖](https://gffcc.com/h5/wzxqh5?articleid=505366&code=zzspjys)、[休市安排](https://www.hongtaqh.com/wsyyt/ywgg/202512/20251218_11350.html)及[上期所](https://www.shfe.com.cn/services/calenderandholidays/holiday/)[日盘](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)，当地同日同刻|25 日夜盘已属 28 日，日盘不再假设第二次夜盘开盘竞价。S2、B2 各按原窗口|
|28 日 09:25、09:30|[中金所交易时间](https://www.citicf.com/e-futures/csc/question/6)及[日历](https://www.citicsf.com/e-futures/content/000509/819778)，当地同日同刻|09:29 撮合可先使 I2 撤销，开盘缺口不能用昨收补成交|
|28 日 22:30，28–30 日夜间|[纽约股票当地 28 日 09:30 开盘](https://www.nyse.com/trade/hours-calendars?os=a)。[美债暂定表](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf#page=1)当地 28 日两年、五年，29 日七年，结果按美东白天至北京次日凌晨观察|若多期限中标利率高于发行前交易且长端实际利率抬升，压低成长股估值。仅一次需求弱不外推|
|30 日 14:55、23:30|三案时间退出，随后按[EIA 常规周三美东 10:30](https://www.eia.gov/petroleum/supply/weekly/schedule.php)复查库存|只用后者更新下一轮，不能拿它确认本次成交|
|31 日 03:00、09:30|[美联储纪要](https://www.federalreserve.gov/newsevents/2026-december.htm)美东 30 日 14:00、[中国 PMI](https://www.stats.gov.cn/sj/fbrc/bnxxfb/)|若政策分歧比利率市场暗示的小且新订单回升，降低追空优先级。若订单走弱，重新评估需求与库存|
|31 日收盘后|[上期所当晚无夜盘](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834543.html)|无法靠夜盘止损。三案已退出，近交割合约不滚动|

## 10. 最终行动四行

A. 继续空仓，最可能错过【S2】新糖压价的第一段，但按夜末卖出到目标仍赚得少于认错所亏。  
B. 【S2】和【I2】仅按第四、五章首次满足者试一手，同时优先前者，不加仓。  
C. 28 日 09:00 先看一月白糖能否领涨，再于收盘检验 381 家失守股票的修复程度。  
D. 回避【B2】及直接买入一月中证 1000 认沽，前者需要紧张向远月传递，后者承担时间和波动率回落损失。
