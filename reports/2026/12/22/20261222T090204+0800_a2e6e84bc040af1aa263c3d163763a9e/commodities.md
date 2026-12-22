# 中国商品 Radar｜欧线运价还在涨，空近月要赌哪一周的船？

规则 v26　｜　北京时间截点 2026-12-22 08:31  
[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/radar_manifest.json) `50f5091e38cb64273c2e27d0ddb18f989275ff5c`，12月22日08:23入库。国内合约取Wind，海外及产业事实单列出处。

## 1. 一句话结论

**继续空仓。** 高价货推迟一周离港就可能让欧线空头由盈转亏。【C1｜触发12月22日连续竞价买一≥2880、买卖差≤2点且总成本≤400元时仅重估；撤销卖一≥2910、已知定盘修订或当日收盘】

## 2. 数据质量与覆盖数表

| 可以回答的问题 | 已核范围与时间 | 结论边界 |
|---|---|---|
| 哪些合约真在涨，资金是否只在换月 | [21日15时日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/latest.json)与[18日原件](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/snapshots/2026-12-18.json)逐月对齐，77个品种、806份期货合约，无新增退出，前结均衔接。按[合约资料](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/contract_meta.json)核[单位与乘数](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/contract_terms.json)。 | 77个主力均未切换。PG2702所在品种的近次月组合已变，不拼接两组月差。持仓变化只度量未平仓合约。 |
| 隔夜市场改了什么 | [22日交易日夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/night_session/latest.json)08:23生成。806份中500份有成交末值，306份没有正成交夜线。77个主力中21日23:00有42个，22日01:00有10个、02:30有3个。 | 采用最后一根已完成的有成交五分钟线，未核为交易所最终收盘。22个主力无夜价，含无夜盘品种。全表无可用夜盘持仓，22日日盘尚未开始。 |
| 波动率能否定价 | [21日期权](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/options/latest.json)字段更新至16:13，覆盖64个品种，每种一个到期，共450份抽样合约。成交360份，零成交90份，成交量未知0份。[参数覆盖](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/radar_screen.json)中全样本IV、Delta、Gamma分别358、437、437份，有成交组分别358、360、360份。 | 仅支持局部截面。郑商所110份、大商所116份结算均等于昨结。与[18日](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/options/snapshots/2026-12-18.json.gz)及[21日](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/options/snapshots/2026-12-21.json.gz)共同的42、62份逐份比，收、结、持仓均重复，成交量却有29、53份变化。这两组不作权利金依据。 |

订舱价截至18日，离港结算指数截至21日，上海、江苏铜库存为21日机构统计，生猪样本早至上旬。第4、5章按各自观测期判断，低频数据只约束方向。仓单沿用品种原生数量。

## 3. 商品仪表盘

[同约日盘与持仓拆分](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/commodity_context.json)均取21日对18日，[五日](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/snapshots/2026-12-14.json)为21日结算对14日结算。变动单位为%，持仓为手。夜间括号按同一末值对21日收盘、结算分别计算。欧线用点，原油用元/桶，白银用元/千克，黄金用元/克，其余用元/吨。

