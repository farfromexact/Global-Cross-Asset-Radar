# 商品 Radar｜供给扰动与仓位收缩并存，等待实物确认

- 信息截点：2026-12-04 19:28（北京时间）。
- Prompt：AI-prompt-repository v17，commit a15b61b2a822b4c40bc59bac3f87ea405923201b。
- 商品数据：China-Commodities-Engine commit dbc4f57cf5a15c19c4b413711d94963c92ea0dfa。
- 前序商品报告：[2026-12-04 17:13正文](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/main/latest/commodities.md)。

## 1. 一句话结论

**商品整体Neutral，优先等待实物供需与价格/OI/曲线一致，而非追逐短线反弹。**主导变量是原油供应宽松证据与海湾地缘风险溢价的拉锯；辅助变量为贵金属反弹的仓位质量、工业金属库存的区域分化。原油SC2701当日跌2.71%、OI下降9.16%；白银AG2702五日涨8.58%但20日仍跌13.90%、OI下降5.01%；铜CU2701五日仅涨1.40%、20日跌10.50%，当日价格跌而OI增加。没有一个方向同时获得价格、持仓、实物供需和期限结构的充分确认。

## 2. 数据质量与覆盖数表

商品屏幕覆盖77个品种；合约目录806个，其中680个完整，覆盖率约84.4%。商品数据源为Wind，交易日2026-12-04。商品主屏为[固定提交的radar_screen.json](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/radar_screen.json)，全品种指标见[radar分片索引](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/radar/index.json)，合约元数据覆盖见[contract_meta索引](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/contract_meta/index.json)和[覆盖质量分片](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/contract_meta/part-014.json)，期权质量见[options_quality](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/options_quality/part-001.json)。核心品种明细见[报告分片16](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/report/part-016.json)、[17](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/report/part-017.json)、[18](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/report/part-018.json)、[19](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/report/part-019.json)。

| 覆盖项 | 结果 | 解释 |
|---|---:|---|
| 品种初筛 | 77 | 全表均纳入横截面 |
| 期货EOD合约字段 | 806个合约中680个完整，84.4% | 这是Wind行情字段完整度，不等于合约交易参数完整度 |
| 合约交易参数 | effective contract match 73.45%；乘数/最小变动/最小变动价值/保证金/涨跌停等有效覆盖约30.15%；夜盘和交割单位覆盖为0 | 合约元数据索引日期为2026-11-09，不能用于所有合约的交易就绪判断 |
| 商品价格/OI | 77个品种横截面 | 不能由OI推断多空身份 |
| 曲线/基差代理 | 77个品种有curve_basis摘要 | Wind ANAL_BASIS为proxy_basis，不是现货可执行基差 |
| 仓库库存 | 76个品种有warehouse_inventory | 不能替代交易所仓单或全球库存全口径 |
| 合约元数据 | 806个合约目录项；effective contract match 73.45% | multiplier/tick/price-limit/margin等字段覆盖约30.15%；夜盘和交割单位覆盖为0；不可称交易就绪 |
| 商品期权 | 64个抽样系列、466张合约 | 源日期匹配100%；IV覆盖81.55%、Vendor Greeks 97.85%、Bid/Ask 93.78%、OI 100%；full-chain/model-Greeks/positioning/execution均未就绪 |

屏幕字段full_market_ready在顶层与嵌套层存在冲突，故不据此宣称全市场完整。当前能支持的是全品种横截面初筛与部分合约明细，而非806个合约全部达到交易就绪。

## 3. 商品仪表盘

下表收益为同一主力合约口径的Wind结算价变化，OI为未平仓合约数量变化；百分比均非资金流。

