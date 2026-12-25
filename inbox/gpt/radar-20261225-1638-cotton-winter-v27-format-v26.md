<!-- radar:global -->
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
<!-- radar:commodities -->
# 商品 Radar｜郑棉跌到哪里，才值得再卖

北京时间信息截点 2026-12-25 16:38｜研究 v27，收件规则 v26。China-Commodities-Engine [4b67faf012c9b8ccdded8b4454733f35182680b2](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/radar_screen.json)，16:15:28发布，日盘截至15:00。外部原件检索于当日16:40至16:56，仅采用截点前已公开内容。

## 1. 一句话结论

**继续空仓。** 今晚最可能错过[郑棉2027年5月 CF705](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-008.json)直接续跌。库存增加，但收盘只比最低价高一跳，再跌100元每手净赚425元，回到前夜末值却亏2075元。只在反弹失败后试一手。预计往返总成本超过100元/手即放弃。

【C1｜触发12月25日21:00起CF705先成交至14810或以上，首次回落到14810下方后首组同步盘口中CF买一14795至14805且CY705卖一不高于20375；撤销自21:00至入场前CF触及14555及以下或14955及以上、首测不符或缺同步、22:55仍未成交任一项】

## 2. 数据质量与覆盖数表

| 范围 | 当期可用信息 | 对判断的影响 |
|---|---|---|
| [日盘全表](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/radar_screen.json)与[逐月对照](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/commodity_context.json) | 25日77个品种、806份合约，与[24日目录](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/snapshots/2026-12-24.json)按代码全部对上。673份有成交，主力有成交72个 | 计入完整统计，未成交者不给可成交解释。国际铜换主力，油菜籽近远配对变化 |
| [夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/night_session/latest.json) | 归25日，24日晚至25日凌晨最后完成的5分钟线。501份有夜盘记录、305份无夜间交易。主力55个有值、22个无交易 | 09:16生成，末值只用来拆解价格路径，无法还原夜间持仓变化或交易所最终收盘 |
| [日线质量](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/wind_daily/field_quality.json)及[复核状态](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/crosschecks/futures_latest.json) | 16:09生成的日线806个结算值均有数，尚不能用下一交易日昨结核验。20个交易日80组检查未见冲突，10组待核 | 11月11日的外部复核不可用。按Wind日期使用，不宣称双源官方验证 |
| [期权样本](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/radar_screen.json)与[原始目录](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/options/latest.json) | 25日16:10，64个品种、452份，成交量未知0。IV、Delta、Gamma分别有效354、438、438份。有成交355份，其中有效354、355、355份 | 64个品种均取得样本，无法据此还原全链。历史双边价418份，也不能假定夜盘可成交 |
| 产业 | 统计局25日15:00发布产量，商业库存至18日，开机至24日，海外原油库存至18日 | 区分供给与成交时点，未取得同品质、同地点可交割现货报价。外部检索未获得可靠数据的部分不计入基差 |

## 3. 商品仪表盘

[前收及前结](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/commodity_context.json)、[当日逐月行情](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/latest.json)、[同合约结算序列](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/market_state_latest.json)。夜末23:00为24日，凌晨为25日。价格按合约原生单位，收涨跌对前收，结涨跌对昨结，五日按结算。最后一列为主力和全部可比月份的持仓日变动，单位手。

| 品种合约 | 前收 → 夜末 → 收盘 | 结算 | 收 / 结涨跌，% | 五日，% | 主力 / 各月 |
|---|---|---:|---:|---:|---:|
| [棉花 CF705](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/report/part-016.json) | 15115 → 14955 → 14555 | 14810 | −3.70 / −2.44 | −3.39 | +103871 / +98322 |
| 棉纱 CY703 | 20625 → 20510 → 20060 | 20330 | −2.74 / −1.60 | −2.49 | −478 / −1120 |
| 豆粕 M2705 | 2944 → 2925 → 2911 | 2917 | −1.12 / −1.29 | +0.73 | −70709 / −67623 |
| [焦煤 JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-006.json) | 1391 → 1380.5 → 1387 | 1384.5 | −0.29 / −2.57 | +0.51 | −6605 / −16233 |
| 铁矿石 I2705 | 619 → 620 → 625.5 | 621.5 | +1.05 / −0.16 | −0.56 | −6646 / −12968 |
| [螺纹 RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-003.json) | 2958 → 2963 → 2973 | 2965 | +0.51 / −0.34 | +0.20 | −2137 / −8213 |
| 原油 SC2702 | 568 → 568.6 → 568 | 567.1 | 0 / −0.98 | −2.51 | +472 / +1685 |
| 低硫燃油 LU2702 | 4487 → 4431 → 4320 | 4397 | −3.72 / −3.49 | −5.03 | +2995 / +12682 |
| 丁二烯橡胶 BR2702 | 16985 → 17155 → 17310 | 17115 | +1.91 / +2.82 | +1.27 | +8126 / +16637 |
| [白银 AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-001.json) | 10136 → 10176 → 10035 | 10137 | −1.00 / +2.07 | −2.07 | −10774 / −11334 |
| 黄金 AU2702 | 788.42 → 784.62 → 781.72 | 783.96 | −0.85 / +0.44 | −1.70 | −3317 / −1839 |
| 铜 CU2702 | 91870 → 91790 → 92830 | 92040 | +1.04 / +0.77 | +0.97 | +1261 / +560 |
| 铝 AL2702 | 18545 → 18405 → 18200 | 18330 | −1.86 / −1.82 | −4.33 | +7923 / +20325 |
| [碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-011.json) | 86680 → 无 → 84640 | 86120 | −2.35 / −3.41 | −6.17 | +9247 / −518 |
| [集运欧线 EC2703](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-004.json) | 2422.5 → 无 → 2403.5 | 2442.5 | −0.78 / −5.02 | +0.43 | +2665 / −926 |

