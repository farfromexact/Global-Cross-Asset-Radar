# A 股收盘｜中证1000赢在高开，回吐之后还剩多少优势？

交易日 2026-12-14｜信息截点 北京时间 2026-12-14 20:40｜[权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_manifest.json) `9e8d064b1cacb3febd322cbdfa11f2059f8c2c14`｜[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/radar_manifest.json) `fc6079cf0f6858b3ae165259a50b0b01cf962d8c`，仅交叉核对股指衍生品。

## 一、市场判断

**继续空仓。等中证1000在开盘后也能跑赢沪深300，且涨势覆盖成交活跃的留样股，再上调对小盘延续性的判断。** 今天[中证1000涨0.62%，沪深300涨0.21%](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)，开盘时两者相对前收已分别涨0.81%、0.08%。从开盘到收盘，前者跌0.19%，后者涨0.13%。保持沪深300走势不变，中证1000从6185.61点开出，收在6193.60点才算追平它的日内收益，实际收6173.74点，少了近20点。

未来一至五个交易日，倾向多数股票的短线修复仍有余地，对中证1000持续领先信心偏低。部分日内差异与高开股构成有关，做空也缺依据。[当天35只指数ETF](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-14/part-0106a326a19b34bb879b.parquet)均未同时确认份额与净值的源日，[逐股融资和独立两融总额](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-14/part-e0bbf447bc34f5ebca22.parquet)也未取得当日有效数。能确认的是价格上涨的范围，增量资金的身份和规模仍未知。

## 二、市场内部发生了什么

[指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)最晚16:02:30取得，7只指数均有涨跌幅，换手率均缺。[全A广度](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)行情数据取至16:02:49，[逐股开盘等补充字段](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)至16:03:02。全A 5,582家中4家停牌，有效5,578家，涨3,743、跌1,673、平162，中位数涨0.67%，成交14,989.66亿元，上涨股占成交59.58%。站上20日线的占75.55%（有效5,547家），站上60日线的只占23.64%（有效5,486家）。

下表用[11日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)按代码取交集，**所有价格、交易状态和成交额都固定在14日**。第一组数字按日涨幅大于零，最后两列按收盘高于开盘。金额均为该组股票的全天成交额，不能据此分配盘中成交时段或判断资金流向。

| 指数与名单 | 日涨家数／有效家数 | 日涨股成交／有效成交（亿元） | 占比 | 收高于开盘家数 | 对应成交占比 |
|---|---:|---:|---:|---:|---:|
| 沪深300 旧 | 201／300 | 2,337.47／3,706.74 | 63.06% | 190 | 58.79% |
| 中证1000 旧 | 698／1,000 | 1,778.90／2,858.42 | 62.23% | 551 | 44.86% |
| 沪深300 留样 | 182／270 | 2,216.33／3,504.98 | 63.23% | 171 | 59.17% |
| 中证1000 留样 | 638／900 | 1,568.95／2,431.22 | 64.53% | 505 | 47.47% |
| 沪深300 新 | 189／300 | 2,312.73／4,046.45 | 57.15% | 178 | 52.51% |
| 中证1000 新 | 658／1,000 | 1,659.01／2,819.64 | 58.84% | 531 | 44.57% |

中证1000日涨家数占比在旧、留、新三组领先2.80、3.48、2.80个百分点，按成交额却从落后0.83个百分点变成领先1.30、1.68个百分点。沪深300剔除的30只涨19只，新增30只仅涨7只，上涨股成交占比从被剔除组的60.04%降到新增组的17.80%。中证1000剔除100只涨60只，新增100只涨20只，相应占比49.15%和23.19%。换名单就能翻转成交排名。换起点影响更大，三套名单从开盘算，家数和成交两项都由沪深300领先。

[按总市值排名](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_screen.json)，前300名与沪深300重叠260家，末1,000名与中证1000重叠 **零家**。末组667／999家上涨，不能用它给中证1000作证。[中证500](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)旧名单涨340／499家、上涨股占成交56.79%，共同留样涨326／449家、占66.12%，新名单涨352／499家、上涨股占成交63.16%，新名单两项都胜过中证1000，旧名单却两项都落后。从开盘算只有45.24%的成交来自收高于开盘的股票。上证综指、创业板指分别涨0.10%、0.25%，上证50、科创50分别跌0.14%、1.10%。

