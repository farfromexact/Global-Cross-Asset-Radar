# 商品 Radar｜到港跳价，不等于二月交割气变紧

北京时间信息截点：2026-12-19 10:05（锁至 10:05:46）。China-Commodities-Engine `64d30240868fd4710a7bd513c1725624373a648b`（北京时间 09:46:55 发布）。12 月 18 日 15:00 日盘；周五夜盘归 12 月 21 日交易日，各品种末根依实际时点。

## 1. 一句话结论

继续空仓。LPG 进口扰动是真的，但注册仓单增加、1–2 月价差夜盘收窄；PG2702 夜末 5950 也超过条件算出的最大参考入价，等二月同质交割货确认，不追。

## 2. 数据质量与覆盖数表

| 模块 | 已核证据 | 边界 |
|---|---|---|
| [日盘初筛](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/radar_screen.json) · [同合约对照](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json) | 77 品种、806 合约；两个原文件与[清单](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/radar_manifest.json)字节和 SHA-256 匹配，关键报价下钻 | 结算不等于收盘，跨月精确代码对照；不把存量当成交 |
| [夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/index.json) | 806 请求中 506 有记录、300 无成交记录；主力末值 55/77 | 最晚 02:30，Wind 最后一根有成交的五分钟线，不称官方收盘，不补夜盘持仓 |
| [期权样本](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/report/part-030.json) | 64 品种、450 选中腿，351 有成交且有 IV/Δ/Γ；总体 IV 351/450 | 选中不等于全链，不推净 Gamma 或实时可成交 |
| 其他 | 注册仓单/代理基差按实际口径；实物低频资料另取 | 进口清关滚动样本不是交割品远期成交 |

## 3. 商品仪表盘

12 月 18 日同合约，元/吨（SC 元/桶、AG 元/千克、EC 指数点）。五日为结算窗口，夜盘为各自 Wind 最后成交 bar。[原始聚合与分片索引](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json)

| 合约 | 日收 / 夜末 | 收对昨收 | 结对昨结 | 五日结算 | 主力 / 可比月合计持仓变化（手） |
|---|---:|---:|---:|---:|---:|
| PG2702 | 5916 / 5950 | +2.05% | +4.83% | +3.90% | +3842 / −2629 |
| SC2702 | 582.4 / 587.4 | +0.54% | +3.39% | +1.43% | −662 / −450 |
| BZ2702 | 7702 / 7760 | +0.21% | +3.41% | +3.52% | +1974 / −297 |
| EB2702 | 8892 / 8948 | +0.36% | +3.24% | +3.64% | +47415 / +23275 |
| EG2702 | 4951 / 4966 | −1.57% | +1.77% | +0.80% | +64483 / +12627 |
| MA703 | 3226 / 3244 | +0.91% | +3.23% | +1.16% | +28725 / −7334 |
| EC2701 | 3840 / — | +2.69% | +1.76% | +6.66% | −168 / +1183 |
| FG703 | 879 / 896 | −0.34% | +1.37% | +3.60% | +88754 / −21394 |
| JM2705 | 1362 / 1362 | −3.37% | −1.50% | +2.84% | −3270 / −34620 |
| AG2702 | 10216 / 10284 | −1.28% | +2.60% | −2.04% | −822 / +1894 |
| LC2705 | 91500 / — | +0.73% | +1.71% | +12.86% | +3919 / −1314 |
| M2705 | 2902 / 2899 | +1.54% | +1.69% | −0.79% | −35900 / −119349 |
| AP705 | 4920 / — | +3.23% | +2.70% | +1.81% | −14907 / −16501 |

收／昨收 29涨、5平、43跌；结／昨结 55涨、7平、15跌，77 品种中严格反号 26，主力与各月合计持仓严格反号 28/77（至少一边零 5，缺失零）。有夜样本对日收 39涨、1平、15跌；对日结 26涨、1平、28跌。PG2702 昨收→日收→夜末 5797→5916→5950；原油 579.3→582.4→587.4；白银 10348→10216→10284，没收复日盘跌幅。能源化工按收为 14/26 上涨、按结为 24/26，贵金属与有色为 2/14 对 12/14。焦炭、铜原主力 J2701/CU2701 分别减 11228／10744 手，不把换月冒充全品种加仓。[夜盘 PG](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-015.json) · [夜盘 SC](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-020.json)

