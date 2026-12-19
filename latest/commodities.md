# 商品 Radar｜欧线运价还要涨多少，才够期货交割？

北京时间 **2026-12-19 10:12** 截点。中国商品数据采用 [China-Commodities-Engine 固定提交 64d30240868fd4710a7bd513c1725624373a648b](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/radar_manifest.json)。下文日期均为北京时间，海外当地日期另注。公开材料于当日10:14起回查，只采用截点前已公布的信息。

## 1. 一句话结论

**继续空仓。** [EC2612 收2842点](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-004.json)，余两次[离港运价定盘](https://www.sse.net.cn/index/scfisTrace)平均须达3014.5点。21日若不高于2800点，次日重估空单，报价跌穿成本线就放弃。

## 2. 数据质量与覆盖数表

换成前收比较，商品由多数上涨转为多数下跌。能确认的强势集中在少数产业链，跨板块追多缺乏依据。

| 范围 | 可用观测 | 可以据此判断什么 |
|---|---|---|
| [全表](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/radar_screen.json)与[合约明细](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json) | 12月18日15:00日终，期货18:04生成。19日09:46生成筛选表，行情最晚至02:30 | 仓内77个不同品种，能源化工含航运26、农牧油料14、有色贵金属14、黑色建材10、软商品及特色农产10、新能源材料3。逐行核过品种、月份、换月及质量标记 |
| [前日原件](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/snapshots/2026-12-17.json)、[18日期货](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-001.json)与[结算核查](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/field_quality/part-001.json) | 17、18日均806份合约，全数配对，无新增、退出或缺持仓。Wind日终检查字段齐691份 | 17日结算均与18日昨结一致。18日尚无后续昨结可验，未发现已知冲突。5个主力无成交，价格持平仅作记录 |
| [夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-001.json)及[概览](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/overview.json) | 周五夜盘归12月21日，506份有正成交五分钟线，300份无，主力55/77有记录 | 用最后一根有成交、已完成的五分钟线，按合约核时刻。无记录含无夜盘制度，不能推断夜盘持仓。合约参数部分缺失，具体品种另核规则 |
| [期权目录](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/options_index/part-002.json)及[质量分组](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/options_quality/part-001.json) | 18日18:06，目录5094份，64个品种抽取450份。19日09:35生成的[明细](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_details/part-001.json)及[覆盖](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_details/part-007.json)内，410份双边、30份单边、10份无日盘逐笔 | 64个分品种样本合计，IV、Delta、Gamma分别为351/450、436/450、436/450。351份成交合约三项各351/351，零成交99份分别为0、85、85，成交量未知0。只做局部定价 |
| 仓外新挂牌 | [上期所11月27日期货通知](https://www.shfe.com.cn/publicnotice/notice/202611/t20261127_834270.html)列CM2705至2712八个月份，[期权通知](https://www.shfe.com.cn/publicnotice/notice/202611/t20261127_834271.html)列5、6月标的 | 瓦楞原纸18日日盘挂牌，期权21:00才上市。独立补看，首日没有同月前收，不能加入上述可比统计 |

仓单取Wind按品种报送的原生数量，交易所全表未逐项复核。运价、钢厂调查、境内现货与海外油价按各自发布日列在对应章节。合约结算、盘中现货报价及仓单变化不直接相减作可成交基差。

## 3. 商品仪表盘

**26个品种收盘下跌，结算却上涨，一个反向例子也没有。** 下表收涨幅用同合约17日收盘，结涨幅用17日结算，五日用11日至18日同合约结算。价格为人民币元/吨，银为元/千克，油为元/桶，欧线为点。持仓变化按手，前列当日主力，后列全部可比月。

| 板块与期货原件 | 合约 | 收／结 | 收日涨幅% | 结日／五日% | 主力／全月增减 |
|---|---|---:|---:|---:|---:|
| [航运·欧线](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-004.json) | EC2701 | 3840／3777.5 | +2.69 | +1.76／+6.66 | −168／+1183 |
| [能源·原油](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-005.json) | SC2702 | 582.4／581.7 | +0.54 | +3.39／+1.43 | −662／−450 |
| [能源·液化气](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-007.json) | PG2702 | 5916／5882 | +2.05 | +4.83／+3.90 | +3842／−2629 |
| [有色·铜](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-002.json) | CU2702 | 90880／91160 | −0.37 | +1.58／+0.31 | +1875／−7189 |
| [贵金属·银](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-001.json) | AG2702 | 10216／10351 | −1.28 | +2.60／−2.04 | −822／+1894 |
| [新能源·多晶硅](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-011.json) | PS2704 | 35400／34520 | +4.73 | +2.18／+10.25 | +4778／−388 |
| [新能源·碳酸锂](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-011.json) | LC2705 | 91500／91780 | +0.73 | +1.71／+12.86 | +3919／−1314 |
| [黑色·焦煤](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-006.json) | JM2705 | 1362／1377.5 | −3.37 | −1.50／+2.84 | −3270／−34620 |
| [黑色·焦炭](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-006.json) | J2705 | 1973／2000.5 | −3.19 | −1.33／+2.28 | +267／−11011 |
| [黑色·螺纹](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-003.json) | RB2705 | 2947／2959 | −0.67 | −0.24／−0.77 | +66886／+54807 |
| [农品·豆粕](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-007.json) | M2705 | 2902／2896 | +1.54 | +1.69／−0.79 | −35900／−119349 |
| [农品·菜油](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-009.json) | OI705 | 9195／9262 | −0.35 | +0.60／−2.36 | +5201／−14569 |
| [果品·苹果](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-008.json) | AP705 | 4920／4899 | +3.23 | +2.70／+1.81 | −14907／−16501 |

五日与移仓复核见[郑商所前段](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/report/part-017.json)、[后段](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/report/part-018.json)、[大商所](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/report/part-019.json)、[广期所、能源中心及上期所](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/report/part-020.json)、[螺纹](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/report/part-021.json)与[各月差分](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json)。77个主力收盘口径涨跌平29／43／5，结算55／15／7。反号26/77，两边均非零时26/70，至少一边零7，缺值0。持仓主力增减平44／28／5，全月26／46／5，反号28/77，双非零28/72，双零5，缺值0。仅三项主力切换，原主力CU2701、J2701、OI703分别减10744、11228、11897手。PG近次月配对也变了，不能直接读滚动价差。

把[17日收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/snapshots/2026-12-17.json)、[17日晚至18日凌晨](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/night_session/2026-12-18.json)、18日日盘和此后周五夜盘分开，铜和银的日盘回落尤其明显。每段括号列较前一列的价格增量，末列两数均为周五夜盘收益。

| 合约 | 17日收 | 首夜末值 | 18日收 | 次夜末值 | 对18日收／结% |
|---|---:|---:|---:|---:|---:|
| [PG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-015.json) 23:00 | 5797 | 5868（+71） | 5916（+48） | 5950（+34） | +0.57／+1.16 |
| [JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-010.json) 23:00 | 1409.5 | 1389（−20.5） | 1362（−27） | 1362（0） | 0／−1.13 |
| [CU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-006.json) 01:00 | 91220 | 91610（+390） | 90880（−730） | 91210（+330） | +0.36／+0.05 |
| [AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-001.json) 02:30 | 10348 | 10457（+109） | 10216（−241） | 10284（+68） | +0.67／−0.65 |
| [SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-020.json) 02:30 | 579.3 | 582.8（+3.5） | 582.4（−0.4） | 587.4（+5） | +0.86／+0.98 |

[瓦楞原纸挂牌基准](https://www.shfe.com.cn/publicnotice/notice/202612/t20261217_834522.html)为2580，[时代周报18日19:12](https://cj.sina.com.cn/articles/view/1644119190/61ff449602002rer7)报CM2705收2702，较基准涨4.73%，和多晶硅收盘涨幅相同，起点不同。[东方财富23:00](https://qhweb.eastmoney.com/news/202612183959414250.html)仅称主力小涨，就CM2705夜盘末价与新期权双边报价，外部检索未获得可靠数据，待首个可比日看量价及远月升水。

## 4. 当前供需与合约定价的分歧

**欧线近月最大的风险是提价进入提单的速度。** [上期能源标准合约，2026年2月10日](https://www.shfe.com.cn/regulation/ineregulation/businessmethods/others/202308/t20230811_800624.html)与[本批到期日](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/contract_meta/part-005.json)给出EC2612于12月28日、EC2701于1月25日现金交割。按[交易所《80问》第24至26及57问，2025年11月文件](https://www.shfe.com.cn/products/futures/index_f/ec_f/manual/202511/P020251118364288519657.pdf#page=36)，取最后交易日及之前两次发布的SCFIS欧线均值。指数以此前周一至周日实际离港提单分箱型处理，再加权，[常规周一15:05发布](https://www.sse.net.cn/cninfo/notice/index/202503/P020250326656452540179.pdf#page=7)。合约月份和跳动单位采用新合约。

[航交所四期表](https://www.sse.net.cn/index/scfisTrace)中12月7日、14日分别为2268.80、2497.00点。设21日、28日读数为X、Y，对应12月14—20日、21—27日离港。按[18日收盘与结算](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-004.json)，收盘要求 X＋Y＝3×2842−2497＝6029，余两次平均比2497高20.72%，按结算2830则只需2996.5。EC2612从[前收2827](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/snapshots/2026-12-17.json)升0.53%，结算对2823升0.25%，成交76手、持仓1009手，减24手。相比之下，[欧线七个月份](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json)合计从46525升至47708手，3月和4月分别增864和491手。1月成交12499手，收盘较12月高998点，远近不共用定盘，溢价没有强制收敛关系。

**把一个港的涨幅映射到整个航线，结论可以反向。** [Drewry 12月17日周报](https://www.drewry.co.uk/maritime-research-opinion-browser/world-container-index-assessed-by-drewry)报上海至鹿特丹40尺箱4869美元，亚欧及地中海线下周已宣布停航从3班减到1班。前两周同一路线为[12月3日3994美元](https://www.thedcn.com.au/news/world-container-index-3-december-2026?hs_amp=true)、[10日4244美元](https://www.thedcn.com.au/news/world-container-index-10-december-2026)，由澳洲航运媒体DCN转引。用涨幅做压力测试，不把美元报价换成指数点。

| 订舱涨幅如何进入离港结算 | X | Y | 三期均值 | 对2842 |
|---|---:|---:|---:|---:|
| 晚一周，依次传入4244/3994及4869/4244的变化 | 2653 | 3044 | 2731 | −111 |
| 当周全传14.73%，下一周持平 | 2865 | 2865 | 2742 | −100 |
| 当周与下周各涨14.73% | 2865 | 3287 | 2883 | +41 |
| 沿用上周传导倍数，当周涨23.66%，随后持平 | 3088 | 3088 | 2891 | +49 |

上周定盘增长10.06%，同期鹿特丹涨6.26%，比值1.607。若次周持平，抵消近月升水只需1.407倍。单周比值混有船期、箱型和港口差异，远不足以估算稳定弹性。即使先传入14.73%，最后一期也只需再涨10.46%便能抵收盘，空方承担的风险很具体。

周五收盘后，[三态速递18日19:08](https://www.sfcservice.com/message-9952.html)转引SCFI，欧洲20尺从2969增至3049美元，涨幅由13.19%降至2.69%，[自由财经15:58](https://ec.ltn.com.tw/article/breakingnews/5676982)同报。两者同源，[航交所公开页](https://www.sse.net.cn/index/singleIndex?indexType=scfi)的欧洲分箱价格留空。40尺能核到11日4707美元，18日同项外部检索未获得可靠数据。小箱减速支持等待做空，大箱传导仍可能更快，不能直接相加。

[马士基11月25日](https://www.maersk.com/news/articles/2026/11/25/revise-peak-season-surcharge-far-east-asia-north-europe)及[12月14日](https://www.maersk.com/news/articles/2026/12/14/pss-update-far-east-asia-to-north-europe-jan)通知，远东至北欧40尺旺季附加费从12月14日计价的1500美元调至1月1日的2000美元。增量500美元约为4869的10.3%，不能把已含附加费的报价再加2000。1月计价的涨幅无法倒填12月离港提单，且单家费表不代表全市场兑现。1月合约隐含三期均值较本周定盘高53.8%，仍要看实际承运量、底价与附加费同时怎样变。

## 5. 产业链图

四条链里，铜的近端紧张有现货呼应，黑色则是需求与原料库存同时下降。以下仓单均来自[12月18日Wind品种记录及17日对比](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-018.json)，沿用各自原生单位，只比较同品种前后。

**电解铜 → 可交割货源 → 月差。** [Mysteel上海12月18日10:50](https://list1.mysteel.com/zhishi/shstjg.html)报平水铜升水3000—3100元/吨。仓单从22771减至13406，降41.1%。[CU2701和CU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-002.json)收盘92900和90880，相差2020元/吨。[19日01:00](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-006.json)为93360和91210，升水扩大到2150。近端购料贵、远期成本低，未锁价的加工厂先受压。反过来，注销后货物仍可能留在社会库存，早盘升水也不能直接加到收盘月差。后续若注册恢复且现货升水回落，远近价差反而容易收窄。

**原油与液化气 → 到港替代成本 → 下游利润。** [周五夜盘原油](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-020.json)1月减2月价差由日收588.6−582.4降到592−587.4，即6.2缩到4.6元/桶。[液化气同月差](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-015.json)由6156−5916降到6170−5950，即240缩到220元/吨。SC仓单3181000持平，PG从7078增至7491。两品种都涨，近端都跑输，海外成本抬升比近月抢货更能解释相对价格。下游产品不能同步提价时，液化气加工利润先受挤压。需看到到港减少、仓单转降且近月重获领先，才重审即时短缺。

**焦煤 → 焦炭 → 钢材。** [Mysteel 12月18日19:07周度调查](https://cj.sina.com.cn/articles/view/2299163722/890a744a02702j87f)显示247家钢厂日均铁水224.49万吨，周减2.31万吨，盈利率9.52%。钢厂炼焦煤库存711.33万吨，周减2.93万吨，焦炭库存556.64万吨，周减5.09万吨。JM仓单396降至16与库存下行同向，可能有短期补库需求。低盈利率限制持续提产。5月双焦日跌超过3%，但五日结算仍涨，库存下降时追空面临补库挤压。铁水与库存同时转升才是主动补库更强的证据。

**多晶硅 → 硅片 → 组件。** [华泰期货12月18日09:42转引SMM周度数据](https://finance.sina.com.cn/money/future/fmnews/2026-12-18/doc-inkephrn3181323.shtml)，硅料库存39万吨，环比增0.50%，周产1.95万吨，环比降1.02%，硅片库存27.71GW，增0.22%。调查未列单独采样日，只作存量情景。库存约等于20周产出，若产量持平、四周要消化一成库存，同口径周出货需2.925万吨，高于周产50%。这是检验减产力度的假设，并非期价唯一隐含值。PS仓单11280持平，4月增4778手同时1月减4643手。[4月五日上涨10.25%](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/market_state/part-010.json)能反映供给收缩预期，尚不能证明组件需求带动上游利润。本周最值得追的是厂库和硅片库存能否同时下降。

豆粕、苹果都出现收盘上涨、持仓下降，先查油厂提货及冷库实销，再判需求。[光大期货18日09:36](https://finance.sina.com.cn/money/future/fmnews/2026-12-18/doc-inkephqr1275716.shtml)对前一日的描述仍是进口成本抬升与现货偏弱并存。锂五日涨幅领先，仓单仅9992降至9902，全月持仓下滑，需看排产是否兑现。银夜盘仍低于日结，不能拿结算涨幅作追多理由。

## 6. 统一机会榜

优先观察短期内能用实际结算验证的合约。两项均无新仓，空仓作为比较基准。分数衡量研究优先级，各分项上限列于表头。

| 工具、方向与参考时点 | 检验期 | 逻辑25 | 赔率25 | 催化20 | 价格15 | 拥挤15 | 总分与行动 |
|---|---|---:|---:|---:|---:|---:|---|
| 空EC2612一手，18日15:00收2842点 | 22日至28日交割 | 16 | — | 19 | 6 | 3 | 总分留空，传导速度和费用可翻转正负，只重估 |
| 多CU2701、空CU2702各一手，19日01:00差2150元/吨 | 22至28日日盘 | 17 | — | 8 | 5 | 6 | 总分留空，去仓单与价差扩大同时发生，缺继续扩大的幅度依据 |

欧线只有小箱涨幅放慢与运力恢复预期构成产业方向支持，按一层计，上限59。三期均值使催化明确，但近月成交稀少，不能从持仓识别对手。铜有近远月价差走强、交割货源减少及现货升水，后两项可能反映同一供应冲击，保守按价格与可交割货源两层，上限69。两者均缺少稳健的成本后收益依据，赔率和总分留空。运费上升、进口受阻会同时推高航运和近月铜的风险，不能据方向相反假定两者对冲。

## 7. 最多三张完整研究／交易卡

### EC2612空头研究卡｜定盘走弱后，空头可能已卖不到好价

**周一读数走弱、周二价格不跟跌、最后一周又不能猛涨，三者要同时满足。** 目前第一项尚未公布，后两项也不能预先假定。本卡只说明什么价格会改变判断。

| 项目 | 观察与放弃条件 |
|---|---|
| 口径与时钟 | 卖出1手，每点50元，最小变动0.5点。21日15:05看航交所，22日09:00起才用连续竞价实际可卖一手的买价B测试。如只剩卖价或没有足量买盘，取消。不回填周五或周一收盘价 |
| 重估界限 | X≤2800且B高于下述成本线，再核大箱订舱能否维持高涨幅。2800取约12.1%周涨幅，位于上次定盘涨幅和本周鹿特丹涨幅之间，也接近以2842卖出所容许的上限。X更高、发布异常、航线出现新的中断或当日无可用价格，均放弃 |
| 退出假设 | 未触发风险退出才持至28日现金交割。按实际卖价加周五高低差22点作风险尺度，例如22日以2842卖出，反向至2864尝试回补，假设多付2点至2866。其后不再计交割收益。价格跳过、买不回或停板均可能扩大损失 |

成本用[中信建投期货公示，网页未列更新日](https://www.cfc108.com/zxjtqh/kfzx/rszn/gssxfgs/index.shtml)作压力样本，开仓、隔日平仓各万24，平今万48，交割万0.4，非个人费率。B采用实际卖出价，已计开仓让价。保证金按32%占用、年化2.5%六天约19元，取20元，提前退出也保守预留。到期价 D＝(2497＋X＋Y)/3，净利为 **50×(0.9976B−1.00004D)−20**。人民币结算，不展期。

两列价格分别沿用周五收盘与结算作重新报价的试算，不预设能卖到。固定X＝2800，分别用小箱最新涨幅、鹿特丹最新涨幅及上一周放大倍数作末周压力，互为替代情景。人民币元/手，未提前退出。

| 末周情景 | Y | D | B＝2842净损益 | B＝2830净损益 |
|---|---:|---:|---:|---:|
| 涨2.69%，空方有利 | 2875.45 | 2724.15 | +5526 | +4928 |
| 涨14.73%，按大箱等比例传入 | 3212.35 | 2836.45 | −89 | −688 |
| 涨23.66%，放大传导 | 3462.60 | 2919.87 | −4260 | −4859 |

**最容易错的地方是把5.55点毛利当成可赚的价差。** 中间情景毛利278元，开仓约341元，交割约6元，加资金20元，全程约367元。B＝2842时Y要低于3207点附近才赚钱。若末周涨幅固定为14.73%，联立条件为 X≤2800 且 B＞{1.00004×[2497＋2.147267X]/3＋0.4}/0.9976。固定B＝2842，X须低于约2797.51。固定X＝2800，报价至少2844，已经高于周五最高2842。若确认后真能卖到2844，有利、中间、不利三种到期净损益分别为+5626、+11、−4160元。中间情景连一跳25元的让价都承担不起。即使开仓费减半，2842卖出也只剩81元，跌两点再卖就亏。弱定盘若让价格先降到2830，空头判断正确也可能亏钱。

只取有利与放大两端，2842的净盈亏比1.30、两状态保本胜率43.5%。卖价降至2830时，两项分别变成1.01、49.6%，均未估实际胜率。若在2866回补，2842开仓的平今净亏2249元、隔夜净亏1905元。若隔夜原价退出仍损702元。2844卖出、2868回补，则平今亏2250、隔夜亏1905元。按2842卖出、平今退出和有利到期两种路径，盈亏比2.46、保本门槛28.9%，但这忽略中途触及风险线后本可获利及无法成交的路径，不能替代上表。

[华创期货12月18日参数表](https://www.hcqh.net/news/view/20360)与[合约原始参数](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/contract_meta/part-005.json)对应的EC2612限幅20%、交易所保证金22%，华创示例32%，按2842约31262和45472元。[上期能源7月6日修订风险细则第16、17、85至87条](https://www.shfe.cn/regulation/ineregulation/businessmethods/riskcontrol/202607/t20260721_832649.html)规定，最后交易日前第七、第二个交易日起保证金底线20%、30%，客户一般限仓360、120手。12月23日结算起30%底线对应42630元，低于示例公司原标准。最后交易日限幅20%。

若20%为首日正常幅度，出现规则定义的单边市后，次日扩至23%，再同向单边则第三日25%，对应保证金至少25%、27%，遇更高标准取高。按上次结算2830独立压力测试，假设结算连续封上涨停，理论价格约3396、4177点，2842空头浮亏约2.77万、6.68万元，另需补足保证金。未计价格取整或临时调整。仅触及涨停不自动扩板，不能把风险退出当作损失上限。

**同一持有期的替代。** 另空一手EC2701虽更易成交，但到28日仍不锁定1月结算。[同合约20日结算波动率30.16%](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/market_state/part-011.json)按五个交易日折约163点，以3840作参考，末价3677／3840／4003，开平各万24、另预留资金25元，净约+7223／−947／−9116元，尚未扣额外让价。下行压力高于近月，1月提价还在生效前，不能用它替代12月定盘。

跨产业中更强的是铜正套。按[上期所铜合约5吨](https://www.shfe.com.cn/index/othercontents/2026_Futures-Options/)及[当日参数](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/contract_meta/part-002.json)，两腿名义合计922850元，依华创表的交易所标准11%，双边不抵扣约占101514元。固定2月91210，以1月升跌300元测试，约为近两晚月差变化490元的六成。按公示每边万2共约369元、四次成交各让10元/吨共200元、资金70元（按双腿各预留18%、年化2.5%六天取整），价差到2450／2150／1850每组约赚861／亏639／亏2139元。要再扩约128元/吨才保本。一旦回到首夜1660，损失约3089元。若两腿脱钩，以当前参考价分别逆向变动9%压力估算，毛损约8.31万元，实际限价以各自昨结算，不等于保证金封顶。空仓的增量损益为零，不用承担两腿错时、保证金及近月交割挤压。因此优先空仓。

## 8. 商品期权专项

[欧线样本](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json)无配套期权，不能用油价期权封顶运费风险。原油本身则面临另一问题，判断油价上涨，也可能因波动率回落而亏钱。

[SC2702期权原始样本](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/options_INE_SC/part-001.json)共10份、9份有成交，均为2027年1月13日到期。[上期能源原油期权合约](https://www.shfe.com.cn/upload/20210810/1628562594419.pdf#page=1)为美式，每手1000桶。18日按期货结算581.7选580行权价，固定认购、认沽各一手。Wind报告IV为41.68%、41.51%，均值41.60%。[11月23日至12月18日同合约20次结算收益](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/market_state/part-011.json)样本标准差乘√252为39.41%。历史窗口与余下26个日历日不同，2.18个百分点的差额不支持卖波动。

- 580购、沽成交538、503手，持仓389、140手。630购Delta为0.2612，540沽为−0.2382，以绝对Delta 0.25为目标，均在本次允许偏差0.02以内，IV分别42.43%、43.63%，购减沽风险逆转为−1.20波动率点。若收紧至0.01则两翼均不合格。单一到期不推期限斜率或做市商仓位。
- 580购、沽收盘26.8、24.3，结算30.45、28.75元/桶。14:59:48、14:59:02历史卖价27.4、25.1，合计52.5只作成本参照，既不同步，也不能在夜盘标的升到587.4后沿用日盘Delta。

为隔离时间损耗，以18日收盘582.4为起点，假设持至25日日盘、还剩19天，用600步美式期货二叉树，年化利率2%、实际日数除365、固定580双腿同一IV，不做动态对冲。按同一模型，标的夜盘移至587.4后，剩约25.52天，购沽Delta约+0.57／−0.43，仅作敏感性，未读取夜盘期权成交。下表为退出模型合价，元/桶，开平另按前述公示每腿每次40元，共0.16元/桶，未计额外让价。

| 25日标的假设 | IV回落到30% | IV保持41.595% | IV升至55% |
|---|---:|---:|---:|
| 跌至552 | 38.61 | 48.50 | 60.92 |
| 持平582.4 | 31.77 | 44.01 | 58.15 |
| 涨至613 | 42.62 | 52.56 | 65.35 |

即使涨约5.3%，波动率不变也至多值得付52.40元/桶，低于异时报价合计，若IV跌到30%则一组约亏1万元。持平、IV不变约亏8650元。以结算合计59.2作成本更贵，平盘即使IV升至55%也回不了本。若仅持有580购，历史卖价27.4，涨至613且IV为30%时模型价37.80，方向更直接。期货每涨跌1元每手相应盈亏1000元，无时间耗损，却敞口承受跳空。

到期单算，按52.5假设成本、未计费，双买须突破527.5或632.5才覆盖支出，行权后留下的期货头寸仍需处理。油运中断可能导致跳空，恢复通航也会压缩事件溢价。没有足够证据显示波幅能持续覆盖双买成本，也不裸卖这个尾部风险。

## 9. 下一合法交易窗口风险地图

**周末没有国内商品夜盘，周一日盘先交易，欧线定盘随后才揭晓。** [上期所2026休市表](https://www.shfe.com.cn/services/calenderandholidays/holiday/)及[交易时间](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)显示，12月21日EC于08:55申报、08:59进入撮合、09:00连续交易，15:00结束，无夜盘。SC、CU、AG等归周一的夜盘已经发生，下一段日盘09:00开始。大商所夜盘时段另据[液化气手册](https://www.itf.com.cn/upfile/news/2026/7/2/202672938483085.pdf#page=21)和[焦煤12月18日日历](https://marketsopen.today/zh/dce/jm)交叉核对，均与仓内23:00末值相容。

18日日盘已有17日鹿特丹运价和马士基通知，18日收盘后才核得周五小箱涨幅。EC没有周五晚的再定价，周一可能直接跳过有利卖价。铜夜盘已交易了部分现货紧张，扩大后的月差留给新仓的空间更小。

[路透12月18日油市结算报道](https://www.reuters.com/business/energy/oil-slips-middle-east-tanker-attacks-reboot-risk-premium-2026-12-18/)报布伦特近月每桶90.01美元，涨0.4%。[ICE日结规则](https://www.ice.com/products/219/Brent-Crude-Futures.)采用伦敦19:28起两分钟，冬令时为北京19日03:28—03:30，晚于SC末值一小时。海外全天涨幅与国内夜盘重叠，不可再加一遍，也不按汇率直接换算内外套利。若周末运力再受扰动，油价与运价会同时重估，欧线空头先受损，铜的进口成本和国内需求却可能反向，不能把油、铜作为确定保护。

## 10. 未来24小时／7天事件

最先改变近月估值的是已经离港的提单。以下为北京时间，事件落地后仍按第7章重新核算。

| 窗口 | 会改变判断的结果 |
|---|---|
| 至20日10:12 | 监测班轮改道、停航及附加费执行。周末尚未结束本期离港采样，单份宣价不能替代定盘 |
| 21日15:05 | SCFIS公布第二个交割样本。直接从6029扣去读数就得到按周五收盘所需的末次点位，再按最新卖出条件修正。首个可交易这一读数的连续竞价窗口在22日 |
| 21日至25日各日盘后 | 看铜仓单能否继续减少、次日上午上海升水能否走强，若仓单回流、升水走弱则撤掉正套观察。复核油厂提货和硅料厂库，去库才提高反弹可信度 |
| 23日结算及23:30 | EC2612提高保证金底线。按[美国EIA发布日程](https://www.eia.gov/petroleum/supply/weekly/schedule.php)，周三美东10:30即北京23:30为常规石油周报时间。若原油和成品油同步去库，且SC近端重新走强，才上调短缺判断 |
| 至26日10:12 | 查上海至北欧大箱新成交及实际停航。按周五参考，若第二期约2865，末期超过约3164才把三期均值推过2842。12月28日最终公布与交割在七天之外，届时收盘后无法按已知定盘补救 |

## 11. 最终行动四行

A. **继续空仓**，运价传导速度足以改变欧线交割盈亏方向，铜近端紧张也已部分反映在月差中。

B. 若21日15:05欧线定盘不高于2800点，22日按第7章用EC2612一手实际可卖价重估做空，未超过成本线或无买盘即放弃。

C. 21日至25日观察多CU2701、空CU2702，仓单回流且升水转弱就取消。

D. 回避用空EC2701代替12月交割交易，也不追买或裸卖SC2702行权价580的跨式组合。
