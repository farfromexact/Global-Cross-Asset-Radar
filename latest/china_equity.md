# A 股收盘 Radar｜放量股涨了，昨天的赢家却没跟上

**交易日：2026 年 12 月 17 日｜信息截点：2026 年 12 月 17 日 19:44（北京时间）**。数据版本：[权益仓 5feb58e](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/chat/radar_manifest.json)、[商品仓 daccc13](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/radar_manifest.json)。除另标外是 17 日内地日盘，逐股行情最后补齐于 18:24:32。

## 1. 市场判断

**今天放量股很强，但昨天按同一规则找出的放量股，今天反而落后。** 17 日相对自己此前五个交易日均额放大至少 1.5 倍的 484 只，382 只涨，上涨股占组内成交额 **82.94%**。16 日同样选出 440 只，冻结后到 17 日仅 195 只涨，上涨股占其 17 日成交额 **48.24%**，反落后固定的昨日未放量组 **5.05 个百分点**。这张地图很适合解释今日交易在谁身上发生，不够支撑隔日追买。[逐股筛选和行索引](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/chat/radar_stock_candidates.json)；[16 日逐股原件](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/stock_daily/trade_date=2026-12-16/part-68dd7873cff080cf2df3.parquet)；[17 日逐股原件](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/stock_daily/trade_date=2026-12-17/part-06568ebabf549eefbafc.parquet)。

**行动：不建宽基、风格配对或个股仓。** 一至五个交易日的基准是个股轮动强于宽基趋势，信心有限，不是判断指数一定下跌。成交和涨跌聚集能确认，当天的 ETF 净申赎和全市场融资净流入不能确认。如果对领涨股里的东山精密感兴趣，值得研究是否应该比较更便宜的 H 股，而不是追 A 股；真正的催化是交付与现金回收，不是 A/H 溢价本身。

## 2. 市场内部发生了什么

| 12 月 17 日收盘 | 点位 | 1／5／20 日收益（%） | 上涨／有效家数 | 上涨股占组内成交 |
|---|---:|---:|---:|---:|
| 上证50 | 2772.24 | −0.19／−1.79／−0.04 | 20／50 | 41.27% |
| 沪深300 | 3992.54 | −0.07／−0.61／+0.19 | 109／300 | 52.99% |
| 中证500 | 6536.21 | −0.39／−0.38／+4.55 | 141／499 | 39.82% |
| 中证1000 | 6203.24 | +0.17／+0.24／+4.45 | 381／1000 | 53.09% |
| 全 A | 收益中位数 0.00% | — | 2726／5577 | 52.46% |
| 市值最小 1000 只 | 收益中位数 +0.28% | — | 588／998 | 57.85% |

[指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/index_daily/trade_date=2026-12-17/part-05744a7f42301cf2842c.parquet)；[广度与成交](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/market_breadth/trade_date=2026-12-17/part-9cfa4687869a92f1a5ce.parquet)。全 A 5,582 只剔除停牌 5 只，2,615 跌、236 平；成交 13,604.15 亿元，低于 [16 日](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/market_breadth/trade_date=2026-12-16/part-2cc7ad7fcbd3d4a799e7.parquet)的 14,107.79 亿元。申万一级指数 8/31 上涨，通信 +1.53%、电子 +0.48%、计算机 +0.32%；三行业分别 88/122、297/495、233/335 只个股上涨，行业指数不等于组内中位数。[行业原件](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/sector_rotation/trade_date=2026-12-17/part-2ea7f7945841605446c8.parquet)。17 日指数值取 Wind 原分区；未获编制方同日点位的独立证实。

