# 商品 Radar｜欧线运价再涨多少，十二月空头就会亏？

北京时间信息截点 **2026-12-19 17:42**，规则 v26。商品仓 China-Commodities-Engine 固定提交 [491adb0ce83fbda150bc9917c1361c164c4143f6](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/radar_screen.json)。境内行情截至12月18日日收与归属21日的周五夜盘。下文日期若未标年份均为2026年，未注明时区的时间均为北京时间。

## 1. 一句话结论

**继续空仓。** 若欧线21日定盘2800、末期再涨15%，按[2842](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-004.json)空一手扣费亏450元，只复核第7章。【C1｜触发12月21日15:05欧线定盘≤2800且22日日盘连续竞价EC2612可卖价在2870至2890点；撤销定盘迟发或高于2800，或22日收市未满足价格条件】

## 2. 数据质量与覆盖数表

**样本足以分辨移仓和日内回吐，新品种另列。** [初筛表](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/radar_screen.json)于19日09:46生成，产品日终日为18日，21日标签来自夜盘。外部资料于12月19日17:45至17:55检索，按原发布时点筛至17:42，滚动网页取下列日期行。

| 范围 | 观测及可用性 | 对判断的影响 |
|---|---|---|
| [Wind日线](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/latest.json)与[17日原值](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/snapshots/2026-12-17.json) | 77品种，五所806张合约逐一匹配，无增退，18日15:00截面，18:04生成 | [字段复核](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/field_quality/part-001.json)显示17日806份结算均与后日昨结相符，18日806份尚待下一交易日交叉核验，无缺结。五个主力零成交，统计保留，行动剔除 |
| [两日仓量与各月变动](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/commodity_context.json)及[同月历史](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/market_state_latest.json) | 11月23日至12月18日20交易日，5日比较起点12月11日，主力换月3个，近次月配对换月1个 | 收益固定本日合约，近次月价差不跨换月拼接。仓单有76个品种值，[库存分片](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-018.json)按产品取一次 |
| [周五夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/night_session/latest.json) | 18日晚至19日，506张有成交末根五分钟线，300张无夜间成交记录，最后至02:30，19日09:46生成 | 55个主力有末值。未核为交易所最终收盘，持仓未知，余22个不填零 |
| [期权目录](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/options/latest.json)与[质量原件](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/options_quality/part-001.json) | 18日18:06生成；5094张目录中抽样64品种、450张，成交量未知0 | 仅研究局部价格。63个标的与主力相同，[动力煤](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/options_CZCE_ZC/part-001.json)选ZC702而非ZC701 |
| [合约参数](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/contract_terms.json)与[同日目录](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/contract_meta.json) | 18日18:17取得77个主力乘数与单位，静态最小价位19日复核 | 非主力单查交易所，原始限幅、保证金不当作有效指令。现货代理不用于基差确认 |

