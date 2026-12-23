# A 股收盘 Radar｜中证1000跌逾2%，前一天的反弹还剩多少？

**交易日 2026-12-22 · 信息截点 2026-12-23 08:32 北京时间**  
[权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/manifest.json) `d73629571a339ffa89026d5ff4606518b606ef1b`　[商品仓股指原件](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/index_derivatives/latest.json) `7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b`

## 市场判断

**继续空仓，等 12 月 23 日收盘看中证1000里21日上涨的固定816只股票有多少从18日算起累计转负。** [22日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-22/part-1ac3be613721ad8d3d97.parquet)沪深300跌0.78%，中证1000跌2.02%。前者当天抗跌，但从[18日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)算起，后者反而领先0.90个百分点。未来一至五个交易日偏向震荡偏弱，沪深300相对占优，确信度低。从“跌得少”到“值得买”还缺多数成分股和相应成交额一起转强的证据。

[21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-21/part-b04149733ce6b4027766.parquet)中证1000上涨且[22日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-22/part-9544c0211ed84319800a.parquet)仍有效的816只股票，有672只回落，只有271只两日累计收益跌至负值。这个差距比指数单日跌幅更能区分反弹回吐和持续撤退。[22日ETF](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/etf_flow/trade_date=2026-12-22/part-a8d46651b7ab1fd6b6c4.parquet)份额、净值仍待确认，[融资](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/margin_financing/trade_date=2026-12-22/part-007f23001cb087c46e83.parquet)也缺同日数据。股指期货未平仓合约数的变化无法识别哪类投资者在买卖股票。

## 市场内部发生了什么

[Wind指数](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-22/part-1ac3be613721ad8d3d97.parquet)及[广度原件](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/market_breadth/trade_date=2026-12-22/part-c96102e1fc8edd395996.parquet)取22日收盘，涨跌对前收。上涨成交占比是上涨股成交额除以具备有效收益记录的股票成交额。全A成交14,431.71亿元，较[21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/market_breadth/trade_date=2026-12-21/part-1713defff43b98fb776c.parquet)增加5.46%，上涨家数从4,714家降至1,081家。

| 范围 | 收盘点位 | 日涨跌 | 涨／跌／平 | 有效家数 | 收益中位数 | 上涨成交占比 |
|---|---:|---:|---:|---:|---:|---:|
| 全A | — | — | 1,081／4,404／90 | 5,575 | −1.47% | 28.33% |
| 上证50 | 2,765.18 | −0.04% | 27／22／1 | 50 | +0.23% | 40.83% |
| 沪深300 | 3,956.55 | −0.78% | 146／147／7 | 300 | 0.00% | 32.05% |
| 中证500 | 6,485.18 | −1.32% | 162／324／13 | 499 | −0.61% | 30.47% |
| 中证1000 | 6,132.67 | −2.02% | 196／788／15 | 999 | −1.31% | 22.43% |
| 科创50 | 1,280.35 | −3.73% | 6／44／0 | 50 | −3.27% | 3.90% |

上证综指跌0.59%，创业板指跌3.40%。全A有20日历史的5,550只中，58.27%仍在20日线上，收盘新高406只、新低248只。单日普跌尚未使多数股票跌破20日均线。

**调样改变了“是否过半”的答案。** 按[11日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)取代码，14日至22日两指数名单未变。统一代入22日行情，过滤停牌、无成交及无效收益。每格依次为上涨家数／有效家数、上涨成交占比。

| 指数 | 旧名单 | 两期留样 | 新名单 | 剔除 | 新入 |
|---|---:|---:|---:|---:|---:|
| 沪深300 | 155/300，36.44% | 144/270，36.20% | 146/300，32.05% | 11/30，43.00% | 2/30，1.52% |
| 中证1000 | 210/999，23.50% | 191/899，25.32% | 196/999，22.43% | 19/100，11.44% | 5/100，4.45% |

沪深300换入的30只成交469.37亿元，只有7.15亿元来自上涨股。换样把上涨家数从过半推至不足一半，成交占比减少4.39个百分点，但三个口径下两项排名都没翻转。按22日5,583只正总市值排序，前300名与沪深300重合260只，末1,000名与中证1000重合**零只**。市值首尾两组分别上涨148/300和112/997，不能用最小一组代替中证1000。

**两个方向成交额最大的异常股都在沪深300。** [数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/radar_stock_candidates.json)。8份CSV合计5,583个不重复代码，剔除8家停牌，涨跌平与广度一致。5,575家市值齐全，361家缺申万一级，双重可比5,214家。以12月16—22日五个交易日收益连乘，成交额对比15—21日五日均值，两项各有5,572家有效。在双重可比股票中，再要求两项齐备且22日成交至少1亿元，剩2,393家。对同行业和有效总市值五分位的**当日**中位数均领先或落后至少5个百分点，正向111家、负向109家。按各方向成交额第一名核查，两家都在沪深300和最高市值组（1,115家，中位数−0.68%）。

