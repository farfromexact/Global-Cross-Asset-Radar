# A 股收盘 Radar｜中证1000涨了2.1%，哪些股票真正收复了周五的失地？

交易日 2026-12-21　｜　信息截点 2026-12-22 08:31 北京时间　｜　规则 v26  
[权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/chat/radar_manifest.json) `f9d873c856be628c5735c20b3318c4ca8a1f4fa3`　｜　[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/index_derivatives/latest.json) `50f5091e38cb64273c2e27d0ddb18f989275ff5c`，只交叉核对21日日盘股指衍生品。

## 一、市场判断

**继续空仓。等周二收盘，看领涨三行业以外的中证1000股票能否同时按家数、按成交额过半收复周五开盘价。** 周一[中证1000收6259.00点，涨2.10%](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/index_daily/trade_date=2026-12-21/part-bf7a01518952a4e77f9e.parquet)，[817只成分股上涨](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/market_breadth/trade_date=2026-12-21/part-1713defff43b98fb776c.parquet)。把起点移到[周五高开时的6261.47点](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)，指数尚差2.47点。剔除[计算机、传媒、国防军工](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/sector_rotation/trade_date=2026-12-21/part-c3ab49e9f3af50626304.parquet)，从[周五开盘](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)到[周一收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-21/part-db90a31686828cc9e298.parquet)逐股核算，871只里只有398只收复，合计占这组周一成交额的43.50%。

未来一至五个交易日，我倾向于普涨后分化，对中证1000相对沪深300仍占优有中等把握，对它继续跑赢中证500把握较低。小盘股反弹有广度，但多数股票能否越过前一日高开后的卖压，仍取决于起算价格。[ETF申赎](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/etf_flow/trade_date=2026-12-21/part-f6bb041979eeddb06df0.parquet)、[融资](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/margin_financing/trade_date=2026-12-21/part-9156fde36f82b9d303c7.parquet)在本版都只确认到18日。[期指](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_daily/trade_date=2026-12-21/part-1ce7968d62562ffeaf3d.parquet)显示中证1000期货总持仓下降，尚不足以确认空头回补主导了这轮上涨。

## 二、市场内部发生了什么

[Wind指数日线](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/index_daily/trade_date=2026-12-21/part-bf7a01518952a4e77f9e.parquet)取至21日15:35:23，7条收盘和涨幅齐全，换手率均空。[广度](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/market_breadth/trade_date=2026-12-21/part-1713defff43b98fb776c.parquet)取至15:36:01，[个股行情](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-21/part-db90a31686828cc9e298.parquet)最晚15:36:15。指数按21日收盘对18日收盘，个股涨幅采用当日可比前收。上涨股成交占比以各行有效股票的成交额为分母，与指数权重分开。

| 样本 | 收盘点位及日涨跌 | 上涨／有效 | 个股收益中位数 | 上涨股成交占比 | 站上20日／60日均线的比例（各自分母） |
|---|---|---:|---:|---:|---:|
| 全A | — | 4714/5575 | +1.76% | 72.96% | 74.89%（5551）／27.94%（5487） |
| 沪深300 | 3987.46，−0.08% | 158/300 | +0.14% | 47.70% | 49.67%（300）／40.94%（298） |
| 中证500 | 6571.80，+1.45% | 366/499 | +1.05% | 73.87% | 75.95%（499）／41.85%（497） |
| 中证1000 | 6259.00，+2.10% | 817/1000 | +1.68% | 82.52% | 78.98%（999）／34.21%（994） |

全A下跌777只、平盘84只，成交13684.57亿元，较[18日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/market_breadth/trade_date=2026-12-18/part-90eabf6e21ea12990f29.parquet)只多0.89%。上证综指涨0.12%，上证50跌0.59%，创业板指涨1.15%，科创50跌1.04%。中证1000当日、5日、20日累计涨幅分别[超沪深300 2.18、1.65、6.95个百分点](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/analysis/style_relative_performance/trade_date=2026-12-21/part-2f02ffa9ef6e9579d8d5.parquet)。但从[14日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)算到18日，前四天中证1000跌0.71%，沪深300跌0.19%。五日优势是最后一天翻回来的。拉长到60日均线，中证1000的站上比例还落后于中证500和沪深300。

