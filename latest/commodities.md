# 商品 Radar｜铜的交割压力与白银的指数买盘

北京时间信息截点 2027-01-01 20:03　｜　研究 v31，收件规则 v29。[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_manifest.json) `2f27ad5cac2c47671ef8c2c832ec4f542ad89234`。

## 1. 一句话结论

**继续空仓。** 未来 24 小时最怕错过 100 盎司三月银上涨，但没有能与 SLV 对齐的周末盘口。信托抢先每股多冒 0.43 美元风险，铜又是社会货增加、可交割货减少。只等价格或供给验证。

【S7｜触发美东1月4至7日核心盘首次卖一37.52至37.60；撤销指数方正式取消增配、核心盘先成交低于37.52或达到39.49、首触未成或7日15:55到时】

## 2. 数据质量与覆盖数表

| 能回答的问题 | 本次可用范围 | 不能推出的结论 |
|---|---|---|
| 国内收盘是否共振 | [全表](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_screen.json)为 v2，1 月 1 日 07:01:08 生成。[31 日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)与[30 日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)分别有 795 和 806 张原始合约，按代码核交集 795 张 | 品种汇总不能代替换月后真实收益 |
| 主力能否代表整条曲线 | [76 个不同品种](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)、[市场状态](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/market_state_latest.json)和[合约条款](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_terms.json)，75 组日比较有效。JR 六张、WH 五张造成边界差异，WH701 缺成对观测 | [结算复核](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/wind_daily/field_quality.json)中 794 项仍缺后续同合约昨结，未见已确认冲突，不能说已由下一日验证 |
| 哪段在涨 | [夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/night_session/latest.json)为 30 日晚至 31 日凌晨，795 张中 528 张有五分钟末值，主力 55/76 | 不是每张都有完整会话，缺夜仓不推断净买卖 |
| 期权能否替代 | [12 月 31 日抽样](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/options/latest.json)覆盖 64 品种，详见第八章 | 只能讨论有腿的局部结构 |
| 产业与境外 | 铜为 31 日现货及较 28 日社库，油气为截至 25 日库存、31 日海外行情及天气，美股为当地 31 日收盘 | 各自计时。仓单原生数来自 Wind 分品种观测，非交易所逐单原件，不跨品种加总 |

## 3. 商品仪表盘

[日线、夜间、仓量对照](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)及[五日结算收益](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_screen.json)。依次为同一合约前收→夜段最后已见值→31 日收盘、31 日结算。收日为收对前收，结日为结对昨结，结五为五日，均为百分比。持仓变动为主力/所有可比月份，单位手。除特别标注，价格为元/吨。

| 板块和合约 | 前收→夜末→收 | 结 | 收日 / 结日 / 结五 % | 持仓变化 |
|---|---|---:|---|---:|
| 有色 铜 CU2702 | 91680→91850→98950 | 96380 | +7.93 / +5.37 / +5.52 | +10333 / −4753 |
| 有色 碳酸锂 LC2705 | 85580→无→86200 | 86020 | +0.72 / +0.42 / −3.52 | +2319 / −2573 |
| 贵金属 银 AG2702 元/千克 | 9886→9632→10113 | 9782 | +2.30 / −1.19 / −1.50 | −26012 / −26717 |
| 贵金属 金 AU2702 元/克 | 767.62→758.68→769.8 | 762.28 | +0.28 / −0.79 / −2.33 | −7734 / −7715 |
| 能源 原油 SC2702 元/桶 | 555.8→549→573.3 | 559.1 | +3.15 / −1.38 / −2.37 | −3594 / −3222 |
| 能源 液化气 PG2702 | 5663→5714→6128 | 5896 | +8.21 / +3.35 / +1.15 | +6042 / +8565 |
| 化工 PTA TA703 | 5862→5846→6248 | 6032 | +6.58 / +2.34 / +1.79 | +106051 / +72668 |
| 化工 烧碱 SH703 | 1460→1449→1436 | 1446 | −1.64 / −0.21 / −4.87 | +7465 / +3738 |
| 化工 丁二烯橡胶 BR2703 | 17450→17080→17595 | 17205 | +0.83 / −1.63 / +5.26 | +4127 / −20919 |
| 黑色 铁矿石 I2705 | 606.5→602→606.5 | 605 | 0 / −0.33 / −2.81 | −1030 / +8061 |
| 黑色 螺纹钢 RB2705 | 2944→2934→2946 | 2940 | +0.07 / 0 / −1.18 | −28335 / −61311 |
| 农产品 豆粕 M2705 | 2870→2867→2884 | 2875 | +0.49 / −0.03 / −2.71 | −35332 / −103486 |
| 农产品 棕榈油 P2705 | 9397→9437→9596 | 9488 | +2.12 / +0.86 / +1.45 | +11818 / +13331 |
| 农产品 豆油 Y2705 | 8143→8165→8216 | 8183 | +0.90 / +0.04 / −1.49 | −8428 / −21927 |
| 航运 集运欧线 EC2703 点 | 2267.5→无→2300 | 2303 | +1.43 / +2.45 / −10.44 | −205 / −1012 |

