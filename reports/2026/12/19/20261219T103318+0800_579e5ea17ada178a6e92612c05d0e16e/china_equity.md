# A 股收盘 Radar｜上证50抗跌，沪深300其余250只尚未跟上

交易日 2026 年 12 月 18 日｜北京时间信息截点 2026 年 12 月 19 日 10:12｜[China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/manifest.json) `d58f861bab227e6ed94448fbb331cb0598d5e5f8`

## 一、市场判断

**继续空仓。下次收盘先看沪深300中剔除上证50的250只股票，能否同时有过半股票上涨、过半成交额落在上涨股上。** [周五上证50涨0.37%](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)，32只上涨，上涨股占成交额59.85%。[逐股核对](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)发现，这50只全部属于沪深300。拿掉它们，余下250只仅100只上涨，上涨股成交占比降到27.89%。

未来一至五个交易日，预计市场仍偏弱，**上证50比中证1000抗跌，但自身未必上涨**。对风格能否延续信心偏低。250只股票中，[前一天成交额最大的十只](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-17/part-3ff0da1d27a2beb9998b.parquet)有九只转跌，其他股票已有小幅改善。ETF净申赎和融资只确认到12月17日，且[沪深300 ETF样本](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/etf_flow/trade_date=2026-12-17/part-21839b79c0d6e5a8f786.parquet)的净申购高度集中。[18日份额与净值](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/etf_flow/trade_date=2026-12-18/part-89734062d5085bf002ce.parquet)尚未确认源日，[融资](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/margin_financing/trade_date=2026-12-18/part-2de2627feaac6efe4fe2.parquet)也未取得，不能据此认定周五机构在增配大盘股。

## 二、市场内部发生了什么

[Wind七项指数](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)收盘和涨幅均有效，18:03:30取得。[全A广度](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/market_breadth/trade_date=2026-12-18/part-90eabf6e21ea12990f29.parquet)所用行情截至18:03:43，逐股行情最晚18:04:13取得，均为北京时间。下表按18日收盘对前收，五日为[11日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)至18日收盘。上涨额占比是上涨股成交额除以该组有效总成交额，反映交易集中在哪里。

| 范围 | 收盘点数 | 当日 | 五日 | 上涨／有效 | 个股收益中位数 | 上涨额占比 |
|---|---:|---:|---:|---:|---:|---:|
| 全A | — | — | — | 1,631／5,578 | −0.66% | 33.77% |
| 上证50 | 2,782.57 | +0.37% | −0.61% | 32／50 | +0.29% | 59.85% |
| 沪深300 | 3,990.70 | −0.05% | +0.02% | 132／300 | −0.13% | 36.75% |
| 其中剔除上证50 | — | — | — | 100／250 | −0.20% | 27.89% |
| 中证500 | 6,477.87 | −0.89% | −0.14% | 148／499 | −0.62% | 23.33% |
| 中证1000 | 6,130.16 | −1.18% | −0.09% | 238／1,000 | −1.00% | 24.85% |

全A有3,727只下跌、220只平盘，成交13,563.78亿元。上证综指涨0.10%、科创50涨0.28%，分别仅675／2,204和23／50上涨。创业板指跌1.19%，21／99上涨。短线下跌很广，但站上20日均线的比例在中证1000为60.02%（有效998只），沪深300只有47.00%（300只）。

**观察起点决定哪个指数领先。** 在表中四个宽基里，上证50单日最强、五日最弱。[沪深300相对中证1000](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/analysis/style_relative_performance/trade_date=2026-12-18/part-3736a5069c620cc57353.parquet)单日领先1.132个百分点，五日仅领先0.117个百分点。从[12月4日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/index_daily/trade_date=2026-12-04/part-a6c63cf6f8fa52ce41fd.parquet)算十日则落后1.368个百分点。十日居首的中证1000只比中证500多涨0.012个百分点，单凭排名很难选工具。

**调样影响幅度，未改写当天的广度排名。** 将[11日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)按代码匹配，14日到18日四组名单未再变化。统一用18日有交易、成交额为正且收益有效的股票，依次列旧名单、共同留样、新名单。括号内为上涨额占比。

