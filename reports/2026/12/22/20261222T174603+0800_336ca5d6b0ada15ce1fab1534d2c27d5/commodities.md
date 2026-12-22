# 商品 Radar｜沪铜近月紧张，什么价格还值得等

北京时间截点 **2026-12-22 17:09** · 规则 v26 · 交易日12月22日 · [商品仓 c2e8fc2079d1c41e4d5cea33f4b19664395dfae6](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/radar_manifest.json)

## 1. 一句话结论

**继续空仓。** [沪铜一月对二月](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-002.json)已贵2550元/吨，紧张已反映，等回落才复评多一月、空二月。【C1｜触发12月23日沪铜现货均升水≥3200且仓单≤9674后，当晚21至23时1–2月组合卖价2020至2050；撤销任一数据缺失或不符、组合买价≤1850或超时未成】

## 2. 数据质量与覆盖数表

**日收能比较方向，结算能比较库存持有期间的期价变化，现货紧缺还要回到交割地。** 以下均为北京时刻。日终数据来自 Wind，外部公开资料另标，检索于12月22日17:10至17:36，限截点前已公开信息。

| 能回答什么 | 已核范围 | 影响 |
|---|---|---|
| 哪些板块一致 | [16:42全表](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/radar_screen.json)覆盖黑色、有色及贵金属、能源化工、新能源、农产品和航运等77种。[21日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-21.json)与[22日16:36日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/latest.json)各806个同代码合约，无增退，主力均未变 | [20次同月结算收益](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/market_state_latest.json)与[逐月持仓](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/commodity_context.json)可比较。液化气、油菜籽、纯苯、苯乙烯、鸡蛋的活跃曲线配对变化，停用跨配对趋势 |
| 变动在哪一段 | [22日08:23夜盘记录](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/night_session/latest.json)覆盖21日晚至22日凌晨，500份合约有正成交五分钟线，主力55种，分布为23时42种、01时10种、02:30三种 | 仅用已完成的最后有成交线，非交易所最终收盘。其余306份和22个主力没有该末值，不补零，不用夜间持仓归因。22日晚尚未发生 |
| 期权能否看偏斜 | [64个产品的450份期权](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/options/snapshots/2026-12-22.json.gz)中有成交346，零成交104，成交未知0。[逐字段覆盖](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/options/latest.json)按全部／有成交计，IV为345/450、345/346，Delta与Gamma各439/450、346/346 | 每种只见一个到期样本，不外推期限结构、全链持仓或做市商净方向 |
| 能否核价和执行 | [22日字段复核](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/wind_daily/field_quality.json)中21日期货806份昨结衔接一致，22日期货及期权结算仍待下次验证。[主力参数](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/contract_terms.json)与[合约目录](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/contract_meta.json)分别核实 | 合约非主力时另查条款。供应商原生仓单不合并单位，未核实的现货代理不入基差。对非同步报价不计算套利收益 |

