# 商品 Radar｜欧线运价还要涨多少，才能支撑十二月合约

北京时间 **2026-12-16 08:21** 截点。商品仓 China-Commodities-Engine 固定提交 [71484098473cdc20cde9d74f8ea62bd978bad1de](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/radar_screen.json)，公开资料按截点前已发布内容使用。

## 1. 一句话结论

**继续空仓。** 欧线提价若充分兑现，EC2612 空头会亏。12 月 21 日定盘不超 2800、22 日仍报 2852.5 以上且成本合格，才复查做空，任一落空即撤销。

## 2. 数据质量与覆盖数表

可拆解日夜价格、期限结构与移仓，仓单和期权只能局部使用。下文日期未注明年份均为 2026 年，时钟均为北京时间。

|范围|实际覆盖及时点|可支持的判断|
|---|---|---|
|[全品种](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/radar_screen.json)与[逐月对照](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/commodity_context.json)|12 月 15 日日盘 77 个品种、806 合约。与[14 日原档](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/snapshots/2026-12-14.json)同月配对 774 个，新增和退出各 32 个|能源化工含航运 26、农牧油脂 14、软商品等 10、黑色建材 10、有色贵金属 14、新能源材料 3。可比持仓仅相加 774 对，未配对不补零|
|[结算核对](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/field_quality/part-001.json)与[补录时点](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-021.json)|15 日 15:24 生成，17:01 更新。广期所 48 条原始零结算在本版均有正值，如 [LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-011.json) 为 84720|前日 774 对昨结相符，15 日 806 条尚待下一交易日验证。可用本版横截面，不能把补录价当作盘中已知|
|[夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-001.json)与[汇总](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/report/part-030.json)|15 日晚至 16 日凌晨归 16 日，513 合约有成交，293 无夜盘成交记录。最晚 02:30，08:19 生成，08:20 汇总|取有交易的最后一根已完成五分钟线末值，无夜盘持仓可供归因。无夜盘制度与有时段无成交分开|
|[商品期权](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/options_quality/part-001.json)|15 日 15:25，申报覆盖 64 品种各一组，456 个合约，366 个成交，90 个零成交，成交量未知 0|IV、Delta、Gamma 分别有效 365、385、385 个，成交子样本分别 365、366、366 个。[PS2704-C-29500](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/options_GFEX_PS/part-001.json) 成交一手但缺 IV，[52 个合约缺当日结算](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/field_quality/part-001.json)|
|产业与海外|16 日约 08:24—08:34 检索，航运最近实际定盘 14 日，国内工业为 11 月，美国库存截至 4 日，国际油价为 15 日欧美结算|下文分列公告生效日、数据期和发布日。外部检索未获得可靠数据来逐船还原未来两周实际装载量和结算运价|

## 3. 商品仪表盘

**按结算看有 52 个品种下跌，按收盘看只剩 35 个。** [主力原始对照](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/commodity_context.json)中，同一合约收盘比前收为 36 涨、35 跌、6 平，结算比昨结为 19 涨、52 跌、6 平。两者 77 对中严格反号 28，同号 42，至少一项为零 7，缺失 0。主力持仓变化与可比各月合计 77 对中反号 22，同号 49，含零 6，缺失 0。

15 日收与结用人民币元/吨，原油用元/桶、白银用元/千克、欧线用指数点，日变依次为收对收、结对结，五日为同合约结算变动，均用百分数。持仓为较前日增减手数。品种链接对应当日行情，夜末链接对应 16 日会话，最右两项为夜末对 15 日收、结的百分比。五日据[黑色与农化](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/report/part-018.json)、[新能源、航运与金属](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/report/part-019.json)、[钢材与锌](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/report/part-020.json)、[纯碱](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/report/part-017.json)及[苹果](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/report/part-016.json)。