- 上证50各换5只。33／50（65.18%）→30／45（65.07%）→32／50（59.85%）。
- 沪深300各换30只。135／300（37.46%）→122／270（37.33%）→132／300（36.75%）。
- 中证500各换50只。148／499（25.08%）→134／449（24.17%）→148／499（23.33%）。
- 中证1000各换100只。245／1,000（25.45%）→223／900（26.35%）→238／1,000（24.85%）。

单看沪深300剔除上证50后的部分，新入和剔除各33只，上涨家数和金额占比分别为102／250（26.84%）→87／217（25.22%）→100／250（27.89%）。

[按总市值排序](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json)，前300与沪深300重合259只，后1,000与中证1000重合零只。市值最小组有285／998上涨，上涨额占34.53%，高于中证1000近10个百分点。不能用中证1000代替最小市值组。另据[价格核对](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json)，12只股票的前收与17日收盘相差逾半分，原因未定。沿用Wind当日涨幅，剔除这些股票重算，250只中仍有100／249上涨，上涨额占28.00%。

**个股异动能否代表行业？** [数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_stock_candidates.json)。8份明细共5,583个唯一代码，剔停牌5只后涨跌平与广度匹配。有效股市值齐全，361只缺申万一级，5,217只可双重比较。14日至18日五日复合收益可算5,574只，18日成交额相对此前五日均额可算5,573只。取两项齐备、双可比且当日成交至少1亿元的2,433只，日收益相对行业和当日总市值五分位组中位数同时偏离至少5个百分点，向上122只、向下82只。