**最小市值不是中证1000。** 最小千股与中证1000零交集，成交只占全 A 2.07%。固定17日行情，按[11 日调样前名单](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和17日名单对照：300 留样/新入/剔除 270/30/30，1000 为900/100/100。按旧名单，300／1000 上涨股成交额占比 53.12%／52.32%；只看留样 53.90%／51.98%；新名单才反转为52.99%／53.09%。保留新名单而改用16日成交额为固定权重又回到49.36%／44.74%。同样去掉今天放量股，1000其余937只的上涨股成交46.65%，300其余289只47.63%。所以点位的相对收益是真的，换成 IM 多、IF 空却未必买到了当日最强的那组股票。

**公司线索不是指数信号。** 数据仓全量筛选，本轮核对原始行。筛选可比2,247只，要求有五日收益与交易比较、当日成交至少1亿元，且对行业和市值组五日中位数同向偏离至少5个百分点，正向131、负向37；代表各方向成交额最大者。[东山精密 002384.SZ 原始第200行](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/chat/stock_rows/02.csv#L200)：81.84元，当日+6.12%、五日+9.96%、相对行业与市值组中位数+9.78/+10.39个百分点，成交137.71亿元、2.01倍均额。[常山北明 000158.SZ 原始第59行](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/chat/stock_rows/01.csv#L59)：18.40元，当日−9.76%、五日−27.56%、相对两组−25.89/−27.13个百分点，成交76.98亿元、0.86倍。其[三季报](https://disc.static.szse.cn/disc/disk03/finalpage/2026-10-28/8a1fd727-6ae7-419a-8418-6204c4f018dd.PDF#page=2)前三季收入53.07亿、归母−1.55亿、扣非−1.67亿，经营现金流−17.55亿（上年−10.77亿，公司归因为预收订单款减少）；公司的走弱不代表整个计算机行业走弱，也不是追空理由。

## 3. 最值得分辨的两种解释

**交易兴趣在扩散，还是每天重新选一批强股？** 当天的强势统计不全靠少数光通讯股。1.5 倍放量组与其余组上涨股成交额82.94%／46.41%；改用此前五日均额权重仍为82.00%／42.44%；剔除当日涨跌停75只仍82.07%／46.06%。再同时去电子、通信、计算机和今日成交前20，保留高量组280／371上涨、上涨成交75.84%，低量组1827／4247、39.18%。反例是最小市值五分位，放量110只、65只涨、上涨成交58.48%，还低于未放量组59.78%。这些都是当日排序，不能预测盘后。[逐股筛选及 CSV](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/chat/radar_stock_candidates.json)。

固定 16 日高量股 440 只，昨日 314 涨、上涨成交81.49%；到 17 日195涨、上涨成交48.24%，对照53.29%。冻结16日成交权重，高低量是40.79%／47.10%；五个昨日市值组四个落后，排电子通信计算机仍42.19%／45.50%。昨日440只仅160只继续放量，今日484只里的324只原属未放量组。因此基准解释是活跃与价格共同发生，不是旧名单把行情带进了下一天。只有一次观测，不当成功率。[同提交 9、10、11、14、15、16、17 日逐股原件清单](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/manifest.json)。

**衍生品与资金并未给趋势新增独立证据。** [期指原分区](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/futures_daily/trade_date=2026-12-17/part-a7c6d05d2c7bb42df15d.parquet)与[商品仓 Wind 原分片](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/index_derivatives/part-001.json)核 16 个合约，收、结、昨结、量、仓同值，同源不能算两票。IM2612 收6210、结6218.4、量111342手、仓74782手，日减58631手；另三月增27958手，合计减30673手。IM2701 收6169.8、基差−33.44点，较同月前一日 −43.14改善9.70点；IM2703 收6063.2、−140.04点。部分移仓可证，不判谁增空或谁净买。[17 日 ETF 35只](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/etf_flow/trade_date=2026-12-17/part-dbd15c18087e8e334968.parquet)没有可确认估算净申赎，[两融](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/margin_financing/trade_date=2026-12-17/part-aea0639137639d17fc32.parquet)亦待披露。16 日[中证1000 ETF五只样本](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/etf_flow/trade_date=2026-12-16/part-69e6c14fff3a363e11b5.parquet)估算净申购+70.17亿元，最大560010占绝对额56.2%，剔除仍+30.72亿元，是昨天不是今天。

[权益期权原件](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/options_surface/trade_date=2026-12-17/part-171e1493729d1cf6af5e.parquet)与[商品仓逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/index_derivatives/part-003.json)同合约：K6200 MO2612 认购/认沽49.2/42.4点，MO2701 190.8/226.8点。逐腿平均 Wind IV 28.74%→29.41%，商品 B76 收盘口径 35.28%→30.01%，同价不同年化口径，不拼接做信号。Wind 近月标准25Δ双翼不齐；[1月期限原件](https://github.com/farfromexact/China-Equity-Engine/blob/5feb58eb90ba487a6b487e3d8532302277dbb1f4/data/analysis/option_expiries/trade_date=2026-12-17/part-00863a1a7bbad7eaad19.parquet)认购/认沽配对 +0.2763/−0.2406，认购减认沽−3.12个百分点，不预告现货必跌。

**东山精密研究的是增长何时变成回款，不是框架协议值多少钱。** A 股收81.84元/+6.12%，[H 股经纪16:15更新按盘](https://content.etnet.com.hk/content/cpyrevamp/sc/stock_quote.php?code=02384)75.05港元/+1.42%，按[外汇局当日中间价](https://www.safe.gov.cn/AppStructured/hlw/RMBQuery.do?eqid=f13f9bf30005a0070000000264584807)0.85635折约64.27元，A/H参考溢价27.34%；不是同步收盘。[另一经纪同页约10:13相差6秒](https://www.laohu8.com/m/hq/s/02384/) A81.90元、H77.30港元，对应23.72%；较昨日异步尾端21.74%的扩张并不证明H股反应不足。若只恢复昨天的溢价，A不动时H可涨至约78.50港元，H不动时A可跌至约78.24元；只买H不会因第二条路径得利。无同步盘口、借券、可成交汇率和强制收敛，不是套利。

最该看的[吴中框架协议](https://static.cninfo.com.cn/finalpage/2026-12-09/1225714945.PDF#page=2)是 12/8签、12/9披露，不是今天新签。约51亿元涵盖不同项目和有他方参与的基金，非客户订单，可改、缓、终止，公告不预计重大影响当年财务。[三季报](https://disc.static.szse.cn/disc/disk03/finalpage/2026-10-31/6ed35d73-e45e-4a3d-bfc3-142a12b4f7d4.PDF#page=3)前三季收入453.79亿元、+67.63%含并表；毛利率13.79%→21.28%，归母52.89亿、扣非45.79亿。经营现金29.46→35.15亿，但[购建长期资产](https://disc.static.szse.cn/disc/disk03/finalpage/2026-10-31/6ed35d73-e45e-4a3d-bfc3-142a12b4f7d4.PDF#page=11)33.78→88.18亿，简单现金差−4.32→−53.03亿（不扣并购），存货增34.38亿，财务费用0.73→8.24亿。可能只是兑现前的扩产；改变判断要看签约、交付、回款，而不是意向书。等证实可能错过补涨，也可能避免把 A 股情绪溢价错当 H 股绝对收益。

## 4. 下一次怎么验证

12 月18日内地收盘只验一次**名单留存**：冻结17日剔电子、通信、计算机和全 A 成交前20后的371只高量与4247只低量，用17日各自成交额为固定权重，不按18日重选。高量组当日上涨股票应占其固定成交权重**过半、且高于对照**；把停牌、不匹配、有效覆盖报出来。若只有重新挑出的名单强，或缺数据使结果混合，维持日内轮动判断。50%只是验证阈值，不是回测阈值；即便通过，先看实际指数成分参与和成本，不自动建仓。

下一现金日盘12/18 09:30；[2612现金交割安排](https://www.gjqh.com.cn/ws-2003417-c0002_2-cn/news_95622.shtml)的交割结算取最后两小时标的指数均价，不取15:00单点。[日银预告](https://www.boj.or.jp/about/calendar)12/18记者会为北京时间14:30，在计算窗口内。即便下午现货方向判断正确，均价工具也可能不兑现。用于验证的权益收盘晚于既有下单时点，绝不能以此前到期合约或已知收价证明成交。
