# 商品 Radar｜甲醇去库是货没到，还是到了也不够？

北京时间信息截点：2026 年 12 月 17 日 19:44。最近日盘为 12 月 17 日；数据版本：[China-Commodities-Engine daccc1373d757dc8bb27e0f2d3e389f6b5689d01](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/radar_manifest.json)。前一交易日也取同提交原快照。

## 1. 一句话结论

我会打电话聊甲醇：**1—3月价差，结算扩17元/吨，收盘却缩15元/吨。** 去库有据，短缺跨过1月还没被可靠确认。不建仓；想研究的是2月相对3月，先看华东实际补货入库后是否仍去库，再看同步月差。[当日合约原件](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-008.json)；[前日快照](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/snapshots/2026-12-16.json)。

## 2. 数据质量与覆盖数表

| 能支持的判断 | 实际观测 | 限制 |
|---|---|---|
| 日盘横截面、同合约量仓与曲线 | 17日15:00日终，18:24生成期货模块；全77品种、相邻两交易日匹配806合约。[初筛](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/radar_screen.json)；[原件索引](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/index.json) | Wind 主源，不等于逐字段独立交易所核价。 |
| 夜盘与日盘区别 | 最新完成夜盘归17日，55个主力有观测、22无夜盘成交记录；行情是末个有效五分钟柱。[夜盘索引](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/night/index.json) | 非交易所最终结算，也不推新增多空；下一夜盘截至19:44尚未发生。 |
| 局部期权和登记仓单 | [期权质量](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/options_quality/part-001.json)：452个样本，IV337、Delta/Gamma各435；337个有量样本三项均有，无未知成交量。[仓单原件](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-018.json) | 字段有值不等于到期日正确、全曲面或可成交深度；仓单不等于边际可交割进口或社会库存。 |

产业数据跟随各自发布日期。未取得可支撑跨品级、跨地区套利的现货、运费及税费链，限制的是方案，不是上述仓库覆盖。

## 3. 商品仪表盘

17 日日盘 Wind，人民币计价，SC元/桶、AU元/克、AG元/千克、EC指数点、其余元/吨。“收、结、5日”均为各自基准的收益%；持仓单位手。

| 主力 | 收盘 | 收/收；结/结；5日结 | 主力／全月ΔOI |
|---|---:|---:|---:|
| [原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-005.json) | 579.3 | +7.52；+5.22；−3.12 | −2972／−3916 |
| [燃料油 FU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-002.json) | 3666 | +6.60；+5.55；−5.27 | +22054／+10846 |
| [低硫燃料油 LU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-004.json) | 4618 | +4.53；+4.13；−3.25 | +1795／+8645 |
| [LPG PG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-007.json) | 5797 | +7.19；+5.49；−0.46 | +6087／+3691 |
| [甲醇 MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-008.json) | 3197 | +4.61；+3.78；+0.45 | −3466／−51279 |
| [对二甲苯 PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-009.json) | 8298 | +5.36；+4.14；−0.51 | +8785／+12437 |
| [PTA TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-011.json) | 6014 | +5.47；+4.06；−0.57 | +106587／+126942 |
| [乙二醇 EG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-006.json) | 5030 | +5.23；+3.71；−1.26 | +39937／+3287 |
| [铁矿石 I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-006.json) | 627 | +0.48；−0.40；−3.18 | −4815／−13002 |
| [螺纹钢 RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-003.json) | 2967 | +0.20；+0.10；−1.46 | −32828／−33795 |
| [棕榈油 P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-007.json) | 9193 | +1.49；+2.47；+4.55 | −10404／−37613 |
| [黄金 AU2702／白银 AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-001.json) | 797.50／10348 | +0.07；−0.96；−2.92／+2.15；−0.84；−7.81 | +1701／+3841；+8340／+16626 |
| [碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-011.json) | 90840 | +1.82；+2.52；+8.64 | +11683／+318 |
| [集运欧线 EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-004.json) | 3739.5 | −0.25；+0.31；+7.33 | −2109／+178 |

