# A 股收盘 Radar｜大盘的优势，换一组股票还剩多少？

交易日 2026-12-30｜北京时间信息截点 2026-12-31 07:44｜研究 v31。权益仓 `ce1f00ffd99b9515ca9e7a09d61a0a639699fe57`，商品仓 `e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7`。

本文保留07:44时点的判断，实际交付晚于截点。下文“今天”和“未来24小时”从该截点起算，已过的观察或交易窗口不顺延，不能据此补做，也不推定成交。

## 1. 市场判断

**继续空仓。** 今后24小时最可能漏掉多一手沪深300、空一手中证1000的一月价差延续。若[一月组合](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/latest.json)在今日14:55可平价比昨收高40单位，扣900元约赚3100元，但回到[周一收盘附近](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_history.json)就要亏近1.94万元。[昨天全市场](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/radar_screen.json)只有24.48%上涨，大盘在多数行业内也更强。未来一至五个交易日仅弱偏大盘，延续确信低。换一组股票，前四日的成交优势就会跨过半数线。此前相似分化后五天的相对收益中位数也为负。现货能确认当日风格，无法确认防御性调仓会持续。

31日盘中即使价差回调也不新开仓。收盘若同时满足收益和上涨成交占比领先的行业仍过半，再重估节后第一组。否则不升级。昨天的实际成分差距很大，回调却可能意味着它正在消失。

## 2. 市场内部发生了什么

**指数上涨掩盖了大量个股下跌，但市值最小的一千只并不在中证1000里。** [权益仓指数、广度、分组和交集](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/radar_screen.json)的行情与广度于30日16:06—16:07取得。[固定窗口](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_history.json)对29、25、23、2日收，收益单位%。

|指数|收盘点|1日|3日|5日|20日|
|---|---:|---:|---:|---:|---:|
|上证50|2794.98|1.40|1.57|1.10|−1.55|
|沪深300|3950.52|0.98|1.22|0.54|−3.08|
|中证500|6311.39|−0.07|−0.10|−1.02|−3.98|
|中证1000|5879.39|−0.92|−0.86|−1.92|−6.40|

[全A成交](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/radar_screen.json)1.258万亿元，涨1365、跌4131、平81。上涨股只占成交41.01%，收益中位−1.79%。沪深300真实成分204/300上涨、中位+0.82%，中证1000为346/1000、−1.02%。总市值前300则为210/300、+0.91%，上涨成交占64.54%，与沪深300重合257家。市值尾部一千只有效995家，78家上涨，占成交9.24%，与中证1000重合零家。用较接近中盘的市值第801—1800名替换空腿样本，上涨359/1000、占成交32.81%。弱势仍在，幅度大幅收窄。

数据仓全量筛选，本轮核对原始行值。[筛选及同版历史清单](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/radar_stock_candidates.json)已计算，广度匹配。按代码复算[1](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/01.csv)、[2](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/02.csv)、[3](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/03.csv)、[4](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/04.csv)、[5](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/05.csv)、[6](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/06.csv)、[7](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/07.csv)、[8](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/08.csv)八份明细，行情相关字段最晚30日16:07:35取得，698×7＋699＝5585个不同代码，剔除停牌8家，交易且有收益、成交的5577家全部有市值，行业缺365家。行业和市值五分位双可比5212家，五日收益及成交倍数各5565家。历史齐、双可比且当日成交至少1亿元的2315家中，同时偏离两组当日等权中位数至少5个百分点，上侧112家、下侧130家。五日用24—30日复合收益，量比用23—29日均额。