**补看仓外品种。** [中证金融研究院12月3日回顾](https://www.cifcm.cn/yjzx/qhgc/202612/03/2128403399731851265.html)确认葵花籽油、氢氧化锂期货及期权11月挂牌。[上期所公告](https://www.shfe.com.cn/publicnotice/notice/202611/t20261127_834270.html)与[答记者问](https://www.shfe.com.cn/publicnotice/spotlight/202612/t20261201_834299.html)确认瓦楞原纸期货18日09:00上市，期权21:00才开始。[CM2705挂牌基准](https://www.shfe.com.cn/publicnotice/notice/202612/t20261217_834522.html)2580元/吨，[澎湃18日17:35报道](https://m.thepaper.cn/newsDetail_forward_34731454)首收2702，较基准涨4.73%，没有前收或五日涨幅。

[宽源19日02:31更新的合约快照](https://www.quantcont.com/shouxufei)显示CM2705为2715、SO705为9560、LI2706为82260元/吨。前两者没有逐笔时标，后者与碳酸锂用途不同。另见胶合板BB2703报150.55、纤维板FB2703报1104，成交仅30、1182手，塑料月均价L2702F、PP2702F、V2702F报8450、8948、4989元/吨，不能与普通合约直接做同月收敛。仓外价格只辨认新品和非主流工具，不加入77个品种的收益、仓量或期权分母。

## 3. 商品仪表盘

**结算给出普涨，收盘只剩29个品种上涨。** [18日收盘、结算及各月仓量](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/commodity_context.json)均对17日同月同口径；[5日用结算](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/market_state_latest.json)。涨跌均为%，仓变为手。欧线用点，原油用元/桶，白银用元/千克，其余元/吨。最右列是[周五夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/night_session/latest.json)及较18日收盘、结算的变化，横线表示没有该段价格。

| 品种与主力 | 日收 / 日结 | 收涨跌 / 结涨跌 | 5日 | 主力 / 各月仓变 | 夜末（对收 / 对结） |
|---|---:|---:|---:|---:|---:|
| [欧线 EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-004.json) | 3840 / 3777.5 | +2.69 / +1.76 | +6.66 | -168 / +1183 | — |
| [原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-005.json) | 582.4 / 581.7 | +0.54 / +3.39 | +1.43 | -662 / -450 | 587.4（+0.86 / +0.98） |
| [液化石油气 PG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-007.json) | 5916 / 5882 | +2.05 / +4.83 | +3.90 | +3842 / -2629 | 5950（+0.57 / +1.16） |
| [PTA TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-011.json) | 6008 / 6062 | -0.10 / +2.71 | +1.64 | +37698 / +46 | 6024（+0.27 / -0.63） |
| [对二甲苯 PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-009.json) | 8282 / 8344 | -0.19 / +2.36 | +2.08 | +4003 / -711 | 8322（+0.48 / -0.26） |
| [白银 AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-001.json) | 10216 / 10351 | -1.28 / +2.60 | -2.04 | -822 / +1894 | 10284（+0.67 / -0.65） |
| [铜 CU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-002.json) | 90880 / 91160 | -0.37 / +1.58 | +0.31 | +1875 / -7189 | 91210（+0.36 / +0.05） |
| [碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-011.json) | 91500 / 91780 | +0.73 / +1.71 | +12.86 | +3919 / -1314 | — |
| [多晶硅 PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-011.json) | 35400 / 34520 | +4.73 / +2.18 | +10.25 | +4778 / -388 | — |
| [玻璃 FG703](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-008.json) | 879 / 891 | -0.34 / +1.37 | +3.60 | +88754 / -21394 | 896（+1.93 / +0.56） |
| [焦炭 J2705](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-006.json) | 1973 / 2000.5 | -3.19 / -1.33 | +2.28 | +267 / -11011 | 1983（+0.51 / -0.87） |
| [螺纹钢 RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-003.json) | 2947 / 2959 | -0.67 / -0.24 | -0.77 | +66886 / +54807 | 2943（-0.14 / -0.54） |
| [豆粕 M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-007.json) | 2902 / 2896 | +1.54 / +1.69 | -0.79 | -35900 / -119349 | 2899（-0.10 / +0.10） |
| [菜籽油 OI705](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-009.json) | 9195 / 9262 | -0.35 / +0.60 | -2.36 | +5201 / -14569 | 9258（+0.69 / -0.04） |
| [红枣 CJ705](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-008.json) | 5155 / 5120 | +3.00 / +0.69 | -6.65 | -32006 / -43638 | — |

[逐行统计](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/commodity_context.json)的涨／平／跌分别为收盘29／5／43、结算55／7／15。收益反号26/77，至少一侧为零7，缺0，双非零为26/70。仓变反号28/77，含零5，缺0，双非零为28/72。五个无成交主力为JR701、PM701、RI701、WH701、ZC701。夜盘相对收盘39／1／15，相对结算26／1／28，反号16/55，含零2。按仓内板块，金属14个中结算12涨、收盘仅2涨，能源化工组含欧线26个中则由24涨变14涨。

[换月三组](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/commodity_context.json)的原主力CU2701、J2701、OI703各减10744、11228、11897手，收对收为−0.21%、−3.62%、−0.50%，结对结为+1.09%、−2.18%、+0.77%。新主力全增仓，三品种总持仓全降。PG2701减9874手，PG2702虽涨且增仓，也抵不过近月退出，且[近次月配对刚换](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/market_state/part-009.json)。

拆成[17日日收](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/snapshots/2026-12-17.json)→[归18日的夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/night_session/2026-12-18.json)→[18日日收](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/latest.json)→[归21日的夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/night_session/latest.json)，铜CU2702从91220依次变动+390、−730、+330，玻璃FG703从882依次+14、−17、+17。原油SC2702从579.3依次+3.5、−0.4、+5.0，液化气PG2702从5797依次+71、+48、+34。前两者日间回吐，能源更能保住涨幅。两夜铜末值均为次日01:00，原油02:30，玻璃、液化气当晚23:00。

## 4. 当前供需与合约定价的分歧

**欧线近月需要两周离港运价平均比最近一期高20.72%，一次15%的单港涨价支撑不了全部升幅。** [期货明细250至252行，序号从零起](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-004.json)中，EC2612收2842、结2830，成交76手，持仓1009手。EC2701收3840、EC2703收2525，分别较前收涨2.69%、8.35%。日收近月低于1月998点，结算低947.5点。3月加仓864手贡献了全品种净增1183手的大部，近月反而减24手。

[上期能源7月25日起施行的交割细则第216至220条](https://www.shfe.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)规定，一手现金交割取最后交易日及此前两个发布日的欧线SCFIS算术均值。[合约目录](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/contract_meta/part-005.json)显示EC2612最后交易日为12月28日。[上海航交所发布表](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)对应14、21、28日，[实际定盘](https://www.sse.net.cn/index/scfisTrace)7日2268.80、14日2497.00，最新环比+10.06%。余两次记为X、Y，打平2842要求 **X+Y=3×2842−2497=6029**，均值3014.5；按结算2830则为2996.5。若X为2800，Y分别要3229、3193点。这是未计费的定价边界，没有假设等概率路径。

**涨价落在哪一周，直接决定空头还有多少空间。** [编制规则1.3、2.1至2.2、3.2](https://www.sse.net.cn/files/pdf/buildingRule.pdf#page=10)取上周一至周日实际离港的上海至欧洲五个基本港预付舱单，含规定附加费，剔除离群值后分箱型再去掉最高、最低各10%箱量。X覆盖14至20日，Y覆盖21至27日。[2月5日公告](https://www.sse.net.cn/cninfo/notice/index/202602/t20260205_1413378.jsp)给20、40尺定基指数权重25%、75%，环比贡献还取决于上一期两者水平。

- [Drewry 12月17日](https://www.drewry.co.uk/maritime-research-opinion-browser/world-container-index-assessed-by-drewry)报上海至鹿特丹40尺现货涨15%至4869美元，提及附加费、节前前置发运，亦指出该航区下周已宣布停航从3班降至1班。前者支持续涨，后者令有效舱位可能回升。若把15%仅当全线一次性试验，X已吸收其中四成、Y全吸收，则在X=2800时，Y=2800×1.15/1.06≈3038，结算约2778；若X以后还独立再涨15%，结算就到2839。不能把同一次涨价算两遍。
- 反过来，在上期两箱型指数相等的简化情景，若40尺再涨15%，20尺涨16.29%就足以越过3229。仅凭鹿特丹看不到另外四港、20尺和真实装船比例。[18日CCFI欧洲线](https://www.sse.net.cn/index/singleIndex?indexType=ccfi)周涨4.7%至1981.18，涵盖中国多港；[SCFI](https://www.sse.net.cn/index/singleIndex?indexType=scfi)综合3812.91，欧洲分箱报价在公开页为空。两者都不能替代定盘。
- [达飞12月15日通知](https://www.cma-cgm.com/news/5737/fak-rates-from-asia-to-north-europe)将亚洲至北欧20／40尺报价列为4050／7000美元，按2027年1月1日起装船执行，不能计入这两期。即使Y到3220，1月合约收盘仍高19.25%，需要后续继续兑现。1月的涨价预期能支撑远月，也解释了不能简单卖远买近。

**只换涨幅顺序，盈亏就会翻转。** Freightos亚洲至北欧周指数在[12月8日稿，18日更新](https://www.freightos.com/freight-resources/asia-europe-ocean-rates-climbing-while-transpac-cools-december-8-2026-update/)和[15日稿](https://www.freightos.com/freight-resources/transpac-and-asia-europe-ocean-rates-continue-to-diverge-december-15-2026-update/)分别报涨16%和9%。只借这两个幅度做压力试验，不把旧涨幅当新增。2497点起，先16%再9%，与先9%再16%，末值都为3157.21；X却分别是2896.52和2721.73，交割均值分别2850.24和2791.98。按2842做空、扣第7章600元预算，一手分别亏1012元、赚1901元。观测第二个定盘有价值，前提是价格还没跟着下调。

**铜的可交割货压力更集中在近月。** [Wind仓单记录](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-018.json)中CU为22771→13406，减9365，均是17至18日品种原生数值。[长江有色18日周报](https://www.ccmn.cn/news/ZX002/202612/2fd2bda718fb466594099b33b709f695.html)另报交易所周库存39506吨、周减554吨，LME库存11至17日增8100吨。仓单下降并不等量转为消费。[CU2701减CU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-002.json)日收价差2020元/吨，[19日01:00同一时标](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/night/part-006.json)扩至2150。若近月紧俏缓解，即便铜价上涨，买近卖远仍会受损。当前不为这种紧俏付费，等仓单与总库存同步再降、现货到货未能缓解近端再评估。

## 5. 产业链图

**五条链中，运价可以直接落到交割算式，其他链条还要经过开工、库存或需求的传导。**

**欧线｜看实际出港，不追1月宣涨。** 舱位减少或提前出运会推高实际结算运费，复航或增班则削弱加价能力。12月与1月收盘差额从[11日的748.5点](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/snapshots/2026-12-11.json)扩至998点，近月同期反而下跌45.5点。更像远期涨价预期上修，尚不能证明当周离港货物同步提价。若新定盘跳升，近月空头逻辑优先失效。

**油化工｜油价能托住原料，未必托住加工差。** [申银万国期货18日早评，新浪转载](https://finance.sina.com.cn/money/future/fmnews/2026-12-18/doc-inkephqr1268749.shtml)引17日PX负荷72.7%、周降0.6个百分点，PTA负荷71.6%、周升0.6个百分点，下游聚酯减产。按[郑商所投教材料](https://www.czce.com.cn/cn/rootfiles/2021/12/30/1640081938754265-1640081938763919.pdf#page=8)每吨PTA消耗0.655吨PX，[TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/night/part-024.json)减0.655倍[PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/night/part-018.json)的盘面加工差从日收583.29降至23:00的573.09元/吨，不能当作吨净利。两腿夜间分别涨16、40元，维持加工差须传导26.2元，实际只传了约61%。若PX再涨100元，PTA至少需涨65.5元才能守住差额。PTA检修装置重启延期反能推高加工差，故不按油价单边追涨，也不把3手TA对2手PX误当精确套保。液化气[仓单原生值](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-018.json)7078→7491，近端进口成本上升与本地库存增加可以并存。

**锂与硅｜供给收缩暂时强于总仓变化，两个品种证据不同。** [SMM 17日](https://newenergy.smm.cn/content/14042/RFKFVDAQ6QDHPEVCKPHJDB2Z75BE2F2AZU3F6EI)报告电池级碳酸锂均价90600元/吨、较前周五升5.8%。[华泰期货18日转引SMM](https://finance.sina.com.cn/money/future/fmnews/2026-12-18/doc-inkephqs6109989.shtml)所列更新口径周库存109903吨、减2725吨，产量26780吨、减1070吨；同文旧样本46188吨不相加。若产量复原且其余收支不变，去库仍有1655吨/周，再少消耗1655吨才归零。这只是变动量检验，不把两套样本拼成绝对需求。LC[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-018.json)9992→9902，PS为11280→11280。五月锂已涨近13%，需连续去库才能抵住需求转淡和复产压力；四月硅缺同等去库证据，留意仓单能否转降。

**建材｜玻璃去库比盘面增仓有用。** [隆众17日经东方财富披露](https://finance.eastmoney.com/a/202612173957861854.html)样本厂库6380.5万重箱、周减151.2万重箱，仍同比高8.96%。以去年同期约5856万重箱为固定标尺，还要按当前速度去约3.5周。降产或发旧单也会压低厂库；若下周出货放慢、去库停滞，就不外推到三月。[FG仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-018.json)968→364，主力增88754手同时[1月减79275手](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/commodity_context.json)，缺乏全月扩仓确认。焦炭、螺纹钢收跌，不能推成整个施工链转强。

**饲料与养殖｜当前猪价反弹未扭转远月利润压力。** [农业部监测和中国养猪网，澎湃19日14:18转引](https://m.thepaper.cn/newsDetail_forward_34732949)18日外三元猪9.82元/公斤，周涨4.7%，批发猪肉周涨1.5%，不同环节不能相减。[LH2703](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-007.json)收8655元/吨，五日结算跌3.27%。[美国农业部14日](https://www.ers.usda.gov/media/30505/ocs-26l.pdf?v=71785#page=2)估9至11月大豆出口约7.2亿蒲式耳、同比增59%，供应流转加强，不代表已在中国卸港。若到港和压榨增加，M2701对M2705的[收盘升水210元/吨](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/latest.json)可能收窄，缓解饲料成本；若到港递延，近月粕强、远月猪弱可以共存。

## 6. 统一机会榜

**只保留一个可检验的空头假设，价格确认后也只复核，不自动建仓。**

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| C1 | EC2612 空1 | EC2612=2842指数点×50@2026-12-18 15:00日收 | 最多5个交易日 | 未评分（末次离港运价分布不足以支持胜率假设） | 商品1层/低 | 受限 | 【C1｜触发12月21日15:05欧线定盘≤2800且22日日盘连续竞价EC2612可卖价在2870至2890点；撤销定盘迟发或高于2800，或22日收市未满足价格条件】 |

支持来自已定盘与期价间的落差，仅计一层。量仓稀薄，运价外部数据仍指向上涨，增班尚未证实能压低离港成交。交割日期确定，出现高于定价门槛的第二轮涨价也完全可能。当前卖价不划算，未来条件价下仍缺独立的方向优势。空仓在相同期限内交易损益为零，优于承担这项未验证的风险。

## 7. 最多三张完整研究／交易卡

### 【C1】EC2612空一手，观察第二次定盘后有无错价

**真正要等的是低定盘和高卖价同时出现。** 价格若先跌，最看好的运价降温路径也无法参与。合约不跨月滚动，现金交割免去找货风险，却留下最后收市后才知道定盘的风险。

| 项目 | 一手研究条件 |
|---|---|
| 合约 | [EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-004.json)12月18日15:00日收2842，结2830。[上期能源1月16日合约文本](https://www.shfe.com.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html)每点50元，5月11日起每跳0.5点即25元；指数合约无实物吨数 |
| 信号与价格 | 【C1｜触发12月21日15:05欧线定盘≤2800且22日日盘连续竞价EC2612可卖价在2870至2890点；撤销定盘迟发或高于2800，或22日收市未满足价格条件】 |
| 可观察性 | 截点时未触发。以航交所准时发布值为准，修订越界同样取消。22日仅用连续竞价可即时卖出一手的买一价及数量，逐笔核实，日高低不算。价位还须落在当天有效限幅内，缺逐笔证据不认成交 |
| 目标与失效 | X取不利端2800，Y持平对应现金交割目标2699，沿最近一期约10%涨幅对应2792.33。若先出现可买回价高于入场60点或恰到该线，研究按立即退出处理。定盘规则变更、已知值上修突破条件也提前退出，按实际回补价重算 |
| 时间退出 | 22日至28日共五个交易日，未先止损则持至28日按三次均值现金交割。无提前止盈，不把收市后定盘当作盘中成交价 |

**成交后的保本线。** 设实际卖价F，每手全程成本预算600元即12点。净额为50×[F−(2497+X+Y)/3]−600。若Y再涨15%，须F>(2497+2.15X)/3+12。X=2800时至少2851.5点才有净利；固定F=2842，X反而须低于2787.44点。以X约涨12.1%作为介于近期10.06%和单港15%之间的压力上沿，要求额外至少约19点，才取2870。[11日](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/snapshots/2026-12-11.json)及[14日](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/snapshots/2026-12-14.json)收2887.5、2876可说明价带出现过，不能证明X公布后仍有对手盘。超过2890已越过这两日收盘，先排除新一轮供给冲击，不外推。若22日限价区间为下限L、上限U，可行域是[max(2870,L), min(2890,U)]内的半点格，空集即放弃。

| 未提前退出，X=2800 | 末值Y | 交割均值 | 2842参考净额 | 2870条件净额 |
|---|---:|---:|---:|---:|
| 好，涨势停下 | 2800 | 2699 | +6550元 | +7950元 |
| 中，续涨10% | 3080 | 2792.33 | +1883元 | +3283元 |
| 强，续涨15% | 3220 | 2839 | −450元 | +950元 |
| 坏，晚到的涨价达25% | 3500 | 2932.33 | −5117元 | −3717元 |

**最脆弱的是第二轮传导。** X=2800时，按2842卖出，扣费保本末值从3229降到3193点，3193至3229之间即使看对了方向也亏钱。若确认后仍能卖在下沿2870，保本末值才提高到3277，即再涨17.04%就耗尽净利。改成18%时，盈亏平衡卖价升至2879，原区间只剩2879.5至2890有利，2870卖出即使交割跌到2867也亏450元。若总成本由600升至1550元，连15%情形也没有利润。若买回价先逆行60点，计划净亏3600元，后续交割盈利与已退出者无关。60点约为[16日日内幅度40.5点](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/snapshots/2026-12-16.json)的1.5倍，属主观风控，非最大亏损。只比较好情形与止损，条件价净盈亏比2.21、保本胜率31.2%；换中情形则为0.91、52.3%，参考价对应中情形仅0.52、65.7%。均非概率估计。

**成本和现金压力。** [宽源18日21:32费表](https://www.quantcont.com/shouxufei/heyue/ec)列开仓、平昨各万六，平今万十二；[九期网](https://www.9qihuo.com/shouxufei/ec)仅取其最小开仓1手字段，异步价格不用。按2870卖、2930同日回补，两项合计261.9元。[交割细则](https://www.shfe.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)要求双方分别付费，[华泰2023年标准](https://www.htfc.com/main/a/20230818/80154192.shtml)仅作非零参照。预算按开平或开仓加交割及经纪费用合计300元、滑点与薄盘冲击250元、资金50元估，交割不另算平仓费。资金按32%占用、年化5%预留7天约44元，均为假设，不发生实物仓储、展期或货币兑换。

[上期能源9月21日通知第四项](https://www.shfe.com.cn/publicnotice/notice/202609/t20260921_833507.html)对本月保留20%限幅和22%保证金，18日费表3396／2264与2830结算相符。[16日期商通知](https://www.cesfutures.com/service/bondNotice/bondNotice-54-3516f3a6-faec-4bd6-a3b4-80abca42bcaa.html)列交易所20%、公司32%，另规定更高标准优先。按22%及32%估2870名义143500元，占用31570或45920元。若以2870另作结算压力起点，一次、两次连续上行20%且无法平仓，含预算约损29300、63740元，22%保证金升至37884、45461元，变动损失另须补足。并非未来真实停板报价，提保、跳空与临近交割盘口消失都能放大损失。成交量从11日178手降至18日76手，执行前还须重核当日参数与交割资格。

**最强替代是空一手EC2701。** [18日成交12499手](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/futures/part-004.json)，容易退出，但22至28日还无法用1月定盘约束价格。等额60点止损、同为600元预算，假设确认后卖价为H，则28日收盘前按实际回补价退出。H上下60点对应净损3600或净赚2400元，原地亏600元。按3840参考，回落到3780才能得到上述利润，且按[现行参数快照](https://www.quantcont.com/shouxufei/heyue/ec)15%反向冲击即损29400元。1月加价生效可能使这一空头亏损，即便12月准确定价。两者共担绕航、燃油附加费及抢运风险，不叠加。

## 8. 商品期权专项

**不买原油跨式，也不靠卖波动收取假日时间价值。** 欧线在本批没有期权样本，原油期权也无法为运价风险封顶。[450张样本](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/options_quality/part-001.json)中IV、Delta、Gamma各有效351、436、436张；351张有成交的三项均351/351，另99张零量。双边历史盘口410，单边30，无日间逐笔10。[局部曲面](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/options/surface_latest.json)有55组可看平值，原标记27组偏斜可研；把两翼绝对Delta与0.25偏离限定在0.02以内，并要求同到期、有成交及有效IV，只有10组。各品种仅一个到期，不能排期限贵贱或推全链净Gamma。

[原油期权原件](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/options_INE_SC/part-001.json)的SC2702、2027年1月13日到期，按标的日结581.7选580档。认购、认沽Wind年化IV为41.68%、41.51%，均值41.595%，高于[20个同约结算收益、样本标准差按√252年化](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/market_state/part-011.json)的39.41%。630购Delta 0.2612、IV 42.43%，540沽−0.2382、43.63%，购减沽−1.20波动率点。夜末标的已至587.4，580购实值7.4元，不能沿用日间Delta下单。

[上期能源合约](https://www.shfe.com.cn/upload/20210810/1628562594419.pdf#page=1)一张对应1000桶，最小跳动0.05元/桶即50元。580购／沽收26.8／24.3、结30.45／28.75，14:59:48与14:59:02的卖价27.4、25.1不同步。仅试算买各一张合计52.5元/桶，另留2.5元往返摩擦。以18日日收至25日日收为七自然日试验，剩19天，按零利率Black-76整组重估，忽略美式提前行权差异、波动率曲面变化，以下为扣55元后每组人民币损益。

| 到25日标的 | IV降至32% | 维持41.595% | 升至52% |
|---|---:|---:|---:|
| 下跌至540 | −7915 | −1148 | +7293 |
| 平在582.4 | −21097 | −10966 | +18 |
| 上涨至625 | −3000 | +4036 | +12927 |

原油即使涨到625，事件后波动率回落仍会亏损。中间波动率下若想平盘不亏，进场权利金需低至约41.53元/桶。持到期另按绝对价差支付，假设总成本55，折算保本525和635，不代替提前退出估值。裸卖跨式则怕跳涨后方向损失和提保，单腿期货也会承担方向与跳空。当前没有足够理由押注一周内实现幅度。

## 9. 下一合法交易窗口风险地图

**最先影响国内价格的是油价重开，其次才是境内日盘。** [新华社19日05:36](https://www.xinhuanet.com/fortune/20261219/cc26cf94a70f421a84ac43a480ff6015/c.html)报当地18日纽约1月原油收81.25美元/桶、跌0.32%，伦敦2月布油90.02、涨0.40%。报道晚于[SC2702夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/491adb0ce83fbda150bc9917c1361c164c4143f6/data/chat/night/part-020.json)，海外全天涨跌与中国夜段有重叠，不能全当02:30后新增。币种、品质、时差与运保费未统一，不报跨市套利。

[美国冬令时](https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst)下，按[CME周日开市](https://www.cmegroup.com/trading/files/WTI-Fact-Card.pdf#page=2)及[上期所时区对照](https://edu.shfe.com.cn/image/market/hall/20200609/1591667895436.pdf#page=28)，美国中部20日17:00对应21日07:00。[境内休市表](https://www.shfe.com.cn/services/calenderandholidays/holiday/)与[交易时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)显示周五夜盘归21日，周末无补开。21日08:55起EC集合竞价申报，08:59起撮合，09:00连续竞价，15:00日盘结束，无夜盘。原油、铜、[玻璃](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207103949576.pdf#page=1)、[PX](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207143825910.pdf#page=1)、[PTA](https://www.czce.com.cn/cn/uploadfile/2024/11/19/20241119163530748.pdf#page=2)、[碳酸锂](https://www.gfex.com.cn/gfex/tslcpjt/202608/8ac6f2a81b754582876d921cafa64e20/files/af7181a46b4f4d91a50abe2c306151e9.pdf#page=3)日间连续交易均从09:00开始。运价定盘在EC收市之后，获知后最早能参与22日集合竞价，【C1】只观察此后连续交易，周一夜间不能抢先成交。

## 10. 未来24小时／7天事件

**未来24小时没有计划内欧线定盘，最值得追踪的是实际离港日。** 以下均为北京时间，数值边界是压力情景，不代表市场共识。

- 至20日17:42，关注天气、绕航及港口延误。若高价航次跨过20日24:00才离港，同一票运费由X移向Y，弱X可能只是推迟入样。
- 21日15:05，[航交所发布第二期](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)。按【C1】检验定盘与随后交易价。28日第三期在七天窗口外，15:05发布，若异常以[交割细则](https://www.shfe.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)为准，最后交易日15:30后交割结算价不调整。
- 23日23:30，[美国EIA周报日历](https://www.eia.gov/petroleum/supply/weekly/schedule.php)对应美东周三10:30。若原油与成品油同步去库且炼厂加工未降，油价上涨才多一条需求支持；单靠出口跳升去库不足以买跨式。
- 24日04:00，[美国农业部NASS](https://www.nass.usda.gov/publications/calendar/reports-by-date?month=12&view=l&year=2026)发布生猪与冷藏库存。生猪存栏与冻肉同步增会削弱肉价，同时可能增加饲料需求，传到国内须再看进口和到港。24日另据[锦桥纺织网18日报道](https://www.sinotex.cn/News/View.asp?id=270828)观察逸盛宁波220万吨/年装置计划重启是否兑现，延期将削弱加工差收窄判断。
- 25日02:00农产品、02:30能源按[CME平安夜安排](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/christmas-holiday-settlement-times-2026.pdf#page=1)提前结算，当地25日不发布结算价。境内照常交易，外盘价格滞后会放大追涨和跨市对冲风险。

## 11. 最终行动四行

A. 继续空仓，欧线近月对第二轮涨价的保护不足以覆盖成本和盘后定盘风险。  
B. 【C1】只在第7章联立条件满足后复核空一手EC2612，未证实离港运价分布前不建仓。  
C. 21日15:05看上海航交所定盘，同时核对高价航班是否延迟离港。  
D. 回避直接做空EC2701和裸卖原油跨式，前者暴露在1月提价，后者承担假期跳空。