|板块及主力|收 / 结|日变两口径|五日|主力 / 各月持仓增减|夜末与时刻|对收 / 对结|
|---|---:|---:|---:|---:|---:|---:|
|[航运·欧线 EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-004.json)|3672.5 / 3644.5|+1.76 / +1.19|+12.10|+325 / +1354|[无夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-007.json)|—|
|[能源·原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-005.json)|545.5 / 543.8|−0.16 / −0.17|−5.82|+1675 / −52|[527.6 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-020.json)|−3.28 / −2.98|
|[燃料油 FU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-002.json)|3491 / 3492|−1.75 / −2.16|−6.00|+4361 / +6715|[3398 23:00](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-008.json)|−2.66 / −2.69|
|[化工·聚丙烯 PP2701](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-007.json)|9229 / 9023|+2.41 / −0.19|−2.58|+10281 / +57844|[9140 23:00](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-016.json)|−0.96 / +1.30|
|[纯碱 SA705](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-010.json)|984 / 984|−0.51 / −0.51|−2.28|+116348 / −31756|[990 23:00](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-020.json)|+0.61 / +0.61|
|[黑色·焦煤 JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-006.json)|1357.5 / 1341.5|+3.23 / +1.48|+0.37|+39799 / +11917|[1358.5 23:00](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-010.json)|+0.07 / +1.27|
|[铁矿石 I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-006.json)|622.5 / 622|+0.57 / −0.56|−3.04|+3620 / +6480|[630 23:00](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-009.json)|+1.20 / +1.29|
|[螺纹 RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-003.json)|2949 / 2941|+0.37 / −0.31|−2.74|+35048 / +22856|[2961 23:00](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-018.json)|+0.41 / +0.68|
|[金属·铜 CU2701](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-002.json)|90000 / 89690|−1.12 / −2.13|−4.65|−5917 / +4394|[90540 01:00](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-006.json)|+0.60 / +0.95|
|[锌 ZN2702](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-004.json)|23005 / 22845|+0.41 / −1.72|−3.30|−337 / −4355|[22895 01:00](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-026.json)|−0.48 / +0.22|
|[白银 AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-001.json)|10124 / 10036|−1.01 / −2.47|−6.94|−6133 / +3036|[10284 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-001.json)|+1.58 / +2.47|
|[新能源·碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-011.json)|85160 / 84720|+0.12 / −0.09|+1.56|+3605 / −7231|—|—|
|[多晶硅 PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-011.json)|32300 / 32170|−0.09 / −0.09|+5.46|+1396 / −4099|—|—|
|[农产品·豆粕 M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-007.json)|2844 / 2857|−1.15 / −1.31|−1.38|+84562 / −6355|[2836 23:00](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-012.json)|−0.28 / −0.74|
|[苹果 AP705](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-008.json)|4759 / 4840|−3.84 / −1.55|−0.60|+21842 / +19016|—|—|

有夜末的 55 个主力，两种基准反号 12，同号 40，含零 3，另 22 个无值。14 日收→15 日收→16 日夜末，SC 为 546.4→545.5→527.6，跌幅主要在夜间。PP 为 9012→9229→9140，夜间回吐 89，仍保留 128 元/吨涨幅。16 日日盘尚未发生。焦煤强过成材，航运五日最强，油品弱势经得起换基准，银的隔夜反弹也已收复前一日跌幅。

[月度持仓变化](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/commodity_context.json)还揭示，SA701 减 154736、M2701 减 102546，均大于各自主力增量。两次主力切换中，原 FU2701 从 3673 收到 3584、减 3187 手，FU2703 增仓仍伴所有可比月份合计增仓。原 ZN2701 从 23080 收到 23125、减 5894 手，新主力也减仓。只比较主力会把移仓、退出与市场扩张混在一起。

## 4. 当前供需与合约定价的分歧

**欧线十二月看似比一月便宜 819 点，仍要求接下来两周结算运价平均比最新一期高 21.42%。** [12 月 15 日逐合约数组下标 250、251](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-004.json)显示，EC2612 收 2853.5、结 2852，成交 271 手，持仓 1062 手。EC2701 收 3672.5、结 3644.5，成交 16169 手，持仓 27832 手。近月从前收 2876、前结 2881 分别下跌 0.78%、1.01%，减仓 72 手。七个月份合计增仓 1354 手中 1104 手来自 EC2703。交易活跃度和新风险集中在哪个月，是两个问题。