[上期所时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)、[休市安排](https://www.shfe.com.cn/services/calenderandholidays/holiday/)与[郑商所交易日定义](https://www.czce.com.cn/cn/rootfiles/2018/11/09/1538464104442561-1538464104468658.pdf#page=202)按前一工作日晚归次日。[广期所碳酸锂合约](https://www.gfex.com.cn/en/LithiumCarbonateO/202601/bfb5c3606c8e4736abc7a82acc9bb520/files/6172e018686548e69c26a7d1ce6357e7.pdf#page=7)及[大连铁矿交易时段资料](https://marketsopen.today/zh/dce/i)辅助区分日盘品种与23时结束品种。以实际记录认定覆盖，不把缺夜间成交等同停盘。

**单列仓外新增的瓦楞原纸。** [上期所期货通知](https://www.shfe.com.cn/publicnotice/notice/202611/t20261127_834270.html)列12月18日09时起交易八个月份，[期权通知](https://www.shfe.com.cn/publicnotice/notice/202611/t20261127_834271.html)列当晚21时起首挂CM2705和CM2706对应期权。[广东省造纸行业协会21日披露](https://www.gdpaper.cn/xhxw/info_23.aspx?itemid=6652)，五月首日收2702元/吨，较[挂牌基准2580](https://www.shfe.com.cn/publicnotice/notice/202612/t20261217_834522.html)高4.73%，成交15733手，占八个月份合计18815手的83.62%。[九期网22日15:12的延时报价](https://www.9qihuo.com/hangqing?shichang=SHFE)中五月2692、六月2691元/吨，五月持仓12762手、成交5659手。页面五月涨28是最新价减开盘2664，不能当对前收的涨幅。五月比首日低10元，较六月只高1元，缺少短缺的曲线证据。等现货订单与交割品报价验证。上市未满五个交易日，未核同日完整期权、夜盘或结算，不混入77种期货和64种期权的仓内分母。

## 3. 商品仪表盘

**最一致的是贵金属走弱。黑色、油品看收盘和看结算会得出不同结论。** 主力按仓内合约列示，郑商所705、703分别为2027年5月、3月。除金元/克、银元/千克、原油元/桶、鸡蛋元/500千克、欧线指数点，其余为元/吨。日收比21日收，结算比21日结和[15日同约结算](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-15.json)。持仓变化按主力和该品种全部合约分别计手。

| 板块与品种 | 收盘／结算 | 收盘日变% | 结算日／五日% | 主力／全月增减 |
|---|---:|---:|---:|---:|
| 黑色·[螺纹钢RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-020.json) | 2948／2942 | +0.27 | -0.34／+0.03 | +28562／+17813 |
| 黑色·[铁矿石I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-018.json) | 618.5／619 | +0.65 | -0.08／-0.48 | -8096／-8395 |
| 金属·[铜CU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-019.json) | 91150／91750 | -1.16 | -0.01／+5.04 | +4941／-2531 |
| 金属·[黄金AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-019.json) | 778.32／784.22 | -1.56 | -0.77／-1.46 | +2032／+9983 |
| 金属·[白银AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-019.json) | 9874／10044 | -3.79 | -1.90／+0.08 | +16890／+33126 |
| 能源·[原油SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-019.json) | 582.8／580.8 | +1.06 | -0.65／+6.80 | -1714／-1289 |
| 化工·[乙二醇EG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-018.json) | 5022／5000 | +1.37 | +0.85／+6.41 | +28199／+28267 |
| 化工·[对二甲苯PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-017.json) | 8268／8274 | +0.61 | +0.15／+5.72 | +1407／-1195 |
| 化工·[PTA（TA703）](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-017.json) | 5964／5964 | +0.40 | -0.23／+5.19 | +6978／-31012 |
| 轻工·[胶版印刷纸OP2702](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-020.json) | 3662／3644 | +2.06 | +1.84／+3.41 | +287／+289 |
| 新能源·[碳酸锂LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-019.json) | 90720／90720 | +1.02 | +0.67／+7.08 | +4568／+1439 |
| 农产品·[棉花CF705](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-016.json) | 15245／15290 | -1.07 | -0.94／+0.16 | -1932／-32773 |
| 农产品·[鸡蛋JD2702](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-018.json) | 2909／2897 | +2.32 | +2.26／+2.62 | +17796／+1584 |
| 农产品·[生猪LH2703](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-018.json) | 8815／8780 | +2.08 | +1.50／-1.79 | -21145／-25115 |
| 航运·[集运指数（欧线）EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-019.json) | 3788／3754 | -0.49 | -1.08／+3.00 | -245／+81 |

[分时与持仓对照](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/commodity_context.json)显示，全表收盘涨跌平42／30／5，结算34／36／7。两个收益均非零的70种中25种反号，45种同号，另7种至少一边为零，缺值0。两种持仓变动均非零的72种中17种反号、55种同号，另5种有零，缺值0。PTA与铜都不能凭主力增仓推断该品种各月合计加杠杆。

| 代表合约 | 前收 → 夜盘末 → 日收 | 夜末比前收／前结% | 日收比夜末% |
|---|---:|---:|---:|
| CU2702 01:00 | 92220 → 91760 → 91150 | -0.50／+0.00 | -0.66 |
| AG2702 02:30 | 10263 → 10041 → 9874 | -2.16／-1.93 | -1.66 |
| SC2702 02:30 | 576.7 → 577.9 → 582.8 | +0.21／-1.15 | +0.85 |
| I2705 23:00 | 614.5 → 620.5 → 618.5 | +0.98／+0.16 | -0.32 |
| TA703 23:00 | 5940 → 5956 → 5964 | +0.27／-0.37 | +0.13 |
| EG2702 23:00 | 4954 → 4954 → 5022 | +0.00／-0.08 | +1.37 |
| OP2702 23:00 | 3588 → 3652 → 3662 | +1.78／+2.07 | +0.27 |

夜末相对前收26涨27跌2平。改与前结相比，51个非零对照中21个反号，另4个有零。夜间对前收与随后日盘分段反号26／52，另3个有零。螺纹和铁矿虽都收高，铁矿日盘已回吐，需成材成交和炉料补库同时增强才追认需求。原油周涨幅已大，日收上涨与结算下跌并存。乙二醇从夜末到日收才转强，下一次港口去库比同链价格更有判别力。

鸡蛋主力增量远多于各月净增，生猪反而全月减仓，等出栏量与现货验证。碳酸锂五日结算涨逾7%，全月仅增1439手，待电池排产与库存同向。胶版印刷纸涨幅主要在夜间，若纸厂报价不能跟上，日内增量不足以单独支持追价。

## 4. 当前供需与合约定价的分歧

**可马上提取的铜确实贵，但现有证据还不足以追买一月相对二月的升水。** 以下外部资料于北京时间12月22日17:17–17:23检索，只取17:09前的观测与发布。交易所、行业调查和 Wind 分列。

**先看货在哪里。** [上期所12月18日库存周报，铜总计及分地区合计](https://www.shfe.com.cn/data/tradedata/future/stockdata/weeklystock_20261218/ZH/all.html)显示，一周内符合交割品质的货物40060→39506吨，仅减554吨，已制成仓单的部分反增2126至13406吨。上海已制单量减4428吨，江苏增4725吨。全国总量足以掩盖上海局部短缺，也说明制单变化不宜直接当消费。未制单的合格货仍有26100吨，货权、地域和能否即时注册另说。

[Wind 仓单，品种行16](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-019.json)从[16日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-16.json)的30056降到[18日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-18.json)13406，再到[21日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-21.json)11375、22日9674，最新减1701。18日与交易所吨数相同，22日官方逐仓日报外部检索未获得可靠数据，后两天保留供应商原生数值，不把它分配给一月。按同尺度假设，若未来两次净减仍各1701，则只剩6272；要扳回18日至今的全部降幅，需净增3732，约等于18日未制单合格货的14.3%。这是可检验的补货量，期价本身不能唯一反推出库存。若25日合格总量守住39506吨且制单回到13406吨，短缺叙事就很弱。

**再看谁愿意付钱。** [SMM 12月22日沪铜现货午评](https://hq.smm.cn/copper/content/SYFPSQGNIOQSZOEYD7IDEHP4MPBO5F3HWPHMLDY)的[公开原文，见“可流通货源持续偏紧”条](https://news.smm.cn/keywords/%E6%8A%A5%E4%BB%B7?page=1)报上海1号电解铜对 CU2701 升3200–3600元/吨，均值3400，日升250。SMM同时估算当月进口盈利110至440元/吨，若窗口持续，补货会侵蚀近月溢价，不能将估算当成可执行的跨市利润。进口到货少，但部分加工厂已经停炉，盘中也有让价。[当晨回顾](https://news.smm.cn/keywords/%E9%93%9C%E4%BB%B7)还记录了交割后提货。只用上海1号同基准报价，不拿非注册货成交或其他品级代替。午评页面显示相对时间，未核精确发布分钟。它能检验供给方向，不能与15时价格拼成可成交基差。

[CU2701、CU2702、CU2703，期货行84–86](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-002.json)日收93700、91150、90520元/吨。两个相邻月差分别2550和630，按结算94120、91750、91120算则为2370和630。现货稀缺集中在前端。若差价只是平行铜价上涨，难解释一、二月同跌540、1070元时近月还相对走强530元。不过，持货商能从高现货升水获益，停炉与补货最终又会削弱这份溢价。更适合等现货仍贵、月差暂时便宜的组合，现价放弃。

## 5. 产业链图

**铜矿及进口铜 → 交割库 → 铜杆。** 供给延误和交割后提货都能压低可用仓单，若到港延误持续且加工厂继续接货，近月相对远月才更有支撑。以[前收](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-21.json)、[22日01:00最后五分钟线末值，行157–158](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/night/part-006.json)及[日收](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-002.json)拆开，一二月差为2020→2340→2550，走扩320、210。改看前结到今结只增260。近月减仓10270手、二月增4941手，[全月合计减2531手](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/commodity_context.json)，移仓与真实紧张可以同时存在。若现货跌破第6章门槛，即使仓单继续跌也不做。跨境补库还要等发运、到港和通关，未对齐伦铜期限、汇率、税费及可交割品牌，不报进口套利。

**亚洲出口订舱 → 离港提单 → 欧线现金交割。** 离港涨价已计入相当一部分。[EC2612 行250，22日日收2856、结算2853.5，成交215手](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-004.json)。[标准合约](https://www.shfe.com.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html)及[同版到期日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/contract_meta.json)指向12月28日；[上期能源问答57–58](https://www.shfe.com.cn/products/futures/index_f/ec_f/manual/202511/P020251118364288519657.pdf#page=36)取最后三个发布日算术均值。[上海航交所历史表](https://www.sse.net.cn/index/scfisTrace)14日、21日欧线分别2497、2900.68点。按[2026年发布表](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)和[采样规则](https://www.sse.net.cn/files/pdf/buildingRule.pdf#page=10)，最后一次通常在28日15:05公布，取21–27日实际离港提单，晚于期货收市。若迟至15:30仍未发布，需看交易所处置。

以日收反算，第三次须达到 **3×2856−2497−2900.68＝3170.32点**，再涨9.30%才毛保本，按结算则3162.82点。每多付1点往返成本，最后一次还要多3点。[Drewry 12月17日](https://www.drewry.co.uk/supply-chain-advisors/world-container-index-assessed-by-drewry?stream=business)报上海至鹿特丹40英尺箱现货周涨15%至4869美元，下一周公布停航数由三班减至一班。若只用其涨幅做压力测试，新增传导须达约62%，传入一半或全部对应交割2838.64或2911.15点，距日收−17.36或+55.15点。最关键的反证是17日报价可能已在21日定盘兑现，后者已涨16.2%，箱型、港口和计价期也不同。[马士基12月14日修订](https://www.maersk.com/news/articles/2026/12/14/pss-update-far-east-asia-to-north-europe-jan)的远东至北欧旺季附加费按2027年1月1日起计价，不能直接填入12月；[EC2701收3788](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-004.json)还要求更高的后续结算水平。留作观察。

**原油 → PX → PTA。** 上游涨价几乎全额传导，没给加工厂留下多少新增空间。[郑商所投教材料](https://www.czce.com.cn/cn/rootfiles/2021/12/30/1640081938754265-1640081938763919.pdf#page=8)以每吨PTA耗0.655吨PX估算。[3月PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-009.json)和[TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-011.json)结算8274、5964元/吨，价差5964−0.655×8274＝544.53元/吨。[15日同月](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-15.json)为5670−0.655×7826＝543.97。上游涨448，下游需涨293.44才能维持原有价差，实涨294。比[21日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-21.json)566.39反压缩21.86元。按[每手均5吨](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/contract_terms.json)买3手TA卖2手PX，五日毛变动为15×294−10×448＝−70元，少量配比偏差就能翻转结果。544.53还需覆盖能耗、辅料、折旧、资金与基差；[TA仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-019.json)1717当日未减，不能从周度降幅推出需求再加速。等下游订单与加工差同步改善。

**新棉 → 轧花 → 纺纱。** 交售尾声和可供皮棉增加并存。[中国棉花协会12月14–20日周报，锦桥纺织网21日转载](https://www.sinotex.cn/News/View.asp?id=270871)显示全国公检603.6万吨，新疆周增35.4万吨，皮棉成交偏慢。[CF仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-019.json)220→352，公检量不能视作已交割量。[CF701减CF705](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-008.json)收盘差由[21日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-21.json)380增至420元/吨，五月跌幅更大。籽棉收购成本回落有利于新增加工，旧库存兑现仍看纱厂承接；近期货源偏紧与中期供给增加可以并存。若仓单续增而近端仍强，先核等级和交割地错配。

## 6. 统一机会榜

**空仓居先。** 仅保留回落后才有价格空间的一项，达到条件也只复评，表中参考价只锚定今天的行情。

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| C1 | CU2701 多1；CU2702 空1 | CU2701=93700元/吨×5@2026-12-22 15:00日收；CU2702=91150元/吨×5@2026-12-22 15:00日收 | 1个交易日 | 未评分（一天内修复的胜率无支持） | 商品2层/中 | 受限 | 【C1｜触发12月23日沪铜现货均升水≥3200且仓单≤9674后，当晚21至23时1–2月组合卖价2020至2050；撤销任一数据缺失或不符、组合买价≤1850或超时未成】 |

第一层是近月差明显更陡、可用仓单继续收缩，第二层是SMM独立调查到进口货源偏少，部分加工厂已停炉减产。现货升水和调查不重复计，价格量仓也与曲线同源。未核国际同步价，[铜期权样本](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/options/latest_shards/2026-12-22/SHFE/CU.json.gz)四张均为二月标的，无法保护一月相对走弱。短缺逻辑受交割后提货干扰，计划赔率怕跳空。到货时点不定，只给一天修复又遇近月减仓，无法支持胜率高于保本线。运价缺下一批提单，PTA价差没有扩大到值得对冲的程度，都排在空仓后。

## 7. 最多三张完整研究／交易卡

**【C1】只研究到货延误、近月升水回落后恢复的路径。** 当前2550已达预设目标。若差价回到上周五水平，有两种原因。二月补涨而上海现货仍贵，短期局部供给可能重新主导；一月先跌则可能提前反映在途货到港。后者即使当日日终仓单和午间报价都支持交易也会亏，因而不把价格回落本身视作利好。

| 项目 | 每组一月多1手、二月空1手 |
|---|---|
| 工具及参考 | [12月22日15时日收](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-002.json) CU2701 93700、CU2702 91150元/吨，成交46212、77476手。[合约目录](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/contract_meta.json)二月乘数与[当日参数](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/contract_terms.json)一致，一月目录缺乘数。两腿均另核[上期所阴极铜细则第3–8、19、31条](https://www.shfe.com.cn/eng/services/Rules/SHFERules/202512/t20251231_829975.html)，每手5吨，每点5元，每跳10元/吨即50元。 |
| 入场和放弃 | 严格按第6章【C1】全项，取消优先。现货指23日SMM上海1号对CU2701午间均升水，仓单指23日日终 Wind 铜品种同字段。均须当晚21时前取得。未到观察日，尚未触发。 |
| 报价和顺序 | 只在指定时段连续竞价中逐笔核同步一档，各腿至少一手。组合卖价为一月卖一减二月买一，买价为一月买一减二月卖一。自21时起记录，组合买价在入场前一旦触及撤销线即整案作废。限一组、一次，买入限价不超过当时合成卖价，未成撤回。 |
| 退出 | 成交后连续监测，组合买价首次≥2550止盈或≤1850止损，24日SMM同口径均升水跌破3200也先退。最迟24日14:55开始清仓，先到者优先，跳过阈值按可得价。无展期、无实物交割。 |

[上期所交易管理办法第32条](https://www.shfe.com.cn/regulation/exchangerules/otherrules/202609/t20260914_833388.html)允许跨期指令附立即全部成交否则撤销（FOK），不参与集合竞价。[上期所8月3日通知](https://www.shfe.com.cn/publicnotice/notice/202608/t20260803_832839.html)确认铜在适用品种内，最小一手。仅在对应组合实际挂牌、双腿与限板参数可核、往返成本预算不超过400元时研究执行，单腿日量不保证组合深度。进场只用交易所组合指令，缺同步、无对应指令或不能同时成交即放弃；若平仓受阻，优先再次以组合减仓，出现单腿残留立即平残腿，板封仍会暴露方向风险。按[同版到期日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/contract_meta.json)两腿分别为2027年1月15日和2月15日；节假日有调整以届时通知为准。一月一般持仓到12月末须调成5手倍数，本方案提前退出，不让一手进入交割月。

**一天够不够。** [14日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-14.json)、[15日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-15.json)、[16日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-16.json)、[17日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-17.json)、[18日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-18.json)、[21日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/snapshots/2026-12-21.json)、[22日](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-002.json)同一对合约收盘差依次2490、2510、2720、1880、2020、2020、2550。六个相邻变化中仅最后一次扩大至少500，最大收缩840，远超止损距离。此前六天仓单均高于9674，唯有今天同时满足两项实体门槛，尚无后续样本。选择2020作下沿取自两次收盘，1850比近期低点低三跳，取作主观失效线。3200取今日报价下沿，9674要求制单量不反弹。不能把不同时间点的收盘差当成上述夜盘路径曾成交。

**同时满足有多难。** 触发时卖价减买价等于两腿买卖差之和。按每跳10元，卖价2020时宽度合计最多160，卖价2050时最多190，才不会先碰到撤销线。例示一月93190/93200、二月91150/91160，合成买2030、卖2050，价格约束有交集。 按SMM 22日上午隔月差2130–2500与均升水3400比较，比例约63%–74%，仅作同一上午的量级对照。若次日升水仍3400，入场区要求比例降到59%–60%，恢复至2550又需75%；若只守住3200，目标需要近80%。这些数是必要的相对幅度，不是估计的传导系数。固定二月91150，一月须从93700跌至93170–93200；固定一月，二月须涨至91650–91680。前者更容易被供应改善解释。若缺货直接推动近月继续上涨，整段都不能参与。

**成本和收益。** [九期量化两腿费表，费率更新时间12月18日](https://hq.9qihuo.com/shouxufei/heyue/cu)示开仓约万分之0.51、平今万分之1。23日晚与24日日盘属同一交易日。按条件示例93200/91150，双腿开平约139元，连经纪加收预算160元，另留四次单腿各一跳共200元执行余量、资金及杂费40元，合计400元/组。资金部分按双边占用约10万元、年化5%一天约14元再留余量。若以买卖档成交，执行余量只计额外冲击，估算未用部分仍作扣减。

| 最先发生的结果 | 退出一月/二月示例 | 条件差2050入场，近腿＋远腿−成本，元 | 以今日差2550作静态对照，元 |
|---|---|---:|---:|
| 回到今日收盘差 | 93700/91150 | 2500＋0−400＝2100 | −400 |
| 到时保持入场差 | 93200/91150 | 0＋0−400＝−400 | −2900 |
| 触及失效线 | 93000/91150 | −1000＋0−400＝−1400 | −3900 |
| 跳至1500才成交 | 92650/91150 | −2750＋0−400＝−3150 | −5650 |

最后一列仅比较相同终值，今天已达目标不会开仓。保本需多80元/吨。条件价最差一端净盈亏比1.50，两状态保本胜率40%，时间退出另算；若买在2020则目标净赚2250、计划亏1250。要求净比至少1.5时，5×(2550−入价)−400≥1.5×[5×(入价−1850)＋400]，解得最高2050。若成本增至600，上限2010，交集消失。若只修复至今天结算差2370，则2050入场仅赚1200，低于计划损失。仓单依旧很少但价差只回到2130也刚好保本。没有依据认定一日内能超过胜率门槛。

**最强替代是直接多一月。** 同一触发时点假设93200，单手往返预算200元，止损240元/吨，使计划风险与组合相同，均为1400元。若一月独涨500，单腿净赚2300，比组合多200；若一月不动、二月跌500，组合仍赚2100，单腿亏200。两月同时跳低500且月差不变，组合持至时间退出仍亏400，单腿越过止损、跳空到位亏2700。近期实际一月跌而月差扩，更适合隔离共同铜价；两者都缺稳定修复证据，空仓在这些情形损益均为零。

**保证金与尾部。** [上期所1月26日通知](https://www.shfe.com.cn/publicnotice/notice/202601/t20260126_830245.html)只覆盖当时已上市合约；[双腿近期费表](https://hq.9qihuo.com/shouxufei/heyue/cu)列一般保证金11%。以保证金11%和限幅9%作压力假设，未把目录原值当执行日参数。按今日结算双边不抵扣约10.22万元，若升至16%约14.87万元，另备逐日浮亏。以条件示例为冲击起点，近跌远涨各9%则一组约亏8.34万元，连续两次相同比例复合约亏16.62万元。实际以上日结算、动态扩板和成交为准，不能视作最大亏损。拥挤平仓、物流突然恢复和两腿相关性断裂都可能使计划损失失效。

## 8. 商品期权专项

**沪银跌得够快，但按当前成本，我放弃追空，也不买双向波动。** [白银 AG2702 的22日日收9874](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/report/part-019.json)较前收跌3.79%，[15:12更新的外部行情统计](https://www.zhiqishuju.com/symbols/ag0001.html)显示跌3.56%，后者分母是昨结10239。两者和结算跌1.90%描述同一天。日量775804手、持仓295243手与外部统计相符。[同版仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/chat/futures/part-019.json)按 Wind 白银品种原生单位1234086增至1254548，增20462，偏向现货压力，但不等于社会库存或二月交割量，22日交易所逐库原文外部检索未获得可靠数据。

[纽约3月白银21日结算](https://www.cmegroup.com/daily_bulletin/current/Section62_Metals_Futures_Products.pdf)每盎司42.306美元，跌0.833；[路透22日盘中报道](https://www.reuters.com/world/india/gold-steadies-markets-await-us-inflation-data-rate-clues-2026-12-22/)现货41.31美元，同稿16:43是黄金观测时间，白银未另标时刻。境外贵金属一起下跌支持共同利率压力，不能把不同时点和月份折成跨市套利。美国通胀低于预期可能导致快速反抽，圣诞前市场变薄又可能放大下跳。

### 当历史波动高于隐波

[16:37的白银期权样本](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/options/latest_shards/2026-12-22/SHFE/AG.json.gz)中，2027年1月25日到期的 AG2702C10000、AG2702P10000 分别收515.5和633.5元/千克，成交2391、12549手，持仓1491、4738手。两腿有成交，10000比收盘高126点，选它因为分别有约±0.5的供应商Delta和相对窄的盘口，未称作最近执行价。11200购、9200沽的Delta为+0.2258和−0.2902，均在0.05容差内。Wind 两翼IV之差为49.35%−48.72%＝+0.63个百分点，10000购沽均值46.92%，偏斜很浅。样本不支持给整条曲面或远月定价。

[同合约11月25日至12月22日20次日结算收益](https://github.com/farfromexact/China-Commodities-Engine/blob/c2e8fc2079d1c41e4d5cea33f4b19664395dfae6/data/market_state_latest.json)按样本标准差乘√252得到年化48.84%。拿掉最大绝对变动日的+6.85%，只剩42.55%。同用结算，标的10044、购661、沽617，按下述模型反推均约52.45%。改用收盘，购沽为47.72%／47.07%。因此所谓隐波折价既依赖一个大波动日，又依赖把收盘对历史结算。即使原样重复48.84%的历史波动，五日一倍标准差也只约6.88%，且波动发生后可能回到原位。

### 一周后要走多远

按[上期所白银期权手册](https://www.shfe.com.cn/content/2022_rb_ag_options/manual-AG.pdf#page=7)每腿一手15千克，美式，以前述收盘假设买一组10000跨式，净付1149×15＝17235元。14:59:56.501购513/517、14:59:59.500沽630.5/640，均为历史报价，非同步成交。用两个全价差合计13.5元/千克，再加4.5元/千克费用与冲击，假定往返270元，年化2%资金成本七天约7元。模型为800步期货二叉树，每步按期货期望不变、年率1.5%贴现与立即行权取大，实际天数/365。自22日收盘至29日收盘余期由34天降至27天，逐腿同时平移六个波动率点，波动指各自收盘反解值。下表均为人民币，不作盘中动态对冲。

| AG2702终值 | 跨式降波6点 | 保持 | 升波6点 | 只买沽，保持 | 空期货一手 |
|---|---:|---:|---:|---:|---:|
| −5%至9380.3 | −2429 | −792 | +903 | +3318 | +7256 |
| 9874 | −4054 | −2129 | −205 | −1058 | −150 |
| +5%至10367.7 | −3108 | −1220 | +703 | −4303 | −7556 |

单沽为同一10000档，付9502.50元，按半组摩擦及资金预算。期货假设每手全程150元，含100元交易冲击与费用、50元保证金融资余量，实际条款待核。数值以未触发提前退出为前提。隐波不动，跨式一周近似保本点是9241或10609，比现价低6.41%或高7.44%。即使再跌5%仍亏钱。若跌后升波，单沽可赚约4164元，若上涨5%且降波，单沽约亏5246元。期货方向更直接，但反弹、连续封板、追保和夜间流动性缺口都会放大损失。

跨式持至到期的毛支付是结算价与10000之差的绝对值乘15，费用前保本8851与11149。买方不行权、不接期货时最多付出权利金和费用，卖方在单边跳空时没有同样保护。临近行权须防止转成期货。若五日内没有足以打破上述区间的新增实物冲击，我宁可错过加息预期回落带来的第一段反弹，也不把低于历史波动当作买入理由。

## 9. 下一合法交易窗口风险地图

**今晚沪铜先开市，决定【C1】的下一份仓单还没产生。** 按[上期所交易时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)、[2026年休市表](https://www.shfe.com.cn/services/calenderandholidays/holiday/)及[年末安排](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834543.html)，22日20:55开始集合竞价申报，21时连续竞价归23日。沪铜至23日01时，白银及原油至02:30，沥青至23时。欧线无夜盘，下一次连续交易23日09时。今晚观察价差能否维持，不能用23日尚未出炉的数据倒推今晚可以交易。

[伦敦金属交易所电子时段](https://www.lme.com/Trading/Trading-venues)为当地01–19时。截点伦敦冬令时09:09，常规交易尚余9小时51分，至北京时间23日03时；沪铜15时收盘后仍有海外增量，外部检索未获得可靠数据核实同期限同步成交。若伦铜跳升带动二月追涨，境内近月差可能被压低；若进口货恰好补齐，类似的价差走势反而预示继续收窄。只按第7章处理，缺独立现货验证时不接。伦敦圣诞假期临近，报价变薄也会放大平仓成本。

## 10. 未来24小时／7天事件

**先等上海现货和制单量，随后检验周库存能否确认真正的消耗。** 以下均为北京时间；观察安排不代表已发布。

| 时段 | 影响判断的结果 |
|---|---|
| 未来24小时，23日01时及午间至收盘后 | [美国农业部NASS日程](https://www.nass.usda.gov/publications/calendar/reports-by-date?month=12&view=l&year=2026)22日美东12时发布棉花轧花数据。若加工加快、国内仓单也增，五月棉花供应压力更可信。上海跟踪同口径铜午评及日终仓单，按【C1】复核；若风雪缓解、到港恢复并压低现货报价，仓单单独下降不足以支持正套。 |
| 23日23:30及24日04时 | [EIA周报日程](https://www.eia.gov/petroleum/supply/weekly/schedule.php)按美东周三10:30的常规时间，若美原油与成品油库存共降、炼厂开工回升，关注成本压力能否再次传至PX。只涨原油而加工差再压缩，不追PTA。[NASS](https://www.nass.usda.gov/publications/calendar/reports-by-date?month=12&view=l&year=2026)美东23日15时公布猪群与冷库数据，供给若扩张先影响海外猪价和饲料，国内还需进口成本与出栏节奏验证。 |
| 24日白天至28日 | 【C1】按卡片结束。[LME休市表](https://www.lme.com/Trading/Trading-venues/Trading-times)列25、28日休市，境内仍有交易。25日跟进上期所下一周库存，若制单回升而合格货不再降，取消后续短缺判断。28日欧线先收市、后定盘，按第5章门槛判断涨价是否兑现，不能以公布后的数字补做已到期合约。 |

## 11. 最终行动四行

A. 继续空仓，沪铜前端已经补涨，缺少未来一个交易日再次大幅扩差的依据。

B. 仅在【C1】全部条件通过后复评一组沪铜正套，当前不挂单。

C. 23日核上海现货和制单量，25日用周度合格库存区分消费和提货。

D. 回避按夜盘涨跌追原油、追买欧线近月和仅凭历史波动买沪银跨式。
