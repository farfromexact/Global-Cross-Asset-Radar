# A股收盘 Radar｜多看一天，反弹的宽度就变了

北京时间 **2026-12-24 15:59** ｜ 12月24日收盘研究

[权益仓 e652cfb4a42960bf6765eb866e72002cbb5dc14d](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/radar_manifest.json)。权益15:50:02 已发布。无统一快照时刻，以下按各块实际源日。

## 1. 市场判断

**继续空仓。未来24小时最可能漏掉的是一手多中证1000期货 IM2701、一手空沪深300期货 IF2701 的日内反弹。** 两腿同为2027年1月。以[24日15:00收盘](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)算，价差 S＝6019−1.5×3907＝158.5点。按这个位置抢，回到早盘强点净赚3840元，退到早盘整理区计划亏7520元。若直接弹回午后177.3，少赚约2060元。我只愿在早盘回试午间价差后重新走强时试一组，不等全市场或资金数据确认。

【A1｜触发12月25日09:30至10:30买入价差先到143.1至146.8、随后首次上穿146.8落在149以内且整组往返不超1700元；撤销此前或同时跌破143.1或达到186.2、首穿不合格、失去同步、条款不符或到10:30】

未来一至五天偏向制造和科技带动的相对修复，确信度中低。今天的涨势可以交易，但延长一天观察，1000的上涨参与率就落后300。24日ETF申赎和融资尚未确认，23日融资收缩不能代表今天。把强势行业以外的扩散留到盘后验证，本次风险只留到明天下午。

**为什么配对。** 从[Wind历史分区](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/partitions.parquet)和[12月增量](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/manifest.json)按日配对，2024-01-02至2026-12-24共722天，仅用前收已知且有次日的720个中间日。按收盘重算中证1000减沪深300日收益，至少领先1个百分点的107次中，前后两日四个IM代码相同且当日总持仓下降51次，非减仓50次，换合约6次剔除。逐日选距最后交易日不少于7个自然日的最近月，固定到下一日开盘至收盘，按ΔIM−1.5ΔIF看毛点数。示例见[首例现货](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/index_daily/trade_date=2024-01-25/part-00000.parquet)、[首例合约](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2024-01-25/part-00000.parquet)、[次日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2024-01-26/part-00000.parquet)及[末例现货](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/index_daily/trade_date=2026-11-27/part-00000.parquet)、[合约](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-27/part-00000.parquet)、[结果](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-30/part-00000.parquet)。历史基础包12月1日回采，供本截点条件对照，不能证明过去实时可见，更没有验证盘中顺序成交。

| 同样本改一个条件 | 次数 | 多IM均值，点 | 配对均值，折IM点 | 对今天的影响 |
|---|---:|---:|---:|---|
| 领先≥1点且减仓 | 51 | +9.76 | +16.72 | 扣8.5后27次为正 |
| 四月合计不降 | 50 | +1.1 | −1.2 | 只有强势还不够 |
| 同为减仓但只看领先1至不足1.25点 | 22 | +3.51 | +8.40 | 今天+1.167在内，已不够付费 |
| 减仓且可比近月基差变小，领先≥1点 | 24 | −4.09 | +16.85 | 去最大盈利后配对仅+6.7 |

最后一行逐日各取剩余至少7天的最近月，剔除与前日所选合约不同的5次，再取期货收盘减现货的点数下降者。它包含升水收窄。

51次配对毛均值分年为+10.68、+19.11、+21.88点，换成两腿各自在同样期限限制下当日成交最大的月份（可不同月）为+17.85点。把门槛降到0.75个百分点，75次只剩+9.66点。全组样本标准差71.94点，最大一笔来自[2024-10-08](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2024-10-08/part-00000.parquet)两腿同跌，−161.4−1.5×(−273.8)＝+249.3。去掉它仍有12.07点，2024单年却变负。阈值是尺度测试，样本相互依赖，不能把历史平均当明天的期望收益。

**换起点甚至会改变工具选择。** 据[12月22日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/index_daily/trade_date=2026-12-22/part-1ac3be613721ad8d3d97.parquet)与[24日现货](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/index_daily/trade_date=2026-12-24/part-fbeaa4e0ae6144c75a5a.parquet)，两日复合1000仍落后300约0.43个百分点。51次再取两日仍落后只余10次，单多IM次日毛均+13.3点，配对+1.6点、中位−0.55，费后4次正。故不在开盘盲配。配对只用于剥离共同涨跌的一部分。若固定次日退出为今收加1.6点的160.1，入场由158.5降至148，净额才从−1380转到+720元。回落也可能把退出价一起拉低，若跟跌超过3.6点，优势又消失。先止住相对跌势才承担该风险。尤其不能把合约减少理解为持续的空头回补。