棉纺和低硫燃油在两种口径下都弱，丁二烯橡胶与铜均走强，黑色中的矿石、螺纹则收盘上涨而结算下跌。

**两种最常见的方向误读都出现在今天。** 77个品种，收盘24涨46跌7平，结算25涨46跌6平。严格反号22/77，任一为零8个，无缺值。主力和各月总持仓反号10/77，双零5个，无缺值。国际铜BC2702增1556手，原主力BC2701减4700手，合计减3100手。碳酸锂和欧线的远月增仓也不足以证明全市场建仓。棉花同合约和各月都增，价格下行的证据相对扎实，但无法识别新增头寸属于哪类机构。

## 4. 当前供需与合约定价的分歧

**棉花的新增信息在收盘时才到。** [国家统计局12月25日15:00公告](https://www.stats.gov.cn/sj/zxfb/202612/t20261225_1966157.html)全国棉花产量658.4万吨，同比减0.9%。[农业农村部12月10日CASDE第126期](https://scs.moa.gov.cn/jcyj/202612/t20261210_6490149.htm)按9月至次年8月的市场年度估产648万吨，期初830、进口150、消费780、出口1，预计期末847万吨。仅替换产量会得到857.4万吨，累库从17升至27.4万吨。若进口不动，需要消费807.4万吨才不累库。若消费不动，进口需降到122.6万吨。多出的10.4万吨只相当于约4.9天消费量。

这是一项单因素测算。[期货日报25日10:13转引棉花协会](https://qhweb.eastmoney.com/news/202612253964202841.html)的调查产量曾达726.3万吨。不同调查不能拼成统一预期，也不能用15:00的公告解释[此前夜间跌160元、日盘再跌400元](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/night/part-005.json)。若套保者原本按更大产量安排销售，公告甚至会减弱供应压力。

**比季节性累库更有说服力的是销售落后。** 同一份农业农村部月报显示，截至12月3日籽棉加工率80.8%，同比快1.8个百分点，皮棉销售率16.2%，同比慢21个百分点。国际年度供需仍偏紧，这是反向约束。[期货日报同日披露](https://qhweb.eastmoney.com/news/202612253964202841.html)，18日加工率89.2%、销售率21.5%，同比一快一慢，分别为+1.2和−25.7个百分点。该文所列12月中旬商业库存630.45万吨，统计日期与范围未能与下述监测对齐，不计算两者的差额变化。低频数据只定背景，无法预测今晚下跌。[东方财富25日10:25转引产业监测](https://qhweb.eastmoney.com/news/202612253964210550.html)，18日商业库存597.08万吨，周增18.47万吨，约93%的增量在新疆，但北疆部分仓库已小幅去库。24日开机负荷62.7%。25日喀什3128B强力28自提约15250元，较前日低300元。比5月收盘高695元，运输、等级、时间和持有成本未统一，不能兑现为套利利润。[Wind仓单项](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-018.json)中棉花431升至595，按供应商原生数量计，与商业库存分开。近月有交割约束，[1月、3月、5月结算](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-008.json)15500、14940、14810，第一段倒挂560元，后一段仅130元。做空1月更容易撞上可交割供给的瓶颈。

## 5. 产业链图

**棉花 → 棉纱 → 织厂，关键看降价能否留在纺纱环节。** [金投网24日引述23日新疆监测](https://futures.cngold.org/c/2026-12-24/c10964631.html)与[25日发布的24日监测](https://qhweb.eastmoney.com/news/202612253964210550.html)显示，23日到厂皮棉上涨50元至16082，纱价22200未动，利润少57元至66.52，24日三项持平。局部反推每吨纱对棉价的系数为57/50＝1.14，净余项为3800元。它描述这组报价的计算关系，尚不能当作所有工厂的物耗。

采用[同为2027年5月的CY705和CF705](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-008.json)，不用棉纱主力3月去配5月棉。简化加工结果为纱价−1.14×棉价−3800，单位元/吨纱。两腿昨结20730、15180到今结20395、14810，棉价节约421.8，纱价下跌吞掉335，即79.4%，净改善86.8，仍为−288.4。用收盘20135、14555得−257.7。固定纱价，棉花要到14329才打平。把系数改成1.10或1.15并按同一现货利润重校，分别为14265与14344。若纱回到20395而棉价不动，基准式已变成+2.3元。**棉价继续跌并非修复加工利润的必要条件。** 因而只交易回测，不把14345当第一目标。

**欧线订舱 → 实际离港 → 交割。** [上航交所SCFIS欧洲航线](https://www.sse.net.cn/index/scfisTrace)12月7日、14日、21日为2268.80、2497.00、2900.68点。[标准合约](https://www.shfe.com.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html)以最后一个交易周一为最后交易日，[交割算法第39页](https://www.ine.cn/products/futures/index_f/ec_f/manual/202308/P020250812538017993692.pdf#page=39)取最后三期均值。12月合约[EC2612收2862.5、结2859.5](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-004.json)，成交仅27手、持仓686手。按收盘倒算，28日末值须为3×2862.5−2497−2900.68＝3189.82点，较上期涨9.97%，结算口径要求3180.82点。过去两次涨幅为10.06%、16.17%，再涨10%多一手毛利仅约15元，持平亏4819元，涨15%赚2433元，均在取整和费用前。每增加50元总成本，保本末值再高3点。[实际离港及发布规则](https://www.sse.net.cn/files/pdf/buildingRule.pdf)决定这一注只能提前承担。[本期SCFI页面](https://www.sse.net.cn/index/singleIndex?indexType=scfi)未取得可核航线值，即使拿到订舱报价也不能与结算指数一比一换算。三月主力增2665手而一月减3850手，不能外推成旺季需求崩塌。

**原油 → 炼化 → 低硫燃油。** [上期能源原油逐月](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-005.json)中1减2月结算升水19缩至18.9，2减3月由5.6缩至4.2，3减4月由6.4缩至4.9元/桶。1月只成交33手，远离交割的两段也在走弱。[美国EIA 23日库存表](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_NUS_W.htm)截至18日商业原油、汽油、馏分油合增336.6万桶，[加工量](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm)升到1748.3万桶/日。[22日美湾LLS裂解毛差](https://www.eia.gov/TodayinEnergy/prices.php)21.28美元/桶，日降2.4%。高加工可能压产品价格，不能按这套收率直接算中国低硫燃料油利润。LU2702弱于SC，低硫1月对2月结算还低12元/吨。若油轮受袭真导致出口收缩，先看非交割月价差是否重新扩大，再考虑该空头解释是否失效。

**贵金属 → 可交割库存 → 波动率。** [沪银](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/report/part-019.json)夜间到02:30涨40，日盘回吐141元/千克，前结仅9931元，形成收跌结涨。[仓单原生数](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-018.json)从1244066升到1295044，1月比2月结算低42元。眼下没有近端挤仓确认。若近月转升水并持续去库，库存解释就得撤回。白银和铝都有价格压力，但铝各月增仓、银各月减仓，不能合成同一个做空信号。

## 6. 统一机会榜

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| C1 | CF705 空1 | CF705=14555元/吨×5@2026-12-25 15:00收盘 | 至12月28日14:55 | 17/13/12/9/8=59 | 商品2层/中 | 待触发 | 【C1｜触发12月25日21:00起CF705先成交至14810或以上，首次回落到14810下方后首组同步盘口中CF买一14795至14805且CY705卖一不高于20375；撤销自21:00至入场前CF触及14555及以下或14955及以上、首测不符或缺同步、22:55仍未成交任一项】 |

只给**条件区间最差入价14795**评分，往返总成本上限100元/手，依次为逻辑、赔率、催化、价格、拥挤与技术，满分25、25、20、15、15。收盘价重测原位覆盖不了成本，不给现价分。量仓及产业各算一层，仓单变化可能同属新棉上市，曲线又提示近端偏紧，海外和期权无额外独立确认。主扣分是需求传导慢、纱价能自行修复利润、失败回抽的频率未经检验。59分只比较吸引力，不等于成功率。

## 7. 最多三张完整研究／交易卡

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

**为何还要看CY705。** 目标14555下，基准式要求纱价不高于20392.7元才保留加工压力。系数1.15下界收至20377.43，CY705本身在合约目录中未带乘数，只看每吨报价，按[棉纱合约跳点和夜盘时段](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207153739419.pdf#page=1)向下取20375。棉纱当日仅成交6064手、持仓5692手，不能拿滞后末价顶替。比起直接做多纱空棉，单腿避免了弱订单压低纱价的第二重损失。仓单、开机和外盘仅观察。持有至周一可能赶上周末消息，若只在14810附近整理，即使方向最终正确也会按时退出。

另一种风险是做多原油。相同退出时间，[SC2702收568、低563.6、昨结572.7](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/futures/part-005.json)，[每手1000桶](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/contract_terms.json)，若以昨结为修复目标、跌破当低按该低点算，往返400元时赚4300对亏4800，成本800元时3900对5200，原地退出亏成本。若跌3%，计400元成本约亏17440元，1元的涨幅会让等待者少得1000元毛利。按每元计划损失算，0.90倍落后于棉花条件价，优于追空棉花的延伸情景0.47倍。若[报道中的油轮受袭](https://www.reuters.com/business/energy/oil-prices-drop-supply-fears-recede-after-trump-rules-out-immediate-iran-action-2026-12-24/)带来真实减运，应重估油价目标。单手原油风险更大，不把两者叠加。两笔都会受运价冲击，运费和进口棉成本若同时跳升，相关性可能骤变。

## 8. 商品期权专项

**若只想承受已付权利金，先算能否在周一收回它。** [CF705期权逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/options_CZCE_CF/part-001.json)4份中3份有成交，4月13日到期。14800购、沽收282、519，Wind IV为12.58%、12.23%，Delta为+0.4138、−0.5888。14200沽13.47%、Delta −0.3531，购无成交。样本只有一个到期，不能给25Δ或期限结论。[20日同合约结算实现波动率](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/market_state/part-001.json)12.01%。两者接近，未发现足以单独支持买波动的折价。

用[郑商所美式棉花期权](https://www.czce.com.cn/cn/rootfiles/2019/01/24/1545635508693376-1545635508724926.pdf#page=2) CF705P14800作替代。以14555和519为收盘参照，1200步期货二叉树，年化利率假设1.5%，ACT/365，节点可提前行权。109日反推模型波动率12.07%，余106日按周一退出，往返按150元/手，包含约一个历史买卖价差和费用。14:59:52的528/552不是与期货收盘同步的可得价。下表为假设按519购入的每手净损益，未把该价沿用至反弹之后。

| 周一期货价 | IV降3个百分点 | IV不变 | IV升3个百分点 |
|---|---:|---:|---:|
| 14345 | +83 | +485 | +912 |
| 14555 | −627 | −176 | +284 |
| 14955 | −1654 | −1184 | −711 |

到期净额按5×max(14800−期价,0)−2745单算，含费用保本14251。提前退出若期价14345且波动回落，理论价约565.7元，入价超过535.7就会看对仍亏。若等棉价到14795，按模型波动不变、忽略当夜数小时，须重新询价，周一回14555的平波动退出估值513.9，净买价需低于483.9才有正收益。有限损的好处要用时间和买卖价差支付，故本次优先期货，缺口损失不可接受就放弃。

[白银](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/options_SHFE_AG/part-001.json)1月25日到期，按结算10137附近的10100配对IV均值43.59%，20日实现35.29%。11000购和9300沽的Delta为+0.2624、−0.2613，购减沽−1.22个百分点。[碳酸锂](https://github.com/farfromexact/China-Commodities-Engine/blob/4b67faf012c9b8ccdded8b4454733f35182680b2/data/chat/options_GFEX_LC/part-001.json)4月8日到期，86000配对约39.18%，实现36.61%。前者保护较贵，后者不同期限，不据此卖裸波动或判断做市商方向。

## 9. 下一合法交易窗口风险地图

[郑商所夜盘规则](https://www.czce.com.cn/cn/uploadfile/2018/11/09/20181109184247707.pdf#page=1)及[12月18日休市安排](https://finance.sina.com.cn/money/future/roll/2026-12-18/doc-inkeqcvf6023281.shtml)下，周五25日21:00至23:00的棉花和棉纱连续交易归周一28日，集合竞价不参加。黄金、白银、原油按[上期所交易时间](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)至26日02:30。欧线和碳酸锂下次日盘为28日09:00。25日日盘已经吸收前夜波动，[CME圣诞安排](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/christmas-holiday-settlement-times-2026.pdf)下25日无新美盘结算，国内跳动可能缺乏海外对价。开盘跳过有效区间不补单，执行只依【C1】。

## 10. 未来24小时／7天事件

- 25日夜至26日16:38，关注15:00产量公告后的第一轮可交易反馈。若贸易商因估产落差减少出货，反弹失败的前提变弱。本窗口只承担第7章的条件风险。
- 27日09:30，[国家统计局工业经济效益日程](https://www.stats.gov.cn/xw/tjxw/tzgg/202512/t20251224_1962137.html)。关注纺织利润和产成品占用，行业累计数据不能取代当周棉纱报价。
- 28日15:00后，[上航交所发布日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)列当日发布，预计15:05公布21日至27日实际离港结算。超过约3190点才超过12月合约收盘隐含值，届时该合约已停止交易。
- 30日23:30按[EIA常规发布时间](https://www.eia.gov/petroleum/supply/weekly/schedule.php)复核汽油与馏分油能否同步去库。31日09:30看统计局制造业采购经理指数，订单与库存若同向改善，重新评估工业品弱势。31日郑商所无夜盘，不把流动性延续至假期。

## 11. 最终行动四行

A. 继续空仓，放过【C1】直接下跌的第一段，收盘价追空的容错太小。

B. 【C1】只控制第一笔，满足第7章全部约束才试一手，不加仓。

C. 下次仓单发布看注册量能否延续增长，只用于判断库存能否交付。

D. 回避到期前追多欧线和裸卖白银波动，前者即便末期指数再涨一成，毛利也只有约15元/手，后者承担假期跳空。
<!-- radar:free -->
# Free Report｜欧洲碳配额，什么条件下全年少拍、秋季多拍

北京时间信息截点 2026-12-25 16:38。仅用公开原件，无行情数据仓。原件查阅于当日16:42至16:51。

**明年8月底以前要买配额的企业，最容易被全年数字误导。** 欧洲能源交易所（EEX）暂排的2027年拍卖量比2026年多839.15万份，但前八个月少了3,220.5万份。全部增量都在尚待调整的秋冬。按现行收储规则，若2026年底流通盈余落在约8.58亿至9.55亿份之间，明年全年拍卖还会转成同比减少，最后四个月却依然同比增加。[EEX 2026年11月24日修订表](https://www.eex.com/fileadmin/EEX/Downloads/Trading/Calendar/Auction_Calendar/EEX_Auction_Calendar_24.11.2026.pdf)与[2027年日历（2026年9月30日版）](https://www.eex.com/fileadmin/EEX/Downloads/Trading/Calendar/Auction_Calendar/EEX_ETS1_Auction_Calendar_2027_30.9.2026.pdf)的前十页给出场次，第11页给出年度合计。

## 12月24日起，有更多配额可以留在储备里

[欧洲议会和欧盟理事会12月16日签署、21日刊登的决定（EU）2026/2645](https://publications.europa.eu/resource/cellar/15d40c20-fce3-11f1-b38b-01aa75ed71a1.0006.01/DOC_1)只改了市场稳定储备（MSR）法规第1条第5a款。24日起，储备中超过7亿份的配额才失效，原门槛为4亿份。多出的3亿份是**允许保留的空间**。条文既没有安排新拍卖，也没有要求把储备补足。序言讨论的潜在短缺远至2030年代末和2040年代初。

眼下一级市场供应由另一条规则决定。公众手中尚在流通的配额总数（TNAC）越多，下一轮需要从拟拍卖量中转入储备的份额就可能越多。一个是储备里的余额能保留多少，一个是储备外的盈余将抽走多少新供应。把前者的3亿份加到明年的拍卖量里，会直接算错采购预算。

## 把日历拆到企业能买入的月份

我按上述两版日历逐场加总原排放交易体系（ETS1）的普通配额 EUA，包含德国、波兰及北爱尔兰场次。2026年11月24日因技术故障取消的一场按零计，份额已分摊给随后四场，见[EEX当天的调整通知](https://www.eex.com/fileadmin/Global/News/EEX/EEX_Customer_Information/2026/20261124_CI_Adjustment_of_Auction_Calendar.pdf)。这是计划供给，不能视作成交。

| 拟拍卖量，百万份 | 1至8月 | 9至12月 | 全年 |
|---|---:|---:|---:|
| 2026年 | 319.3520 | 165.0315 | 484.3835 |
| 2027年现行日历 | 287.1470 | 205.6280 | 492.7750 |
| 同比增减 | −32.2050 | +40.5965 | +8.3915 |

明年前八个月同比少10.08%。这里有一个容易误判的基数效应。2026年日历第11页的两项复苏基金份额为4,396.7万和2,590.8万，修订记录显示两项安排分别在年中停止。若只比较剔除这两项后的其余供应，2026年前八个月基数降到2.49477亿，明年反而多15.10%。采购部门要看可买的总量，后一口径只隔离两项复苏基金的影响，仍含其他专项。

[欧委会气候行动总司7月30日公告](https://climate.ec.europa.eu/news-other-reads/news/revised-2026-and-2027-eu-ets1-auction-calendars-published-2026-07-30_en)确认，2026年9月至2027年8月转入储备的190,494,202份已经计入日历。若把这笔再减一次，差错是前八个月同比缺口的5.92倍。2027年日历第一页特别标明，末四个月的拍卖数量暂定于2027年7月31日前或其后尽快调整。

## 哪个数能让结论翻转

[欧委会2026年5月28日通报，第1至3节和附表](https://climate.ec.europa.eu/document/download/3b33dd4a-9895-43af-86dd-07f54fa9ee8b_en?filename=c_2026_3496_en.pdf)列出的2024、2025年末流通盈余分别为1,148.049585和1,023.494202百万份。在833至1,096百万份区间内，超过833的部分自次年9月起分12个月转入储备。假设不改规则、均匀扣减、其他分配不变，2027年只承担新一轮的四个月。

设2026年末盈余为 X，单位百万份。明年全年同比增量为 **8.3915 − (X − 833) / 3**，末四个月则把首项改成40.5965。两式的零点分别是858.1745和954.7895，都在线性区间内。若末四个月另增500万份，两道临界值会各上移1,500万份。低于833时不能继续线性外推，高于1,096时改用24%的收储率。

| 年末盈余情景，百万份 | 2027年9至12月同比 | 2027年全年同比 |
|---|---:|---:|
| 降到833，新增扣减为零 | +24.6% | +1.7% |
| 重复上年降幅，降到898.939 | +11.3% | −2.8% |
| 维持1,023.494 | −13.9% | −11.4% |

中间一行只是历史变化的重演。若企业排放需求走弱，外部盈余增加，拍卖削减反而可能更大。少拍本身无法证明企业缺碳。相反，若企业大量消耗结存，秋季可拍卖量就可能回升。

**采购决策要分两步。** 先以8月底以前的实际场次匹配履约缺口，自有结余和可在二级市场买到的数量决定谁需要提前备货。再等[欧委会5月29日公告](https://climate.ec.europa.eu/news-other-reads/news/190-million-eu-ets-allowances-be-placed-market-stability-reserve-between-september-2026-and-august-2026-05-29_en)所列的2027年6月1日之前的盈余披露，判断秋季供给会落在哪个区间。若实际扣减集中在部分月份、航运注销量变化或拍卖分配再调，就以修订日历替代均摊假设。上述结果能修正买入时点，单凭它还无法判断碳价方向。
<!-- radar:china_equity -->
# A 股收盘 Radar｜沪深300的防守有多宽

交易日 2026-12-25（周五）｜北京时间信息截点 2026-12-25 16:38。China-Equity-Engine [829da495c419dbd1eb55c688723b79f736f6e917](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json) 于16:11:46发布。数据为 Wind，指数、广度、行业分别取至16:09:28、16:09:36、16:09:55。午后走势仅用已结束的行情。

## 1. 市场判断

**继续空仓。** 未来1至5个交易日，我偏向大盘相对抗跌，绝对方向偏弱，确信中等。最想承担的风险是买一手沪深300股指期货 IF2701、卖一手中证1000股指期货 IM2701。两者[15:00收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)分别为3885.0、5904.8点。从这里再做一遍今天的防守交易，若只回到[13:45价差高点](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-25/part-337153f51bf937f0df36.parquet)，扣费赚3,320元，计划亏损却有15,180元。只有价差回落、真实成分仍显示防守，才值得试。

[全A上涨735/5577，20日收盘新低2759/5551](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-25/part-dfd280a3da56dd1c4cc1.parquet)。小盘确实弱。最值得质疑的是这种差异明天还能持续多少。剔除两类金融股后，300的上涨股成交占比反而落后4.22个百分点。[今天35只ETF均待披露](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-25/part-e11449a5a1e5eea1a860.parquet)，没有证据把防守归为新增资金。

距截点24小时内没有境内股指期货交易。周末可能失去的是周一的入场价。若两腿开市就重回周五盘中最强价差，空仓少拿毛差4,320元，但已无法按周五收盘新建仓。按[常规时段](https://futures.cmschina.com/main/busihall/transaction/riskmanage/tradingtime/index.shtml)，最早连续交易时点为[中金所2026年日历（中信期货转发）](https://www.citicsf.com/e-futures/content/000509/819778)下的12月28日09:30，具体研究窗口见第四节。

## 2. 市场内部发生了什么

[指数日线](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-25/part-aaeb32b1aa31691f9796.parquet)按前收计算，[广度](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-25/part-dfd280a3da56dd1c4cc1.parquet)按当日有效个股统计。表末列以同一范围内有收益的股票成交额为分母，不能据此认定净买入。

| 指数 | 收盘点 | 1日 / 5日 / 20日，% | 上涨家数 | 个股中位，% | 上涨股成交占比 |
|---|---:|---:|---:|---:|---:|
| 上证50 | 2751.70 | −0.27 / −1.11 / −2.93 | 21/50 | −0.30 | 42.00% |
| 沪深300 | 3902.84 | −0.68 / −2.20 / −3.94 | 109/300 | −0.44 | 31.33% |
| 中证500 | 6317.77 | −1.46 / −2.47 / +0.07 | 153/500 | −0.94 | 27.92% |
| 中证1000 | 5930.48 | −2.21 / −3.26 / −0.88 | 198/1000 | −2.05 | 26.36% |
| 全A | — | — | 735/5577 | −3.21 | 24.50% |

**前一天量缩，尾部已经先走弱。** [23日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-23/part-6d4708d26001555ba754.parquet)至[24日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-24/part-d5434910042db23b2ee1.parquet)，成交从13,190亿降至12,058亿元，上涨股从717/5575升至2943/5573，20日收盘新低却从791/5552增至979/5550。今天成交回升2.42%到12,350亿元，近一半可比股创收盘新低，只有22.09%在20日均线上。表面缩量包含两种行为，指数修复和弱股继续下探。今天后者占了上风。

[申万一级31个行业](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/sector_rotation/trade_date=2026-12-25/part-7ed6f3ef07e242d88909.parquet)有26个下跌。电子跌3.89%、通信跌3.51%，过去五日分别跌9.54%、12.25%。非银金融涨0.82%、银行涨0.75%，家电仅涨0.0005%。[逐股剔除电子与计算机](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)后还有645/4746上涨，中位数−3.05%。这一检验保留未分行业者，依然足以排除只有科技股下跌的说法。

**数据仓全量筛选，本轮核对原始行值。** [筛选及六个源分区](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_stock_candidates.json)覆盖5585只，8个分片按代码无重复。剔8只停牌后，735涨、4788跌、54平。市值五分位可比5577只，申万一级可比5214只，缺行业的363只不进双重比较。五日取21日至25日复合收益，量比取今日成交额除以18日至24日五个交易日均额，两项各5568只有效。再要求两类同行可比、成交至少1亿元，剩2279只。单日同时领先或落后两组中位数至少5个百分点的各有130、139只，各核成交额最大者。

- [电科网安 002268，02.csv 第90行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/02.csv#L90)涨5.16%，比计算机和同市值组高8.00、6.21个百分点，五日分别领先5.89、4.91个百分点。成交约等于此前五日均值。个股的逆势不足以证明行业反转。
- [瑞芯微 603893，07.csv 第245行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/07.csv#L245)跌10%，比电子与同市值组低5.26、8.95个百分点，但五日仅落后电子0.34个百分点。对它的解释更依赖观察窗口，不能用单日跌停推断新增公司利空。

## 3. 最值得分辨的两种解释

**第一种解释是大盘多数成分都相对抗跌。第二种解释是金融股撑起了成交优势，指数的领先会很快回吐。** 目前前者更能解释家数，后者对是否愿意追价更重要。

把[12月11日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)按代码对齐，新名单与[25日实际标记](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)相同。固定25日有交易、有收益且成交额为正的股票，重算如下。最右列按当日申万一级去掉银行与非银后另算。

| 名单 | 沪深300涨股 / 有效 | 中证1000涨股 / 有效 | 上涨股成交占比，300 / 1000 | 剔金融后，300 / 1000 |
|---|---:|---:|---:|---:|
| 旧 | 122/300 | 196/1000 | 35.68% / 25.64% | 25.79% / 25.09% |
| 留样 | 109/270 | 184/900 | 35.29% / 25.98% | 24.83% / 25.35% |
| 新 | 109/300 | 198/1000 | 31.33% / 26.36% | 21.61% / 25.83% |

300调入30只中零上涨，成交342.50亿元，剔除30只里13只涨。1000调入和剔除各100只，分别14、12只涨。换样使两指数成交占比差从10.05缩至4.97个百分点，剔金融时更从+0.70翻成−4.22。后者仍有70/254对184/972上涨。共同留样内，两组各至少5只的16个行业中，300有15个行业的收益中位数更高。真实指数包含金融，这项反证削弱的是延续性，保留了今天的防守结论。

市值前300与沪深300相交257只，末1000与中证1000交集为零。末组33/996涨不能拿来给IM定方向。[18日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)起算到[24日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-24/part-fbeaa4e0ae6144c75a5a.parquet)，300相对1000还落后0.46个百分点，到25日改为领先1.06个百分点。若拉至20日又落后3.07个百分点。今天的横截面不足以支持持续一个月的风格轮动。

**资金能证实的上限。** [24日ETF原件](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-24/part-51948924956957e9fdd5.parquet)的35只份额及净值在25日16:08补齐，事件标记无异常。用份额变动乘净值估算，35只净申购91.49亿元。下表每组5只，金额为亿元，集中度等于最大单只绝对贡献除以组内绝对额之和。25日35只未确认，不能平移。

| 跟踪指数 | 净额 | 最大贡献及代码 | 集中度 | 剔除后 |
|---|---:|---|---:|---:|
| 上证50 | −0.71 | 510050 −1.25 | 68.0% | +0.54 |
| 300 | +31.45 | 510300 +29.39 | 89.6% | +2.05 |
| 500 | −8.76 | 510500 −7.12 | 77.9% | −1.64 |
| 1000 | +11.59 | 159845 +28.18 | 62.1% | −16.59 |
| 科创50 | +62.89 | 588080 +75.06 | 86.0% | −12.17 |
| 中证A500 | −3.75 | 563360 −1.80 | 35.2% | −1.95 |
| 创业板指 | −1.21 | 159948 −1.07 | 35.9% | −0.14 |

[24日融资](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-24/part-cd1031951364772e5f2c.parquet)同样本3898只余额20,451.83亿元，日减13.97亿元，买入减偿还为−14.01亿元。独立EDB两融合计22,137.35亿元，包括融券。[25日沪深北逐股余额](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-25/part-4ffa9f0c5898de86e011.parquet)分别覆盖0/1681、0/1860、0/357，该日分区尚无独立总额行。尚不能判断今天有无集中强平。

**期货没有显示简单的换月。** [25日四个月持仓变化](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)按2701、2702、2703、2706排列，IF为+2282、+956、+4433、+1166手，IM为+5235、+1678、+18956、+4713手。两个品种总持仓都增。以收盘减现货，[1月基差](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_basis_spread/trade_date=2026-12-25/part-33d4c579ff0fb71ad3d6.parquet)为−17.84、−25.68点。[中金所会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cffex_member_positions/trade_date=2026-12-25/part-c374cf10bc90ae0325c0.parquet)16:11取得，IM2701多空两榜各前20席分别增4694、5525手，按同时上榜14席算净变−986手，3月同时上榜16席却是+792手。席位不等于最终客户。

[24日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-24/part-555ec03de6923816fb59.parquet)与[25日Wind逐腿](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)显示，1月15日到期的MO平值从6100换到5900，IV均值28.59%升到30.19%，固定5900则从30.235%降到30.19%。[当日按到期日汇总](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet)的HO、IO平值为10.61%、14.71%，IC无同标的中金所期权。MO当日6200购和5600沽的Delta为+0.2549、−0.2392，购减沽为−5.05个百分点。前日同两腿为+0.3516、−0.1811，均超出25Δ±0.05，不能把滚动偏斜加深全算成抢购保护。用MO买跌还须跑赢时间损耗，无法隔离大小盘相对收益。

## 4. 下一次怎么验证

**主观察只选一项。** 12月28日收盘，固定25日两份成分及行业标记，剔银行与非银，用当日有效涨股成交占比再算300减1000。零是排序翻转线。转正说明防守扩展，继续为负且1000连上涨家数占比也反超，就撤回相对偏多300的判断。结果分裂或覆盖不全，保留低确信判断。它只影响后续判断，不给上午的交易补票。

**下一次可承担的风险。** 只研究周一日内多1手IF2701、空1手IM2701。按[合约乘数及跳点](https://futures.cmschina.com/plat_files/upload/png_upload/20240311/202403111710135189153.pdf)定义组合价 S＝300×IF−200×IM，单位元，买入取IF卖一与IM买一，退出取反向盘口。名义116.55万对118.096万元，接近等金额，仍有行业和市场敏感度差异。[24日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)至25日，S从−31,700到−15,460，多腿亏6,600、空腿赚22,840。现货复刻赚18,782.49，基差吃掉2,542.49。上证50更抗跌，但按[IH2701收盘2742点](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)算，一手82.26万元，配一手IM留下35.836万元名义净空，IF组合仅1.546万元。若只空IM，反弹[24日的64.6点](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)即毛亏12,920元，风险更依赖市场整体方向。

- 开仓仅看一次。12月28日10:00，按同步行情和25日名单，以当日已交易且有有效涨跌的真实成分累计成交额计算，要求300的上涨股成交占比仍高于1000。若两组行情不全或不领先就撤。通过后只在10:00至10:05等两腿足量、同步、可锁定的 S 在−22,500至−21,600元，最多一组。盘初到成交前若可平价已≤−29,640或≥−11,140，或窗口结束，取消。不能锁两腿就放弃。两项分别约束防守是否仍在和买价是否值得，未来先后顺序目前未知。
- 成交后按可平价首次到−11,140止盈，跌至−29,640止损，余仓14:55退，不加仓。目标取周五最好的5分钟收盘价差，止损取周五收盘再走一遍[23日至24日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet)的−14,180元。盘初观察半小时和五分钟限时均是本次执行假设。若IM仍为5904.8，IF为3863.2可得−22,000，价差有交集，实际还须成分条件成立。
- [IF](https://chinaexchangecirculars.com/zh/parameters/cffex/if/)与[IM](https://chinaexchangecirculars.com/zh/parameters/cffex/im/)12月24日参数转录按开仓万分之0.23、平今万分之2.3，名义近似不变合计594元。四次单腿各一跳合计200元，余206元预留加佣和资金占用，全程取1,000元，压力1,200元。按两腿各12%未抵扣约占28.16万元，实盘先核当日费率、限幅与交易时段。以下均为一组，参考收盘不代表成交。

| 买入S，元 | 目标净利 | 计划净损 | 净盈亏比 / 二态保本胜率 | 14:55回到−15460 |
|---|---:|---:|---:|---:|
| −15460 | 3320 | 15180 | 0.22 / 82.05% | −1000 |
| −22500 | 10360 | 8140 | 1.27 / 44.00% | +6040 |
| −21600 | 9460 | 9040 | 1.05 / 48.86% | +5140 |

二态门槛不代表胜率。压力成本下等盈亏要求 S≤−21,590元，按20元组合步幅向下取整。在−21,600买入时，压力净利9,260元、净损9,240元，全程再多花10元就只剩一比一。因此实际预计总成本高于1,200元即放弃。下界限制回撤深度，约为前一日逆向变化的一半。若反弹只到周五收盘，限价入场也仅赚5,140至6,040元。周五09:40的五分钟价差已经越过未来撤销线，即便随后回到区间，也不能当作策略盈利样本。若S在−22,000入、跳到周五09:40的−34,080才可平，净亏13,080元。即使300相对跑赢，贴水变化或一腿未成交也能亏钱。极端情况下以上日结算为基准，IF连续下限、IM连续上限，每日各按10%且结算跟随限价，从周五收盘参考起一轮、两轮约亏23.46万、46.97万元，保证金可追缴。限价条件只是控制第一笔的代价。若真实防守没有延续，便宜也不做。
