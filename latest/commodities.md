# 商品 Radar｜夜盘油价续涨，但近月没有跟着变紧

北京时间信息截点：2026-12-19 09:56（锁定至 09:56:36）。China-Commodities-Engine `64d30240868fd4710a7bd513c1725624373a648b`，北京时间 09:46:55 发布。日盘为 12 月 18 日；周五夜盘属于 12 月 21 日交易日，合约最近有效分钟截至周六 02:30，并非该交易日已收盘。

## 1. 一句话结论

继续空仓。SC2702 夜盘涨 5 元/桶，但 1–2 月差从日收 6.2 收到 4.6，没有给出近月挤压确认；欧线留待结算运价验证，不拿综合报价指数追 1 月。

## 2. 数据质量与覆盖数表

| 证据 | 已核范围 | 不支持什么 |
|---|---|---|
| [日盘摘要](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/radar_screen.json)及[两日同合约明细](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json) | 77 个品种，原件 806 行，日盘源日 12 月 18 日；摘要、全表上下文与所用分片的字节、SHA-256 与[清单](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/radar_manifest.json)相符 | 样本不等于每一远月有交易 |
| [夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/index.json) | 55 品种有盘内有效末值，22 无夜盘记录；末值为各自已完成 5 分钟线，非官方结算 | 无夜盘持仓，不推新多、新空 |
| [期权](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/options_index/index.json) | 64 品种 450 个选中合约，成交子样本 351 个 | 不是全链、可执行波动率曲面或净 Gamma |
| 外部原件 | EIA 截至 12 月 11 日周数据、航交所 12 月 14 日结算指数及 18 日报价指数 | 不拿异市场异时点拼套利 |

## 3. 商品仪表盘

12 月 18 日日盘；价格为元/合约报价单位（SC 元/桶、AU 元/克、AG 元/千克、EC 指数点，其余下表元/吨）；5 日为发布器同合约结算窗口。表值来自[全表](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/radar_screen.json)与[日夜盘并列](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json)。

| 品种合约 | 收盘 / 结算 | 收对昨收 / 结对昨结 | 5 日结算 | 周五夜盘末值 |
|---|---:|---:|---:|---:|
| SC2702 原油 | 582.4 / 581.7 | +0.54% / +3.39% | +1.43% | 587.4 |
| PG2702 LPG | 5916 / 5882 | +2.05% / +4.83% | +3.90% | 5950 |
| MA703 甲醇 | 3226 / 3231 | +0.91% / +3.23% | +1.16% | 3244 |
| TA703 PTA | 6008 / 6062 | −0.10% / +2.71% | +1.64% | 6024 |
| FG703 玻璃 | 879 / 891 | −0.34% / +1.37% | +3.60% | 896 |
| RB2705 螺纹 | 2947 / 2959 | −0.67% / −0.24% | −0.77% | 2943 |
| AU2702 黄金 | 794.08 / 797.54 | −0.43% / +0.88% | −0.83% | 792.32 |
| AG2702 白银 | 10216 / 10351 | −1.28% / +2.60% | −2.04% | 10284 |
| CU2702 铜 | 90880 / 91160 | −0.37% / +1.58% | +0.31% | 91210 |
| LC2705 碳酸锂 | 91500 / 91780 | +0.73% / +1.71% | +12.86% | — |
| M2705 豆粕 | 2902 / 2896 | +1.54% / +1.69% | −0.79% | 2899 |
| UR703 尿素 | 1819 / 1807 | +1.51% / +0.67% | +2.61% | — |
| EC2701 集运欧线 | 3840 / 3777.5 | +2.69% / +1.76% | +6.66% | — |

77 项收对收 29 涨、5 平、43 跌，结对结 55 涨、7 平、15 跌；26 项双口径严格反号。主力与可比各月合计持仓严格反号 28 项。夜盘以各自日收为基准 39 涨、1 平、15 跌，有效分母 55。两种日收益不是两段行情。

## 4. 当前供需与合约定价的分歧

**原油：涨的是水平，未看到最前端变紧。** [日盘原件](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-005.json) 的 SC2701/2702 收 588.6/582.4，差 6.2；结算 588.5/581.7，差 6.8，上一日结算差 13.0。[夜盘两腿 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-020.json) 为 592.0/587.4，差 4.6，近月成交 405 手、次月 61,209 手。不能排除近月临交割、流动性退潮；次月平盘上涨也可能是外盘带动，不能称中国现货紧张。仓单 [Wind 原件](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-018.json) 318.1 万（Wind 原生登记单位）不变，产品汇总非社会库存；[EIA 12 月 16 日](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm) 美国商业原油一周减 207.4 万桶、汽油加 310.9 万桶，不能把总需求写成同向。要推翻当前判断，先看 2–3 月同窗成交月差和可交割仓单能否同时指向紧张，不追 1 月。