**【A1】只承担相对价格风险，仍有方向残差。** [24日同标签五分钟收盘](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_intraday_5m/trade_date=2026-12-24/part-77a1f18a0d4a4fe16bef.parquet)的 S 在10:50为186.2、11:30为146.8、13:05为143.1，午后高177.3。[23日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_intraday_5m/trade_date=2026-12-23/part-e91f20fca7ef7c2f7290.parquet)高186.6，[22日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_intraday_5m/trade_date=2026-12-22/part-ad2af618ea6947206e99.parquet)收195.8。目标取连续两天都到过的上沿，失效取今天早盘第二段整理的129.4。前述收盘组合仅标位置，不能证明同步盘口。

| 项目 | 一组首笔，人民币 |
|---|---|
| 工具与时钟 | 多IM2701一手、空IF2701一手。[收盘／结算](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)6019／6023、3907／3909.4。[中金所日历转登](https://www.citicsf.com/e-futures/content/000509/819778)、[IM合约](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf)、[IF参数](https://fee.suiqierdong.com/cffex/if/)，无夜盘，北京12月25日09:30启动，11:30至13:00休市，14:55主动平仓 |
| 入场与撤销 | 只按【A1】。逐次比较同交易所时标、可满足各一手的IM卖一减1.5倍IF买一，须先回试再收复。全程监测，撤销优先，首穿失败不重试。两腿同时限价，未成撤单，单边成即撤余单、平裸腿 |
| 退出 | 持有时改看反向可平价差，即IM买一减1.5倍IF卖一，到186.2止盈，至129.4或以下止损，先到先平。失去同步立即按可用报价降至零。全程不加仓 |
| 成本 | [中银国际期货12月16日费表](https://www.bocifco.com/newsinfo.aspx?cid=7&id=49925)按开万0.92、平今万2.99，参考合计929元。两腿每跳40、60元，各往返合计另留4跳共400元，余371元留给资金占用、两腿错时与费用变化，总预算1700元即8.5点。日内无展期，不把成本预算当成交保证 |

盈亏＝200×(平仓S−开仓S)−1700。下表假定两腿完成，以同一组在两个价位算，时间退出价用158.5举例，非预测。

| 入场S | 至186.2 | 至129.4 | 时间退出 | 净盈亏比 | 两态保本胜率 |
|---|---:|---:|---:|---:|---:|
| 158.5收盘标尺 | +3840 | −7520 | −1700 | 0.51 | 66.2% |
| 148，假定6010及3908 | +5940 | −5420 | +400 | 1.10 | 47.7% |
| 149，价格上界 | +5740 | −5620 | +200 | 1.02 | 49.5% |

固定IF在3908，IM先6007再6010，S从145到148，交集可达。随后IM至6048.2或5991.4，对应目标或止损。IM涨10、IF涨9也会净亏2400元。若没有回试直接走到177.3，按158.5假设进场的机会损失为18.8×200−1700，不把隔夜跳空算可得。反面是直接回到143.1会先亏4780元。再等到177.3才追，只剩80元。**净赚至少等于计划净亏的上限是149.3**，即两端中点减8.5。成本多400元，上限147.3。若只给午后高，原成本下上限144.85，收复后已没有空间。这是最脆弱假设，小幅优势不足以接第二次。两态门槛不预测胜率，午休跳空或提前平仓另计。

按结算名义合计237.742万元，[IM费率样本](https://fee.suiqierdong.com/cffex/im/)及IF参数所列12%仅供比照，保守按双边毛额14%假设占33.28万元，不预支组合减免。IM名义多约3.1万元，波动敏感度也不相等。价差跳低50点亏11700元。按双腿反向各动10%、第二天各再动10%的假设，参考一日损失约23.94万元、两日约47.69万元含成本，实际涨跌停及调保依届时结算和规则。锁板时可能追保、无法日内离场，单腿风险高于表中计划。

单买IM计划按6019至6077.8或午后低5992、往返800元，净赚10960或亏6200，实际两端可能越过。它可在大盘共振上行时胜出，但本次更有依据的是风格修复。空仓两端均为零。

## 2. 市场内部发生了什么

**中证1000今天赢在参与面，但把起点提前一天，胜负就反过来。** 12月24日中证1000有58.8%成分上涨，领先沪深300约11.13个百分点。按24日名单逐只复合[23日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/stock_daily/trade_date=2026-12-23/part-a25d5872c14bd86ca26f.parquet)和[24日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/stock_daily/trade_date=2026-12-24/part-ebcb9bbeed3318d3af72.parquet)收益，两日累计收益为正的只有240/1000，沪深300为93/300，中证1000反落后7个百分点。中证1000昨天跌的853只，今天525只反弹，其中仅142只收复失地并录得正收益。

下表取[24日指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/index_daily/trade_date=2026-12-24/part-fbeaa4e0ae6144c75a5a.parquet)和[同日广度](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/market_breadth/trade_date=2026-12-24/part-d5434910042db23b2ee1.parquet)。日涨跌对前收，五日对[17日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/index_daily/trade_date=2026-12-17/part-05744a7f42301cf2842c.parquet)，上涨股成交占比以有效收益股票成交额为分母。指数、广度及逐股行情分别取至北京时间15:47:57、15:48:10、15:48:26。

| 指数或范围 | 收盘点位 | 当日 | 五日 | 上涨／有效 | 个股中位数 | 上涨股成交占比 |
|---|---:|---:|---:|---:|---:|---:|
| 上证50 | 2759.22 | −0.20% | −0.47% | 19/50 | −0.23% | 46.02% |
| 沪深300 | 3929.50 | +0.001% | −1.58% | 143/300 | 0.00% | 55.65% |
| 中证500 | 6411.65 | +0.55% | −1.91% | 241/499 | 0.00% | 62.41% |
| 中证1000 | 6064.37 | +1.17% | −2.24% | 588/1000 | +0.38% | 75.82% |
| 科创50 | 1263.06 | +1.35% | −5.75% | 42/50 | +1.58% | 77.72% |
| 全A | — | — | — | 2943/5573 | +0.15% | 64.12% |

[23日全A](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/market_breadth/trade_date=2026-12-23/part-6d4708d26001555ba754.parquet)只有717/5575上涨。24日成交12058.11亿元，下降8.58%，站上20日均线的占比从35.95%降至34.52%（分母5552、5550）。中证1000减沪深300的累计收益差，按1、3、5、20、60日分别为+1.17、−1.66、−0.66、+8.88、−8.69个百分点。当天若要表达这轮反弹，中证1000比沪深300贴切。把它延伸为持续数周的小盘优势，起点选择影响太大。

**换名单，结论有多大变化？** 取[12月11日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)的成分标记按代码求交，后者与24日一致。固定24日行情和交易过滤，每格依次为上涨家数／有效家数、上涨股成交额／有效总额（亿元）及其占比。只测参与面，未按指数权重重建历史收益。

| 指数（调出／新入） | 旧名单 | 共同留样 | 新名单 |
|---|---|---|---|
| 上证50（5／5） | 19/50，352/789，44.63% | 16/45，338/766，44.10% | 19/50，401/872，46.02% |
| 沪深300（30／30） | 144/300，1525/2860，53.32% | 125/270，1442/2750，52.46% | 143/300，1731/3110，55.65% |
| 中证500（50／50） | 239/499，1397/2152，64.94% | 210/449，1073/1718，62.43% | 241/499，1223/1959，62.41% |
| 中证1000（100／100） | 590/1000，1868/2488，75.09% | 525/900，1706/2216，76.99% | 588/1000，1903/2510，75.82% |

金额取整前计算比例。中证1000三种口径两项都居首。中证500对沪深300的上涨率差却从−0.10变为+0.63个百分点，不能据此把中证500排在前面。再按当日正总市值排序，最小1000只里386/996上涨，最大300只为150/300。前者与中证1000交集为零，后者与沪深300重合258只，微盘股仍弱。[市值组与成分交集](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/radar_screen.json)

**个股分化。** [数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/radar_stock_candidates.json)。5584个证券代码无重复，剔除11只停牌，其余均有正成交额和有效收益，2943涨、2383跌、247平。市值均可比，362只缺申万一级行业，双重可比5211只。五日复合收益（18日至24日）有效5569只，成交额相对此前五日均值（17日至23日）有效5568只。两项历史齐备、双重可比且当日成交至少1亿元的2160只中，相对行业及总市值五分位两组中位数同日均超出至少5个百分点的195只，均落后至少5个百分点的52只。

各取成交额最大一只。[688017 绿的谐波](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/stock_rows/07.csv#L435)涨13.53%，高于机械设备和同市值组12.38、13.40个百分点，成交为前五日均值2.08倍。[000158 常山北明](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/stock_rows/01.csv#L59)跌5.05%，落后计算机和同市值组6.28、5.18个百分点，成交仅0.93倍，五日仍涨0.16%。两者都在最大市值五分位，一个放量领涨，一个在行业走强时回落。行业强弱只能解释一部分涨跌，单日异常还不足以判断盈利预期变化。

## 3. 最值得分辨的两种解释

**我更倾向于制造和科技股集中修复。最强的竞争解释是中证1000已经开始跨行业走强。** 后者若成立，拿掉领涨行业后，应有更多成分股跟上成交活跃股的涨势。

[申万一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/sector_rotation/trade_date=2026-12-24/part-749c3a66e60a495a72bc.parquet)31个全有收益，10涨21跌。机械设备、汽车、计算机、电子分别涨2.42%、2.26%、1.61%、1.11%，是仅有的四个涨幅超过1%的行业，[前一日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/sector_rotation/trade_date=2026-12-23/part-95376cfd62b68eda40e3.parquet)全跌。电子五日仍跌6.58%，煤炭则由昨日涨0.65%转为跌1.65%。行业数据取至15:48:28，缺收益的一行为二级林业，换手率未报，均不影响一级涨跌比较。

用[当日逐股行业、涨幅与成交额](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/stock_daily/trade_date=2026-12-24/part-ebcb9bbeed3318d3af72.parquet)把这四个行业单独拿出。行业已知的其余股票仅1471/3549上涨，即使把行业缺失者都放入其余组，也只有1697/3911上涨。中证1000在四行业内有270/323上涨，行业外只有**318/677（46.97%）**，但这318只已占组内成交的60.87%。沪深300行业外为76/212（35.85%），上涨股成交占40.41%。再限于调样留存股，中证1000行业外仍是290/623上涨、成交占61.70%。按两指数都有成分的25个一级行业逐行比，中证1000有19个行业的上涨率更高，1个持平。相对优势覆盖面广，绝对上涨仍靠四个行业拉过半数线。这是保留反弹可能、同时压低持续性判断的关键。

### 资金能证明到哪一天

[24日ETF](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/etf_flow/trade_date=2026-12-24/part-60570014292334a5486c.parquet)截至15:49:17，份额和净值虽有值，源日确认0/35。[24日两融](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/margin_financing/trade_date=2026-12-24/part-5814dc70fe152df38894.parquet)截至15:48:10，沪、深、北融资余额匹配分别为0/1681、0/1860、0/357，独立市场两融行也待披露。今天的成交分布不能确认新增资金。

[摘要](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/chat/radar_screen.json)对23日的上期样本列可用0只，但历史分区显示35只完整。按[22日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/etf_flow/trade_date=2026-12-22/part-b92adfdd4ca87458bc08.parquet)、[23日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/etf_flow/trade_date=2026-12-23/part-6d2c8c6874ca4e734798.parquet)同代码份额差（份）乘23日净值（元／份）重算，35只均与原件一致，23日输入在本批的最后取得时间为24日15:47:11。折算比例未填，事件标记均为空，复权与原始净值之比两日未变。下表仅作23日申赎估算，集中度分母为组内各只估算额绝对值之和。

| 跟踪指数（各5只） | 净额，亿元 | 最大单只及净额，亿元 | 集中度 | 剔除后，亿元 |
|---|---:|---:|---:|---:|
| 上证50 | +4.86 | 510050 +4.78 | 98.4% | +0.08 |
| 沪深300 | +133.67 | 510310 +145.79 | 92.2% | −12.12 |
| 中证A500 | +0.83 | 563360 −1.77 | 35.1% | +2.60 |
| 科创50 | +4.30 | 588080 +10.09 | 59.8% | −5.79 |
| 中证1000 | −13.84 | 512100 −14.38 | 78.9% | +0.54 |
| 中证500 | +28.82 | 512500 +34.91 | 84.9% | −6.09 |
| 创业板指 | +10.71 | 159915 +6.12 | 57.2% | +4.59 |
| 合计35只 | +169.36 | 510310 +145.79 | 57.2% | +23.57 |

沪深300和中证1000各剔掉一只，净额同时变号。不能据此判定投资者普遍从中小盘换到大盘。[23日融资汇总与独立EDB行](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/margin_financing/trade_date=2026-12-23/part-0091b2cd4d454a43cc4c.parquet)最后取至24日15:47:21，3898家融资余额20465.80亿元，买入减偿还−99.16亿元。与[22日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/margin_financing/trade_date=2026-12-22/part-cc0f69e8ec89e0cd23d1.parquet)共同的3897家余额减少99.63亿元，两种口径相差约0.47亿元，几乎全因[301639在23日新增披露](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/stock_daily/trade_date=2026-12-23/part-a25d5872c14bd86ca26f.parquet)。独立EDB市场两融余额由22231.30降至22142.73亿元，含融券且覆盖不同。昨天杠杆收缩，今天是否转为买入尚无从确认。

### 期货减仓，期权仍在给下跌风险定价

[24日期指](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)与[23日同合约](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet)按手比较，四个月份均未换代码。[24日基差](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_basis_spread/trade_date=2026-12-24/part-2eafcbd770039b63c814.parquet)按期货减现货收盘算点数，对照[23日](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/futures_basis_spread/trade_date=2026-12-23/part-2421977702de99c022da.parquet)。24日数据取至15:48:35。

| 期指 | 2701收盘 | 2701基差，昨→今 | 2701、02、03、06各月持仓变化（手） | 合计 |
|---|---:|---:|---|---:|
| IH | 2742.6 | −11.23→−16.62 | +409、+617、−476、+783 | +1333 |
| IF | 3907.0 | −18.25→−22.50 | −2290、+118、−3279、+938 | −4513 |
| IC | 6368.6 | −41.10→−43.05 | −2800、−470、−7501、−406 | −11177 |
| IM | 6019.0 | −39.94→−45.37 | −6946、−479、−16746、−2448 | −26619 |

IM四个月份合计从505774手减至479155手，没有另一月份净增加来抵销。近月涨64.6点，现货涨70.03点，贴水反而扩大。空头回补可能参与，但若它主导涨势，期货相对现货偏弱就难解释。[最近有效会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/cffex_member_positions/trade_date=2026-12-23/part-c7686ef7c03a07ec857d.parquet)只到23日17:02，覆盖四品种1、3、6月。IM2701多、空各前20席分别增2894、1827手，两榜重合14席。[24日无有效榜单](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/manifest.json)，不能把昨天席位变化当作今天谁在平仓的证据。

[2027年1月15日到期期权](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/analysis/option_expiries/trade_date=2026-12-24/part-ad5cadb6a6ba5956996f.parquet)距到期22天，取[24日Wind逐腿数据](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/options_surface/trade_date=2026-12-24/part-c86f63d72edcb6f721c2.parquet)至15:49:39。平值取距现货最近且双腿有效的执行价，认购、认沽年化隐波取均值。两翼取Delta接近±0.25的合约，本次要求各偏离不超过0.05，风险逆转为购减沽，负值表示沽更贵。

| 对应期指／期权 | 有效隐波／合约 | 平值行权价及隐波 | 购／沽行权价 | 实际Delta | 购减沽，百分点 |
|---|---:|---|---|---|---:|
| IH／HO | 27/32 | 2750，10.61% | 2800/2700 | +0.2401/−0.2712 | +0.01 |
| IF／IO | 41/46 | 3950，14.855% | 4000/3800 | +0.2769/−0.2260 | −0.49 |
| IM／MO | 53/54 | 6100，28.59% | 6300/5700 | +0.2693/−0.2346 | −4.19 |

IC没有表内同标的期权。与[23日期限表](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/analysis/option_expiries/trade_date=2026-12-23/part-f4952ff721204bc316a4.parquet)及[逐腿报价](https://github.com/farfromexact/China-Equity-Engine/blob/e652cfb4a42960bf6765eb866e72002cbb5dc14d/data/options_surface/trade_date=2026-12-23/part-53843192d78b4ffb01e2.parquet)对照，MO有效隐波从54条降到53条，平值从6000移到6100，滚动平值30.56%降至28.59%，固定6100也从30.01%下降。滚动两翼昨天为6300购和5600沽（Delta +0.2438和−0.2265），今天沽换成5700，购减沽看似从−4.46收窄至−4.19。固定今天的6300购和5700沽，昨天Delta为+0.2438和−0.2871，实际从−3.52扩大到−4.19。两种方法对变化给出相反信号，只保留当下沽翼相对贵的判断。近月三组均无有效双边盘口，隐波不能证明可成交价格或明日方向。

## 4. 下一次怎么验证

**12月25日收盘只看这677只里有多少上涨。** 固定24日中证1000代码和行业分类，剔除机械设备、汽车、计算机和电子。用25日对前收涨幅，去掉停牌、无正成交额或收益无效的股票，平盘计入分母。若有效样本中上涨过半（全数有效时至少339只）就推翻“多数上涨仍依赖四个行业”的判断，改为反弹开始扩散。半数是本次识别多数参与的标准，没有经回测证明能预测收益。

若指数续涨、家数不过半，维持集中修复判断。若家数过半但指数转跌，承认参与扩大，同时留意权重股可能造成的拖累。若数据缺失足以改变过半结论，暂不改判。该项仅用于盘后检验，不触发开仓或加仓，也不能按已经过去的收盘价成交。
