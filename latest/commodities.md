# 商品 Radar｜铜的三月涨停，把多少价差留给了节后

北京时间信息截点 2027-01-01 07:30｜研究 v31，收件规则 v29。商品仓 `2f27ad5cac2c47671ef8c2c832ec4f542ad89234`。行情与公告按下列日期，外部资料1月1日回查。

## 1. 一句话结论

**继续空仓。** [国内铜库存回升](https://news.smm.cn/keywords/%E7%94%B5%E8%A7%A3%E9%93%9C?page=1)，但[三月涨停](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-002.json)扭曲月差，24小时内境内休市，节后最易错过卖二买三的补涨收益，抢先做却要承受近月挤压。

【C4｜触发1月4至6日日盘当日上海升水均值公布且低于2250、两腿均开板、可同步卖差至少2370且买差低于2980；撤销先见买差不高于1200或不低于2980、升水均值高于3000、首次满足未成或6日14:50到时】

## 2. 数据质量与覆盖数表

**日线可比，跨期执行需要更强的证据。** [12月31日全品种表](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_screen.json)于1月1日07:01生成，按[同批清单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/manifest.json)及[逐月上下文](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)核对到合约。上期所[元旦通知](https://www.shfe.com.cn/publicnotice/notice/202612/t20261228_834672.html)、[能源中心](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834540.html)、[大商所公告转载](https://finance.eastmoney.com/a/202612183959071097.html)和[郑商所提示转载](https://chinaexchangecirculars.com/zh/notices/czce-2daef4f70417a185a2f0/)均无31日晚新夜盘。

|证据|实查范围|可以判断的事|
|---|---|---|
|[日终](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-016.json)及[前一日](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)|30日77个品种806份合约，粳稻JR六份整组退出，保留76个品种前日800份。强麦再退出5个月份，31日795份，无新增，余下[WH701](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-011.json)缺行情。794个月份持仓可比，71个品种有近次月曲线|退出数据集不等于摘牌，不能拿缺值当平仓|
|[结算复核](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/field_quality/part-001.json)|截至31日20个交易日80组，未见冲突，9组待后续核对。31日商品794条尚无次日同约昨结，另缺1条|本期结算足供情景，后续修订才替换|
|[夜间行情](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)|55个品种有归属31日的最近已完成五分钟末值，21个归无夜盘交易。起自30日晚，最晚31日02:30|可拆收益，未核交易所最终夜收或夜间完整持仓|
|[31日商品期权](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_quality/part-001.json)|64个品种，456腿抽样。IV 374/456，Delta、Gamma各443/456。有成交374腿，三项各374/374，量未知0|可比局部波动率，不能外推全链流动性与头寸|
|[参数](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_terms.json)与现货|31日目录，部分乘数和限板字段缺失。上海铜31日早盘，油厂25日周样本，美国石油25日当周|分别约束执行与传导时滞，不造同步基差|

## 3. 商品仪表盘

**能化和金属收盘涨幅领先。** 下表按金属、能化、新材料、黑色、农业与航运排序。12月31日15:00收盘对同合约前收，结算对昨结及五个交易日前同月结算。价格为元/吨，黄金元/克，白银元/千克，原油元/桶，欧线为指数点。持仓单位手，前夜末值早于本日日收。

| 品种及合约 | 收 / 结 | 收日% | 结日% | 结5日% | 主力 / 各月增仓 | 前夜末值 |
|---|---|---|---|---|---|---|
| [铜CU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-002.json) | 98950 / 96380 | +7.93 | +5.37 | [+5.52](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-020.json) | +10333 / -4753 | [91850](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-006.json) |
| [国际铜BC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-004.json) | 89040 / 86500 | +8.06 | +5.26 | [+5.21](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-019.json) | +531 / +1066 | [82690](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-003.json) |
| [黄金AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-001.json) | 769.8 / 762.28 | +0.28 | -0.79 | [-2.33](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-020.json) | -7734 / -7715 | [758.68](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-003.json) |
| [白银AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-001.json) | 10113 / 9782 | +2.30 | -1.19 | [-1.50](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-019.json) | -26012 / -26717 | [9632](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-001.json) |
| [原油SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-005.json) | 573.3 / 559.1 | +3.15 | -1.38 | [-2.37](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-019.json) | -3594 / -3222 | [549](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-020.json) |
| [液化石油气PG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-007.json) | 6128 / 5896 | +8.21 | +3.35 | [+1.15](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-019.json) | +6042 / +8565 | [5714](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-015.json) |
| [对二甲苯PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-009.json) | 8566 / 8298 | +6.41 | +2.34 | [+1.57](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-017.json) | +16313 / +23242 | [8038](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-018.json) |
| [精对苯二甲酸TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-010.json) | 6248 / 6032 | +6.58 | +2.34 | [+1.79](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-018.json) | +106051 / +72668 | [5846](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-024.json) |
| [丁二烯橡胶BR2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-002.json) | 17595 / 17205 | +0.83 | -1.63 | [+5.26](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-020.json) | +4127 / -20919 | [17080](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-004.json) |
| [碳酸锂LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-011.json) | 86200 / 86020 | +0.72 | +0.42 | [-3.52](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-019.json) | +2319 / -2573 | 无夜 |
| [铁矿石I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-006.json) | 606.5 / 605 | +0.00 | -0.33 | [-2.81](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-018.json) | -1030 / +8061 | [602](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-009.json) |
| [螺纹钢RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-003.json) | 2946 / 2940 | +0.07 | +0.00 | [-1.18](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-020.json) | -28335 / -61311 | [2934](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-018.json) |
| [菜籽粕RM703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-010.json) | 2127 / 2131 | -0.19 | -0.65 | [-3.40](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-017.json) | +26596 / +40716 | [2135](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-019.json) |
| [生猪LH2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-007.json) | 8300 / 8330 | -1.48 | -1.48 | [-3.98](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-018.json) | -6120 / -4911 | 无夜 |
| [集运指数（欧线）EC2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-004.json) | 2300 / 2303 | +1.43 | +2.45 | [-10.44](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/report/part-019.json) | -205 / -1012 | 无夜 |

[全表配对](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)有16/75个品种收、结日变严格反号，任一为零8个（各6、重合4），缺1个。主力与可比各月持仓严格反号11/75，任一为零4个（各4与3、重合3），缺1个。[换月三项](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)按旧月、新月、全月拆开，[BR2702转03](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-002.json)为−21553、+4127、−20919，[胶版印刷纸OP2702转03](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-003.json)为−6691、+2956、−3765，[不锈钢SS2702转03](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-004.json)为−20841、−3200、−21162。全都缩仓，前两项单看新月会看反。

[按同批行业标签](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_screen.json)，能化26种收盘与结算日变中位数+3.59%与+0.44%，金属14种+2.15%与+0.33%，农产品、油脂油料、饲料和畜牧14种−0.07%与−0.05%。[原油二月](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-020.json)555.8→549→573.3，夜末对前收−1.22%、对前结566.9为−3.16%，随后加24.3元。银、油、顺丁胶当日收强结弱，涨势进入收盘尚不能说明全日均价已转强。铁矿总仓增、螺纹总仓减，碳酸锂当日回升也未扭转五日跌势。欧线本日反抽未收复五日跌幅，均等下次同月结算与现货订单验证。

## 4. 当前供需与合约定价的分歧

**铜的稀缺究竟留在哪一个月？** [30日原表](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)、[31日01:00同会话三腿](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-006.json)和[31日日终](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-002.json)显示，近端溢价主要从一二月挪到了二三月。

|元/吨，手|30收|夜末|31收|30结|31结|持仓变动|
|---|---:|---:|---:|---:|---:|---:|
|CU2701|95200|95580|101440|95130|98830|−15521|
|CU2702|91680|91850|98950|91470|96380|+10333|
|CU2703|90540|90600|96580|90270|93400|−4357|
|一减二|3520|3730|2490|3660|2450|—|
|二减三|1140|1250|2370|1200|2980|—|

二月前夜仅涨170（对前收+0.19%、前结+0.42%），夜末到日收再涨7100。一三月收差只从4660到4860，中间腿共用，不能把两段变化当两个独立信号。[铜12个月份](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/commodity_context.json)合计减4753手，二月增仓可能含换月。三月受涨停约束，二三月差高估可持续短缺的可能性上升。

反证很硬。[31日SMM上海1号铜对CU2701](https://news.smm.cn/keywords/%E4%BA%A7%E9%87%8F?page=4)升水2250至3000，均2625，日增225元/吨，当月进口盈利区间70至1800。该时段报价不能加到下午收盘。按[Wind品种仓单原生单位](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)，30日至31日铜5965降至5689，减少276，未另核交易所吨位。[SMM全国主流地区社会库存](https://news.smm.cn/keywords/%E7%94%B5%E8%A7%A3%E9%93%9C?page=1)同期周增3800吨至5万吨以上，仍远低于去年约24万吨，华东累库、华南略去库。社会到货转成注册货源还须过品级、地点与时间三关。SMM预期节后到港不等于可用货已到。若下周升水仍创新高，就算进口盈利存在也不能押交割压力解除。

**菜粕的政策变化有多少是新信息？** [12月31日税委会公告](https://gss.mof.gov.cn/gzdt/zhengcefabu/202612/t20261231_4007735.htm)、[税号23064100及23064900](https://gss.mof.gov.cn/gzdt/zhengcefabu/202612/P020261231316100075254.pdf)与[商务部解释](https://www.mofcom.gov.cn/xwfb/xwfyrth/art/2026/art_ce20b19bff364e8287b700dd1405819c.html)把对加拿大相关货物不加征措施延续至2028年末。[加方11月4日已公布延长安排](https://www.canada.ca/en/global-affairs/news/2026/11/minister-sidhu-announces-extension-of-favourable-market-access-for-canadian-canola-meal-peas-lobsters-and-crab-through-2028.html)。把整项附加税当成31日新增降价，会夸大边际供应。

[12月29日期货研报转引Mysteel](https://stock.finance.sina.com.cn/stock/go.php/vReport_Show/kind/11/rptid/851882886293/index.phtml)显示，截至25日沿海主要油厂菜籽、菜粕库存分别45.64、4.2万吨，周增2.24、1.2，未执行合同17.4万吨，降0.8。库存除以未执行合同从16.5%升至24.1%，它衡量相对压力，不能当能卖多少天。压榨亏损限制开机，可能阻断传导。到截点未核同口径更新。

[RM703前夜](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-019.json)从2131到2135，30日23:00对前收+0.19%、对前结−0.47%，日收再跌8元。[一、三、五月](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-010.json)收2108、2127、2201，结2130、2131、2197。三月对一月收盘溢价19，结算仅1，一月成交4070手，三月419236手。三月加仓26596手，包含七月的全部七个月份共增40716，不能据此识别新增空头。[Wind仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-018.json)两日均为0，厂内库存仍可能很高。[郑商所细则第11、25条](https://www.czce.com.cn/cn/content_file/flfg/zcjywgz/pzxz/2026/5/338bbcd6027246f792a776ca7c59f5f4.pdf#page=1)限定进口菜粕厂库交割，符合基准质量的合资格进口品贴水50。按三月收盘反算，若满足产地等要求，对应2077元/吨，交付前费用每多20元，容许采购成本再降到2057。未核同税费到厂报价，无法确认交割卖压。

## 5. 产业链图

**铜矿与精炼铜 → 跨洋库存 → 国内线缆。** [白宫12月30日公告](https://www.whitehouse.gov/presidential-actions/2026/12/further-strengthening-actions-taken-to-adjust-imports-of-copper-into-the-united-states/)与[附件](https://www.whitehouse.gov/wp-content/uploads/2026/12/2026Copper232.prc_.ANNEX_.pdf#page=1)按美国消费报关或出库时点征税，列明精炼铜先15%，2028年升至30%。[路透31日](https://www.reuters.com/world/us/what-do-trumps-new-copper-tariffs-cover-who-supplies-us-2026-12-31/)称美境内两所库存已超过100万吨。美国溢价短期可吸引抢运，税后边际货流也可能转向亚洲。国内冶炼厂有原料才可能交货，下游现金采购成本先升。若采购推迟但合格货源持续减少，最先受挤的是近月。国际铜二月与沪铜同涨，保税口径、进口税费、仓库和外汇未配齐，不拿两者价差做套利。

**运输风险 → 原油 → 芳烃与聚酯。** [路透12月31日](https://www.reuters.com/business/energy/oil-prices-rise-more-than-2-after-fresh-houthi-strikes-riyadh-2026-12-31/)报布伦特90.33美元/桶、WTI 80.87，分别涨7.1%、5.9%，包含中国日收后的信息。威胁升级尚不能证明实际断供。[美国能源信息署12月30日周报](https://ir.eia.gov/wpsr/overview.pdf)截至25日商业原油不含战略储备增500万桶至4.283亿，馏分油增440万桶，给需求全面过热的说法降温。[国内SC二三月](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-005.json)收差8、结差6.7元/桶，近月较贵。一月只有6手，舍去。

按每吨精对苯二甲酸假设耗0.655吨对二甲苯，[TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-010.json)减0.655倍[PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-009.json)，[前收](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/snapshots/2026-12-30.json)5862−0.655×8050约589元，现收约637，结算从583升至597元。若耗用系数改0.66，收差增幅仍约45元。这里只扣一种原料，未扣能耗、税、库存与融资。上游提价初期有库存者可能受益，若终端不接货，补库后反会挤利润。下一步看加工差能否随油价保住、成品库存是否下降。未核可比裂解价差和聚酯订单，不买整条链。

**油菜籽到港 → 油厂开机 → 水产饲料。** 原料增加可先压榨利润，再压菜粕。若油端也偏弱，亏损迫使减产，原料多反而未必有更多成品。[三减五月收差−74、结差−66](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-010.json)反映近期已更便宜，三月供应压力和春季需求恢复都可解释。若下一周油厂库存合同比退回约16.5%，应撤去短期偏空倾向。未用不同口径的全国库存相加。

## 6. 统一机会榜

现=参考价，条=条件价，分数不代表胜率

| 方向 | 总分 | 逻辑25 | 赔率25 | 催化20 | 价与波15 | 技术15 | 预期持有 | 阶段 | 工具 | 亏损封顶 |
|---|---|---|---|---|---|---|---|---|---|---|
| C4 铜月差收窄 | 现56/条68 | 14/19 | 14/14 | 13/15 | 9/11 | 6/9 | 1至5日 | 受限 | CU2702 空1；CU2703 多1 | 否 |
| R2 菜粕承压 | 现49/条56 | 16/16 | 9/14 | 8/8 | 8/10 | 8/8 | 1至5日 | 放弃 | RM703 空1 | 否 |

- C4｜CU2702=98950元/吨×5@2026-12-31 15:00收盘；CU2703=96580元/吨×5@2026-12-31 15:00收盘｜商品2层/中｜条件价=可卖差2370元/吨｜【C4｜触发1月4至6日日盘当日上海升水均值公布且低于2250、两腿均开板、可同步卖差至少2370且买差低于2980；撤销先见买差不高于1200或不低于2980、升水均值高于3000、首次满足未成或6日14:50到时】
- R2｜RM703=2127元/吨×10@2026-12-31 15:00收盘｜商品2层/中｜条件价=2135元/吨｜【R2｜触发本轮不设首笔，2135仅为估值对照；撤销无在途开仓计划】

- **【C4】** 二三月价差异常且一三月相对稳定算曲线一层，华东累库和提货转弱算实体一层。美国税率是冲击，不能确定流向，仓单减少是反证。三月封板降低技术分，单纯补涨可能先用光利润。若当日现货转弱、原差仍在，逻辑与催化增强，技术部分恢复，赔率分不变。临近6日才见条件，持有窗口变短，条分仅适用于首次仍有足够交易时间的假设。
- **【R2】** 同月价格走弱、各月合计增仓算量价一层，油厂累库与订单减少算实体一层。一三月差口径不稳，政策多有预告，期权偏斜偏向上行风险。2135改善价格和赔率，反弹本身没有增加新的产业证据。它与铜的驱动不同，但只要空头目标从薄量一月收盘改成三月日低，优势就消失。
- 油与芳烃已有价格反应，尚难从补库中分离实际减产。先检验库存比追涨更有用。人民币贬值若同步抬高两种进口替代成本，菜粕空头和铜近月空腿都可能受损。不合并风险。

## 7. 最多三张完整研究／交易卡

### 沪铜二三月差【C4】

先问一个交易问题。若节后只发生三月补涨，等到现货确认还能赚吗？[12月31日三月封在96580，二月收98950、最高99700](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-002.json)。[原限价记录](https://hq.9qihuo.com/shouxufei/heyue/cu)与[徽商期货节后交易提示](https://www.hsqh.net/col155/25028)支持三月出现首板。按相对昨结同涨幅，二月不动，三月应到90270×98950÷91470，取整至97650。差只剩1300。若此前能按2370卖差，扣费得4750元。等到1300才做，即使走到1200也亏100元，认错要亏9000元。这个机械情景已用去预想毛空间的91%，并不需要新增一吨到货。

**因此只保留慢得多的路径。** 供应开始改善、现货报价回落，交割紧张还留在二月，三月解除涨停后仍可按原差卖出。三月若先修复就让它走。时间差也有反面，能留下如此宽的价差，可能正因可交付阴极铜集中短缺，空二月最危险。

【C4｜触发1月4至6日日盘当日上海升水均值公布且低于2250、两腿均开板、可同步卖差至少2370且买差低于2980；撤销先见买差不高于1200或不低于2980、升水均值高于3000、首次满足未成或6日14:50到时】

|一组，人民币|研究假设与处置|
|---|---|
|工具与期限|卖[CU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_meta/part-002.json)一手、买[CU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_meta/part-002.json)一手，末交易日分别2月15日、3月15日。按[12月31日中银国际期货参数](https://www.bocifco.com.cn/info.aspx?cid=3&id=124)各5吨，最小10元/吨，每腿一跳50元。仓内三月乘数空缺，使用同品种公开条款。|
|参考与入场|12月31日15:00收98950和96580。条件只取上列首个合格日盘时点，至少卖2370。两腿报价须在同一交易所时间戳，至少一手双边量，均脱离涨跌停。以二月买一减三月卖一算可卖差，二月卖一减三月买一算买差。|
|持有与退出|入后按可买回差，先到1200或以下止盈，2980或以上止损。当日同口径升水均值超过3000也先退。最迟1月8日14:50平，不加仓、不展期。按首个足量组合价重算，未能平仓继续承担风险。|
|成本与门槛|四次单腿费各40元、各预留两跳冲击共400元、占资40元，一组600元。净额等于5×（卖差−退出买差）减600，2370起保本买差2250。|

从1月4日连续交易起逐笔检查撤销，含随后夜盘。每日只用[上海有色网上午1号铜对当月报价](https://news.smm.cn/keywords/%E4%BA%A7%E9%87%8F?page=4)当日首次公布均值，发布前不能开，撤销优先，不用后来当日均值回填。低于31日区间下沿才说明缓解，高于上沿说明更紧。无完整顺序记录、无法锁定组合或费率失真则跳过，不拆腿。上期所[8月上线清单](https://www.glqh.com/jygg/50418.jhtml)首批铜只列至2701，[机制说明](https://qhweb.eastmoney.com/help/4960008.html?from=help_menu)不保证这对现已挂牌，须核可用组合指令及成交限制，故列受限。

例如升水2200且无在先撤销，二月买卖100020/100030，三月97640/97650，可卖2370、买回2390，条件有交集。算例说明二月也须上涨才能在三月补涨后成交。这时要对抗二月强势，不能只凭三月开板追价。

|先发生的情景|二月 / 三月假设退出价|从收盘参考出发的双腿毛额|一组净额|
|---|---:|---:|---:|
|回到冲击前区间|98950 / 97750|0 / +5850|+5250|
|同幅变动，到时退出|99950 / 97580|−5000 / +5000|−600|
|重回当日结算差|96380 / 93400|+12850 / −15900|−3650|
|跳至4000，错过止损|100580 / 96580|−8150 / 0|−8750|

1200取前收差1140与夜盘末差1250之间，2980取最新结算差。条件下若从示例两腿成交，二月不动，三月到98820或97040，净额也为+5250或−3650元。两态利损比1.44，保本胜率41.01%。若早因升水退出而差仍2600，净亏1750元。若只回到1800，净赚2250元，保本胜率升至61.86%。成本翻倍时原目标净赚4650、计划亏4250。扣600时卖差降至2210已是两端等额，不能用尚未验证的胜率补缺。基准更偏向补涨先于现货，等不到合格首笔。

**替代是裸空二月。** 仍到8日，单腿费用及风险准备取一半。到结算96380赚12550元，按整数关口100000止损亏5550，表面好过跨期。但1050元止损只有[20日年化波动26.66%](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/market_state/part-013.json)按252日折算单日1662元的0.63倍。改用一月收盘101440作挤压压力位，损失12750元，利损比降至0.98。若两月都回结算，单边赢而组合输。若二月不跌、三月追涨，单边只付成本。按每元计划损失，后者才是更想承担的价格风险。最小手数不能缩成相同绝对风险，均不预埋。

[上期所对二月规定](https://www.shfe.com.cn/publicnotice/notice/202606/t20260630_832357.html)一般保证金11%、限幅9%，[三月扩板后](https://www.hsqh.net/col155/25028)12%、10%。按公司16%、17%与结算分别计且不抵销，约156494元，再上调各3个百分点多28467元。按二月涨9%、三月跌10%，两腿都以板价结算且第二天仍同幅，静态一次及两次约亏93721、183025元。实际可能调板、追保或买不回，止损不封顶。

### 菜籽粕三月【R2】

[RM703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-010.json)增仓下跌，现货供应增加的方向有依据。但只要近月低成交造成的折价消失，空头就未必有利润。用三月替代临交割的一月，回避交割限制和薄量，不拿五月季节性需求做对冲。

【R2｜触发本轮不设首笔，2135仅为估值对照；撤销无在途开仓计划】

|一手空RM703|到2108|原价止时|到2146|跳至2160|净利损比 / 两态保本率|
|---|---:|---:|---:|---:|---:|
|12月31日15:00收2127|+160|−30|−220|−360|0.73 / 57.89%|
|反弹至夜盘末值2135的假设|+240|−30|−140|−280|1.71 / 36.84%|

仅为放弃交易的对照。至1月8日14:55，先到一月收盘2108或越过昨结2145一跳即按该价退出。按[10吨一手、3月12日末交易](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/contract_meta/part-013.json)，[交易参数转载，12月31日](https://chinaexchangecirculars.com/zh/parameters/czce/rm/)和[郑商所细则](https://www.czce.com.cn/cn/content_file/flfg/zcjywgz/pzxz/2026/5/338bbcd6027246f792a776ca7c59f5f4.pdf#page=1)每跳1元/吨。每手两跳20元、手续费3元、资金与其他7元，保本回补价低于起点3元。资金按结算的7%约1492元，升3个百分点多639元，不展期。假设从2131连续按6%上板并以板价结算，参考价起一次、两次约亏1349、2704元，实际按最新交易所和经纪商调整。

若先跌到31日低2123，现价试错也仅有10元净利，等反弹会错过这段。若供应增加、期价先反弹至2135再回2123，净利90元，低于140元计划损失。若因压榨收缩而反弹，空头依据更弱。按[20日年化12.59%](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/market_state/part-003.json)除以√252，日波幅约17元，11元容错很小。1月4日日盘反弹至2135时只观察当时已公布的仓单有无增加，先到2108、2146或4日14:50即结束观察。仓单，未公布就记未知，不按事后增量回填，也不重启交易。

## 8. 商品期权专项

IV采用Wind原报，历史波动用同月结算收益，只作量级对照。

**要买的是三月相对补涨，二月单腿认沽不能替代。** [沪铜二月美式期权](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_SHFE_CU/part-001.json)1月25日到期，抽4腿，96000购、沽收4246、1316，IV 25.03%、25.23%，Δ 0.6920、−0.3087。执行价靠近结算，偏离收盘。92000沽收582、Δ −0.1504。没有合格双翼或第二个可比到期。若二月到期仍有96380，即便月差如期收窄，买96000沽仍损失6580元权利金再加费。按31日15:00历史买卖盘1310/1350（6/1手），付卖一需6750元。IV低于过去20日实现波动也不足以买波动。

[菜粕三月美式期权](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_CZCE_RM/part-001.json)2月3日到期，10腿中9腿成交。2125购、沽收42.5、40元/吨，IV 15.68%、15.69%，较历史实现约贵3.1个百分点。2200购Δ 0.2835、IV 18.24%，2050沽Δ −0.2059、IV 14.81%，均在0.05容差内，购减沽+3.43点。沽2050样本持仓13485手，购2200有8375手，不能识别交易者方向。无第二期限验证，不能外推。

按[RM703P2125](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/options_CZCE_RM/part-001.json)一手权利金400元、往返摩擦30元（费及占资10、冲击20），1月8日尚余26天，以年息1.5%、Black 76作欧式近似，不含美式提前行权溢价。表为到该日退出的元损益，未用期货止损。

|三月期货退出价|事件退潮IV 12%|维持15.69%|跳升至19%|
|---|---:|---:|---:|
|2108|−67|+15|+88|
|2127|−169|−85|−10|
|2146|−250|−169|−95|

若持至到期并即时了结行权敞口，净额约为10×max(2125−期价,0)−430，保本2082。31日15:00历史报价39/42.5（1/2手）。若付卖一，保留出场冲击和其他费用各10元，成本变445元，保本2080.5，2108与IV不变时的15元账面优势消失。按计划日到2108且波动回落，买沽仍亏。裸卖虽可收时间价值，向上跳价能伤及卖购，供应骤增能伤及卖沽，均无已验证的尾部补偿。

## 9. 下一合法交易窗口风险地图

**节后先看三月铜能不能成交。** 上海与郑州1月4日08:55至09:00集合竞价，09:00起连续交易，当晚恢复夜盘。[上海通知](https://www.shfe.com.cn/publicnotice/notice/202612/t20261228_834672.html)与[郑州通知](https://chinaexchangecirculars.com/zh/notices/czce-2daef4f70417a185a2f0/)所指均为北京时间。31日早间铜价已对关税消息反应，之后海外油价和货运风险又有变化。节后跳空可能超过两项计划损失。组合指令、扩板与现货发布先后直接决定【C4】是否仍有余地。

**上期跟踪**　[12月31日07:44原案](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/6029160698dee5ce98c1c7fa2fd5ebd8cde48a39/reports/2026/12/31/20261231T131012+0800_23541d35c7fbaedfb5fda7fe384c6804/commodities.md)均只观察。K1玉米[C2703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-005.json)全日最低2113，未见2108，14:30到期。M1甲醇[MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-008.json)自[前夜3066](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-012.json)至日高3220、收3218，收盘已高于3109，修复方向成立，15:00前首次时序未知，观察结束。N1多两手[NI2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-002.json)空五手[SS2702](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/futures/part-004.json)，钢价减0.08倍镍价从[镍110010](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-012.json)与[钢13645](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/night/part-023.json)对应的夜末4844.2收窄至4658.2。原定1月4日至5日的出口放行与镍铁到港报价尚未到观察窗，仅保留至5日14:55，不按价差已经变化推定触发。

## 10. 未来24小时／7天事件

|北京时间|已知与待证|对判断的影响|
|---|---|---|
|1月1日13:01|[美国精炼铜税率生效](https://www.whitehouse.gov/presidential-actions/2026/12/further-strengthening-actions-taken-to-adjust-imports-of-copper-into-the-united-states/)，美东00:01|实施本身已有预告，豁免范围改变或报关流向逆转才是新增信息|
|4日至6日日盘|上海升水、进口到货、可交付仓单，实际发布时间为准|升水回落伴仓单增加才支持近端缓解，仓单只作观察。菜粕看相同油厂的库存及订单|
|5日、7日23:00|[美国供应管理协会制造业、服务业](https://www.ismworld.org/supply-management-news-and-reports/reports/rob-report-calendar/)|投入价格偏强同时订单偏弱，倾向成本冲击，不能追工业需求|
|6日23:30常规窗口|[美国能源信息署周报安排](https://www.eia.gov/petroleum/supply/weekly/schedule.php)|若油品库存仍增且运输无实损，削弱供应溢价持续性。实际中断叠加去库则撤回此看法|

## 11. 最终行动四行

A. 继续空仓，最容易错过【C4】三月补涨，开板后剩余收益可能已不足。

B. 【C4】仅在第7章首笔条件与组合约束同时满足时再评估开仓，不加仓。

C. 1月4日起看注册货源能否跟上华东到货，判断挤压是否缓解。

D. 避开裸空二月铜和【R2】追空菜粕，前者承受近月挤压，后者只靠薄量近月提供目标。
