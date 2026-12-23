# 商品 Radar｜欧线下一次离港运价还要涨多少？

2026-12-23 08:32 北京时间 · 规则 v26 · [商品仓 7dfd08e，08:27 发布](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/radar_manifest.json) · 日盘 12 月 22 日，夜盘归属 23 日。下文价格及交易成本为研究试算。

## 1. 一句话结论

**继续空仓。** 欧线现货大涨后，空近月的基准余量不足一跳，1 月另有提价风险。【C1｜触发无，不挂单；撤销卖价试算上限2860低于所需2864.5，放弃做空】

## 2. 数据质量与覆盖数表

| 能回答的问题 | 真实覆盖与限制 |
|---|---|
| 日盘是板块联动还是个别合约异动 | [22日全表](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/radar_screen.json)、[收结与跨月](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/commodity_context.json)、[期货原件](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/latest.json)及[21日快照](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/snapshots/2026-12-21.json)。77 品种、806 个合约逐月相同，无新增退出，主力未切换。[字段质量](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/wind_daily/field_quality.json)尚无次日同约昨结可对照，使用 Wind 当批值，不作终局确认。 |
| 夜间走到哪里 | [夜盘逐约](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/night_session/latest.json)为 22 日晚至 23 日 02:30 各自最后有效五分钟记录，531 个合约有成交，275 个无夜间成交，主力 55/77 有值。时间不同的末笔不构成可成交价差。 |
| 哪些结构可定价 | [22日条款](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/contract_terms.json)与[逐约元数据](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/contract_meta.json)核月，主力参数不外推。[期权目录](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/options/latest.json)及[质量](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/options/quality_latest.json)覆盖 64 品种，目录 5,100，实际样本 450，IV 345，Delta、Gamma 各 439。成交量已知，有成交的 346 条中依次 345、346、346，仅 RM703C2000 缺 IV。不能据此认定全链可交易。 |
| 交割资源是否紧张 | [仓单表 warehouse_inventory](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/futures/part-019.json)按品种读 76 项，比较 21→22 日 Wind 原生单位。未核交易所相同口径，不能跨品种相加或当作全部社会库存。产业资料各依下列实测日，公开资料检索于 23 日 08:33—08:56，仅取截点前已有信息。 |

