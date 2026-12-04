
# 商品 Radar｜2026-12-04

研究截点：2026-12-04 21:13:51 北京时间（与全球报告相同）；数据快照时间另在相应段落注明。

## 1. 决策摘要

**状态：宏观 Risk-Off；商品内部高度分化；执行层面不建立新仓。**

主导变量：美元和美国实际利率抬升对商品金融属性及需求预期的压制。辅助变量一：能源地缘供给风险；辅助变量二：中国工业需求与国内库存/期限结构。

本批从中国商品引擎的可读筛选表检查 77 个品种，并下钻主要合约、期限结构、仓单和衍生品覆盖。该批数据标记 full_market_ready=false：仓单覆盖 76/77 品种，基差覆盖 76/77 品种、799/806 个合约，会员多空排名覆盖 44/77 品种；期权预期 466 个合约中 437 个双边、19 个单边、10 个当日无 tick。仍存在合约元数据缺口、代理基差、非社会库存口径、做市商 Gamma 方向未知等限制。数据可用于筛选和风险识别，不可将缺失模块当成零，也不可据此构造未经核验的套利组合。

数据版本：[商品 Radar Manifest](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/radar_manifest.json)、[商品 Radar Screen](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/radar_screen.json)、[期货数据索引](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/index.json)。关键原始分片：[AU/AG 合约](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-001.json)、[CU 合约](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-002.json)、[SC 合约](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-005.json)、[LC 合约](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-011.json)、[期限结构分片](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-012.json)、[仓单分片](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-018.json)、[期权/基差分片](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-019.json)、[覆盖与限制](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-020.json)。

## 2. 宏观、美元与跨市场条件

美国 10 年实际收益率约 2.95%，美元兑日元升至 161.06，欧元兑美元约 1.0808。高实际利率提高持有无息资产的机会成本，美元走强则增加非美元买家的购买成本。

但宏观压力不是所有商品的统一卖出信号：
- 能源同时受到地缘供给风险与需求预期影响；
- 贵金属同时受到美元/实际利率、避险需求和仓位影响；
- 工业金属更多依赖库存、现货升贴水、冶炼/加工利润和中国需求；
- 农产品还需要天气、种植面积、出口节奏和库存平衡表。

## 3. 原油：地缘风险存在，但价格未给出追空确认