[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/sector_rotation/trade_date=2026-12-14/part-366c3ffa78a8c7e61db8.parquet)16:03:07取得，31个行业有26个涨，唯一缺收益的是二级林业，行业换手率待补。汽车涨2.27%，230／290家涨。[电子、计算机成分股](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)合计约占全A成交30.2%，两行业指数分别跌0.65%、0.08%，个股涨228／494、137／335家。在两个指数的留样中同时拿掉这两业，中证1000有475／748家收高于开盘，占成交55.59%，沪深300为160／220家、72.68%。剔除两业足以让前者越过半数，仍追不上后者。

**数据仓全量筛选，本轮核对原始行值。** [筛选正文及八份明细索引](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_stock_candidates.json)为 computed，广度 matched，八份5,582个代码无重复。交易有效者都有市值，361家缺行业，余5,217家可与申万一级和当日总市值五分位分别比较。要求[8日至14日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-08/part-454bc7f8dddc91d65c65.parquet)五日复合收益及相对[7日至11日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-07/part-ae853f10c395d42a6285.parquet)五日均额的倍数可算、当天成交至少1亿元，剩2,642家。相对两组中位数同向偏离至少5个百分点，强131、弱66家。[600593.SH](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/05.csv#L553)行业差显示为−5，底层浮点值略高于−5，按[取整前排名](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/equity_stock_screen.py#L118-L132)不计入。

两端成交最大的股票同属计算机、同在最高市值五分位（高于151.06亿元），两组中位数分别为−0.284%和+0.576%。[常山北明](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/01.csv#L59)收25.18元，涨5.71%，高5.99和5.13个百分点，成交103.82亿元，前五日均额的1.12倍，五日涨6.16%。[华胜天成](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/stock_rows/05.csv#L421)收23.48元，跌7.34%，低7.06和7.92个百分点，成交98.42亿元、0.88倍，五日跌17.59%。两只[均不在当日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)沪深300、中证500、中证1000中。这种分化不支持买入整个行业，也不能直接带动这三个指数。

## 三、最值得分辨的两种解释

**更像一次高开后的分化，还是小盘已经失去承接？** 最有利于后者的证据是，同一批留样中，要求收盘同时高于前收和开盘，中证1000只有492／900家、占成交46.52%，沪深300为150／270家、52.63%。[五分钟指数](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/index_intraday_5m/trade_date=2026-12-14/part-4784a35fcc0204f0b355.parquet)也表明，从09:35至收盘，中证1000落后0.54个百分点。但改从11:30起算，它反而领先0.09个百分点。不能把早盘回落外推一整天。

**两组股票的高开幅度不同，会影响日内对比。** 用[14日逐股开盘、前收和成交额](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-14/part-225336297390903cb138.parquet)复核，留样中高开超过0.5%的股票，中证1000有472／900家，占成交65.71%，沪深300只有73／270家，占35.67%。只看平开或低开股，前者201／244家收高于开盘，占成交75.46%，后者105／141家，占67.13%。平开和低开的这一组并不支持小盘股普遍缺乏承接。

进一步把开盘相对当日前收的涨幅按百分数保留六位，以−1、−0.5、0、0.5、1、2为上界切七档，边界归低档。每档先算收盘高于开盘的股票的成交占比，再按两指数该档各自成交权重的平均值加权。统一高开分布后，中证1000为54.65%、沪深300为51.75%，差距由−11.69翻到+2.90个百分点。但当日成交额会受当日涨跌影响。固定这1,170只股票和14日价格，档内、档间均换成[11日成交额](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)，两组变为49.29%和51.01%，中证1000又落后1.72个百分点。

仍按14日成交额，再按申万一级拆分，要求每格双方至少两家，剩41格、454和192家。在这批相同股票里，只调高开分布领先0.91个百分点，行业与高开一起调却落后1.32个百分点。其中，通信行业高开超过1%且不超过2%的一格，两组仅15家和4家，日内上涨股成交占比却是8.47%和91.52%。只去掉这一格，给剩下40格重新计算权重，差值就从−1.32变成+4.58个百分点。门槛提高到每格各五家，仅剩256和111家，结果又变成领先7.95个百分点。**结论对可比样本太敏感，既不能认定小盘持续占优，也无法把回落全部归因于机械回吐。** 高开本身也可能反映需求，分组只是描述性对照。

多日表现是支持延续的反证。[中证1000相对沪深300](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/style_relative_performance/trade_date=2026-12-14/part-7d6545840845c654406c.parquet)五日多涨3.13个百分点，20日少涨0.32个百分点。逐日把收盘除以开盘再分别连乘，[8日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-08/part-0eda4559c0fb8e432a75.parquet)、[9日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-09/part-7962f04287cde6c513b8.parquet)、[10日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-10/part-e317fad50c468efc0208.parquet)、[11日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)、[14日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/index_daily/trade_date=2026-12-14/part-25f99fb1d45ec10331d3.parquet)五个日内时段中，中证1000合计涨4.35%，沪深300涨1.07%，并非天天靠跳空。但只从8日收盘算到今天，分别跌0.02%和0.39%，领先收窄至0.37个百分点，五日优势高度依赖起点。

**资金证据落后一个交易日。** [14日ETF](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-14/part-0106a326a19b34bb879b.parquet)截至16:04:05有35只样本，全部标记等待披露，估算有效数为零。最近可算的是[11日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)相对[10日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/etf_flow/trade_date=2026-12-10/part-c1f342987e91011d44f7.parquet)的份额变化，乘11日未复权单位净值。每组5只，12日10:37:15取得，无折算标记。下表单位为亿元，最大一只按绝对额选，占比的分母是组内绝对额之和。

| 跟踪指数 | 估算净申赎 | 最大单只及贡献 | 绝对额占比 | 剔除后净额 |
|---|---:|---|---:|---:|
| 上证50 | +0.80 | 510050 +0.75 | 93.5% | +0.05 |
| 沪深300 | +14.24 | 510300 +13.35 | 93.7% | +0.89 |
| 中证500 | +16.19 | 510500 +14.42 | 89.1% | +1.77 |
| 中证1000 | +57.46 | 560010 +55.38 | 96.4% | +2.07 |
| 中证A500 | +22.14 | 159338 +10.27 | 46.0% | +11.87 |
| 科创50 | +38.26 | 588080 +26.40 | 65.3% | +11.86 |
| 创业板指 | +55.04 | 159915 +54.76 | 98.8% | +0.28 |

35只合计约+204.13亿元，剔除560010仍有+148.75亿元。单看中证1000，560010增加21.60亿份，乘2.564元就解释了55.38亿元。去掉各组最大产品，领先者换成中证A500，且只比科创50多约0.01亿元。

[11日逐股](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[10日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet)按代码匹配3,896家，沪1,682、深1,859、北355。[11日融资汇总](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-11/part-3142659cbf4148f23de3.parquet)最晚14日16:02:18取得，融资余额20,617.31亿元，同样本减少6,894,227,737元，买入1,199.69亿元减偿还1,268.63亿元，原值净减6,894,227,810元，两者差73元。另查独立 EDB M0075992 行，市场两融余额由[10日22,361.74亿元](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/margin_financing/trade_date=2026-12-10/part-e21cd7e9a11c73d0ebcb.parquet)降至11日22,267.59亿元，减少94.15亿元。[14日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/chat/radar_screen.json)16:02:49，沪、深、北三地分别匹配0／1,682、0／1,859、0／355家，EDB也缺，当日杠杆方向不能沿用11日。

**近月减仓大部分被远月增仓抵消。** [14日期指](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)16:03:13取得，与[11日同合约](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_daily/trade_date=2026-12-11/part-c33289464c7aefec38fb.parquet)逐一比较，前一日结算最晚于14日16:04:48复核，16张均与今前结一致。下表各格为[期货收盘减现货收盘的点数](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-14/part-477e9274c59dc36b9afa.parquet)／持仓变化手数。[商品仓合约明细](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_derivatives/part-001.json)同日收盘、结算、成交和持仓均吻合，[主力基差率](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_derivatives/part-005.json)由小数乘100后与权益仓一致，均源于Wind。

| 品种 | 2612 | 2701 | 2703 | 2706 | 四个合约总持仓／变化 |
|---|---:|---:|---:|---:|---:|
| IF | −8.45／−14,573 | −39.65／+4,239 | −93.85／+5,824 | −182.25／+2,912 | 297,864／−1,598 |
| IH | −7.87／−6,295 | −30.07／+1,464 | −78.07／+2,132 | −130.47／+512 | 105,807／−2,187 |
| IC | −9.50／−14,653 | −78.90／+4,828 | −193.30／+4,496 | −382.30／+5,137 | 296,129／−192 |
| IM | −6.14／−29,814 | −65.74／+13,323 | −177.34／+9,295 | −356.54／+4,904 | 529,341／−2,292 |

IM2612收6,167.6、结算6,158.4，12月18日到期。三个远月增27,522手，数量上抵消近月减仓的92.3%，无法确认是否来自同批账户。[11日](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/futures_basis_spread/trade_date=2026-12-11/part-dbad8ec53d1eb997200f.parquet)到今天，近月由升水6.69点转贴水6.14点，1月贴水从51.51加深至65.74点。期货反而跑输现货，削弱“空头主动抢回推动上涨”的解释。[14日会员数据未通过验证](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/manifest.json#L420-L424)，最近[11日榜单](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/cffex_member_positions/trade_date=2026-12-11/part-477282881eeae894a320.parquet)于12日10:37取得，15个合约多空各前20席，缺IH2701。IM2612多头榜减18,551手、空头榜减23,730手，分榜变动不能相减当作今天的机构净买入。

**下行保护仍有溢价。** [14日期权逐腿行情](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-14/part-5a0d81ad0dc14f59da17.parquet)截至16:04:32，共2,196张合约、1,984个有效IV，[54组标的与到期](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/option_expiries/trade_date=2026-12-14/part-ded9488186ebe96f5fc4.parquet)中三类股指占18组、647／764张有IV。Wind年化小数乘100，在有成交的有效认购认沽配对中取最靠近现货的执行价，双腿IV取均值。依次列2612、2701、2702、2703、2706、2709，HO为10.81%、12.25%、13.81%、14.20%、14.44%、14.19%，IO为14.50%、16.87%、17.73%、18.02%、18.39%、17.94%，MO为28.62%、30.16%、30.97%、29.39%、28.79%、28.65%。IC无直接对应股指期权，未用ETF代替。

[11日MO2612](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/options_surface/trade_date=2026-12-11/part-1c182eae40b79bd4e0b0.parquet)的IV最晚12日10:37补核。[滚动平值](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/data/analysis/option_expiries/trade_date=2026-12-11/part-8427856c9649ee54bb8f.parquet)从6100移至6200，IV由31.98%降到28.62%，固定6200，前值为认购31.36%与认沽31.19%的均值31.275%，实际降2.655个百分点。按[绝对Delta距0.25不超过0.05](https://github.com/farfromexact/China-Equity-Engine/blob/9e8d064b1cacb3febd322cbdfa11f2059f8c2c14/wind_market_pack_20261201/process/enhanced_build.py#L74-L89)，12月18日到期的6300购、6000沽的Delta为+0.2846、−0.2378，认购减认沽IV为29.02%−30.12%=−1.10个百分点。11日用5900沽得到−3.98，固定今天的6000沽在11日Delta为−0.3019，越界。1月6500购、5700沽的Delta为+0.2674、−0.2302，差为−3.30个百分点。HO、IO近月最近的沽腿分别为−0.1783、−0.3055，不报偏斜。保险价格不能单独预测方向。

同一对[MO2612的6200购沽](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_derivatives/part-003.json)收73.6和110.2点。[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_radar/part-001.json)按接近正负0.5的Delta选中相同执行价，用[Black-76](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/src/china_commodities/index_analytics.py#L15-L123)、远期6,162.94、年率1.5%和4/365年，得到约35.14%。按两腿合价183.8点反算，远期换成该档平价推导的6,163.39，结果仅变至35.15%。若只把年化时间改成6/365年，则约28.69%，已很接近Wind。六天只是敏感性假设，实际距到期四天，Wind内部计时未证实。两条序列分开看。[商品仓盘口](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/index_books/part-001.json)标记时钟未验证，权益仓也没有这两腿的有效同步买卖价，无从确认可成交优势。

## 四、下一次怎么验证

按[上交所交易时间](https://www.sse.com.cn/lawandrules/sselawsrules2025/stocks/exchange/c/c_20260424_10816482.shtml)和[休市安排](https://www.sse.com.cn/disclosure/dealinstruc/closed/)，下一次观察为12月15日周二，沪市09:15开始开盘集合竞价，15:00竞价收盘。等当日逐股数据齐备，再按相同交易过滤复查，不能用收盘后才知道的结果倒推能按收盘价成交。

**主看今天的留样股，明天收高于开盘者能否同时占到成交多数并超过沪深300。** 固定900与270只代码，分母用各组当日有效成交。50%代表成交多数，组间差为零代表追平。若中证1000同时越过两道线，且从开盘到收盘指数也跑赢，才把判断上调到小盘主动延续。若仍不足一半、落后沪深300，连匹配高开程度后也落后，就下调修复判断。指数、留样和分档结果分歧，维持空仓。这些条件用于检验本次解释，未估计可交易胜率。