[上期能源 7 月 25 日版交割细则第 216—219 条](https://www.shfe.com.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)、[合约到期日](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/contract_meta/part-005.json)及[上海航交所 2025 年 12 月 5 日发布日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)共同确定，EC2612 于 12 月 28 日现金交割，正常取 14、21、28 日三次 SCFIS 欧线均值。第一笔已定在 [2497 点](https://www.sse.net.cn/index/singleIndex?indexType=scfis)。设后两次为 X、Y，用收盘做无成本反推，**X+Y=3×2853.5−2497=6063.5**，即平均 3031.75。用结算则需 3029.5。这个差额是合约保本要求，不能读作市场一致预测。

**最强反证是提价足以兑现，但单家船东无法封顶。** MSC 远东至北欧普通货柜的 20/40 尺报价从[11 月 11 日公告，12 月 1—14 日](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-nwc-mediterranean-and-black-sea)的 3220/4600 美元升至[11 月 25 日公告，12 月 15—31 日](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-north-europe-mediterranean-and-black-sea)的 3920/5600，两种箱型均涨 21.74%。各类附加费、基本港与实际订舱折扣不同，只映射变化率。两期平均要传入这次涨幅的 98.51%，并非把美元直接换算为点数。

[上海航运交易研究所（筹）6 月编制规则 V5.0 第 1.3、2、3.2 节](https://www.sse.sh.cn/cninfo/notice/index/202606/P020260618666003631655.pdf)按上周一至周日实际离港采集，分箱型处理异常值、再剔除高低各 10% 箱量，单家处理后箱量占比不超过 50%。即使假设各家起始价格相同、MSC 恰占两个箱型各半且完全提价，其余公司也须平均涨约 21.09%。50% 限制针对箱量，价格权重还取决于起点。马士基远东至北欧 40 尺旺季附加费从[12 月 1 日的 1000](https://www.maersk.com/news/articles/2026/11/12/pss-from-far-east-asia-to-north-europe)升至[14 日的 1500 美元](https://www.maersk.com/news/articles/2026/11/25/revise-peak-season-surcharge-far-east-asia-north-europe)，有同行跟涨。计价日和离港日有别，不能在已含附加费的报价上再加 1500。

21 日采 14—20 日，28 日采 21—27 日。若仅作均匀日历试算，第一周传入 6/7、第二周全传，X≈2962.28、Y≈3039.83，交割约 2833.04，空头只余 20.46 点毛利。若两周都全传，交割约 2858.88，已倒亏。更重要的是，[MSC 10 月 29 日公告](https://www.msc.com/en/newsroom/customer-advisories/2026/october/price-announcement-trade-from-fareast-to-nwc-mediterranean-and-black-sea)中 11 月下半月也是 3220/4600，而[欧线连续三期实测](https://www.sse.net.cn/index/scfisTrace)从 11 月 30 日 2190.87、12 月 7 日 2268.80 升至 14 日 2497，累计涨 13.97%。单家同价时实际指数都能大幅偏移，按天数推算的利润经不起船期、折扣和箱量组合改变。

## 5. 产业链图

**航运｜提价能否穿过订舱折扣和离港延迟，决定十二月，新增运力能否压价才更影响一月。** [财联社 12 月 12 日引述运去哪](https://api3.cls.cn/share/article/2560520?app=&os=ios&sv=78315)称中旬成交约 4500 美元/大箱，低于 MSC 新牌价，但样本和费用范围不同。甩柜若将低价货延至下一周，前一期可能高、后一期低。跨过 27 日才可能移出整个交割窗口。[达飞 12 月 15 日](https://www.cma-cgm.com/news/5737/fak-rates-from-asia-to-north-europe)宣布 1 月 1 日起装船适用 4050/7000 美元，足以改变远月风险，不能直接计进十二月。预订价抬高与已离港货物涨价必须分开。

**原油与聚丙烯｜远端油价走弱，近端原料紧张仍可能挤压加工利润。** [国家统计局 12 月 15 日](https://www.stats.gov.cn/sj/zxfbhjd/202612/t20261215_1966079.html)报 11 月规上原油加工 5899 万吨，同比降 3.1%，降幅收窄 5 个百分点。[美国 EIA 12 月 9 日周表](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_NUS_W.htm)中截至 4 日商业原油库存从 4.22194 升至 4.24555 亿桶，增加 236.1 万桶。海外累库与国内近端升水可以共存。[SC 一月减二月](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-005.json)收盘 560−545.5=14.5 元/桶，[02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-020.json)为 547.4−527.6=19.8。[PP 一月减二月](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-016.json)从收盘 600 走到 621 元/吨。PP 夜间跌得比油少，若近月原料采购成本跟随近月、下游售价跟随远月，加工端仍会受挤压。两者收市相差三小时半，且原料路线不同，无法按这两种涨跌直接套出吨利润。

**黑色｜原料反弹对钢厂先是成本压力。** [国家统计局 12 月 15 日](https://www.stats.gov.cn/sj/zxfb/202612/t20261215_1966081.html)公布前 11 个月房屋新开工面积同比下降 24.8%。以同为五月的收盘变化做敏感性试算，每吨螺纹涨 11 元，焦煤涨 42.5、铁矿涨 3.5 元/吨。假设矿耗 1.6 吨、其他投入不动，则外购煤等效敞口只要高于 (11−1.6×3.5)/42.5≈0.127 吨，利润变化就转负。该数是翻转线，焦化收率、长协和厂内库存会推迟兑现。若钢材去库与成材提价同时出现，才从原料挤压转向终端吸收。

**铜与锂｜单一仓单快照解释不了近端升水。** [Wind 品种仓单记录](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-019.json)76 项中 73 项报零变化，铜 23195→23195、原油 3181000→3181000，[仓单模块](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-001.json)标为部分覆盖，零变动高度集中，未据此认定实物持平。只有碳酸锂 13328→12846（−482）、钯 4672→4601（−71）、工业硅 3917→3977（+60）变化，均为 14→15 日品种原生单位，未独立核实交易所同日全表。锂降幅 3.62%，注销、移库也能造成，需社会库存与现货同向才支持消费改善。

[沪铜一、二月](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-006.json)夜末 90540、88040，[国际铜](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/night/part-003.json)81150、78640，近月都贵。若仅按[增值税法第十条](https://m.mof.gov.cn/zcfb/202412/t20241225_3950494.htm)以 1.13 作含税比例情景，沪铜月差减 1.13 倍国际铜月差从[日盘沪铜](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-002.json)和[国际铜](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/futures/part-004.json)收盘的 +1.4 变为夜末 −336.3 元/吨。分月看，跨市一月差由 −1100.6 变至 −1159.5，二月差由 −1102 变至 −823.2，上移 278.8，变化主要在二月，不能据此断言境内一月更缺。[上期所 10 月 29 日已暂停阴极铜保税交割](https://www.shfe.com.cn/publicnotice/notice/202610/t20261029_833879.html)，交割地、税费、融资和同步盘口未经对齐，不构成跨市套利。

## 6. 统一机会榜

只有十二月欧线进入条件观察。当前价差经不起交割运价小幅上修，空仓排在它之前。

|工具及方向|当前参考与期限|逻辑 /25|赔率 /25|催化 /20|价格 /15|拥挤 /15|总分|行动|
|---|---|---:|---:|---:|---:|---:|---:|---|
|卖出 EC2612 一手|15 日收 2853.5 点，比较至 28 日现金交割|16|未评分|18|4|3|总分留空|传导差异足以逆转盈亏，仅观察第二次定盘|

交割公式可验证，船期与舱量无法锁定。两次定盘日期明确，当前毛利窄，量薄使提前退出更难。只有近月走弱而远月走强这一组价格证据偏向近月空头，提价与近期实际结算上涨构成反证。按单层支持上限 59 分，盈亏对传导率过于敏感，无法为正期望提供依据，留空赔率和总分。未来确认价另算。油品近月升水扩大抵消了追空理由，铜的跨市差主要来自次月，两者均不列新仓。

## 7. 最多三张完整研究／交易卡

### EC2612 空头研究卡｜只在定盘低而期价不跟跌时重估

每点 50 元，最小变动 0.5 点，取一手，见[上期能源 2 月 10 日标准合约](https://www.shfe.com.cn/regulation/ineregulation/businessmethods/others/202308/t20230811_800624.html)。[上期所 11 月 24 日做市安排](https://www.shfe.com.cn/services/trading/marketmaker/202611/t20261124_834194.html)至 12 月 25 日的欧线仅列 2701、2703、2704。近月有交易，但不能假设可低成本撤出。

**价格和成本。** 假设开仓至现金交割合计上限 12 点即 600 元，含开仓及交割费 400、冲击预留 130、资金 70 元。参考[华金期货 12 月 14 日公示](https://www.huajinqh.com/ServiceCenter/TradingGuide/26910.html)普通 EC 万分之 24，在 2853.5 点开仓约 342 元。资金按 5 万元、年化 4%、最多 12 日约 66 元。预算为保守试算，实际收费或滑点超限即弃。报价取冲击前基准，实际成交若已含冲击则不重复扣。第 4 章均匀日历情景净赚约 423 元，两周全传净亏 869 元，X 取 2962.28 而 Y 比全传再高 10.1% 则净亏约 4694 元。若只取 +423 和 −4694 元两态，净比约 0.09、保本胜率约 91.7%，且遗漏了两周全传这一中间亏损。两期比日历情景同时高 **0.423%** 就吃光净利。即使看对“提价未全传”，仍可能亏损。

|检验项目|只用于复查的条件|
|---|---|
|信息与报价顺序|12 月 21 日 15:05 取官方 X，须 ≤2800。22 日 09:00 连续竞价开始后取第一组有一手深度的正常双边报价，以买一 F 检查可卖价 ≥2852.5。X、F、成本三项任一不满足、首组锁板或当日无有效报价即取消。当前未触发|
|退出与取消|假设持至 28 日现金交割，无展期。以 Y=3040 作目标、3347 作不利情景，分别为船价全传取整及叠加最近一周约 10.1% 上涨。若独立离港结算样本已支持后者，放弃。若持有后才出现，按首个可买回价重估退出，不能指望按情景价止损|
|联立检验|2800 取接近原参考价满足下述赔率的最高整百点。X 固定为 2800 时，目标与不利交割分别 2779、2881.33。按主观最低净盈亏比 1.5，F 至少为 (2779+1.5×2881.33)/2.5+12≈2852.4，向上取整至最近一档 2852.5。X 更低仍维持此门槛。若价格同步落到 2830，即使定盘合格，净比仅 0.62|
|确认后单位损益|在边界 X=2800、F=2852.5，净损益为 50×[F−(2497+X+Y)/3−12] 元。Y 为 3040、3224.5、3347 时分别 +3075、0、−2042 元。净比 1.51，只有好坏两态时保本胜率 39.9%，实际无胜率依据。若提前隔日买回每手合计成本改按 1200 元，买回价 2900 则净亏 3575 元，不能再领取到期收益|
|脆弱假设|若 Y 压力改为 3450，其相对 3040 的涨幅约 13.5%，接近前述两周实际脱离牌价的幅度，F 门槛升至 2873，原边界净比降至 0.82。若仅把成本改为 16 点，门槛升至 2856.5。任一变化都会令原条件失效|

**资金和跳空。** [9 月 21 日上期能源通知第四项](https://www.shfe.com.cn/publicnotice/notice/202609/t20260921_833507.html)、[合约参数原值](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/contract_meta/part-005.json)及[华创期货 15 日表](https://www.hcqh.net/news/view/20354)相符。按昨结 2852，名义 142600 元，交易所 22% 约 31372 元，华创示例 32% 约 45632 元。按[操作手册保证金与限仓表](https://www.ine.cn/products/futures/index_f/ec_f/manual/202308/P020250812538017993692.pdf#page=35)，12 月 17—23 日一般客户单向 360 手，24—28 日 120 手，23 日结算起 30% 下限对应 42780 元。另据[上期能源 3 月 3 日通知](https://www.shfe.com.cn/publicnotice/notice/202603/t20260303_830541.html)和[国信期货 11 月 11 日逐月表](https://www.guosenqh.com/article/782/index.html)，EC2612 普通客户日内开仓上限为 50 手，实控账户组合并计算。按昨结为起点、假定连续涨停各 20% 且结算在板上，空一手一板、两板含成本压力约 29120、63344 元。若无法买回还要追加保证金，最后定盘在闭市后，损失不受上述值约束。

[上期能源问答](https://www.shfe.com.cn/products/futures/index_f/ec_f/manual/202511/P020251118364288519657.pdf)列明，个人开权通常须有知识和认可经历、连续五交易日可用资金至少 10 万元等，按规则有豁免。[上期所 2024 年 4 月转载期货日报](https://www.shfe.com.cn/publicnotice/medium/202404/t20240429_801666.html)说明自然人可参与现金交割。权限、期货公司临近到期限制和当日参数未确认前仅作研究。

**替代方案。** 同样持至 28 日、空一手 EC2701 后平仓，参考 3672.5，按双边普通手续费约 881 元及冲击、资金合计预算 1200 元。按结算 3644.5、17% 保证金约 30978 元，限幅 15%，同假设一板含成本约亏 28534 元，风险量级接近。若届时回到 14 日收 3609，净赚 1975 元。维持原价亏 1200。等幅上行至 3736 则亏 4375。确认后实际卖价为 H 时，买回价须低于 H−24 才盈利。下行至 3609、上行至 3736 的同一净比要求 H≥3709.2，即 3709.5。它的交割要到明年 1 月 25 日，十二月运价低而元月提价成功时照样亏。空仓不承担这些价格与流动性风险，优于两者。

## 8. 商品期权专项

**不靠买入原油跨式追已经发生的下跌。** 本次没有 EC 期权样本，油价波动也无法对冲欧线离港时间。就原油本身，[SC2702 日终期权逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/options_INE_SC/part-001.json)为 2027 年 1 月 13 日到期美式，10 个样本中 8 个成交且有 IV、Delta、Gamma。标的结算 543.8，按最近执行价 540 固定双腿，C540/P540 收 28.90/23.75，结 31.50/27.70 元/桶，成交 436/137 手，持仓 381/190 手，IV 41.93%/42.48%。卖一 29.00 与 24.10 的时间分别为 14:59:34 和 14:59:54，不能当作同时可得。夜末标的已低于 540，旧 Delta +0.5569/−0.4424 失去当前代表性。

低执行价 P500 的 Delta −0.2294、IV 44.84%，高执行价 C600 的 Delta +0.2405、IV 43.23%。按本篇较严格的绝对 Delta 距 0.25 不超过 0.02 的筛选，认沽相差 0.0206，超出容差。认购减认沽为 −1.61 个波动率点，仅为最近两翼差，不计作本篇标准 25Δ RR。单一期限不推斜率，样本持仓不推卖方方向。

[SC2702 同月 20 日结算实际波动率](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/market_state/part-011.json)按[样本标准差乘 √252](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/market_state/part-001.json)为 32.92%。两腿 IV 简均 42.205% 高约 9.29 个百分点。回顾窗口、到期时间及 Wind 反推报价口径不同，不能据此卖波动。按[上期能源合约](https://www.shfe.com.cn/upload/20210810/1628562594419.pdf)每腿一手对应 1000 桶。日盘结算跨式 59.2 元/桶，等额支付则到期毛保本点为 480.8 和 599.2，费用另加。以夜末 527.6、余 28 个日历日，用零利率 Black-76 近似美式期货期权，固定 540 两腿、同一波动率重估，基准价值约 50.74。它是情景起点，不能视作现价。

|一周后期货价，余 21 天|波动率 32%|42.205%|52%|
|---|---:|---:|---:|
|跌 5% 至 501.22|45.81|52.92|60.74|
|不变 527.6|34.17|44.23|54.01|
|涨 5% 至 553.98|35.33|45.56|55.54|

表中为跨式合值，单位元/桶。若按 50.74 支出，平盘且波动不变一组毛亏约 6510 元，跌 5% 但事件后波动回落至 32% 仍亏约 4930 元。即便跌 5% 且波动不变，支付价加全程费用也须低于 52.92 才盈利。方向明确时单腿期货不会损耗时间价值，却直接承担跳空。卖跨式遇供应中断可同时遭遇价格跳升和波动率抬升。上述模型忽略微笑变化和提前行权的实际摩擦，不能给裸卖定损。

## 9. 下一合法交易窗口风险地图

**下一窗口是 16 日周三日盘。** [交易所休市安排](https://www.shfe.com.cn/services/calenderandholidays/holiday/)与[交易时间](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)列明，EC 仅日盘，08:55—08:59 集合申报，08:59—09:00 撮合，连续交易 09:00—10:15、10:30—11:30、13:30—15:00。今日能交易但无法预知第二次定盘。21 日 15:05 正常发布后，EC 最早 22 日集合撮合，研究卡用其后连续报价。28 日 15:05 最后定盘晚于收市，不能拿结果回到盘中退出。

[路透 12 月 15 日纽约报道](https://www.reuters.com/business/energy/oil-slips-surplus-concerns-even-saudi-arabia-cuts-output-2026-12-15/)及[16 日 07:15 的分月转述](https://www.nbd.com.cn/articles/2026-12-16/4679351.html)显示，明年二月布伦特、一月 WTI 分别结算于 83.17、76.08 美元/桶，均跌约 1.9%。这是 SC 夜盘结束附近已知方向的延续，不能与国内跌幅再相加。境外基准和人民币原油的基准时刻、月份与品级不同，只判断共振。16 日晚 21:00 起的原油夜盘归 17 日，库存数据在盘中发布。若海外运输突受阻，油品近端升水和欧线运费可能同时上涨，油空与运费空不能当作分散风险。

## 10. 未来24小时／7天事件

|北京时间|改变判断的观察|
|---|---|
|16 日日盘及收盘后|[PP2701 的八个期权样本](https://github.com/farfromexact/China-Commodities-Engine/blob/71484098473cdc20cde9d74f8ea62bd978bad1de/data/chat/options_DCE_PP/part-001.json)同日到期，与[中粮期货 12 月 9 日提示](https://www.zlqh.com/complaint_announcement/detail/11615.html)一致，避免把到期前后对冲流当需求。核交易所仓单和现货成交，只有注销伴随社会库存下降、现货升水扩大，才上修锂或铜的紧张判断|
|16 日 23:30|[EIA 周报日历](https://www.eia.gov/petroleum/supply/weekly/schedule.php)为周三美东标准时 10:30。若商业原油和汽油一起去库且 SC 近端继续走强，推翻简单累库追空。原油累库但炼厂开工下降时仍须分解需求|
|17 日 21:30 前后至 20 日|[美国农业部常规出口销售周报](https://apps.fas.usda.gov/info/factsheets/expsls.asp)按周四美东 08:30 折算，若调整以实发为准。看对华大豆销售是否转为装船，同时跟踪国内大豆到港与压榨、南美主产区天气。只有降水不足导致可供出口量预期下修，且国内近月现货跟强，才转向供应风险。新季天气与一月交付错期，移仓本身无方向|
|21 日 15:05 至 22 日日盘|SCFIS 的意外取决于第二次定盘与期价是否同步下修，见第 7 章。若未正常发布、规则调整或船东新增附加费已获大范围成交确认，撤回原方案。按交割细则，若第二期至 23 日 15:05 仍未发布，上期能源可作特别处理|

## 11. 最终行动四行

A. **继续空仓**，十二月欧线提价传导略高于均匀日历假设，就会抹去空头净利。  
B. 仅在 21 日定盘不超 2800、22 日报价不低于 2852.5、总成本不超 12 点且无第 7 章取消项时，重估空 EC2612。  
C. 16 日 23:30 观察美国油品库存与 SC 一二月价差是否同向验证供需改善。  
D. 回避直接空 EC2701 和追买 SC2702 的 540 跨式，前者承担元月提价，后者可能看对跌势仍亏时间价值。
