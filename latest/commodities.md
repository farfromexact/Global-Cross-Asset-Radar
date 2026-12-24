# 商品 Radar｜三月玉米已跌到哪里，反弹到哪里才值得空

北京时间 **2026-12-24 15:59** ｜ 研究 v27，收件规则 v26 ｜ 12月24日收盘研究

[商品仓 bb8ea4168d2843c5e288434ae84bceab4040097b](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/radar_manifest.json)。商品15:53:58 已发布。无统一快照时刻，以下按各块实际源日。

## 1. 一句话结论

**继续空仓。** 最怕错过三月玉米 C2703 直接再跌12元，一手少赚90元。增产遇上仓单增加，但按[今收2126](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/latest.json)追空，目标净赚100元、计划亏290元。只卖反弹。

【C1｜触发12月25日交易日连续交易中C2703首现可卖价2138至2142且按本卡估算每手往返总成本不超30元；撤销成交前或同时期价触及2120及以下或2143及以上、官方新发东北玉米增储开收公告、条款复核不符或到25日14:55】

## 2. 数据质量与覆盖数表

**今天足以判断不同月份的定价和行情分布。短期最缺的是东北农户到底以多快的速度把余粮卖给工厂。** 以下外部材料于北京时间12月24日16:00起回查，仅采截点前已公布的观测。统计局旬价、企业样本与交易所交割货分开使用。