**样本外另看瓦楞原纸。** [上期所11月27日期货公告](https://www.shfe.com.cn/publicnotice/notice/202611/t20261127_834270.html)和[期权公告](https://www.shfe.com.cn/publicnotice/notice/202611/t20261127_834271.html)显示 CM 于 12 月 18 日挂牌，期权当晚开市。[广东纸协21日](https://www.gdpaper.cn/xhxw/info_23.aspx?itemid=6652)记首日 5、6 月收价 2,702、2,699 元/吨。[九期网23日07:25:39更新](https://www.9qihuo.com/hangqing?heyue=cm2705)页面 CM2705/06 报 2,683/2,686，差由 +3 变 −3，5 月量 1,699、仓 13,257。相对该页昨收 2,682 是 +1，表中 −15 对开盘 2,698。网页时间不等于成交时间，未取得同口径结算和期权面，不并入下表。

## 3. 商品仪表盘

按板块选 14 项。原油元/桶，白银元/千克，鸡蛋元/500千克，欧线为指数点且随原表归能化，其余元/吨，持仓变化为手。前收、收、结依次为 21 日收、22 日收、22 日结。日变动依次对前收、昨结，五日用结算对结算。夜末列为北京时间，涨跌分别比 22 日收与结。品种名可查当批明细，夜价可查原记录。

| 板块及主力 | 前收→收 / 结 | 日收% / 日结% | 五日结% | 主力 / 可比全月增仓 | 夜末及时间 | 夜比收% / 比结% |
|---|---:|---:|---:|---:|---:|---:|
| 能化 [原油](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-020.json) SC2702 | 576.7→582.8 / 580.8 | +1.06 / -0.65 | +6.80 | -1714 / -1289 | [598](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-020.json) 02:30 | +2.61 / +2.96 |
| 能化 [低硫燃料油](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-020.json) LU2702 | 4582→4585 / 4604 | +0.07 / -0.84 | +3.41 | -752 / -460 | [4714](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-011.json) 23:00 | +2.81 / +2.39 |
| 能化 [液化石油气](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-019.json) PG2702 | 5765→5821 / 5805 | +0.97 / -1.09 | +10.87 | -489 / -238 | [5976](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-015.json) 23:00 | +2.66 / +2.95 |
| 能化 [PTA](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-018.json) TA703 | 5940→5964 / 5964 | +0.40 / -0.23 | +5.19 | +6978 / -31012 | [6044](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-024.json) 23:00 | +1.34 / +1.34 |
| 能化 [对二甲苯](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-018.json) PX703 | 8218→8268 / 8274 | +0.61 / +0.15 | +5.72 | +1407 / -1195 | [8356](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-018.json) 23:00 | +1.06 / +0.99 |
| 能化 [乙二醇](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-019.json) EG2702 | 4954→5022 / 5000 | +1.37 / +0.85 | +6.41 | +28199 / +28267 | [5056](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-007.json) 23:00 | +0.68 / +1.12 |
| 能化 [集运指数（欧线）](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-020.json) EC2701 | 3806.5→3788 / 3754 | -0.49 / -1.08 | +3.00 | -245 / +81 | 无 | — |
| 能化 [纸浆](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-021.json) SP2703 | 4562→4578 / 4588 | +0.35 / +0.35 | +0.84 | -17755 / -25112 | [4534](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-023.json) 23:00 | -0.96 / -1.18 |
| 金属 [铜](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-020.json) CU2702 | 92220→91150 / 91750 | -1.16 / -0.01 | +5.04 | +4941 / -2531 | [91090](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-006.json) 01:00 | -0.07 / -0.72 |
| 金属 [白银](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-020.json) AG2702 | 10263→9874 / 10044 | -3.79 / -1.90 | +0.08 | +16890 / +33126 | [9859](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-001.json) 02:30 | -0.15 / -1.84 |
| 黑色 [螺纹钢](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-021.json) RB2705 | 2940→2948 / 2942 | +0.27 / -0.34 | +0.03 | +28562 / +17813 | [2964](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-018.json) 23:00 | +0.54 / +0.75 |
| 农业 [豆粕](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-019.json) M2705 | 2964→2961 / 2972 | -0.10 / +1.23 | +4.03 | +36928 / -2966 | [2950](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-012.json) 23:00 | -0.37 / -0.74 |
| 农业 [鸡蛋](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-019.json) JD2702 | 2843→2909 / 2897 | +2.32 / +2.26 | +2.62 | +17796 / +1584 | 无 | — |
| 材料 [碳酸锂](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/report/part-020.json) LC2705 | 89800→90720 / 90720 | +1.02 / +0.67 | +7.08 | +4568 / +1439 | 无 | — |

五日基数采用[15日修订快照](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/snapshots/2026-12-15.json)。广期所 48 笔原始零值在当日 17:01 批次已修订，与[16日同约昨结](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/snapshots/2026-12-16.json)逐一相等，其中 LC2705 为 84,720 元/吨。全场 786 个可续接合约相等，另外 20 个没有同约对照。

**领涨集中在能源化工。** 夜末比收上涨 35/55，换成比结仅 31/55，反号 12/55，均无零，另 22 项无夜值。能化 20/23 上涨，中位 +1.10%，其余合计 15/32。与前段日收收益反向的有 25/55，油价上行无法解释全部风险资产。只取已完成的两段，不把 23 日白天的变动提前计入。

77 项日收上涨 42，结算上涨 34，均不缺，零分别 5、7；反号 25/77，剔除任一为零后 25/70。主力增仓 39，全月增仓 30，均不缺，各 5 项为零，反号 17/77，双非零中 17/72。以下看豆粕就能看到主力增仓误导方向的具体原因。

## 4. 当前供需与合约定价的分歧

**欧线还要涨多少，12 月多头才能赚钱？** 12 月 22 日，[Wind 逐月行情第 250、251 项（从零计）](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/futures/part-004.json)中 EC2612 收 2,856、结 2,853.5，EC2701 收 3,788、结 3,754，均为指数点。两者[夜盘记录](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-007.json)均无交易，符合[交易所日盘时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)。近月虽比最新指数低 44.68 点，按收价买进仍需最后一期再涨 **9.30%** 才够毛保本。

[上期能源 7 月 25 日生效的交割细则第 216—220 条](https://www.shfe.com.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)规定按最后交易日及此前两次发布值算术平均，一手现金交割。依[2026 发布日历（2025 年 12 月 5 日）](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)和[航研所欧线四期实值](https://www.sse.net.cn/index/scfisTrace)，12 月 14 日为 2,497.00，21 日为 2,900.68，故 28 日末次指数 X 须达 3 × 2,856 − 5,397.68 = **3,170.32**。改用日结算价对应 3,162.82。每手 50 元/点，每加 50 元成本，末次门槛就向不利方向移动 3 点。按第 7 章 200 元预算，空方要 X 低于 3,158.32，多方要高于 3,182.32。这里反推的是结清条件，未剥离风险溢价。

**同一轮提价可能已经进了 21 日的指数。** [航研所 6 月 18 日编制规则 V5.0](https://www.sse.net.cn/cninfo/notice/index/202606/P020260618663282893229.pdf)按上海至欧洲五个基本港上周实际离港的预付普通干货采样，含相关海运附加费，分箱型去极值、削减两端各 10% 箱量，单家公司份额上限 50%。[2 月 5 日权重公告](https://www.sse.net.cn/cninfo/notice/index/202602/t20260205_1413378.jsp)中 20/40 尺分指数权重 25%/75%，各自定基后加权。[Drewry 12 月 17 日](https://www.drewry.co.uk/supply-chain-advisors/world-container-index-assessed-by-drewry?stream=business)上海至鹿特丹每 40 尺 4,869 美元，[方法说明](https://www.drewry.co.uk/logistics-executive-briefing/world-container-index-methodology)取已议定的即期运费，含拟出运货物，报价有效期 7 天至 1 个月。一个港的大箱无法直接换算五港指数。

| 上海至鹿特丹，美元/40 尺 | 周涨幅 | 4 天后发布的欧线 SCFIS | 11 天后发布的欧线涨幅 |
|---|---:|---:|---:|
| 11 月 26 日至 12 月 3 日，3,485 → 3,994 | 14.61% | 12 月 7 日 2,268.80，+3.56% | 12 月 14 日 +10.06% |
| 12 月 3—10 日，3,994 → 4,244 | 6.26% | 12 月 14 日 2,497.00，+10.06% | 12 月 21 日 +16.17% |
| 12 月 10—17 日，4,244 → 4,869 | 14.73% | 12 月 21 日 2,900.68，+16.17% | 12 月 28 日未知 |

早三期运费用[OVRSEA 12 月 22 日转列的 Drewry 周表](https://www.ovrsea.com/insights/en/asia-europe-freight-market)，首行指数前值为 11 月 30 日的 2,190.87。把 28 日指数周涨幅除以 14.7267% 记作 b，衡量下一期还需要多大的涨幅。空方扣费后要 **b < 60.31%**，多方要 **b > 65.93%**。若假设上一期两种箱型定基指数相等且小箱价持平，多方还需大箱兑现这轮涨幅的 87.91%。此前两个 11 天配对值为 68.87% 和 258.28%，连一比一都能超过，反映不同批次和港口叠加，不能当稳定传导率。

**最支持做空的是基本港新增报价已经放慢。** [航运界19日转刊](https://finance.sina.com.cn/money/future/wemedia/2026-12-19/doc-inkerrwx8929809.shtml)和[GATH 18日表](https://gathlogistics.com/index.html)同源转列上海至欧洲基本港 SCFI，11→18 日小箱 2,969→3,049、大箱 4,707→4,859 美元。[航研所公开表](https://www.sse.net.cn/index/singleIndex?indexType=scfi)本次未显示分航线值。仍假设上一期两箱定基相等，按 25%/75% 机械加权涨幅约 3.10%，若完整映射到 28 日，X 约 2,990.47、b 约 21%，2,856 空一手不早退净赚约 2,797 元。但 18 日订舱涨幅与 21 日结算上涨 16.17% 已明显错位，不能把这个估计当下一次涨幅上界。

能把判断翻过来的是延迟一周的货占多大影响。[11月27日](https://finance.sina.com.cn/roll/2026-11-28/doc-inkafyfq5072703.shtml)、[12月4日](https://finance.sina.com.cn/roll/2026-12-05/doc-inkazwav4784797.shtml)与[11日周报转列](https://finance.sina.com.cn/roll/2026-12-12/doc-inkcvtyv5949457.shtml)的欧线小箱/大箱分别为 2,435/3,745、2,623/4,063、2,969/4,707 美元。以同样方法算出两次周涨 8.30%、15.19%，10 天后公布的离港指数各涨 10.06%、16.17%，约为前者的 1.21、1.06 倍。按单一时滞，这次 3.10% 须放大约 2.87 倍才吃掉空方利润。换一个约束，设上一轮与本轮的涨幅混合，离港涨幅为 3.09555% + t × 12.08997 个百分点，空方保本只需 t 约 47.86%，多方约 54.71%。t 是两种滞后情景的权重，不是实测箱量。没有按订舱周拆分的实际离港记录，两组历史样本无法排除有一半影响来自前一轮。

最有利于做空的情形是 21 日已集中反映提价，且 Drewry 当时所报亚洲至欧洲及地中海方向次周停航安排由 3 班降到 1 班，舱位回补。反证是同一调查已见春节前抢运，前期订舱还可能延至本周离港。[Freightos 12 月 15 日](https://www.freightos.com/freight-resources/transpac-and-asia-europe-ocean-rates-continue-to-diverge-december-15-2026-update/)也录得亚洲至北欧周涨 9%，更偏向拥堵与减班，无法证明新增货量。要区分两者需 21—27 日五港实际离港及两种箱型结算明细，外部检索未获得可靠数据。

**1 月新价赶不上 12 月定盘。** [达飞 12 月 15 日运价函](https://www.cma-cgm.com/news/5737/fak-rates-from-asia-to-north-europe?cat=prices-surcharges)亚洲至北欧 20/40 尺 4,050/7,000 美元自 1 月 1 日装船起适用，尚有附加费。[马士基 11 月 16 日航线安排](https://www.maersk.com/news/articles/2026/11/16/structural-changes-ae1-ae2-ae3-gemini-trans-suez)所列 AE3、AE1 上海改经苏伊士分别计划 12 月 20 日和 1 月 14 日启动，周转改善或被集中抵港堵塞抵消，未核实际兑现。按[航研所 12 月 8 日公布的 2027 日历](https://www.sse.net.cn/cninfo/notice/index/202612/t20261208_1481069.jsp)及[两月最后交易日](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/contract_meta/part-005.json)，EC2701 对应 1 月 11、18、25 日。若首期仅到 3,170.32，后两期均值须达 **4,096.84** 才匹配收价。近远月收差 −932 点没有必然归零的机制。

## 5. 产业链图

### 原油 → 液化气与燃料油

**原油近端风险溢价扩张，液化气还看不到同等强度的实物挤压。** [路透22日纽约结算报道](https://www.reuters.com/business/energy/oil-holds-steady-middle-east-risks-offset-rising-supply-2026-12-22/)引述涉事方关于油轮遇袭的消息，布油涨约 3.6% 至 93.90，2 月美油涨约 3.3% 至 84.34 美元/桶。[SC2702/03](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-020.json)从 582.8/577 到 02:30 的 598/591.2 元/桶，近月溢价从 5.8 到 6.8。[PG2702/03](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-015.json)从 5,821/5,581 到 23:00 的 5,976/5,715 元/吨，月差 240→261，仍低于 21 日的 277。不能把两市场不同步的涨幅当裂解利润。

[瑞达期货22日转刊](https://finance.sina.cn/futuremarket/qsyw/2026-12-22/detail-inkeytry0950789.d.html?cid=76576&node_id=76576&vt=4)样本 10—17 日供应 49.19 万吨，增 1.11，11—17 日产销率 102%，17 日库容率 23.19%，降 1.1 个百分点。供给增而去库支持近端，若炼厂增供延续、下游无法转嫁原料，化工利润受压可削弱补货。下一周若继续去库且月差超过 277，才把判断从外盘带动转向国内紧缺。LU2702 的 23:00 末值 4,714 与 [FU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-008.json) 的 23:00 末值 3,785 相差 929 元/吨。同一五分钟栏未必同笔可成交，船燃需求转向还取决于脱硫设备和补给港，放弃交易高低硫差。

### PX → PTA → 聚酯，乙二醇提供需求对照

**夜盘只多给了 PTA 加工环节约 22 元/吨，计划复产足以改变短缺叙事。** 按[郑商所历史研究系数](https://www.czce.com.cn/cn/rootfiles/2021/12/30/1640081938754265-1640081938763919.pdf#page=8)每吨耗 PX 0.655 吨，3 月 TA703 减 0.655 倍 PX703 是原料差，没扣能源、辅料、运费和资金。从 21 日的 5,940 与 8,218，到 22 日的 5,964 与 8,268，再到 23:00 的 [6,044](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-024.json) 与 [8,356](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-018.json)，差为 557.21→548.46→570.82 元/吨。若 PX 不动，差回到日收意味着 TA 约 6,021.64。按两者每手 5 吨、每跳 2 元试算，空 3 手 TA 对多 2 手 PX，理论压回毛赚约 335 元。实际最近可报 6,022，毛赚 330 元，往返每次每手一跳共 100 元，再有 230 元费用或不利变动即归零。若严格要求原料差不高于日收，需 6,020 或更低，在 6,020 净余 260 元，尚未扣其他费用。多出 0.175 吨 PX 敞口，且采购方可能锁过成本，不能外推企业净利。

[锦桥纺织22日](https://www.sinotex.cn/news/subject/paochu2026/newsDetails.asp?id=270892)列周产量 135.03 万吨，减 6.08，17 日聚酯开工约 76%、织机约 46%，逸盛宁波 220 万吨/年装置计划 24 日重启。满产七天约 4.22 万吨，补回周减量近七成，实际爬坡未知。若延迟且负荷回升，压缩加工差的推断反而最危险。[21日新浪转引的华东数据](https://finance.sina.com.cn/money/future/fmnews/2026-12-21/doc-inkewqsu8673041.shtml)显示 11 月进口 28 万吨、同比降 51.9%，港存虽仅 13.4 万吨，却较上周四增 2.6、周增 2.1 万吨。[EG2702/03](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-007.json)从 5,022/4,914 到 5,056/4,960，差由前一日 109 降至 108 再到 96，1—2 月亦从 90 降到 81。仓单 2,957 不变。进口少、港存反升和前端溢价缩小可以同时成立，需求不足或集中卸货都说得通，等下一次同口径港存与负荷分辨。

### 冶炼 → 可交割铜 → 电缆

**铜的短缺集中在最近交割月。** 22 日[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/futures/part-019.json)从 11,375 减 1,701 至 9,674，[沪铜逐约](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/futures/part-002.json) CU2701/02 从前一日差 2,020 扩到 93,700 − 91,150 = 2,550，[01:00 两腿](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-006.json)为 93,790 − 91,090 = 2,700 元/吨。[上海金属网22日午间转引](https://qhweb.eastmoney.com/news/202612223961171541.html)上海 1 号铜对 2701 升水 3,200—3,500，月差已相当于升水中点的 81%。午间和夜间不同步，这只是紧张程度的比较，不能锁利。若现货升水退至 2,700 而月差不动，这个参照优势消失。可交割货少能提高即时变现价值，也会诱发入库和下游推迟采购，未见电缆订单印证，暂不追近月。

### 大豆 → 压榨 → 豆粕

**豆粕增仓主要发生在远月，支持不了新增需求判断。** [东亚期货12月19日周报](https://www.eafutures.com/storage/file/20261221/b9497c74293f2c4ab5c7aa3674392e15.pdf#page=21)当期豆粕库存 100.7 万吨，周减 1.4 万吨、同比仍高 0.7%，111 家样本压榨 180.3 万吨，增 18.9，四周均值 171.5。原表周序标注有差异，只采用所列本期值。去库利近端，更快压榨却将增加出粕，油厂能否受益还取决于豆油收入和进口豆成本。[逐月量仓](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/futures/part-007.json)中 M2701 减仓 65,595 手，M2705 增 36,928 手而可比月份合计减 2,966 手。5 月收价 2,964→2,961，[夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/night/part-012.json)再降至 2,950 元/吨。移仓能解释部分增减，不能按手数直接配对成同一批交易。只有压榨持续高于四周均值而库存仍加速下降，才重审饲料端拉动。

## 6. 统一机会榜

**继续空仓。** 比较的是现在的收价代理，试算价格另列。以下五项依次为逻辑、赔率、催化、定价和交易拥挤程度，上限为 25、25、20、15、15。

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| C1 | EC2612 空1 | EC2612=2856点×50@2026-12-22 15:00日收 | 至12月28日交割 | 未评分（余量不足一跳，缺乏支撑保本胜率的样本） | 商品1层/低 | 放弃 | 【C1｜触发无，不挂单；撤销卖价试算上限2860低于所需2864.5，放弃做空】 |

只计实体供需一层，预告停航减少与基本港涨价放缓共同支持空方。交割日确定性高，方向取决于出运批次。盈亏比低于一，定盘滞后，薄弱的近月成交进一步压低排序。原油链没有分辨供应冲击持续时间，铜已给高溢价，白银等波时平盘损耗大，均不列为新仓。

[21 日同约记录](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/snapshots/2026-12-21.json)与[22 日量仓](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/futures/part-004.json)显示，近月收涨 23 点、持仓减 144 手至 751 手，成交仅 215 手。1 月持仓减 245 手，七个可比月份合计增 81 手，曲线收差反而收窄 41.5 点。量仓、曲线均未确认做空。议定运价与停航同受舱位影响，不重复计层。现金交割无仓单验证，本批没有 EC 期权。跨月徒增 1 月提价风险，单卖 1 月的取舍见下。

## 7. 研究与交易卡

### 【C1】　放弃卖出 EC2612，反推什么价才值得重看

只检验“早前涨价已兑现大半”这项假设。[上期能源 1 月 16 日标准合约](https://www.shfe.com.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html)自 2 月 10 日调整合约月份，5 月 11 日起每跳 0.5 点、25 元。非主力 EC2612 的 Wind 乘数为空，由标准合约独立确认。以下均为一手人民币损益，不展期。

| 事项 | 研究假设及结论 |
|---|---|
| 时钟 | 依[交易所 2026 休市表](https://www.shfe.com.cn/services/calenderandholidays/holiday/)，12 月 23 日 08:55 起申报，08:59 起撮合，09:00 起连续交易。为避免使用已过去的收盘价，另测 23 日日盘若能再卖在 22 日高点 2,860 的结果。条件未成立，未来价格尚不可知。 |
| 价格与撤销 | 以 22 日收至高点 2,856—2,860 为试算带。若按逐笔成交价先到 2,802 止盈、先到 2,910 止损，两者对应下表低、高情景交割价附近。往返成本 425 元，要目标净利至少等于计划净损，卖价须 ≥2,864.5，与试算带无交集。即使报价升到 2,864.5，仍须证据支持 b 低于其交割保本上限 66.28%，不能因上涨自动追空。 |
| 退出 | 先碰任一边就按其后可得报价平仓，若证据转为支持 X 超过当时卖价对应的空方保本线，提前退出。未平仓则 28 日 15:00 后现金交割。当天 00:00—13:00 采集，15:05 正常发布，若到 15:30 仍缺，能源中心可确定，15:30 后交割结算价不再调整。最后读数仅供检验及重估 1 月。 |

**交易成本决定基准情景的正负。** [宽源量化 22 日 23:01 费用表](https://www.quantcont.com/shouxufei/heyue/ec)列开仓、平昨、平今成交额万分之 6、6、12，只作费用参考。其近、远成交量 202/12,029 与 Wind 的 215/17,401 不符，量仓全用后者。现金交割按[上期所 2024 年 4 月 26 日首交说明](https://www.shfe.com.cn/publicnotice/medium/202404/t20240429_801666.html)万分之 0.2 估，[上能发〔2025〕55 号转刊](https://finance.eastmoney.com/a/202512223598375063.html)明确 2026 年免收范围排除 EC。以 2,860 计，开约 86 元，交割约 3 元，一侧滑点预留 2 跳 50 元，按 40% 占用、年化 5% 计 5 天约 39 元，加经纪费缓冲取 **200 元**。提前退出按较高的平今费率情景、两侧共 4 跳及资金等共 **425 元**。均为预算，非实际费率承诺。

| 未提前平仓的 28 日情景 | X / 交割均价（点） | 2,856 空一手净额 | 假设 2,860 空一手净额 |
|---|---:|---:|---:|
| b = 25%，近似首组 4 天比值 | 3,007.47 / 2,801.72 | +2,514 | +2,714 |
| b = 60%，取空方刚能保本附近 | 3,156.98 / 2,851.55 | +22 | +222 |
| b = 100%，整轮涨幅再现 | 3,327.85 / 2,908.51 | −2,826 | −2,626 |

按未舍入值以（卖价 − 交割均价）× 50 − 200 计算，情景无概率权重。基准下现价毛利仅 222 元，多一跳损耗即亏。将 b 改为 65%，即使卖在 2,860 也亏 134 元。若提前触价退出，2,856 与 2,860 两种起点依次净赚/净亏 2,275/3,125、2,475/2,925 元，盈亏比 0.73、0.85，两状态保本胜率 57.87%、54.17%。这些门槛没有实测胜率支持，也不含走到交割的路径。

两项单独比较的计划净损共同预算取 3,350 元，不可同时做。以 2,802 和 2,910 为两端，空方要同时满足 2,864.5 ≤ P < 2,910 和 b < (3P − 5,409.68 − 2,900.68) / (2,900.68 × 0.147267)。前者与试算区间无交集，后者的实值在 28 日收市后才可知，只能做敏感性分析。

**最强替代是一手空 EC2701。** 同看至 28 日收盘前，按 3,788 参考，取 22 日低、高 3,680/3,845 作目标与止损。按同口径开平费、四跳及资金成本共 500 元，顺利触价分别净赚 4,900、净亏 3,350 元，盈亏比 1.46，保本胜率 40.61%。到时平盘退出亏 500 元，须低于 3,778 才有净利。即便 12 月涨不动，1 月涨价仍可能支撑远月，且 28 日收盘前看不到末次定盘，故放弃这项名义赔率更好的替代。空仓同期交易损益为零。

**资金与极端路径。** [能源中心 9 月 21 日公告](https://www.shfe.com.cn/publicnotice/notice/202609/t20260921_833507.html)曾明确 EC2612 限幅 20%、保证金 22%。[7 月 6 日生效的风控细则第 85—87 条](https://www.shfe.com.cn/regulation/ineregulation/businessmethods/riskcontrol/202607/t20260721_832649.html)及[徽商期货 12 月 22 日提示](https://www.hsqh.net/col155/24745)对应 23 日结算起客户一般单向限仓从 360 降至 120 手，最低保证金升至 30%，按 2,853.5 约 42,803 元，[渤海期货 11 月 26 日表](https://www.bhfcc.com/customer-center-ques-details.html?id=16985)公司按 40% 约 57,070 元。1 月按前述宽源表 17% 和结算 3,754 估约 31,909 元。两月动态参数须再核。近月按 20%、1 月按宽源上下限反推的 15%，从 22 日结算价按第 16 条首日单边、结算贴板、次日限幅各加 3 个百分点（23%、18%，忽略取整）复合上涨，分别从两月参考收价做空，一次/两次净损约 2.88/6.82 万、2.70/6.58 万元。近月若按 2,860 卖出，一次/两次冲击对应净损约 2.86 万/6.80 万元。近月一次冲击还会令 30% 保证金需求另增约 8,561 元，相比前一日按 22% 估计多约 19,975 元。1 月若保证金提至 20% 则相较 17% 加约 11,262 元。封板、跳空或航线突变时可能无法平仓，实际扩板、追加保证金和最终现金差额均可能超出预算。

欧线原件按北京时间 12 月 23 日 08:40—08:45 检索，08:51 复核扩板条款，08:53—08:55 补核基本港运价，仅采用 08:32 前已有的观测、规则和公告。

## 8. 商品期权专项

**沪银不买跨式，也不裸卖。** [12月22日白银期权逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/options/latest_shards/2026-12-22/SHFE/AG.json.gz)以 AG2702 为标的，2027 年 1 月 25 日到期，30 条中有成交 27 条。按[上期所白银期权手册](https://www.shfe.com.cn/content/2022_rb_ag_options/manual-AG.pdf#page=7)每手 15 千克、美式。22 日标的收 9,874、结 10,044 元/千克，夜末 9,859，[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/futures/part-019.json)从 1,234,086 增至 1,254,548。近端可用货增加，若地缘风险回落、美元走强，价格与波动可同向下跌。

| 22 日口径 | 认购 | 认沽 | 读法 |
|---|---|---|---|
| 平值附近 9,900 | 收 568，IV 47.86% | 收 581，IV 46.79% | 均值 47.33%，[AG2702结算序列](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/chat/market_state/part-012.json) 20 段简单收益样本年化 48.84% |
| 约 25Δ，容差 0.05 | 11,200，Δ 0.2258，IV 49.35% | 9,200，Δ −0.2902，IV 48.72% | 购减沽 +0.63 个百分点，两翼均值减平值 +1.71 个百分点 |

仅此到期，不推全链持仓或跨月期限。按[12月8日](https://github.com/farfromexact/China-Commodities-Engine/blob/7dfd08e176ce89ea6a8ce3a6f2711cd9a7a05b1b/data/snapshots/2026-12-08.json)至 22 日同合约近十段对数收益、样本标准差乘 √252，收对收 39.47%，结对结 32.43%。短窗不含更早的大波动。比长窗便宜 1.51 个百分点的印象并不稳健。

**七个日历日后提前平仓。** 以收价作研究基准，非截点可成交价，假设买一组 AG2702C9900 与 AG2702P9900，合计 1,149 元/千克，付 17,235 元。以 1.5% 年利率、期货风险中性漂移为零、美式二叉树 800 步从 34 天重估到 27 天。逐腿从权利金反解 48.35%/47.27%，与上表供应商指标分开。每组往返摩擦预留 60、资金等 20 元。比较多一手期货，合计成本假设 75 元。表内人民币净额，期权两翼 IV 平移，未计中途对冲。

| 标的相对日收 | IV 降 5 个百分点 | IV 持平 | IV 升 5 个百分点 | 多期货 |
|---|---:|---:|---:|---:|
| −8% | −663 | +542 | +1,805 | −11,924 |
| 不动 | −3,553 | −1,949 | −345 | −75 |
| +8% | −194 | +1,194 | +2,637 | +11,774 |

等波提前退出保本约 9,169/10,479，平盘需增波约 6.08 个百分点。若未来停在夜末价，等波仍亏约 1,954 元。到期费用前保本 8,751/11,049，若持有至到期须另计资金和行权费用，放弃行权的最大权利金损失为 17,235 元。卖方在单边跳空时裸露上行损失，买方即使看对上涨 8% 也可能被降波吃掉。多期货一旦看错直接承担线性损失和追加保证金。

历史两腿报价分别为 14:59:03 和 14:59:52 的 552.5/585 与 563.5/588 元/千克。两卖价相加较双收多 360 元/组。买卖差合计 855 元，若在上述预算外再承受这么多摩擦，首行等波净额转为 −313 元。报价不同步，仅作压力测试。节前能源冲击能增加振幅，但无法证明银价在七天内足以支付时间和成交成本。

## 9. 下一合法交易窗口风险地图

**12 月 23 日周三 09:00，先分清哪些已经交易过。** 按[上期所及能源中心交易时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)、[郑商所PTA规则](https://www.czce.com.cn/cn/content_file/flfg/zcjywgz/pzxz/2026/11/5765154f83244db28d26d2f541fa638b.pdf#page=1)，EC 当日尚未交易，开盘面对隔夜全部变化。沪铜、沪银、原油及 PTA 则在各自夜盘已反映一部分冲击。不能把境外结算涨幅完整叠加到夜末。美国石油协会约 05:30 发布的库存信息才提供时间上更晚的参照。若航线和能源风险同时恶化，空运价与空原油都可能受损，不用两笔一起押风险回落。按[芝商所节日表](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/christmas-holiday-settlement-times-2026.pdf#page=1)，25 日北京时间白银 01:25、能源 02:30 提前结算，美东 25 日不发结算，境内正常开市不保证对冲腿同步可用。

## 10. 未来 24 小时与 7 天事件

| 北京时间 | 能改变什么 |
|---|---|
| 23 日 23:30，[EIA常规周报日程](https://www.eia.gov/petroleum/supply/weekly/schedule.php) | [API发布惯例](https://www.api.org/energy-insights/statistics/wsb)及[Investing日历](https://www.investing.com/economic-calendar/united-states-api-weekly-crude-stock-656)显示约今早 05:30 报原油累库 248.4 万桶，前述路透调查为去库约 80 万桶。调查与民间估值相反，若官方也累库且成品油同步增加，削弱单纯短缺解释，若降逾 80 万桶则强于该调查。 |
| 24 日 04:00，[美国农业统计局12月日历](https://www.nass.usda.gov/Publications/Calendar/reports_by_date.php?month=12&view=c&year=2026) | 冷库和生猪报告看存栏、后续供应。若冻肉堆积同时仔猪供给高，压制中期猪价，但饲料消费可先增。没有可靠预期差，不将美国数据直接当作中国豆粕订单。 |
| 24 日装置计划、24—25 日库存与运价更新窗口 | 查宁波装置是否真出料、华东港存是否续增、铜仓单是否回流。下一次欧线运价若仍明显提价，空近月的错价假设变弱。假期或延发按实际公布，不预填。 |
| 28 日 15:00 后至 30 日 | 按第 7 章验算定盘，若达到 3,158.32，空头已无净利，超过 3,182.32 多头才有净利。重估 1 月须另看新增涨价与停航，不能把 12 月交割收益追记到新仓。 |

## 11. 最终行动四行

A. 继续空仓，欧线近月的基准收益经不起多一跳损耗。

B. 本期没有待触发订单，【C1】已放弃，详见第 7 章。

C. 继续观察 24 日装置复产和 28 日欧线定盘，以实际离港运费检验提价兑现。

D. 回避追涨近月铜、裸卖白银波动和以月差必然归零为前提的新仓。
