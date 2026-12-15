# 全球跨资产 Radar｜美债反弹，为什么持有成长股的风险反而变大？

北京时间 2026-12-15 17:12 信息截点。使用 [China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/chat/radar_manifest.json) `9a84e0e6df290cb6069a3ca504e81c11cf869ca0` 和 [China-Commodities-Engine](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/radar_manifest.json) `23b98381268258b21b94ceaabbd364ea3abda39b`。仓内为 Wind 及标明的模型数据。公开资料于北京时间 12 月 15 日 17:14–17:30 查阅，限截点前可见内容，下文时刻均为北京时间，另标当地时间者除外。

## 1. 结论

**继续空仓。** 未来 1–5 个交易日，先看信用与市场参与度能否跟上国债反弹。美国[十年实际利率](https://fred.stlouisfed.org/series/DFII10)在 7–11 日降了 10 个基点，[高收益债利差](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)却扩大 17 个基点。中国最值得复核的是中证500相对沪深300，今天的[两腿收盘价](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/futures_daily/trade_date=2026-12-15/part-8c8109283a250d99be17.parquet)已经吃掉一部分空间。暂不追价，确信度中等。16 日收盘若同业比较仍占优，再按新价核算，优势消失就撤回偏好。今晚先看美国生产者价格数据后美元、利率和股票广度是否同向。

## 2. 全球仪表盘

**美元走强与风险资产承压相互印证，长端收益率下行却没有令信用和科技股同步修复。** 美元资产以 14 日纽约交易日为准，日、周基期为 11 日与 7 日。见[当日跨资产原行](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/cross_asset/trade_date=2026-12-14/part-6ace46a005b9b723dffd.parquet)、[上日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/cross_asset/trade_date=2026-12-11/part-3a021ccb52f8515a5a5d.parquet)、[上周](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/cross_asset/trade_date=2026-12-07/part-1fdbfe1dc4d0b2aba2e0.parquet)，15 日 15:22–15:23 取得。海外换日按源日，下面的亚洲收盘单列。

|指标|最近可核值|日 / 周变化|如何读|
|---|---:|---:|---|
|美债 2 / 5 / 10 / 30 年|4.72 / 4.70 / 4.86 / 5.24%|−2 / −3 / −2 / −2 bp，周 −7 / −14 / −15 / −13 bp|[财政部曲线转引](https://www.econlearn.org/economy-today/treasury-yields)，[5 年](https://fred.stlouisfed.org/series/DGS5)及[30 年历史](https://fred.stlouisfed.org/series/DGS30)。10−2 为 14 bp，30−2 为 52 bp，周收窄 8、6 bp|
|十年实际 / 隐含通胀|2.78 / 2.08%|日各 −1 bp，周 −11 / −4 bp|[14 日 TIPS 曲线转引](https://spotthemoney.com/rates/tips/)，名义减实际为近似盈亏平衡通胀|
|美元指数 / 美元兑离岸人民币|105.9195 / 6.6983|+0.40 / +0.19%，周 +1.21 / +0.46%|离岸人民币相对抗跌，人民币计价商品受部分缓冲|
|欧元兑美元 / 美元兑日元|1.07680 / 161.65|−0.38 / +0.25%，周 −0.57 / +0.62%|日银东京 17 时买卖中点，[14 日](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261214.pdf)、[11 日](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261211.pdf)、[7 日](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261207.pdf)|
|标普500 / 纳斯达克100|6984.58 / 25951.63|−1.15 / −1.37%，周 −3.29 / −1.90%|[纳指公司历史](https://indexes.nasdaq.com/Index/History/NDX)，[路透收盘稿，15 日 08:20 转发](https://www.klsescreener.com/v2/news/view/1842711/wall-street-indexes-fall-1pct-as-ai-concerns-persist)费城半导体跌 3.10%，纽交所新高 38、新低 402|
|韩国综合 / 日经225|5010.04 / 58198.21|−2.36 / −0.83%，周 −5.97 / −3.02%|[15 日 15:25 亚洲记录](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/cross_asset/trade_date=2026-12-15/part-e5cff380cd8d424d27d9.parquet)，周比[8 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/cross_asset/trade_date=2026-12-08/part-d8f4ce343ecac83a4f34.parquet)。跨区承压，不能仅归因芯片|
|COMEX 黄金 / 铜连续|3686.5 美元/盎司，5.2995 美元/磅|−1.78 / −3.44%，周 −3.13 / −4.97%|金铜同跌削弱避险全面启动的解释，连续价仅作背景|
|NYMEX WTI 连续|77.31 美元/桶|+0.47%，周 −4.83%|[路透 14 日结算报道](https://uk.marketscreener.com/news/oil-rebounds-from-four-month-lows-on-fear-of-more-houthi-attacks-ce7850d9dd8af421)的 WTI 77.52、布伦特 84.78 另列，不接续连续收盘|
|股票与债券波动率|VIX 24.61，[MOVE 92.36](https://ca.investing.com/indices/ice-bofaml-move-historical-data)|VIX +5.85%，MOVE +5.45%|风险对冲同时变贵。两者均无持有人方向信息|

**一处会改变判断的前值。** 仓内 VIX 11 日为 26.23，与[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/cross_asset/trade_date=2026-12-10/part-11e212759a6f80b3aab3.parquet)重复，照此会算成 −6.18%。[Cboe 经 FRED 发布的 11 日值](https://fred.stlouisfed.org/series/VIXCLS)及[两日收盘记录](https://ca.investing.com/indices/volatility-s-p-500-historical-data)支持 23.25→24.61，故用 +1.36 点。即使剔除 VIX，纽约新低与信用利差仍支持谨慎。15 日[路透亚盘](https://au.investing.com/news/economy-news/dollar-at-oneyear-high-pressure-ahead-from-central-bank-rate-moves-4833718)美元指数一度过 106，欧元 1.0733、日元 161.83，均非 17:12 同步报价。

**中国收盘有明显分层。** [15 日现货](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/index_daily/trade_date=2026-12-15/part-ac92909773405e7d0513.parquet)及[基差](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/futures_basis_spread/trade_date=2026-12-15/part-2e4cc2135f780538cde9.parquet)以 15:00 收盘计算，另列[期指结算与量仓](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_derivatives/part-001.json)，商品仓[17:01 修订](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_derivatives/part-006.json)，权益仓 IM 结算于 17:02 补入。点数，基差为期货收盘减现货。两仓 16 份期指的收盘、结算、成交、持仓一致，近月基差率经小数转百分数一致。权益仓对昨收，商品仓对昨结。

|现货|收盘 / 日涨跌|12 月期指收 / 结|基差|[12 月期权 Wind 平值 IV](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/option_expiries/trade_date=2026-12-15/part-f7d3c83a1947fc22eef8.parquet)|
|---|---:|---:|---:|---:|
|上证50|2777.92 / −0.64%|IH2612 2770.8 / 2774.42|−7.12|HO 2800，10.465%|
|沪深300|3991.33 / −0.17%|IF2612 3986 / 3990.71|−5.33|IO 4000，15.46%|
|中证500|6556.75 / +0.53%|IC2612 6558.2 / 6570.68|+1.45|无同标的中金所期权|
|中证1000|6195.61 / +0.35%|IM2612 6199.4 / 6208|+3.79|MO 6200，28.76%|

[国债期货 15 日 15:15 收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/treasury_futures/part-001.json)，按 2027 年 3 月合约、每百元面值净价计，TS、TF、T、TL 分别 102.882、107.250、110.695、119.900，较昨结 +0.014、+0.030、+0.045、+0.140 点，持仓各减 207、1474、4680、2718 手。价格普涨伴随减仓，不据此推断新增长久期买盘。缺最便宜可交割券与 DV01，点数不能当收益率基点。

[回购 14 日收盘，15 日 07:34 生成](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/funding/part-001.json)，DR001/007 为 1.2307%/1.2811%，日变 −1.16/+0.33 bp，R001/007 为 1.2514%/1.3196%，日变 +0.02/+0.44 bp。银行间七天差 3.85 bp，交易所 GC001/007 为 1.030%/1.275%（−4.5/−0.5 bp）。没有同日资金骤紧的直接证据，也不能借此认定 15 日有资金流入股票。

## 3. 当前定价与关键分歧

**先区分避险买债与融资条件真正放松。** [联储 12 月 9 日决议](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm?v=2)加息 25 bp 至 4%–4.25%，[预测表](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)对 2027 年底的官员中位数为 4.6%，不能当市场共识。7–11 日十年名义利率下行 13 bp，高收益债 OAS 从 363 升至 380 bp。两者久期不同，不能直接相加估企业融资成本。若这轮反弹真能改善融资，信用利差应回到 363 bp 一带，股票新低也应明显收敛。若实际利率反升过 7 日的 2.89% 且利差继续扩张，成长股将同时承受贴现和融资压力。这两个基准是上周起点，未校准成买卖线。[联储十年期限溢价模型](https://fred.stlouisfed.org/series/THREEFYTP10)只到 4 日的 90.48 bp，无法据此分解 14 日行情。

以联邦基金目标中点对[欧洲央行 10 月 29 日存款利率 2.50%](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261029~9a493adf17.en.html)及[日银 10 月 30 日隔夜目标 1.25%](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261030a.pdf)，年差 162.5、287.5 bp，按 7/365 静态仅约 3.1、5.5 bp。欧日央行各一次意外足以抵消这点息差。缺实际掉期点及基差，不把政策差认作可锁定收益。

**油运受扰如何传到通胀，关键在到岸库存。** [IEA 12 月 11 日月报](https://www.iea.org/reports/oil-market-report-december-2026)显示 11 月供应环比降约 230 万桶/日，全球观测库存少 3800 万桶，但水上少 9500 万桶，陆上反多 5700 万桶，布伦特近月升水收窄。[美国 EIA 12 月 9 日](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)截至 4 日商业原油周增 236.1 万桶至 4.24555 亿桶，战略储备降 338.6 万桶，合并反降 102.5 万桶。汽油、馏分油各增 441.5、589.4 万桶，[开工率](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_4.htm)升至 97.2%。[EIA 14 日市场表](https://www.eia.gov/TODAYINENERGY/prices.php)列 11 日美湾 LLS 裂解约 22 美元/桶，日降 3.1%。

[15 日 15:48 路透盘中](https://in.marketscreener.com/news/oil-slips-on-surplus-concerns-even-as-saudi-arabia-cuts-output-ce7850dedc81f323)布油与 WTI 为 84.83、77.49 美元，仅取价位，报道涨额与上列前结不合。[上海原油 SC2701/2702](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-005.json)结算 559.3/543.8 元，近月贵 15.5 元。地区紧张与美国补库可并存。若成品转去库、裂解走强、近月升水扩大，再提高通胀冲击权重。海外同月同步价差外部检索未获得可靠数据，不能从两地异时价格做套利。

## 4. 统一机会榜

按研究价值排序。以下只比较新仓，空仓为表外基准。参考均为[15 日 15:00 收盘](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/futures_daily/trade_date=2026-12-15/part-8c8109283a250d99be17.parquet)，每组各一手，计划观察未来 1–5 个交易日。五项依次为逻辑、赔率、催化、价格、拥挤，上限 25、25、20、15、15。

|候选工具与方向|参考价|五项判断及总分|吸引力与行动|
|---|---:|---|---|
|中盘相对大盘，多 IC2701、空 IF2701|6494 / 3954|同业占优，前高余量窄，待扩散，基差修复过快，移仓混杂。两状态所需胜率无依据，总分留空|先观察，拒绝按现价追入|
|中证1000相对大盘，多 IM2701、空 IF2701|6144.4 / 3954|近期有韧性，回吐仍可亏，待外围行业参与，折价优势小，增仓方向未知。缺持续性与赔率依据，总分留空|替代观察，暂不建仓|

500 相对 300 的同业优势在两个起点都成立，1000 的行业外参与度偏弱。海外新低偏多使我更重视两腿的残余方向风险，未提供中国中盘上行的独立确认。剔除权益风险后，欧线运价具独立交割机制，但[EC2612 收 2853.5](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-004.json)，对[已定的 2497](https://www.sse.net.cn/index/scfisTrace)，余两次均值要到 3031.75。下一次发布还在 21 日，五日内无法锁定最后一期，不能用到期盈利替代同期退出价。长债与黄金则可能同时受实际利率回升打击。

## 5. 研究卡｜买中盘、卖大盘还剩多少空间

**不承担这组风险。** 令组合价格 S＝200×IC2701−300×IF2701，单位元。按[合约乘数和时段](https://www.htfc.com/wz_upload/png_upload/20240904/1725431432314230b7a.pdf#page=28)，收盘名义多 129.88 万、空 118.62 万，仍净多 11.26 万。两腿等幅跌 1% 会先亏 1126 元。没有估计贝塔中性。用 1 月合约避开 12 月 18 日到期。

[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)至 15 日两腿各贡献 +10080、+1380 元，共 11460 元。扣掉现货变动 8928 元，基差贡献 2532 元，约占 22.1%。[两日基差起点](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/futures_basis_spread/trade_date=2026-12-14/part-477e9274c59dc36b9afa.parquet)分别为 −78.9034、−39.6548 点。假定 300 不动、500 领先 0.20 个百分点（取接近第 8 章 500 对 1000 三日相对收益绝对值的压力尺度），基差不动净得 2223 元，若两腿点数基差退回原位则净亏 309 元。按全程摩擦 400 元反推，至少要领先 0.224 个百分点才持平。IM 替代组相同假设净赚 2078 或净亏 128 元，保本需 0.210 个百分点。小幅领先并不足以稳选工具。

以下只检验值不值得等。往返 400 元假设含四次单腿各一跳共 200 元，另留 200 元给手续费、资金与额外滑点，成本翻倍另测。目标取[15 日两腿同时间戳五分钟收盘组合最高值](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/futures_intraday_5m/trade_date=2026-12-15/part-a6661dc6a2b86572bb77.parquet)，失效取 14 日收盘，时间退出取不迟于第五个交易日。这些是近期价格锚，未验证能以两腿同时成交。损益为每组人民币。

|组合|当前 S|回到日内高位，净利|回到前收，净损|时间退出时不动|盈亏比 / 两状态保本胜率|
|---|---:|---:|---:|---:|---:|
|IC 对 IF|112600|117180，4180|101140，11860|−400|0.35 / 73.9%|
|IM 对 IF|42680|46700，3620|34020，9060|−400|0.40 / 71.5%|

两组都不及空仓的零新增风险。若 16 日确认同业优势后才重估 IC 组，要求净利至少等于计划损失，须满足 101140＜S≤108760，成本升至 800 元时上界降至 108360。保持 IF＝3954，前者意味着 IC 在 6436.8 至 6474.8 之间（按 0.2 点取整），直接续涨反而无法参与。在上界入场，目标净赚与计划净损均 8020 元，保本门槛 50%，横盘仍亏 400 元。该区间仅是算术必要条件。若回落源自行业优势消失、先触失效值或确认后已越过目标，取消原假设。以收到验证数据后第一组能同时成交的多腿卖价与空腿买价计算 S，不能沿用 15 日收盘。失效或越过目标优先取消，无顺序记录不认定触发。即使变便宜，也缺少回升概率依据。

用[中金财富 14 日客户表](https://www.ciccfutures.com.cn/bzjjzdtb/93745.jhtml)的 15% 和 10% 作压力参数。IC 组按收盘名义双边约占 37.28 万元，按 15 日两腿结算则约 37.33 万元，不计组合优惠。若从当日结算起多腿连续跌停、空腿连续涨停，忽略取整、以板价再结，较收盘入场一板、两板分别约损 24.81、49.59 万元，含 400 元。跳空、追保及单腿失去流动性会使计划退出落空。海外科技再跌、美元再升且国内中盘补跌时，两个组合都可能受损，不能叠加。

## 6. 黄金专题

**短线更像美元走强下的风险压缩，避险需求仍有局部证据。** 14 日美国实际利率降 1 bp，黄金连续却跌 1.78%。即使不看实际利率，金、铜、科技股同时下跌也不支持资金全面转向黄金。不能仅凭共跌认定强制平仓。[路透 15 日 14:27 观察](https://ca.marketscreener.com/news/gold-prices-climb-with-us-inflation-data-in-focus-ce7850dedf80f723)现货金 3695.36 美元/盎司，脱离前日低位 3653.89，仍未证明趋势反转。

[世界黄金协会 12 月 3 日](https://www.gold.org/goldhub/gold-focus/2026/12/central-bank-gold-buying-marches-october)所列 10 月央行净买入 40 吨是慢变量。[11 月全球黄金 ETF](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12?report=november2026)减持约 21 吨，但[12 月 14 日周报，第 19、21、26 页](https://www.gold.org/download/file/21479/WMM_14_Dec_2026_False_claims.pdf#page=19)显示，截至 11 日当周增加 8.8 吨，欧洲增 10.7 吨，北美、亚洲各减 1.1、0.9 吨，其他增 0.1 吨。同期伦敦下午定盘周跌 0.9%。截至 8 日 COMEX 期货净多 487 吨，周增 5 吨由基金减 4、其他增 9 合成。买盘有地区与账户差异，不能与月度央行购金直接相加。

同一周报的黄金期货 1、3 月期限平值 IV 为 26.73%、26.15%，三个月 25Δ 购、沽约 26.63%、26.67%，差 −0.04 个百分点。只作供应商概览，未见显著看涨溢价。若美元守住 106 且实际利率反升，现货金仍守前低、ETF 申购扩至北美，才提高避险解释权重。若美元和实际利率都回落而金价破低，取消该假设。

三至六个月看涨价差能降低净支出，也会封住极端上涨收益，横盘降波时净支出仍可能损失。加买长债看涨期权会重复押注实际利率下行。[微型黄金 MGC](https://www.schwab.com/futures/futures-markets)每手 10 盎司，逆向 50 美元即亏 500 美元，另有交割约束。反向追空又面临避险跳涨。外部检索未获得可靠数据为同到期两腿和期货同步定价，暂不选其中任何一种。

## 7. AI 专题

**芯片商的增量收入已经转成现金，云厂商多收的现金还追不上机房投入。** 两家财季末不同，以下各自对上年同季，单位百万美元，营业利润率按未四舍五入收入计算。

|公司、财季|收入|营业利润 / 利润率|经营净现金|现金购建|自由现金流|
|---|---:|---:|---:|---:|---:|
|[英伟达 11 月 17 日，FY27 Q3 截至 10 月 25 日](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/)|57006→115844|36010→77520，63.17%→66.92%|23750→48253|1637→4422|22089→43777|
|[微软 10 月 28 日，FY27 Q1 截至 9 月 30 日](https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast)|77673→92279|37961→45915，48.87%→49.76%|45057→58000|19394→39367|25663→18633|

英伟达按公司自由现金流定义，购建含无形资产，另扣本金支付 24→54。经营现金多 24503，来自净利增 33377，应收和存货分别多占 12469、3325，其余项目合计贡献 6920。数据中心收入约 1076 亿美元。下一季指引 1300 亿美元上下 3%，未假定中国数据中心计算收入。中点环比涨 12.2%，但下季多一周，按 13 周转 14 周折成周均只增 4.2%。若交付与验收推迟，账面收入增长仍可能伴随现金增速走慢。

微软以经营现金减现金购建，未扣非现金租入资产。Azure 收入增长 48%，经营现金多 12943，现金购建却多 19973，自由现金少 7030，降 27.4%。若购建不降，单季经营现金要升至 65030，即再增 12.1% 才能追回上年同期水平。若现金流不变，则要把购建压到 32337。软件续费和云使用量要兑现到回款，才能分辨投资高峰与单位回报恶化。

**按市价倒推回款容错。** [英伟达](https://stockanalysis.com/stocks/nvda/history/?period=daily)和[微软](https://stockanalysis.com/stocks/msft/history/?period=daily)14 日美东 16 时收 123.62、428.19 美元。按[英伟达 10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)12 月 7 日约 240 亿股与微软 9 月末 74.27 亿股近似。英伟达[上财年末季](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Fourth-Quarter-and-Fiscal-2026/)自由现金 34902 加本年前九个月 113672，滚动收益率约 5.01%。微软按[7 月 29 日年报口径](https://www.microsoft.com/en-us/investor/earnings/fy-2026-q4/press-release-webcast)182935−115948＋18633−25663＝59957，约 1.89%。以美债十年 4.86% 作静态压力尺，英伟达多出的约 15 bp 只需滚动现金额外少 43.84 亿美元就会消失。已入账的应收占用不能再扣一次。增长、股权风险及现金流期限不同，这个比较无法单独推出合理股价。

更隐蔽的共同风险见上述英伟达 10-Q 注 10。供应及产能承诺 3900 亿美元，部分可调。担保最高毛额 1180 亿中，SB Energy 占 1050 亿，约 89%。相关建设须融资、电力与机房交付、租约启动，担保才逐步生效。项目延后会同时推迟设备、网络交付和担保生效，不能把上限直接认作当期损失。龙头有现金缓冲，客户集中的二线设备及网络商对单个验收节点更敏感。若融资改善且应收占用回落，才支持从估值压缩转向修复。没有核到可隔离这两类风险的 ETF 权重组合，放弃用两只半导体基金互相对冲。

## 8. 中国股指与公司专题

**中盘胜大盘比中盘胜小盘可靠。** [现货多窗口](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/index_daily/trade_date=2026-12-15/part-ac92909773405e7d0513.parquet)截至 15 日。表中每格依次为 1、3、5、20 交易日。期指量、仓按各日全部挂牌月份合计，成交比较单日总量，跨挂牌周期只能描述市场规模。基差始终取 2612 同代码。原始对照为 [14 日](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_history/part-048.json)、[10 日](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_history/part-045.json)、[8 日](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_history/part-042.json)、[11 月 17 日](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_history/part-023.json)及[本日](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_history/part-049.json)。

|指数|现货收益 %|成交量变化，手|持仓变化，手|近月基差变化，点|
|---|---|---|---|---|
|50|−0.64 / −1.59 / −1.51 / +0.35|−3211 / −7355 / +3945 / −10558|−340 / −6750 / +1041 / −852|+0.75 / +1.12 / +7.26 / +31.64|
|300|−0.17 / −0.64 / −0.56 / +0.37|+3032 / −12467 / +14803 / −5162|−519 / −11640 / −592 / −22753|+3.13 / +5.02 / +13.52 / +52.94|
|500|+0.53 / −0.07 / +0.51 / +4.36|+28285 / −19277 / +6566 / −19552|+3147 / −18634 / −4086 / −11380|+10.95 / +21.90 / +22.04 / +89.66|
|1000|+0.35 / +0.12 / +0.33 / +1.69|+37456 / −42353 / −19461 / −8177|+6991 / −22679 / −11077 / −26664|+9.93 / +20.88 / +6.85 / +73.18|

[IH、IF、IC、IM 一月减十二月](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/futures_daily/trade_date=2026-12-15/part-8c8109283a250d99be17.parquet)为 −20.6、−32、−64.2、−55 点。IC、IM 十二月各减 13244、19275 手，远三月合计增 16391、26266 手。远月回补近月减量后仍有净增，但五日总仓均降。交割收敛和移仓都能产生这种现象，不能推为净多。人民币走弱、国债走高及前日回购分层，没有提供同步增量买盘证据。

[全 A](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/market_breadth/trade_date=2026-12-15/part-2793adad609d462d0ce0.parquet)只涨 2147/5578，上涨股占成交 50.30%。中证500为 271/499、59.61%，1000 为 539/1000、58.98%。[市值后千名与中证1000交集为零](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/chat/radar_screen.json)。用[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)、[15 日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-15/part-ce9c3aaa3606d89d9d31.parquet)代码交集控制调样，保留后两天都有成交和收益、三指数各至少 3 只的 22 个共同申万一级行业。行业内等权再跨行业等权，300、500、1000 当日分别 −0.216%、+0.291%、+0.069%。500 胜 300 达 18 个行业，胜 1000 达 16 个，改用两日复利则为 18、10 个。今天的[汽车、电子、机械设备](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/sector_rotation/trade_date=2026-12-15/part-f337a45a3eb3ce061587.parquet)领涨，剔除这三类和行业缺失值，1000 固定留样 677 家仅 302 家上涨，占成交 44.57%。换成剔除[前一天领涨组](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/sector_rotation/trade_date=2026-12-14/part-07ede54d1c194959661c.parquet)则为 425/821、56.85%，绝对强弱对选择敏感。

[14 日 ETF 份额变化乘净值](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/etf_flow/trade_date=2026-12-14/part-db31da3ca039c8f306c7.parquet)在 15 日 15:22 确认，35 只合计估增 45.83 亿元，单只 588080 贡献 37.29 亿，占绝对额 29.50%，剔除后仅 8.53 亿。去掉整组科创50则为 −17.49 亿。500、1000 各约 −14.88、−14.79 亿。[14 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/margin_financing/trade_date=2026-12-14/part-0e7ebe333d766b790bfd.parquet)中证1000账面少 79.96 亿，按 11、14 日都可比的 847 家反多 8.35 亿，进出样本差 −88.31 亿。15 日[申赎未确认](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/etf_flow/trade_date=2026-12-15/part-a805191af1dfa44549f3.parquet)、[两融未齐](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/margin_financing/trade_date=2026-12-15/part-cfb96305fd64e5b6691a.parquet)，不外推。

### 同样四笔期权收盘价，换一只时钟就改变排序

[权益仓 Wind 逐腿](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/options_surface/trade_date=2026-12-15/part-b27ffb77d0539c84b7fd.parquet)2196 份中 1983 份有 IV。[商品仓 84 份重叠样本](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_derivatives/part-003.json)（另见[首段](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_derivatives/part-001.json)、[中段](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_derivatives/part-002.json)）逐代码比收盘、量、仓、乘数均相符。看中证1000的 MO2612 与 MO2701，各取 6200 购沽，收 80/78.4、202/251 点。Wind 两腿均值为 28.76%、30.41%。[另一套 Black-76](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_derivatives/part-005.json)按平价远期 6201.19、6146.24，利率假设 1.5%，固定远期与报价逐腿反解再平均。3/365 与 31/365 年得到 35.32%、31.47%，近月高 3.85 个百分点。改成 3/252、22/252，得到 29.35%、31.04%，远月按 23 天也有 30.36%。22–23 天是休市敏感性，不能视为 Wind 的算法说明。

按自然日模型，若远月有 22 个开市日、9 个休市日，休市日方差取交易日的 w 倍。令两段每单位有效日方差相等，22＋9w＝31×(31.4683/35.3209)²，临界 w 约 0.29。跳空足以让它偏离零，固定执行价又未固定远期虚实度。没有独立的休市方差估计，不能凭倒挂卖近买远。[近月买一](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_books/part-001.json)合计 157.2、[远月卖一](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_books/part-002.json)合计 460.6，假设按这两组报价，较收盘组合还要多付 8.8 点即 880 元，盘口时间未验证。

[14 日历史](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_history/part-047.json)和[15 日模型](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_radar/part-001.json)均为 separate_prices_v3 收盘口径。MO 近月同档从 35.14% 至 35.32%，远月滚动平值从 6100 换到 6200，不能当固定腿。近月 6300 购、6100 沽 Delta 为 0.314、−0.307，均越过 0.05 容差，不报 RR25。1 月 6600 购、5800 沽为 0.224、−0.262，购减沽 −3.46 个百分点。近月样本绝对 Gamma 最大在 6200，不代表做市商净方向。近月买跨付 158.4 点，[18 日最后两小时均价](https://cfc108.com/zxjtqh/2026-12/10/article_2026121013504137110.shtml)须出 6041.6–6358.4 才有费前利润，提前小涨小跌也可能输给耗时与降波。

### 两家公司的现价需要怎样的利润

**全 A 的两条异常，指向了不同的问题。** 数据仓全量筛选，本轮核对原始行值。[六期行情及筛选](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/chat/radar_stock_candidates.json)分八片，共 5,582 家，最晚取数 17:02:41。剔除 4 家停牌后 5,578 家有效，均可按正总市值分五组，362 家缺行业。要求 12 月 9–15 日五日复利和相对 8–14 日前五日均额可算、当日成交至少 1 亿元，双可比样本从 5,216 缩至 2,440。日收益同时高于或低于申万一级和市值组中位数至少 5 个百分点，正向 130 家、负向 105 家。各取成交额最大者。

[北方华创 002371](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/chat/stock_rows/02.csv#L187)成交 79.56 亿元，为前五日均额 1.32 倍，涨 7.87%，超电子及最高市值组 7.33、7.78 个百分点。五日涨 3.63%，超额缩至 4.84、3.09 点。[拓维信息 002261](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/chat/stock_rows/02.csv#L84)成交 55.12 亿元，仅为均额 0.60 倍，跌 6.44%，落后计算机和同一市值组 5.10、6.53 点。五日跌 26.86%，落后 25.10、27.40 点。改用[申万二级](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-15/part-ce9c3aaa3606d89d9d31.parquet)，后者日差只有 4.948 点。一个对期限敏感，一个对行业分组敏感。同属最高市值组的科技股分化，单日信号不足以选股。

**北方华创，收 557.70 元。** [10 月 30 日三季报](https://disc.static.szse.cn/disc/disk03/finalpage/2026-10-30/9c7b26ce-8152-48ac-ace6-9b7d4e7ad0b9.PDF)前三季归母 53.92 亿、扣非 53.21 亿，差 0.71 亿。合并经营现金从 −25.66 亿到 55.91 亿，销售多收 103.64 亿、采购少付 7.12 亿，其余净减 29.19 亿。应付账款较年初增 62.16 亿、存货增 52.72 亿，毛利率从 41.41% 降到 39.44%。[12 月 15 日股东会公告转载](https://money.finance.sina.com.cn/corp/view/vCB_AllBulletinDetail.php?id=12760471&stockid=002371)涉及审计机构，无法验证订单增速。按市值 4059.80 亿，若以全年扣非 60 倍作压力尺，四季度须 14.45 亿，低于第三季 19.80 亿，却高于[去年末季 2.34 亿](https://static.cninfo.com.cn/finalpage/2026-04-18/1225122917.PDF#page=3)。换成 50 倍就须 27.99 亿。若折让延续，销量增加仍可能过不了门槛。

**拓维信息，收 26.01 元。** [10 月 26 日三季报](https://disc.static.szse.cn/disc/disk03/finalpage/2026-10-26/5cd733ee-e6f1-4da0-88e6-80960a9bb359.PDF)前三季归母 9935 万元，非经常净额 8813 万，其中单项应收减值转回 8011 万，扣非 1122 万。合并经营现金 2.99 亿，同比少 4.77 亿，销售多收 2.53 亿、采购多付 6.56 亿，其余净减约 0.74 亿。第三季度单季扣非 2554 万，已扭转[上半年](https://static.cninfo.com.cn/finalpage/2026-08-10/1225463999.PDF)亏损，构成反证。但[12 月 3 日异动公告](https://static.cninfo.com.cn/finalpage/2026-12-03/1225704459.PDF)称相关新业务贡献有限。按市值 328.17 亿，即便给全年扣非 100 倍，末季也要 3.17 亿，约第三季度的 12.4 倍，[上年末季](https://static.cninfo.com.cn/finalpage/2026-04-28/1225218106.PDF#page=5)亏 4621 万元。

倍数都是敏感性假设。两家公司均未入榜。前者等验收、毛利与付款后回款相互印证，后者等规模订单兑现为经常性利润。直接持股要承担单一公司的兑现风险，行业 ETF 稀释该风险也削弱表达，期指叠加大量无关行业，均不如暂不参与。

## 9. 未来24小时／7天风险与下一窗口地图

截点为美东 15 日 04:12，冬令时。中日韩已收盘。[美盘微型黄金](https://www.schwab.com/futures/futures-markets)处在电子交易时段，按美东 17 时日间停盘计，距北京时间次日 06:00 尚有 12 小时 48 分。[美股常规盘](https://www.nyse.com/trade/hours-calendars)为美东 09:30–16:00，今晚 22:30 至次日 05:00。[境内金油](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)今晚 21:00 开始连续交易，归 16 日。按[中金所休市表转载](https://news.bjd.com.cn/2025/12/17/11469627.shtml)及第 5 章合约时段，股指期货 16 日 09:30–11:30、13:00–15:00。当天收盘后的验证结果最早 17 日才能重新询价。

|北京时间|信息与可能改变的判断|
|---|---|
|15 日 21:30|[美国劳工统计局 11 月 PPI](https://www.bls.gov/schedule/2026/12_sched_list.htm)。若美元、实际利率同时升且股票新低增多，放弃单靠利率筑顶做多科技。若收益率下行而广度仍弱，维持谨慎|
|16 日收盘后 / 23:30|固定第 8 章的行业与样本复查扩散。[美国 EIA 周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)若成品同步去库，重估运力扰动对通胀的影响|
|17 日 21:15 / 22:00|[欧洲央行决议](https://www.ecb.europa.eu/press/calendars/weekly/html/index.da.html)看息差和欧元反应。[美国参院出口管制听证](https://www.banking.senate.gov/hearings/oversight-of-u-s-export-controls/)看订单与许可适用范围，不预判禁令|
|18 日 05:30 / 亚洲交易时段|[美光电话会](https://investors.micron.com/news/press-release/2026/Micron-Technology-to-Report-Fiscal-First-Quarter-Results-on-December-17-2026/default.aspx)核价格与交货。[日本银行 17–18 日会议](https://www.boj.or.jp/en/mopo/mpmsche_minu/m_ref/mref250731a.pdf)未设精确决议分钟。股指 2612 到期不把移仓算作新方向|
|美东 17 日公告窗口至 22 日|[财政部 11 月再融资声明](https://home.treasury.gov/news/press-releases/sb0678/)与[拍卖暂表](https://home.treasury.gov/system/files/221/Tentative-Auction-Schedule.pdf)指向 20 年国债 130 亿美元、5 年 TIPS 240 亿美元。先看公告规模，拟 22、23 日拍卖均越过本次七天截点，未用得标结果|

## 10. 最终行动四行

A. 继续空仓，信用利差与股票广度还不支持把长债反弹当作全面宽松。  
B. 等 16 日收盘验证，若 22 个行业等权后中证500仍胜沪深300，17 日再按第 5 章重估 IC2701 对 IF2701，优势消失即撤。  
C. 今晚先看 PPI 与美股新低，随后看高收益债利差能否回到 363 bp 附近。  
D. 回避仅凭期限倒挂卖 MO2612 买 MO2701，也不把两个中小盘组合叠加。