75 组中，收盘涨跌平 56/13/6，结算 43/26/6，严格反号 16/75，至少一边为零 8 组。持仓主力增减平 29/42/4，合计 26/46/3，反号 11/75，至少一边为零 4 组。两项各另缺一组。最强的是铜与油化工的部分环节，黑色没有同步。铜夜至 01:00 只加 170，随后加 7100。银与原油至 02:30 各跌 254 和 6.8，日段各加 481 和 24.3。把结算换成收盘会改变后两者的方向。

[换月的三组](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)按[原合约前收](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)和[当日收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)复核，从二月换到三月。旧 BR2702 收涨 1.04%、结跌 1.43%、减 21553 手。胶版纸 OP2702 收涨 0.11%、结跌 0.32%、减 6691 手，新 OP2703 收涨 1.04%、结跌 0.05%、增 2956 手，合计减 3765。不锈钢 SS2702 收涨 1.64%、结涨 1.38%、减 20841 手，新 SS2703 收涨 1.41%、结涨 1.34%、减 3200 手，合计减 21162。换主力没带来对应的全月扩仓。

## 4. 当前供需与合约定价的分歧

**二月铜相对三月贵了多少，取决于何时算。** [12 月 30 日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)、[夜间两腿](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-006.json)及[31 日日线](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-002.json)给出二月减三月，收差 91680−90540=1140 元/吨，31 日 01:00 为 91850−90600=1250，15:00 为 98950−96580=2370，结算差从 91470−90270=1200 到 96380−93400=2980。[三月合约原始限幅](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_meta/part-002.json)为 7%，90270×1.07=96588.9，向下取至十元档为 96580，与最高及收盘相符，不证明持续封单，若三月无约束能多涨 1,230，收差就回到原位。相反，一月减二月收差从 3520 缩到 2490，结算差从 3660 缩到 2450。近端紧张没有沿整条曲线加速。