| 品种/合约 | 1日 | 5日 | 20日 | OI变化 | 曲线代理Z | 判断 |
|---|---:|---:|---:|---:|---:|---|
| 黄金AU2702 | +2.14% | +3.50% | -8.86% | -4.47% | -0.14 | 反弹，仓位收缩 |
| 白银AG2702 | +1.90% | +8.58% | -13.90% | -5.01% | -2.39 | 强反弹但中期仍弱 |
| 原油SC2701 | -2.71% | +1.35% | -4.08% | -9.16% | 不适用 | 价格回落、OI收缩 |
| 铜CU2701 | -1.06% | +1.40% | -10.50% | +3.51% | +2.94 | 价格与OI背离 |
| 锡SN2701 | -2.45% | +7.48% | -7.30% | +5.05% | -2.40 | 反弹后回撤 |
| 甲醇MA701 | +0.53% | +7.35% | +5.48% | -5.09% | 不适用 | 曲线换月标记 |
| 纯碱SA701 | -1.18% | +5.24% | +3.18% | -10.38% | +0.90 | 反弹伴随OI收缩 |
| 焦炭J2701 | +1.58% | +3.46% | +11.18% | +1.57% | 不适用 | 趋势相对完整但缺产业核验 |
| LPG PG2701 | +0.65% | +8.13% | -9.54% | -6.61% | 不适用 | 反弹伴随仓位收缩 |
| 碳酸锂LC2705 | -3.67% | +3.10% | -7.85% | +2.39% | -1.49 | 当日显著回撤且有换月标记 |
| 苹果AP705 | -3.23% | -4.24% | -7.85% | +21.35% | 不适用 | 高增仓伴随下跌，曲线换月 |

上一已完成夜盘为12月3日20:00至12月4日03:45（北京时间）。Wind 5分钟K线最后成交bar快照、相对前一交易日结算价的收益：SC2701 -1.99%、AG2702 +3.62%、AU2702 +2.51%、CU2701 +0.05%、SN2701 -0.74%、SA701 -0.79%、MA701 +0.71%、J2701 +2.08%、PG2701 +0.74%；AP705与LC2705未出现正成交量夜盘bar。夜盘OI字段缺失，且official_night_close_verified=false，因此这些是Wind最后bar快照，不是交易所官方夜盘结算价，也不能据此推断夜盘持仓变化。来源：[夜盘分片1（AG）](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/night/part-001.json)、[分片2（AP）](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/night/part-002.json)、[分片3（AU）](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/night/part-003.json)、[分片6（CU）](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/night/part-006.json)、[分片9（J）](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/night/part-009.json)、[分片11（LC）](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/night/part-011.json)、[分片12（MA）](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/night/part-012.json)、[分片15（PG）](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/night/part-015.json)、[分片20（SA/SC）](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/night/part-020.json)、[分片22（SN）](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/night/part-022.json)。

曲线Z-score只有在有效样本充足且未触发换月警告时才作辅助观察。AP705、MA701、PG2701等部分近远月配对样本只有1次观测或出现换月标记，不能用于推导稳定期限结构。各品种原始明细及质量警告见上列固定分片。

## 4. Delta Research｜今天为什么需要重新判断

