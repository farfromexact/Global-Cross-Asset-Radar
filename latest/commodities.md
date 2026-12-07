# 商品 Radar｜铁矿需求转弱，近月原油仍有交付溢价

北京时间信息截点为 **2026 年 12 月 7 日 08:45**。商品仓固定提交 `2140d91098441a47f3d84ddcda998332fe2c7bcd`，GPT 入口固定提交 `d2876264a5652b480af23c917b30a71dc670328c`。最近完整日盘是 12 月 4 日，12 月 4 日晚至 5 日凌晨的夜盘归属 12 月 7 日交易日。外部原件于北京时间 12 月 7 日上午查阅，采用截点前已发布的版本。[本批交易日与快照](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/radar_manifest.json) · [GPT 商品入口](https://github.com/farfromexact/AI-prompt-repository/blob/d2876264a5652b480af23c917b30a71dc670328c/compiled/human_readable/commodities_radar.md)

## 1. 一句话结论

**继续空仓。** 钢厂铁水下降、港口矿石累库，等铁矿石 I2705 反弹至 658—662 元/吨后转弱，再考虑短空；若突破 664 或港存下降且铁水回升，撤销候选。[铁水与港存周报](https://cj.sina.com.cn/articles/view/2299163722/890a744a00102ittf?finpagefr=p_103) · [合约行情](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/market_state/part-007.json)

## 2. 数据质量与覆盖数表

| 资料与实际时点 | 实际覆盖 | 对本次判断的用途 |
|---|---|---|
| 12 月 4 日期货日盘 | 77 个不同品种按同月结算价比较，14 涨、57 跌、6 平。碳酸锂、硅铁、锰硅的代表合约变更 | 扫描黑色、有色及贵金属、能源化工、新能源、农产品与运价；五日表现取该准确月份的历史。[全品种初筛](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/radar_screen.json) · [逐品种原件](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/report/part-016.json) |
| 12 月 7 日所属夜盘 | 检查 806 个合约，518 个有成交，288 个未见夜盘成交，含无夜盘品种。最新价为已完成五分钟线末值，各品种结束时间不同 | 能比较前收、前结算和同会话两腿。夜盘持仓不可见。[会话口径与覆盖](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/night/part-001.json) |
| 12 月 4 日商品期权 | 64 个标的系列、466 条抽样合约，57 个系列可研究局部平值，10 个具备偏斜样本条件。约 81.5% 样本有 IV，93.8% 有双边报价 | 单期限研究用同一标的、到期与实际 Delta；盘口时间逐腿核对。样本不能识别全市场卖方仓位。[波动面](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/options_surface/part-001.json) · [原油样本盘口](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/options_INE_SC/part-001.json) |
| 独立实体资料 | 钢厂、港口调查于 12 月 4 日发布，美国原油库存截至 11 月 27 日，欧线结算运价截至 11 月 30 日，海事警报发表于 12 月 5—6 日 | 周度资料用于判断供需方向；境内可交割品级、当日现货成交和境外油品进口全成本未取得一致口径，不计算可交易基差或进口套利。 |

## 3. 商品仪表盘

跨板块下跌面较宽，但各链传导方向不同。表内为 12 月 4 日主力**结算价**，1 日、5 日均对同月前期结算，持仓变动单位为手。除注明外价格为元/吨。[全表与单位](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/radar_screen.json) · [品种明细一](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/report/part-017.json) · [品种明细二](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/report/part-018.json) · [品种明细三](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/report/part-019.json)

| 板块 | 品种、合约 | 结算价 | 1 日 / 5 日 | 单月持仓日变动 |
|---|---|---:|---:|---:|
| 黑色 | 铁矿石 I2705 | 656 | +0.31% / +3.14% | +28,486 |
| 黑色 | 螺纹钢 RB2705 | 3,059 | +0.20% / +0.99% | +62,369 |
| 能源 | 原油 SC2701 | 606.0 元/桶 | −2.71% / +1.35% | −1,917 |
| 能源 | 燃料油 FU2701 | 3,927 | −2.68% / −0.20% | −9,321 |
| 化工 | 甲醇 MA701 | 3,387 | +0.53% / +7.35% | −40,775 |
| 贵金属 | 黄金 AU2702 | 802.34 元/克 | +2.14% / +3.50% | −7,434 |
| 贵金属 | 白银 AG2702 | 10,827 元/千克 | +1.90% / +8.58% | −15,389 |
| 有色 | 铜 CU2701 | 93,110 | −1.06% / +1.40% | +6,738 |
| 新能源 | 碳酸锂 LC2705 | 84,500 | −3.67% / +3.10% | +6,085 |
| 农产品 | 豆粕 M2701 | 3,201 | −1.08% / +1.33% | −81,355 |
| 农产品 | 苹果 AP705 | 5,190 | −3.23% / −4.24% | +21,862 |
| 航运 | 集运指数（欧线）EC2701 | 3,376.5 点 | +0.63% / +4.25% | +674 |

贵金属和铜的夜盘修复程度强于铁矿。白银 10,920、黄金 807.78（5 日 02:30）、铜 94,200（5 日 01:00），分别较日收上涨 6.39%、3.00%、2.91%，较日结算仅涨 0.86%、0.68%、1.17%。铁矿 I2705 在 4 日 23:00 报 654.5，与日收持平、较结算低 0.23%。换月也会改变表观资金方向，碳酸锂五月增仓 6,085 手的同时，一月减 15,426 手，全月份合计减 9,711 手。苹果增仓下跌具有研究价值，但截至截点尚无可比产区成交与库存变化确认抛压来源；甲醇周涨幅同样不能单凭减仓解释。[白银夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/night/part-001.json) · [黄金](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/night/part-003.json) · [铜](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/night/part-006.json) · [铁矿](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/night/part-009.json) · [12 月 3 日逐月持仓](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/snapshots/2026-12-03.json) · [12 月 4 日逐月持仓](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/snapshots/2026-12-04.json)

## 4. 当前供需与合约定价的分歧

**铁矿石的分歧在于冬储能否抵消铁水减量。** Mysteel 12 月 4 日调查显示，247 家钢厂日均铁水 225.18 万吨，周减 2.03 万吨，盈利钢厂占比 9.52%；45 港进口矿库存 16,795.88 万吨，周增 24.57 万吨。同期厂内进口矿库存增 79 万吨至 8,685.96 万吨，日耗降 0.65 万吨至 277.03 万吨，可用天数增 0.36 天至 31.35 天。厂库与可用天数同时上升，意味着钢厂已有缓冲，短期采购需求可能放缓。但到港也有下降，港存仅增约 0.15%。东亚期货 12 月 4 日表列青岛港 PB 粉 651 元/湿吨，周涨 24 元；这一现货观察与钢厂减产方向相反。若到货继续不足，冬储会先推高近月报价；湿吨港口价未经品级、含水及交割费用换算，不直接减五月期价。[Mysteel 12 月 4 日自有账号发布的调查](https://cj.sina.com.cn/articles/view/2299163722/890a744a00102ittf?finpagefr=p_103) · [东亚期货 12 月 4 日周报，到港调查](https://www.eafutures.com/storage/file/20261204/28c6e1ddb947554b9f93545fc11ac01b.pdf#page=3)

市场已给五月折价。I2701 与 I2705 日盘收盘为 676、654.5 元/吨，价差 21.5；夜盘末值 675.5、654.5，价差仍有 21。五月单月增仓 28,486 手，一月减仓 22,947 手，全月份从 1,163,558 手升至 1,171,688 手，仅净增 8,130 手。近端的采购需求与向远月迁仓均能解释这组价格，不能据此认定 28,486 手新空。五月周涨 3.14% 才带来反弹失败后的潜在空头入场价；若不同口径港存都下降、铁水转升，应放弃。[铁矿日线](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/futures/part-006.json) · [同会话两腿](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/night/part-009.json) · [前日全月合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/snapshots/2026-12-03.json) · [当日全月合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/snapshots/2026-12-04.json)

**原油平价下跌，近月升水却扩大。** SC2701 和 SC2702 日收 600.6、592.7 元/桶，差 7.9；夜盘同在 02:30 报 595.6、583.6，差 12.0。两腿都跌，远月跌得更深，近月交货的相对价格实际上升。美国截至 11 月 27 日的商业原油库存增加约 330 万桶至 4.222 亿桶，战略原油库存减少约 300 万桶，两者合计仅增约 30 万桶。美国商业库存增加限制了当地短缺叙事，但未解决中国可交割资源的船期与贴水问题。[两月日价](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/futures/part-005.json) · [两月夜价](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/night/part-020.json) · [EIA 美国原油库存周表](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)

周末新增风险有明确发生地和时间。UKMTO 于 12 月 5、6 日分别通报富查伊拉以东、豪尔费坎以东有油轮受袭，后一艘遇袭时在锚地，均在上述国内夜盘之后。两起通报能证明船舶风险，尚不能量化停运和中国实际少到的桶数。路透 12 月 5 日查阅沙特阿美客户文件，一月亚洲 Arab Light 官价较 Oman/Dubai 均价贴水 8 美元/桶，较上月再降 1 美元。卖方愿意降价吸引采购，与航运、保险成本上升可以同时发生；这削弱了亚洲原油普遍短缺的解释。[路透查阅阿美客户文件，12 月 5 日 16:28 新加坡时间](https://www.businesstimes.com.sg/international/saudi-arabia-cuts-january-crude-prices-asia-decades-low-document-shows) 只有装船、到货实绩转弱且近月升水持续扩大，才提高短缺交易的优先级；若船期正常、升水回落，事件溢价可能衰减。[UKMTO 12 月 5 日通报](https://www.ukmto.org/-/media/ukmto/products/20261205-ukmto_warning_231-26.pdf) · [12 月 6 日通报](https://www.ukmto.org/-/media/ukmto/products/20261206-ukmto_warning_234-26.pdf)

## 5. 产业链图

| 产业链 | 从实体到定价 | 能改变判断的观察 |
|---|---|---|
| 铁矿 → 高炉 → 成材 | 低钢厂盈利占比限制复产意愿，减产使矿耗后移。港、厂库存同增，五月反弹缺少即时用量确认。短期到港下降仍可能令近月坚挺。 | 12 月 8 日看铁矿进口方向，再看同样本铁水、港存与厂内可用天数，终端钢材成交通常早于钢厂复产。[钢厂及港口调查](https://cj.sina.com.cn/articles/view/2299163722/890a744a00102ittf?finpagefr=p_103) |
| 中东装船 → 炼厂进料 → 成品油 | 周末船舶风险可能先提高运费、保险和近月交付成本。若船期照常，中期原油价格仍受商业库存和炼厂采购支配。SC 两月同跌而近端升水扩大，单卖近月同时押注全球需求转弱和本地船货改善。 | 同看船期、近月升水和新一周 EIA 的原油及产品库存，不以单条警报推炼厂断供。[同会话曲线](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/night/part-020.json) · [UKMTO](https://www.ukmto.org/-/media/ukmto/products/20261206-ukmto_warning_234-26.pdf) |
| 舱位投放 → 出口订舱 → 欧洲结算运价 | 上海航交所 11 月 30 日欧线结算运价 2,190.87 点，环比 −0.5%；12 月 4 日 SCFI 综合订舱指标 3,606.44 点，周涨 36.90 点。后者包括多条航线。EC2701 较最近欧线实收指数高约 54.12%，反映一月运价回升预期，但跨日期、跨结算窗口，无法锁定这一差额。 | 本周一欧线实收指数能否随订舱改善，以及后续船公司实际装载量；临时停航可以推高运价，即便货量平淡。[欧线实收](https://www.sse.net.cn/index/singleIndex?indexType=scfis) · [订舱综合指数](https://www.sse.net.cn/index/singleIndex?indexType=scfi) · [EC 合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/market_state/part-011.json) |
| 大豆产量与出口 → 到港压榨 → 豆粕饲用 | USDA 11 月 10 日将美国 2026/27 年度大豆期末库存预测下调 1,500 万蒲式耳至 3 亿，出口预测上调 2,500 万，压榨预测持平。美豆出口改善能先抬高进口成本，国内到货、压榨量及饲料需求决定豆粕能否兑现。M2701 日结 3,201、夜末 3,180 元/吨，海外旧预测对国内多头的支撑有限。 | 12 月 WASDE 确认出口与期末库存，再以国内压榨、库存和基差验证；临近一月的减仓也会加快流动性迁移。[USDA 11 月 WASDE](https://esmis.nal.usda.gov/sites/default/release-files/796142/wasde1126.pdf#page=2) · [豆粕日价](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/market_state/part-008.json) · [夜价](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/night/part-012.json) |

## 6. 统一机会榜

| 顺位、方案与方向 | 参考时间、价格、期限 | 逻辑 / 赔率 / 催化 / 定价 / 拥挤技术 | 总分与行动 |
|---|---|---|---|
| 1　条件卖出铁矿石 I2705，一手 | 12 月 4 日 23:00 末值 654.5 元/吨；仅评第 7 章触发后约 655 元/吨入场，1—5 个交易日 | 19 / 12 / 9 / 11 / 8 | **59/100**。现价不追，反弹受阻且现货未增强再做。 |
| 2　买 SC2701、卖 SC2702，1:1 | 12 月 5 日 02:30 两腿差 12.0 元/桶，观察 1—5 个交易日 | 近端相对抗跌，地缘消息支持关注；仓储、船货与持续时间证据不足，未建立成本后目标和两腿滑点范围 | 暂不评分。已经扩大的近月升水压缩安全边际。 |

铁矿短空只有**实体供需**一层独立支持。铁水、厂库与港存反映同一产业链；曲线和到港短缺反而构成反证，期权 IV 也不能确认方向。第一名的分数受一层证据的 59 分上限约束；反弹失败前，价格与技术条件还少一项。原油跨期的收益来自近月相对走强，周末同类船舶事件不能当作两份独立的供应中断证明。两种方案都可能受国际海运价格冲击，不宜视为互相对冲。[铁矿曲线](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/night/part-009.json) · [原油曲线](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/night/part-020.json)

## 7. 最多三张完整研究／交易卡

**铁矿石 I2705，先等反弹受阻。** 五月已较一月贴水 21 元/吨，且上周五夜盘最低触及 648 元/吨；现在低位追空，容易遇到到港下降引发的补库。选择五月是为了避开一月向现货靠拢及移仓的干扰。目标 636 取自 11 月 27 日同月结算；上周五日内高点 662 及此前 663.5 一带给出反证位置。658—662 是希望观察卖压的区域，655 才是用来核算损益的触发后参考价。[准确月份日线及历史](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/market_state/part-007.json) · [夜盘高低与末值](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/night/part-009.json)

| 条件 | 处理 |
|---|---|
| 入场 | 12 月 7—11 日，先反弹至 658—662，再回落至 654.5—655.5 元/吨；同日同一报价来源、相同品级与计价口径的青岛港 PB 粉未高于上周五基准、到货不足未进一步恶化，方考虑卖出一手。参考 655，实际成交须重算。直接跌破 648 则跳过。 |
| 风险与退出 | 664 元/吨为保护退出参考位，回补；若港存开始下降且铁水回升，提前退出。目标 636，最迟 12 月 11 日日盘收盘前平仓，不展期、不进入交割。 |
| 单位与成本 | 一手 100 吨、最小变动 0.5 元/吨。假设往返手续费与滑点合计 1.5 元/吨，即 150 元/手。假设 12 月 7 日开仓，以前一交易日结算 656 元/吨示意，保证金率 8%／12% 分别占用 5,248／7,872 元；若延后开仓，按届时前结算及交易所、期货公司的当日标准、费用重算。[交易所合约文本](https://np-newsimg.dfcfw.com/download/A2_cms_f_20260313161330300337?abc157.pdf=&direct=1#page=1) · [交易所保证金与限幅通知转载](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50398) |

盈亏平衡为 653.5 元/吨。触发后若先到 636，扣成本盈利 **1,750 元/手**；若横盘至期末在 655 退出，亏 **150 元**；若先在 664 成功止损，亏 **1,050 元**，第一目标收益风险比约 1.67。隔夜消息或政策突变可令止损跳价，假设成交于 680，亏损扩大至 2,650 元。以 656 为上次结算、6% 为首日演示限幅，若封涨停无法平仓，当日理论浮亏含成本约 4,186 元/手（未取整至最小价位）。如连续出现同向单边市，交易所可扩大后续交易日限幅并上调保证金，第二天可能继续无法回补，并产生追加保证金义务；两日损失会进一步扩大，以上述首日限幅连续推算会低估风险。不开仓在这五天的交易损益为零，代价是可能错过下跌。

同一方向可买 I2705-P-660，一手对应 100 吨，4 月 20 日到期。12 月 4 日 14:50 的卖一为 32 元/吨，期权对短促下跌的敏感度仅约半手期货。假设按该报价买入，至 12 月 11 日余 130 天，用零利率 Black-76 近似美式合约，按“标的 636/655/664，IV 22%/18%/16%”估算，再扣 1.5 元/吨往返摩擦，每手约 **+1,376/−277/−1,024 元**。这是不同路径的模型值，实际须按实时卖一与退出买一重算；远期时间价值较高，当前更愿意等期货入场条件。期权最大权利金支出为 3,200 元/手，另计费用。[看跌报价、到期和行权方式](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/options_DCE_I/part-001.json)

## 8. 商品期权专项

**原油已有较贵的事件保险。** 12 月 4 日 SC2701 的 610 行权价认购、认沽 IV 为 49.47%、46.50%，均值 47.99%，同期标的近 20 日实际波动率为 37.95%。650 认购 Delta 0.2053、IV 53.54%，570 认沽 Delta −0.2604、IV 51.41%，均落在绝对 Delta 0.25±0.05 范围内，认购比认沽贵 2.13 个波动点。到期为 12 月 15 日；单期限和日终快照不足以确定整条曲面或周一价格。[原油期权逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/options_INE_SC/part-001.json) · [日终曲面](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/options_surface/part-001.json) · [标的历史](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/market_state/part-012.json)

以 SC2701C610 和 SC2701P610 各买一手为例，周五 14:59:53、14:59:55 两腿买一分别为 15.05、25.10 元/桶，卖一分别为 16.20、27.25，买卖盘各只有一手，两份快照相隔约 2.5 秒。合成买卖报价为 40.15／43.45 元/桶，3.30 元价差仅供测算，无法确认两腿能同时成交。若能按该成本成交、往返再耗 1 元/桶，到期盈亏平衡为 565.55、654.45。若 12 月 11 日提前退出，剩余 4 天，以零利率 Black-76 近似，两腿合计的每桶净损益在“标的 575、IV 55%”约 −4.05 元，在“610、35%”约 −26.62 元，在“645、55%”约 −3.07 元，在“685、80%”才约 +34.65 元。两腿均按同一情景重估，忽略美式提前行权溢价；假设的额外 1 元/桶摩擦低于周五合成买卖价差 3.30 元/桶，尤其是在提前平仓或周末事件后，实际退出成本可能明显更高。看对大幅波动仍可能抵不过已付权利金，反过来卖跨又直接承担周末跳空及流动性收缩。[逐腿报价、时间与合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/options_INE_SC/part-001.json)

铁矿 I2705 的 660 平值 IV 约 19.01%，近 20 日实际波动率 15.29%；四条样本中 610 看跌虽接近 25 Delta，IV 缺失，不能给出可比偏斜。豆粕 M2701 的 3,200 认购／认沽 IV 均值约 12.60%，历史实际波动 13.18%；12 月 16 日到期覆盖 WASDE，但 12 月 4 日 14:59:56 两腿卖一共 60.5 元/吨，单靠 0.58 个波动点的历史差值无法证明报告日能赚回成本。[铁矿样本](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/options_DCE_I/part-001.json) · [豆粕样本](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/options_DCE_M/part-001.json) · [豆粕标的](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/market_state/part-008.json)

## 9. 下一合法交易窗口风险地图

12 月 7 日周一 09:00 起观察铁矿、原油与运价日盘。夜盘末值对市场的代表性差异很大：铁矿到 23:00 为止，境内原油到次日 02:30；集运指数没有夜盘，只能从周五日盘跨越整个周末。上周五海外布伦特与 WTI 期货分别结算于 91.63、83.15 美元/桶，之后发生的两起油轮事故会在新的窗口重新进入价格。按 ICE 布伦特和 CME WTI 交易时段，周一北京时间 07:00 国际油市已开。汇通财经 07:13 发布的早盘报道给出美原油约 83.05 美元/桶，未列交割月和成交时刻；这个价格不能验证与周五完全同合约的变幅，只提示当时尚未见大幅跳升。亚洲一月官价又有下调，国内不能只按船舶事故推演跳空。缺少同步、同品质及到岸成本对齐的报价，无法给出 SC 开盘目标。[ICE 时段](https://www.ice.com/products/219/Brent-Crude-Oil-Futures) · [CME WTI 时段](https://www.cmegroup.com/education/courses/event-contracts-underlying-markets/wti-overview) · [汇通财经早盘报道原件](https://www.fx678.com/C/20261206/202612062018022467.html) 先看一、二月同场报价是否仍保留 12 元升水，再区别原油整体跳价和单纯近月跳价。[国内夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/2140d91098441a47f3d84ddcda998332fe2c7bcd/data/chat/night/part-020.json) · [路透 12 月 4 日收市报道](https://www.investing.com/news/commodities-news/oil-inches-up-after-more-than-2-drop-investors-eye-middle-east-disruptions-5065931) · [周末后发警报](https://www.ukmto.org/-/media/ukmto/products/20261206-ukmto_warning_234-26.pdf)

## 10. 未来24小时／7天事件

| 北京时间 | 品种与决定性观察 |
|---|---|
| 12 月 7 日日盘；通常 15:05 | 盘中复核港口可比矿现货；收盘后上海航交所发布周一欧线实收指数。欧线若仍走弱，一月期货要求的运价回升更难兑现；若实收持续上行，期货的高溢价有更多实体依据。[上期所发布时点说明](https://www.shfe.com.cn/upload/20231215/1702606923969.pdf#page=1) |
| 12 月 8 日 | 中国海关计划公布 11 月进出口。矿石、大豆、原油进口需结合连续几个月和港库判断采购节奏；首批信息未列品种数量时，等商品量值表。分钟未确认。[海关公告转载](https://www.mofcom.gov.cn/zcfb/zgdwjjmywg/art/2026/art_f1be0183462142a28dbd9fd727220e3e.html) · [附表日期](https://www.yntw.com/2026/03/37321.html) |
| 12 月 9 日 23:30；12 月 10 日凌晨 | EIA 周报看商业原油、战略库存与成品油方向；联储议息影响美元与贵金属。美国库存增加且 SC 近月升水扩大，仍可由两地库存分布不同解释。[EIA 时间表](https://www.eia.gov/petroleum/supply/weekly/) · [联储会议日历](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) |
| 12 月 11 日 01:00 及当日日盘 | USDA 发布 12 月 WASDE，对照 11 月的 3 亿蒲式耳美国大豆期末库存；周末前看同口径铁水、港存及到港。本期铁矿方案于当日日盘结束前退出，即便新一期调查延迟发布。[美国重要经济指标发布表](https://www.whitehouse.gov/wp-content/uploads/2025/09/pfei_schedule_release_dates_cy2026.pdf) · [上期 USDA 基准](https://esmis.nal.usda.gov/sites/default/release-files/796142/wasde1126.pdf#page=2) |

## 11. 最终行动四行

A. **继续空仓**，铁水走弱支持铁矿短空线索，但五月已比一月便宜 21 元/吨。

B. **条件候选为卖 I2705**，按第 7 章等反弹失败、现货同向验证后再考虑入场，优先守住 664 的失效条件。

C. **继续观察 SC2701 与 SC2702 的近月升水**，等实际船期及 12 月 9 日库存提供新证据。

D. **回避追空 SC2701 或裸卖其 610 跨式**，周末油轮遇袭后的跳空和临近到期的损益对标的价格高度敏感。
