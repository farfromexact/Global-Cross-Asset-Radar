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