[启明星辰002439，02表250行](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/02.csv#L250)收21.30元，涨10.02%，相对计算机−2.20%及最高市值组+0.16%分别多12.22、9.86个百分点，五日涨41.25%。[峨眉山A 000888，01表335行](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/01.csv#L335)收21.53元，跌7.91%，相对社会服务−1.97%和第四组−1.34%分别少5.94、6.58个百分点，五日仍涨18.23%。前四天分别涨28.38%、28.39%，第五天走势分开。两只的当日成交额相对前五日分别为2.85、1.31倍，强势股内部已经分化。限于指数研究，不因一个涨停上调科技风格。

[分区清单](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/manifest.json)显示行业156行中涨跌和金额各155个，换手缺失，指数换手亦缺。原行业与调样前后成分Parquet未能解码。以下按CSV重建同级等权分布，不报行业指数贡献点数。缺两期成分标记，不能对旧名单、留样、新名单固定同天重算两种广度，真实成分成交占比也不拿市值组代填。

## 3. 最值得分辨的两种解释

**更像广泛的规模分化，但单日再平衡能解释相当大一段，不宜追价。** 在行业有效的31个申万一级组中仅5个中位数为正。银行40/42上涨、中位+0.93%，机械设备66/542、中位−2.96%。先对全市场有效样本按总市值分五等份，再在各行业比较。取最大、最小两组各至少10家作为可比条件，19/19行业大组领先，中位差3.00个百分点。把最低组换成次高组，缩至18/21领先、差1.08点。改看上涨股成交占比，17/21领先。改用五日收益，对应20/21、差1.80点，按五日赢家当日成交占比只剩15/21。两项在同一行业同时领先，当日17/21，五日15/21。行业构成不能解释所有差距。

**剔除末日，只有原五分位比较的成交证据翻转。** 固定30日市值分组和成交金额，用（1＋五日收益）÷（1＋30日收益）−1还原24至29日的四日收益。五日与单日收益之差在±0.000000005个百分点内按平盘处理。[中国电建601669，06表309行](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/stock_rows/06.csv#L309)五日收益2.63736264%，30日涨2.63736263736%，反推四日仅高约2.57×10⁻⁹个百分点，落在五日字段末位舍入误差内。[英为财情12月23日与29日收盘](https://cn.investing.com/equities/cn-power-const-historical-data)均为4.55元，归平后建筑装饰最大组赢家成交占比从57.48%降至48.07%，低于次大组48.84%。最大组对次大组，四日收益中位数领先16/21，四日上涨股占30日成交的比例领先8/21，两者同时领先也仅8/21。这里固定的是30日的成交权重，无法还原前四日真实交易强度。

改为市值前300名对第801—1800名，同样要求行业内两组各至少10家，同时领先的行业当日11/12、五日10/12、前四日7/12。这组更接近指数的规模范围，行业数却从21减至12。分界和样本都变了，不能把7/12与8/21的差全归因于市值。30日的领先在两种口径都明显，去掉末日后是否仍过半依赖样本。从25日收盘至29日，沪深300仅领先中证1000约0.18个百分点，算到30日却有2.08点。上证50当日更强，三日也领先，但以300对1000可以把两条腿的名义金额配得更近，少把少数权重行业波动带入。50的一手约83.75万元，比1000的一手少约33.63万元。

[30日权益摘要](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/radar_screen.json)中，七个指数各5只ETF，30日份额及净值虽各有35个字段值，但源日确认0/35，披露递延。29日的 `previous_session.sample.usable` 也是0。[同版29日分区清单](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/manifest.json)的 `estimated_net_creation_cny` 却在逐只表有值35/35、指数汇总有值7/7。摘要衡量确认后可用范围，清单只计估算字段有值的行数。无法逐只复核确认标记、份额折算与异常事件，不能据此算净申赎、最大单只绝对额占比和剔除后净额，更不能认作零申赎或移作30日证据。[商品仓四只ETF](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/radar_screen.json)重复份额且单位待核。两融10行按scope分列，融资余额和买入、偿还均未确认，沪深北覆盖0/1682、0/1860、0/357，独立EDB市场两融余额亦缺。仅29日3899家共同样本融资净变动−10.34亿元，30日16:06取得。没有30日资金撤出的实证。

12月30日，[中国诚通](https://www.cctgroup.com.cn/cctgroup/2026-12/30/article_2026123018325929300.html)披露累计使用回购增持再贷款资金增持上市公司股票超600亿元，[中国国新](https://www.crhc.cn/rmzx/tzggs/2026/12/1241411b4a204f3292b50ef79c0ce629.htm)披露自2025年4月以来旗下相关主体用再贷款及自有资金累计增持近700亿元。两者都提到后续支持科技类央企。若长期资金偏向这些公司，行业内也会出现规模分化，但累计数没有给出30日新增金额、所买成分或特定指数净流入，无法据此认定当天买方身份。若仅是少数央企受到承接，同业大组的收益与上涨成交优势可能很快分离。若广泛偏好大型企业，两者更可能一起延续。

[中金所合约逐月行情](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/latest.json)按2027年1、2、3、6月排列，收盘和跨期用点，持仓用手。两仓16个收盘、持仓、增减与基差相符，同源只计一次。成交和结算以商品仓逐约表为准，权益原分区不能解码，未声称双核。

|期指|收盘|各月日增仓|总持仓（日变）|三月减一月|
|---|---|---|---:|---:|
|IH|2791.8/2776.6/2768.2/2724|3821/654/8283/1268|107381（+14026）|-23.6|
|IF|3944.4/3920.4/3905/3825.2|2312/1714/7651/2189|311424（+13866）|-39.4|
|IC|6291.6/6244/6195/6028.8|3712/72/5630/2248|289032（+11662）|-96.6|
|IM|5869.2/5821.4/5781.8/5620.6|7303/247/16913/2001|533370（+26464）|-87.4|

16个月份都增仓，简单的近月减、远月增无法解释。12月30日17:15[中金所排名转载](https://www.kanpanba.com/futures/2026-12-30)覆盖13份合约各两张前20榜，共520行。按同时入两榜的席位计算，未平仓买增减去卖增减，[IF一月](https://webnewslt1.pobo.net.cn/DATA/STOCK/6859376.HTML)为−11，[IM一月](https://webnewslt1.pobo.net.cn/DATA/STOCK/6859385.HTML)为+1055，[三月](https://webnewslt1.pobo.net.cn/DATA/STOCK/6859386.HTML)与[六月](https://webnewslt1.pobo.net.cn/DATA/STOCK/6859387.HTML)合计−524。[IM一月14个共同席位](https://webnewslt1.pobo.net.cn/DATA/STOCK/6859385.HTML)买持仓增5782手、卖增4727手，仅两席卖仓下降共447手。净增1055主要反映买仓增得更多，不支持广泛回补。与[29日](https://www.kanpanba.com/futures/2026-12-29)比，IF前20净额少86手，剔除[新增披露二月](https://webnewslt1.pobo.net.cn/DATA/STOCK/6859377.HTML)净额−546手后共同月份却多460手。均不足以识别最终客户的现货方向。

[权益Wind平值](https://github.com/farfromexact/China-Equity-Engine/blob/ce1f00ffd99b9515ca9e7a09d61a0a639699fe57/data/chat/radar_screen.json)取最靠现货的有效配对，12月30日16:09取得，1月15日到期的上证50期权HO2800、沪深300期权IO3950、中证1000期权MO5900年化IV为9.99%、14.02%、29.78%。同执行价MO认购和认沽各比29日高0.70个百分点，29日部分收盘30日16:06补取，仅作当下比较。中证500期货IC没有对应的这三种期权。

[商品仓模型](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_latest.json)与[历史](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_history.json)均按 separate_prices_v3，以收盘和结算分别反推远期。1月三者收盘IV为10.163%、14.275%、30.323%，结算10.170%、14.275%、30.323%。[逐腿观察](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/latest.json)中收盘认购Delta仅0.179、0.1992的HO和IO都不够0.20，结算亦然，不报标准偏斜。MO两翼+0.202/−0.241，收、结均合格，认购减认沽−3.575个百分点，两翼均值减平值+1.630。Wind翼Delta未复核，不拼序列。

最能改变解释的是换腿。[29日](https://webnewslt1.pobo.net.cn/Data/STOCK/6858236.HTML)至[30日](https://webnewslt1.pobo.net.cn/Data/STOCK/6859400.HTML)，滚动收盘偏斜从−3.140变−3.575，但认沽从5700换成5600。按各日模型远期和固定利率1.5%，固定C6200/P5600的29日Delta为+0.233/−0.217，也合格。认购IV由28.964%到30.165%，认沽由33.718%到33.741%，固定偏斜反而回升1.179个百分点。把滚动变化解释成保护性买盘加速，证据不足。

**上期跟踪**　[12月26日12:53的I2](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/b99788d952c89873337a0fabaeda0d51227e2a96/reports/2026/12/26/20261226T131754+0800_8032254ed08199422a2833380e504b82/china_equity.md)、[11:18的A1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/b99788d952c89873337a0fabaeda0d51227e2a96/reports/2026/12/26/20261226T113848+0800_d4f6366b5074a58d66f2eae2e0844b33/china_equity.md)、[07:21的I1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/b99788d952c89873337a0fabaeda0d51227e2a96/reports/2026/12/26/20261226T074340+0800_48a985377c4819bb44632196dbde3a72/china_equity.md)都是空中证1000期货IM2701。按[12月28日该合约开高低收](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_history.json)，首价5878即低于5883.4、5890、5883.4各自撤销线，优先撤销，最高5951亦未及5956、6020、5985。原10:30、14:30、11:30三窗均过，不推定成交。旧组381家至少191家收复12月23日收盘、原成交额权重是否过半及去金融后1000上涨成交占比，缺28日逐股路径与原成员标记，未能判定。新一轮按30日成分重评。

## 4. 下一次怎么验证

**下一个收盘只把同业大组能否继续领先作为主观察。** 31日收盘后按同样过滤重建市值五分位最大组对次大组，以各至少10家的行业为分母。每个行业须同时满足最大组收益中位数更高、上涨股成交占比更高，才计为领先。这样的行业超过一半才保留弱偏大盘的判断。若收益领先单项也不过半则撤回，若只有收益领先过半则降至中性，保留风格观察。这是本期多数检验。它不用于盘中开仓或加仓。

[国家统计局2026日程](https://www.stats.gov.cn/sj/fbrc/ljxxfb/202512/t20251224_1962137.html)把12月制造业PMI安排在31日09:30。[11月30日发布值](https://www.stats.gov.cn/sj/zxfbhjd/202611/t20261130_1965955.html)中，大型49.6、小型47.8、新订单49.4。调查口径按企业规模划分，与上市公司市值分组不一致。若小型改善、订单回到50以上，检查大盘领先是否收窄，公布前不引用结果。[中金所12月18日通告，中银国际期货21日转发](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50571)与[上交所12月23日通告](https://www.sse.com.cn/disclosure/announcement/general/c/c_20261223_10841920.shtml)均明确1月1—3日休市，4日复市。按[华泰期货合约表第7页](https://htfc.com/wz_upload/png_upload/20250703/175153382525404e38d.pdf#page=7)，境内股指期货下一连续时段为北京时间12月31日09:30—11:30、13:00—15:00，最小变动0.2点，普通限幅按昨结上下10%测压。

**一组日内交易为什么连回调也放弃。** [12月30日15:00收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/latest.json)沪深300期货IF2701为3944.4点，结3944.8、成交33829手，中证1000期货IM2701为5869.2点，结5878.0、成交73825手。多IF一手、空IM一手，每点300、200元。令E＝3IF−2IM，C＝3沪深300−2中证1000。开仓用IF卖一与IM买一，退出反向，组合每变一单位盈亏100元。名义118.332万对117.384万元，净多9480元，波动风险并未抵消。一月E＝94.8，比C＝92.7835贵约202元。三月同配比E＝151.4，相对又贵5660元。

只模拟12月31日09:35至11:30前第一组的等待价值。09:30起用交易所逐笔更新的足一手双边和现货，须同秒齐全，按每次更新复验，先查撤销。留前五分钟辨别开盘和数据发布冲击。若首次可买E入0至20且C>0，两者相差不超5才有可比性。提前入区、先破0或先到158.8、C≤0、初验失配、缺记录或超时均舍弃。两腿不能一起锁定就放弃，孤腿立即平。固定IF＝3944.4时，IM＝5906.6给E＝20，若现货同步回到17.98则可行。现货仍在92.78就不做，折价可能来自基差变化。

[近20次现货日变化](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_history.json)绝对值中位128.30，跌至少74.8有5次，未证明上午会有机会。E从−134到94.8，等回吐约三至四成，保留C正值以检验突破，5取近八次一月收盘绝对偏差中位4.92的约数。目标158.8取再走半个常见日幅，若E回到28日收盘−89.8附近（≤−90）或C≤−90则失效，均按最早可退报价平，最迟当日14:55退出。逻辑先坏时不等价格止损。

[IF](https://chinaexchangecirculars.com/zh/parameters/cffex/if/)、[IM](https://chinaexchangecirculars.com/zh/parameters/cffex/im/)参数转录开仓万分之0.23、平今万分之2.3，按参考价近似596元，四次各留一跳共200元，资金与费用余量104元，合计900元。下表为同一组退出净额，元。两态门槛＝净损÷净利与净损之和，不是实际胜率。

|起点E|好158.8|中94.8|坏−90|保本E|净利/损|门槛|
|---|---:|---:|---:|---:|---:|---:|
|94.8|5500|−900|−19380|103.8|0.28|77.9%|
|20|12980|6580|−11900|29|1.09|47.8%|
|0|14980|8580|−9900|9|1.51|39.8%|

基准为消化昨日分化，回到94.8比再扩半个日幅容易。40约取近20日常见变动128.30的三成作延续情景。若直升至134.8且14:55仍可按此退出，现价组净赚3100元，未入区的等待组和空仓均为零。盘中升40并未到止盈线，若随后回到94.8时间退出则亏900元。若到20且C同步，再回原处才有6580元。若到20时C已转负，撤销省下继续跌至−90的风险。成本升到1500元，20入场净利12380对净损12500，等利损上界由25.4降至19.4。若临近午间目标只剩94.8，20入场的比值仅0.55。以上均为路径对照，未假设昨收成交。

按结算各12%估算占用28.31万元，不计抵扣。现价反向各跳3%净亏约7.16万元，按昨结各逆向10%、次日仍同幅且极值结算，损约23.84万、47.43万元。单腿0.5%错位约5900元，锁板可能无法退出并追加保证金。若沪深300涨0.1%、1000持平而IM贴水缩10点、IF基差不变，仍净亏约1715元。**按同一压力选表达。** 以每条腿各逆向3%一次跳空、未能提前退出为分母。现价组合亏71614.8元，一手空IM含450元费用亏35665.2元，故用两手空IM约71330.4元比较。两种都按30日参考价，31日14:55退出，往返各900元。以下假设路径平稳未先失效、两腿基差不变，以现货点位乘涨幅映射期指。配对净额为300×3950.5201×大盘收益减200×5879.3884×小盘收益再减900元。纯空把小盘系数换成−400，去掉大盘腿。

|沪深300 / 中证1000|配对净元|空两手IM净元|空仓|
|---|---:|---:|---:|
|+0.4% / −0.1%|5017|1452|0|
|+0.1% / −0.4%|4989|8507|0|
|+1% / +0.5%|5072|−12659|0|
|+1% / +1%|−807|−24418|0|
|−1% / −1%|−993|22618|0|

前三种情景大盘都领先0.5个百分点，单空要小盘跌约0.25%以上才跑赢配对。若两个指数同跌，纯空占优。[离岸人民币](https://www.nbd.com.cn/articles/2026-12-31/4692159.html)走强，[30日三月期十年国债期货](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/treasury_futures/latest.json)收110.740、较[29日前收](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/treasury_futures/snapshots/2026-12-29.json)110.660升0.080净价点，[R007减DR007](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/funding/latest.json)从[29日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/funding/snapshots/2026-12-29.json)16.77收窄到13.32基点，但较[23日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/funding/snapshots/2026-12-23.json)7.21仍扩大6.11基点。资金分层的周度压力还在，尚不足以押注普跌。相对走势更适合配对，但当日成交集中、价差已拉开，现价与等待均不及空仓。两种表达都已放弃，缺少支持日内二次扩张的独立驱动，不赋五项总分。

**联立两条腿后，等待的理由更弱。** C只能在0以上、25以内，相对昨收已回落至少67.78。近八日偏差小，扩到[同月都有值的26个收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_history.json)，绝对偏差中位12.67，仅7次不超5。即使现货刚好在区间，正值也没有证明大盘重新走强。若C先跌到−90而可平E已经−110，20起算亏13900元。取[10月16日至12月30日现货收盘序列](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/index_derivatives/radar_history.json)，沪深300单日领先中证1000至少1.5个百分点后，有完整后五个交易日的11次中仅5次继续领先，五日复合收益之差中位为−1.49个百分点。这一门槛来自本期幅度的近似筛选。含不满五日的事件在内，有次日数据的12次平均领先仅0.12个百分点，去掉最大值转为落后0.24个百分点。窗口重叠且样本小，无法推出可交易的反转规律，也不足以支持上午回落后再上行138.8点。取消这组盘中尝试。31日收盘广度只影响判断，最早可于1月4日09:30连续交易时重新核价。