[美国 12 月 30 日公告](https://www.whitehouse.gov/presidential-actions/2026/12/further-strengthening-actions-taken-to-adjust-imports-of-copper-into-the-united-states/)对附表所列精炼铜于北京 1 月 1 日 13:01 起按进口消费或保税提取口径加征 15%，2028 年再提高至 30%。美国溢价可以吸引货源，也可能只用来支付税负。国内二三月差相当于三月价格的 2.45%，不能直接套美国税率。国际政策冲击在中国日盘已有交易机会，生效与公告只算一次。

[12 月 31 日社会库存](https://list1.m.mysteel.com/zhishi/shxhtjg.html)较 28 日增 0.46 万吨至 5.87 万吨，上海增 0.75 至 3.65，其他地区净减 0.29。[Wind 仓单记录](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)与[分地区转载](https://market.cnal.com/shfe/2026/12-31/1798701301674645.shtml)相符，注册仓单却从 5,965 吨降至 5,689 吨，上海 623 吨增 199，江苏 3,192 吨减 475。[SMM 当日上海一号铜对 CU2701](https://news.smm.cn/keywords/%E4%BA%A7%E9%87%8F?page=4)升水 2250–3000 元/吨，均值 2625，前值 2400，进口盈利区间 70–1800。另有[11:30 报价](https://www.cnmn.com.cn/ShowNews1.aspx?id=476269)约 2450，时点不同，不替换均值。价差回落的两层支持来自前端曲线分化和社会到货，最强反证是可交割货源减少、现货加价更高。社会货可能已被长协锁定或品牌不合规。

**白银有一笔能算出方向、算不出订单的需求。** [彭博 10 月 29 日目标权重](https://assets.bbhub.io/professional/sites/27/BCOM-2027-Target-Weights.pdf)将银从 3.943644% 调到 4.555981%，上调 0.612337 个百分点。若只用美东 12 月 31 日 15:58–59 的[银子指数年变动 −42.19%](https://professional.bloomberg.com/products/indices/quote/BCOMSI:IND/)和[综合指数 +14.45%](https://professional.bloomberg.com/products/indices/quote/BCOM:IND/)估计自然漂移，旧权重乘 0.5781/1.1445 约剩 1.99%，对应缺口约 2.56 点。每十亿美元完全被动且未对冲的假想资产约差 2,560 万美元。年初起点、滚动合约、预先交易都会改变结果。[方法书](https://assets.bbhub.io/professional/sites/27/BCOM-Methodology-JAN-2025.pdf)下若沿用常规营业日，第 4 日即 1 月 7 日确定乘数，第 6 至 10 日即 11–15 日分五次过渡。日期是日历推算，不能把推算金额当作净流入。

[CFTC 日程](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm)对应美东 30 日 15:30 发布周一持仓。独立的另一条线来自 [CFTC 12 月 28 日期货单列](https://www.cftc.gov/dea/futures/other_sf.htm)，银管理资金多 15,471、空 19,298 手，净 −3,827，周变 −730。空头有回补弹性，净空扩大本身不证明已被迫平仓。指数直接调的是期货，只有套利商在期现之间传导，信托才可能同步受益。两层取国际指数制度与量仓结构，均未验证工业紧缺。[iShares 12 月 31 日](https://www.ishares.com/us/products/239855/ishares-silver-trust-fund)持银 504,856,413.70 盎司、股数 559,550,000，每股约 0.902 盎司，收 38.03 美元、净值 37.81，溢价约 0.6%。[交易历史](https://stockanalysis.com/etf/slv/history/)显示前收 36.42，跳开 38.74，最高 38.98、最低 37.99，涨 4.42% 却收在区间底部 4% 附近。最强反证是抢跑者已把再平衡卖给后来者，美元走强还会压低银本身。

**美国天然气的矛盾在冬季溢价。** [EIA 12 月 31 日美东 10:30](https://ir.eia.gov/ngs/ngs.html)公布截至 25 日一周库存 3576 Bcf，净提 79，比五年均值 3316 仍多 260。[NOAA 31 日美东下午展望](https://www.cpc.ncep.noaa.gov/products/predictions/610day/fxus06.html)对 1 月 6–10 日伊利诺伊、密歇根、纽约三州温度都给出偏高一侧。库存是实体缓冲，天气影响下一轮采暖，不能把两者当作两份实测消费。[2 月、3 月日表](https://pricing.ems.schneider-electric.com/cme/ngco/default.aspx)为 2.689、2.132 美元/MMBtu，前值 2.748、2.142，二月溢价从 0.606 缩至 0.557。[二月结算报道](https://www.wsj.com/finance/commodities-futures/u-s-natural-gas-futures-fall-ahead-of-storage-data-7a6b61e8)与[常规结算时段](https://www.cmegroup.com/trading/energy/files/NYMEX_Energy_Futures_Daily_Settlement_Procedure.pdf#page=1)另核，三月只作同表比较。库存、国际天气及月差各有一条支持。[CFTC 023651](https://www.cftc.gov/dea/futures/nat_gas_sf.htm)截至 28 日管理资金多 175951、空 402713 手，净空 226762，多头周增 19495、空头增 34671，净空增 15176。暖冬延续已有人押注，若预报翻冷，强制回补可能跑在实际提库前。

[新华社 1 月 1 日](https://news.ifeng.com/c/8zJnsjmLPv5)报伦敦三月布油 90.33 美元/桶，涨 7.13%，纽约二月 WTI 80.87，涨 5.91%。月份不同，两者相减不能定同月套利。[JMIC 31 日第 127 期第 3 页](https://www.ukmto.org/-/media/ukmto/products/update-127-jmic-advisory-31-dec.pdf?rev=b0f6f546dbb547918393696e5a1ca8dc)仍列严重风险，但美方协助通行日均数从 35 到 39，未协助样本另计。风险抬价和实际通航恢复能同时成立。[美国截至 25 日的周表](https://www.eia.gov/dnav/pet/PET_SUM_SNDW_DCUS_NUS_W.htm)商业原油不含战略储备从 423.309 增至 428.269 百万桶，开工率 98.2% 降至 97.3%，汽油 227.221 降至 226.758 百万桶。原油累库可能来自加工放慢，不能直接推导终端崩塌。若产品涨幅不及原油，炼厂裂解利润会先受压，缺同步成品价格，不能确认利润方向。

国内 [SC2702 与三月](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)的收差 8.0 元/桶，较[前日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)的 8.9 缩小，结算差 9.3 降至 6.7。[31 日 15:04 快讯](https://qhweb.eastmoney.com/news/202612313969147141.html)布油已破 88，未列月份，若暂以它标记国内收盘边界，之后到 90.33 的增幅约 2.65%。汇率、运费与油种比固定，573.3 等比只到 588.5。若边界改成 89、只传一半，映射降到 577.6。每手 1000 桶假设往返 600 元，回到结算 559.1 要亏 14800，后者仅赚 3700。前提很小的偏差就吃掉大部分追涨空间。

## 5. 产业链图

- **铜更可能先修复交割错位。** [分月成交](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-002.json)中二月 367717 手、持仓 189371 增 10333，三月成交 109632、持仓 148124 减 4357，一月减 15521，十二个月合计减少。贸易商把合格进口货转成仓单才会直接缓解交割，今天的进口盈利只是激励。以三月价和年化 3% 假设，持有一个月资金约 241 元/吨，远小于倒挂 2370。交货便利和板价截断更重要。若补充货源不能转单，现货持有人仍有议价权，铜材厂若没有转嫁条款会先失去加工利润。[交易所风险提醒](https://www.shfe.com.cn/publicnotice/notice/202612/t20261231_834790.html)没有替交易者解除板上风险。
- **银先看金融需求，后看耗用。** 指数跟踪先影响期货，做市与套利再传到信托。加工用户可延迟采购，高价甚至加快节银。[沪银二月低于四月 19 元/千克](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)，[Wind 仓单原生数](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json) 1323589 降至 1316651，但总持仓下行，缺持续近端挤压。国内税差、汇率和计价时段会切断映射，沪银不作美银的替单。
- **美国气先看取暖负荷。** 暖天气减少调峰、减轻库存抽取，二月相对三月最敏感。若液化出口或寒潮集中耗气，库存盈余会快速折损。卖二月比卖三月更直接，却承担最大天气跳空。
- **石油涨价先分配给运输风险。** 炼厂若承受更高到岸成本，芳烃和燃料会先调价，聚酯能否提价取决于订单。[TA702 比三月贵 86，结算只贵 54](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)，价格传导快于库存验证。[烧碱仓单原生数](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json) 52 增至 382，不能把石化涨幅扩展到氯碱。集运欧线五日仍跌两位数，集装箱远期运价也不能拿来验证油轮保费。
- **棕榈油相对豆油走强仍缺消费确认。** [五月收差](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)从[前收](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json) 1254 到 1380，[夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json) 1272，结差由 1227 到 1305。[仓单原生数](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)棕油 2900 升到 3840，豆油 23910 未变。若生物燃料需求先支撑棕油，随后食品配方换向豆油，远期溢价可能缩小。缺同周装运、政策增量和替代用量，不做价差。

## 6. 统一机会榜

现=参考价，条=条件价，分数不代表胜率。分项左现右条，时刻未特别标注均为北京时间。

| 方向 | 总分 | 逻辑25 | 赔率25 | 催化20 | 价与波15 | 技术15 | 预期持有 | 阶段 | 工具 | 亏损封顶 |
|---|---|---|---|---|---|---|---|---|---|---|
| S7 银价回升 | 现66/条75 | 19/19 | 14/19 | 16/16 | 9/12 | 8/9 | 至美东1月15日 | 待触发 | SLV 多1 | 是 |
| C7 沪铜月差收窄 | 现64/条74 | 17/20 | 15/15 | 14/17 | 10/11 | 8/11 | 至1月8日14:50 | 待触发 | CU2702 空1；CU2703 多1 | 否 |
| N7 美气冬季溢价回落 | 现60/条67 | 18/18 | 11/17 | 16/15 | 9/11 | 6/6 | 至1月8日03:20 | 待触发 | NGG27 空1 | 否 |

- S7｜SLV=38.03美元/股×1@2027-01-01 05:00常规收盘｜商品2层/中｜条件价=37.60美元/股｜【S7｜触发美东1月4至7日核心盘首次卖一37.52至37.60；撤销指数方正式取消增配、核心盘先成交低于37.52或达到39.49、首触未成或7日15:55到时】
- C7｜CU2702=98950元/吨×5@2026-12-31 15:00收盘；CU2703=96580元/吨×5@2026-12-31 15:00收盘｜商品2层/中｜条件价=可卖差2370元/吨｜【C7｜触发1月4日21:00起新仓单总量高于5965吨且同日SMM均升水不超2400后首个同步可卖差2370至2490，限整组；撤销4日09:00起可买差先至1140及以下或2980及以上、新均升水超3000、确认首报失配或未成、6日14:50到时】
- N7｜NGG27=2.689美元/MMBtu×10000@2027-01-01 03:30结算｜商品3层/较高｜条件价=2.755美元/MMBtu｜【N7｜触发1月4日07:00起三州至少两州偏暖且首次买一2.755至2.786；撤销先成交低于2.601或高于2.786、偏暖不足两州、首触未成或6日03:20到时】

分数是判断尺度。逻辑看未兑现空间，赔率按净额和跳空，催化看剩余日历，价与波看定价、期限与波动，技术看持仓和路径，可信度另列。银领先靠已公告的时间表，扣在实际复制金额、尾盘回落和抢跑，回试改善价格却没有增加订单证据。铜在仓单下降时扣逻辑与挤仓，双证落实才恢复，入差不变就不提高赔率分。天然气实物支持最清楚，现价已跌、拥挤和天气反转代价最大，反弹后少一个等待日，未因价格改善而抹掉拥挤。

以上均为假设成本和原币损益，人民币腿用人民币，美元腿用已有美元，未换汇。若以人民币记账，净美元损益乘退出汇率，全额持有的美元本金另承担汇兑变动。保本率只算止盈与止损两态，不代表真实概率。未成交的空仓盈亏按零，计划止损无法保证成交。全程不加仓，只容一项风险，合格者按首次可执行顺序，同一时刻才按条件吸引力择一。已持有一项即取消其余首笔，不把美元、通胀与流动性冲击视作分散化。

## 7. 最多三张完整研究／交易卡

### 【S7】给抢跑者一次退场的机会

用全额美元买 SLV 一股。12 月 31 日美东 16:00 的 38.03 只作比较。按第一个符合【S7】所列价格规则的卖一限买，逐笔监测，撤销优先，有跳空越界或成交顺序无法核实则不追。37.52 取 [12 月 28 日低点](https://stockanalysis.com/etf/slv/history/)，37.60 留在 14 日低点 37.64 以内。即使增配公告仍在，若净值也跌，到价只是持有成本降低，不能当作多了一份折价保护。若指数方已正式取消增配，无论价格如何都撤。若只是溢价回吐，净值 37.81 不变时还需折价约 0.56% 才到上沿。若溢价保持，银本身约需回落 1.13%。上个交易日振幅 0.99 美元，价格可达但强势逼空最容易直接错过。

| 方案 | 入场、失效与时限 | 收益来源 |
|---|---|---|
| SLV 多 1 股 | 依【S7】首触和撤销，成交后买一至 36.20 止损，至 41.10 止盈，最晚美东 1 月 15 日 15:55 卖出 | 12 月 30 日低 36.29 下失守即认错，目标在 10 日高 41.14 之内。若指数方正式取消增配，先平 |

往返每股预留 0.04 美元，约 0.012 为买卖摩擦（30 日中位价差 0.03%），约 0.008 为两周年费 0.50% 的保守预留，余 0.020 作费用和资金机会成本，假设美元现金无融资。按净银价映射终值，实际二级报价已含的费用不重复扣。参考与条件上沿的打平卖价为 38.07、37.64 美元。以下为一股净美元，先碰退出即结束。

| 入价 | 41.10 / 38.03 到时 / 36.20 | 盈亏比 / 二态保本 | 若仅反弹至 39.49 | 跳空 35 |
|---|---|---|---:|---:|
| 38.03 | +3.03 / −0.04 / −1.87 | 1.62 / 38.16% | +1.42 | −3.07 |
| 37.60 | +3.46 / +0.39 / −1.44 | 2.40 / 29.39% | +1.85 | −2.64 |

更信先消化溢价、绕前收震荡，因份额快照不能证实增配仍未执行。即使看对指数方向，信托折价也能吞掉涨幅。用 12 月 17 日高 39.49 代替远目标，比值降到 0.76 和 1.28，保本要求升至 56.84% 和 43.77%。总成本增至 0.10，近目标打平一比一的最高入价是 (39.49+36.20)/2−0.10=37.745，仍覆盖条件带。按同一股、同一期限，抢先每股多承担 0.43，复市若直回 38.98 将比空仓多赚 0.91，这是首段机会成本，周末信托本身没有这笔成交。损失仅因全额无杠杆而限于投入及费用。

### 【C7】短二月、长三月，各一手

现价与条件下沿恰好都是 2370。前者是受限的两腿收盘相减，后者只用新信息公布后的可锁定报价。若只等升水回落，节后需求放缓即可造成假象。若只等仓单回升，社会货换了保管地点也可能伴随现货继续抢购。两者同时转向才愿承担二月空腿挤压。门槛以冲击前的总仓单和均升水为准，要求同一个新交易日的两份数据，更新后以最新配对为准。最快 4 日日盘后都可见，4 日 21:00 才考虑首笔。若此前已收敛，绝不回填日盘价。[SMM 周度判断](https://news.smm.cn/keywords/%E4%BA%A7%E9%87%8F?page=4)是节后进口铜到下周末前逐步流入，升水可能先扬后抑。按收盘后才有完整仓单，6 日 14:50 前通常仅 4、5 日两轮数据，若供给后置便放弃。

| 组合 | 开仓与撤销 | 成交后先到先退 |
|---|---|---|
| 12 月 31 日 15:00，空 CU2702 98950，多 CU2703 96580 | 见【C7】，双腿开板且可整组锁价，逐笔同秒看卖差=二月买一减三月卖一，买差取反边 | 买差≤1140 止盈，≥2980 止损。新仓单再跌至 5689 或以下、均升水重过 3000 亦退出。1 月 8 日 14:50 清仓 |

[合约条款](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_terms.json)和[上期所规则](https://www.shfe.com.cn/eng/services/Rules/SHFERules/202512/t20251231_829975.html)每手 5 吨，每吨一档 10 元。[组合指令说明](https://www.bhfcc.com/customer-center-ques-details_id_15806.html)仅作核查入口，须通道实际支持该月对整组即时全成，否则放弃。可卖差上限 2490 取相邻前端价差，防止二月另起挤压。若三月开板仍报 96580，二月买一须 98950–99070，三月单独再涨一档且二月不变就错失下限。还要反向买差小于 2980 且此前无撤销，不能拿极宽报价算利润。

[节前保证金和费率参考](https://fee.suiqierdong.com/shfe/cu/)二、三月约 11%、9%，按双边总名义 977,650 元不抵扣，改用各 15% 压力约 146,648 元。假设四次成交每次两档共 400 元，另留手续费与资金 200 元，含平今费率提高的余量。单组净额=5×[(二月入价−二月出价)+(三月出价−三月入价)]−600 元。按退出买差计，入差 2370、2490 时，打平买差 2250、2370。

| 入差 | 1140 / 中景到时（条件为 1760） / 2980，净元 | 比值 / 二态保本 | 跳到 4000 |
|---|---|---|---:|
| 2370 现价 | +5550 / −600（到时仍为 2370） / −3650 | 1.52 / 39.67% | −8750 |
| 2370 条件下沿 | +5550 / +2450 / −3650 | 1.52 / 39.67% | −8750 |
| 2490 | +6150 / +3050 / −3050 | 2.02 / 33.15% | −8150 |

在现有升水下更信高差横盘，原地退出损失 600 元。等到供应验证才以回吐一半至约 1760 为中景，即使回到原差，等待也可能少赚 5550 元。总成本升至 1000，两个端点净赚/净亏改为 5150/4050、5750/3450，保本 44.02%、37.50%。若可卖差只余 2000，原成本下赚 3700 对亏 5500，放弃。以昨结两腿 96380 和 93400 同时逆向各跳 10% 作破裂测试，价差 21958，入差 2370 净亏 98540 元，再各跳一轮约亏 19.36 万。此为压力幅度，实际限幅、保证金及板上能否退出须按届时通知核准。

### 【N7】只在温暖预报未变时卖二月反弹

[12 月 31 日 NGG27](https://ca.investing.com/commodities/natural-gas-historical-data)开 2.762、高 2.786、低 2.601，12 月 24 日约 3.125。2.755 是 12 月 30 日 2.748 与 31 日开盘中点，比 2.689 高 0.066，仅约 0.36 个当日振幅。保持三月 2.132 不变，入场需要二月溢价回到 0.623–0.654。若仅因转冷才反弹，则空头前提消失。逐次读 NOAA 同一 6–10 日滚动州表，最新至少两州 A，三州缺报不做，逐笔首触与撤销见【N7】。

| 标的 | 时点及约束 | 首笔后 |
|---|---|---|
| 空 NYMEX NGG27 一手 | 北京 1 月 1 日 03:30 参考结算 2.689，首笔限【N7】 | 卖一降至 2.520 退出，升至 2.865 或最新偏暖不足两州先退，1 月 8 日 03:20 必退 |

目标假设再消去约三成现有溢价至 0.388，三月不动。止损在高点外约四成日幅。按[合约规则](https://www.cmegroup.com/rulebook/NYMEX/2/220.pdf)每手 1 万 MMBtu，一档 10 美元。用美元资金，四档往返加费用与资金 10 美元，共 50。每手净额=10000×(入−出)−50，二月交割前平，不展期。参考与条件下沿的打平买回价是 2.684、2.750。

| 入价 | 2.520 / 2.689 到时 / 2.865，净美元 | 比值 / 二态保本 | 跳到 3.125 |
|---|---|---|---:|
| 2.689 | +1640 / −50 / −1810 | 0.91 / 52.46% | −4410 |
| 2.755 | +2300 / +610 / −1150 | 2.00 / 33.33% | −3750 |

条件上沿 2.786 时目标 +2610、止损 −840。若只重复一天的 0.049 压缩，三月不动，终价 2.640，现/条仅赚 440/1100。若三月反涨 0.20，即使月差对到 0.388，二月 2.720，现价仍亏 360。更信在库存发布前缓慢压缩，直接跌到前低会漏赚 830。改空二月多三月可隔离平行移动，但多一腿、三月跌得更快时会亏，且缺同步价，放弃。条件下沿名义 27550 美元，以 20% 估占用 5510 美元，若跳到 3.50 即亏 7500，保证金可能追加，实际额度和交易暂停规则待开市复核。

**同一风险标尺。** 仅为比较，把三笔都截在 1 月 8 日各自当日最后可比窗口前，以每笔自己的计划净亏作 1 单位。银只给近高 39.49，铜给半收敛 1760，美气给再窄 0.049。在同一有利路径上，参考价净额各为 0.76、0.67、0.24 倍，条件价各为 1.28、0.67、0.96 倍，空仓均为零。铜在这一假设下超过美气现价却需要实体转向，未确认时按横盘是 −0.16 倍，不能机械排序。若银只回到 38.03，条件下仅 0.27 倍，美气就反超。统一短窗刻意截去银的再平衡周，完整持有期见各卡。固定采用原来较长期间的成本预算，倍数仅便于比较，整手不拆。

## 8. 商品期权专项

[质量明细](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/options/quality_latest.json)与[原始分片索引](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/options/latest.json)下 456 张合约全样本中 IV、Delta、Gamma 各有 374、443、443 张。成交量未知 0，有成交 374 张覆盖 63 个品种，三字段各 374/374。[曲面口径](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/options/surface_latest.json)对希腊值少计 11 张零成交记录，不能据此抬高液态样本。没有品种可推为完整可执行链。

[AG2702，1 月 25 日到期](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_SHFE_AG/part-001.json)按期货收盘 10113 选 10100，购 47.66% 与沽 46.98% 的 IV 均值 47.32%。换期货结算 9782 选 9800，购 47.71% 与沽 48.71% 均值 48.21%。均高于[过去 20 日结算收益](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/market_state/part-012.json)样本标准差乘根号 252 得到的[年化 26.89%](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_screen.json)。11000 购与 9400 沽 Delta +0.2725、−0.2616，均在 ±0.05 内，IV 48.97% 减 49.52% 得 −0.55 个百分点。历史振幅覆盖不了所付波幅，周末跳空又让裸卖具有尾部风险。未核同样可比的第二期限，不推期限斜率。

[铜二月 1 月 25 日到期美式期权](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_SHFE_CU/part-001.json)仅四腿。96000 沽 Delta −0.3087，92000 沽 −0.1504，均不能冒充标准 25 Delta。31 日 15:00 买前者卖后者各一手，按卖一 1350 减买一 578，净付 772 元/吨、3860 元/组，立即反向仅 1310−584=726。到期保本 95228，完整持有的理论最大毛利扣权利金为 16140 元，尚未扣费用，提前指派及短腿保证金另计。

按 1 月 8 日还余 17 天、ACT/365、零利率，分别把 25.23% 和 28.38% 作为基准波动，用 Black–76 对两腿重估，按五吨乘价差后扣初始支出。为美式的欧式近似，忽略提前行权。每格元/组，尚需减去退出摩擦、资金和手续费，若另留 300 元则每格再减 300。

| 二月铜终值 | 两腿 IV 降 5 点 | 不变 | 升 5 点 |
|---|---:|---:|---:|
| 96000 | +1862 | +2419 | +2837 |
| 98950 | −1587 | −731 | −15 |
| 102000 | −3232 | −2623 | −1980 |

若二月不动、三月补涨，月差看对仍会亏时间价值。若全曲线同跌而差不动，则期权更有利。当前研究的是相对交货紧张，首选价差，放弃这笔方向性保护。

## 9. 下一合法交易窗口风险地图

[CME 时段](https://www.cmegroup.com/markets/trade-24-7?redirect=/markets/trade-crypto-energy-and-metals-24-7.html)列有 [100 盎司银及 2027 年 3 月挂牌月](https://www.cmegroup.com/content/dam/cmegroup/notices/clearing/2026/01/chadv26-032.pdf)。截点为芝加哥 1 日 06:03，SICH27 按常规可交易，到北京时间 2 日 06:00 还有 9 小时 57 分，06:02 恢复，16:00–18:00 周维护。未核到截点同月可成交价和相对银信托的同步基差，银价每动一美元已是每手 100 美元，不能拿信托收盘代填限价。若周末先涨，接受错过，若先跌也不据此买入。[NYSE Arca](https://www.nyse.com/trade/hours-calendars)元旦休市，下一隔夜段美东 3 日 21:00 即北京 4 日 10:00，首个核心时段为 4 日 22:30 至 5 日 05:00，开仓只用核心盘。

[上期所](https://www.shfe.com.cn/publicnotice/notice/202612/t20261228_834672.html)、[能源中心](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834540.html)及[郑商所安排转载](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50588)显示 12 月 31 日晚无新夜盘。1 月 4 日上海 08:55 集合、09:00 日盘，21:00 起恢复的铜夜盘归 5 日。[ICE 假期](https://www.ice.com/publicdocs/futures/Christmas_And_New_Year_2026.pdf)及[布油合约表](https://www.ice.com/products/219/Brent-Crude-Oil-Futures)对应伦敦 3 日 23:00、北京 4 日 07:00。[CME 假期](https://www.cmegroup.com/trading-hours)配合[美气常规时段](https://www.schwab.com/node/22011)，芝加哥 3 日 17:00、北京 4 日 07:00 起观察 NGG27。若实际挂牌延后不提前套用参考价。

SC 一月仅 6 手成交，选二月观察。海外收盘相对中国日盘的新增涨幅有限，复市跳涨先压低买入余地。铜遇三月补涨会在仓单公布前失掉入场差，不能提前卖裸腿。

## 10. 未来24小时／7天事件

至 2 日 20:03，先看周末银及通航更新，不把关税正式生效计作第二次意外。4 日现货报价及仓单发布后，核新增社会货能否转单。若仓单仍减且升水走扩，二月拥挤可能加深。4–6 日每轮美国 6–10 日温度预测看北部偏暖覆盖，7 日核指数乘数窗口。油脂只等可核装运与替代需求，未取得可精确到小时的新增农业政策和企业检修公告。铜银样本期权本周不届满，期限风险来自假期耗时。

1 月 6 日 23:30 的[美国油品周报安排](https://www.eia.gov/petroleum/supply/weekly/schedule.php)，若原油转去库且开工也上升，供给压力比运输单因解释更可信。7 日 23:30 [美气库存](https://ir.eia.gov/ngs/ngs.html)，提库超过同期常态、较五年均值的盈余迅速缩小，才足以挑战市场正在交易的宽松。温和提库可能已反映，按【N7】限时离场。没有可核的一致预期，不把零变化当成预期。

**上期跟踪**　均按北京时间，未标日期为 1 月 4 日。[休市通知](https://www.shfe.com.cn/publicnotice/notice/202612/t20261228_834672.html)后没有新国内盘，以下复市条件全部未触发。仅保存原验证，首触未成、缺同步或到时即止，不推定成交或延长。

- [10:06 原案](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/cdef04d82740fd33104cf86cce85b7ec77c941bb/reports/2027/01/01/20270101T104214+0800_aea2937fd04694943c2a3a5814daae1d/commodities.md)的 E2 看 SC2702 多一手，09:00–09:05 首份足量同秒双边盘，开盘和卖一都在 566.9–570.1，三月布油买一至少 90.33。开盘越界、恢复正常通航或首报不符即止。风险已部分计价，降级。D3 烧碱 SH703 09:00–10:00 买一首达 1449，先到 1410 或 1460、仓单退至 52 以下含本数、同厂提价即撤。[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)仍为 382，维持观察。
- 同次 H2 仍只看 5 日 09:00–14:30，4 日仓单至少 5965、二三月铜开板后可卖差首达 2980，4 日开市起先见 1680 或 3520、一二月差高于 2490 即止。J2 看 [TA702 减 TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)，4 日开板后同秒可买差 86，任一封板、检修撤回或收盘截止。31 日 6334−6248=86 无法证明复市可买，维持受限。
- [08:37 原案](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T091005+0800_7f77b7959a209d8fb5dbb9c39c47c0c4/commodities.md)的 O1 看 SC2702C590，09:00–10:00 首次同秒期货在 573.8 与 590 之间、不含端点，期权卖一≤9.75、价差≤1.40。先见期货≤559.1 或≥590、官方停火或恢复正常通航即撤。假日耗时，维持降级。O1 未成并撤后才看 C1，上海一号对一月当日均升水已公布≤2400，13:30–14:55 同秒 98000≤二月铜<99700，CU2702P96000 卖≤1186、买>580、差≤40。先见标的≤96380、连续两根五分钟收≥99700 或升水>2400 即撤，仍受限。
- [08:03 原案](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T084301+0800_fbb2db962a1ca2fd84390e4b4b1640a3/commodities.md)的 X1 08:55 查通航，09:00–09:05 首报 SC2702 卖一足量 566.9–568，三月布油买一≥90、风险仍严重、成本≤600，失配撤。低价观察不变。P1 09:00–10:00 棕榈油 P2705 卖一减豆油 Y2705 买一首达 1305 即止，先≤1227 即撤，[31 日收差 1380](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)离条件仍远。
- [07:30 原案](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T080542+0800_dd8357d81181abc9aa0121640768c948/commodities.md)的 C4 空二多三铜，4–6 日日盘均升水首次报<2250、双腿开板、可卖差≥2370 且可买差<2980、同秒锁组，4 日 09:00 起含夜盘买差先≤1200 或≥2980、升水>3000 或 6 日 14:50 撤。三月触顶，仍降级。R2 菜粕 [RM703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)收 2127，日盘到 2135 只核已发仓单，先到 2108、2146 或 14:50 终止，不以零值推短缺。
- [12 月 31 日 07:44 的 N1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2026/12/31/20261231T131012+0800_23541d35c7fbaedfb5fda7fe384c6804/commodities.md)多两手 NI2702 空五手 SS2702。[收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/latest.json)钢减 0.08 倍镍为 13675−0.08×112710=4658.2，较[夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/night_session/latest.json)4844.2 缩窄。4–5 日仍看多批放行、船期和镍铁含税到港价，5 日 14:55 截止，缺成本实证不升级。

## 11. 最终行动四行

A. 继续空仓，接受错过【S7】对应的周末银价上移，溢价和回吐使提前持有不划算。

B. 【S7】仅在规定核心盘首触后试一股，若【C7】或【N7】先按卡片成立则只取先成者，不加仓。

C. 1 月 4 日看社会库存能否转成仓单，按【C7】分辨现货变松与交割短缺。

D. 回避单腿空铜和裸卖银波动，触板或跳空会让计划损失失真。