| 板块与主力 | 收盘 / 结算 | 收对收 / 结对结 | 五日 | 主力 / 各月持仓增减 | 夜盘末值、时刻及两种涨跌 |
|---|---:|---:|---:|---:|---:|
| [欧线 EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-020.json) | 3806.5 / 3795 | -0.87 / +0.46 | +5.37 | -1582 / +169 | — |
| [原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-020.json) | 576.7 / 584.6 | -0.98 / +0.50 | +7.33 | +313 / -541 | 577.9 02:30（+0.21/-1.15） |
| [对二甲苯 PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-018.json) | 8218 / 8262 | -0.77 / -0.98 | +6.28 | -1214 / -6079 | 8250 23:00（+0.39/-0.15） |
| [PTA TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-018.json) | 5940 / 5978 | -1.13 / -1.39 | +4.62 | -36517 / -102701 | 5956 23:00（+0.27/-0.37） |
| [玻璃 FG703](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-017.json) | 923 / 908 | +5.01 / +1.91 | +6.20 | +147182 / +126706 | 917 23:00（-0.65/+0.99） |
| [纯碱 SA705](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-018.json) | 1030 / 1021 | +2.08 / +1.69 | +3.24 | +43471 / +60434 | 1026 23:00（-0.39/+0.49） |
| [铁矿石 I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-019.json) | 614.5 / 619.5 | -1.52 / -0.88 | -0.96 | +46862 / +47221 | 620.5 23:00（+0.98/+0.16） |
| [多晶硅 PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-020.json) | 34925 / 35450 | -1.34 / +2.69 | +10.09 | +4636 / +5827 | — |
| [碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-020.json) | 89800 / 90120 | -1.86 / -1.81 | +6.27 | +1242 / -1667 | — |
| [铜 CU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-020.json) | 92220 / 91760 | +1.47 / +0.66 | +2.75 | +2578 / -11679 | 91760 01:00（-0.50/+0.00） |
| [白银 AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-020.json) | 10263 / 10239 | +0.46 / -1.08 | -0.50 | -5373 / -3244 | 10041 02:30（-2.16/-1.93） |
| [黄金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-020.json) | 790.66 / 790.32 | -0.43 / -0.91 | -1.23 | -1755 / +687 | 783.84 02:30（-0.86/-0.82） |
| [豆粕 M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-019.json) | 2964 / 2936 | +2.14 / +1.38 | +1.42 | +51525 / +14680 | 2972 23:00（+0.27/+1.23） |
| [棕榈油 P2705](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-019.json) | 9376 / 9286 | +2.47 / +0.85 | +4.67 | +27712 / +31386 | 9328 23:00（-0.51/+0.45） |
| [生猪 LH2703](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-019.json) | 8635 / 8650 | -0.23 / -0.86 | -4.10 | +908 / -1013 | — |

**强势集中在玻璃、油粕，铁矿和聚酯原料日盘偏弱。** 玻璃和纯碱收盘涨幅都超过结算涨幅，近夜又从高位回落。多晶硅五日结算涨10.09%，单日结算涨2.69%却收跌1.34%，追涨者买到的动量已经弱于结算曲线。铜二月增仓、全月合计减仓，不能算新钱全面涌入。

全部77个主力，剔除任一端为零或缺失后，日涨跌两种口径反号13/71、同号58，另6个含零、缺失0。两种持仓增减反号21/72、同号51，另5个含零、缺失0。夜价对日收26涨27跌2平，改用日结与日收对比的符号相反21/51、相同30，另4个含零、22个缺失。

[周五夜盘归周一](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/night_session/2026-12-21.json)，[周一夜盘归周二](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/night_session/latest.json)。用价格增量拆开两个交易日，不能把周二夜间的变化填回周一。

| 合约 | 18日日收 → 周五夜末 → 21日日收 → 周一夜末 | 三段增量 |
|---|---|---|
| FG703 | 879 → 896 → 923 → 917 | +17 / +27 / -6 |
| SC2702 | 582.4 → 587.4 → 576.7 → 577.9 | +5 / -10.7 / +1.2 |
| AG2702 | 10216 → 10284 → 10263 → 10041 | +68 / -21 / -222 |
| CU2702 | 90880 → 91210 → 92220 → 91760 | +330 / +1010 / -460 |
| TA703 | 6008 → 6024 → 5940 → 5956 | +16 / -84 / +16 |
| PX703 | 8282 → 8322 → 8218 → 8250 | +40 / -104 / +32 |

玻璃夜间较日结仍涨0.99%，实际比15时低6元。原油刚好相反，较日结跌1.15%却已反弹1.2元。白银日收小涨靠的是周五夜间，随后两个时段持续回吐。

## 4. 当前供需与合约定价的分歧

**欧线期货还有一次定盘。只要高价货比预想晚一周离港，做空就可能由盈转亏。** 以下公开资料于北京时间12月22日08:33—08:48检索，采用08:31前已披露的内容。价格另取本批Wind原件。

