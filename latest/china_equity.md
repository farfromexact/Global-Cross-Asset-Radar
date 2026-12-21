# A 股收盘 Radar｜中证1000领涨，换成中证500作对照，优势有多稳？

交易日 2026 年 12 月 21 日｜信息截点 北京时间 2026 年 12 月 21 日 16:21  
[权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/chat/radar_manifest.json) `f9d873c856be628c5735c20b3318c4ca8a1f4fa3` · [商品仓股指明细](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/index_derivatives/latest.json) `3fefbe0926a374ac6bb7c42c800b8cf8de59d375`

## 一、市场判断

**继续空仓，等下一收盘检验前期下跌的股票能否连续两天得到承接。** [中证1000涨2.10%，沪深300跌0.08%](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/index_daily/trade_date=2026-12-21/part-bf7a01518952a4e77f9e.parquet)，[全 A 有4,714/5,575只上涨](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/market_breadth/trade_date=2026-12-21/part-1713defff43b98fb776c.parquet)。未来一至五个交易日，基准判断是中小盘相对大盘仍偏强，但中证1000未必能持续跑赢中证500，方向确信度中低。最关键的区别在于，拿同一行业、上个交易日同样下跌的股票作比较，1000成分股的上涨成交占比对500已无稳定优势。

现货显示反弹很广，中证1000期指从[前一交易日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)到[今日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_daily/trade_date=2026-12-21/part-1ce7968d62562ffeaf3d.parquet)合计减仓。[21日ETF净申赎](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/etf_flow/trade_date=2026-12-21/part-f6bb041979eeddb06df0.parquet)与[两融](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/margin_financing/trade_date=2026-12-21/part-9156fde36f82b9d303c7.parquet)待披露，最新可核的[ETF](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/etf_flow/trade_date=2026-12-18/part-f80d9d46fecfc15e50a3.parquet)和[两融](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/margin_financing/trade_date=2026-12-18/part-8e18e36c964e09f15625.parquet)资金数据仍属12月18日。谁在21日加仓、是否发生集中回补，都没有当天的独立确认。

## 二、市场内部发生了什么

[Wind收盘与区间收益](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/index_daily/trade_date=2026-12-21/part-bf7a01518952a4e77f9e.parquet)于15:35:23前取得，七个指数均有价格，换手率均缺。[广度](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/market_breadth/trade_date=2026-12-21/part-1713defff43b98fb776c.parquet)统计至15:36:01。表中收益及占比单位为%，收盘为点，后两列按当日有效成分计算，金额占比为上涨股成交额除以全部有效成交额。

| 指数 | 收盘 | 当日 | 3日 | 5日 | 20日 | 上涨／有效 | 上涨成交占比 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 上证50 | 2,766.18 | −0.59 | −0.41 | −1.06 | +0.15 | 20/50 | 30.78 |
| 沪深300 | 3,987.46 | −0.08 | −0.19 | −0.27 | +0.74 | 158/300 | 47.70 |
| 中证500 | 6,571.80 | +1.45 | +0.15 | +0.76 | +7.22 | 366/499 | 73.87 |
| 中证1000 | 6,259.00 | +2.10 | +1.07 | +1.38 | +7.69 | 817/1,000 | 82.52 |
| 科创50 | 1,329.98 | −1.04 | −1.03 | −0.24 | +8.31 | 26/50 | 28.01 |

全 A 另有777只跌、84只平，收益中位数+1.76%。上涨家数占比从[18日的29.24%](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/market_breadth/trade_date=2026-12-18/part-90eabf6e21ea12990f29.parquet)升至84.56%，上涨股贡献72.96%成交额，总成交却只增0.89%至13,684.57亿元。站上20日均线的占74.89%（5,551只有效），站上60日线的仅27.94%（5,487只有效）。短线修复的范围远超中期。