原筛选两端成交最大的[688347](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/08.csv#L20)和[002086](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/01.csv#L616)当日相对行业／市值组分别为+6.30／+5.40和−7.90／−7.32个百分点，五日两项均反向。先要求当日成交额至少为前五日均额两倍，余65／19只。再要求五日对两组超额都与当日同向，余63／14只。各取成交额第一名。

- [首开股份600376](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/05.csv#L396)收3.72元，成交19.12亿元，为前五日均额的5.56倍。日涨6.59%，比房地产及从小到大第四市值组高8.06和7.56个百分点，五日涨56.30%。但[申万房地产](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/sector_rotation/trade_date=2026-12-18/part-0acd43a16efa5fa31fa9.parquet)仅13／95上涨，[该股开3.80元](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)，收盘比开盘低2.11%，且未进入300、500、1000三组。追这只股票承担的是个股风险，难以从地产行业或指数得到同向确认。
- [易点天下301171](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/04.csv#L487)收26.23元，成交23.11亿元，为前五日均额的2.46倍。日跌10.48%，比传媒及第五市值组低9.60和9.93个百分点，五日跌9.43%。由[11日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)28.96元至[17日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-17/part-3ff0da1d27a2beb9998b.parquet)29.30元，前四日反涨1.17%。周五一天就能解释整周跌幅，不能把两个重叠窗口当成连续卖压的两份证据。两条异动都没有提供追涨杀跌的充分理由。

## 三、最值得分辨的两种解释

**更可能是活跃股转跌，上证50暂时抗跌。** 另一种解释是大盘股已开始普遍走强，只因行业构成不同，指数表现还没有跟上。后者最有力的证据来自行业内部。将[逐股行情](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)按[18日申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/sector_rotation/trade_date=2026-12-18/part-0acd43a16efa5fa31fa9.parquet)匹配，余下250只和中证1000有25个共同行业，覆盖250和945只，前者有20个行业的上涨率更高。上证50去掉银行仍有26／44上涨、上涨额占54.28%。但再去掉交运、公用事业、煤炭、石油石化，余21／39上涨，金额占比只剩49.80%。行业分布解释了部分防御优势。

一级指数31个全有报价、22跌9涨，156个行业指数中只有二级林业缺涨幅。即使拿掉跌幅最大的三个一级行业通信、汽车、机械设备，其余样本（含缺行业者）也仅1,416／4,623上涨。

决定取舍的是**同一批股票的变化**。固定上述250只，按[17日成交额](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-17/part-3ff0da1d27a2beb9998b.parquet)取前十，其中九只属于电子或通信。当天十只全涨，[18日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)只剩一只上涨。其余240只反而从79只上涨增到99只，上涨额占比从36.25%升至37.34%。这250只的上涨家数从89增到100，上涨额占比却从57.43%降至27.89%。即使固定17日每只股票的成交额作权重，只换成18日的涨跌方向，结果也只有25.81%。这说明主因是活跃股票由涨转跌。仅去掉17日成交前五时，剩余股票的上涨额占比从44.88%降至35.00%。连改善的方向都依赖剔除范围，很难认定已普遍转强。

**通信和电子足以解释成交占比的下降。** 按上述17日和18日逐股成交，在这250只中，[两个申万一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/sector_rotation/trade_date=2026-12-18/part-0acd43a16efa5fa31fa9.parquet)共53只，也占周四成交前十中的九只。周四33只上涨，贡献上涨成交1,237.80亿元，占250只总成交的43.52%。周五只剩18只上涨，贡献317.35亿元，占12.01%。这一项就少了31.52个百分点，超过整体降幅29.54个百分点。剔除两行业，余下197只内部的上涨成交占比反从31.42%升至33.70%。所以跌势有集中来源，但其他行业合计仍未过半。这里拆的是成交构成，不代表对指数点位的贡献。

**资金没有给出广泛增配的证据。** 以[17日份额](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/etf_flow/trade_date=2026-12-17/part-21839b79c0d6e5a8f786.parquet)减[16日份额](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/etf_flow/trade_date=2026-12-16/part-69e6c14fff3a363e11b5.parquet)，乘17日每份净值，35只均与仓内估算一致。17日数据最晚18日18:02:53取得，折算比字段为空，未标折算事件。[18日分区](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/etf_flow/trade_date=2026-12-18/part-89734062d5085bf002ce.parquet)到18:05:36虽有35组数值，份额、净值全与17日相同，事件标识均为等待披露，可用申赎为0／35。下表只报17日，按每个指数各5只产品，最大项按绝对额选，集中度分母为组内各只估算额绝对值之和。

| 跟踪指数 | 净申赎估计（亿元） | 最大单只及金额（亿元） | 集中度 | 剔除后（亿元） |
|---|---:|---:|---:|---:|
| 上证50 | −0.710 | 510050 −0.896 | 81.0% | +0.185 |
| 沪深300 | +27.095 | 510300 +27.865 | 96.5% | −0.771 |
| 中证500 | +2.534 | 512500 +5.661 | 60.0% | −3.127 |
| 中证1000 | −6.796 | 512100 −8.249 | 85.0% | +1.453 |
| 中证A500 | −4.201 | 159352 −1.327 | 31.6% | −2.874 |
| 科创50 | +38.039 | 588080 +33.177 | 87.2% | +4.862 |
| 创业板指 | +0.735 | 159915 +0.834 | 56.5% | −0.099 |

表中前四组去掉最大项后全数变号。沪深300和中证1000的申赎强弱甚至掉转，单一产品就能改变风格结论。

[16日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/margin_financing/trade_date=2026-12-16/part-0f9dd210b1fa3bfdccdc.parquet)至[17日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/margin_financing/trade_date=2026-12-17/part-f8c091039a2843dbfdb5.parquet)沪深北1,681、1,859、356只共同样本合计3,896家，17日融资余额为20,676.84亿元，较前日增30.1034亿元。逐股融资买入减偿还也约30.1034亿元，原值相差13元。另列的Wind EDB M0075992两融余额为22,328.88亿元。[18日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/margin_financing/trade_date=2026-12-18/part-2de2627feaac6efe4fe2.parquet)逐股融资余额可核0／3,896家，EDB行也未取得。以上只说明17日同样本融资仍有小幅增加。

**交割日的持仓变化也不足以证明空头在回补。** 对照[17日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_daily/trade_date=2026-12-17/part-a7c6d05d2c7bb42df15d.parquet)和[18日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)相同16份合约，按上证50（IH）、沪深300（IF）、中证500（IC）、中证1000（IM）排列，2612到期持仓清零，各减22,331、42,598、39,973、74,782手。2701、2703、2706三个远月合计增仓只相当于到期月减仓的54%、51%、77%、85%，四个合约月合计仍各减10,306、21,078、9,141、11,427手。这只能衡量跨月增减的抵消程度，不能识别谁在移仓。

[18日收盘减现货](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_basis_spread/trade_date=2026-12-18/part-6c67a65a29957c9e32b0.parquet)，IH、IF、IC、IM的2701合约基差依次为−15.97、−24.90、−49.47、−39.16点，较[17日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/futures_basis_spread/trade_date=2026-12-17/part-5a64a36afd7ffdefe472.parquet)分别变化+4.66、+4.45、−12.85、−5.72点。大盘期指贴水收窄，但在[17日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/cffex_member_positions/trade_date=2026-12-17/part-1695367d98f2cabf41f4.parquet)和[18日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/cffex_member_positions/trade_date=2026-12-18/part-36ccc58b9391d7d9ef4c.parquet)都进入IH2701多、空前20名的11个会员席位中，多仓增加2,886手、空仓增加3,823手。只有一家空仓减少。会员榜反映席位，不能据此指认最终投资者。

**上证50涨，期指多头也可能亏。** IH2701收2,766.6点，较昨收涨0.545%。若一至五个交易日内贴水从15.9715点回到17日的20.6361点，期指多头就比现货少赚4.665点。以18日收盘作压力测算，往返费用、滑点与资金占用合计假设为名义金额的5个基点，折1.383点。上证50要涨约0.217%才能打平，涨0.20%仍亏约0.48点。成本改为3至8个基点，门槛为0.197%至0.247%。贴水若保持不变，5个基点成本的门槛仅约0.050%。短期收益对基差路径敏感，且换成IF会带入上文未跟涨的股票，故两者均只观察。

**小盘下行保护较贵，但相对价格没有继续抬高。** 据[18日期权链](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/options_surface/trade_date=2026-12-18/part-3d7d84f580851501962b.parquet)及[期限表](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/analysis/option_expiries/trade_date=2026-12-18/part-57ff0ce18e876b4a1a1e.parquet)，取2027年1月15日到期、执行价最接近现货收盘的有效认购认沽配对，Wind年化隐含波动率（IV）取两腿均值。HO、IO、MO执行价2,800、4,000、6,100对应11.58%、15.53%、29.10%，有效IV为31／32、46／46、54／54。按绝对Delta距0.25不超过0.05检验，HO认购翼最近为0.1862，未达标。IO的4,100购和3,850沽Delta为+0.2350、−0.2539，IV购减沽为−0.71个百分点。MO的6,400购和5,800沽为+0.2765、−0.2755，差−3.01个百分点。[17日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/options_surface/trade_date=2026-12-17/part-171e1493729d1cf6af5e.parquet)MO近25 Delta的认购执行价为6,500，固定该腿与5,800沽，两腿差从−3.12收至−2.80个百分点。以上三组在本批权益仓没有有效双边盘口，IV只能描述风险定价。

## 四、下一次怎么验证

按[上交所2025年12月22日公布的休市安排](https://www.sse.com.cn/disclosure/announcement/general/c/c_20251222_10802507.shtml)及[深交所2026年4月24日交易规则第2.3节](https://docs.static.szse.cn/www/lawrules/rule/trade/current/W020260424690713155663.pdf#page=7)，12月21日周一9:15起开盘集合竞价，15:00收盘。**只跟踪18日固定的250只，等周一收盘数据齐备，再看上涨家数和上涨额能否同时过半。** 沿用当日交易过滤，分母随有效样本调整。过半取多数的直观含义，属于本期验证条件。

按[周五成交额](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)固定权重反推。上涨股成交737.19亿元，有效总额2,642.98亿元，距离一半还差584.30亿元。即使让17日成交前十中周五下跌的九只全部翻红，其余股票不动，上涨额占比能达55.91%，上涨数却只有109／250，仍要净增加17家。这就是只看金额容易误判的原因。

若两项同时过半，改判为**当天上涨已扩散到其余大盘股**。若两项均不过半，保留原判断。只有一项过半则方向未定。三种情形都先保持空仓。

单日改善很容易消失。[14日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)曾达165／250和64.37%，[15日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-15/part-3d6f669c840ced57e432.parquet)就退至98／250和53.71%。再纳入[16日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-16/part-68dd7873cff080cf2df3.parquet)、[17日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-17/part-3ff0da1d27a2beb9998b.parquet)、[18日](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/stock_daily/trade_date=2026-12-18/part-a5363b761d8f6a2a149a.parquet)逐日复合，整周上涨也仅105／250，按周五成交额计占54.21%，剔除当日成交前十后降至40.96%。

周二沿用相同口径。若周一两项过半、周二任一退回一半或以下，就把周一视为一次性修复。连续两天都过半才上调对持续性的判断，届时再比较工具和成本。不能用收盘后才能算出的信号假定已按收盘价成交。