[上期能源交割细则第216—220条，7月25日起施行](https://www.shfe.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)规定，EC2612按最后三次欧线SCFIS的算术平均值现金交割。[发布日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)和[6月修订的编制规则](https://www.sse.sh.cn/cninfo/notice/index/202606/P020260618666003631655.pdf#page=9)把日期锁在12月14、21、28日。周一00:00—13:00采集前一周周一至周日实际离港船次的结算运价，15:05发布。[上海航运交易研究所历史表](https://www.sse.net.cn/index/scfisTrace)显示前两次为2497.00和2900.68点，第二次涨16.17%，公布时12月21日期货已收盘。

按[EC2612日收2833、结算2829.5](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/futures/part-004.json)，末次分别需3101.32、3090.82点才能令三次均值等于参考价。前者还需涨6.92%。这是用收盘后已知数更新的保本线，不能说交易者收盘前已看见2900.68。若每手总摩擦400元，按[标准合约每点50元](https://www.shfe.com.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html)折8点，则从2833做空的末次保本线降至3077.32，涨6.09%就会耗尽空间。

**哪批货进入12月28日？** 用订舱运价SCFI周变动做时滞检验。按[2月5日箱型权重公告](https://www.sse.net.cn/cninfo/notice/index/202602/t20260205_1413378.jsp)的25%和75%近似加权两类箱型涨幅，表中美元价取次日刊登的上海航交所周报和航运界报道，均为上海至欧洲基本港海运费及附加费。[SCFI公开表](https://www.sse.net.cn/index/singleIndex?indexType=scfi)在所取页面未显示分项数值。这里比较涨幅，不能把美元运价直接折成指数点。

| 订舱观测及来源 | 20尺美元/TEU | 40尺美元/FEU | 两种涨幅加权 | 10天后SCFIS实测周变动 |
|---|---:|---:|---:|---:|
| [11月20日周报](https://finance.sina.com.cn/roll/2026-11-21/doc-iniznakq9877477.shtml) | 2253 | 3356 | 基期 | 11月30日2190.87点 |
| [11月27日航运界](https://m.sohu.com/a/1107581130_122014422) | 2435 | 3745 | +10.71% | 12月7日+3.56% |
| [12月4日周报](https://finance.sina.com.cn/roll/2026-12-05/doc-inkazwav4784797.shtml) | 2623 | 4063 | +8.30% | 12月14日+10.06% |
| [12月11日周报](https://finance.sina.com.cn/roll/2026-12-12/doc-inkcvtyv5949457.shtml) | 2969 | 4707 | +15.19% | 12月21日+16.17% |
| [12月18日航运界](https://finance.sina.com.cn/money/future/wemedia/2026-12-19/doc-inkerrwx8929809.shtml) | 3049 | 4859 | +3.10% | 12月28日待定 |

三个已知周次，错开10天的平均绝对误差3.30个百分点，错开3天为7.65个百分点。只看最后两次、让17天也能参加比较，10天误差1.37、17天4.26、3天9.10个百分点。近两次更像订舱后下一周离港，但三次中有一次偏离7.16个百分点。**我的倾向是运价仍涨、涨速放缓。样本不足以据此开仓。** 对末次若用12月18日的涨幅，得2990.47点，交割均值2796.05。若用12月11日的涨幅，得3341.16点，均值2912.95。两种涨幅线性混合，较早一周只需贡献约24.8%的权重，2833空头就会失去净收益。该权重是情景参数，无法从三次定盘识别出实际份额。

## 5. 产业链图

**海运｜船司提价有成交支持，最大疑问是其中多少已经进了第二次定盘。** MSC远东至北欧的[11月11日公告](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-nwc-mediterranean-and-black-sea)和[11月25日公告](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-north-europe-mediterranean-and-black-sea)显示，12月1—14日与15—31日的20/40尺公告运价从3220/4600升至3920/5600美元，均涨21.74%，另有附加费。21日定盘覆盖14—20日，已横跨两档报价，把涨幅全额计入下一期有重复计算风险。船司可受益于高价舱位实际出运，未锁定采购成本的货代先承受压力。[马士基12月10日宣布](https://www.maersk.com/news/articles/2026/12/10/far-east-to-north-europe-mediterranean)的新一轮提价1月4日才生效，影响更偏向EC2701。该月[日收3806.5](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/futures/part-004.json)比最新单次定盘高31.23%，整个1月交割样本都要重新形成，不能借12月均值做无风险跨月。

最强反证来自[Drewry 12月17日运价评估](https://www.drewry.co.uk/maritime-research-opinion-browser/world-container-index-assessed-by-drewry)。上海至鹿特丹40尺运价涨15%至4869美元，亚欧及地中海航线下一周公告停航从3班减至1班。[其方法说明](https://www.drewry.co.uk/logistics-executive-briefing/world-container-index-methodology)采用已达成、正在或预计出运的协议价，有效期7天至1个月。若公告兑现且有效舱位回升，运价有望降温，但高价货完全可能尚未离港。若其他贡献不变，按2880做空的成本后保本涨幅10.95%，只需这15%增幅尚有73.0%的有效贡献落进末次。极简反例是两箱型原分指数相等、40尺全线涨15%、20尺持平，则合计涨11.25%，每手反亏约145元。[编制规则中的定基权重](https://www.sse.sh.cn/cninfo/notice/index/202606/P020260618666003631655.pdf#page=9)不等于当周贡献，单港也不能代表欧洲全部基本港。

**精铜｜近月货源紧，提货与物流延误比终端全面抢货更能解释地域反差。** [SMM 12月21日10:10](https://news.smm.cn/live/detail/A72SCKXV4G2SCSKU4UQSBMNWQTZO2K7GK3HWI4Q)称上海、江苏社会库存较17日各减约1.8万、0.7万吨，涉及交割后提货、进口延误及雨雪阻运。[同日午讯](https://news.smm.cn/keywords/%E5%8D%88%E8%AE%AF)里广东平水铜对当月升2700元/吨、持平，华北1号电解铜平均升1400、降300。品质、地域与时段不同，只看各自方向。[Wind仓单记录](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/futures/part-019.json)中铜从18日13406降至21日11375，减2031，降15.15%，原生单位未核成吨，与社库不相加。该分片下文同用，均为品种口径，未用交易所原表复核。

[CU2701减CU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/futures/part-002.json)日结93870−91760＝2110，日收94240−92220＝2020，[22日01:00两腿末根五分钟线](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/night/part-006.json)为94100−91760＝2340元/吨。按年息3%、30天估算，提前持货另耗约232元/吨，已持有铜的企业若可卖近买远，须衡量暂时缺货的停产代价会否超过价差及节省的持有成本。若进口补到且升水跨区回落，月差有压缩空间。若可交割货继续减少，反套要承担挤仓损失。近月持仓减12387手，次月增2578手、[12个月净减11679手](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/commodity_context.json)，不能据此判定资金在追多。

**PX到PTA再到聚酯｜原料强，聚酯厂减产，三月加工价差已先缩。** [广发期货12月18日转引](https://finance.sina.com.cn/money/future/fmnews/2026-12-18/doc-inkephrn3181641.shtml)的17日PTA和聚酯负荷为71.6%和76%，[国元期货12月19日周报](https://news.10jqka.com.cn/20261219/c683062742.shtml)称PX检修、PTA累库、聚酯降负荷并存。按[郑商所《PTA期货投教材料》第8页PX小节](https://www.czce.com.cn/cn/rootfiles/2021/12/30/1640081938754265-1640081938763919.pdf#page=8)，每吨PTA耗PX约0.655吨，以[TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/futures/part-011.json)减0.655倍[PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/futures/part-009.json)，上个交易日结算价差596.68，21日结算566.39、收盘557.21，23:00的[5956](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/night/part-024.json)与[8250](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/night/part-018.json)对应552.25元/吨。这是原料价差，尚需扣辅材、能耗和运输等。[华润材料2024年合同](https://static.cninfo.com.cn/finalpage/2024-05-24/1220156277.PDF#page=7)曾按0.654和月均价结算，袋装、槽车分别再扣10、40元。系数改为0.654，夜间价差上移8.25至560.50元/吨，日收也改为565.428，仍收缩4.928元，与原系数下收缩4.96元方向一致。工厂实际利润取决于结算期及其他成本。

[两品种每手各5吨](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/contract_terms.json)，若用空3手PTA、多2手PX近似，仍多出0.175吨PX敞口。从日收到夜间，空腿亏240元、多腿赚320元，整组80元即可被十次单手交易各8元摩擦吃尽。18、21日[Wind仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/futures/part-019.json)TA均1717、PX均0，无法独立证实累库。若PX装置先复产、PTA装置仍检修，原料走弱可能反令价差回升。暂不追空。

**饲料到生猪｜短期猪价承压，远月进一步下跌又会加速淘汰。** [农业农村部12月16日公布的500县样本](https://xmsyj.moa.gov.cn/jcyj/202612/t20261216_6490325.htm)中，10日生猪10.20元/公斤、周跌1.1%，育肥猪配合料3.34元、持平。[18日公布的7—13日屠企收购价](https://xmsyj.moa.gov.cn/jcyj/202612/t20261218_6490444.htm)11.13元、跌0.8%。[统计局12月14日公布](https://www.stats.gov.cn/zwfwck/sjfb/202612/t20261214_1966062.html)的上旬外三元9.7元，和[21日LH2703收盘8635元/吨](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/futures/part-007.json)差约11%，不可作同日交割基差。静态按饲料价格不变，每公斤增重要用2.59公斤饲料就会吃完三月每公斤售价，还未算仔猪和防疫。旧样本只能给出饲料承受线。实际料肉比、原料长约未核，不能推企业必亏。[LH2701与LH2703结算](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/futures/part-007.json)仅差55元/吨。若后续出栏继续前置、仔猪价走弱，近月承压，后续补栏不足却可能托住远月，不在此处追空三月。

## 6. 统一机会榜

**空仓优先。** 只有欧线近月值得保留一张研究卡，价格到位也只能复核，尚不能把运价判断转换成交易。

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| C1 | EC2612 空1 | EC2612=2833指数点×50@2026-12-21 15:00日收 | 至12月28日现金交割 | 未评分（离港时滞反转盈亏，缺独立验证） | 商品1层/低 | 受限 | 【C1｜触发12月22日连续竞价买一≥2880、买卖差≤2点且总成本≤400元时仅重估；撤销卖一≥2910、已知定盘修订或当日收盘】 |

实体层只有订舱涨幅放缓和停航减少支持向下修正，协议价仍强。[12月合约日成交194手、持仓895手，1月成交11890手、持仓23952手](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/futures/part-004.json)。[相邻交易日相同7个月份](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/commodity_context.json)合计持仓47708升到47877，12月减114、1月减1582、3月增1791手。[1月主力](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-020.json)收盘对前收跌0.87%，结算对昨结涨0.46%，不构成方向确认。月差受不同定盘窗口影响，海外运价是同一冲击，未取得独立期权支持。按2833的净赔率偏低，2880的假设不提高当前评价。

## 7. 最多三张完整研究／交易卡

**【C1】EC2612只研究，不开仓。** 2833收盘后，第二次定盘走强。一旦近月跳涨，报价改善和预期离港价上修可能同时发生。下表只衡量错过与误判各自的代价。

| 要素 | 研究设定 |
|---|---|
| 合约和期限 | [EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/contract_meta.json)，假设空1手。[12月21日15:00收2833](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/futures/part-004.json)，按[1月16日发布的标准合约](https://www.shfe.com.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html)每手每点50元，半点一跳25元。[同版参数表](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/contract_terms.json)只覆盖主力EC2701，非主力目录乘数缺失，按正式合约单独核定。12月22日至28日共5个交易日，现金了结，不展期。 |
| 观察和失效 | 依【C1】。22日09:00起按交易所逐笔最优报价同一快照核双方各至少1手，撤销项优先，出现后不恢复。缺顺序记录则无法判定。目前会话未开始。22日收盘撤销只针对尚未触发的当日观察，已触发也仅复核一次。若买一为B、卖一为A，需0.5≤A−B≤2且A低于2910，故B可在2880至2909之间。若买一停在2833，即使运价按基准兑现也不会触发复核。 |
| 损益模拟 | 取最不利的重估价2880。目标是交割均值2796.05，不假定盘中能买回。假设22日成交，止损延续至28日收市。其间每个交易日连续竞价逐笔监控，卖一首次≥2910或已知定盘修订即按首次可成交价退出，隔夜跳空不保证止损价。已退出不再计交割。若始终无法退出，仍须承受收市后公布的末次定盘。 |
| 成本和资金 | 每手统一预留400元，期货现金结算无运费、汇兑和滚仓。在2880，名义14.4万元。22%保证金约31680元，升至30%约43200元，另计逐日盯市。 |

**成本能否守住？** [2024年8月22日上期能源费率通知转引](https://finance.sina.cn/futuremarket/qszx/2024-08-22/detail-inckpkpm8974931.d.html)与[12月21日23:01更新的宽源量化分合约表](https://www.quantcont.com/shouxufei/heyue/ec)支持按开仓万六估86.4元，若当日2910止损按平今万十二估174.6元。假设冲击和滑点合计4跳100元，按成交价计算、不重复扣买卖差，当日止损共约361元，未含经纪加收。若持至交割，按43200元、年息3%占用6个自然日约21.3元。[上期能源2025年12月22日通知](https://www.shfe.com.cn/publicnotice/notice/202512/t20251222_829852.html)明确欧线不在2026年交割费减免范围，[首次交割问答](https://jrj.sh.gov.cn/SC212/20240425/107110ffe6b9401abaa8bf260b881bb5.html)曾列万分之0.2，暂按约3元试算，连开仓及同额冲击准备合计约211元。**平今费和六日资金费分属两条路径**，400元采用两者都预留的保守口径，尚余17.7元给经纪加收，属于统一压力预算。费率及深度仍需核实，不能保证预算覆盖退出冲击。

**同一手的退出结果**按“（空头成交价−退出价）×50−400”计算，均为人民币元。交割情景按未取整均值计算，尾数以交易所为准。

| 退出情景 | 退出点位 | 2833参考 | 2880重估 |
|---|---:|---:|---:|
| 好，末次持平 | 2766.12 | +2944 | +5294 |
| 中，按10天传导 | 2796.05 | +1447 | +3797 |
| 中偏坏，叠加观测到的最大向上偏差1.76个百分点 | 2813.06 | +597 | +2947 |
| 坏，按17天传导，收盘后才见高定盘 | 2912.95 | −4397 | −2047 |
| 先按计划价止损 | 2910 | −4250 | −1900 |
| 跳空后才可买回 | 2950 | −6250 | −3900 |

2910取17天情景下方的整数风险线。只比较基准和计划止损，参考价净盈亏比0.34、两状态保本胜率74.6%，重估价为2.00和33.3%。这些阈值不含提前退出和尾部，无法估出实际胜率。若运价判断最终正确却先碰止损，亏损仍按止损行。若定盘修订恰在原成交价平仓，两列均亏400元。

**为何只在2880附近重估？** 主观要求在中偏坏情景下净利仍有计划损失的1.5倍。则成交价至少为（2813.06＋1.5×2910）÷2.5＋8＝2879.22点，半点向上取到2879.5，再多留一跳。盘口价差上限取4跳用于筛掉明显过宽的报价，不能保证退出滑点。2880时总成本超过439元便不合要求，600元只剩1.31倍。

**如果交割估值与期价等幅上修，空头就没有合格价位。** 从2833涨到2880多出的47点，只要末次预期上修141点就会被完全抵消。仍按上表中偏坏情景，交割均值升至2813.06＋47＝2860.06。若此后预期冻结，用表内两位小数计算，门槛升至2898.02，按半点向上取到2898.5。若自2833起每多1点，预期交割均值也多1点，中偏坏净利就始终约597元。要覆盖1.5倍计划损失，须满足596.84≥1.5×〔50×（2910−买一）＋400〕，即买一至少2910.04，超过观察上限2909。即使只考虑17天传导，门槛也已到2919.18。没有能区分两周、两种箱型和多港实际离港结算的证据，就不能把跳涨幅度全算做空头的安全余量。**这一点足以否决开仓。**

**其他表达与尾部。** 同期反做多1手EC2612，假设同样在2880成交、30点风险、400元成本，长滞后交割只净赚1247元，计划净损1900元。换空[EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/futures/part-004.json)，按日收3806.5对照至28日，以21日低高3753/3850作主观回落和失效情景，每点50元，假定非日内退出，开平各万六共约230元、滑点4点200元、资金及加收70元，合计500元，净赚2175或亏2675元，横盘亏500元。1月并无同期强制收敛。空仓增量损益为零，胜在不承受12月最后一次定盘和1月宣涨的共同风险。

按[上期能源9月21日点名EC2612的通知](https://www.shfe.com.cn/publicnotice/notice/202609/t20260921_833507.html)、[风控第5、10、16、85—86条](https://www.shfe.cn/regulation/ineregulation/businessmethods/riskcontrol/202607/t20260721_832649.html)及上述更新表，常态按20%板、22%保证金估算，23日结算按临近交割30%计。若22日按前结2829.5形成上行单边市、结算亦在3395附近，次日按加3个百分点至23%压测，保证金至少25%，与到期阶梯取高。再封板约4176点。2880空头一板、两板损失约2.62万、6.52万元，2833则约2.85万、6.75万元，均含400元预留。两板后若按30%计，保证金占用另达约6.26万元，盯市亏损已超过初始保证金。单边市可能完全买不回，动态提保、限仓和强平可改变结果，计划损失不是上限。

## 8. 商品期权专项

**白银先放弃双买。** 若押注单边下跌，买入认沽比同时买两边更贴近判断。若没有方向优势，过去二十天的波动幅度无法证明新一周的双买收益能够覆盖损耗。

[上期所合约说明](https://www.shfe.com.cn/content/2022_rb_ag_options/index.html)及[AG2702抽样原件](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/options/latest_shards/2026-12-21/SHFE/AG.json.gz)显示，标的是二月期货，每手15千克，美式，2027年1月25日到期。21日30份中26份有成交。按日结10239最近档10200，认购与认沽收盘630、564，供应商IV为46.61%、46.37%，均值46.49%。按收盘10263改选10300，均值46.09%。取绝对Delta距0.25不超过0.05的最近点，C11500为0.2458、47.43%，P9400为−0.2494、49.01%。购减沽为−1.58个百分点，两翼均值高出10200平值1.73个百分点。C12000有10619手持仓，不能推断卖方身份。仅此到期，无期限比较。

同约[11月24日至12月21日](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/report/part-020.json)20个连续日结算收益率的[样本标准差年化](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/market_state_latest.json)为50.00%（乘√252），高于平值3.51个百分点。实际波动来自过去，[23日21:30美国11月个人消费支出价格指数](https://www.bea.gov/news/2026/personal-income-and-outlays-october-2026)与圣诞流动性只带来风险窗口。[21日Wind白银仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/futures/part-019.json)从1235139降至1234086，约减0.085%。[路透21日纽约时段](https://www.reuters.com/world/india/gold-rises-softer-dollar-ahead-key-us-inflation-data-2026-12-21/)现货银跌1.8%至42.11美元/盎司，与沪银时段重叠，不另加一遍跌幅。两者都不足以支持下一周持续大波动。

**重选行权价再算成本。** [22日02:30的10041](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/night/part-001.json)距离10000更近。21日AG2702C10000和AG2702P10000收736、465，合18015元/组。14:59:59.5与14:59:55.5两腿各自买卖盘718/771.5、466/468.5，卖价合计18600元，时间不同。旧Delta为+0.5977和−0.4005，不能照搬。

只测算从22日至29日持有七天、不调仓的各多1手。冻结该档21日IV 46.90%/46.21%，用期货美式二叉树1200步、年利率假设1.5%、实际天数/365，余34天降至27天。以10041重估两腿591.87、542.53元/千克，合约17016元/组，非可成交报价。按旧两腿合计买卖差56元/千克折840元，假设往返总摩擦900元，另以3%计融资约10元。选±6%作略低于历史一周波动尺度的主观压力，IV各移5个百分点作压力。下表是29日整组平仓净损益，单位元。

| 二月期货 | IV降5点 | 不变 | 升5点 |
|---|---:|---:|---:|
| 跌6% | −3121 | −1719 | −284 |
| 横盘 | −4380 | −2754 | −1129 |
| 涨6% | −1915 | −453 | +1046 |

在10041附近对标的上下各扰动0.1%，两腿模型Delta约+0.539、−0.460，组合略偏多。IV不变时七天净保本要下跌约8.90%或上涨6.69%。以50.00%×√(5/252)近似一周尺度，取7.04%重算，上行能赚约245元，下行却亏约1187元。下跌同时升波5点又能赚约185元。不能把过去一次大波动当成下周的分布。

即使跌对6%，IV持平时，组合退出价仅约1080.45元/千克，入场模型价须低至1019.86才保本。若单买同档沽，按该腿往返80元，约赚4038元，同成本假设下横盘亏1000元，涨6%亏4359元。空一手期货在下跌情景毛赚约9037元，反向同额毛亏，每千克10元的假定总摩擦另耗150元，跳空还要追保。若双买摩擦翻至1800元，表内唯一正值只余146元。模型价持到期仅看支付，扣成本前两端约8865.61与11134.39，实际行权会产生期货头寸。卖方虽收时间价值，急跌、连续涨停或成交消失时的风险不能靠一周九格估值封顶，故不反手卖波动。

## 9. 下一合法交易窗口风险地图

**12月22日周二，欧线首次能对第二次定盘重新报价。** [交易日与休市安排](https://www.shfe.com.cn/services/calenderandholidays/holiday/)、[上期所及上期能源时刻表](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)显示，EC日盘08:55—08:59申报，08:59—09:00撮合，连续竞价09:00—10:15、10:30—11:30、13:30—15:00。[欧线两个月份均无夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/50f5091e38cb64273c2e27d0ddb18f989275ff5c/data/chat/night/part-007.json)。船司的12月提价函早在11月已公开，15:05的结算指数则是收盘后新增。开盘跳升可能只是对已知高运价迟来的重估，也可能反映未离港高价货增加。处理依【C1】。

[PTA](https://www.czce.com.cn/cn/uploadfile/2024/09/05/20240905102348347.pdf#page=1)和[PX](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207143825910.pdf#page=1)在21日23:00、沪铜在22日01:00已结束归属22日的夜盘，09:00续市。[财联社22日01:53转引的伦敦21日收盘行情](https://qhweb.eastmoney.com/news/202612223960593179.html)报期铜12002美元/吨、日涨46美元，沪铜二月夜间较日收跌460元。[英国10月25日退出夏令时](https://www.nidirect.gov.uk/news/remember-put-clocks-back-weekend)，[LMEselect](https://www.lme.com/en/trading/trading-venues/trading-times)常规伦敦01:00—19:00即北京09:00至次日03:00，截点为伦敦00:31。快讯未列期限，不能当电子盘末笔，也不能把整日涨幅计作沪铜收盘后的增量。内外方向分歧增加开盘风险，缺同刻汇率、升贴水、运保及税费，不推进口套利。22日晚21:00如常规开市，铜和芳烃进入23日交易日，欧线仍无夜盘。

## 10. 未来24小时／7天事件

**最关键的检验在28日收盘以后。** 下列时间均为北京时间，观察值与本篇测算比较，不假设市场一致预期。

| 时间 | 影响及改判条件 |
|---|---|
| 22日开市至23日08:31 | 欧线按【C1】观察，日内关注船期、甩柜与实际离港。有高价船次从上周推迟到本周才支持长滞后，新增涨价函本身不够。铜看进口补到后华东社库与现货升水能否同时回落，雨雪持续则防近端再挤。 |
| 23日结算、23日23:30 | EC临近交割提保压缩承压空间。[EIA周度石油报告](https://www.eia.gov/petroleum/supply/weekly/schedule.php)按美东周三10:30常规时点换算。若原油去库同时成品油累库，不能把油价上涨外推成聚酯终端复苏，郑州当晚已收市。 |
| 24日09:30及其后 | [统计局发布预告](https://www.stats.gov.cn/sj/?qt=2026)给出时点，届时核对中旬流通价格是否更新。生猪若止跌、配合料仍稳，削弱继续追空理由。若猪价下跌且收购价同步转弱，再核验出栏压力。 |
| 25日及28日 | [LME圣诞及替代假日](https://www.lme.com/en/trading/trading-venues/trading-times)减弱外盘价格参照。25日按[SCFI惯例](https://www1.sse.net.cn/index/faqnew.jsp)15:00附近复核订舱，遇另行调整从公告。涨速重新上行有利于远月，无法据此确认28日离港样本。 |
| 28日15:00、15:05、15:30 | EC2612停止交易后才计划发布末次SCFIS。按【C1】的2880反事实，3218.32点为成本后盈亏分界。按[交割细则第218—219条](https://www.shfe.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)，15:30前未发布时能源中心可另定，15:30后已确定的交割结算价不再调整。届时只能检验判断，不能回到收盘价成交。 |

## 11. 最终行动四行

A. 继续空仓。第二次定盘可能已计入部分提价，剩下的高价货占比仍能翻转欧线空头盈亏。  
B. 【C1】仅按第6章完整条件重新估值，核对剩余定盘与可承受的离港延迟。  
C. 22日看实际离港和甩柜，25日对照订舱价格，28日15:05用末次定盘检验判断。  
D. 回避追空近月铜、追空PTA加工价差和沪银双买。近端缺货、价差组合的交易摩擦与时间损耗都可能侵蚀预想收益。