**换名单，领先者没变，大盘是否获多数成交支持却翻了。** 按[同版股票分组](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/chat/radar_screen.json)，市值最小1000只中920/997上涨，与中证1000成分零重合。市值最大的300只与沪深300重合260只。按代码比较[11日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)，与[证券时报11月27日转述的调样数](https://www.stcn.com/article/detail/4357671.html)相符。固定21日行情和有效交易过滤，下列每格依次为上涨家数／有效家数、上涨股成交额／总额（亿元）及其占比。

| 指数（剔除／新入） | 旧名单 | 共同留样 | 新名单 |
|---|---|---|---|
| 沪深300（30／30） | 168/300，1617.02/3159.66，51.18% | 146/270，1510.44/3024.75，49.94% | 158/300，1622.61/3401.88，47.70% |
| 中证500（50／50） | 361/499，1648.33/2435.30，67.68% | 331/449，1467.66/1950.96，75.23% | 366/499，1663.22/2251.45，73.87% |
| 中证1000（100／100） | 815/1000，2391.94/2931.17，81.60% | 731/900，2124.11/2566.88，82.75% | 817/1000，2372.09/2874.73，82.52% |

沪深300换出的30只里22只涨，换入的30只里12只涨。后者成交377.12亿元，约为前者134.91亿元的2.8倍，拉低了上涨股成交占比。调样足以改变对大盘内部的评价，不能解释中证1000的领先。

**科技股内部也有两种行情。** [申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/sector_rotation/trade_date=2026-12-21/part-c3ab49e9f3af50626304.parquet)31个行业中23个上涨，五日仅14个上涨。21日计算机涨4.78%、传媒涨3.73%、国防军工涨3.07%，煤炭跌1.10%、银行跌0.80%。两级合计155/156有涨跌幅数据，换手率未补，以上只比一级。在沪深300和中证1000中都至少有5只股票的18个一级行业内，中证1000当日个股收益中位数每个行业都更高，行业构成不足以解释全天的强弱。

[数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/chat/radar_stock_candidates.json)。8份CSV合计5583个不同代码，剔除停牌8只，余5575只有效且市值齐全，缺行业361只。按[14日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)、[15日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-15/part-3d6f669c840ced57e432.parquet)、[16日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-16/part-68dd7873cff080cf2df3.parquet)、[17日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-17/part-3ff0da1d27a2beb9998b.parquet)、[18日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)、[21日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-21/part-db90a31686828cc9e298.parquet)逐股重算，15日起五日收益可比5573只，21日成交额对前五日均额可比5571只。兼有两段历史、行业与市值组，且当日成交至少1亿元的2521只中，当日同时高出或低于申万一级、总市值五等分组中位数至少5个百分点的各有179、27只。两端各看成交额最大者。

- [中国长城000066，表01第43行](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/chat/stock_rows/01.csv)收13.77元，成交44.97亿元，为前五日均额1.65倍。涨9.98%，比计算机335只及最高市值组1115只的中位数分别高5.11、9.13个百分点。五日仍跌1.99%，落后行业5.37个百分点，放量补涨的解释更强。
- [华虹宏力688347，表08第20行](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/chat/stock_rows/08.csv)收180.92元，成交41.42亿元，为前五日均额0.92倍。跌4.93%，低于电子495只及同一市值组中位数6.47、5.78个百分点，五日仍落后7.36、5.68个百分点。两只均不在中证1000，不能拿它们为小盘指数背书。

## 三、最值得分辨的两种解释

**持续向中小盘扩散，是最值得认真对待的反证。** 周五中证1000跳高0.94%后收跌1.18%。若只是一轮跌后修复，周五逆势上涨的股票未必能再跟涨。实际上，周五下跌的726只中周一有648只反弹，周五上涨的238只中也有143只再涨。即使拿掉周一涨幅最大的三个行业，其余871只仍有693只上涨，占成交额79.09%。以[周五逐股成交均价](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)为基准，[周一收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-21/part-db90a31686828cc9e298.parquet)有565只站上，成交占比59.61%。对接近周五平均成交价买入的人，这轮反弹已相当扎实。

**我仍偏向周五冲高回落后的修复。** 选周五开盘，能把高开后遭遇的卖压也纳入比较。[周一午收6279.07点](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/analysis/index_intraday_5m/trade_date=2026-12-21/part-e0c7bc08eafd1fd287ce.parquet)一度站上[周五高点6276.24](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)，收盘又退回周五开盘以下。逐股用周五收盘除以开盘或成交均价，再乘周一收盘与当日前收之比。价格以元计，保留八位小数消除浮点误差，严格大于1才算收复。下表固定周一名单、行业和成交额权重，依次列收复家数／有效家数及收复股票所占成交额比例。

| 起点到周一收盘 | 中证1000 | 中证500 | 沪深300 |
|---|---|---|---|
| 周五收盘 | 817/1000，82.52% | 366/499，73.87% | 158/300，47.70% |
| 周五成交均价 | 687/1000，66.69% | 322/499，62.73% | 146/300，39.78% |
| 周五开盘 | 508/1000，51.76% | 262/499，52.22% | 130/300，34.80% |
| 周五开盘，剔除周一领涨三行业及行业缺失 | 398/871，43.50% | 207/437，44.60% | 110/273，31.02% |

中证1000对沪深300的优势保留。相对中证500，按周五开盘计算，家数和成交额两项比例都落后，分别差1.71和0.46个百分点。这点差距尚不足以优先选500。

**换掉剔除规则，多数股票就已收复。** 同从周五开盘算，若事先按[18日申万一级涨幅前三](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/sector_rotation/trade_date=2026-12-18/part-0acd43a16efa5fa31fa9.parquet)剔除交通运输、社会服务、石油石化，中证1000余下957只中479只（50.05%）收复，占该组周一成交额的51.44%。若按[21日成交额前三](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/sector_rotation/trade_date=2026-12-21/part-c3ab49e9f3af50626304.parquet)剔除电子、计算机、机械设备，则为394/731只（53.90%）和54.94%。因此不能说市场普遍没有修复。事后剔除周一涨幅前三，刻意检验的是反弹最薄弱之处，即领涨行业以外还有多少承接。

只剔计算机，中证1000已降至459/941、47.01%。剔周一领涨三行业后，只取调样前后共同留样是368/779、45.12%。单独从871只中剔除两只21日前收与18日收盘相差逾半分的股票，结果为396/869、43.45%。换成18日成交额作固定权重，原871只的收复成交占比降至35.08%。这说明周一交易更集中在已经修复的股票，不能由此推断是哪类资金买入。

### 资金披露能解释到哪一步

[21日15:37的35只ETF](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/etf_flow/trade_date=2026-12-21/part-f6bb041979eeddb06df0.parquet)份额和净值均与18日相同，确认0只，申赎未知。按[17日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/etf_flow/trade_date=2026-12-17/part-21839b79c0d6e5a8f786.parquet)至[18日份额变化](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/etf_flow/trade_date=2026-12-18/part-f80d9d46fecfc15e50a3.parquet)（份）乘18日净值（元/份），35只输入于21日15:34补齐，事件标记均空、折算比缺值，以下为样本估算。每组5只，单位亿元。最大一只按绝对额排序，占比的分母为组内各只绝对额之和。

| 18日跟踪组 | 净申赎 | 最大一只及贡献 | 绝对额占比 | 剔除后 |
|---|---:|---|---:|---:|
| 中证1000 | −16.40 | 512100 −11.05 | 65.32% | −5.35 |
| 中证500 | +13.86 | 512500 +27.73 | 65.59% | −13.87 |
| 沪深300 | +106.27 | 510300 +112.66 | 94.64% | −6.38 |
| 上证50 | +6.09 | 510050 +6.17 | 98.73% | −0.08 |
| 中证A500 | −15.60 | 159352 −6.53 | 41.83% | −9.08 |
| 科创50 | +13.93 | 588080 +15.50 | 90.82% | −1.57 |
| 创业板指 | +21.40 | 159915 +13.78 | 64.37% | +7.62 |

沪深300样本净申购依赖单只产品，中证1000赎回更分散。[18日融资](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/margin_financing/trade_date=2026-12-18/part-8e18e36c964e09f15625.parquet)的3897只股票余额20615.62亿元，与[17日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/margin_financing/trade_date=2026-12-17/part-f8c091039a2843dbfdb5.parquet)共同的3896只减少61.28亿元。买入3897只、偿还3896只，两列各自汇总相减为−61.22亿元。两处3896只对应的名单不同。北交所有融资余额数据的股票由[17日的356只](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-17/part-3ff0da1d27a2beb9998b.parquet)增至[18日的357只](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)，新增920097.BJ余额608.86万元，另有920022.BJ缺偿还额，不能按零处理。独立的EDB M0075992市场两融余额22260.35亿元，含融券，不能由股票样本外推。[21日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/margin_financing/trade_date=2026-12-21/part-9156fde36f82b9d303c7.parquet)沪深京分别有0/1681、0/1859、0/357只余额确认，独立EDB行也未到。两项滞后数据均不能证明周一有新增买盘。

### 把早盘减仓和午后增仓分开

[18日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)到[21日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_daily/trade_date=2026-12-21/part-1ce7968d62562ffeaf3d.parquet)，期货收盘减对应现货收盘为基差，单位点。[原有合约](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_basis_spread/trade_date=2026-12-18/part-6c67a65a29957c9e32b0.parquet)按同代码比较，[新挂牌2702](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_basis_spread/trade_date=2026-12-21/part-d7390b9e8fe6860f0736.parquet)按期末持仓并入，退出的2612日终为零。21日虽有4个新月缺前收，但16份合约的收盘、结算、成交量、持仓均齐，与[商品仓21日日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/index_derivatives/latest.json)逐项一致，后者字段更新至22日08:23，两仓同源。表中均为手，最后一列为点。

| 品种 | 2701变动 | 2703变动 | 2706变动 | 2702新入 | 四个合约合计及变动 | 2703收盘／结算／基差 |
|---|---:|---:|---:|---:|---|---|
| IM 中证1000 | −1851 | −6990 | −3940 | 5054 | 493906，−7727 | 6129.8／6129.2／−129.20 |
| IC 中证500 | +490 | −2655 | −2817 | 2760 | 276650，−2222 | 6445.0／6442.2／−126.80 |
| IF 沪深300 | +390 | +336 | +43 | 2753 | 277084，+3522 | 3920.8／3921.4／−66.66 |
| IH 上证50 | +11 | −1896 | +172 | 770 | 87512，−943 | 2721.6／2724.2／−44.58 |

IM原三个月份共减12781手，新月即便全由移仓而来，也只能解释39.5%。[18日15:00五分钟线](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_intraday_5m/trade_date=2026-12-18/part-46e02a724ee17450ea1f.parquet)仍含IM2612的38134手，和日终交割后口径混用会夸大周一减仓。

按[现货](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/analysis/index_intraday_5m/trade_date=2026-12-21/part-e0c7bc08eafd1fd287ce.parquet)和[期指](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_intraday_5m/trade_date=2026-12-21/part-ef400e44c83af0b37c19.parquet)各48个五分钟时点对齐。到11:30，中证1000涨2.43%至6279.07，IM四个月持仓比上周五日终少27494手，IM2703贴水从149.76缩到109.07点，符合回补，但也可能是对冲撤出。午后现货跌0.32%，持仓增加19767手，贴水反而扩大20.13点。仅到14:55，扩大幅度为9.20点，最后五分钟贡献过半。对比交割前的[14日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_intraday_5m/trade_date=2026-12-14/part-6e7ed1026c5214829744.parquet)、[15日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_intraday_5m/trade_date=2026-12-15/part-a6661dc6a2b86572bb77.parquet)、[16日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_intraday_5m/trade_date=2026-12-16/part-d216c774873009bc255d.parquet)、[17日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_intraday_5m/trade_date=2026-12-17/part-08eabc567b7403483b7d.parquet)，同窗口总持仓每天都增加，范围19746至40807手。四天都处于移仓期，只能说明午后增仓本身很常见。

[仓内21日会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/manifest.json)没有通过核验的行。[18日IM2703多、空各前20名](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/cffex_member_positions/trade_date=2026-12-18/part-36ccc58b9391d7d9ef4c.parquet)分别持190042、210896手，只有17家同时上榜。新浪财经21日同合约的两个席位转录表显示，[国泰君安](https://vip.stock.finance.sina.com.cn/q/view/vCffex_Positions_ccjg.php?id=0001)多、空各减2191、3344手，[中信期货](https://vip.stock.finance.sina.com.cn/q/view/vCffex_Positions_ccjg.php?id=0018)各减1195、317手。与18日基数相接，前者净空减少1153手，后者反增878手。公开页未标具体发布时间，未取得交易所当日全榜原件，仅作分歧线索，不能据此判断客户方向。

**期权的下行保护仍较贵。** 选定2027年1月15日到期的合约，[18日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/options_surface/trade_date=2026-12-18/part-3d7d84f580851501962b.parquet)与[21日Wind原始合约](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/options_surface/trade_date=2026-12-21/part-5fb922fb25db16ca2841.parquet)按代码固定MO2701的6300认购、认沽，年化IV均值从27.54%降到25.665%。[18日滚动平值](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/analysis/option_expiries/trade_date=2026-12-18/part-57ff0ce18e876b4a1a1e.parquet)取6100，若直接和[21日](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/analysis/option_expiries/trade_date=2026-12-21/part-06f76d36d34a37efed09.parquet)的6300比较会把降幅放大到3.435个百分点。21日15:37取得的54份MO2701均有IV，以离现货最近的有效配对行权价为平值。6500购和5900沽的Delta为+0.2856、−0.2273，在距±0.25各0.05以内，购减沽为25.74%−28.29%=−2.55个百分点。[商品仓收盘价模型](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/index_derivatives/latest.json)以平价关系推算远期，取6600购与6000沽，不与Wind序列拼接。保护偏贵可以与反弹同时出现。

## 四、下一次怎么验证

**12月22日收盘后只做一次固定样本检验。** 保留上述871只，延续同口径收益，按21日成交额固定权重。严格高于18日开盘价的股票至少436只，且它们的21日成交额合计超过2274.73亿元的一半，才把判断上调至“领涨行业以外也在持续修复”。半数是本次检验多数参与的门槛，未经历史胜率校准。当前398只严格收复，另有32只恰好持平。两项还差净增38只、对应成交额净增约147.88亿元。这里重新归类的是既有成交额，不涉及新增资金估计。

两个条件可能分开。假定871只各从周一收盘再涨0.10%，家数达到439只，金额占比只有45.05%。将每只股票回到周五开盘所需的涨幅从低到高排列，依次累计权重。若所有股票按相同比例上涨，刚好越过半数权重的临界涨幅约为0.49%。按18日成交额加权，临界值升至约0.97%。实际检验逐股计算，不把0.49%当作指数买点。只过一项则维持分化判断，两项都未过则继续按反弹处理。若遇停牌或缺价，把这部分股票分别全计为收复、全计为未收复，结论不一致就暂缓改判。

**指数修复不保证期货价格上涨。** 以[21日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_basis_spread/trade_date=2026-12-21/part-d7390b9e8fe6860f0736.parquet)为参照，若未来一至五个交易日内贴水回到[18日收盘水平](https://github.com/farfromexact/China-Equity-Engine/blob/f9d873c856be628c5735c20b3318c4ca8a1f4fa3/data/futures_basis_spread/trade_date=2026-12-18/part-6c67a65a29957c9e32b0.parquet)，要使IM2703价格仍为6129.8点，现货须到6129.8＋149.76＝6279.56点，略高于周一午收。近月IM2701贴水从33.20回到39.16点时，现货也须到6225.8＋39.16＝6264.96点。若只回到周五开盘的6261.47点，两个月份较参考价分别低18.09和3.49点，未计费用。这是基差敏感性检验，暂不提出新仓。

按上交所[2026年休市安排（2025年12月22日发布）](https://www.sse.com.cn/disclosure/dealinstruc/closed/c/c_20251222_10802510.shtml)、[交易规则（2026年4月24日发布）](https://www.sse.com.cn/lawandrules/sselawsrules2025/trade/universal/c/c_20260424_10816492.shtml)及[竞价时段说明（2018年8月8日）](https://edu.sse.com.cn/attention/c/4747950.shtml)，22日09:15进入开盘集合竞价，15:00收市。上述观察要等收盘数据齐备，最早23日再按新价格评估，不按22日收盘价倒推成交。公开行情与席位页分别于22日08:33和08:45回查，[中财网21日15:00行情](https://quote.cfi.cn/quote.aspx?client=phone&stockid=30849)复核了中证1000开盘、最高及收盘，未使用截点后的市场变化。
