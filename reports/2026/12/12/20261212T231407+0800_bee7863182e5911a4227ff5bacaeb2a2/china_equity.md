# A股收盘 Radar｜中证1000剔除调出股后，弱势还剩多少

交易日 2026年12月11日 · 北京时间信息截点 2026年12月12日 22:57 · [China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/chat/radar_screen.json) `f75d578d313f60b9cbe690aadd82fd199fc42e05`。指数收盘价于11日15:31取得，广度、份额、持仓及期权用截点前可见的修订版本，11日行情的部分字段于12日10:36至10:37补齐。

## 1. 市场判断

**继续空仓。12月14日收盘先看中证1000调样前后共同保留的900只股票，上涨股成交额能否重新过半。** 这个比例从周四的74.36%降至周五的34.48%。把调出股全部拿掉，压力仍然存在。[中证指数11月27日调整名单](https://oss-ch.csindex.com.cn/notice/20261127153013-%E9%99%84%E4%BB%B6%EF%BC%9A%E9%83%A8%E5%88%86%E6%8C%87%E6%95%B0%E6%A0%B7%E6%9C%AC%E8%B0%83%E6%95%B4%E5%90%8D%E5%8D%95.pdf#page=3)与[周四](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet)、[周五逐股行情](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-11/part-4019cb2d7dd95e9414ac.parquet)按代码交叉，计算见下。

未来一至五个交易日倾向于**板块轮动延续，指数反弹还需验证**，把握中等。押注中证1000顺势下跌也缺少依据。电子、计算机、通信之外，留存股仍有过半上涨，且[跟踪中证1000的五只ETF](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)有净申购迹象。资金证据只能确认样本份额扩张，买方身份和增长能否延续均未确认。

## 2. 市场内部发生了什么

[指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)整体走弱，个股下跌的范围却小得多。下表按[12月11日广度](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/market_breadth/trade_date=2026-12-11/part-28aa17c408dab3471f7b.parquet)核算，当日涨跌均对前收。上涨股成交占比为收涨股票的全天成交额除以有效样本全天成交额，衡量交易集中在哪一侧，不能当作买卖净额。

| 观察组 | 收盘点位及涨跌 | 上涨家数／有效收益 | 个股中位数 | 上涨股成交占比 |
|---|---:|---:|---:|---:|
| 上证50 | 2,799.54，−0.83% | 14/50 | −0.72% | 33.68% |
| 沪深300 | 3,989.75，−0.68% | 104/300 | −0.63% | 34.96% |
| 中证500 | 6,486.88，−1.14% | 226/499 | −0.13% | 30.55% |
| 中证1000 | 6,135.91，−0.84% | 422/1,000 | −0.27% | 31.13% |
| 科创50 | 1,347.97，−2.82% | 18/50 | −1.65% | 25.27% |
| 全A | — | 2,925/5,579 | +0.17% | 37.21% |
| 当日总市值最小1,000只 | — | 642/999 | +0.85% | 72.45% |

全A另有2,479只下跌、175只持平，成交17,247.15亿元，较[前日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/market_breadth/trade_date=2026-12-10/part-d81ef88d65c61d4c90a9.parquet)增长2.74%。全A上涨占52.43%，但最小市值组只占全A成交的1.84%。剔除这组后，2,283/4,580只上涨，离半数仅差7只，基本均衡。再剔除中证1000，剩余1,861/3,580只上涨，仍有51.98%。[逐股核对](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-11/part-4019cb2d7dd95e9414ac.parquet)显示，当日最小市值组与Wind中证1000成分没有重合。[广发基金12月11日560010申赎清单](https://www.gffunds.com.cn/proxy/pcflist/560010?_time=20260601)列示的1,000个代码与Wind标签逐一匹配。清单只核对申赎篮子，无法说明基金实际持股数量。**最小市值股票的强势很难通过中证1000期货直接捕捉。**

[中证1000相对沪深300](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/analysis/style_relative_performance/trade_date=2026-12-11/part-c6cc9cf4b5c5026750d4.parquet)当日落后0.17个百分点，五日领先1.49个百分点，二十日落后2.82个百分点。中证1000还有64.13%的有效样本（998只）在20日均线上，前日为63.73%。这更像反弹中的分化，尚不足以断言趋势转弱。[申万一级31个行业](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/sector_rotation/trade_date=2026-12-11/part-ee857c33d304c63cd304.parquet)全部有值，20涨11跌，电子、计算机和通信分别跌2.64%、2.30%和1.65%，轻工制造、社会服务分别涨1.31%和1.30%。跨层级共156行中有1行缺收益，不影响一级统计。

**同一行业内部也有反例。** [数据仓全量筛选](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/chat/radar_stock_candidates.json)，本轮核对原始行值。5,583只剔除4只停牌，余5,579只均有有效收益、正成交额和市值，缺申万一级361只，双组可比5,218只。再要求当日成交≥1亿元、12月7日至11日复合收益及相对前五个交易日均额倍数齐备，余2,628只。单日同时偏离申万一级及当日总市值五分位组中位数至少5个百分点，向上99只、向下67只。

两端成交额最大者都是计算机行业和最高市值组，两组中位数分别为−1.11%（335只）和−0.49%（1,116只）。[电科网安 002268](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/chat/stock_rows/02.csv#L91)当日+5.04%，分别高6.15、5.53个百分点，五日+45.36%，成交31.88亿元。[华胜天成 600410](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/chat/stock_rows/05.csv#L422)当日−8.95%，分别低7.84、8.46个百分点，五日−7.85%，成交132.25亿元。[电科网安12月10日公告](https://static.cninfo.com.cn/finalpage/2026-12-10/1225717006.PDF)称抗量子密码新业务尚无收入，[华胜天成12月3日公告](https://static.cninfo.com.cn/finalpage/2026-12-03/1225704243.PDF)称前三季向华为供货不超过100万元。两份公告均早于当日收盘，这组差异无法单靠行业或规模解释，也看不出新增订单在推动涨跌，不据此追涨杀跌。

## 3. 最值得分辨的两种解释

**两种解释中，科技股集中承压比调出股单独拖累更有说服力。** 按[华夏基金7月20日招募说明书所附编制方案](https://static.cninfo.com.cn/finalpage/2026-07-20/1225429288.PDF#page=141)，12月第二个周五的下一交易日实施定期调整。[本次名单](https://oss-ch.csindex.com.cn/notice/20261127153013-%E9%99%84%E4%BB%B6%EF%BC%9A%E9%83%A8%E5%88%86%E6%8C%87%E6%95%B0%E6%A0%B7%E6%9C%AC%E8%B0%83%E6%95%B4%E5%90%8D%E5%8D%95.pdf#page=3)中100只调出股全在周五原样本内，100只调入股都在样本外。两天按代码固定留存组，不重建指数权重。

| 用12月11日同一套收盘行情重排 | 上涨家数 | 上涨股成交占比 |
|---|---:|---:|
| 调出 | 21/100 | 14.72% |
| 调入 | 47/100 | 42.55% |
| 留存 | 401/900 | 34.48% |
| 用新名单静态替换 | 448/1,000 | 35.79% |

换名单能把原来的31.13%抬高4.66个百分点，仍远低于半数。[留存组](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-11/part-4019cb2d7dd95e9414ac.parquet)中，电子、计算机、通信合计24/176只上涨，上涨股成交仅占14.53%。另外724只中377只上涨，按成交额算为45.55%，其中有色金属也只有4/50只上涨。剔除留存组内成交额最大的十只，整体比例仍仅35.09%。科技股压力最重，其他板块的活跃股也有回落。固定名单能消除换样的机械影响，无法排除基金为调整留存股权重而交易。

**最强反证是基金份额扩张，期指贴水同步收窄。** 对[11日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)和[10日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/etf_flow/trade_date=2026-12-10/part-c1f342987e91011d44f7.parquet)同35只宽基ETF，以份额变动乘当日每份净值估算，35只净值来源均已确认，未见折算事件标记。11日样本合计净申购204.13亿元，最大一只占绝对额总和26.77%，剔除后仍为+148.75亿元。中证1000五只合计+57.46亿元。广发560010增加21.60亿份，按[广发基金12月11日净值](https://www.gffunds.com.cn/funds/?fundType=%E6%B5%B7%E5%A4%96%E5%9E%8B%E5%9F%BA%E9%87%91)2.5640元估算+55.38亿元，占该组绝对额96.39%。余四只三正一平，合计+2.07亿元，比前日同四只的+2.38亿元略低。[广发申赎清单](https://www.gffunds.com.cn/proxy/pcflist/560010?_time=20260601)允许沪市成分证券实物申赎，新增份额可能来自存量证券转换，不能等同新增现金扫货。

[融资数据](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/margin_financing/trade_date=2026-12-11/part-f0bef18125b1f86ec0c2.parquet)只覆盖沪市1,682/1,682只，深市0/1,859、北交所0/355。[沪市同样本](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-11/part-4019cb2d7dd95e9414ac.parquet)融资余额较[10日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet)少7.41亿元，当日融资买入减偿还也约为−7.41亿元。两者口径不同，不能相加，当日全市场两融总额尚未确认。

[四类期指](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)较[前日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-10/part-b88d9cadf0fa8f61fbf4.parquet)四个月份合计持仓变化分别为上证50（IH）−4,223手、沪深300（IF）−9,523手、中证500（IC）−21,589手和中证1000（IM）−27,378手。IM2612收6,142.6点，减26,947手，IM2701、2703、2706分别变动+1,327、−2,726、+968手。三个远月合计再减431手，近月减量没有被远月净增吸收。[11日期货收盘减现货收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_basis_spread/trade_date=2026-12-11/part-91dfdd7f0bcf094cf80a.parquet)对比[10日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_basis_spread/trade_date=2026-12-10/part-97ad2baf46ce08c5e198.parquet)，IM2612由−17.10转为+6.69点，三个远月贴水分别缩小26.98、24.58、28.58点，三个远月合约价格却都下跌。IM2612临近12月18日到期，[11日多、空各前20席位](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/cffex_member_positions/trade_date=2026-12-11/part-477282881eeae894a320.parquet)上报的本方持仓变动合计分别为−18,551、−23,730手。空方榜减得更多，与回补相容，但榜单成员不同，不能据此认定谁在主动买入。

[12月18日到期的中证1000期权MO](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/options_surface/trade_date=2026-12-11/part-1c182eae40b79bd4e0b0.parquet)90个合约均有收盘价，88个有Wind隐含波动率（IV），未见有效双边盘口。按最接近现货的有效认购、认沽配对均值，[前日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/options_surface/trade_date=2026-12-10/part-0dc885ac1513283b7765.parquet)6,200档33.15%换至6,100档31.98%。固定6,100档则从33.175%降至31.98%。11日6,300认购和5,900认沽实际Delta为+0.2985和−0.2069，均在25Δ上下0.05容差内，认购IV减认沽IV为31.64%−35.62%=−3.98个百分点。下行保护仍有溢价，不代表市场已经给出下跌方向。两日IV和Delta分别于12日10:36:46、10:37:22补取。周五合约记录时间为15:33:03，收盘价没有单独的取值时间，不推断盘中可成交价格。

## 4. 下一次怎么验证

**主观察只有一个。** 12月14日收盘，按11日锁定的留存900只，以当日涨幅为正的股票成交额除以该组全部有效成交额。50%代表上涨股票占多数交易金额，是本次验证线，没有经过胜率校准。

**近期两次过半都没有延续。** 同一批900只在[8日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-08/part-454bc7f8dddc91d65c65.parquet)有89.58%的成交额落在上涨股，到了[9日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-09/part-1c40504f6cb0a5351487.parquet)只剩36.80%，10日至11日又从74.36%回落到34.48%。这两次观察样本太少，不能由此反过来押注均值回归。

周一收盘，留存组和调整后的中证1000这两组占比都要超过50%，且现货须收复[12月10日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/index_daily/trade_date=2026-12-10/part-e317fad50c468efc0208.parquet)6,188.10点。任一条件不满足，或数据不齐，本轮放弃。若留存组回落至34.48%及以下且现货失守周五低点6,020.58点，转查抛压是否已扩大到科技以外。

三项都确认后，仅在[国家统计局预定12月15日10:00发布的国民经济运行数据](https://www.stats.gov.cn/xxgk/sjfb/fbrcb/202512/t20251224_1962137.html)公布后至当天收盘前，考虑做多**IM2701**。要求现货仍守6,188.10点，期货在6,110至6,130点，贴水不超过80点。[周五收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_basis_spread/trade_date=2026-12-11/part-91dfdd7f0bcf094cf80a.parquet)6,084.4点、贴水51.51点。观察区间参考[10日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-10/part-b88d9cadf0fa8f61fbf4.parquet)6,109.6点和[11日高点](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)6,114.8点，贴水上限参考10日的78.50点，均为本次研究设定。选1月合约以避开12月合约当周到期，先复核合约参数、保证金、流动性和成本，越过区间不追。若建立仓位，期货到6,030点止损、6,300点止盈，持有日收盘现货失守6,135.91点或留存组占比回落至34.48%及以下，下一可交易时点退出。最迟17日收盘前离场，跳空可能使实际损失超过计划。
