# 商品 Radar｜沪铝库存回升，能交割的货增加了吗？

北京时间信息截点为2026年12月13日00:26。中国行情取自 [China-Commodities-Engine 本批清单](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/manifest.json)，固定提交 `a4914369983c7700cd5045065bd28ee6ffd5ea1e`，12月12日22:45发布。外部资料于12月13日00:29起回查，仅使用截点前已公开的内容。下文时间均为北京时间，国外交易日另注。

## 1. 一句话结论

**继续空仓。** [沪铝两库增货却没增仓单](https://market.cnal.com/shfe/2026/12-11/1796974201673695.shtml)。等仓单恢复、社库止降且1月仍贵375—385元/吨，再考虑空AL2701、多AL2702，近端继续收紧就撤。

## 2. 数据质量与覆盖数表

**可以比较相同月份的价格、持仓和库存，单月增仓无法说明整个品种的资金方向。** 仓内77个品种与另行核查的挂牌品种分开统计。

|范围|可用证据|如何使用|
|---|---|---|
|[12月11日日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/radar_screen.json)与[10日前值](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/snapshots/2026-12-10.json)|两日806份期货合约一一对应，无进出或缺仓，11日昨结全部匹配10日结算。[期货字段](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-021.json)更新至12日10:50|同合约算收益。玻璃、瓶片、PTA、多晶硅换主，[10组近月配对变动、6个品种凑不齐两腿](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_context.json)，不续接旧价差|
|[周五夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-001.json)|526份合约有正成交五分钟末值，主力55个。另280份没有正成交夜线，含无夜盘品种。12日08:46生成，交易日为14日|主力末值在11日23:00、12日01:00或02:30，非交易所终收。55个主力对日收21涨33跌1平。夜盘持仓未知|
|[期权样本](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/options_quality/part-001.json)及[成交与盘口](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_details/part-007.json)|11日64个品种，从[5,194份目录合约](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/options_index/part-002.json)中抽取466份，IV、Delta、Gamma有效数分别381、438、439。有成交381份，三项均381/381，零成交85份，量未知0。日盘末次双边421、单边35、无记录10|[纯碱SA705](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/options_index/part-001.json)、[动力煤ZC702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/options_index/part-002.json)与期货代表月不同，剩450份对应主力，其中376份有成交。盘口补录至12日11:05，不代表夜盘报价|
|[结算核查](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/field_quality/part-001.json)及[参数](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/contract_meta/part-001.json)|11日期货806份和期权428份结算仍待下一同约昨结印证，另38份期权原始零值按缺值处理。合约参数源日最晚11月9日|待验证与冲突分开，零结算不估价。铝的手数、限幅和资金占用另查交易所与期货公司|

**挂牌范围另有差异。** [长江期货11月10日通知](https://www.cjfco.com.cn/main/a/20261110/83507.shtml)和[华泰期货11月25日通知](https://www.htfc.com/main/a/20261125/80182819.shtml)确认葵花籽油、氢氧化锂已上市，两者均在这批期货和期权样本之外。第三方[葵花籽油SO705](https://www.iweiai.com/hangqing/SO705)11日22:59:59报9,804元/吨，较日收9,811跌0.07%、较结9,849跌0.46%。[氢氧化锂LI2706](https://www.chemall.com.cn/mobile/news/show-269951.html)11日报74,360元/吨，与[14:59:59报价](https://www.iweiai.com/hangqing/li2706)相符，但[分钟汇总](https://data.bywl.top/intraday-structure/)记74,340。同页的胶合板BB2703只录得5个有成交的分钟，纤维板FB2702滞后一天。四项均不纳入收益排序。期权覆盖只对上述样本成立。

## 3. 商品仪表盘

**五日压力最集中在黑色，夜盘则转向油化。** [全表](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/radar_screen.json)按日结算30涨40跌7平，剔除五个零成交代表月仍有40跌。五日27涨45跌5平，黑色建材10个中9个下跌。沿用原分组，能源化工23个有夜价的主力中20个低于日收。

表内价格为11日结算，变化为同合约对10日、4日结算的百分比。末列先列夜价，再列对日收／日结变化百分比。破折号表示无可用夜价。价格单位为人民币元/吨，白银为元/千克，铂、钯为元/克，原油为元/桶，集运为点。品种链接指向当日期货，变动与夜价链接指向对应历史与夜盘分片。

|板块|品种与合约|日结|日／五日 %|夜盘末值及变动 %|
|---|---|---:|---:|---:|
|有色|[沪铝 AL2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-001.json)|19,365|[-2.20／-6.06](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-012.json)|[18,965（-1.35／-2.07）](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-002.json)|
|有色|[氧化铝 AO2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-001.json)|2,630|[+0.84／+0.08](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-012.json)|[2,629（+0.11／-0.04）](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-002.json)|
|有色|[沪铜 CU2701](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-002.json)|92,820|[-0.93／-0.31](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-013.json)|[91,830（-0.38／-1.07）](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-006.json)|
|贵金属|[白银 AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-001.json)|10,567|[-3.44／-2.40](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-012.json)|[10,339（+1.37／-2.16）](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-001.json)|
|贵金属|[钯 PD2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-011.json)|210.95|[-5.64／-7.15](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-010.json)|[—](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-015.json)|
|贵金属|[铂 PT2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-012.json)|314.6|[-5.21／-3.47](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-010.json)|[—](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-018.json)|
|新能源|[碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-011.json)|81,320|[-2.09／-3.76](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-010.json)|[—](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-011.json)|
|黑色|[铁矿石 I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-006.json)|638.5|[-1.08／-2.67](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-007.json)|[635.5（+0.32／-0.47）](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-009.json)|
|黑色|[螺纹钢 RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-003.json)|2,982|[-0.93／-2.52](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-014.json)|[2,962（-0.24／-0.67）](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-018.json)|
|油化|[原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-005.json)|573.5|[-1.24／-3.92](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-012.json)|[547.6（-1.90／-4.52）](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-020.json)|
|油化|[甲醇 MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-009.json)|3,194|[+2.50／+3.07](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-002.json)|[3,057（-2.92／-4.29）](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-012.json)|
|油化|[PTA TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-011.json)|5,964|[+0.47／+1.02](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-005.json)|[5,714（-1.92／-4.19）](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-024.json)|
|农产品|[豆粕 M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-007.json)|2,919|[-0.44／+0.17](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-008.json)|[2,908（+0.41／-0.38）](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-012.json)|
|农产品|[苹果 AP705](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-008.json)|4,812|[+0.12／-7.28](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-001.json)|[—](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-002.json)|
|航运|[集运欧线 EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-004.json)|3,541.5|[+2.40／+4.89](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-011.json)|[—](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-007.json)|

贵金属看起来有分歧，实则基准不同。白银夜盘收复140元/千克，离日结仍差228元。钯和铂的主力分别减571和100手，各月合计分别减471和增2手，先等下一日同月量价验证。碳酸锂5月增11,112手，各月合计反减5,508手，收盘83,720还在昨结83,060上方，不能把结算下跌解成尾盘抛售。苹果五日跌幅突出，1月与3月结算差仍有957元/吨，近月品质和交割约束需另核，不能把5月跌幅直接外推到现货。[分月持仓](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_context.json) · [苹果近月](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-008.json)

## 4. 当前供需与合约定价的分歧

**沪铝要验证的是入库铝锭能否及时转成仓单。** 只看总库存会高估1月供给改善的程度。世铝网转列的上期所[12月4日](https://market.cnal.com/shfe/2026/12-04/1796371141673356.shtml)和[11日15:30分仓周表](https://market.cnal.com/shfe/2026/12-11/1796974201673695.shtml)给出了一项直接检验。

|铝，吨|12月4日|12月11日|周变化|
|---|---:|---:|---:|
|指定库库存小计|81,527|88,008|+6,481|
|其中注册仓单|27,025|26,403|−622|
|小计扣除仓单|54,502|61,605|+7,103|
|中储无锡与中储巩义小计|10,976|17,891|+6,915|
|其余仓库小计|70,551|70,117|−434|

中储无锡增4,079吨，仓单仍274吨。中储巩义增2,836吨，仓单仍为零。剔除这两库，**其余仓库合计减少434吨**。周仓单下降来自中储广元523吨、五矿无锡99吨。[Wind日度数据](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_details/part-001.json)为26,552降至26,403，[爱择12月11日分地区表](https://www.azchina-cn.com/e/action/ShowInfo.php?classid=67&id=326425)显示当天149吨降幅全在四川。按[上海有色网12月10日调查](https://news.smm.cn/news/V2TNIFHQESWAINPN5T6UH3DNKB5NXYHCBBP7ZOY)，全国电解铝社会库存43万吨，低于前周四。43万吨的精度只够判断有无进一步明显下降。各口径可能交叠，不能相加。

卖近月最有力的理由是货已在库，注册尚有时滞。对照[长江有色12月11日周报](https://m.ccmn.cn/mnewsinfo/32950c5b2a034bddbe8ca1fc1ada9256.html)，A00铝20,180减[当月AL2612收盘20,015](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-001.json)只剩165元/吨，前周五为485。若改减2月收盘19,225，差额变成955元，其中790元只是合约月份不同。另一个[Wind代理差](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_details/part-007.json)为935，隐含现货20,160。报价时刻、仓库与品牌未全部对齐，两种算法都不足以锁定套利收益。

**1月的紧张程度仍高于2月。** 1月减2月，10日结算400、收盘340，11日结算330、收盘335。[12日01:00末值](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-002.json)分别19,350和18,965，月差回到385。1月较日收跌210，2月跌260，铝价下跌的同时近月反而相对走强。2月减3月仅30，两组月差相差355元。12月合约末个有成交的五分钟时段止于23:10，不能拿它接01:00的价。若下周仓单仍未恢复，或交割后继续注销，这种近端紧张足以否决卖近买远。

**欧线运费的门槛在后两期。** [上海航交所12月7日上海出口集装箱结算运价指数（SCFIS）欧洲线](https://www.sse.net.cn/index/singleIndex?indexType=scfis)为2,268.80点，周升3.6%。[EC2612与EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-004.json)11日结算2,878、3,541.5点，1月比12月还贵23.05%。按[上期能源交割规则](https://www.ine.cn/products/futures/index_f/ec_f/manual/202308/P020250812538017993692.pdf#page=39)、[12月28日到期记录](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/contract_meta/part-005.json)与[上海航交所2025年12月5日公布的日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)，正常发布时12月合约看14、21、28日三期平均。要兑现2,878，若14日只到2,500，后两期须平均3,067。若到2,800，则仍需2,917。7日指数不参与这次交割。订舱提价若迅速变成结算运价，做空可能被挤压。近月日成交仅178手，不能把高溢价当作安全垫。

## 5. 产业链图

**五条链中，铝和原油的远月价格都在下跌，近月相对价格仍坚挺。**

**氧化铝 → 电解铝 → 铸造合金。** [同为2月的三份合约](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-001.json)中，氧化铝AO2702结算2,630，日涨0.84%，电解铝跌2.20%，铸造铝合金AD2702跌2.07%。按每吨电解铝假设消耗1.9吨氧化铝，仅扣这一项的期价差从14,844.8降至14,368元/吨，缩476.8元。电价、阳极、长单和套保会改变利润结果，铸造合金还受废铝制约。若加工端补库或成本挤压引发减产，仓单更难回流，远月先跌反会抬高卖近月的风险。

**铜精矿 → 精炼铜 → 完税与保税交割。** 默认最近配对会把强弱看反。[沪铜CU2612减CU2701](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-002.json)按远腿结算计升水4.148%，高于[国际铜BC2701减BC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-004.json)的2.521%。都固定1月和2月，沪铜92,820对90,880只升2.135%。12日01:00，[沪铜91,830对89,750](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-006.json)升2.318%，[国际铜82,530对80,290](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-003.json)升2.790%，后者更高47.23个基点。[沪铜仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_details/part-002.json)从7,379增至11,280吨，近端紧张可能缓和，但[上期所10月29日已暂停沪铜、沪铝保税交割](https://www.shfe.com.cn/publicnotice/notice/202610/t20261029_833879.html)。不同税区的货源和资金条件不能互换。若两种铜同月升水一起缩窄，才支持更广的现货紧张缓和，当前不做跨市场套利。

**原油 → 化工原料 → 聚酯与烯烃。** [CME刊载的12月9日美国能源信息署周报摘要](https://www.cmegroup.com/education/events/econoday/672432)显示，截至4日商业原油增加240万桶至4.246亿桶，馏分油增590万桶，但四周成品油需求同比仍增1.4%。库存给供应改善提供依据，需求崩塌的证据不足。[原油SC2701减SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-005.json)从日收11元/桶到[02:30的12.2元/桶](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-020.json)，两腿均跌，近端价差没有同步回落。[PTA的1月与3月](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-011.json)分别减74,584手、增25,719手，各月合计反减4,210手。[甲醇1月](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-008.json)减114,821手，[3月](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-009.json)增76,045手，各月合计减43,955手，[23:00月差](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-012.json)从日收179扩大到196元/吨。油价回落会影响原料成本与烯烃替代选择，煤制甲醇还有独立供给约束。看到港增加、近月升水缩小再讨论追空。就国内同口径最新到港量，外部检索未获得可靠数据。

**矿石 → 铁水 → 螺纹钢。** [新华财经12月11日08:48转引钢联](https://search.cnfin.com/synthesis?q=Mysteel)及[生意社当日14:40数据](https://www.rawmex.cn/ppinews-892609.html)均显示，45港矿石库存周降106.06万吨至16,689.82万吨，日均疏港却减少10.91万吨至310.77万吨。按七日折算，港口流出量少约76.37万吨，去库不能单凭钢厂提货加快解释。两源在港船数不同，不用来估算待卸量。5月铁矿与螺纹周跌幅接近，钢材降价与原料下跌同时发生。要看疏港回升时成材能否继续去库，才能区分钢厂补料与终端需求恢复。

**进口大豆 → 压榨 → 豆粕和油脂。** [新华财经12月11日转引钢联油厂调查](https://www.cnfin.com/kx/detail/20261211/4508124_1.html)报周压榨191.15万吨，环比少3.89万吨。短期联产供应减少，但[豆粕1月减129,181手、5月增81,179手](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-007.json)，各月合计净减15,223手。[1月与5月夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-012.json)相差250元/吨，恰等于日结月差。5月棕榈油减仓上涨，较[同月豆油](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-008.json)的结算溢价由410增到525元，23:00按[棕榈油](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-014.json)和[豆油](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-026.json)末值为510元。替代需求可能转向豆油，不能把油强粕弱直接写成压榨利润上行。若压榨回升且粕端近月溢价不退，应重查饲料提货。

## 6. 统一机会榜

**只有一个值得设条件的组合，现价仍排在空仓之后。** 分项依次为逻辑25、赔率25、催化20、价格与期限15、拥挤与技术15。评分只衡量目前的研究优先级。

|候选|参考价及持有期|五项评分|现价判断|
|---|---|---|---|
|1 空AL2701、多AL2702各1手|12日01:00为19,350−18,965＝385元/吨。仅16或17日考虑，22日日盘结束前退|17/14/11/9/7=58|近月溢价可观，但仓单尚在减少，未触发|

当前只计期限结构一层，限59分。1月相对2月的溢价远高于2月相对3月的溢价，给出可压缩空间。月差夜间扩大、仓单减少和社会去库都反对立刻入场。分仓集中削弱供给逻辑，仅回到日收则利润薄，交割也可能只换货权。没有独立的期权或海外信号支持收窄。[沪铝12个月持仓](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_context.json)从859,030增到880,862手，1月减11,825、2月增19,662、3月增10,634，剔除这三月仍增3,361手。总持仓增长无法辨认谁在押注价差，故技术项偏低。铜的税区差异、油化的共同油价风险、欧线的近月流动性均不足以换来更好的风险回报。

## 7. 完整研究卡｜空沪铝1月、多2月

**只有货转成仓单而溢价仍在，才值得接下近月挤压风险。** 1月比2月贵385元/吨，即约2.03%，2月比3月只贵约0.16%。提前取得现货的价值需足以抵消资金和仓储成本，才能维持这样的反向市场。即使库存转松，两个不同交割月份也没有必须回归零差的约束。

|事项|条件与依据|
|---|---|
|信息先行|12月16日用14、15日仓单，17日用15、16日仓单。两天已发布的上期所铝仓单均须至少27,025吨，后一天至少29,175吨。另须12月10日后最新同口径SMM全国社库不低于43万吨。未发布或只有三地数据不算确认|
|价差与时序|从14日日盘起逐笔跟踪交易所连续竞价的同步双边报价，含后续夜盘。可卖差为1月买一减2月卖一，可买回差为1月卖一减2月买一。入场前可卖差≤200、可买回差≥440、记录中断无法还原顺序，均取消。只有16、17日日盘两项数据齐、可卖差375—385、可买回差低于440时才考虑一组|
|两腿成交|核当日组合目录、交易端及两腿深度，限一组1:1跨期套利指令立即全部成交否则撤销（FOK）。最低可接受差为375，若报价已超过385则不发起。不分腿追价。17日未成即撤，窗口内只做一次|
|退出|可买回差≤200止盈、≥440止损。入场后新公布的仓单总量低于27,025吨或全国社库低于43万吨，首个可交易时段退出。其余最迟22日日盘结束前平仓，两腿按[11月9日合约资料](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/contract_meta/part-001.json)分别在2027年1月15日、2月15日最后交易，临近时以新日历为准。不展期、不交割。无法成交时风险继续存在|

仓单占指定库库存的比例从33.15%降至30.00%。若固定88,008吨，回到上周比例需29,173.36吨，向上取29,175作为检验线，较当前需净增2,772吨。若其他库不变，仅靠中储两库就要把本周增量的约40%转成仓单。即使达到该数，后续周总库存上升也会稀释占比，18日新周表要再验。这个条件比补回一周的622吨更能排除交割前临时注册。

**价差条件有交集，但可能错过最顺利的回落。** 固定2月卖一18,965，1月买一须在19,340—19,350。若消息一出即压回335，即使库存完全如愿也不追。11日两腿成交173,737和360,572手，夜盘73,300和199,626手，不能据此假定同刻组合深度。[上期所10月23日通知](https://www.shfe.com.cn/publicnotice/notice/202610/t20261023_833816.html)把铝纳入套利指令，[交易管理办法第三十二条](https://www.shfe.com.cn/regulation/exchangerules/otherrules/202609/t20260914_833388.html)允许FOK，禁止套利指令参加集合竞价。盘口仅为筛选，FOK也不保证能退出。

按[上期所铝合约](https://www.shfe.com.cn/products/futures/metal/nonferrousmetal/al_f/manual/201909/P020240320684498511385.pdf#page=30)每手5吨、每跳5元/吨。以一组往返150元为预算，含四笔各一跳的执行余量100元、假设手续费共30元、资金成本20元（按37,107元、年化3%、六天约18.3元取整）。若实际成本较高就重算并收紧报价范围。以入场差E、买回差X计，净损益为5×(E−X)−150元，盈亏平衡为E减30元/吨。

|22日或此前先到的退出情景|买回差，元/吨|385参考入场，元/组|375最差允许入场，元/组|
|---|---:|---:|---:|
|货源恢复，1月额外溢价约减半|200|+775|+725|
|仅回到11日日收水平|335|+100|+50|
|再次挤压，先止损|440|−425|−475|
|跳过止损，到500才买回|500|−725|−775|

目标200取1月额外溢价回吐约半、仍保留近端溢价的主观情景。止损440比夜间参考高55元，约等于日收至夜间扩大的50元再加一跳。要求目标净利至少为止损额1.5倍，解得E≥374，故取375。若成本升至200元，门槛升至384，只剩385档。若仓单回升却维持375不动，从375入仍亏150元。若成本超过205元，385及以下都达不到1.5倍，本次放弃。提前失效按当时可得买回差计算，不再获得后续目标收益。

[海证转引上期所6月30日通知](https://m.hicend.com.cn/h5/CommonArticleDetail/15619)列两腿一般持仓保证金11%、限幅9%。[中信期货12月11日公布的14日标准](https://www.citicsf.com/e-futures/content/000205/827475)为两腿各19%、限幅9%。以11日结算价、不抵扣保证金计算，双腿名义额195,300元，按19%占37,107元，若升到24%要多9,765元。16、17日须重核标准。用11日结算作统一压力参照，假定近月涨9%、远月跌9%，两腿再沿各自不利方向走同样幅度一次，385入场的一轮、两轮累计损失约17,452、35,042元，375入场均再加50元。未按最小价位取整，未模拟扩板和实际结算锚变化。临交割挤压或单腿无流动性可能让损失和追加资金更高。

**最强替代仍是空仓。** 为比较同一持有期，固定2月18,965，令1月从19,340升到19,405。卖差亏475元，同数量反向买差仅赚175元。若1月反降到19,165，卖差赚725元，买差亏1,025元。若只空一手2月、按半组成本75元，以上两条路径均亏75元，遇两腿同涨500元则亏2,575元。反向组合买差需溢价再扩30元才回本，还要看到持续去库才值得考虑，当前没有足够证据。空仓在这些情景中损益均为零，也避开追加保证金。

## 8. 商品期权专项

**沪铝看跌期权保护的是绝对价格下跌，不能替代月差。** [12月11日AL2702期权](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/options_SHFE_AL/part-001.json)为2027年1月25日到期的美式期权，14份样本中12份有成交。按期货结算19,365选19,400执行价，认购、认沽IV分别19.11%、20.20%，均值19.66%。[同一标的11月16日至12月11日](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/market_state/part-012.json)20个单日结算收益按样本标准差乘√252，年化17.35%，最近五日15.24%。价格跌得急，波动率买方仍需未来振幅足够覆盖权利金。

本篇对稀疏商品样本采用较严的0.03容差。按绝对Delta距0.25不超过0.03筛选，20,200认购为0.2337，18,000认沽为−0.2038，18,600认沽为−0.3248，两只认沽均不合格。下方18,600认沽IV 22.71%高于上方20,000认购18.86%，只能描述不同执行价的报价，不报标准25Delta风险逆转，也无法仅凭这一到期月推断期限结构。若放宽至0.05，18,000认沽可入样，以20,200认购减该认沽得到18.53%−23.81%=−5.28个百分点。换容差才有结果，故不把它当作独立的方向证据。

夜盘后19,000认沽（AL2702P19000）已从略虚值转为略实值。11日14:59:56.501买卖450/456元，日结389、日收456，成交4,234手，IV 20.94%、Delta −0.4216。旧卖价不能移到夜盘。用零利率Black期货模型近似美式期权，按365日、波动率21%和夜间标的18,965，余44日估值约570元/吨，Delta约−0.496。模型忽略利率、跳跃和提前行权摩擦。

假设17日入场时标的仍18,965，余39日模型价约537，按最多支付540元/吨另预留往返费用、滑点及资金成本共15元/吨，22日剩34日重估。下表为一手5吨的净损益，人民币元，按每种情景重新定价。

|22日AL2702|IV回落至16%|IV维持21%|IV升至26%|
|---:|---:|---:|---:|
|18,465|+690|+1,191|+1,717|
|18,965|−837|−260|+317|
|19,465|−1,839|−1,306|−754|

即使标的跌200至18,765，若事件后IV掉到16%，估值只剩约497元/吨，买方仍亏289元/手。该路径允许的买价约482元/吨。若持至到期，按相同成本假设，净损益为5×[max(19,000−到期标的价，0)−555]元，平衡点18,445，期权本身最差损失含预算2,775元，不含行权后期货敞口。基准方案只看到22日。没有覆盖时间损耗的独立事件优势，也不卖出看跌承担跳空风险。

## 9. 下一合法交易窗口风险地图

**下一观察窗口是12月14日周一09:00日盘，沪铝此时只观察。** 按[上期所交易时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)与[2026年休市表](https://www.shfe.com.cn/services/calenderandholidays/holiday/)，11日21:00至12日01:00的沪铝夜盘归14日。铝月差较日收已扩大50元，隔夜判断必须以此为起点。

[世铝网12日06:30转列的伦敦11日电子盘](https://market.cnal.com/lme/2026/12-12/1797028201673711.shtml)三月铝收2,755.5美元/吨，跌7.5美元。海外跌势较温和，但没有上海01:00时刻的同口径伦铝报价，不能推算关盘后增量。若汇率或海外供给冲击令2月先跌，1月仍紧，月差会进一步扩大。

[证券时报12日07:41转新华社](https://www.stcn.com/article/detail/4378530.html)报11日纽约1月轻油收77.20美元/桶、跌5.75%，伦敦2月布伦特收84.77、跌6.0%。上海2月原油已在02:30回落到547.6元/桶。这些全日跌幅时间重叠，不能推断上海关盘后又跌6%。若航道风险重燃，能源和化工空头可能同时遭遇跳空。不同品级、税费、运费、汇率未对齐，不按内外价比建立套利。

## 10. 未来24小时／7天事件

**最早能改变沪铝仓位的是交割前后连续两天的仓单与新一期社库。** 未来24小时涵盖周日，未核到能满足这组条件的例行发布。航运中断、临时风控或交割规则调整一旦公布，先重估敞口。

|北京时间|什么结果会改变判断|
|---|---|
|14日，SCFIS欧洲线发布日|按第4章用实际首期倒推余两期。涨到2,500仍需要后续大幅提价，若贴近或超过2,878，12月空头的安全垫明显缩小|
|15日10:00，[国家统计局工业生产及投资数据](https://www.stats.gov.cn/sj/fbrc/bnxxfb/)，当日亦为[AL2612最后交易日](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/contract_meta/part-001.json)|铝产量若强而加工需求偏弱，只提高转仓单的可能性。若钢材需求回暖并见疏港回升，降低黑色偏空判断|
|16、17日日盘及18日周报|按第7章核仓单与社库。18日查新增库存是否仍集中在两库，若库存继续只增在非仓单部分，降低对快速收敛的信心，不再新开。同期用下一次油厂压榨和豆粕提货核验供给收缩|
|16日23:30，[美国能源信息署常规周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)|若原油与馏分油从同增转为同降、国内1月溢价同时扩大，放弃仅靠海外累库追空的解释|
|18日09:00及21:00|上期所11月27日公告的[瓦楞原纸期货](https://www.shfe.com.cn/publicnotice/notice/202611/t20261127_834270.html)和[期权](https://www.shfe.com.cn/publicnotice/notice/202611/t20261127_834271.html)分别挂牌。首日先看深度与买卖价差，不能套用纸浆的波动历史|

## 11. 最终行动四行

A. **继续空仓**，沪铝两库增货尚未带来可交割供给改善。  
B. 只保留榜1，16或17日满足第7章仓单、社库和375—385元/吨同步价差条件，才考虑空AL2701、多AL2702各一手。  
C. 14日核欧线首期，18日看沪铝分仓周表，若新增库存仍集中且没有注册，继续防范近月挤压。  
D. 回避追空近月原油、按旧报价买沪铝看跌和把不同月份的铜升水直接做成套利。
