# 商品 Radar｜二月美国气仍比三月贵四分之一，周末先看黄金

研究 v31，收件规则 v29。北京时间 2027-01-02 07:33 截点 · [GPT v31 全文](https://github.com/farfromexact/AI-prompt-repository/blob/fcd89074164fb01976700b29bc747c66802f8694/compiled/human_readable/radar_run.md) · 提示提交 `fcd89074164fb01976700b29bc747c66802f8694`。 [China-Commodities-Engine](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_screen.json) `2f27ad5cac2c47671ef8c2c832ec4f542ad89234`，最近中国日盘 2026-12-31。时刻默认北京时间，月份跨年。

## 1. 一句话结论

**继续空仓。** 取暖区库存充足，美气月差已收窄。24 小时最易错过 [1 盎司二月金](https://www.cmegroup.com/daily_bulletin/current/Section62_Metals_Futures_Products.pdf)避险第一跳，但按初结重试前高净赚仅 3.25 美元，回到前低亏 83.50。【G8｜触发1月2日07:33起可交易时段首次卖一3564至3565且买卖差不超1美元；撤销先见卖一低于3564或达到3660、首触失配或未成或3日07:33到时】

## 2. 数据质量与覆盖数表

由[1 月 1 日 07:01:08 全品种筛选](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_screen.json)沿[同合约和逐月明细](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)展开，行情截至 12 月 31 日 15:00。表内百分比均为 %，持仓变化单位为手，合计只含两日可比月份。

| 范围 | 可用观测 | 限制与用途 |
|---|---|---|
| [30 日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)与[31 日日线](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json) | 806→795 份合约，76 个当期品种，持仓可比 794 对 | JR 六个合约未返回，强麦退出五行且 WH701 当日空缺。普麦、早籼稻、动力煤、线材主力零成交，不以静止报价推趋势 |
| [归属 31 日的夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/night_session/latest.json) | 528 份有末根完成五分钟价，267 无夜间成交记录，归属未解 0 | 30 日晚到 31 日凌晨，非交易所夜收。不能拆分夜间持仓 |
| [结算核查](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/wind_daily/field_quality.json)、[日终状态](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/market_state_latest.json) | 期货 794、期权 435 条等下一交易日昨结验证，分别缺 1、21 | 没有以后一天的值，既非冲突也非零结算 |
| [商品期权抽样](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/options/quality_latest.json) | 64 品种，456 腿中 IV 374，Δ、Γ 各 443。正成交 374 腿，三项各 374，未知成交 0 | 有效只到所抽合约。[合约资料](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/contract_meta.json)按 31 日，交易参数另按交易所与当日提示核 |

外部现货、调查和海外初报的日期分别列在下文。Mysteel 按发布方公开段，伦敦金属交易所按当日表，部分动态网页重开不稳定，不能据以确认实盘或逐厂覆盖，旧库存不冒充周末变化。[上期所](https://www.shfe.com.cn/publicnotice/notice/202612/t20261228_834672.html)与[郑商所通知转载](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50588)明确 31 日晚没有夜盘。

## 3. 商品仪表盘

[日线和夜盘对照](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)与[五日结算变化](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_screen.json)。前收、夜末、收盘均为同一代码。夜末 23:00 属 30 日，01:00、02:30 为 31 日。[报价单位](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_terms.json)除金为元/克、油为元/桶、欧线为指数点，均为元/吨。收比前收，结比昨结，五日为同月结算收益。

| 品种、月份 | 前收→夜末→收 | 结算 | 收/结日变% | 五日% | 主力/合计持仓变动 |
|---|---:|---:|---:|---:|---:|
| 铁矿石 I2705 | 606.5→602(23:00)→606.5 | 605 | 0.00 / -0.33 | -2.81 | -1030 / 8061 |
| 螺纹钢 RB2705 | 2944→2934(23:00)→2946 | 2940 | 0.07 / 0.00 | -1.18 | -28335 / -61311 |
| 不锈钢 SS2703 | 13495→13655(01:00)→13685 | 13640 | 1.41 / 1.34 | -0.22 | -3200 / -21162 |
| 铜 CU2702 | 91680→91850(01:00)→98950 | 96380 | 7.93 / 5.37 | 5.52 | 10333 / -4753 |
| 黄金 AU2702 | 767.62→758.68(02:30)→769.8 | 762.28 | 0.28 / -0.79 | -2.33 | -7734 / -7715 |
| 碳酸锂 LC2705 | 85580→无→86200 | 86020 | 0.72 / 0.42 | -3.52 | 2319 / -2573 |
| 原油 SC2702 | 555.8→549(02:30)→573.3 | 559.1 | 3.15 / -1.38 | -2.37 | -3594 / -3222 |
| 甲醇 MA703 | 3109→3066(23:00)→3218 | 3132 | 3.51 / -1.26 | -2.97 | -77544 / -150478 |
| 对二甲苯 PX703 | 8050→8038(23:00)→8566 | 8298 | 6.41 / 2.34 | 1.57 | 16313 / 23242 |
| PTA TA703 | 5862→5846(23:00)→6248 | 6032 | 6.58 / 2.34 | 1.79 | 106051 / 72668 |
| 丁二烯橡胶 BR2703 | 17450→17080(23:00)→17595 | 17205 | 0.83 / -1.63 | 5.26 | 4127 / -20919 |
| 胶版印刷纸 OP2703 | 3664→3636(23:00)→3702 | 3654 | 1.04 / -0.05 | 0.66 | 2956 / -3765 |
| 菜籽粕 RM703 | 2131→2135(23:00)→2127 | 2131 | -0.19 / -0.65 | -3.40 | 26596 / 40716 |
| 豆粕 M2705 | 2870→2867(23:00)→2884 | 2875 | 0.49 / -0.03 | -2.71 | -35332 / -103486 |
| 集运指数（欧线） EC2703 | 2267.5→无→2300 | 2303 | 1.43 / 2.45 | -10.44 | -205 / -1012 |

75 个同时有可比价格的品种，收盘 56 涨、13 跌、6 平，结算 43 涨、26 跌、6 平。16/75 对严格反号，8 对至少一侧为零，余一品种缺值。主力和各月净变化严格反号 11/75，4 对含零，1 个缺值。[换月标记](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)中丁二烯橡胶、胶版纸、不锈钢均从二月转三月，原二月分别 −21,553、−6,691、−20,841。新主力增仓掩盖前两者总减仓，不锈钢两月都减。碳酸锂也出现单月增加、各月减少。全表同时满足两种收益、两项持仓变化均正的只有 17 个。

最强的连续涨价在铜与芳烃。铜夜末较前收 +170、较前结 +380，日盘再走 +7100。原油夜末较前收 −6.8、较前结 −17.9，日盘反弹 +24.3，收涨结跌。菜粕夜末较前收 +4、较前结 −10，随后 −8，两种日收益均负。甲醇收盘强而结算弱，各月大幅减仓，更像重估风险而非新增需求的独立证明。欧线与铁矿五日走弱，不能把能源拉升外推到运费和钢厂补库。

## 4. 当前供需与合约定价的分歧

**美国天然气的保险费仍高，空头却已先行。** [CME 12 月 31 日能源初报第 2 页](https://www.cmegroup.com/daily_bulletin/current/Section61_Energy_Futures_Products.pdf#page=2)中，纽约 Henry Hub 2、3、4 月初结 2.689、2.132、2.136 美元/MMBtu，二、三月各跌 0.059、0.010。冬季最后一段保险仍值 0.557，约为三月的 26.1%，前值 2.748−2.142=0.606。若库存宽裕让二月先回落，三月相对稳住，才赚得到价差。二、三月 Globex 各成交 107,205、73,956 手，持仓增 2,809、8,440，不证明整组深度。[美东结算程序](https://www.cmegroup.com/trading/energy/files/NYMEX_Energy_Futures_Daily_Settlement_Procedure.pdf#page=1)对应北京 1 日 03:30。

[EIA 12 月 31 日 23:30 发布](https://ir.eia.gov/ngs/ngs.html)的 25 日当周库存 3,576 Bcf，净提 79，较五年同期 3,316 高 260。东部 853 对 761、中西部 993 对 914，合计多 171，占全国超额约 66%。这比只看全国更能说明取暖区余量。[美国气候预测中心 1 月 2 日 04:00 州表](https://www.cpc.ncep.noaa.gov/products/predictions/610day/fxus06.html)对 7–11 日及 9–15 日，伊利诺伊、密歇根、纽约温度栏均 A，东北部分地区第二窗偏暖概率超八成。两窗高度重合，只算一项天气信号。它压低的是入冬季后段前的消耗，未预测二月。[同期 16–29 日展望](https://www.cpc.ncep.noaa.gov/products/predictions/WK34/)在南部平原部分地区转向偏冷，若冻产或 LNG 出口挤占国内气，缓冲可能迅速缩水。

拥挤风险已经出现。[CFTC 023651 期货表](https://www.cftc.gov/dea/futures/nat_gas_sf.htm)按 12 月 28 日持仓、[30 日发布安排](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm?page=1)，管理资金多 175,951 减空 402,713，净空 226,762 手，较前周再增 15,176 手净空。覆盖各月，不知多少集中在价差。二月再跌 0.10、三月跌 0.15，判断暖冬仍会每组净亏 563 美元。

**菜粕库存的四成增幅只在油厂。** [Mysteel 12 月 31 日 16:56 周报公开段](https://ncp.mysteel.com/a/26123116/59681E3494B78006.html)称周现货均价 2308 元/吨，下跌 67，菜籽压榨逾 14 万吨，沿海籽库存逾 45 万吨。[12 月 23 日](https://ncp.mysteel.com/a/26122318/DA63303486E93F2D.html)到[30 日分区调查](https://ncp.mysteel.com/a/26123017/E38326ADDD22BA68.html)，沿海油厂从 3.00 增到 4.20 万吨，增幅确有四成。主要地区总量却由 33.29 增至 33.71 万吨，仅增 1.26%。剔除油厂后从 30.29 降至 29.51，少 2.58%。华南少 2.50，超过华东、华北合增 1.72。库存压力还集中在生产端，终端补库也能产生这种结构。

[郑州 RM703 和 RM705 日线](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-010.json)三月收 2127、结 2131，五月收 2201、结 2197。三减五收差 −74、结差 −66 元/吨。三月单月增仓 26,596 至 717,659，成交 419,236 手。[逐月合计](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)七个月增 40,716，含五月 +12,209。近弱与供给压力相容，但周现货比三月收盘高 181，地点、税运、品质和时段不同，不能当作可交割基差。[12 月 31 日 Wind 仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)菜粕原生数 0→0，不能据此推断社会库存枯竭。[加拿大政府 11 月 4 日公告](https://www.canada.ca/en/global-affairs/news/2026/11/minister-sidhu-announces-extension-of-favourable-market-access-for-canadian-canola-meal-peas-lobsters-and-crab-through-2028.html)早已公布准入优惠延续至 2028 年，不能当作元旦新增冲击。

**铜的紧张集中在交割与地区，三月价格还被限幅截住。** [美国 12 月 30 日公告](https://www.whitehouse.gov/presidential-actions/2026/12/further-strengthening-actions-taken-to-adjust-imports-of-copper-into-the-united-states/)对附件覆盖的精炼铜自北京 1 日 13:01 起征 15%，2028 年再升至 30%。美国相对价格可通过吸引货源抬高其他地区近端成本，也可能在关税落地后减少进口需求。[伦敦 12 月 31 日官方价铜行](https://www.lme.com/Market-data/Reports-and-data/LME-Official-Prices)现金及三个月卖价 12280、12100 美元/吨，近端高 180。缺到岸条款与同步汇价，不折算成无风险价差。

[上期所 1、2、3 月日线](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-002.json)一减二结差从 3660 收至 2450，二减三从 1200 扩至 2980。收盘一减二 2490，二减三 98950−96580=2370。[二月板幅 9%](https://www.shfe.com.cn/publicnotice/notice/202606/t20260630_832357.html)，三月收在前结 90270 上浮 7% 后按十元取整的位置。[12 月 31 日复市提示](https://www.hsqh.net/col155/25028)确认三月首板，4 日改为 10% 和 12% 保证金。三月只需补到 97750，二月不动，收差也可回到 1200。另一面，三月不动而二月回到结算 96380，价差已是 −200。若这时还要求倒挂至少 1200，三月就得跌至 95180 以下或持平该线，可能是全曲线下移。

[Wind 铜仓单原生数](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)5965→5689，[31 日 15:15 仓单日报转载](https://market.cnal.com/shfe/2026/12-31/1798701301674645.shtml)核到完税铜减少 276 吨。[Mysteel 当日现货样本](https://youse.mysteel.com/a/26123113/AEB2E3CAB4CDD598.html)社会库存 5.87 万吨，较 24 日增 0.35，上海 3.65 增 0.50，其他地区合计反降 0.15。[SMM 31 日早市 1 号铜](https://news.smm.cn/keywords/%E4%BA%A7%E9%87%8F?page=4)均升 2625 元对一月，[长江 13:05 系列](https://www.ccmn.cn/news/ZX018/202612/24e3904e01e947fd8328ed8f173eac59.html)98500 对二月 98770 却为 −270。不可跨月份和时刻相加。复市先看两月恢复双边后，同地同税同品质现货可卖价减二月可买价能否为正，并看后续进口能否变仓单。若升水与去仓并存，才支持二月稀缺。否则更像三月补涨，不能用二月看跌代替。

## 5. 产业链图

**海运风险先进入原油，未必进炼化利润。** [上海原油 12 月 31 日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-005.json)二、三月收 573.3、565.3 元/桶，结 559.1、552.4，月差分别 +8 和 +6.7。首月一月仅成交 6 手，不采用它的折价。[新华社 1 月 1 日结算报道](https://www.thestar.com.my/news/world/2027/01/01/crude-futures-settle-higher)二月 WTI 涨 4.51 至 80.87，三月布伦特涨 6.01 至 90.33 美元/桶。改用[同月三月 WTI 初结](https://www.cmegroup.com/daily_bulletin/current/Section61_Energy_Futures_Products.pdf#page=1)80.40，布油溢价 9.93，已在支付海运风险。[美国 EIA 12 月 30 日周表](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_NUS_W.htm)截至 25 日商业原油库存由 423.309 增至 428.269 百万桶，[炼厂利用率](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm)由 98.2% 降至 97.3%，日产原油从 1,419.4 降到 1,415.6 万桶。库存增加可以来自炼厂少吃油，不能证明海湾船货会准时到达。 二三月结差还从 9.3 降至 6.7。若实际断供，先看布油相对内陆油进一步走强和上海二月升水扩大。若运费上升而成品需求跟不上，炼厂可能少开工，现货释放反压近端。

**芳烃向聚酯传导，盘末利润表象比全天强。** 按[郑商所 2021 年用量示例](https://www.czce.com.cn/cn/rootfiles/2021/12/30/1640081938754265-1640081938763919.pdf#page=8)取每吨 PTA 耗用 PX 0.655 吨。[TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-010.json)减 0.655 倍[PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-009.json)收盘由 589.25 升至 637.27 元，结算只从 583.26 到 596.81。原料耗用假设多 0.01，收盘口径水平低 85.66 元，仍缺能耗、运费、税差、合同滞后。不能视作利润。TA701 减仓 43,320 手亦解释部分主力增量。若下游订单不接涨，原料锁价的短期好处会消失。

**矿石到螺纹没有同步扩张。** [统计局 12 月 31 日](https://www.stats.gov.cn/sj/zxfb/202612/t20261231_1966220.html)制造业 PMI 49.5，生产 51.2、新订单 49.3。[12 月 15 日地产数据](https://www.stats.gov.cn/sj/zxfb/202612/t20261215_1966081.html)前 11 个月投资同比 −22.1%。铁矿五月收平、螺纹五月结平，各月持仓却一增一减。需求端与钢厂补料两种节奏可并存。需要钢材去库同时矿石现货走强才改看需求主导，缺同日厂库和焦炭入炉成本，不做钢厂利润。

**菜籽到饲料，成本压力先在油厂显现。** 籽到港、开机提高能增加菜粕供应，油脂价格强还会补贴压榨，但粕库存只有从厂内转到厂外且成交价继续下探才能确认消化不足。若替代豆粕带来补库，近月先反弹，远月供给压力可同时保留。这也是不把美气与菜粕视为同一空头的原因。

**黄金的短期驱动是运输与能源风险是否外溢。** [路透 1 月 2 日 07:31:23 快讯](https://www.reuters.com/world/middle-east/trump-says-us-struck-iran-missile-aerial-drone-attack-2027-01-01/)引述美国总统称美方已对伊朗发动导弹和空中打击，距截点约 97 秒。能确认的是这项公开说法。[英国海事贸易行动办公室 1 月 1 日简报第 2 页](https://www.ukmto.org/-/media/ukmto/products/20270101-ukmto_vra_overview_u.pdf?rev=829d657a38a448889eaf367be64ca2e0#page=2)显示 12 月 24–30 日霍尔木兹双向日均约 31 艘次，只取 UKMTO 一套计数。它是事前基线，船次不等于载货量，更不能证明事后新增停航。

[CME 12 月 31 日金属初报首表](https://www.cmegroup.com/daily_bulletin/current/Section62_Metals_Futures_Products.pdf#page=1)中，2 月 1 盎司黄金 1OZG7 开 3539.50、高 3606、低 3519.25，初结 3596.75 美元，上涨 63.25，成交 46,480 手，未平仓 19,733、减 1,514。标准金同月初结 3596.70。[结算规则](https://cmegroupclientsite.atlassian.net/wiki/spaces/EPICSANDBOX/pages/457088147/Gold)按标准金美东 13:30 时段结果取到 0.25 美元，[元旦不另结算](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/new-years-eve-holiday-settlement-times-2027.pdf)。[CME 延迟报价页](https://www.cmegroup.com/markets/metals/precious/1-ounce-gold?gclsrc=aw.ds)曾显示 1 日 16:33:57 北京时间 3591，动态值无法稳定回读，且早于消息，统一按初结作风险比较。没有可核的消息后双边价，不能估算真实第一跳。

[世界黄金协会 11 月 3 日三季报](https://www.gold.org/news-and-events/press-releases/central-bank-buying-and-etf-inflows-support-gold-demand-q3)全球央行及官方机构净购 321 吨，同比增长 42%。[协会 12 月 8 日月报](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12?report=november2026)11 月实物支持黄金 ETF 却减 21 吨至 4254 吨。前者给中期支持，后者显示持有成本未消失。[12 月 31 日美债实际收益率镜像](https://commoditieschart.net/us-real-interest-rates)十年达 3.01%，若油价先推高利率和美元，避险需求未必足够。

## 6. 统一机会榜

现=参考价，条=条件价，分数不代表胜率

| 方向 | 总分 | 逻辑25 | 赔率25 | 催化20 | 价与波15 | 技术15 | 预期持有 | 阶段 | 工具 | 亏损封顶 |
|---|---|---|---|---|---|---|---|---|---|---|
| N8 美国气二三月差收窄 | 现67/条73 | 20/19 | 14/20 | 15/15 | 10/12 | 8/7 | 至1月8日03:20 | 待触发 | NGG27 空1；NGH27 多1 | 否 |
| R8 菜粕反弹做空 | 现64/条68 | 19/20 | 16/18 | 12/12 | 9/10 | 8/8 | 至1月13日14:50 | 待触发 | RM703 空1 | 否 |
| G8 周末回撤买黄金 | 现61/条66 | 16/15 | 9/17 | 18/17 | 9/10 | 9/7 | 至1月5日22:30 | 待触发 | 1OZG7 多1 | 否 |

- N8｜NGG27=2.689美元/MMBtu×10000@2027-01-01 03:30初步结算；NGH27=2.132美元/MMBtu×10000@2027-01-01 03:30初步结算｜商品2层/中｜条件价=二减三0.600美元/MMBtu｜【N8｜触发1月4日07:00起三州至少两州双窗偏暖且交易所整组买一首次到0.600至0.606；撤销开市起双暖不足两州或州表缺报、整组卖一先至0.400及以下或0.690及以上、首触失配或未成或5日03:20到时】
- R8｜RM703=2127元/吨×10@2026-12-31 15:00收盘｜商品2层/中｜条件价=2131元/吨｜【R8｜触发1月7至8日日盘新周报均价低于2308且新库存合计高于33.71、剔厂高于29.51后首次买一2131至2135；撤销4日09:00起先成交至2090及以下或2146及以上、新数据任一不符、首触未成或8日14:50到时】
- G8｜1OZG7=3596.75美元/盎司×1@2027-01-01 02:30初步结算｜商品2层/中｜条件价=3565美元/盎司｜【G8｜触发1月2日07:33起可交易时段首次卖一3564至3565且买卖差不超1美元；撤销先见卖一低于3564或达到3660、首触失配或未成或3日07:33到时】

现、条都按下列期限和往返预算计。分别比较五项，分数只用于粗排，不表示三分之差可交易。

- 【N8】库存缓冲和独立气象预测给两层支持，已缩的价差不再记一票。参考价赔率薄，基金净空使回补风险偏大。反弹至前差附近改善赔率和位置，但价差转强也使基本判断与技术各降一分。
- 【R8】近月相对五月更弱，压榨和周现货提供另一层。油厂外去库削弱逻辑，弱势已计入三月价格，催化又可能来晚。条件价必须同时有厂外累库和现金价继续下移才改善逻辑，价格回升 4 元本身没有这个作用。
- 【G8】央行净购与新地缘冲击构成两层，前者低频，后者未核实际断供。美元利率和基金流量相反。首跳的时间价值最高，离低点远、隔周流动性薄，参考赔率最弱。若回落，成本下降，但市场可能已否决持续避险，逻辑、催化、技术一并下调。

## 7. 最多三张完整研究／交易卡

按每种货币原币，现价一列均是同样持有期的反事实，条件一列取允许区间较不利端，既不倒推成交，也不承诺能平仓。开仓只用已公布的数据与逐笔足量报价。先核当日交易状态、限幅、保证金和全部成本，超预算、无法确认先后或整组不能锁定就放弃。入场后一旦可平价到目标或失效线，先到先退，极端时按下一实际可成交价，时间到退出，不加仓、不移仓。保本率只用好坏两态净亏除以净赚与净亏之和，未赋胜率。

**【N8】卖二月冬季溢价，保留三月。** 按[NYMEX 第 220 章](https://www.cmegroup.com/rulebook/NYMEX/2/220.pdf)每腿一手各 10,000 MMBtu，单腿 0.001 美元等于 10 美元（规则对特定跨商品组合另有例外，这里不套用）。[合约时段转载](https://www.schwab.com/node/22011)按芝加哥 1 月 3 日周日 17:00 对应北京 4 日 07:00 开，常规每日北京 06:00–07:00 休息。交割月首日前第三个营业日终止交易，计划远在实物交割前退出。逐次更新只读[NOAA 两张州表](https://www.cpc.ncep.noaa.gov/products/predictions/610day/fxus06.html)，三州中至少同两州温度在 6–10、8–14 日两窗均 A，才有跨期的需求基础，截点三州通过。只有交易所价差单或等效的不可拆组合才可参与。只看单腿日高低无法判定顺序。

| 最小组合 | 参考与首笔 | 收敛目标 / 失效 / 最晚退出 |
|---|---|---|
| 空 NGG27 一手、多 NGH27 一手 | [1 月 1 日 03:30 初结](https://www.cmegroup.com/daily_bulletin/current/Section61_Energy_Futures_Products.pdf#page=2) 2.689−2.132=0.557，【N8｜触发1月4日07:00起三州至少两州双窗偏暖且交易所整组买一首次到0.600至0.606；撤销开市起双暖不足两州或州表缺报、整组卖一先至0.400及以下或0.690及以上、首触失配或未成或5日03:20到时】 | 按整组卖一回补至 0.400 / 0.690，或双暖不足、更新缺报即退 / 1 月 8 日 03:20 |

三月不动，入场要二月 2.732–2.738，低于前结 2.748，允许风险反弹，但不追取暖预报已变的上涨。目标差比现值少 0.157，约是二月节前一日振幅 0.185 的八成半，仍保留约七成冬季升水。止损在前差上方约半个振幅。都是压力假设。做到目标可以是二月 2.532、三月 2.132，也可以两腿都涨而三月多涨。每组预留 6,000 美元占资测算，四次单边各费 5 加滑移 10、资金按年 4.5% 四天约 3，共 63 美元。[CME 保证金页](https://www.cmegroup.com/markets/energy/natural-gas/natural-gas/margins?redirect=%2Ftrading%2Fenergy%2Fnymex-natural-gas-futures.html&videoId=6387831224112)未取得可靠同时跨月抵扣，规则 589 触发的中断也可能妨碍退出，预留不能代替实际保证金。

净额为入差减出差乘一万再减 63。按参考/条件依次，目标 +1507/+1937 美元，时间到若回 0.557 为 −63/+367，失效 −1393/−963。保本差 0.5507/0.5937，盈亏比 1.08/2.01，二态保本率 48.0%/33.2%。突发寒潮使价差跳至假设 0.789，损失 2383/1953。若实际只压到 0.500，则赚 507/937，连条件端也不抵认错。参考价先做能抢到不反弹就收敛的一段，却多担 430 美元计划损失，且在未来 24 小时无合法新仓窗口。

同窗直接空二月避开三月跟跌，假设一手成本 32 美元，仍用 2.532 和 2.822（固定三月加两道差值）作出口，从 2.689 进赚 1538 或亏 1362，从 2.732 进赚 1968 或亏 932。若两月一起涨 0.15，裸空先越止损，价差不变只付摩擦。若预报转冷，价差也会扩大。偏好差价是为了剥离两月共同的能源冲击，若三月比二月更易下跌则应连组合也放弃。

**【R8】菜粕先看库存是否扩散。** 筛选三月因对临近供给敏感、仍有流动性。卖近买远要承担五月也下跌的风险，三月减五月结差已经 −66。保持五月 2197 不动，三月到 2090 要把差压至 −107，若两者等额下跌则月差没有收益。[大商所 M2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-007.json)收 3084 与三月菜粕相差 957 元/吨，蛋白替代可能托底，不能按一吨换一吨硬做。

| 最小单位 | 参考与首笔 | 目标 / 失效 / 最晚退出 |
|---|---|---|
| 空 RM703 一手，[10 吨、每跳 1 元/吨](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_terms.json) | [12 月 31 日 15:00](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-010.json)收 2127，【R8｜触发1月7至8日日盘新周报均价低于2308且新库存合计高于33.71、剔厂高于29.51后首次买一2131至2135；撤销4日09:00起先成交至2090及以下或2146及以上、新数据任一不符、首触未成或8日14:50到时】 | 可买价 2090 / 2146 或新一轮数据否决 / 1 月 13 日 14:50 |

均价单位元/吨、库存万吨。等节后第一份同口径周报与首份库存分区都公开，晚者为准。最新一周与节前比，总量和剔厂同时增才能推翻区域去库，均价续跌才说明压力传到买方。当前剔厂在降。7 日开盘前若均已披露，取日盘首次入带，盘后披露只能顺延到下一允许时段。若先跌到目标或 8 日仍无交集，取消。夜盘也监测撤销。价格在结算与夜末之间才试，假如均价 2300、总量 34、油厂 4.2，剔厂 29.8，期货 2131，则条件可兼容。数据强弱只作示例。

按[三月结算波动窗口](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-017.json)年化约 12.6%，2127 乘 12.6% 再乘 √(5/252) 约 38 元，目标跌 37 元。2146 比节前昨结高一跳、超过当日高 2142。[12 月 31 日参数表](https://chinaexchangecirculars.com/zh/parameters/czce/rm/)每手按 2131×10×7% 约 1492 元保证金，板幅 6%，开仓费 1.5。预留往返费用 10 元、两跳 20、占资 4，共 34。[最后交易日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)3 月 12 日，持有期不涉及交割。

以入价减出价乘 10 减 34，参考/条件端目标 +336/+376 元，时间到 2127 为 −34/+6，止损 −224/−184。保本价 2123.6/2127.6，盈亏比 1.50/2.04，二态保本率 40.0%/32.9%。只跌到 2108 则 +156/+196，优势很薄。以结算静态上移约一、两个 6% 到 2259、2394，条件端亏 1314、2664，后者超过原保证金，实际连续板会调整。现价赔率优于天然气，判断却更依赖尚未出现的厂外累库，不能只看目标。

**【G8】只在回撤时承担黄金隔周风险。** [CME 规格](https://www.cmegroup.com/markets/metals/files/1-ounce-gold-fact-card.pdf)每手一盎司，最小 0.25 美元，现金结算。[二月日历](https://www.cmegroup.com/markets/metals/precious/1-ounce-gold/calendar)最后交易 1 月 27 日，[交易所问答](https://www.cmegroup.com/articles/faqs/faq-1-oz-gold-futures.html)明确联动黄金熔断。按约 3600 美元名义额全额预留作压力测算，[保证金](https://www.cmegroup.com/markets/metals/precious/1-ounce-gold/margins)和中断阈值按交易日另核。大合约每手暴露放大百倍，也无法替代眼前的周末时段。

| 最小单位 | 参考与首笔 | 目标 / 失效 / 最晚退出 |
|---|---|---|
| 多 1OZG7 一手 | [1 月 1 日 02:30 初结](https://www.cmegroup.com/daily_bulletin/current/Section62_Metals_Futures_Products.pdf#page=1) 3596.75，【G8｜触发1月2日07:33起可交易时段首次卖一3564至3565且买卖差不超1美元；撤销先见卖一低于3564或达到3660、首触失配或未成或3日07:33到时】 | 可卖价 3660 / 3519.25 / 1 月 5 日 22:30 |

3565 近前两结算 3533.50 与 3596.75 中点，等回吐约半段，给高实际利率留余地。卖一 3565、买一 3564.25 即有价格交集，不要求事后运输数字倒证。目标为节前再走一次同样的 63.25，低点破坏反弹则离开。每手假设往返费用 2、执行偏差 2、全额资金四天按年 4.5% 约 1.78，向上合计 6 美元。价差上限 1 美元为控制双边摩擦，突发跳空仍会超支。

卖出减买入再减 6，参考/条件端目标 +57.25/+89 美元，时间到回 3596.75 为 −6/+25.75，前低 −83.50/−51.75。保本卖价 3602.75/3571，净盈亏比 0.69/1.72，二态保本率 59.3%/36.8%。若跳至假设 3450，损失 152.75/121。最可能错过避险第一跳，若 24 小时只重试 3606，提前做相对空仓仅多 3.25，条件端也只赚 35，低于计划亏损。等回撤可少担 31.75 美元，代价是一直走高会全程无仓。参考价需涨到 3686.25 才刚好赚够一次认错成本，超出一次同幅上涨。

按计划损失各归一为 1，参考价对应的净目标依次 1.08、1.50、0.69。条件价分别 2.01、2.04、1.72。气的两个支持当下都在，菜粕的厂外库存已经给出反证，黄金只有消息领先。各自时间退出回到节前价格时，条件端仅多赚约 0.38、0.03、0.50 倍风险。若都只走到卡中保守位置，首选仍为无仓。持有期和货币不同，不将人民币和美元利润相加。海运受阻也可能使 LNG 转向、饲料到港变慢，同时打击两笔空头。按互斥备选，不给叠加额度。

## 8. 商品期权专项

**菜粕看跌的代价看得见。** [RM703 期权逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_CZCE_RM/part-001.json)2 月 3 日到期，10 腿中 9 腿成交。31 日 15:00 的 K2125 购沽收 42.5、40，IV 15.68%、15.69%。2200 购 Δ +0.2835、IV 18.24%，2050 沽 Δ −0.2059、IV 14.81%，按离 0.25 不超过 0.05 的容差，购减沽 +3.43 个波动点。偏斜使沽翼相对便宜，仍须付时间价值。[SC2702 样本](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_INE_SC/part-001.json)1 月 13 日到期，10 腿全有成交，K560 购沽 IV 44.78%/45.40%，收 25.8/12.75，非同秒报价。620 购 Δ 0.1985 已在容差之外，不报标准偏斜。样本沽购成交 26447/4857=5.45，去掉 500 沽的 23697 只剩 0.57。没有全链仓位或卖方方向含义。

固定标的月份，从[12 月 3 日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-03.json)至[30 日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)各日同路径快照加[31 日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)，20 个收盘对数收益样本标准差乘 √252，菜粕 12.86%、原油 42.30%，平值附近两腿平均 IV 分别高约 2.83、2.79 点。按结算则约 12.60%、38.36%。短促的风险跳跃和到期错位限制比较，只有一个期限，不能推出期限结构或裸卖理由。

以下为零利率 Black-76 欧式近似，按日历天/365，冻结各列波动率，对美式合约只作提前退出敏感性。用历史卖一衡量买入成本，不声称今日仍有报价。表内是每单位理论权利金，另扣成本。

| 合约、估值日、剩余天 | 标的下/平/上 | 降波 | 原 IV | 升波 |
|---|---|---|---|---|
| RM703P2125，1 月 13 日，21 天 | 2090 / 2127 / 2146 | 12% 时 45.62 / 23.43 / 15.44 | 15.69% 时 52.17 / 30.93 / 22.65 | 20% 时 60.22 / 39.69 / 31.22 |
| SC2702C590，1 月 8 日，5 天 | 550 / 573.3 / 590 | 30% 时 0.17 / 2.38 / 8.26 | 44.92% 时 1.26 / 5.62 / 12.37 | 60% 时 3.33 / 9.28 / 16.53 |

菜粕沽卖一 42.5，假设每手另计 20 元，标的跌到 2090、IV 不变才净赚约 77 元，若留到期同价只值 35，反亏 95 元，保本 2080.5。原油购 14:59:35 卖一 12.5，另计 0.5 元/桶，涨到 590 而波动降至 30% 仍亏约 4740 元/手，持至到期要过 603 才赚。价格、天数和波动要同时对得上，故不代替期货。

**铜看跌价差没有做空月差的收益。** [1 月 25 日到期的四腿抽样](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_SHFE_CU/part-001.json)中，31 日 15:00 买一手二月 96000 沽、卖一手 92000 沽，同秒按卖一 1350 减买一 578，净付 772 元/吨，反平只得 1310−584=726。显示量只支持开一组，乘 5 即时摩擦 230 元。若另以每吨 50 元预算费用和滑移，持有到期且未提前指派，保本 95178，跌至 94000 赚 5890 元，92000 及以下赚 15890，96000 及以上亏 4110。另一条路径是三月涨至 97750，月差回到 1200，理论上空二多三毛赚 5850 元，二月原地不动则期权到期全损。涨停时无法假定买入三月，短美式沽被指派还可能转成长仓并追加保证金。

## 9. 下一合法交易窗口风险地图

[CME 周末时刻表](https://www.cmegroup.com/markets/trade-24-7)与[7 月 13 日交易公告](https://www.cmegroup.com/notices/electronic-trading/2026/07/20260713.html)适用于 1OZ。截点在芝加哥 1 日 17:33，距周六维护还有 8 小时 27 分钟。北京 2 日 16:00–18:00 维护，17:45 预开仍不能成交，18:00 重开。周末成交归 4 日。常规大合约不能套用。[CFTC 两条撤回记录](https://www.cftc.gov/IndustryOversight/IndustryFilings/TradingOrganizationProducts?Status=Withdrawn&Type=Future&col=ProductName&dir=ASC)显示拟议 10 桶 WTI 于 10 月 2 日撤回上市申请，不能把基准油价当作周末可下单的价格。

国内复市为 4 日 08:55 集合竞价、09:00 连续交易，当晚恢复夜盘。国内结算早于海外原油收市，后者亦早于美国总统最新说法。上海原油可能跳空消化两层消息。美气开市先于上海，若共同能源风险先传入价差，无法按节前差价入场。[上期所 31 日风险通知](https://www.shfe.com.cn/publicnotice/notice/202612/t20261231_834790.html)也提醒提高风控，铜若一腿封板就失去同时成交条件。

## 10. 未来24小时／7天事件

- 2 日至 3 日 07:33，核实航安通报、航运公司改线及实际过峡船次。若只有声明升级，维持避险短促的基准判断。若装船中断、保险撤保与船次骤减同时出现，油比金更直接，但不追不可成交的开盘缺口。
- 4 日日盘到 6 日，复核铜仓单、华东到货与同月现货，观察两月解除限幅后的价差。到货增加且可交割品也增，比单纯月差回落更支持紧张缓解。美气每日先核温度，南部冻产只是观察项，退出严格按【N8】的价差、州表和时间条件。
- 6–8 日查节后首批菜粕分区与周报，具体发布时间未知，缺任何一个就按【R8】期限处理。[EIA 日历](https://ir.eia.gov/ngs/schedule.html)对应 7 日 23:30，最新库存只到 1 日，若东部与中西部超额明显缩小，不能再把预报当作已实现的需求下降。上海原油期权 13 日、铜期权 25 日到期，复市时间价值已在流失。

**尚未开启的旧窗口。** 以下保留原信号供验证。本期排序已重做，旧案不与新仓叠加。未标时区均为北京时间，逐笔以首触及同秒足量为准，先触撤销线、首报不符、缺顺序、未成或原期限到即止。[休市安排](https://www.shfe.com.cn/publicnotice/notice/202612/t20261228_834672.html)下复市条件都未触发。

- [1 月 1 日 20:03](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/6e7b4062a1b6e96024b52f68e929cefa9a1acf0a/reports/2027/01/01/20270101T203941%2B0800_f53cc9ca3dd9c5e073deb83b105ac1aa/commodities.md)的 S7 等美东 4–7 日核心时段 SLV 首次卖一 37.52–37.60，若指数方取消增配、先成交低于 37.52 或到 39.49、7 日 15:55 即撤。[12 月 31 日收](https://stockanalysis.com/etf/slv/history/)38.03 美元，[彭博 10 月 29 日目标权重](https://assets.bbhub.io/professional/sites/27/BCOM-2027-Target-Weights.pdf)白银 3.943644%→4.555981%，缺实际被动净买额，降级。N7 看 4 日 07:00 至 6 日 03:20 二月美气买一 2.755–2.786，6–10 日三州少于两州偏暖、先成交低于 2.601 或高于 2.786 撤。现三州都暖，但改以跨期隔离共同冲击。C7 自 4 日 21:00 等新仓单高于 5965 且当日 SMM 均升水≤2400 后首次可卖二减三 2370–2490，4 日 09:00 起先见买差≤1140 或≥2980、新均升水高于 3000 或 6 日 14:50 撤。现为 5689 和 2625，均不满足，维持受限。
- [1 日 10:06](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/cdef04d82740fd33104cf86cce85b7ec77c941bb/reports/2027/01/01/20270101T104214%2B0800_aea2937fd04694943c2a3a5814daae1d/commodities.md)的 E2 看 4 日 09:00–09:05 SC2702 首报，开盘和卖一都在 566.9–570.1 且三月布油买一≥90.33，通航正常化则取消。D3 当天 09:00–10:00 看 SH703 买一 1449，先到 1410、1460、仓单≤52 或同厂提价撤。[烧碱原生仓单数](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)52→382，仍只观察。H2 等 4 日仓单≥5965，5 日 09:00–14:30 二三月铜开板且可卖差到 2980，4 日起先见 1680、3520 或一二月差高于 2490 撤。J2 看 4 日开板后同步买 TA702 卖 TA703 报差 86，封板、检修撤回或收盘即止。[收差 6334−6248](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-010.json)虽是 86，二月已触板，后两案仍受限。
- [1 日 08:37](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T091005%2B0800_7f77b7959a209d8fb5dbb9c39c47c0c4/commodities.md)的 O1 看 4 日 09:00–10:00，573.8<SC2702<590，590 购卖一≤9.75 且宽度≤1.40。先见期货≤559.1 或≥590、正式停火或正常通航撤。旧卖一 12.5 偏贵。失效未成才看 C1，已发布均升水≤2400，13:30–14:55 同秒 98000≤CU2702<99700，96000 沽卖一≤1186、买一>580、宽≤40。先见标的≤96380、连续两根五分钟收≥99700 或升水>2400 撤。旧升水超界。
- [1 日 08:03](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T084301%2B0800_fbb2db962a1ca2fd84390e4b4b1640a3/commodities.md)的 X1 仍限 4 日 08:55 核实严重通航风险，09:00–09:05 首报 SC2702 卖一 566.9–568、三月布油买一≥90、成本≤600 元。P1 在 09:00–10:00 看 P2705 卖一减 Y2705 买一首达 1305，先≤1227 撤。[31 日收差](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)9596−8216=1380，两案均不追。
- [1 日 07:30](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T080542%2B0800_dd8357d81181abc9aa0121640768c948/commodities.md)的 C4 仍限 4–6 日日盘，SMM 均升水首次低于 2250、二三月铜开板可卖差≥2370 且买差<2980，4 日 09:00 起含夜盘先见买差≤1200 或≥2980、升水>3000 或 6 日 14:50 撤。R2 限 4 日日盘 RM703 到 2135 核已发仓单，先见 2108、2146 或 14:50 止。[12 月 31 日 07:44](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2026/12/31/20261231T131012%2B0800_23541d35c7fbaedfb5fda7fe384c6804/commodities.md)的 N1 多二手 NI2702 空五手 SS2702，钢减 0.08 倍镍由[夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/night_session/latest.json)4844.2 到[收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)4658.2，4–5 日看放行批次、船期及镍铁到港价，5 日 14:55 截止。原料成本未证实，均不升级。

## 11. 最终行动四行

A. 继续空仓，接受错过【G8】的周末第一跳，因重试前高不能覆盖下行风险。

B. 【G8】只在回撤与价差同时达标时试一手，未成后按【N8】和【R8】各自首笔条件择一，不加仓。

C. 1 月 4 日观察进口铜是否转成可交割库存，用以区分到货增加和交割仍紧。

D. 回避追买二月铜或用二月看跌押注月差收窄，三月解除限幅就能改变价差。