## 4. 当前供需与合约定价的分歧

**LPG 的海上边际货紧，不能直接卖给二月可交割价。** [上海石油天然气交易中心与海关监测 12 月 17 日](https://www.shpgx.com/html/xyzx/20261217/10507.html)披露 12/7–13 丙烷／丁烷到岸指数环比 +28.51%／+49.89%，实际到港 11.50 万吨、环比 −62.42%，12 月沙特 CP 各涨 10 美元/吨，PDH 利用走弱。用 2019 年指数基期反算是综合到岸约 6504／6478 元/吨，不是二月特定交割仓的现货成本。[PG 1/2 月](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-007.json)收盘 6156／5916，当晚 23:00 [6170／5950](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-015.json)，同窗口近差从 240 缩到 220；结算近差 242，发布器曲线对刚换过，不能拿旧历史 z 分数说明新组合极端。[Wind 登记仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_details/part-003.json) 7078→7491（原生单位），也可能是库存转注册，不当作港口实物增量。等同港、按 [PG002-2026 交割规则](https://www.dce.com.cn/dce/content/2026/ywggytz/19624781.html)的远期合格实货与连续到港共同确认。若只有清关指数上冲、PDH 降负荷而仓单持续升，撤掉多头。

**欧线的分歧可以用剩余定盘算。** [EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/futures/part-004.json) 日收 2842、结 2830，76 手、持仓 1009，EC2701 收 3840 却是另一组三次定盘。[三次结算均值](https://www.shfe.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html) 已知 [12/14 SCFIS 欧线 2497](https://www.sse.net.cn/index/scfisTrace)，按正常发布序列余 21、28 日，两次均值到 3014.5 才使 2842 毛保本；第一笔若涨 10% 至 2746.7，第二笔须 3282.3。成本每手 50 元、多头所需剩余均值加 1.5 点。船司 [Maersk](https://www.maersk.com/news/articles/2026/11/25/revise-peak-season-surcharge-far-east-asia-north-europe) 的 12 月附加费不是已入样结算，另一份 [CMA CGM 1 月装船报价](https://www.cma-cgm.com/news/5737/fak-rates-from-asia-to-north-europe?cat=prices-surcharges)不能塞进 12 月定盘；不做 2612，不把它搬到 2701。

## 5. 产业链图

1. **油—LPG—聚丙烯**：进口延误先推海上价，PDH降负可能切掉边际买家。同港交割货跟涨比近月高价更能证实供不应求。
2. **芳烃—苯乙烯—硬胶**：EB−BZ 夜盘 1188 对日收 1190，假设每吨 EB 用 0.80 吨 BZ，未扣乙烯残值从 2730.4 到 2740.0，仅 +9.6 元/吨；BZ 系数 0.79–0.84 已把夜盘残值改成 2817.6–2429.6，乙烯 0.27–0.30 吨的情景尚未计价。Wind 原始合约单位 BZ 30、EB 5 吨/手，按 0.8 的最小整数 15 手 EB 对 2 手 BZ 也不是完整裂解对冲。缺同地区、同交付月、同税乙烯及加工费，不写利润扩大。[EB](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-006.json) · [BZ](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-005.json) · [合约字段](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/contract_meta/part-007.json)
3. **地产—玻璃—重碱**： [统计局 12 月 15 日](https://www.stats.gov.cn/sj/zxfb/202612/t20261215_1966081.html) 1–11 月投资 −22.1%、新开工 −24.8%，不等于周度玻璃现货，却压住需求外推。FG703 夜收 896，仓单 968→364，主力加 88754、全月反减 21394 手，SA 仓单 951 不变。可能是节前货少，也可能只是移仓和交割库存变动，等厂库、出货和重碱消耗。[玻璃明细](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_details/part-002.json) · [纯碱明细](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_details/part-004.json)
4. **班轮报价—装船—结算**：见上章，只让同航次结算影响当前合约。报价、货运占比和期限任何一项不齐，不用一月工具替十二月风险。

## 6. 统一机会榜

本期空榜。PG 的供给机制可检验但现价赔率不足；EC 缺对应结算路径，EB/BZ 没有乙烯腿和同口径转换利润。等待 2 月可交割实货与下一次欧线定盘，两条均不按价格跳动自动触发。

## 7. 研究卡｜PG2702 的确认价约束

这不是待执行订单。取 12 月 18 日 23:00 末值 5950，取整目标 6200（约贴 1 月晚盘）、假设计划退出 5800（低于同夜 5848 低点），只作 12/21–24 可验证的价格尺。20 吨/手、往返假设 10 元/吨（不代表经纪报价），名义 11.9 万元。好、中、坏退出 6200/5950/5800 净 +4800/−200/−3200 元，一次下跳只能 5600 则 −7200。1.5R、二状态保本率 40% 不是概率预测。要求 2R 且这些退出假设不改，入价 ≤5923.33（按一元跳最大 5923）；成本翻倍则 ≤5913.33。就算下一笔实货支持上涨，若期价已经跳过这个区间，判断可以对而交易不合算。Wind 元数据示例 11% 约占 13,090 元，但实际保证金和跳空追加另算。[规则与行情](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/contract_meta/part-009.json) · [夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/night/part-015.json)。若新证据仅支持一月而不支持二月，取消，不临交割换月追价。

## 8. 商品期权专项

[PG2702 逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/options_DCE_PG/part-001.json) 12 选中腿中 7 有成交，1 月 19 日到期。5900 C/P 的 Wind IV 40.09/41.53%，平均40.81%，与[过去 20 日 RV42.34%](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/report/part-019.json)相近，回看不能证明买跨式便宜。6400C Δ+0.264、5450P Δ−0.234，IV 39.00/41.93%，同源近似 RR −2.93pp，不能外推期限。历史异步盘口 288.8+279.4＝568.2 元/吨，跨式到期静态保本 5331.8／6468.2；5950/6400 买权价差历史异步净支出 172.4，保本 6122.4，名义到期最大毛收益 277.6 元/吨，提前指派、费用及中途估值另算。到周四仅小涨而波动回落，方向对仍会亏；没有同步盘口与退出估计，不做期权替代。

## 9. 下一合法交易窗口风险地图

周六境内停市。周一 12/21 09:00 日盘，CME WTI 以官方常规周日 17:00 CT＝北京 07:00 先开，[CME 时钟](https://www.cmegroup.com/markets/energy/crude-oil/light-sweet-crude/specs)。境内开盘不能按已知周五夜价成交。若同时做原油、LPG、芳烃，运输恢复／恶化是共同冲击，不能假定这三腿可分散持有。EC 无该夜盘，公布后的成交只能用下一个合法窗口。

## 10. 未来24小时／7天事件

12/19–20 只查新增到港延期是否指向具体交割口岸。12/21 SCFIS 欧线第二个值为 X，则按照 2842 的静态参考最后一笔需 6029−X；发布时钉在对应合约。12/23 23:30 北京 EIA 常规周报窗看丙烷出口／库存是否同向以及到亚洲船期；12/24–25 海外能源假期波动与市场深度另外核对。[航交所](https://www.sse.net.cn/index/scfisTrace) · [EIA](https://www.eia.gov/petroleum/supply/weekly/schedule.php) · [CME 假期](https://www.cmegroup.com/trading-hours)。12/28 最后定盘不在 7 日窗内。

## 11. 最终行动四行

A. 继续空仓，因为 2 月实货与赔率尚未同时达标。  
B. 等 PG2702 同质可交割货与到港仓单双证，若盘面超过净赔率上限则不追。  
C. 看 12 月 21 日欧线第二次定盘，按公式检验剩余压力。  
D. 避开低流动性交割仓和把名义 EB/BZ 当加工利润的新仓。