与17:13前序报告相比，本轮未发现商品仓新的交易日数据；本轮最有价值的补充是将铜的中国与海外库存分布纳入同一解释。SMM 12月4日16:41报告称，12月3日中国主要地区铜库存约5万吨、较上周下降；LME库存约35万吨、COMEX约81万吨短吨并处于高位。中国现货升水约2,200元/吨，进口利润约2,800—3,500元/吨。[SMM周报](https://news.metal.com/newscontent/6Q6VWGWUGYAS6WEVDK2OKNVLBQG7VTD6R37RIZY-low-inventory-supports-copper-price-recovery-watch-us-fed-rate-decision-and-import-arrivals-smm-macro-weekly-review)。

这组证据并不支持“全球铜短缺”，而支持“境内低库存与境外较高库存并存、进口到货有望增加”。价格反弹需要观察国内低库存能否持续、进口补充是否形成库存累积，以及高升水对下游采购的抑制。铜的短期方向因此仍为观察，而不是因曲线Z-score偏高直接做多。

原油方面，EIA截至11月27日当周美国商业原油库存增加约328.7万桶至4.222亿桶，约低于五年同期均值2%；汽油库存增加约113.8万桶，馏分油增加约119.3万桶，炼厂开工率97.8%。[EIA周度报告入口](https://www.eia.gov/petroleum/data.php)、[Oil & Gas Journal对EIA数据的摘要](https://www.ogj.com/general-interest/economics-markets/news/55422602/eia-us-crude-oil-inventories-up-33-million-bbl)。这支持供应宽松解释，但地缘风险仍可能造成跳空。价格下跌同时OI减少，不足以确认新增空头。

## 5. 产业链图

**原油—炼化—成品油。**美国商业库存连续增加，炼厂开工率接近98%，供给端对油价形成压力；但中东航运和基础设施风险仍在，且美国战略石油储备已降至约2.7046亿桶，处于1982年以来低位。[EIA数据入口](https://www.eia.gov/petroleum/data.php)、[SPR库存报道](https://www.aa.com.tr/en/americas/us-emergency-oil-reserves-fall-to-lowest-level-since-1982/4145908)。主矛盾不是简单需求崩塌，而是商业库存增加与地缘供给风险溢价的对冲。SC2701不追空；需观察Brent/WTI、SC跨月、库存与海运流量是否同向。

**铜—冶炼—加工—终端。**中国库存下降而LME/COMEX库存偏高，国内升水与进口利润刺激后续到货；若加工企业无法向下游传导高铜价，需求可能以减产或按需采购形式响应。SMM称部分加工企业因成本传导困难开始减产。短期价格可能被低库存支撑，但更高进口到货与终端采购谨慎构成反证。CU2701的proxy_basis 7,350元/吨并非现货报价，不能直接视为可执行套利基差。

**贵金属—美元/实际利率—避险需求。**黄金与白银短线反弹，但AU2702、AG2702的20日收益仍为负且OI下降。黄金的避险买盘可能来自加密资产与密码学安全担忧，但美国实际收益率2.91%、美元指数约105.16仍构成持有成本。白银同时具有工业属性和更高波动，不能把黄金的避险逻辑直接外推。

## 6. 统一机会榜

| 顺序 | 具体工具/合约 | 方向与依据 | 等待条件 | 反证 | 评分 |
|---|---|---|---|---|---|
| 1 | INE原油SC2701 | 偏弱观察；1日-2.71%、20日-4.08%、OI-9.16% | Brent/WTI与SC同步走弱，反弹失败且OI稳定或增加 | 海湾供给事件升级、价格跳空反弹 | 留空：缺国内库存/仓单与可比跨月基差 |
| 2 | SHFE白银AG2702 | 高波动反弹观察；5日+8.58%、20日-13.90%、OI-5.01% | 回撤守住结构、OI企稳，现货与库存验证 | 反弹只是空头回补，美元和实际利率上行 | 留空：缺现货库存、完整期权曲面及可执行报价 |
| 3 | SHFE铜CU2701 | 中性偏观察；5日+1.40%、20日-10.50%、OI+3.51% | 国内库存持续下降、升水稳定、进口到货未累库 | 进口到货增加、加工减产扩大 | 留空：proxy_basis不能替代现货升贴水，缺持有成本 |
| 4 | SHFE锡SN2701 | 反弹观察；5日+7.48%，但当日-2.45% | 回撤后形成更高低点并有现货/库存确认 | 20日仍跌7.30%，OI增仓未证明方向 | 留空：缺冶炼、出口、库存及终端订单 |
| 5 | CZCE苹果AP705 | 偏弱观察；当日-3.23%、OI+21.35% | 观察增仓是否持续且现货报价同步走弱 | OI可能来自套保/跨期，主力配对换月 | 留空：缺产区现货、交割品级与仓单 |

按商品五层证据（价格量仓、期限结构/高质量基差/仓单、实体供需、国际宏观、商品期权）衡量，本批候选均未达到三层独立确认。不得把同一价格变化、OI和由其派生的指标重复计分。

## 7. 完整研究／交易卡

本批没有通过门槛的完整交易卡。SC2701空头需要承担海湾地缘跳空，且OI下降无法说明新增空头；AG2702追多面对20日仍深跌和仓位收缩；CU2701做多虽有中国低库存支撑，但境外库存和进口补充构成明显反证。未获得足以计算成本后盈亏、计划止损与尾部预算的执行盘口，故不编造目标价、止损价或概率。

## 8. 商品期权专项

商品期权模块覆盖64个品种系列、466张合约，全部源日期匹配；IV覆盖81.55%、Vendor Greeks 97.85%、Bid/Ask 93.78%、OI 100%。但分析范围明确为sampled_strikes：full_chain_verified=false、model_greeks_coverage=0、surface_ready=false、positioning_ready=false、execution_ready=false，dealer Gamma方向未知。即有抽样ATM与部分25Δ指标可供研究，不能推断全链、Dealer GEX或可执行交易。

| 合约 | ATM IV | 25Δ RR（Call-Put） | 25Δ BF | IV覆盖 | Bid/Ask覆盖 | 状态 |
|---|---:|---:|---:|---:|---:|---|
| SC2701 | 47.985% | +2.13点 | 4.49点 | 83.3% | 91.7% | core/skew ready，非执行就绪 |
| AG2702 | 52.960% | 未就绪 | 未就绪 | 93.3% | 96.7% | 仅core ready |
| AU2702 | 27.555% | 未就绪 | 未就绪 | 87.5% | 93.8% | 仅core ready |
| CU2701 | 25.245% | 未就绪 | 未就绪 | 100% | 100% | 仅core ready |
| SN2701 | 42.740% | 未就绪 | 未就绪 | 90.0% | 100% | 仅core ready |
| AP705 | 27.470% | +1.08点 | 1.09点 | 75.0% | 75.0% | 核心IV有缺口，不执行 |
| MA701 / SA701 | 38.470% / 23.065% | 未就绪 | 未就绪 | 100% / 100% | 100% / 100% | 仅core ready |

SC2701到期日2026-12-15；其25Δ指标来自抽样行权价，不能替代完整偏斜曲面。AG2702和AU2702虽有较高IV覆盖，但RR/BF字段为空，不作补算。来源：[期权曲面分片5](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/options_surface/part-005.json)、[分片6](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/options_surface/part-006.json)、[质量评估](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/options_quality/part-001.json)。不能用期货20日历史波动率替代期权IV，也不能从抽样行权价推断全市场Dealer GEX。

## 9. 下一合法交易窗口风险地图

| 时间（北京时间） | 事件/窗口 | 商品影响 | 重点观察 |
|---|---|---|---|
| 12月7日 | 中国商品期货下一交易日 | SC、AG、CU、SN等 | 夜盘与日盘是否延续，OI是否确认 |
| 12月9日 | EIA周度石油报告 | 原油、成品油 | 商业库存、炼厂开工、产品库存 |
| 12月8—9日 | FOMC会议 | 黄金、铜、原油及美元计价商品 | 政策路径、美元和实际收益率 |
| 12月10日21:30 | 美国CPI | 贵金属、工业金属 | 通胀与利率再定价 |

夜盘是否开放须以交易所节假日和品种安排为准；不把未来尚未发生的夜盘当作已观察数据。

## 10. 未来24小时／7天事件

重点监控美国非农及平均时薪、FOMC决议、CPI、EIA库存、海湾航运风险、铜进口到货和国内库存。EIA下一期周报安排于12月9日发布；BLS就业报告安排于12月4日21:30 BJT发布。[EIA](https://www.eia.gov/petroleum/data.php)、[BLS](https://www.bls.gov/schedule/2026/12_sched_list.htm)。市场预期不以单一媒体预测代替共识；本篇不编造未核实的库存预期值。

## 11. 最终行动四行

A. 当前可考虑的新交易：**没有**；不追白银反弹、不追SC空头。  
B. 等条件的候选：SC2701空头需国际油价同步走弱与库存验证；CU2701多头需国内去库延续且进口未累库。  
C. 继续观察：AG2702回撤和OI企稳、SN2701增仓后的价格结构、AP705异常增仓。  
D. 应回避：把proxy_basis当现货基差、把OI变化当净多空、把单一曲线Z-score当实物短缺。

---