AP 截点前报道 Brent 90.60 美元/桶、WTI 82.31 美元/桶，分别下跌约 2.5% 和 2.4%；同一报道提及伊朗出口受到美国海上封锁影响：[AP 市场综述](https://apnews.com/article/stocks-markets-bitcoin-rates-oil-241e864d287230b0b68d809d508db46d)。

国内 SC2701 读数（Wind 原始合约分片）：
- 15:00 收盘价 600.6 元/桶，结算价 606.0 元/桶，前结算 622.9 元/桶；
- 结算收益率 -2.71%，收盘收益率 -3.58%；
- 持仓 19,006 手，日变化 -1,917 手，约 -9.16%；
- 引擎最近可交易月份价差指标约 +1.52%，仍偏向近月相对强势。
来源：[SC2701 原始合约](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-005.json)、[期限结构](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-014.json)、[Wind 仓单快照](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-018.json)。

**解释：** 价格下跌同时持仓下降，更符合多空双方减仓/风险释放，不足以确认新增空头主动建立。主次月结构仍体现近月相对偏强，供给端紧张预期没有被单日价格完全消除。海外油价下跌与国内 SC 的日盘结算时间不同，不能把两者拼成同一时点的价差交易。

反方观点：伊朗出口受限可能继续支撑近月现货；若海运流量进一步下降，油价可能反向上行。追空必须等近月价差转弱、库存累积和价格反弹失败共同确认。

## 4. 成品油、化工与能源链

本批筛选显示燃料油等能源链品种也出现价格与持仓同步回落的迹象，但由于现货裂解价差、港口库存和跨区套利数据未完成全覆盖，不给出成品油方向仓位。

化工品应区分：
- 上游油价成本变化；
- 装置开工与检修；
- 现货基差；
- 交割品与非交割品价差；
- 产业链利润再分配。

缺少这些数据时，单看期货价格下跌不能判断是供给宽松、需求走弱还是多头止损。

## 5. 贵金属：不能把中国日盘结算误读为全球同步上涨

SHFE 日盘数据存在显著的收盘/结算分歧：AU2702 收盘 784.26、收盘收益率 -0.16%，但结算 802.34、结算收益率 +2.14%；AG2702 收盘 10,264、收盘收益率 -3.40%，但结算 10,827、结算收益率 +1.90%。两者 20 日结算收益率分别约 -8.86% 和 -13.90%，持仓分别减少约 4.47% 和 5.01%；AG 20 日年化实现波动率约 55.2%，显著高于黄金。最近可交易月份价差指标 AU 约 -0.06%、AG 约 -0.75%。来源：[AU/AG 原始合约](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-001.json)、[贵金属期限结构](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-017.json)。

这里有两个重要限制：
1. SHFE 数据截至 15:00 北京时间，之后海外交易时段继续运行；
2. 结算收益率与收盘价收益率可能因结算机制、日内波动和前结算基准而不同。

因此，不能把 SHFE 15:00 结算上涨当作 21:13 全球金银仍然上涨的证据。黄金的 20 日趋势仍弱，白银波动更高；在美元和实际利率高位时，不做追涨买入，也不因单日下跌就追空白银。

## 6. 基本金属：铜的产业支撑与宏观压制并存

SHFE CU2701 收盘 91,540、收盘收益率 -2.73%；结算 93,110、前结算 94,110，结算收益率 -1.06%。20 日结算收益率约 -10.50%，持仓增加 6,738 手（+3.51%）；最近可交易月份价差指标约 +4.51%。Wind 报告仓单数量 2,020，较前一交易日不变（Wind 原生产品单位，不等同于社会库存）。价格下跌且持仓增加，但近月价差偏强，呈现宏观卖压与近月结构支撑并存。来源：[CU2701 原始合约](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-002.json)、[铜期限结构](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-012.json)、[仓单分片](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-018.json)。

需要继续验证：
- 国内社会库存和交易所库存；
- LME 库存及注销仓单；
- 现货升贴水；
- 冶炼加工费和进口盈亏；
- 美元与实际利率变化。

目前缺少同截点的完整库存/现货基差链条，不能把铜的相对强势直接解释成现货短缺，也不能将其当作 AI 数据中心需求的独立证据。

## 7. 黑色与建材：价格反弹不等于终端需求反转

铁矿石 I2705 日结算收益率约 +0.31%，20 日收益率约 -3.32%，持仓增加 28,486 手（+7.00%），成交量 Z-score 约 1.65。短线价格与持仓同升，但中期收益仍为负，尚不能确认终端需求反转。黑色品种需要结合钢厂利润、铁水产量、港口库存、焦煤焦炭库存和建材成交验证。

若价格上涨伴随持仓增加，说明新仓参与度上升，但无法仅凭总持仓判断多空方向。没有产业数据确认时，不把单日增仓上涨解读为趋势反转。

## 8. 新能源材料与电池链

碳酸锂 LC2705 收盘 83,640、收盘收益率 -4.65%；结算 84,500、前结算 87,720，结算收益率 -3.67%；20 日结算收益率约 -7.85%，持仓增加 6,085 手（+2.39%），20 日年化实现波动率约 37.3%。Wind 仓单快照从 6,981 增至 9,183，增加 2,202（Wind 原生产品单位，不作吨数换算）。该产品当前合约存在 roll flag，最近可交易月份为 LC2612/LC2701，不能把 LC2705 主力标签直接当成最优执行合约。价格下跌、持仓增加与仓单增加构成偏空证据，但合约换月和现货基差仍需核验。来源：[LC2705 原始合约](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-011.json)、[LC 期限结构](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-013.json)、[仓单分片](https://github.com/farfromexact/China-Commodities-Engine/blob/dbc4f57cf5a15c19c4b413711d94963c92ea0dfa/data/chat/futures/part-018.json)。

不建议在单日下跌后直接追空：还需要核对现货报价、盐厂库存、下游材料厂采购、交割月结构和基差。

## 9. 农产品及其他商品

农产品需要独立使用 USDA/WASDE、天气、出口检验、压榨利润和库存数据。本批没有足够的同截点农业平衡表证据，因此不把筛选表中的单日涨跌转化为交易观点。

对所有商品，优先使用交易所主力/次主力的可交易合约，不把指数连续合约的收益率直接当成真实可成交价格；跨品种比较时统一单位、交易时段、前结算基准和合约月份。

## 10. 期限结构、持仓与数据质量审计

| 品种 | 观察 | 不能推出的结论 |
|---|---|---|
| SC 原油 | 结算跌 2.71%，持仓约降 9.16%，主次月价差仍为正 | 不能确认新空头主导或供给已宽松 |
| AU 黄金 | 日盘结算上涨，但 20 日仍跌约 8.86% | 不能据此确认趋势反转 |
| AG 白银 | 日盘结算上涨，但 20 日仍跌约 13.90%，波动率高 | 不能把高波动等同于买入赔率 |
| CU 铜 | 结算跌 1.06%、收盘跌 2.73%，20 日跌约 10.50%，持仓增加 3.51%，近月价差指标 +4.51% | 宏观卖压与近月结构支撑并存，不能直接做空或做多 |
| LC 碳酸锂 | 日结算约 -3.67%，持仓增加约 2.42% | 不能仅凭持仓判断空头方向 |

数据质量边界：
- 商品总筛选数 77；
- full_market_ready=false；
- 仓单 76/77、基差 76/77、基差合约 799/806、会员多空排名 44/77；
- 期权 466 个预期合约中 437 个双边、19 个单边、10 个无当日 tick；仍需检查具体品种的可成交性、保证金与完整 Greeks；
- 商品主次月价差必须按引擎字段定义解释，不能混用不同合约月份的价格；
- 结算收益率和收盘收益率不等价。

## 11. 机会排序与最终行动

**合格机会榜：空榜。**

空榜原因：
- 原油的价格下跌伴随持仓下降，且期限结构仍显示近月偏强，不支持追空；
- 黄金和白银的国内日盘结算早于海外后续交易，且 20 日趋势仍弱，未出现足够确认的反转结构；
- 铜缺少完整库存和现货升贴水核验；
- 碳酸锂价格下跌伴随持仓增加，但仓单/现货/库存证据不完整，无法构建有边际优势的空头；
- 全市场商品数据尚未达到 full_market_ready。

下一验证条件：
1. 原油：SC 近月价差持续走弱、库存累积、反弹失败并且持仓重新增加，才评估空头；
2. 贵金属：美元和实际利率停止上行，价格重新站回关键趋势区间并伴随波动率回落，才评估多头；
3. 铜：库存、现货升水和进口盈亏共同确认供需紧张，才评估多头；
4. 碳酸锂：现货库存、仓单和远月价差确认供给压力，才评估空头。

A. 当前：等待（没有新交易），商品账户继续空仓。 当前不是“商品全线看空”，而是没有一个品种同时满足价格、持仓、期限结构与产业证据的入场要求。

