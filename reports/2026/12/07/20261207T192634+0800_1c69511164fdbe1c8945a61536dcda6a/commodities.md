# 商品 Radar｜欧线一月合约要求多快的运价上涨？

**北京时间信息截点：2026 年 12 月 7 日 19:09。** 中国期货取 12 月 7 日 15:00 前的日盘及随后公布的正式结算。上海航交所运价指数、船公司公告及海外盘中观察分别注明时间。商品资料锁定 China-Commodities-Engine `a12b4155b496adfae1853a6dfb355d00fd82d8bd`，GPT 入口锁定 `d2876264a5652b480af23c917b30a71dc670328c`。[本批清单](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/radar_manifest.json) · [GPT 商品规则](https://github.com/farfromexact/AI-prompt-repository/blob/d2876264a5652b480af23c917b30a71dc670328c/compiled/human_readable/commodities_radar.md)

## 1. 一句话结论

**继续空仓。** 欧线一月合约 EC2701 收 3,277 点，要求旺季实收运价明显提速。等下一期运价与实际航次同时验证再考虑做空。若抢运加速或船公司恢复绕航，撤销候选。[欧线期货](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/futures/part-004.json) · [上海航交所实收运价](https://www.sse.net.cn/index/singleIndex?indexType=scfis) · [马士基船期](https://www.maersk.com/news/articles/2026/12/03/maersk-asia-pacific-market-update-december)

## 2. 数据质量与覆盖数表

| 资料与观测区间 | 实际能回答的问题 |
|---|---|
| 12 月 7 日日盘，77 个品种、806 个挂牌合约 | 同一准确月份按结算对前结算比较，17 涨、55 跌、5 平。短纤、玉米更换代表月份，多日收益仍锁定当期合约。结算与最后成交可给出不同方向，原油尤其明显。[全表](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/radar_screen.json) · [日线合约与统计](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/futures/part-001.json) |
| 最近已完成的夜盘为 12 月 4 日晚至 5 日凌晨，归属 12 月 7 日 | 检查 806 个合约，518 个有成交、288 个未见夜盘成交（含无夜盘品种）。最后已完成五分钟线可与之后的周一日收比较。今晚 21:00 起的会话归下一个交易日，截点时尚未发生。[会话与覆盖](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/night/part-001.json) |
| 12 月 7 日期权，64 个标的系列、470 份合约 | 370 份有 IV、428 份有双边报价；58 个系列可分析局部平值，16 个有偏斜样本。单一到期、抽样行权价和非同步盘口限制整条曲面与退出价推算。[覆盖](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/options_quality/part-001.json) · [分系列质量](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/options_surface/part-001.json) |
| 另行核读的产业与海外资料 | 实收运价为 12 月 7 日公布的上周离港样本，冷库苹果库存截至 12 月 4 日，马士基调线安排于 12 月 3 日公布。油价采用 12 月 7 日 16:55 可核海外报价，报告撰写时只采用 19:09 前已公开的信息。[指数口径](https://www.sse.net.cn/index/singleIndex?indexType=scfis) · [东亚期货周报](https://www.eafutures.com/storage/file/20261207/07d08bbce8542597c160e59a8c35a14f.pdf#page=2) · [船期](https://www.maersk.com/news/articles/2026/12/03/maersk-asia-pacific-market-update-december) · [路透盘中报价](https://new.streetinsider.com/Reuters/Oil%2Brises%2Balmost%2B2%25%2Bon%2Bsupply%2Bconcerns,%2Btanker%2Battacks/27441148.html) |

## 3. 商品仪表盘

表内顺序为 **12 月 7 日日收／日结算**。日、五日变化均取同月结算价，持仓变化是单月合约较周五的手数。除另注外价格为元/吨。[同合约日与五日表现](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/radar_screen.json) · [逐月期货原件](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/futures/index.json)

| 板块与品种 | 代表月份 | 收盘／结算 | 1 日／5 日结算变化 | 单月增减仓 |
|---|---|---:|---:|---:|
| 农产·苹果 | AP705 | 4,890／4,999 | −3.68%／−7.44% | +38,113 |
| 农产·棕榈油 | P2705 | 8,907／8,918 | +0.34%／+0.15% | +45,066 |
| 黑色·焦煤 | JM2701 | 1,486.5／1,484.5 | −2.17%／−1.69% | −24,201 |
| 黑色·铁矿 | I2705 | 649／650.5 | −0.84%／+1.09% | +31,316 |
| 建材·玻璃 | FG701 | 856／861 | −2.05%／−3.15% | +12,258 |
| 能源·原油 | SC2701 | 603.4／593.0 元/桶 | −2.15%／+0.47% | −1,991 |
| 航运·集运欧线 | EC2701 | 3,277／3,312 点 | −1.91%／+4.05% | +187 |
| 化工·天然橡胶 | RU2705 | 19,945／19,580 | +1.03%／+2.92% | +29,948 |
| 贵金属·铂 | PT2702 | 339.90／339.40 元/克 | +4.14%／+4.14% | +191 |
| 贵金属·钯 | PD2702 | 235.60／234.95 元/克 | +3.41%／+9.92% | +64 |
| 有色·铜 | CU2701 | 93,580／93,390 | +0.30%／+1.09% | −714 |
| 新能源·碳酸锂 | LC2705 | 83,260／83,700 | −0.95%／+1.92% | +9,371 |

最集中的增仓下跌出现在苹果。五月收盘对周五 5,165 下跌 5.32%，全月份总持仓从 246,514 增至 287,798 手，净增 41,284 手中有 38,113 手在五月，约占 92%；一月仅减仓 1,827 手，单纯的近远月移仓解释不了净新增。橡胶方向相反，五月结算上涨，天然橡胶全月份总持仓净增 28,724 手；五月增仓 29,948 手、一月减 4,272 手，同样不能据此辨认新开的是哪一侧。铂、钯均上涨，但铂的二十日同月结算仍跌 10.26%，仅以周一大涨判断新一轮长期短缺容易高估确定性。[12 月 4 日逐月持仓](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/snapshots/2026-12-04.json) · [苹果](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/futures/part-008.json) · [天然橡胶](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/futures/part-003.json) · [铂同月历史](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/market_state/part-011.json)

## 4. 当前供需与合约定价的分歧

**欧线的一月高价需要实际收取的运费在今后一个多月持续上台阶。** 周一 15:00，十二月、一月、三月合约分别收 2,864.5、3,277、1,876 点。15:05 后公布的本期上海出口集装箱结算运价指数欧洲线为 2,268.80 点，周涨 3.6%。一月比最新指数高 1,008.2 点、约 44.44%，比十二月合约高 14.40%；一月与三月收盘差 1,401 点，较周五又扩大 57 点。十二月到次年一月上行、到三月大幅回落的形状更像春节前后舱位分布不均衡，并未指向所有交货月都缺舱。周一七个挂牌月合计增仓 424 手，一月增 187、三月增 328，持仓方向需用实际成交与舱位资料验证。[当日各月](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/futures/part-004.json) · [周五各月](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/snapshots/2026-12-04.json) · [上海航交所 12 月 7 日数据](https://www.sse.net.cn/index/singleIndex?indexType=scfis) · [15:06 已发布](https://finance.eastmoney.com/a/202612073948861493.html)

按标准规则，一月合约用最后交易日及前两个指数发布日的算术均值现金交割。按通常周一发布、没有特别调整推算，对应 1 月 11、18、25 日，即距离本次指数 5、6、7 周。假设从 2,268.80 开始，各周均按相同速率增长，三次观察的平均值如下。实际路径可以先跳涨后横盘。本表用于量化一月收盘所需的增长尺度，含风险溢价的期货价格不能单独给出市场预期或概率。[交易所交割细则第 218 条](https://www.shfe.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html) · [最后交易日](https://www.shfe.com.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html)

| 假设周增幅 | 一月三次结算指数的示意均值 |
|---:|---:|
| +2.0% | 2,555 点 |
| +3.6%（延续本周已公布的涨幅） | 2,806 点 |
| +6.30% | 3,277 点 |
| +8.0% | 3,607 点 |

同样计算，按[上海航交所 2026 发布日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)，十二月合约对应 12 月 14、21、28 日三次，2,864.5 点需要约 **12.12%** 的恒定周增幅，比一月的 6.30% 更陡。空十二月表面更有价差，却只有 256 手当日成交且接近结算窗，单周跳涨就会显著改变空头风险。一月成交 20,997 手，在可验证性与可退出性上更适合这一研究。[分合约成交与收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/futures/part-004.json)

供应面的制约来自马士基 12 月 3 日更新的三条亚欧航线。计划首班自宁波 12 月 4 日、上海 12 月 20 日及 1 月 14 日分段恢复苏伊士通行。缩短绕航航程允许在相同船舶数下增加有效班次；公告写的是计划首航，尚不足以证明航次已经通过运河，也无法证明节省下来的舱位都投入这条航线。相反，马士基同时公告，12 月 14 日起调整远东至北欧**拼箱**旺季附加费。集中备货、减班、港口拥堵或安全事件足以使一月实际运价一次性跳高。这里将附加费视为船公司执行提价的意愿，无法把一项拼箱价直接换算为整箱指数点位。[马士基 12 月 3 日调线安排](https://www.maersk.com/news/articles/2026/12/03/maersk-asia-pacific-market-update-december) · [12 月 1 日公布的附加费](https://www.maersk.com/news/articles/2026/12/01/far-east-asia-europe-lcl-pss-update)

**苹果的货多与优果能交多少，是两个期限不同的问题。** 东亚期货 12 月 6 日周报援引钢联同样本数据，12 月 4 日全国冷库库存为 980.29 万吨，周减 3.19 万吨，同比高 216.78 万吨；洛川产区报价 3.2 元/斤连续六周持平。今天 AP701、AP705 收 5,723、4,890 元/吨，一月升水五月 833 元/吨，周五为 801 元/吨。冷库总量支持后季卖压，近期交割等级、果径、仓单成本及旺季备货却可能先支撑优果。产区报价涉及地区、品质与上周采样，不能将其与五月的差额直接锁为套利利润。此时追空五月，已经在低于一月 833 元的位置卖出，等待新一周发货量和同等级产区成交松动更合算。[库存、价格与规格边界](https://www.eafutures.com/storage/file/20261207/07d08bbce8542597c160e59a8c35a14f.pdf#page=2) · [今日苹果准确月份](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/futures/part-008.json)

## 5. 产业链图

| 链条 | 传到哪里、何时会逆转 |
|---|---|
| 航道可用性 → 航程和有效舱位 → 实收箱价 → 船公司营业利润 | 马士基 2026 年第三季海运板块平均实收价 3,287 美元/40 英尺等值箱（去年同期 2,244），装载量同比 −0.8%。海运收入约由 92 亿升至 126 亿美元，营业利润由 5.67 亿升至约 26 亿美元。燃油均价 +49%，消耗量 −6.3%，运力效率改善缓冲部分燃油压力。若复航既省油又释放舱位，船公司利润取决于降本能否覆盖运价下滑。欧线指数只覆盖特定航线，无法直接推全年集团自由现金流。[马士基 11 月 5 日三季报第 9–10 页](https://investor.maersk.com/static-files/d2b58e5f-0772-4ec3-8a62-49533c45d4d1#page=9) |
| 入库数量 → 分级损耗 → 春节前销量 → 春后库存价值 | 11 月 20 日至 12 月 4 日冷库库存仅减 9.34 万吨。若节前采购带动普通果走量，五月的折价有望收窄；若出库集中在优质果，库内剩货品质下降，五月可继续弱于一月。下一步优先看同样本出库绝对量及分等级采购价。[苹果原始周报](https://www.eafutures.com/storage/file/20261207/07d08bbce8542597c160e59a8c35a14f.pdf#page=2) |
| 中东装船地点 → 海运保险与船期 → 中国可交付原油 | 路透查阅文件显示，沙特下调一月面向亚洲的销售价，同时伊拉克 SOMO 收窄十二月在阿曼苏哈尔及阿联酋富查伊拉海域船对船装运的巴士拉原油折扣。交货点与月份不同，能在海峡以外接货的近期供应具有相对价值。若实际装船并未减少，风险溢价仍可能退去；原油油轮风险与欧线集装箱船的苏伊士路线分别核实。[12 月 7 日路透报道及其核读的报价文件](https://new.streetinsider.com/Reuters/Oil%2Brises%2Balmost%2B2%25%2Bon%2Bsupply%2Bconcerns,%2Btanker%2Battacks/27441148.html) |
| 矿山与回收 → 库存缓冲 → 铂的工业与投资需求 | WPIC 11 月 18 日报告对 2026 年预测为盈余 46.8 万盎司，比前次预测多 20.3 万盎司；2027 年初步估计转为短缺 27.9 万盎司。2026 年投资需求下修是当年盈余扩大的主要原因。国内二月铂大涨可以反映市场提前交易明年预期，却仍需近月实物价格或交割库存印证供给是否立即紧张。[WPIC 原始季度报告](https://platinuminvestment.com/files/841343/WPIC_Platinum_Quarterly_Q3_2026.pdf#page=1) · [本期铂合约](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/market_state/part-011.json) |

## 6. 统一机会榜

| 顺位、合约与方向 | 报价、持有期和行动 | 逻辑 /25 | 赔率 /25 | 催化 /20 | 价格与期限 /15 | 拥挤技术 /15 | 总分 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1．条件卖出一手欧线 EC2701 | 12 月 7 日日收 3,277；只评下期运价及航次条件满足后、卖价至少 3,270 的方案，最多五个交易日。目前空仓 | 20 | 15 | 12 | 10 | 9 | **66/100** |

一月与现行及相邻月份的定价、船公司的运力部署计划提供两组支持。模型里的 6.30% 是同一组价格的重述；不另给一层。单周实收已上涨，春节抢运及提价会改善多头情景，现价缺少推翻旺季判断的独立证据。两组证据的分数上限为 69，66 是条件方案的研究优先级。苹果空头与铂多头均已有显著的单日价格调整，原油跨月尚缺实际到货量确认；本期没有达到相同标准的第二项新仓。

## 7. 最多三张完整研究／交易卡

**EC2701 短空。** 研究收益来自市场下调一月实收运价增幅。要承担一个星期的跳空风险，需要既看到实际涨价速度跟不上，也看到船期安排仍在落实。直接等价差收敛至今日 2,268.80 没有合约依据。

| 项目 | 条件与单位 |
|---|---|
| 行情及确认 | 周一日收 3,277，当日区间 3,233.5–3,399，结算 3,312。12 月 14 日发布的欧线指数须不高于 **2,350**（较本期升不超过约 3.58%），并由承运人公告或可核船舶记录确认AE2 首班 Mary Maersk（650W）确已起航、未重新改绕好望角。任一条件未满足，继续空仓。 |
| 实际入场 | 仅在 12 月 15 或 16 日日盘，确认后的可卖价仍在 **3,270–3,320** 且预估全部费用与滑点不超过 10 点时，考虑卖出一手。价格已跌穿区间则跳过；冲破 3,399 或船公司实质撤回苏伊士计划则取消。 |
| 退出 | 单腿空头，3,400 为失效退出参考（略高于当日高点），3,090 为首个全部回补目标（接近 11 月 24 日同月结算 3,089）。最多持有五个交易日，含建仓当日。重要航次改绕、指数加速或异常限仓时提前退出，不持至交割。 |
| 资金 | 每点 50 元/手，最小变动 0.5 点；若成交于 3,270，名义敞口为 163,500 元。海证期货 12 月 4 日结算起的参数表列该月交易所保证金 17%、其客户 25%；中信期货 12 月 7 日客户口径为 33%、限幅 15%。按本日结算 3,312 演示，三档分别为 28,152、41,400、54,648 元。实际开仓时按届时结算基准和适用标准重算。[海证公告](https://m.hicend.com.cn/h5/CommonArticleDetail/16342) · [中信公告](https://www.citicf.com/e-futures/content/000205/827337) |

按能源中心新上市合约一般交易费率示意，开仓与平昨各收成交额万分之六，平今为万分之十二。按往返均价 3,270，两次交易所费用隔夜约 196.20 元、当日往返约 294.30 元；500 元总成本预算对应另留约 304 元或 206 元给期货公司加收和滑点，超预算跳过，开仓前复核届时适用费率。[交易所费率通知](https://www.bocifco.com/newsinfo.aspx?cid=3&id=49236)

按最低可接受价 3,270 成交、往返全部摩擦 10 点（500 元/手）测算，盈亏平衡回补价 **3,260**。如先跌至 3,090，获利 **8,500 元/手**；持有期末平收 3,270，亏 **500 元**；若能在 3,400 买回，亏 **7,000 元**。若停航突发导致在 3,600 才买回，亏 **17,000 元**。按 3,312 为前结算演示，一次跳涨 15% 会到约 3,809 点，按同一成本亏约 **2.75 万元/手**；连续单边市还可能提高限幅和保证金，连续无法平仓时损失会大于该数。第一目标与计划退出的净收益风险比约 1.21，空仓等待新一周指数很有价值。[期货行情](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/futures/part-004.json) · [同月历史](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/market_state/part-011.json) · [交易所合约](https://www.shfe.com.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html) · [期货公司当日参数](https://www.citicf.com/e-futures/content/000205/827337)

同一观点也可卖一月、买三月各一手，周一收盘参考价差 1,401 点。它押注两个月份的相对运价，能部分抵消共同的船运风险，也会增加淡季运力释放的敞口。例如按周一收盘计算，一月跌至 3,090 而三月跌至 1,600，单卖一月毛利 9,350 元，1∶1 价差反而毛亏 4,450 元，另付两腿摩擦。持有期内没有强制价差回到某一水平的机制，现阶段单腿表达更干净。放弃开仓的五日交易损益为零，代价是错过运价溢价迅速消退。

## 8. 商品期权专项

**原油 590 跨式的成本已经覆盖了相当大的价格变动。** SC2701 日结 593.0、日收 603.4。按结算附近的 590 行权价，12 月 15 日到期的认购和认沽 IV 分别 46.55%、46.68%，均值 46.62%，标的 20 日结算收益年化实际波动 38.59%。对应 630C 的 Delta +0.2938 虽在 0.25±0.05 内，近侧 560P 的 Delta −0.169、590P 的 −0.366 均不在容差，不报告该组 25 Delta 风险逆转。[SC 逐腿数据](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/options_INE_SC/part-001.json) · [标的历史波动](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/market_state/part-012.json)

日终 SC2701C590 买一/卖一 24.95/27.20（14:59:26），P590 为 11.15/12.25（14:59:56）。合成买卖 36.10/39.45 元/桶，两腿卖一量均一手，间隔 30 秒。若按挂卖价总价买入，含额外退出摩擦及费用假设 2 元/桶，到期的情景盈亏平衡为 **548.55、631.45**；入场净权利金为 39.45 元/桶，一组各一手、对应 1,000 桶，权利金合计 39,450 元。报价之间已有 3.35 元/桶差距，实盘退出摩擦可能超过假设。[两腿盘口](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/options_INE_SC/part-001.json) · [合约单位与期权标的](https://www.shfe.com.cn/products/option/energyandchemical/sc_o/)

若 12 月 11 日退出、剩 4 个日历日，以零利率 Black–76 分别重估两腿，作为美式期权的欧式近似。下列每桶损益均扣 39.45 的入场成本和 2 元退出摩擦；真实美式价值、波动率曲面与盘口会不同。

| 12 月 11 日标的／两腿 IV 情景 | 两腿总估值（元/桶） | 提前退出净损益（元/桶） |
|---|---:|---:|
| 555／60%（下跌、波动上升） | 41.29 | −0.16 |
| 600／38%（横盘附近、波动回落） | 20.54 | −20.91 |
| 645／55%（上行并放大波动） | 56.86 | +15.41 |
| 680／75%（极端跳涨） | 91.39 | +49.94 |

即使下跌至 555、隐波升至 60%，提前退出仍接近盈亏平衡。直接裸卖又承担超出预设退出价的尾部。铂 PT2702 在 340 行权价的认购／认沽 IV 为 47.25%／46.61%，均值 46.93%，对照标的历史波动 43.91%；1 月 8 日到期的 372C 虽贴近 25 Delta，却缺有效 IV，不能用缺项判断上翼便宜。苹果 AP705 的 5,000C／P 均值 IV 为 32.34%，对照历史实际波动 30.17%，3 月 29 日才到期。保护性看跌需要支付数月时间价值，若只是交易下一周的冷库出货，事件与期限并不匹配。[铂逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/options_GFEX_PT/part-001.json) · [苹果逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/options_CZCE_AP/part-001.json) · [苹果同月历史](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/market_state/part-001.json)

## 9. 下一合法交易窗口风险地图

最近完成的 **12 月 7 日日盘**已经吸收了周末风险。SC2701／SC2702 在周五日收 600.6／592.7、周五夜末 595.6／583.6、周一日收 603.4／591.9 元/桶，近端升水按时序为 7.9、12.0、11.5。周一结算则是 593.0／584.7，结算价差 8.3。单看一月结算跌 2.15%，会漏掉周一收盘已高于周五日收约 0.47%。一月持仓减 1,991 手、二月增 1,429 手，全月份净减 818 手，近端升水尚在，不能把单月减仓等同于看空资金撤出。[周五日线](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/snapshots/2026-12-04.json) · [周五夜末时间戳](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/night/part-020.json) · [周一日线](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/futures/part-005.json)

**国内收盘后**又有海外价格确认。北京时间 16:55 的路透行情为布伦特 93.29、WTI 84.67 美元/桶，各较前收升约 1.8%。报道所引十一月中东装船量初值超过战前八成，但十二月局部装载受阻仍可能影响近期船货。海外报价与 15:00 的国内合约不同步，原油等级、装运地和汇率也不同。今晚 21:00 的 SC 先承担重新定价，不由美元价格机械换算开盘目标。天然橡胶同样可在晚间交易，EC 和苹果没有夜盘，其下一个窗口是 **12 月 8 日 09:00**；一旦欧洲航道消息在夜间改变，EC 的跳空风险将集中到次日开盘。[路透 16:55 报价](https://new.streetinsider.com/Reuters/Oil%2Brises%2Balmost%2B2%25%2Bon%2Bsupply%2Bconcerns,%2Btanker%2Battacks/27441148.html) · [EC 交易时间](https://www.shfe.com.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html) · [国内夜盘样本范围](https://github.com/farfromexact/China-Commodities-Engine/blob/a12b4155b496adfae1853a6dfb355d00fd82d8bd/data/chat/night/part-001.json)

## 10. 未来24小时／7天事件

| 北京时间 | 对持仓有意义的意外 |
|---|---|
| 12 月 7 日 21:00 及随后夜间 | 原油现货装船取消、关键航道管制或船公司撤回具体航次，才显著增加近端供货风险。只有海外价格上涨而境内月差持平，更像风险溢价上行，尚无新增到货损失证据。[海外供给观察](https://new.streetinsider.com/Reuters/Oil%2Brises%2Balmost%2B2%25%2Bon%2Bsupply%2Bconcerns,%2Btanker%2Battacks/27441148.html) |
| 12 月 8 日，中国海关月度初值 | 看出口总额和分市场、分商品后续量值，辅证节前货量。全年日历可核到日，细项可能晚于新闻初值。出口金额混合量价与运输方式，不足以单独代替上海—欧洲实际离港或实收价格。[海关总署公布日历](https://www.mofcom.gov.cn/zcfb/zgdwjjmywg/art/2026/art_f1be0183462142a28dbd9fd727220e3e.html) |
| 12 月 9 日 23:30，美国原油周报；12 月 10 日 03:00，联储决议 | 原油库存与炼厂投入用于判断北美库存在需求与进口之间如何变动，再单独跟踪中东装船。联储会议的利率、美元反应可检验铂的金融需求，不能推导矿山当天增减产。[EIA 发布时间](https://www.eia.gov/petroleum/supply/weekly/schedule.php) · [联储日历](https://www.federalreserve.gov/newsevents/2026-December.htm) |
| 至 12 月 14 日周一 15:05，欧线实收指数及承运人更新 | 这是 EC 首个完整验证窗口。若实收继续以约 3.6% 或更低速率增长，且承运人落实转线，条件方案保留；若运价跳升并伴随停航，撤销。12 月 14 日生效的拼箱收费传至实收指数可能有滞后。[上海航交所](https://www.sse.net.cn/index/singleIndex?indexType=scfis) · [船期安排](https://www.maersk.com/news/articles/2026/12/03/maersk-asia-pacific-market-update-december) · [附加费生效日](https://www.maersk.com/news/articles/2026/12/01/far-east-asia-europe-lcl-pss-update) |

## 11. 最终行动四行

A. **继续空仓，暂缓卖出 EC2701。** 欧线一月高于最近实收指数约 44%，但旺季涨价已开始兑现，此时提前卖出要承担提价与单边跳空。

B. **条件候选为卖出 EC2701。** 等 12 月 14 日的实收指数和航次核验，后续实际入场、价格下限及撤销条件按第 7 章。

C. **继续观察 SC2701／2702 的同场升水。** 比较今晚月差与 11.5 元/桶的周一日收，再查实际船货能否解释变化。

D. **回避追空 AP705、追高 PT2702 和裸卖原油 590 跨式。** 苹果已深度折价，铂有跨年度供需反转风险，原油期权面临航运事件和临近到期的跳空。