| 证据 | 实际范围与时间 | 能支持的判断 |
|---|---|---|
| [全品种表](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/radar_screen.json)、[日终原表](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/report_input_latest.json) | 12月24日15:00收盘，15:53生成筛选。77个品种，[23日](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/snapshots/2026-12-23.json)至[24日](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/latest.json)相同806个合约，无增退。只换了一次主力 | 可看同合约与全月变化。仓内未列的[瓦楞原纸](https://fee.suiqierdong.com/shfe/cm/)及[氢氧化锂](https://fee.suiqierdong.com/gfex/li/)23日收盘分别为2686和81680元/吨。另查宽源24日14:41:22的[CM2705报2688](https://www.quantcont.com/shouxufei/heyue/cm)、[LI2706报80460](https://www.quantcont.com/shouxufei/heyue/li)，分别约+0.07%、−1.49%。这是盘中旁证，不混入77种收盘排名 |
| [结算回查](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/wind_daily/field_quality.json)、[跨源核对](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/crosschecks/futures_latest.json) | 截至24日20个交易日80组未发现前结冲突，10组仍待后续同合约昨结核实。跨源表停在11月11日 | 今结可作当批观测，未获次日验证。仓单按Wind品种单位，不作全社会库存 |
| [夜盘五分钟记录](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/night_session/latest.json) | 23日晚起，归24日，536合约有夜盘记录，270条标无夜间交易。主力55条有末值、22条无 | 可拆夜间到日间价格。未获得同步夜间持仓，不猜开平仓，也不拿它当第二条方向证据 |
| [期权质量与有效分母](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/options/quality_latest.json) | 24日64品种450条，IV 365、Delta和Gamma各438。正成交63品种366条，三者365、366、366。未知成交量0 | [AD2702P19100](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/options/latest_shards/2026-12-24/SHFE/AD.json.gz)有1手成交却缺IV，保留成交。零成交84条。各品种仅评已抽到的月份与执行价 |
| [主力条款](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/contract_terms.json)、[当日合约档案](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/contract_meta.json) | 主力77个按24日日终代码取乘数，最小跳动另查静态参考与交易所规则 | 非主力另核。历史盘口不作今晚可成交报价，参数变化会改变可承担手数和费用 |

## 3. 商品仪表盘

**强势集中在贵金属，油品和锂偏弱。** 同月收盘收益按仓内分组取中位数，有色与贵金属14种为+0.98%，能源与化工26种为−0.43%，新能源与材料3种为−1.03%。[逐月变化](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/commodity_context.json)与[24日收盘和结算](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/latest.json)对[昨日](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/snapshots/2026-12-23.json)，五日用同月结算对[17日](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/snapshots/2026-12-17.json)。变化单位为%，持仓变化为手，正数只表示未平仓增加。

| 板块 | 品种合约 | 报价 | 收／结 | 收对前收／结对昨结 | 五日结 | 主力增仓／全月净变 |
|---|---|---|---:|---:|---:|---:|
| 农产品、油脂油料、饲料和畜牧 | 玉米 C2703 | 元/吨 | 2126 / 2127 | -0.56 / -0.70 | -1.76 | +100666 / +138106 |
| 软商品与特色农产品 | 花生 PK703 | 元/吨 | 7352 / 7394 | -1.74 / -1.39 | -2.51 | +60515 / +84684 |
|  | 红枣 CJ705 | 元/吨 | 5080 / 5175 | -2.78 / -1.99 | +1.77 | +11398 / +8218 |
| 能源与化工 | 原油 SC2702 | 元/桶 | 568 / 572.7 | -3.24 / -4.29 | +1.80 | -370 / +207 |
|  | 低硫燃料油 LU2702 | 元/吨 | 4487 / 4556 | -3.71 / -3.72 | -0.09 | -2773 / -2252 |
|  | 丁二烯橡胶 BR2702 | 元/吨 | 16985 / 16645 | +2.75 / -1.10 | +0.33 | -36 / +4524 |
| 黑色与建材 | 焦煤 JM2705 | 元/吨 | 1391 / 1421 | -0.29 / +2.67 | +1.61 | +12073 / +3871 |
|  | 螺纹钢 RB2705 | 元/吨 | 2958 / 2975 | -0.17 / +0.40 | +0.30 | -2330 / -16240 |
| 有色与贵金属 | 铜 CU2702 | 元/吨 | 91870 / 91340 | +1.12 / +0.38 | +1.78 | +405 / +2248 |
|  | 黄金 AU2702 | 元/克 | 788.42 / 780.5 | +1.27 / +0.21 | -1.28 | -5070 / -2077 |
|  | 白银 AG2702 | 元/千克 | 10136 / 9931 | +3.21 / +0.79 | -1.57 | -10376 / +348 |
|  | 铂 PT2702 | 元/克 | 341.25 / 336.8 | +5.73 / +4.11 | +4.79 | +1629 / +2089 |
|  | 钯 PD2702 | 元/克 | 225.9 / 224.55 | +3.93 / +2.96 | +4.05 | +144 / +177 |
| 新能源与材料 | 碳酸锂 LC2705 | 元/吨 | 86680 / 89160 | -3.92 / -1.78 | -1.20 | +2818 / -5141 |
| 航运 | 集运指数（欧线） EC2703 | 指数点 | 2422.5 / 2571.5 | -6.23 / +1.30 | +12.39 | +1008 / -318 |

77组全部可比，收盘23涨47跌7平，结算27涨44跌6平。**严格反号20/77**，至少一端为零8组，两端均非零69组。主力持仓37增35减5平，全月32增40减5平，**反号15/77**，5组两端均零。两类比较均无缺值。806个合约中693个有成交。剔除无成交主力JR、PM、RI、WH、ZC，两类反号数仍为20和15，分母改为72。新主力欧线三月由2583.5收至2422.5，但结算2538.5升至2571.5。原主力EC2701收3870降至3769.5，结3832.5降至3826.5，减1512手。既不能拿一月的高价当三月昨收，也不能凭三月收跌就断言整条曲线出现抛售。

**最近已完成夜盘。** [同合约夜盘末根](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/night_session/latest.json)是价格路径的一站。末列单位与上表相同，第一段从前收起算，第二段直到日盘收盘。

| 合约 | 前收／前结 | 末值时刻及价格 | 夜对前收／前结 % | 夜段／日段增量 |
|---|---:|---|---:|---:|
| C2703 | 2138 / 2142 | 23日23:00，2127 | -0.51 / -0.70 | -11 / -1 |
| JM2705 | 1395 / 1384 | 23日23:00，1425.5 | +2.19 / +3.00 | +30.5 / -34.5 |
| SC2702 | 587 / 598.4 | 24日02:30，572 | -2.56 / -4.41 | -15 / -4 |
| BR2702 | 16530 / 16830 | 23日23:00，16520 | -0.06 / -1.84 | -10 / +465 |
| CU2702 | 90850 / 90990 | 24日01:00，90850 | +0.00 / -0.15 | +0 / +1020 |
| AU2702 | 778.56 / 778.9 | 24日02:30，780.6 | +0.26 / +0.22 | +2.04 / +7.82 |
| AG2702 | 9821 / 9853 | 24日02:30，9981 | +1.63 / +1.30 | +160 / +155 |

玉米12元跌幅中11元发生在夜盘，今天09:30公布的旬价不能解释此前的卖盘。原油也以夜跌为主。顺丁橡胶收涨结跌，夜后反弹才是主要变化。铂、钯和碳酸锂没有可拆的夜间末值。仅凭日间急涨追铂钯，或把锂主力增仓读成全市场加空，都缺同日下游采购的独立支持。后续先查成交升贴水和其他月份是否同向。

## 4. 当前供需与合约定价的分歧

**玉米有余粮，三月合约在今天的收盘价却没留下多少做空余地。** 以下外部资料于北京时间12月24日16:06至16:11查阅，只取15:59前已发布的内容。

**多出来的粮，谁能接住？** [农业农村部12月10日供需表](https://scs.moa.gov.cn/jcyj/202612/t20261210_6490149.htm)对2026/27市场年度估产30600万吨，进口600、出口1、消费30835，其中饲用20050，结余增加364。次日09:30，[国家统计局全年产量表1](https://www.stats.gov.cn/zwfwck/sjfb/202612/t20261211_1966059.html)报30990.7万吨。把当季收成替入10月至次年9月的粮食平衡表，其他项不变，结余增量由364推至754.7万吨。这是静态情景，并未调整损耗与消费。原表产区年度批发均价预估2300至2600元，地区、时段与合约均不同，不能直接当成三月合约的价格底。若只靠饲用消化新增390.7万吨，须比原预测多吃1.95%；若只靠进口收缩，进口要降至209.3万吨。储备采购能先移走自由流通粮，却不直接消灭全国库存。[商务部今天12:24发布的中美安排](https://www.mofcom.gov.cn/xwfb/rcxwfb/art/2026/art_ad459360529c4a17ac03431e17383c3c.html)将期限延至2027年7月10日，没有新增玉米采购吨数。三月与五月都在延长期内，不宜单凭这则消息押两个月份分化。

| 元旦前的争议 | 已有观测 | 对三月的约束 |
|---|---|---|
| 卖粮会不会集中 | [12月21日《粮油市场报》转引12月17日调查](https://m.bjgjlsjyzx.cn/lyxx-hy/f5488170-fd1b-11f1-848c-3d1972da68b9.html)显示，七省售粮25%，周增2个百分点，同比落后15个百分点。北港到货回升、发运放缓。95家深加工企业原粮库存350万吨，周增2.61%，连增六周 | 农户变现会碰上工厂压价，但销售慢也可能是惜售。149家企业周耗量与95家库存覆盖不同，不能相除算库存天数 |
| 谁会反手补库 | 同一报道的47家饲企库存27.54天，周增0.59天，仍低于去年8.2%。锦州港国二、14.5%水分报价2205元/吨，周持平；蛇口2330，涨10 | 低库存和降雪可能让销区先抢货。港口报价距截点约一周，水分、税运费与交割条件未对齐，不作同日基差 |
| 卖压反映了多少 | [统计局今天09:30发布的12月中旬流通价](https://www.stats.gov.cn/sj/zxfb/202612/t20261223_1966146.html)中，二等黄玉米2128.5元/吨，旬降8.9。[今天15时C2701、C2703、C2705](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-005.json)分别收2120、2126、2174 | 三月已接近全国旬均价，五月比三月贵48。若把三至五月简化成60天，按年息3%做敏感性，融资约10.5元/吨，剩37.5元仅容纳每天约0.63元的仓储、损耗及进出库合计。注册、注销及品质风险还在，不认定可套利 |

农业农村部同份12月供需报告既预计元旦前集中卖粮，也指出饲料企业刚性补库、储备轮换与适时启动增储的支撑。统计局同一黄玉米序列在[2024年12月下旬（次年1月4日发布）](https://www.stats.gov.cn/zwfwck/sjfb/202501/t20250103_1958140.html)较中旬跌23.2元，[2025年同期（次年1月4日发布）](https://www.stats.gov.cn/sj/zxfbhjd/202601/t20260104_1962240.html)仅跌2.8元。若只作压力映射，按一比一传到今天收盘，三月分别到2102.8和2123.2。要到2113，前一种需传导56%，后一种即便全传也不够一次3元/吨的往返成本。这两个年份给的是尺度，不能当作四天预测，实际可能早在期货上反映。[Wind仓单表，C行](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-018.json)12月23日至24日由94779增至104449（+9670，+10.20%），仅按品种原生单位，交易所原表未独立核实。可交割货增加有利于压制反弹，也可能只是临近一月交割转注册；若随后注销、北港转为去库且饲企库存反升，优先接受补库说。

**欧线十二月最后一次定盘，赶不上一月涨价。** [能源中心交易手册第36至37页及合约附录](https://www.ine.cn/upload/20230817/1692251055754.pdf#page=40)规定最后交易日与前两次发布值取算术平均、每点50元。[当批EC2612到期日](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/contract_meta.json)与[上海航交所2025年12月5日公布的日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)指向12月28日。按[编制规则1.3及发布条款](https://www.sse.net.cn/files/pdf/buildingRule.pdf#page=10)，28日采21日至27日实际离港船次的结算运价，周一0至13时采集，15:05发布，晚于期货15时收市。届时不能看完数再按收盘买。

- [航交所SCFIS欧洲线](https://www.sse.net.cn/index/scfisTrace)14日2497.00点、21日2900.68点。[EC2612今收与结算同为2864.5点](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-004.json)，剩一次须达3×2864.5−2497−2900.68＝**3195.82点**才毛保本，即再涨10.17%，相当于复制前一期绝对涨幅的73.1%。每多付100元/手总成本，门槛再高6点。即便末次到3200，毛利仅约70元；走平时一手多头毛亏4919元，若复制上期16.17%的增幅则毛赚约2897元。全天仅22手成交，既没把握跨过门槛，也不反向赌节前涨价落空。
- [马士基11月25日公布的北欧旺季附加费](https://www.maersk.com/de-de/news/articles/2026/11/25/revise-peak-season-surcharge-far-east-asia-north-europe)自12月14日起20尺750、40尺1500美元，21日定盘已覆盖首个生效周。[12月14日再通知](https://www.maersk.com/news/articles/2026/12/14/pss-update-far-east-asia-to-north-europe-jan)明年1月1日调为1000、2000美元。[达飞12月15日公布的亚洲至北欧基本港运费](https://www.cma-cgm.com/news/5737/fak-rates-from-asia-to-north-europe)明年1月装船才按4050、7000美元报20、40尺箱。前者是附加费，后者含基本海运和燃油相关费用，不能相加或直接换成指数点。要做多十二月还须证实本周离港批次有足够的滞后提价，外部检索未获得可靠数据。

## 5. 产业链图

**原料压力能否传到成品，要看加工端有没有余力吸收。** 五条链中，玉米有采购和库存交叉验证，另外四条的价格传导更容易被船期、品级或供给变化截断。

| 链条 | 短期定价 | 中期反证及选择 |
|---|---|---|
| 新粮 → 加工与饲料 | [CS2703与C2703](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-005.json)收2356与2126，简单价差从[前收2379与2138](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/snapshots/2026-12-23.json)的241降至230元/吨。原粮便宜12元，淀粉却跌了23元 | 若每吨淀粉耗粮a吨，副产品与加工费用不动，简化加工收益变化为−23＋12a，持平需a约1.92。缺实际收率和副产品价格，不赌利润扩张。若饲料先补库，淀粉厂成本压力反更大 |
| 焦煤 → 焦炭 → 钢材 | [世界钢协12月22日](https://worldsteel.org/media/press-releases/2026/november-2026-crude-steel-production/)报中国11月粗钢6790万吨，同比−2.9%；上述统计局中旬表主焦煤持平、螺纹跌45.2元/吨。[JM2705昨夜23时末根五分钟](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/night/part-010.json)报1425.5，较前收涨30.5，[日收1391，结算1421](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-006.json)，收盘尽吐夜涨。JM2701收1520.5，较五月高129.5。J2705收2006.5，较前收跌3.5，焦炭也未接力 | 冬季供货扰动能让钢厂先受成本挤压。[RB2705收2958](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-003.json)，[螺纹仓单原生数](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-018.json)12月23至24日38100持平，单看仓单无法确认成材去库。若减产带来持续去库、钢价转强，利润压力才会缓解。不同品质主焦煤不与期价直接算贴水 |
| 原油 → 炼厂 → 船燃 | [美国EIA于12月23日公布的12月18日当周库存](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)中商业原油增82.8万桶，剔除战略储备的原油与产品合计却降435.1万桶。[统计局12月15日](https://www.stats.gov.cn/xxgk/sjfb/zxfb2020/202612/t20261215_1966079.html)报11月规上加工5899万吨，同比降3.1%，降幅收窄5个百分点。[SC2702减SC2703](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-005.json)收盘仍正4.9元/桶，昨为6 | [LU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-004.json)与[FU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-002.json)收4406和3594，低高硫价差由891降至812元/吨；[Wind燃料油仓单原生数](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-018.json)同期800增至24800（+24000），低硫跌得更快。相对需求或调和供应可盖过仓单变化。没有新加坡同质到岸成本、汇率和出油率，不把品级差当炼厂利润，也不把美油累库外推到国内全链 |
| 亚洲装船 → 北欧运力 | [马士基11月16日航线表](https://www.maersk.com/news/articles/2026/11/16/structural-changes-ae1-ae2-ae3-gemini-trans-suez)排定AE2、AE3、AE1分别自12月4日、20日和1月14日分批转苏伊士，缩航程可释放船舶，不能把排期算成实际运力。[该司12月2日更新](https://www.maersk.com/news/articles/2026/12/02/europe-market-update-december)也提示北欧冬季天气和泊位延误，会抵消部分效率改善 | [EC2701、EC2703](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-004.json)收3769.5和2422.5，一月比最近指数高30.0%，三月较一月低35.7%。节前抢运、节后回落已付出高价。新主力增1008、原主力减1512、[七个月合计减318](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/commodity_context.json)，换月不等于全线看空。若实际离港结算追上提价而复航推迟，先重估一月，再看节后有无延续 |

花生的跌幅和放量也醒目。[PK703收7352、PK704收7330](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-009.json)，[三月成交与持仓量分别高于20日均值3.87和3.90个样本标准差](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/market_state/part-002.json)，但中旬油料花生米还在7533.3元/吨持平，[仓单原生数](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-018.json)12月23至24日900不变。等油厂实际采购降价再判断，玉米的丰产依据无法移植到花生。

### 智利铜矿停产，新增风险有多大？

**不因第二次停产消息追多 CU2702，也不据此做空。** [英美资源12月21日公告](https://www.angloamerican.com/media/press-releases/2026/21-12-2026)确认 Los Bronces 已从19日起停产10天。[智利矿业监管局19日](https://www.sernageomin.cl/con-equipos-permanentes-en-los-bronces-ministerio-de-mineria-y-sernageomin-dan-plazo-hasta-el-22-de-diciembre-para-cumplir-medidas/)要求22日前完成排水等整改。[智利电视台23日引述矿业部长](https://www.tvn.cl/noticias/sernageomin-ordena-la-clausura-temporal-de-faenas-de-los-bronces-por)称复工须满足安全条件，[上海有色网24日11:15转述](https://news.metal.com/es/newscontent/HMJ7K7PDYQ5A3JP7BCZS65QJHXAUEM4EGCV6BKY-chile-ordena-que-la-mina-los-bronces-permanezca-suspendida-hasta-que-se-cumplan-los-requisitos-de-seguridad-sin-fecha-de-reinicio-especificada)暂无固定复工日。两道指令覆盖同一矿山。若整改不延长原停工，新增停产量为零。若额外全停7天且不补产，按[公司10月20日三季产量报告第6页](https://www.angloamerican.com/~/media/Files/A/Anglo-American-Group-v9/PLC/media/press-release/releases/2026pr/q3-2026-production-report.pdf#page=6)，三季度全矿42500吨中36700吨是精矿含铜，5800吨是阴极铜。按92天日均折算，少产约3234吨铜，其中直接少产阴极铜约441吨。换用前九个月日均则为3513吨和418吨。精矿还要经过冶炼，发运地和目的地库存也会缓冲影响，不能把这几千吨直接算进下周上海的现货缺口。

[上海有色网23日13:33](https://news.metal.com/newscontent/MJRO2CXGILELJTWQMTBW5SIGCGZUKUKFNJ4NUHQ-supply-demand-weakness-persists-tight-available-supplies-support-higher-shanghai-spot-copper-premiums-smm-shanghai-spot-copper)报上海1号电解铜对 CU2701 平均升水3575元/吨，也看到下游减产、提货放缓。[24日13:32洋山调研](https://news.metal.com/newscontent/JJ7HPLDTPPG2INETZZ2EBY3RDGTIWPGGL2RTR7Q-limited-spot-offers-in-the-morning-session-weak-market-liquidity-smm-yangshan-spot-copper)称进口有利可图，持货商多自行进口，少量1月船货高报价未闻成交。更强的反方理由是手头可卖的铜确实少，清关若仍补不上，升水可以继续涨。但这也解释了为什么报价偏高而买方没有追价。[24日15:00收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/latest.json) CU2701 为94700、CU2702 为91870元/吨，近月已贵2830元，较[23日收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/snapshots/2026-12-23.json)仅多50元。原十天之后仍无法复工、进口补货后下游还能以更高升水接货，才值得重估紧缺延续到二月的可能。若升水随到货回落，撤去这一理由。

公开检索北京时间2026-12-24 16:01至16:05，截点15:59。新令未获监管决定全文。[智利Cooperativa对矿业部长的报道](https://www.cooperativa.cl/noticias/pais/medioambiente/contaminacion/ministro-mas-anuncio-clausura-de-los-bronces-por-incumplimiento-de/2026-12-23/155702.html)页内标注当地12月23日16:09，按 America/Santiago 折北京24日03:09，已过沪铜夜盘，早于日盘。不能当作首发时刻，也不能用收盘前后变化识别新闻因果。12月19日[公司首报](https://www.angloamerican.com/media/press-releases/2026/19-12-2026)与21日更新同一事。产量报告第6页脚注1将矿山按100%列示，勿再乘50.1%。前九月137000吨含16300吨阴极铜，除273乘7。

依[能源中心双合约问答第13题](https://www.ine.cn/upload/20201116/1605510692747.pdf#page=12)与[财政部所载增值税法第十、十四条](https://m.mof.gov.cn/zcfb/202412/t20241225_3950494.htm)，按1.13把不含税的国际铜与沪铜粗比。定义 D＝1.13×(BC2701−BC2702)−(CU2701−CU2702)，单位元/吨。D 为正仅表示保税曲线折到含税后更陡。12月23日至24日收盘D由564.8升至752.1，结算D由312.3降至198.4。走向依赖取样，不能用来证明境内比保税区更紧。24日收盘1.13×BC减CU分别为2073.2、1321.1元/吨，缺少同步可成交价、现货升水、交付与运费，不能当作进口损失或四腿利润。

## 6. 统一机会榜

**首选仍是空仓。** 只保留一个反弹才值得承担的空头方案，表中五项只评今天收盘，未来价另算。

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| C1 | C2703 空1 | C2703=2126元/吨×10@2026-12-24 15:00收盘 | 至多4个交易日 | 19/7/14/7/8=55 | 商品3层/中 | 待触发 | 【C1｜触发12月25日交易日连续交易中C2703首现可卖价2138至2142且按本卡估算每手往返总成本不超30元；撤销成交前或同时期价触及2120及以下或2143及以上、官方新发东北玉米增储开收公告、条款复核不符或到25日14:55】 |

三层分别是[三月近期结算走低且当日增仓](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/market_state/part-006.json)、交割端仓单较前日多10.20%、产量上修压力及加工企业累库。把月差并入交割端，低频产量与库存并作一层；中美安排和期权都不另算。转注册会削弱第二层，饲企补库会削弱第三层，故只给中。五项依次评逻辑、赔率、催化、价格与期限、拥挤度，最重两项是现价回报不抵止损和跌近上次反弹区。政策开收时间也未确定。跨期已付出较大贴水，买沽有时间损耗，欧线短端承受最后定盘与流动性双重风险，均排在空仓之后。

## 7. 最多三张完整研究／交易卡

### 【C1】玉米三月，卖反弹，不追破位

**若反弹至下沿再成交，每手计划损失比追空少120元。** [12月23日C2703收2138、结2142](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/snapshots/2026-12-23.json)，[23日23:00最后一根已完成五分钟线](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/night/part-005.json)报2127，分别低0.51%和0.70%；[24日日收2126、结2127](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/futures/part-005.json)。收盘对前收跌0.56%，结算对昨结跌0.70%。全天12元跌幅已有11元发生在昨夜，午间消息不能解释这11元。成交800387手，三月增仓100666手，一月减14146手，[六个可比合约合计增138106手](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/commodity_context.json)，迁仓解释不完，也不能据此断言新空入场。

最强反例在[同一C2703结算序列](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/market_state/part-006.json)。12月9日报2128，次日2142，17日2165；今天只比上次低点低1元。11月27日至今20笔日结算收益样本标准差乘√252为6.68%，折一天约9元，四天约18元。五日已跌38元。继续押丰产可以，要求四天再跑一段大跌却缺催化。反弹回昨收至昨结，若节前售粮只把价格压回今结，仍有净利润。一月交割近，五月受春季需求影响更大，选三月。

| 环节 | 一手规则 |
|---|---|
| 合约和时间 | [12月24日合约档案C2703](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/contract_meta.json)每手10吨，最后交易日2027年3月12日。[12月19日复核的静态参数](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/contract_terms.json)与[大商所指南表3.1及3.2](https://www.szfachina.org/media/upload/aaa/7-%E7%8E%89%E7%B1%B3%E6%9C%9F%E8%B4%A7%E4%BA%A4%E6%98%93%E6%8C%87%E5%8D%97.pdf#page=10)对应每跳1元/吨，即每手10元。[大商所发〔2019〕124号](https://www.htfc.com/wz_upload/png_upload/20190328/15537660625279e5a6a.pdf#page=1)及[12月18日休市通知转发](https://finance.eastmoney.com/a/202612183959071097.html)，最早北京时间24日21:00至23:00，归25日；[日盘分节](https://fee.suiqierdong.com/dce/c/)09:00至10:15、10:30至11:30、13:30起，首笔截止见榜 |
| 首笔与撤单 | 只按【C1】。从今夜开盘起逐笔核最新成交与同刻买一，集合成交也计撤销，连续交易首次符合才试卖一手，限价即时未成即撤且不重试。取消优先，顺序无法确认则放弃。政策指截点后国家粮储局或中储粮集团官网明确东北玉米增储实际开收，开市前、交易中及发单前查原文。[中储粮网12月23日公告表](https://www.esinograin.com/)列25日吉林采购、辽宁双向竞价，均不等于增储开收 |
| 持仓退出 | 持仓后最新成交≤2113止盈，≥2152止损，或上述开收公告出现即退，先到者执行。休市间失效按下一可交易时点退出。都未发生则12月30日14:55主动平仓，不加仓，不交割、不展期。仓单和采购结果仅观察 |
| 阈值依据 | 2120是今日低点2121下方一跳，先跌穿则反弹结构已变；2143是昨结上方一跳，先站上去就不逆势。进场后容许约1至1.6个日波幅，止损放12月21日结算2152。目标取今结下方14元，约四天波幅的八成，恰在一月合约今日低位，仅作情景尺度 |

**首笔是否可行？** 信号时段尚未开始。假设三月开在2126，最低到2121再反弹到2138，买一有一手，条款、成本和政策均过关，则区间有交集；若先触及2120，再到2138也已作废。日内高低点不能证明顺序。[宽源12月23日23:03费率更新](https://www.quantcont.com/shouxufei/heyue/c)列单边1.2元和7%保证金，仅作参照。开仓前须核大商所及期货公司当日交易资格、涨跌停、保证金、单位与收费，未核清或不符即停。每手预算手续费6元、合计两跳往返摩擦20元、资金4元，合计30元。按名义12%和年息6%占用至多七个自然日，资金约3元。摩擦只扣一次，进场限价不外扩，未用部分留作退出余量。这些是下单前的估算上限，退出遇跳空、封板或流动性下降时实际成本可以超支。无外汇及实物持有费。

| 假设卖价（元/吨） | 2113好 | 2127中 | 2152坏 | 净保本价 | 目标净利／计划净损 | 两状态保本胜率 |
|---|---:|---:|---:|---:|---:|---:|
| 2126参考 | +100 | −40 | −290 | 2123 | 0.34 | 74.4% |
| 2138首次可做下沿 | +220 | +80 | −170 | 2135 | 1.29 | 43.6% |
| 2142上沿 | +260 | +120 | −130 | 2139 | 2.00 | 33.3% |

好中坏三栏为元/手，净额＝10×（卖价−退出价）−30。好坏按先触及边界退出，中性按补库与上量抵消、时间退出时回到今结。原地退出均亏30元。若公告令2138空单提前在2142退出，亏70元，此后即使跌到2113也已无仓。保本胜率只在两个边界间成立。若支撑强到只能跌回2121，2138入场仅赚140对亏170，要求收益大于损失的最低整数卖价从2136移至2140；条件下沿的优势很薄，故不加仓。即便成交，订单成本若高于55元，原下沿的收益风险比也会低于1。

**换工具能否更好？**

- 卖三月买五月各一手，[三、五月合约逐月参数](https://fee.suiqierdong.com/dce/c/)。三月减五月从昨收−46到[昨夜23时两腿2127与2175](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/night/part-005.json)的−48，今收仍−48。两腿按每手30元，共60元，要走到−54才打平。若从收盘算到同一退出日，三月到2113、五月只跌7元到2167，组合毛赚130−70，净零；五月持平则净赚70。若三月反弹至2152、五月到2184，组合净亏220；五月反跌10元，亏420。只有确信近期卖粮而春季独强才值得承担第二腿。两腿按12%单独占用约5160元，不能假定保证金抵扣。
- [同标的美式C2703-P-2120](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/chat/options_DCE_C/part-001.json)于2027年2月24日到期，今收20、结24元/吨，14:59:40历史买卖20/21，不能锁作未来成交。按收盘反推美式期货期权600步二叉树波动率6.57%（年息2%，实际天数/365，62天），与原件IV 6.92%分列。每手10吨，12月30日剩56天，假设往返另计15元/手（摩擦10、费用及资金5）。若届时才到2113、2126、2152，波动率不变，一手净约+39、−26、−120元。波动率回到5.5%时，即使跌到2114仍小亏2元；升到8.5%且标的横盘反赚37元。提前触价需按当时余期另估。等三月反弹至2138，若同波动率，买沽约15元/吨才接近模型价；即使按15买，12月30日才到目标和止损约+89、−70元，最坏按权利金和费用预留165元，须到期前平仓避免转成期货。它能防跳涨，但一手方向暴露更小，两手才接近期货且支付两份成本。买入成本20时到期净保本2098.5，不能拿该数替代四天退出估值。

**尾部和空仓代价。** 一手按12%假设，现价与条件价约占2551元、2566至2570元。若政策促使价格跳至17日结算2165，追空亏420元、下沿空亏300元。按今结2127假设连续上冲6%一次、两次（纯压力，非已核限幅，不取整），两种入场依次亏约1316/2669元、1196/2549元。后一路径若保证金升至20%，两次后另需维持约4780元保证金，未计封板无法平仓及后续损失。同向做空其他谷物会叠加政策与天气风险。

未来24小时最容易错过的是三月玉米复制今天12元跌幅，直接到2114。按参考价试一手，以2114估算扣成本后浮盈约90元，仍未到止盈线；等待者若先见2120便整笔放弃。若直接跳上2152，等待者避免290元计划损失；若先反弹成交再上涨，仍会亏130至170元。空仓本身损益为零。愿意放掉前一段，因为前次临近2128的反弹已有实证，增产兑现的速度却没有同样把握。

## 8. 商品期权专项

**玉米要交易卖粮速度，优先保留条件期货。白银要先回答能否赚过波动回落。** 以[11月26日](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/snapshots/2026-11-26.json)至[12月24日](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/latest.json)21个同合约结算价取20个简单日收益，样本标准差乘√252，与[历史实际波动](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/report_input_latest.json)一致。C2703、AG2702、AU2702分别为6.68%、42.21%、16.50%。下列IV为Wind收市样本，期限均指对应合约。历史结算与Wind日终IV有观测差，不能把差额直接当可赚波动率。

| 标的及到期 | 最接近收盘的可用配对，购／沽IV | 25Δ两翼检验，认购减认沽 | 可下的判断 |
|---|---|---|---|
| [玉米三月](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/options/latest_shards/2026-12-24/DCE/C.json.gz)，2月24日 | 2120，7.83/6.92%，均值7.38% | 2180购+0.2374、2080沽−0.2328，8.78−7.84＝+0.94个百分点 | 上涨保护相对贵，但2120沽样本持仓43459手不能证明多空方向 |
| [白银二月](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/options/latest_shards/2026-12-24/SHFE/AG.json.gz)，1月25日 | 10100，46.48/45.85%，均值46.17% | 11000购+0.2985、9400沽−0.2724，46.54−47.89＝−1.35个百分点 | 误差限0.05时成立，收紧到0.03即失格。11000购持仓9442手，不能据此押逼空 |
| [黄金二月](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/options/latest_shards/2026-12-24/SHFE/AU.json.gz)，1月25日 | 784，23.01/23.09%，均值23.05% | 824购+0.2728、744沽−0.2042，23.48−24.93＝−1.45个百分点 | 容差0.03同样失效。利率或避险突变足以让卖波动穿仓 |

玉米两翼在0.03下仍可比。三者各只见一个到期，不能比较近远月。白银9400沽14:59:06的历史买卖233/264.5，11000购14:59:58收盘附近为244.5/245。按下述树模型固定购价245，仅让沽价在买卖间变化，购减沽可从约+1.12变到−2.04个百分点。异步报价只测试误差，不能据此声称存在组合成交。白银二月减10376手，四月加7988手，七、八月加2356和2524手，合计全月只增348。解释上优先考虑跨月调仓与波动上升，无法确认单边回补。

**买白银看跌期权，即使价格回到整数位也可能亏。** [AG2702P10000行](https://github.com/farfromexact/China-Commodities-Engine/blob/bb8ea4168d2843c5e288434ae84bceab4040097b/data/options/latest_shards/2026-12-24/SHFE/AG.json.gz)收480、结633元/千克，14:59:59.500曾见478.5/480各一手。按[上期所白银期权规则](https://www.shfe.com.cn/content/2022_rb_ag_options/manual-AG.pdf#page=7)与[12月23日参数转录](https://www.bocifco.com/info.aspx?cid=3&id=124)，一张美式对应15千克，收盘权利金7200元。往返预留10元/千克，含买卖摩擦8、手续费及资金2。利率假定1.5%，实际天数/365，1000步期货二叉树，每步比较立即行权与贴现续持值。剩32天，取原IV 46.16%时算482.79，反解收盘约45.92%。以下仅比较12月28日收盘余28天的一手净额，锚定实际收价，不当作今晚成交。

| 假设期货价，元/千克 | IV回落至40% | IV 46.16% | IV升至52% |
|---|---:|---:|---:|
| 9821 | +640 | +1637 | +2582 |
| 10136 | -1656 | -635 | +332 |
| 10451 | -3430 | -2458 | -1524 |

下行情景回昨收，上行对称。三列分别需期价处在约9902、10041、10187以下才不亏，最后一列甚至允许小幅上涨。若到10000，40%下约亏732元，原IV约赚286元。假设成本再多5元/千克，各减75元。若留到到期，净额为15×[max(10000−期价，0)−490]，平衡9510。到期行权会转成期货，限损只在及时处置期权及避免被动留仓的条件下有效。直接空一手从10136回9821毛赚4725元，反向同幅毛亏4725元。以[该表AG2702特殊档](https://www.bocifco.com/info.aspx?cid=3&id=124)20%幅度、30%保证金作压力参照，按24日结算9931为基准假设一次涨停，空头从10136会浮亏约2.67万元，平仓和补保证金都可能受阻。价格目标没有独立支持，不追空，也不裸卖期权。

## 9. 下一合法交易窗口风险地图

**最先能改变选择的是今晚国内开盘。** 24日15时以后尚无新国内夜盘，[上期所时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)及第7章大商所安排下，24日21:00开始的连续交易归25日。玉米至23:00，仅按【C1】办理。沪铜至25日01:00、沪金银至02:30。欧线、铂钯和碳酸锂看25日09:00日盘。周五夜间若照常开市则归28日，已过首笔时限。海外假期带来报价空档，不能把国内独走直接解释成现货紧缺。

[路透14:48](https://www.reuters.com/world/india/gold-lacklustre-sticky-inflation-reinforces-fed-rate-hike-bets-2026-12-24/)二月金3672.90美元/盎司，早于国内收盘。[路透引15:26报价](https://www.reuters.com/business/energy/oil-prices-drop-supply-fears-recede-after-trump-rules-out-immediate-iran-action-2026-12-24/)美油80.86、布油89.89美元/桶，属于后续可见报价，不能与人民币异步相除下套利结论。纽约、芝加哥冬令时较北京慢13、14小时。按[CME特殊结算表](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/christmas-holiday-settlement-times-2026.pdf#page=1)和[电子盘时段汇总](https://www.gameoffutures.com/is-the-futures-market-open/christmas-2026/)，北京25日01:30黄金、02:30能源结算，02:45电子盘收市。[ICE日历](https://www.ice.com/publicdocs/Trading_Schedule.pdf#page=9)布油至03:00。国内金银收市后短时仍有海外跳价风险，28日亚洲重开先核同步价格。

## 10. 未来24小时／7天事件

| 北京时间 | 对价格有用的新信息 |
|---|---|
| 24日今晚至25日日盘 | [中储粮网12月23日交易信息栏](https://www.esinograin.com/)已有吉林玉米采购和辽宁购销双向安排，未核单独结果。采购强于当地可比成交且到货下降，才支持惜售。双向不等于增储。若降雪使北港到车骤减，削弱上量假设。未取得足以量化中断的天气原件，不能按雪灾估产 |
| 25日海外假期、28日国内收盘 | 海外休市时若银继续放量，先分清移仓。[航交所日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)和[编制细则](https://www.sse.net.cn/files/pdf/buildingRule.pdf#page=10)指向28日15:05欧线定盘。只有本周离港的结算价足以跨过3195.82，才越过今日十二月毛保本线。未见结果前不赌交割 |
| 29日前后 | 智利矿山原十天期限附近，查排水整改、实际复工与装船。仅有延后许可还不能推出冶炼端当周断料 |
| 30日14:55及23:30 | 【C1】已到时间退出。其后[EIA预定周报](https://www.eia.gov/dnav/pet/PET_SUM_SNDW_DCUS_NUS_W.htm)若商业原油继续增、总库存也转增，才增强油链宽松判断。[布油二月到期日历](https://www.ice.com/products/219/brent-crude-futures/expiry)影响近端报价，比较相同月份 |
| 31日09:30至截点同刻 | [中国统计发布日程](https://jh.gov.cn/jhtjj/0200/202601/43cd5223eef946809030e3f4a71a0a87.shtml)看制造业新出口订单，若订单和钢材去库同步才提高需求判断。[上期所元旦安排](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834543.html)另核年末夜盘，不能把假期前缺价当平静 |

## 11. 最终行动四行

A. 继续空仓，最可能错过【C1】的玉米直跌，但参考位的计划亏损接近目标净利三倍。  
B. 【C1】只决定首笔，符合后试空一手，不加仓。  
C. 25日观察东北采购成交与到货是否支持补库，按卡片区分政策和一般采购。  
D. 回避追买白银看跌期权和抢欧线十二月定盘，前者可能亏在波动回落，后者无法在公布后交易原合约。