**换起点看，最强的一天刚好在窗口末尾。** [14日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)至[18日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)收盘，1000跌0.706%、300跌0.189%，前者落后0.517个百分点。加上21日才形成[五日领先1.651个百分点](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/analysis/style_relative_performance/trade_date=2026-12-21/part-2f02ffa9ef6e9579d8d5.parquet)。20日优势6.95个百分点，60日却落后7.05个百分点。较长周期仍容许把这轮上涨解释成前期深跌后的修复。

**换成分看，1000的领先保得住，300能否称为多数成交随涨却变了。** 用[11日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)与[14日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)，后者与[21日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-21/part-db90a31686828cc9e298.parquet)一致。固定21日价格、交易状态、有效日收益和正成交额。下表每格依次列上涨家数／有效家数、上涨额／有效额（亿元）及其占比，按未取整原值计算。

| 成分组 | 旧名单 | 共同留样 | 新名单 |
|---|---|---|---|
| 沪深300，留270、进出各30 | 168/300，1,617/3,160，51.18% | 146/270，1,510/3,025，49.94% | 158/300，1,623/3,402，47.70% |
| 中证500，留450、进出各50 | 361/499，1,648/2,435，67.68% | 331/449，1,468/1,951，75.23% | 366/499，1,663/2,251，73.87% |
| 中证1000，留900、进出各100 | 815/1,000，2,392/2,931，81.60% | 731/900，2,124/2,567，82.75% | 817/1,000，2,372/2,875，82.52% |

上涨家数占比和上涨成交占比都保持1000、500、300的顺序。300新入组上涨成交占29.74%，被剔除组占79.00%，名单替换使全组成交占比下移3.48个百分点。按[总市值分组与代码交集](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/chat/radar_screen.json)，市值前300与沪深300重合260只，市值末1,000与中证1000重合 **0只**。最小市值组920/997只上涨，但仅占全 A 成交的2.36%，买入1000指数无法复制这一组。

[申万一级31个行业](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/sector_rotation/trade_date=2026-12-21/part-c3ab49e9f3af50626304.parquet)中，23个上涨，五日仍涨的14个。计算机涨4.78%（327/335只涨），传媒涨3.73%，煤炭跌1.10%，银行跌0.80%。[18日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/sector_rotation/trade_date=2026-12-18/part-0acd43a16efa5fa31fa9.parquet)计算机、传媒分别跌1.14%、1.10%，银行和煤炭上涨。两日强弱互换。21日15:36:18取得的156个行业中，缺收益的是二级林业Ⅱ，未混入一级样本，换手率全缺。

[数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/chat/radar_stock_candidates.json)。[当日逐股行情](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-21/part-db90a31686828cc9e298.parquet)最晚取得时间15:36:15，8份明细合计5,583个不重复代码，剔除8只停牌后与广度相符。市值组可比5,575只，缺行业361只，双组可比5,214只。取15、16、17、18、21日复合收益及相对14至18日平均成交额倍数均有效、当日成交不低于1亿元的2,521只。单日相对同行和同市值五分位中位数同时高出至少5个百分点的179只，同时落后至少5点的27只。两端按成交额各取第一只。

