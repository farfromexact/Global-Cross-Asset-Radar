# 全球跨资产 Radar｜美债曲线变陡，真正值得等的却是棉花反弹

北京时间信息截点 2026-12-25 16:38｜研究 v27，收件规则 v26。China-Equity-Engine [829da495c419dbd1eb55c688723b79f736f6e917](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json) 16:11:46、China-Commodities-Engine [4b67faf012c9b8ccdded8b4454733f35182680b2](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/radar_screen.json) 16:15:28。外部资料于北京当日16:40至17:07查阅，只使用截点前已公开的观测。下文未特别标明的交易时刻均为北京时间。

## 1. 结论

**继续空仓。今晚只考虑在反弹失败后卖一手郑棉2027年5月 CF705，最晚周一14:55退出。** 供给压力有[加工快、销售慢的实物证据](https://scs.moa.gov.cn/jcyj/202612/t20261210_6490149.htm)，但[日收14555元/吨](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-008.json)已近最低。最容易漏掉的是直接再跌100元，按一手扣成本只赚425元，反弹回前夜末值则亏2075元。宁可错过这一段。确信中等，关键是棉纱能否消化反弹的原料成本。预计往返总成本超过100元/手即放弃。

【C1｜触发12月25日21:00起CF705先成交至14810或以上，首次回落到14810下方后首组同步盘口中CF买一14795至14805且CY705卖一不高于20375；撤销自21:00至入场前CF触及14555及以下或14955及以上、首测不符或缺同步、22:55仍未成交任一项】

## 2. 全球仪表盘

**美国短端实际利率和长端同升。名义曲线变陡，不能全归给长债供给。** 12月24日纽约收盘收益率由[InsiderFinance的财政部数据转录](https://www.insiderfinance.io/treasury-yields)和[Darvas同期表](https://darvas.app/macro/treasury-yields)核对，两者同源。财政部动态表未能直接展开，17日基准另用[美联储12月23日H.15](https://www.federalreserve.gov/releases/h15/)核对。名义2年及10年亦与[Wind 24日原件](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)相同。

| 美国利率 | 24日，% | 对23日，bp | 对17日，bp | 解读 |
|---|---:|---:|---:|---|
| 2年 / 5年 | 4.85 / 4.86 | −1 / −1 | +4 / +4 | 政策敏感端高位 |
| 10年 / 30年 | 5.04 / 5.43 | +1 / +1 | +5 / +5 | 30减2为58bp，日+2、周+1 |
| 5 / 10 / 30年实际 | 2.70 / 2.87 / 3.27 | +1 / +1 / +1 | −1 / +1 / +3 | 真实融资成本没有随股市反弹回落 |
| 同期限通胀补偿 | 2.16 / 2.17 / 2.16 | −2 / 0 / 0 | +5 / +4 / +2 | 名义减实际，含流动性及风险溢价 |

海外日线使用[24日当地收盘或连续合约，25日16:09取得](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)，日、周分别对上次及五次观测前。欧元和日元用欧洲央行参考汇率，不能与纽约收盘作同步套利。标普用Wind，路透报7430.92，差0.01点，[指数商页面](https://www.spglobal.com/spdji/en/indices/equity/sp-500/)未取得同日静态值，差异不影响判断。

| 市场 | 最新值 | 日 / 周变化 | 证据与含义 |
|---|---:|---:|---|
| 美元指数 / 美元兑离岸人民币 | 106.1144 / 6.6809 | −0.20% / +0.05%，−0.42% / −0.48% | 离岸人民币偏强，削弱外部美元挤兑解释 |
| [欧元兑美元](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html) / [交叉美元兑日元](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-jpy.en.html) | 1.0695 / 161.95 | +0.16% / −0.15%，+0.12% / +0.47% | 欧元兑日元173.21除以欧元兑美元，日元仍弱 |
| 标普500 / [纳指100](https://fred.stlouisfed.org/series/NASDAQ100) | 7430.93 / 28003.51 | +0.71% / +3.26%，+0.50% / +2.18% | [路透24日](https://www.reuters.com/world/china/us-stock-futures-edge-higher-us-china-trade-truce-lifts-sentiment-2026-12-24/)报纽交所上涨与下跌股比3.97，但74家新高对77家新低 |
| [日经225，25日东京收盘](https://indexes.nikkei.co.jp/en/nkave/index/profile?idx=nk225) | 60245.04 | 日−0.61% | 亚洲未同步上涨 |
| [VIX](https://www.cboe.com/tradable-products/vix) / [MOVE二手转录](https://orbitalmacro.com/indicators/move-index) | 14.82 / 82.73 | VIX日−0.86、周−5.56点，MOVE日−2.32点 | 股票、债券隐含波动均降，无法识别杠杆净方向 |
| [美国高收益债OAS](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) | 23日355bp | 日−3，较17日−16bp | 信用改善早一个源日，未用来推算24日 |
| COMEX金 / NYMEX油，Wind连续 | 3651.5美元/盎司，80.63美元/桶 | +0.28% / −1.69%，−0.68% / −0.67% | 连续价格只比较背景，期货结算另列 |

中国25日15:00，[现货](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-25/part-aaeb32b1aa31691f9796.parquet)与[期货收盘减现货](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_basis_spread/trade_date=2026-12-25/part-33d4c579ff0fb71ad3d6.parquet)，下表均用2027年1月合约。期权列为[1月15日到期Wind有效购沽均值、购减沽25Δ偏斜](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet)，单位%及百分点。四组16个合约的收盘、结算、成交和持仓与[商品仓期指明细](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/index_derivatives/part-001.json)逐项相同，同源只计一次。

| 指数 | 收盘 | 现货1 / 3 / 5 / 20日，% | 期货收盘 / 基差，点 | 平值IV / 偏斜 |
|---|---:|---|---|---|
| 上证50 | 2751.70 | −0.27 / −0.49 / −1.11 / −2.93 | IH2701 2742 / −9.70 | HO 10.61 / −0.31 |
| 沪深300 | 3902.84 | −0.68 / −1.36 / −2.20 / −3.94 | IF2701 3885 / −17.84 | IO 14.71 / −0.61 |
| 中证500 | 6317.77 | −1.46 / −2.58 / −2.47 / +0.07 | IC2701 6287.8 / −29.97 | 无同标的中金所期权 |
| 中证1000 | 5930.48 | −2.21 / −3.30 / −3.26 / −0.88 | IM2701 5904.8 / −25.68 | MO 30.19 / −5.05 |

[国债期货25日收盘，16:15取得](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/treasury_futures/part-001.json)中，2027年3月TS、TF、T、TL依次102.790、107.050、110.450、119.260，较昨结分别−0.030、−0.040、−0.065、−0.220净价点。四者减仓4870、5600、8594、4285手。净价变动不能当作收益率变动，缺最便宜可交割券与DV01，不给中性手数。

**长债没有抵消今天的小盘股损失。** 统一按24日至25日结算，[IM2701](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)由6023.0到5909.6，[每点200元](https://futures.cmschina.com/plat_files/upload/png_upload/20240311/202403111710135189153.pdf)，一手多头亏22680元。TL2703从119.480到119.210，每点1万元，一手多头另亏2700元。合计毛损25380元。两者结算取样时段有差异，一天同跌不够推算长期相关性。

[回购25日09:16取得，实际源日24日](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/funding/part-001.json)，隔夜/7天/14天年化百分数依次为存款类银行间DR 1.2125/1.2473/1.3092，银行间R 1.2548/1.3384/1.4769，上交所GC 1.350/1.455/1.400，深交所R 1.320/1.435/1.385。DR007日降0.89bp，GC007升8bp，无三期限全同预警。跨年分层与股票下跌并存，前日资金价不能证明今天全面紧缩。

## 3. 当前定价与关键分歧

**第一，卖长债是在押注什么。** 30减5年名义利差57bp，日增2bp，实际利差也是57bp但日变为零。全部日陡化来自5年通胀补偿少2bp。相对一周前，名义仅陡1bp，实际陡4bp，通胀补偿斜率抵消3bp。期限溢价没有从这三条曲线中被单独识别。[美联储12月9日](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)加息25bp至4%至4.25%，[预测表](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)中2027年底政策利率中位4.6%。两年比当下中点高72.5bp，不能直接除以25算加息次数。若下周5年拍卖弱、中端补跌，名义曲线可能迅速回平。若拍后两条30减5年利差都超过57bp，才重新评估做陡。

[欧洲央行12月17日决议](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261217~97b834c192.en.html?date=20261217)将存款利率调到2.75%，[日本银行18日](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf)隔夜目标约1.5%。相对美国中点的137.5、262.5bp利差解释了美元持有收益的方向，实际远期还要计基差和展期。美元日跌、人民币走强、美股上涨、A股普跌且国债期货也跌，说明用全球避险一个因素解释中国盘面会漏掉国内结构。更有区分力的是小盘弱势能否在外部风险正常时继续扩大。

**第二，能源有没有把运输风险传给长端。** [路透12月24日结算报道](https://www.reuters.com/business/energy/oil-prices-drop-supply-fears-recede-after-trump-rules-out-immediate-iran-action-2026-12-24/)布伦特90.80美元、WTI 80.93美元，分别日变+0.15、−0.36美元。WTI与Wind连续差0.30美元，保留口径差异。两油种相差9.87美元，跨油种差不能代替期限结构。阿曼附近油轮遇袭增加尾部风险，但[国内SC结算](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-005.json)次近2减3月由5.6缩到4.2元，3减4月由6.4缩到4.9元。1月只成交33手。

[EIA 12月23日库存](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_NUS_W.htm)截至18日，不含战略储备的石油总库存减435.1万桶，单是丙烷与丙烯就减620.6万桶，剔除后其余反增185.5万桶。商业原油、汽油和馏分油分别增加82.8、87.7、166.1万桶。[加工量1748.3万桶/日，利用率98.2%](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm)，[22日美湾裂解毛差21.28美元，日跌2.4%](https://www.eia.gov/TodayinEnergy/prices.php)。高开工下三项合计日均还累48.1万桶。若装船实减、非交割月升水放大并出现成品油去库，才有理由把运输风险上调为持续通胀冲击。

## 4. 统一机会榜

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| C1 | CF705 空1 | CF705=14555元/吨×5@2026-12-25 15:00收盘 | 至12月28日14:55 | 17/13/12/9/8=59 | 商品2层/中 | 待触发 | 【C1｜触发12月25日21:00起CF705先成交至14810或以上，首次回落到14810下方后首组同步盘口中CF买一14795至14805且CY705卖一不高于20375；撤销自21:00至入场前CF触及14555及以下或14955及以上、首测不符或缺同步、22:55仍未成交任一项】 |

只按条件价下沿14795元/吨、往返总成本不高于100元/手评分。逻辑17/25、赔率13/25、催化12/20、价格9/15、拥挤8/15。按14555追空后再回到同价只会亏掉成本，表中59分不适用于收盘价。商品全表[77个主力有22个收盘与结算反号](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/commodity_context.json)，郑棉两套均跌，全月持仓也增加。价量仓和需求是两层支持，仓单与新棉上市有重合。产业兑现可能偏慢，纱价回升能推翻加工假设，反弹失败也没有足够历史样本可换算胜率。

拿掉棉纺风险，今晚仍能交易的首要替代是多SC2702。近月升水收窄和成品油累库使我放弃追油。海外做陡面对中端供给，离岸美元与黄金也没有给中国小盘空头额外确认。日内IF与IM配对最早周一可做，海外证据降低直接裸空的排序。

## 5. 最多三张完整研究／交易卡

**供给利空与预期差必须分开。** [农业农村部12月10日月报](https://scs.moa.gov.cn/jcyj/202612/t20261210_6490149.htm)截至3日籽棉加工率同比高1.8个百分点，皮棉销售率低21个百分点。[国家统计局25日15:00](https://www.stats.gov.cn/sj/zxfb/202612/t20261225_1966157.html)公布产量658.4万吨，比该月报预测多10.4万吨。其他项不变，年度结余从17增至27.4万吨。但[当日上午期货日报引协会调查](https://qhweb.eastmoney.com/news/202612253964202841.html)高达726.3万吨，公告对采用高估产的卖方反而可能偏多。它也不能解释此前跌势。CF705持仓增103871手，各月合增98322手，[夜盘末14955](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/night/part-005.json)，日收14555，低14550，结14810。增仓无法识别套保者。

[23日新疆纺纱监测](https://futures.cngold.org/c/2026-12-24/c10964631.html)棉涨50、纱价不动、吨利润少57。[24日数据](https://qhweb.eastmoney.com/news/202612253964210550.html)到厂棉16082、纱22200、利润66.52，反推出每吨纱的局部结果为纱价−1.14×棉价−3800。[5月棉纱CY705和棉花收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-008.json)20135与14555代入为−257.70。纱回到结算20395，结果就变成+2.30。固定棉价14555，纱价上界20392.7，系数改1.15按相同现货利润重校为20377.43，按[棉纱跳点](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207153739419.pdf#page=1)向下取20375。这样即便棉价跌回目标位，只要纱价不升，简化加工结果也不会转正。该式只约束需求假设，不等于可交割利润。

**【C1】只做一次反弹失败，棉纱是验证项，不开第二腿。** 按第1章完整条件逐笔跟踪郑商所成交和一档行情。同步指回落成交后收到的第一对有效报价，同一交易所时间秒、先后可辨、各至少1手，缺一即放弃。若触发与撤销同时出现，优先撤销。按买一卖出棉花，用棉纱卖一限制高估下游压力的风险。只接受区间内实际成交，首测挂限价立即成交否则撤，无第二次测试。开仓前核合约有效条款、限幅与总摩擦，预计超过100元/手即放弃。截点时夜盘未开始，不能据日线高低点认定触发。

假定入场后以可买回价首次降至14555或以下止盈，升至14955或以上止损，剩余在12月28日14:55平掉。不加仓。14555是日收盘，比当日低点高一跳，14955是前夜末值，收复它会消除日盘继续下行的依据。回到结算14810后再次跌回下方，才说明反弹没站稳。若直接下行，放弃这段收益。

[郑商所1月9日细则第3、5、8、41至44条（转载）](https://np-newsimg.dfcfw.com/download/A2_cms_f_20260109172750723245?abc8233.pdf%3F=&direct=1#page=1)及[同日合约参数](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/contract_meta/part-010.json)对应5吨/手，5元/吨一跳即25元。[11月新细则](https://www.czce.com.cn/cn/content_file/flfg/zcjywgz/pzxz/2026/11/c0ca5eede9134d6281cf1f6205563e00.pdf#page=1)只适用2711及以后。[12月25日盘中费用表](https://www.quantcont.com/shouxufei/jiaoyisuo/CZCE)列7%保证金、开仓4.3元，按14810估算交易所占用约5184元，若按12%为8886元。往返按两跳50元，另留25元给手续费、加收与资金成本，不按零平今优惠下注。

| 一手做空，人民币 | 重测14555净收益 | 到14955计划净损 | 净盈亏比 / 二态保本率 | 到时仍为14810 | 跳回15115才平 |
|---|---:|---:|---:|---:|---:|
| 收盘参考14555 | −75 | 2075 | 目标不赚钱 | −1350 | −2875 |
| 条件下沿14795 | +1125 | 875 | 1.29 / 43.75% | −150 | −1675 |
| 条件上沿14805 | +1175 | 825 | 1.42 / 41.25% | −100 | −1625 |

按入价 E、成本 K，净利为5×(E−14555)−K，净损为5×(14955−E)+K。主观要求压力成本100元时至少1.2倍，则 E≥14793.18，按跳点为14795。跌回结算以下最多14805。例如棉纱最后成交维持20135、卖一20140，CF先到14810后首次回落成交14805，下一同步买一14800，按14800才是试空价。下沿压力净利1100、净损900，二态保本45%，成本升到150元比值降到1.11。保本率不预测胜率，平盘耗费75元。若误把日收盘当入价，只有跌至14345的额外情景才赚975元，承担2075元计划损失，二态门槛68.03%。

最可能漏掉的是夜盘不反弹就再跌100元/吨，约为今日545元振幅的18%。若恰能在14555先空，至14455净赚425元，代价是提前多扛1200至1250元计划损失。若先成交再遭挤仓，以今结连续上行6%、两次各6%作压力近似，按14795约亏4593、9303元。幅度按当日日内限价比例近似，未计交易所取整、扩板和追保。买不回时损失继续扩大，不留到5月交割。

**最强替代的代价。** 同样在周一14:55前退出，若[上海原油SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-005.json)按收盘568元一桶买一手，[乘数1000](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/contract_terms.json)。取昨结572.7作回补、今低563.6失效，往返400元则净赚4300或亏4800，平盘亏400，约0.90倍、保本52.75%。成本800元时0.75倍。若回补前先涨1元，少得1000元，跌3%则损约17440元。按同额计划损失折算，油需涨到至少574.6元才能追平棉花条件下沿1.29倍，当前没有装船证据支持。原油现价比直接追空棉花延伸至14345的0.47倍更好，二者都不及空仓。两笔不能简单叠加，运输中断会同时改变油和进口棉的成本。

## 6. 黄金专题

**金价更像高实际利率下的减仓与短线美元回落并存。** 美元金本周跌1.69%，十年实际率仅升1bp，不能把全部跌幅归给利率。美元日跌0.20%伴黄金日涨0.28%，但离岸人民币升值抵消部分折算收益。[世界黄金协会12月8日](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12?report=november2026)统计，11月实物黄金ETF减21吨至4254吨，按11月24日CFTC口径COMEX净多减89吨至471吨；[12月14日中国报告](https://www.gold.org/goldhub/gold-focus/2026/12/china-gold-market-update-strong-wholesale-demand-november)显示央行当月增20吨，中国ETF减8.5吨。中国ETF属于全球子集。买方结构分化，不能把11月官方需求当成本周的新增买盘。

[沪金AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-001.json)前收788.42、夜末784.62、收781.72、结783.96元/克，收跌0.85%而结涨0.44%。[1月25日到期黄金期权](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/options_SHFE_AU/part-001.json)784购沽IV约22.38%，[20日同月结算实现](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/market_state_latest.json)14.09%。824购和752沽Delta为+0.2209、−0.2718，购减沽−0.44个百分点。近端隐含较高无法推算三至六个月看涨价差的净支出。

若美元与实际率上行而金价仍走强，同时ETF转净申购，才会提高对避险需求的判断。届时优先核固定支出的看涨价差。[微型黄金期货](https://www.cmegroup.com/markets/microsuite/metals)每手10盎司，逆行100美元即亏1000美元，另有汇率风险。黄金加长债看涨会集中承担实际利率上行，卖空黄金则怕运输冲击和官方买盘。

以[12月24日美东13:00收盘332.44美元的黄金ETF GLD](https://stockanalysis.com/etf/gld/history/)作量级测试。假设未来三至六个月到期时涨5%，每份约349.06美元。若设想买335看涨、卖360看涨，到期内在价值仅14.06美元，较低行权价以下归零，360以上至多25美元。即便方向正确，含成本净支出高于14.06美元仍会亏钱。这个假设只给支付上限。未核到截点前同到期两腿双边价，也不能拿两个卖价相减，不计可成交收益。

## 7. AI专题

**最大的分歧是服务器买方在什么时间收回现金。** 下表用各自财年单季对上年同期，单位十亿美元。两家会计季度错一月，现金投入扣除口径也略异，不能相减当作产业净现金流。

| 公司及原件 | 收入 | 经营利润率 | 净利 | 经营现金 | 现金投入 | 扣除后 |
|---|---:|---:|---:|---:|---:|---:|
| [英伟达11月17日，季至10月25日](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm) | 57.006→115.844 | 63.2%→66.9% | 31.910→65.287 | 23.750→48.253 | 1.637→4.422 | 22.113→43.831 |
| [微软10月28日，季至9月30日](https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast) | 77.673→92.279 | 48.9%→49.8% | 27.747→36.629 | 45.057→58.000 | 19.394→39.367 | 25.663→18.633 |

英伟达现金投入含设备及无形资产。经营现金同比增加24.503，净利增33.377，应收与库存额外占用12.469和3.325，应付改善4.647，其余净增2.273。经营现金走强属实，转化仍受交货后回款约束。下一季指引收入130±3%、毛利率71%至72%，按中点毛利92.95，仍高于本季86.676。以71.5%计，收入要低于约121.23才让毛利环比下滑。指引已假设中国数据中心计算收入为零，不能就同一限制再扣一次。

微软只扣现金购建固定资产，不含新增融资租赁。经营现金多12.943却碰到现金购建多19.973，差额少7.030。维持当前支出，要使扣后现金回到上年同期，单季经营现金须65.030，较本期再高12.1%。OpenAI相关损益剔除后净利增幅从32%降至18%。Azure收入增48%，Microsoft 365商业云按报表增17%，软件变现兑现速度不相同。资本开支若先回落，现金改善会与上游订单放慢同时发生。

[博通12月9日](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-fourth-quarter-and-fiscal-year-2026)披露第四财季AI半导体收入22.3、下季预计26，不能全算成网络收入。英伟达的网络部署计划也要等交付。[ASML 10月14日](https://investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026)第三季收入117亿欧元、净利50亿欧元，是设备端已实现的结果。[Vertiv 10月27日](https://investors.vertiv.com/news/news-details/2026/Vertiv-Completes-Acquisition-of-UtilityInnovation-Group/default.aspx)以约14.5亿美元首付款收购电网接入与现场供电能力，另有最高11.5亿美元或有对价。电力交付滞后能让芯片收入、机房利用率与软件回款错开。

**现金表现占优的芯片龙头，股价反而落后。** [英伟达NVDA](https://stockanalysis.com/stocks/nvda/history/?period=daily)与[微软MSFT](https://stockanalysis.com/stocks/msft/history/?period=monthly)12月17日至24日美东常规收盘分别从137.77到141.83、439.20到466.63美元，涨2.95%和6.25%。收盘取Stock Analysis转录，[纳斯达克英伟达](https://www.nasdaq.com/market-activity/stocks/nvda/historical)和[微软](https://www.nasdaq.com/market-activity/stocks/msft/historical)静态页未能展开核验。将已披露单季GAAP摊薄每股收益2.70、4.92美元各乘四，对应13.13倍与23.71倍。相同算法用上表扣后现金、摊薄加权股数241.86亿股和74.46亿股，年化现金与股价的比值约5.11%和2.15%。这是把单季重复四次的敏感度，不能视作过去十二个月或未来盈利。

若微软盈利和两个股价都不变，英伟达季度每股收益要从2.70降到约1.50美元，低约45%，这个简单估值差才消失。市场可能更担心芯片利润处在周期高点，也可能愿为微软能放缓资本开支支付溢价。若微软不削减投资，单季经营现金就跨过650.30亿美元，说明回款本身足以修复现金缺口。若只有缩减支出才办得到，云端现金修复就可能伴随芯片订单走弱。两条路径都无法单独证明市场为何给出溢价。单季外推和交货节奏都不稳定，未核同口径订单与基金权重，不做多芯片空云，也不使用ETF替代。

## 8. 中国股指与公司专题

**抗跌的证据主要在家数，成交优势依赖金融。** [全A](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-25/part-dfd280a3da56dd1c4cc1.parquet)735涨4788跌54平，个股中位−3.21%，20日收盘新低2759/5551。[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/sector_rotation/trade_date=2026-12-25/part-7ed6f3ef07e242d88909.parquet)26/31下跌，电子−3.89%，银行+0.75%，非银+0.82%。[旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[新名单](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)固定在[25日有效股票](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)重算，300与1000上涨股成交占比差由旧样本+10.05个百分点降至共同留样+9.31及新样本+4.97。剔银行及非银后分别为+0.70、−0.52、−4.22，最新仍有70/254对184/972上涨。最小市值1000家与中证1000没有交集。[24日ETF](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-24/part-51948924956957e9fdd5.parquet)中跟踪中证1000的五只按确认份额变化与净值估算净申购11.59亿元，剔除159845后变成−16.59亿元，[25日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-25/part-e11449a5a1e5eea1a860.parquet)份额未确认。结合回购与人民币，我不把今天的普跌直接交易成流动性危机。

[1月固定合约](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)逐笔比较[24日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)、[22日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)、[18日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)及[11月27日历史记录同月next_contract](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/index_derivatives/radar_history.json)，量仓为手，跨月为3月减1月收盘点数。

| 固定月 | 收盘1 / 3 / 5 / 20日，% | 1月成交 / 持仓 / 日变动 | 四个月合计持仓日变动 | 3减1 |
|---|---|---|---:|---:|
| IH2701 | −0.02 / −0.38 / −0.89 / −2.63 | 11037 / 22207 / −19 | +3006 | −35.6 |
| IF2701 | −0.56 / −1.29 / −2.04 / −4.15 | 24334 / 64469 / +2282 | +8837 | −48.0 |
| IC2701 | −1.27 / −2.45 / −2.19 / +0.36 | 30349 / 62974 / +2343 | +10303 | −106.2 |
| IM2701 | −1.90 / −3.19 / −3.06 / +0.02 | 61221 / 115544 / +5235 | +30582 | −97.6 |

IM四个月都增仓，3月增18956手。总持仓不能识别交易方向。只空IM要承担反弹和贴水收敛，多1手IF对空1手IM的名义差仅1.546万元，但今日现货组合赚18782元，期货仅赚16240元。按[周五5分钟价差](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-25/part-337153f51bf937f0df36.parquet)，300×IF−200×IM收−15460元，回到当日最高−11140、成本1000元只赚3320元。若重演前一天的反向变动则亏15180元。即使防守继续也不值得按收盘追价。跨期做多近月也已支付近月升水，远月反弹会使其失效。

**波动率换档。** [Wind 24日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-24/part-555ec03de6923816fb59.parquet)到[25日明细](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)，MO2701滚动平值从6100换到5900，28.59%变30.19%，固定5900却从30.235%降到30.19%。25日6200购与5600沽Delta为+0.2549及−0.2392，24日相同两腿+0.3516、−0.1811不合格。HO、IO近月两翼分别为+0.2321/−0.2605和+0.2267/−0.2607，均在容差内。

[另一套收盘模型](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/index_derivatives/radar_latest.json)及[合约输入](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/index_derivatives/latest.json)与历史两端同为separate_prices_v3，Black 76、假定利率1.5%。MO近月14腿只有6腿两日相同，平值28.98%升至30.28%，2月27.70%、3月27.71%。近月认沽Delta从−0.3012到−0.3063，均超出0.05容差，故无合格RR25与蝶式；126腿结算原始零值均隔离。6200的绝对Gamma最大限于这一样本，不能说明做市商净空。没有把Wind与模型曲线接在一起。

**值得单独核对的价差。** 同为2027年3月19日交割，IO2703在3900档购96、沽147.2点，日成交119、104手，IF2703收3837。按84日和年化连续1.5%，合成远期为3900＋(96−147.2)×exp(0.015×84/365)＝3848.62，高11.62点。两日都有成交的3800至4000五档，中位差8.22增至13.17点，五档都扩大。若改用IF结算3842.8，3900档差缩至5.82，不能用异步价格锁利。

理论上多1手IF、卖3张购并买3张沽，期货每点300元、期权每点100元。按收盘差到期前成本未扣毛额约3487元。[仓内盘口](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/index_derivatives/books/latest.json)仅有时钟未经核验的15:28:35认购的买一95、沽卖一154，各仅1张，假定IF仍3837，毛差缩至3.80点。实际要同时核对IF卖一、购三张可卖价和沽三张可买价，资金、逐日盯市、报价与手续费吃掉约1139元就没有余量。不能成交验证，保留观察。

**只深查一家公司。** 数据仓全量筛选，本轮核对原始行值。[8个分片5585只](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_stock_candidates.json)，剔停牌8只，行业和市值双可比5214只。要求21至25日复合收益和此前五日量比有效、当日成交至少1亿元，余2279只。单日同时领先或落后两组中位数至少5个百分点的分别有130和139只。[瑞芯微第245行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/07.csv#L245)虽跌停，五日仅比电子低0.34个百分点，留在行业风险观察。[电科网安002268第90行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/02.csv#L90)收28.55元涨5.16%，领先计算机和市值组8.00、6.21个百分点，五日分别领先5.89、4.91个百分点。

[公司12月22日异动公告](https://static.cninfo.com.cn/finalpage/2026-12-22/1225737093.PDF#page=1)称市场关注的新业务尚无收入。查[10月30日三季报原版](https://epaper.cs.com.cn/zgzqb/images/2026-10/30/B552/zqB55230.pdf#page=1)及[财务报表全文](https://money.finance.sina.com.cn/corp/view/vCB_AllBulletinDetail.php?id=12680891&stockid=002268)，单三季收入1.773亿元、归母亏0.417亿元。前三季度收入6.458亿元、归母亏2.127亿元、扣非亏2.319亿元。非经常损益净额1926万元，其中补助937万元、金融资产等收益1251万元，其他项目及税和少数股东净抵约262万元。累计毛利同比少8971万元，销售与研发费用合计少1.076亿元，税前亏损收窄4183万元中的其余约2389万元来自其他损益及费用。所得税收益减少4095万元，合并净亏仅缩88万元，归母净亏缩62万元。

经营现金净额从−2.628降至−5.405亿元，比本期归母再低3.278亿元，合并净利口径低3.272亿元。同比现金流入多0.725亿，采购与其他经营支付多2.801亿和1.910亿，职工与税费支付少1.043亿和0.167亿，净恶化约2.78亿元。存货增4.958亿、合同负债增2.474亿，备货与预收可以共存，不能把余额变化另加一遍。现市值约241.43亿元，相对9月末归母权益约4.45倍。若假设要求10%的盈利收益率，按当前市值每年需约24.14亿元归母利润，纯属反推，无盈利预测。订单验收、回款和产品收入若同时兑现才重估。行业ETF稀释公司特有兑现风险，股指又无法捕捉单股收入，三种表达都不值得为这条消息付费。

## 9. 未来24小时／7天风险与下一窗口地图

- **25日16:38至26日16:38。** [纽交所](https://www.nyse.com/trade/hours-calendars)24日美东13:00早收，25日休市。[CME节日表](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/christmas-holiday-settlement-times-2026.pdf)24日黄金12:30、能源13:30美东结算，25日不出新结算。[郑商所夜盘](https://www.czce.com.cn/cn/uploadfile/2018/11/09/20181109184247707.pdf#page=1)及[节假日通知](https://finance.sina.com.cn/money/future/roll/2026-12-18/doc-inkeqcvf6023281.shtml)对应25日晚21:00至23:00棉纺，归28日。[上期所金银油](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)至26日02:30。国内先交易，报价失真时宁可错过。
- **27日09:30至28日。** [统计局日程](https://www.stats.gov.cn/xw/tjxw/tzgg/202512/t20251224_1962137.html)列工业经济效益。28日[中金所连续交易](https://futures.cmschina.com/main/busihall/transaction/riskmanage/tradingtime/index.shtml)09:30开始，美国股票核心时段当地09:30即北京时间22:30重开。若国内成长股修复而海外利率仍高，不再按外部贴现率机械解释风格。
- **美东28至29日。** [美国财政部季度安排](https://home.treasury.gov/news/press-releases/sb0678)与[拍卖日历](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf)列2、5、7年690亿、700亿、440亿美元，合计1830亿，31日发行，属于总发行。[竞标时间转录](https://www.insiderfinance.io/treasury-auction-schedule)对应北京29日00:30、02:00与30日02:00。关注相对拍前收益率的尾差，中端需求弱优先撤做陡。
- **30日23:30、31日03:00及09:30。** [EIA](https://www.eia.gov/petroleum/supply/weekly/schedule.php)周报、[美联储会议纪要](https://www.federalreserve.gov/newsevents/2026-december.htm)、中国PMI。前两项分别验证能源库存与政策反应，最后一项看新订单能否打断工业品弱势。无可靠一致预期，不把日历本身当盈利来源。郑商所31日晚无夜盘。

## 10. 最终行动四行

A. 继续空仓，最可能漏掉【C1】不反弹便续跌，追入损失不合算。

B. 【C1】只管首笔，按第5章执行一次，不加仓。

C. 周一复核IO2703的同步三腿深度，判断收盘溢价能否保留。

D. 回避单凭油轮消息追原油，也不按滚动平值隐波的上涨追买MO保护。