- [三六零 601360，06.csv 第264行](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/stock_rows/06.csv#L264)涨5.02%，比计算机335家中位数和市值组分别高7.98、5.70个百分点。五日涨14.43%，相对两组分别高12.30、15.72个百分点，当天成交为此前五日均值5.23倍。
- [中际旭创 300308，03.csv 第383行](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/stock_rows/03.csv#L383)跌9.91%，比通信122家中位数和市值组分别低5.82、9.23个百分点。五日跌4.01%，相对两组分别低2.61、2.72个百分点，成交1.15倍。

同时剔除两家，沪深300仍只有145/298上涨，上涨成交占32.79%。两处异常能解释局部分化，不能改变指数比较。

## 最值得分辨的两种解释

**短期更倾向普遍减弱，大市值相对抗跌。** 另一种可能是科技股集中回调，中证1000仅吐回一天的反弹。把下跌最深的行业拿掉，能检验第一个分歧。把起点前移一天，能检验第二个分歧。

[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/sector_rotation/trade_date=2026-12-22/part-96c804e778056747f1b6.parquet)31个行业中23个指数下跌，只有银行（38/42）和食品饮料（80/122）过半数个股上涨。通信跌6.35%、电子跌4.22%。从能识别行业的股票中剔除这两个行业，余下4,597家仍有3,501家下跌。此时沪深300上涨139/235、上涨成交占59.59%，中证1000只有190/847和28.99%。这意味着科技拖累足以遮住大盘其余股票的强度，却无法解释小盘普跌。

进一步只取两边各至少5只有效股票的18个共同一级行业，避免少数成分主导行业比例，覆盖275只和833只。逐行业比较，沪深300上涨占比在17个行业更高，上涨成交占比在14个行业更高。反过来，单独去掉银行与食品饮料，两个指数上涨成交占比只差2.26个百分点（24.16%对21.91%）。大盘的家数优势较广，成交优势依赖防御行业。

**把起点移到周一反弹前。** [21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/index_daily/trade_date=2026-12-21/part-bf7a01518952a4e77f9e.parquet)中证1000涨2.10%，沪深300跌0.08%。从18日到22日，二者累计分别为+0.041%、−0.856%。固定22日成分，逐股连乘两日的（1＋日收益率），累计涨幅按百分数保留八位小数再判正负。累计上涨比例变为550/999对164/300，这些股票占各自22日成交额53.78%对38.01%，两项换成中证1000领先。18个共同行业若按中证1000行业家数统一加权，沪深300的上涨比例优势也从一天的23.16个百分点变为两天落后1.17个百分点。五日沪深300仅领先0.145个百分点，20日落后5.94个百分点。今天的优势经得起调样，经不起把反弹和回调放在一起看。

**申赎与融资都要按源日看。** 22日35只ETF的份额和净值均与21日相同，确认0/35。[摘要](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/radar_screen.json)把前一交易日可用数也写成0，但[21日明细](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/etf_flow/trade_date=2026-12-21/part-1fb48573af4255d9ad5d.parquet)35行确认列均为数值1，质量为“已核对输入”，事件标记为空，折算比例列缺失。故仅作21日敏感性估算，假设无折算，用21日份额减[18日份额](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/etf_flow/trade_date=2026-12-18/part-f80d9d46fecfc15e50a3.parquet)再乘21日单位净值，35行均与明细估算相符。下表各行5只，金额为亿元，集中度分母为各只估算绝对额之和。

| 跟踪指数 | 21日估算净申赎 | 最大贡献代码 | 绝对额占比 | 扣除后净额 |
|---|---:|---:|---:|---:|
| 上证50 | +13.10 | 510050 | 96.1% | +0.51 |
| 沪深300 | +37.49 | 510300 | 86.4% | +5.10 |
| 中证A500 | +9.84 | 159338 | 49.4% | +3.58 |
| 科创50 | +30.67 | 588000 | 67.6% | +8.57 |
| 中证500 | +42.03 | 510500 | 84.7% | +6.44 |
| 中证1000 | +40.16 | 159845 | 39.9% | +24.13 |
| 创业板指 | −10.14 | 159915 | 66.5% | −3.13 |

即便接受估算，21日中证1000五只均为正，去掉最大贡献后仍强于沪深300。该证据只支持反弹日有承接。[21日融资](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/margin_financing/trade_date=2026-12-21/part-14c2ff8377433a6c5864.parquet)沪深京分别有1,681、1,859、357家，合计3,897家与[18日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/margin_financing/trade_date=2026-12-18/part-8e18e36c964e09f15625.parquet)可比，融资余额20,652.95亿元，增加37.33亿元，买入1,134.07亿元减偿还1,096.74亿元也是37.33亿元，未取整差63元。拆到[21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-21/part-b04149733ce6b4027766.parquet)和[18日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)都有余额的同组股票，沪深300的299家合计增5.078亿元，中证1000的931家减0.584亿元。21日中证1000的ETF承接估算没有得到同组融资余额支持。独立EDB M0075992市场两融22,315.46亿元，增加55.11亿元，覆盖和指标均不同。22日16:36:47逐股三地均零覆盖，另无EDB行。[上交所两融汇总](https://www.sse.com.cn/market/othersdata/margin/sum/)与[ETF披露页](https://www.sse.com.cn/disclosure/fund/etflist/detail.shtml?etfClass=33&fundid=510300)未能补齐同日可比样本，外部检索未获得可靠数据。价格走弱无法单独确认资金退出。

有一条可能改变资金判断的反证。[市场魔方看盘吧12月22日页面](https://www.kanpanba.com/etf/2026-12-22)按收盘价折算，其沪深300四只样本中，510300一只约+123亿元，其余三只合计约−2.5亿元，中证1000两只合计约−35.8亿元。该页缺精确发布时间，亦未核齐交易所份额与基金净值，不能证实截点前已可用。即便按其口径做压力测试，也只能把解释改成单只产品集中承接、部分中证1000产品遭赎，仍不足以确认大盘获得普遍增量买盘。

**期指和期权能否证实主动看空？** [21日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-21/part-1ce7968d62562ffeaf3d.parquet)2702新挂使昨收等字段不全，16份持仓量都有值。与[22日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)逐合约求差，和[商品仓日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/index_derivatives/latest.json)核对22日16份收盘、结算、成交、持仓均相同。下列基差按[期货收盘减现货](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_basis_spread/trade_date=2026-12-22/part-b701ac296b43cea776f7.parquet)，变动对[前日同月](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_basis_spread/trade_date=2026-12-21/part-d7390b9e8fe6860f0736.parquet)，单位点。成交及持仓单位为手。

| 品种 | 2701收盘／结算 | 2701成交 | 2701基差／日变 | 2701、02、03、06持仓日变 | 合计持仓／日变 |
|---|---:|---:|---:|---:|---:|
| IH | 2,752.4／2,751.4 | 11,664 | −12.78／−4.00 | +1,891、+157、+1,492、+682 | 91,734／+4,222 |
| IF | 3,935.6／3,937.6 | 27,252 | −20.95／−3.09 | +677、+987、+4,617、+2,070 | 285,435／+8,351 |
| IC | 6,445.4／6,455.4 | 36,629 | −39.78／−7.77 | −2,671、−6、−2,720、+2,289 | 273,542／−3,108 |
| IM | 6,099.2／6,105.0 | 68,153 | −33.47／−0.27 | −5,199、−484、−83、+2,773 | 490,913／−2,993 |

IM六月合约增仓最多抵消前三个月净减量的48.1%，无法仅用可见的净移仓解释。近月贴水几乎不动，反而是成交196,336手的IM2703贴水扩大13.47点，持仓只少83手。[22日会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/cffex_member_positions/trade_date=2026-12-22/part-1b5b933c9d3e12fd436f.parquet)按当日多、空各前20席位分别合计原报增减，IM2701为−1,887、−3,352手，IM2703为+2,927、−2,642手。榜内有空头减持迹象，榜外与客户方向未知，近月价格下跌和基差未收敛也不支持把行情归结为空头回补。

[2027年1月15日到期的Wind期权](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/options_surface/trade_date=2026-12-22/part-fb7f6ccd69dd4c887b73.parquet)按最接近现货的有效配对执行价取购沽IV均值。IO 3950为15.03%，MO 6100为27.77%。与[21日固定同腿](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/options_surface/trade_date=2026-12-21/part-3ccb4d1c8c7465ce4676.parquet)比，分别变动−0.275和+1.190个百分点。若用[21日滚动平值](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/analysis/option_expiries/trade_date=2026-12-21/part-791e27ca4b6516bf737e.parquet)4000、6300，变动为−0.170、+2.105个百分点，换档会放大分化。[22日期限表](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/analysis/option_expiries/trade_date=2026-12-22/part-849fb850908edd1ca254.parquet)两系列有效IV为46/46、54/54。按本次绝对Delta偏离0.25不超过0.05的要求，IO购4050／沽3850为+0.2497／−0.2865，购减沽IV为−0.50个百分点。MO购6400／沽5800为+0.2604／−0.2498，购减沽为−2.80个百分点。收紧至0.02仅MO合格。两仓近月重合28腿收盘、成交、持仓一致，[商品仓模型](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/index_derivatives/latest.json)以收盘价和平价远期做Black-76、取最接近半Delta的购沽，同档为15.54%和28.70%，与Wind分列。小盘下行保险相对昂贵，不能据此预测跌幅。

## 下一次怎么验证

**主观察只跟踪上述816只。** [18日](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)收盘为基点，逐日连乘Wind涨跌幅。21日上涨817只中一只22日无有效交易，固定其余816只。到22日尚有524只累计为正，21只持平，271只转负。直接拿未复权收盘比会多算一只，601619在18日收3.21元，21日前收基准为3.19元，22日收3.20元。

23日收盘后，若累计为负达到409只，即比现在至少多138只，说明过半数反弹股已失守，改判小盘持续承压。若少于271只且中证1000当天跑赢沪深300，撤销大盘相对领先判断。其余维持低确信、空仓。缺价时分别把缺项全算负、全算非负，若跨过门槛就不作确认。辅助看相对收益和22日同日资金补披露，若中证1000五只剔除最大贡献仍净申购且可比成分融资增加，保留价格判断，放弃用资金撤退解释下跌。门槛为本次验证假设。

**为什么放弃多IF2701、空IM2701各一手。** [两份合约](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)都到2027年1月15日，[中信期货合约表](https://www.citicsf.com/zt/2020/jr2020/indexQD.html)列明每点各300、200元，最小变动均0.2点。按22日收盘，多头名义118.068万元，空头121.984万元，净空3.916万元，风险并未完全对冲。按[中信建投期货12月18日新户标准](https://www.cfc108.com/zxjtqh/kfzx/rszn/gssxfgs/index.shtml)隔夜开平各按成交额0.92个基点，[中金所4月30日通知转发件](https://www.bhfcc.com/customer-center-ques-details.html?id=15667)第一档申报免费，假设仅这一组订单，每腿每边滑点一跳，共200元。按[12月21日公布的22日投机标准](https://www.cfc108.com/zxjtqh/2026-12/21/article_2026122116433312413.shtml)15%乘各腿结算名义额，不抵扣的保证金参考36.03万元，另需承受逐日结算。以上只作情景，不外推未来费率。

以一至五个交易日为限，固定IF不变，IM上下各30点（约0.5%，取作对称压力），跳涨120点作尾部压力。只算隔夜退出，以下是参考价试算，含往返费和滑点，单位元。时间退出假设第五日回到22日两腿参考价。

| 情景 | 目标IM 6,069.2 | 逆向IM 6,129.2 | 时间退出 | 跳涨至6,219.2 | 净盈亏比／两态保本胜率 |
|---|---:|---:|---:|---:|---:|
| 两腿按22日参考 | +5,359 | −6,642 | −642 | −24,644 | 0.81／55.35% |
| 确认后IM已跌10点、IF不变 | +3,359 | −8,642 | −2,642 | −26,644 | 0.39／72.01% |
| 仅空一手IM，按22日参考 | +5,696 | −6,305 | −304 | −24,307 | 0.90／52.54% |

空IM少付一条腿的成本，却在两个指数同涨时承受全部方向风险。组合参考往返约642元，毛损益为300乘IF点差减200乘IM点差。即使中证1000现货跌30点，若IM贴水收窄27点且沪深300与IF都不动，毛利仅600元。固定上述目标和逆向价，若要求净赚至少等于净亏，以入场时还未到达逆向价为前提，按最小跳动反推IM卖出参考需在6,102.6至6,129.0之间。若确认时IM已跌且不反弹，就没有交集。若每边滑点加至两跳，组合往返再贵200元，所需下限进一步升至6,103.6。保本门槛没有样本胜率支持，不评分、不挂单。空仓在上述情景的交易损益为零。

按[中金所2025年12月17日休市通知转发件](https://www.citicsf.com/e-futures/content/000509/819778)和[上交所日历](https://www.sse.com.cn/disclosure/dealinstruc/closed/c/c_20251222_10802510.shtml)，截点后首个连续交易时段从23日09:30开始。23日15:00后才能核验收盘数据，若开盘前资料齐备，最早24日开盘再评估。两腿同步报价未知，验证成功也不自动开仓。

时间均为北京时间。[权益清单](https://github.com/farfromexact/China-Equity-Engine/blob/d73629571a339ffa89026d5ff4606518b606ef1b/data/chat/radar_manifest.json)未设统一快照时刻，按源字段取时。22日指数16:36:36、广度16:36:47、逐股补齐16:37:06、行业16:37:09、期指16:37:15、会员16:37:49、ETF 16:37:52、期权16:38:14，商品仓股指表22日16:42:23生成，字段更新至23日08:26:53。指数换手仅5/7、行业两级涨幅155/156且换手120/156，未用缺失项。21日ETF、融资及期权收盘补采分别截至22日16:35:50、16:36:03及16:36:05。公开网页在23日08:37—08:43检索，动态页未证实截点前披露的数值不作为当时事实。