**欧线：先量化定盘门槛，再谈涨价兑现。** [上期能源交割细则第 218 条](https://www.shfe.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)规定最后交易日及此前两次指数的均值。[12 月 14 日欧洲 SCFIS](https://www.sse.net.cn/index/scfisTrace) 为 2,497；[EC2612 收 2,842、结 2,830，成交 76 手、持仓 1,009](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-004.json)，按 [合约日期](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/contract_meta/part-005.json)和正常发布序列，剩 12 月 21、28 日。收盘对应剩两次均值 3,014.5，结算对应 2,996.5。12 月 18 日 [SCFI 综合](https://www.sse.net.cn/index/singleIndex?indexType=scfi) 3,812.91，是报价组合，不是欧洲结算分项。EC2701 收 3,840，EC2703 收 2,525，价差 1,315；三月腿不是十二月结算替代，须各自核船期和订舱兑现。等首个增量指数，不用综合报价做价格换算。

## 5. 产业链图

- **原油—炼厂—成品油：** 美国商业原油去库、汽油累库方向相反，绝对价格可以计入供应风险而不代表炼厂利润改善；国内沥青仓单 [Wind](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-018.json) 100,820→150,820（原生单位），不能写成成品同步紧缺。
- **甲醇—烯烃：** [MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-008.json) 日收升 29 元、夜末再升 18 元；主力增 28,725 手但可比月合计减 7,334。MA701/702 结算 3425/3302 的 123 元高差证明曲线陡，不证明 MTO 能转嫁成本。缺同地区现货与加工利润，等进口到港及港口去库交叉确认。
- **玻璃—交割库存—建材：** [FG703](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-008.json) 主力增 88,754 手而可比合计减 21,394；[Wind 仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-018.json) 968→364，属于登记口径，不能推出玻璃厂出货增加。若夜盘回升真来自需求，下一次工厂库存和同地区现货应一起确认，而非仅注册仓单减少。
- **尿素—进口替代：** [UR703](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-011.json) 收 1819，近月结算 UR701/702 1760/1765 未倒挂。[印度 NFL](https://tenders.nfl.co.in/opentenderview.php?id=37991)招标不等于实授、更不等于中国出口；要看到原产地、船期和可比离岸净回值，才讨论国内传导。

## 6. 统一机会榜

本期空榜。原油缺国内近期相对短缺的独立证据，欧线缺实际结算与可比订舱佐证，甲醇缺加工利润与到港约束；无可审计的交易优势，不对研究题打方向分。等待下一次 SCFIS 实际定盘和 SC 次近月的同窗价差。

## 7. 研究与交易检验

EC2612 只用于检验定价，不作为新仓候选。按[合约乘数](https://www.shfe.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html) 50 元/点，以 2842 参考、假设往返成本 2 点（不是实测），多头到期余两次均值 3,100 / 3,014.5 / 2,900 时净值约 +2,750 / −100 / −3,917 元每手，空头对称扣成本；多头保本需均值 3,017.5、空头需不高于 3,011.5。判断正确也可能因低成交、假期跳空和成本而亏；若第一笔为 2,800，另一笔须 3,235 才可达多头保本，若第一笔 3,100 则需 2,935。水平未知，不估胜率或给止损。更流动的 2701 解决不了观测窗口错位；空仓优于拿月份替代。

## 8. 商品期权专项

[样本](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/radar_screen.json) 450 合约中有 IV 351、Delta/Gamma 各 436，成交 351 合约三项各 351，有成交并不等于数据适合定价。[UR 样本](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/options_CZCE_UR/part-001.json) 的 703 显示 2027-02-11，与[休市通知转载](https://www.guoyuanqh.com/notice/details_616_32329.html)冲突（未核到截点前该转载的具体公开时刻，独立不据此交易）；按 [郑商所常规日期条款](https://www.czce.com.cn/cn/rootfiles/2023/10/18/1697226868438942-1697226868470152.pdf#page=49)结合春节安排推得候选 2 月 3 日，非已验合约主数据。保留原始报价，不使用该系列 IV/Greeks 或据此做 25Δ、期限、成交推断。

## 9. 下一合法交易窗口风险地图

目前周六非交易时段。周一 12 月 21 日 09:00 北京开日盘，SC/EC 以[交易所时段](https://www.ine.cn/products/futures/energyandchemical/sc_f/)及[EC 合约](https://www.shfe.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html)为准。先对新开盘两腿及实际成交，SC2701 临交割不参与。欧线定盘若在日盘收市后发布，不能按同日日收确认后成交。

## 10. 未来24小时／7天事件

周末只收集实际船期变化，不交易。12 月 21 日及下一次 12 月 28 日欧线结算发布检验余下均值；下周 EIA 最新发布需核[发布表](https://www.eia.gov/petroleum/supply/weekly/schedule.php)，重点看原油、汽油是否同向改善。12 月 23 日 21:30 北京美国 PCE，可能使美元、实际收益率和贵金属同变；12 月 24 日美股提前收市，不把节日薄市波动当供应冲击。[BEA](https://www.bea.gov/news/schedule) · [NYSE](https://www.nyse.com/trade/hours-calendars)

## 11. 最终行动四行

A. 继续空仓，因为结算普涨没有转化为收盘普涨，原油近差未确认。  
B. 等下一次欧线结算，复算剩余保本均值，期价超过可验证的定盘路径就放弃追多。  
C. 观察 SC 次近月同窗价差与国内可交割仓单，不用外盘绝对价格代替。  
D. 回避临交割低流动性近月及到期未验的 703 期权结构。