- [000066 中国长城，10月29日三季报](https://static.cninfo.com.cn/finalpage/2026-10-29/1225634303.PDF#page=1)（[逐股第43行](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/chat/stock_rows/01.csv#L43)）收13.77元，涨9.98%，超计算机和最高市值五分位5.11、9.13个百分点，成交是此前五日均值的1.65倍。但五日仍跌1.99%，落后行业5.37个百分点，且不在上述三只宽基的成分内。
- [688347 华虹宏力，南方基金12月2日公告](https://www.sse.com.cn/disclosure/fund/announcement/c/new/2026-12-02/512160_20261202_KYIR.pdf#page=1)（[逐股第20行](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/chat/stock_rows/08.csv#L20)）收180.92元，跌4.93%，落后电子及同市值组6.47、5.78个百分点，五日跌5.77%，成交仅为此前均值的0.92倍。它在300成分内。两例说明个别大额交易的方向与指数可以错开，均不足以单独支持个股新仓。

## 三、最值得分辨的两种解释

**首选解释是前期跌股集中修复。最强的反证是剔除科技行业后，小盘相对大盘仍普遍占优。** 用[18日逐股行业及成分](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)固定样本，匹配[21日有效行情](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-21/part-db90a31686828cc9e298.parquet)。1000上周五下跌的726只中，648只周一反弹，涨幅中位数2.05%，439只连乘两日收益后已转正。前日上涨238只中143只续涨，中位数仅0.39%，另有36只前日收平，其中26只转涨。前日跌股贡献1000成分股当天上涨成交的79.84%。但把观察窗扩为[15日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-15/part-3d6f669c840ced57e432.parquet)、[16日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-16/part-68dd7873cff080cf2df3.parquet)、[17日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-17/part-3ff0da1d27a2beb9998b.parquet)和18日四天，累计下跌683只中仅249只到21日五日收益转正。多日收益按日涨跌连乘，取百分数小数点后八位再判正负。

剔除电子、计算机、传媒、通信，每个行业要求1000、300各至少5只，两边分别余623和198只。15个共同行业里，1000的日收益中位数全部更高。先算各行业上涨率再等权，差距仍有24.00个百分点。这支持中小盘强于大盘，单一科技行业反弹解释不了。行业比较一律剔除缺分类股票，500中有1只，1000和300没有。

**把对手换成500，结论收窄。** 仅比较18日下跌、两日可交易且有行业的成分。仍按每组至少5只降低个别股票的影响，在15个共同行业中，1000有611只、500有291只。行业等权上涨率为88.39%和87.98%，行业等权上涨成交占比为85.51%和86.30%。放宽到各4只后扩为18个行业（627和303只），金额占比变为86.91%和82.68%。从落后0.79到领先4.24个百分点，说明靠跌股反弹挑指数并不稳。两种门槛均为本次敏感性检验。

为什么行业等权会得到不同结论？在5只门槛的15个行业中，1000落后500最多的是房地产和钢铁，分别差44.01和37.12个百分点。二者合计仅占这批股票成交的1.33%，行业等权却给了它们13.33%的权重。仍用原来的611只和291只，改按两组在各行业的成交额之和分配共同权重，1000反而领先5.74个百分点。按各行业两组中较少的家数加权，也领先3.28个百分点。等权适合检验上涨能否扩散到不活跃行业，不能拿它替代指数回报。

**如果强股也在持续走强呢？** 同样按行业等权，把18日涨跌平全部纳入。在每边至少5只的25个行业，1000和500分别有948和478只，上涨成交占比72.99%对63.14%，差9.85个百分点。改成至少4只，27个行业（958和491只）差10.73个百分点。只取18日上涨的股票，按5只门槛覆盖8个行业（137和96只），仍为54.76%对42.86%。所以1000今天的优势有强股延续支持。跌股对照降低的是对明天的把握，不能据此把500排到1000前面。仍先跟踪1000，因为它在整体样本中更强。是否追涨，取决于贡献近八成上涨成交的跌股能否延续，以及基差变动会吃掉多少回报。

**资金证据晚一日。** [21日ETF](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/etf_flow/trade_date=2026-12-21/part-f6bb041979eeddb06df0.parquet)截至15:37:17，35只份额与净值均同18日，来源确认0只，不能据此记零申赎。[18日确认数据](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/etf_flow/trade_date=2026-12-18/part-f80d9d46fecfc15e50a3.parquet)于21日15:34:34补齐。用相对[17日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/etf_flow/trade_date=2026-12-17/part-21839b79c0d6e5a8f786.parquet)的份额差（份）乘18日单位净值（元/份）复算，35只均与估计净申赎字段一致。折算比例字段空，事件标记无异常，份额乘净值不总等于表内资产总额，只采用变化估计，不反推资产规模。下表正号为净申购，金额单位亿元。集中度分母为组内逐只估算额绝对值之和。

| 跟踪组（各5只） | 净额 | 最大绝对贡献产品及净额 | 集中度 | 剔除后 |
|---|---:|---|---:|---:|
| 上证50 | +6.09 | 510050　+6.17 | 98.73% | −0.08 |
| 沪深300 | +106.27 | 510300　+112.66 | 94.64% | −6.38 |
| 中证A500 | −15.60 | 159352　−6.53 | 41.83% | −9.08 |
| 科创50 | +13.93 | 588080　+15.50 | 90.82% | −1.57 |
| 中证500 | +13.86 | 512500　+27.73 | 65.59% | −13.87 |
| 中证1000 | −16.40 | 512100　−11.05 | 65.32% | −5.35 |
| 创业板指 | +21.40 | 159915　+13.78 | 64.37% | +7.62 |
| 全部35只 | +129.56 | 510300　+112.66 | 47.22% | +16.90 |

300和500的净申购均依赖单只产品，1000剔除最大赎回后仍为负。[21日融资](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/margin_financing/trade_date=2026-12-21/part-9156fde36f82b9d303c7.parquet)沪深京逐股余额分别覆盖0/1,681、0/1,859、0/357，独立EDB行也未披露。[18日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/margin_financing/trade_date=2026-12-18/part-8e18e36c964e09f15625.parquet)数据至21日15:34:49取得，3,897只有融资余额，合计20,615.62亿元。与[17日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/margin_financing/trade_date=2026-12-17/part-f8c091039a2843dbfdb5.parquet)相同的3,896只减61.28亿元，汇总融资买入减偿还为−61.22亿元（买入3,897只、偿还3,896只）。全市场两融余额另读EDB M0075992，22,260.35亿元，日减68.53亿元。不同范围不可相加。

**期指更像存量仓位收缩。** [21日日盘](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_daily/trade_date=2026-12-21/part-1ce7968d62562ffeaf3d.parquet)收盘、结算、成交、持仓16/16齐全，最晚15:36:28取得，与[商品仓15:42:31同源日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/index_derivatives/latest.json)逐合约四项相符，只算一次。新挂2702无昨收。[18日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)2612到期持仓已为零，分别比较三个月的同代码变动及含新月的合计。基差取[期货收盘减现货](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_basis_spread/trade_date=2026-12-21/part-d7390b9e8fe6860f0736.parquet)，跨期取2703减2701，单位点。持仓单位手。

| 品种 | 2701收／结 | 2701基差 | 03−01（[18日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_basis_spread/trade_date=2026-12-18/part-6c67a65a29957c9e32b0.parquet)→21日） | 01、03、06持仓变化 | 02新挂持仓 | 四个合约总持仓／日变 |
|---|---:|---:|---:|---|---:|---:|
| IF | 3,969.6／3,972.0 | −17.86 | −52.6→−48.8 | +390、+336、+43 | 2,753 | 277,084／+3,522 |
| IH | 2,757.4／2,760.4 | −8.78 | −40.2→−35.8 | +11、−1,896、+172 | 770 | 87,512／−943 |
| IC | 6,539.8／6,537.4 | −32.00 | −107.8→−94.8 | +490、−2,655、−2,817 | 2,760 | 276,650／−2,222 |
| IM | 6,225.8／6,223.8 | −33.20 | −110.6→−96.0 | −1,851、−6,990、−3,940 | 5,054 | 493,906／−7,727 |

IM原三个月减12,781手，新月持仓仅相当于这部分减量的39.5%。即使把新月全部当作移仓，仍解释不了总量下降。[会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/cffex_member_positions/trade_date=2026-12-18/part-36ccc58b9391d7d9ef4c.parquet)最近有效日是18日，18:05:29前取得，IM2701多、空榜各前20名分别持94,908和102,430手，按当榜席位各增19,319和18,690手。[21日无有效观测](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/manifest.json)。价格上涨伴减仓和贴水收窄与空头回补相容，不能确定是哪一方主动平仓。

**中证1000一月期权（MO）近25Δ认沽IV高于认购。** [21日15:37:38前的Wind逐腿记录](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/options_surface/trade_date=2026-12-21/part-5fb922fb25db16ca2841.parquet)按最接近现货的有效配对行权价取认购认沽IV均值，原始小数乘100。[2027年1月15日到期](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/analysis/option_expiries/trade_date=2026-12-21/part-06f76d36d34a37efed09.parquet)的HO、IO、MO平值分别为2,750档11.53%、4,000档15.20%、6,300档25.665%，有效IV为29/32、44/46、54/54。MO二月、三月分别26.33%、25.725%。[18日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/options_surface/trade_date=2026-12-18/part-3d7d84f580851501962b.parquet)滚动平值在6,100档，IV为29.10%，固定6,300档则从27.54%降至25.665%。

MO一月6,500购和5,900沽的实际Delta为+0.2856、−0.2273，认购减认沽IV为25.74%−28.29%=−2.55个百分点。容差从0.04收紧到0.03，认购端便不合格。IO一月4,100购及3,850沽的Delta为+0.2382、−0.2311，IV差+0.19个百分点。HO缺合格认购翼。MO在6,200档合计持仓14,442手居首，无法判断持有方方向。[商品仓模型](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/index_derivatives/radar_latest.json)取14腿，以收盘价另算6,300档26.78%，两翼换成6,600购及6,000沽，不能拼入Wind序列。[补充盘口](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/index_derivatives/books/latest.json)时间未验证，不用作成交价。

## 四、下一次怎么验证

**12月22日收盘，检验18日跌股的成交是否仍向上涨股集中。** 固定上述行业和代码，保留22日有交易、成交额为正且收益有效的股票，重算每个行业的上涨成交占比，再按行业等权。若原行业有一边有效家数低于相应门槛，该比较暂不判定，不临时更换行业。

- **先分辨1000和500。** 按原15和18个行业各算一次。若1000两次均落后，先取消其优先观察资格，即使两者均未过半也一样。若1000两次都超过50%且高于500，才上调它相对500的延续判断。平局、分歧、未达多数的其他情形均维持观察。50%取成交多数之意，是本次设定的条件。
- **另验中小盘相对大盘。** 仍取18日跌股，要求1000、500、300三组同时达到行业家数门槛。各至少5只覆盖9个行业（460、230、116只），21日占比分别89.63%、82.02%、74.16%。各至少4只覆盖11个行业（472、239、126只），对应90.03%、80.48%、68.88%。若22日300在两套比较中都超过另外两组，撤回中小盘相对偏强判断。两套都低于另外两组则保留，其他结果降为方向未明。此项只检验大盘相对表现，不改写1000与500的排序。

以上条件均只调整观察次序，维持空仓。

**即使现货判断正确，贴水也能吞掉上涨。** 按21日收盘作压力测试，若未来五个交易日内IM2701基差回到[14日的−65.74点](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_basis_spread/trade_date=2026-12-14/part-477e9274c59dc36b9afa.parquet)，现货需涨32.54点即0.520%才能抵消基差变化。现货仅涨0.5%时，期货理论变化为31.295−32.5389≈−1.244点，尚未扣成本。IC2701由−32.00回到−78.90点，所需现货涨幅更高，达0.714%，现货同涨0.5%时理论变化−14.04点。基差若不变则两者都能保留现货上涨的点数。五日内没有必须收敛的约束，现有证据不足以为任一合约设定有优势的目标价，故仅观察，不设入场单。

按[上交所2025年12月22日公布的日历](https://big5.sse.com.cn/site/cht/www.sse.com.cn/disclosure/announcement/general/c/c_20251222_10802507.shtml)、[中金所2025年12月17日休市通知转载](https://news.bjd.com.cn/2025/12/17/11469627.shtml)及[中金所2022年7月18日IM交易细则（期货公司转载）](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/l6qSBL4l8kHvTpes.pdf#page=1)，今晚没有股指期货夜盘，12月22日北京时间09:25开始集合竞价，09:30恢复连续交易。上述信号须待22日15:00收盘且逐股文件齐备后才可计算。即便通过，也只能从23日下一交易时段重新检查价格与基差，不能把确认日收盘当成可成交价。