[逐品种原件](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/commodity_context.json)：77项收/收上涨、下跌、平 62/10/5，结/结58/14/5，严格反号12；主力持仓增减平43/29/5、全合约32/39/6，严格反号19，两组均无缺值，零不算反号。能化26品种有23项结算涨；AU、AG、I口径反号，不能用它们支持统一需求。LC主力增过万、全月只增318，近月LC2701同时少13372手，不能称大笔新增净买盘。

SC2702 前收538.8→[夜末5分钟柱](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/night/part-020.json)559.1→日收579.3，先+20.3后+20.2元/桶；夜末对昨结534.7是+4.56%，对昨收+3.77%。PG2702 前收5408→[夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/night/part-015.json)5438→日收5797，先+30后+359元/吨。日夜分解不同，不证明 PG 在同步消息窗里滞后。

## 4. 当前供需与合约定价的分歧

**去库有据，短缺的期限没有。** 隆众对 12/10–16 样本统计，当地 16 日14:00库存截止点计入到港7.87万吨，外轮6.50、内贸1.37；同一数据供应商报告港口库存54.89万吨，周减6.11万吨，华东−7.19、华南+1.08。两个载体是同一份隆众样本，不是独立两次确认。[隆众署名到港正文，经东方财富载](https://qhweb.eastmoney.com/news/202612163956825957.html)；[新华财经所载隆众库存](https://www.cnfin.com/kx/detail/20261216/4509737_1.html)。到港不等于同货同库同窗口有效入库；[Wind甲醇仓单行](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-018.json)4950原生单位未变，不能否定或独立确认样本港去库。

| 元/吨 | 16日日盘收 | 16日23:00末柱 | 17日日盘收 | 结算16→17日 |
|---|---:|---:|---:|---:|
| MA701−MA703 | 3323−3056=267 | 3353−3081=272 | 3449−3197=252 | 265→282 |
| MA702−MA703 | 3140−3056=84 | 3170−3081=89 | 3286−3197=89 | 84→84 |
| MA703−MA705 | 3056−2809=247 | 3081−2832=249 | 3197−2956=241 | 228→238 |

[16日同合约原件](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/snapshots/2026-12-16.json)；[甲醇夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/night/part-012.json)；[17日701–703](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-008.json)；[705原分片](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-009.json)。同钟末柱是算术差，不是可执行组合。MA701减仓40258手，占全12个挂牌月净减51279手的78.5%，仍有212130手。不能把减仓说成多头或自然人退出。[郑商所交割资格](https://www.czce.com.cn/cn/uploadfile/2024/11/19/20241119164103490.pdf#page=2)与[现行合约对应细则](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207154824122.pdf#page=2)下，不能假定无资格参与者能将1月升水持有至交割。

竞争解释是到港错位、局部提货或交割临近，而非持续短缺。最能区分的是同批华东库区恢复**实际入可用库**后的库存与消耗：补货后仍去库且提货/现货成交验证，临时错位解释才变弱；补货后累库、现货松动，则撤掉多近空远研究假设。若基本面通过而同步2–3月差不走阔，还只有产业判断；若月差已大幅拉宽才有证据，可能已没有足够剩余空间。

## 5. 产业链图

**甲醇—外采烯烃。** 华东去库可以由卸载少或消耗高导致。[广发期货署名简报](https://m.cngold.org/futures/zs10949391.html)提到港口部分 MTO 重启，但56.17%外采MTO样本开工是12/10而非17日；国内煤制供应可能回补，未证实有货能到华东。[太仓化销网 12/17 约14:30](https://www.huaxiaowang.com/index/quote/infoshow?id=194615) 3780–3800元/吨是现货报盘，不把它减去15:00三月期价当可套利基差。进库恢复会先压临近月份，需求持续才可能把紧张推到2月。

**原油—炼厂—LPG。** [PG逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-007.json) PG2702−PG2703 同收盘277→437元/吨，结算262→345；同样算PG2701−PG2702，收盘291→301、结算282→268，不能用主力换腿说全曲线变陡。Wind登记仓单7444→7078，和[EIA 12/16 U.S.丙烷/丙烯库存](https://www.eia.gov/dnav/pet/pet_stoc_wstk_a_EPLLPZ_SAXP_mbbl_w.htm)100439→97216千桶，各说明局部，但不能换算成中国可进口、可交割吨数。[SC2702−2703 Wind原件](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-005.json)收盘3.7→6.6、结算3.4→2.9元/桶；[国家统计局12/15](https://www.stats.gov.cn/sj/zxfb/202612/t20261215_1966079.html)11月规上原油加工5899万吨、同比−3.1%，不是成品油成交。查中国2月替代船期和到岸实际报价；若正常化，把PG走强视为共同油价/运费冲击的解释仍成立。

**PX—PTA—聚酯。** 以 [郑商所投教](https://www.czce.com.cn/cn/rootfiles/2021/12/30/1640081938754265-1640081938763919.pdf#page=8)0.655吨 PX／吨 PTA 作近似，[TA703原件](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-011.json)−0.655×[PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-009.json) 盘面残差同收543.22→578.81元/吨，扩35.59元；结算544.66→562.44，扩17.78。按同收原料系数须高过312/422≈0.739才使这一天的残差变负。不是工厂吨利润，未计物流、能源、采购基差、税差等。[Wind PTA仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-018.json)13249→1717，减约87.0%原生登记量；未获交易所逐库原件，分不清注销、移库和实物流出。比较合规可交割仓单与现货成交、下游产销，不能拿仓单日降当裸多触发。公司端未取得足够可比的实际采购与实现价，保留产业残差，不添个股候选。

## 6. 统一机会榜

**本期空榜。** MA702/MA703、PG2702/PG2703、TA703与PX703分别可表达区域补货、船期、加工成本，但无可核的持有期损益及退出区间。甲醇优先研究是因为有可证伪的入库检验，不是投资评分最高；LPG当天价差已扩160元，后续只有重复确认未必有剩余赔率；PTA仓单尚无法解释，三个能化工具可能同时暴露于油价与运输。下一验证：核实同一华东样本港的实际可用入库以及补进后的库存和可比2—3月盘口。

## 7. 最多三张完整研究／交易卡

没有合格交易卡。只做工具比较：甲醇 2–3 月等吨比 1–3 月少一层1月交割窗口限制，但新的近腿 MA702 本身先要核日期。[现行郑商所细则](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207154824122.pdf#page=1)10吨/手、报价变动1元/吨。纯成本敏感度：一手多 MA702、一手空 MA703，四次成交每次假设1元/吨滑点及2元费用，总48元即要走阔4.8元/吨才覆盖；滑点2元时总88元即8.8元/吨。收盘差由84到89的5元仅勉强越过第一种、过不了第二种。这不是经纪实时报价，也不把已经发生的5元当未来可赚。即便华东确实去库，若都是即期紧张或3月随油化涨得更急，2–3月仍可能亏；先成交一腿还承担跳空。缺同期报价、后续可证价格区间与尾部退出，不给限价或条件建仓，空仓只放弃可能先走的一段。

合约时钟也不作假定：[商品上下文](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/commodity_context.json)所沿 Wind 元数据中个别近月日期和春节/元旦、交易所第十交易日规则不相容。MA702 的供应商2/12在假期内，未获当年逐月交易所确认；不要用临时倒数日给仓位许可。

## 8. 商品期权专项

[SC 原始期权腿](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/options_INE_SC/part-001.json) SC2702C560，17日14:59:55历史买/卖35.25/38.00元/桶、各一手，日结30.50。按[上期能源](https://www.ine.cn/products/option/energyandchemical/sc_o/)单位1000桶/手，假设历史卖价成交，毛权利金38000元，到期盈亏平衡598元/桶，较标的收盘579.30还需18.70元。到期涨到590仍亏8000元，平盘亏18700元，低于或等于560亏38000元，皆未计费用；是到期算术，不是计划提前退场的损益。Wind该腿IV42.22%不能直接跟回看20日实现38.24%证明贵；时间损耗、事件后IV下降与一档深度都可让方向正确仍亏损。无同期限新价，不报提前退出估值，也不卖裸波动。

[MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/options_CZCE_MA/part-001.json)与[TA703样本](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/options_CZCE_TA/part-001.json)标2月11日到期，与[国务院2月5–13日春节假期](https://www.forestry.gov.cn/lyj/1/szxx/20261105/695102.html)冲突；[交易所期权规则](https://www.czce.com.cn/cn/rootfiles/2024/03/26/1708572241789969-1708572241836105.pdf#page=14)另按交易日确定。MA703八腿均填同日、六腿有量，有效报价不等于有效到期参数。MA703 K3150历史一档认购191/197、认沽138/141.5，买两腿338.5、卖两腿329，毛档差9.5元/吨（95元/组）还没算经纪费；历史同时钟不是今晚可成交。不用错误日期支持IV、Greeks、期限比较或卖波动，即使修正日期也不能用3月期权代替2月对3月的价差观点。

## 9. 下一合法交易窗口风险地图

12/17周四21:00起为12/18交易日夜盘。截至19:44仍未来；[甲醇期货细则](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207154824122.pdf#page=1)和[甲醇期权官方夜盘通知](https://www.czce.com.cn/cn/rootfiles/2020/08/10/1597083031171103-1597083031187404.pdf#page=1)均至23:00，原油夜盘至02:30，[上期所时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)可核其他品种；集运无夜盘，18日09:00日盘。若海外冲击推动共同高开，先区分普涨和具体期限独立分化，甲醇的实物流量仍不能由价格代填。[EC合约原件](https://github.com/farfromexact/China-Commodities-Engine/blob/daccc1373d757dc8bb27e0f2d3e389f6b5689d01/data/chat/futures/part-004.json)12月收2827、量130手，1月收3739.5、量22062手，不借1月深度假装12月好退出。

## 10. 未来24小时／7天事件

| 北京时间 | 改判证据 |
|---|---|
| 12/17 21:00起至18日收盘 | 查 MA702/703 同步两腿、太仓可比现货及实际入库；盘口只解决是否能观察报价差，实物流量才区分两种去库机制。卸货未获可靠排期，不假设明天肯定到。 |
| 12/17 23:30、12/24 01:00 | [EIA天然气库存](https://ir.eia.gov/ngs/schedule.html)常规10:30 EST，圣诞周12/23 12:00 EST。北美取暖库存变动，缺装船/到岸映射不是中国2月甲醇或LPG信号。 |
| 12/23 23:30（按当期安排核） | [EIA石油周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)分看丙烷与原油、库存与进出口。美国库存再降，仅在目的地是中国的可替代货发生变化才改工具。 |
| 下一次港口周报实际发布后 | 看卸入可用库后是否仍去库、什么在消耗；清点PTA逐库仓单性质，不接受原口径未变但叙事升级。 |

## 11. 最终行动四行

A. **现在：继续空仓。** 近端实物紧张能否跨期未确认，能化普涨不独立证明供给持续收缩。  
B. **等待：** MA702−MA703仅列研究，实际补货仍去库、同步价差印证再重估成本和退出，不自动建仓。  
C. **观察：** 21:00以后区分共同冲击与期限分化；华东实际入库、库存与提货是核心。  
D. **回避：** 拿1月交割升水、已快速扩宽的PG月差或到期存疑的703期权参数追价。
