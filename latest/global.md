# 全球跨资产 Radar｜美股反弹之后，中证1000还差哪一步

北京时间信息截点为 **2026-12-12 22:57**。锁定[权益仓 f75d578](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/chat/radar_screen.json)和[商品仓 a491436](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/radar_screen.json)，规则版本 [v23 · a4dc189](https://github.com/farfromexact/AI-prompt-repository/blob/a4dc1890c7205aa8e575d28d4224b98a9213f93c/compiled/human_readable/radar_run.md)。中国日盘为12月11日，商品夜盘最晚至12日02:30、归属14日。美国周五收盘仅用于展望下一交易日。下列时刻除另注均为北京时间。

## 1. 结论

**继续空仓。** 12月14日收盘先看中证1000调样前后都在的900只股票。若上涨股成交额占比从34.48%回到一半以上、新样本也过半且现货收复6,188.10点，才在15日考虑做多2027年1月中证1000期货（IM2701）。条件缺一或跳过买入区间，取消本轮交易。未来一至五个交易日倾向分化震荡，确信度中等。

为什么值得等一天？按[中证指数11月27日名单](https://oss-ch.csindex.com.cn/notice/20261127153013-%E9%99%84%E4%BB%B6%EF%BC%9A%E9%83%A8%E5%88%86%E6%8C%87%E6%95%B0%E6%A0%B7%E6%9C%AC%E8%B0%83%E6%95%B4%E5%90%8D%E5%8D%95.pdf#page=3)与[12月11日逐股行情](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-11/part-4019cb2d7dd95e9414ac.parquet)重算，留存股中电子、计算机、通信仅24/176只上涨，其余377/724只上涨。压力集中，直接追空容易错过反弹。可即使剔除这三类，其余股票的上涨股成交额占比也只有45.55%。[现货前收](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)仍未收复。美国科技股收复部分跌幅，能否传到这批股票，比继续猜海外降息路径更能检验这笔交易。

## 2. 全球仪表盘

**美股反弹由科技权重较高的纳斯达克100领先。周五美国十年期国债收益率回落，大部分来自通胀补偿下降。** 下表为当地12月11日，日、周分别对比12月10日、4日。Wind [11日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/cross_asset/trade_date=2026-12-11/part-3a021ccb52f8515a5a5d.parquet)、[10日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/cross_asset/trade_date=2026-12-10/part-11e212759a6f80b3aab3.parquet)、[4日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/cross_asset/trade_date=2026-12-04/part-df355d7908d6d8c01bba.parquet)三期各25条收盘字段有值，VIX另核。美债、美股与美元数据于北京时间12日10:37取得，不能解释11日A股收盘。下列海外公开页于北京时间12日22:59至23:06复核，按各自发布日期使用。

| 海外利率与信用 | 水平 | 日变动 | 周变动 | 读法 |
|---|---:|---:|---:|---|
| 美债2年、5年 | 4.74%、4.73% | −4、−5 bp | −5、−12 bp | 前端仍高，五年回落较快 |
| 美债10年、30年 | 4.88%、5.26% | −5、−4 bp | −13、−11 bp | 长端周内受益，30年仍高于5% |
| 10年减2年、30年减2年 | 14、52 bp | −1、0 bp | −8、−6 bp | 曲线按周走平，[圣路易斯联储12月11日](https://fred.stlouisfed.org/series/T10Y2Y)核对前者 |
| 10年实际、通胀补偿 | 2.79%、2.09% | −1、−4 bp | −11、−2 bp | 日度与周度主因互换 |
| [美国投资级](https://fred.stlouisfed.org/series/BAMLC0A0CM)、[高收益债](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)期权调整利差 | 97、376 bp | +2、+11 bp | 较4日+3、+21 bp | ICE经FRED于11日更新至10日，信用分化仍在，缺周五确认 |

美债按[财政部约纽约15:30指示性报价曲线](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202612)。该页未能回读11日的完整数值，2年、10年取上列Wind原件。11日5年、30年取[Treasury Rate Watch](https://www.treasuryratewatch.com/daily/)与[Spot the Money](https://spotthemoney.com/rates/tips/)当天对同一财政部曲线的转录，限背景。历史基期核对美联储11日更新的[5年](https://fred.stlouisfed.org/series/DGS5)、[10年](https://fred.stlouisfed.org/series/DGS10)、[30年](https://fred.stlouisfed.org/series/DGS30)及[实际利率](https://fred.stlouisfed.org/series/DFII10)。最后一项仅至10日，11日实际利率由4.88%减去[圣路易斯联储当日10年通胀补偿](https://fred.stlouisfed.org/series/T10YIE)反算，与转录值一致。通胀补偿也含流动性与风险溢价。美债10年收益率过去五个交易日日变动为0、0、−9、+1、−5 bp，样本标准差4.28 bp，衡量已实现波动，不能替代债券期权隐含波动。

| 风险资产及汇率 | 水平 | 日变动 | 周变动 | 读法 |
|---|---:|---:|---:|---|
| [标普500](https://fred.stlouisfed.org/series/SP500)、[纳斯达克100](https://fred.stlouisfed.org/series/NASDAQ100/) | 7,066.17、26,312.85点 | +0.28%、+1.28% | −3.16%、−2.17% | 编制方经FRED更新至11日，科技回升领先 |
| 罗素2000 | 2,646.16点 | −0.26% | −4.57% | 按[美联社11日收盘报道](https://apnews.com/article/wall-street-stocks-dow-nasdaq-33be69a04075b597a0b49321d8698ea1)点差复算，未跟上大盘 |
| [日经225](https://indexes.nikkei.co.jp/en/nkave/archives/summary?dt=12112026&idx=nk225)、[韩国综合指数](https://en.yna.co.kr/view/AEN20261211005800320) | 57,564.61、5,064.32点 | −3.76%、−5.36% | −3.97%、−3.38% | 日经及韩联社11日核对，亚洲收盘早于美国反弹 |
| [Cboe VIX](https://www.cboe.com/tradable-products/vix) | 23.25点 | −2.98点 | +1.58点 | [美东16时记录](https://chartexchange.com/symbol/index-vix/historical/)与Cboe当日展示一致。Wind重复的26.23是[10日前收](https://fred.stlouisfed.org/series/VIXCLS)，剔除其零变化 |
| 美元指数、美元兑离岸人民币 | 105.4948、6.6859 | −0.17%、+0.04% | +0.52%、+0.30% | Wind各自日终，离岸人民币仍小幅走弱 |
| 欧元兑美元、美元兑日元 | 1.08095、161.24 | −0.52%、+0.11% | +0.06%、+0.19% | 日本银行东京17时买卖中点，[11日](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261211.pdf)、[10日](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261210.pdf)、[4日](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261204.pdf) |
| Wind纽约原油、纽约黄金连续合约 | 76.95美元/桶、3,753.4美元/盎司 | −5.43%、+1.30% | −7.37%、−1.75% | 连续收盘只作背景，单月结算另见第3、6章 |

汇市跨时段发生反转。[新华社12日05:46报道](https://www.news.cn/fortune/20261212/2161d910c1ea4d68af2ea04dc1da3539/c.html)纽约尾市欧元兑美元1.0783、美元兑日元161.40，较前一纽约尾市分别上升和下降。其美元指数105.506与Wind截数稍有差异，变动不混算。以[美联储12月9日](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)加息25 bp后4.00%至4.25%的中点，减去[欧洲央行10月29日](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261029~9a493adf17.en.html)存款利率2.50%、[日本银行10月30日](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261030a.pdf)隔夜目标约1.25%，分别高162.5、287.5 bp。利差有利于美元持有，但实际套息还取决于远期点与融资成本。若日元升值促使投资者平掉日元融资头寸，亚洲风险资产可能承压。离岸人民币若继续走弱，也会抵消部分美元商品降价带来的进口成本改善。

### 中国的分歧在股票内部，短端资金没有同步收紧

[12月11日现货](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)及[成分广度](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/market_breadth/trade_date=2026-12-11/part-28aa17c408dab3471f7b.parquet)取收盘对前收，周变化对12月4日。[中金所12月合约](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_derivatives/part-001.json)取收盘，基差为期货减现货。[期权](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_radar/part-001.json)为同月选样收盘模型平值隐含波动率，括号为较[10日](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_history/part-045.json)变动的百分点。绝对价格单位为指数点。

|指数及收盘|日 / 周|上涨家数 / 有效|期指收盘|基差点 / 比例|12月期权 IV|
|---|---:|---:|---:|---:|---:|
|上证50 2,799.54|−0.83% / −0.82%|14/50|IH2612 2,793.0|−6.54 / −0.234%|HO 11.63%（−1.21）|
|沪深300 3,989.75|−0.68% / −0.40%|104/300|IF2612 3,981.4|−8.35 / −0.209%|IO 16.27%（−0.64）|
|中证500 6,486.88|−1.14% / +1.12%|226/499|IC2612 6,487.8|+0.92 / +0.014%|无同标的股指期权|
|中证1000 6,135.91|−0.84% / +1.09%|422/1,000|IM2612 6,142.6|+6.69 / +0.109%|MO 33.20%（−2.09）|

[国债期货12月11日主力](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/treasury_futures/part-001.json)均为2027年3月交割。每百元面值收盘净价及对昨结分别为两年 TS 102.848（+0.030）、五年 TF 107.185（+0.080）、十年 T 110.580（+0.085）、三十年 TL 119.490（+0.250）。长端涨点最多，但不同久期不能据此判定收益率曲线走平。中债十年国债到期收益率[报1.5173%](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/cross_asset/trade_date=2026-12-11/part-3a021ccb52f8515a5a5d.parquet)，日降0.72、周降4.07个基点。缺最便宜可交割券与转换因子，不做期现套利或久期配比。

[资金市场12月11日](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/funding/part-001.json)年化百分比，括号内为日 / 周基点变化。银行间存款类机构质押回购 DR001 为1.2423%（−0.10 / +1.89），DR007 为1.2778%（−0.06 / +0.04）。更广口径的 R001、R007 为1.2512%（−1.29 / +0.31）、1.3152%（−0.21 / +1.37）。七天价差3.74个基点。上交所 GC001 收1.075%（−23 / −3）、GC007 收1.28%（−2.50 / −1）。交易所隔夜收盘大降没有在银行间七天加权利率上复制，难据此推导全面宽松、央行净投放或杠杆入市。

## 3. 当前定价与关键分歧

**利率已经回落，信用市场是否也在修复仍有待验证。** [美国劳工统计局12月10日发布的11月CPI](https://www.bls.gov/news.release/archives/cpi_12102026.htm)总项、能源、核心季调环比分别为−0.1%、−4.6%、+0.2%，住房项仍涨0.4%。周五美国十年名义收益率下行5 bp，其中4 bp来自通胀补偿，和油价下降相容。实际利率只降1 bp，难以解释全部科技股反弹。若改看一周，实际利率已下行11 bp，标普反而跌3.16%。两年利率仍高于政策中点61.5 bp，其中含期限和风险补偿，不能换算成确定加息次数。

[标普500](https://fred.stlouisfed.org/series/SP500)从周三7,258.07跌至周四7,046.57，周五仅收回19.60÷211.50＝9.27%的跌幅。另一种解释是科技股领先消化资金压力，信用跟随较慢。[纳斯达克经FRED发布的等权纳斯达克100](https://fred.stlouisfed.org/data/NASDAQNDXE)11日从9,306.84升到9,372.30，日涨0.70%、周跌2.33%。市值加权版日领先0.58个百分点，说明权重股放大了涨幅，但等权版也在修复。可用下一次**同日**高收益利差与小盘表现区分。若利差回到周三365 bp以内且罗素2000开始跑赢标普，才提高普遍修复的权重。若利差高于376 bp、只有科技股反弹，继续回避单凭长债上涨买入高估值资产。两个界点分别取冲击前和冲击后的观测。即使完全剔除有分歧的VIX，结论仍成立。没有从指数波动反推杠杆仓位。

**供给压力要看实际承接。** [美联储三因子模型12月9日更新](https://fred.stlouisfed.org/series/THREEFYTP10)仅至4日，十年零息债期限溢价约90.5 bp，无法解释本周边际变化。[财政部11月4日融资计划](https://home.treasury.gov/news/press-releases/sb0678)给出的12月三、十、三十年预计发行额分别为580、390、220亿美元，按[财政部暂定日历](https://home.treasury.gov/system/files/221/Tentative-Auction-Schedule.pdf)于美东15日结算。[12月10日拍卖结果转录](https://squawkdeck.com/sources/us-treasury-auctions/reports/2026-12-10-30-year)显示30年续发高收益率5.300%、投标倍数2.57。缺同刻发行前交易收益率，不判定拍卖强弱。若结算后短端平静而长端独自上行，再提高久期供给压力的解释权重。

**原油下跌暂时减轻通胀压力，但近端供给风险仍在。** [CME 12月11日第239号能源初报第1页](https://www.cmegroup.com/daily_bulletin/current/Section61_Energy_Futures_Products.pdf)中，2027年1月、2月美油 WTI 结算分别为77.20和76.55美元/桶，较前结跌4.71和4.72美元，近月升水由0.64变为0.65美元。上海原油 SC2701减SC2702则从[11日收盘569.2减558.2](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-005.json)的11元/桶，增至[12日02:30最后完成的五分钟线559.8减547.6](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-020.json)的12.2元，归属14日。两市场油种、币种和时点有别，只对照各自曲线。

美国产品端也有松动。[同日1月汽油和超低硫柴油](https://www.cmegroup.com/daily_bulletin/current/Section61_Energy_Futures_Products.pdf#page=2)结算2.3563、3.2193美元/加仑，分别跌0.1222、0.1308。按[CME的三桶原油、两桶汽油、一桶柴油组合](https://www.cmegroup.com/articles/2024/trading-crack-spreads.html)，每桶毛差为42 ×（2 × 汽油价＋柴油价）÷ 3 − WTI，由34.39收至33.85美元。加工与运费尚未扣除，不能据此推断实际利润。

[国际能源署12月11日月报](https://www.iea.org/reports/oil-market-report-december-2026)估计，11月全球可见库存减少3,800万桶，其中海上减少9,500万、陆上增加5,700万，陆上仍低于战前4.19亿桶。炼厂加工量日均环比增140万桶，欧洲和新加坡汽油裂解价差转负，终端难以消化全部增量。与此同时，海湾装运和俄方设施受扰，全球供应日均环比少230万桶。若陆上继续补库、成品油利润仍弱，能源向通胀补偿的压力才更有可能持续缓和。若航运再受阻、近月升水与柴油裂解价差同步扩大，就撤回这项判断。仅凭原油跌幅做多长债会同时承受实际利率上行风险。

## 4. 统一机会榜

以当前参考价给研究优先级。五项上限依次为25、25、20、15、15，分数不代表胜率。只比较两种能算持有期损益、又分别检验股票扩散与美元实际利率的方案。

|顺序与主题|准确工具、方向与参考价格|计划期限|逻辑|赔率|催化|价格|拥挤|总分|当前决定|
|---|---|---|---:|---:|---:|---:|---:|---:|---|
|1 调样后的修复|买1手 [IM2701](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)，12月11日收6,084.4点|最多3个交易日|18|14|15|9|9|65|等留存样本转强，见第5章|
|2 黄金回升|买1手、卖1手[COMEX 2027年4月黄金看涨期权](https://www.cmegroup.com/daily_bulletin/current/Section64_Metals_Option_Products.pdf#page=31)，执行价依次3,800、4,000，12月11日结算净支出77.1美元/盎司|12月23日复估退出|16|11|12|9|7|55|不买，见第6章|

第一项有可直接核对的成分扩散、贴水与事件时点，收盘位置优于追涨价，但没有成交参与的确认。现价离假设止损仅54.4点，在近期波动中很容易被扫出，低成本数字高估了交易价值。第二项由利率这一宏观层支持，资金与价格证据相互牵制，最多按一层计，低于59分上限。其持有期上涨5%的净利润小于同幅下跌损失的绝对值，事件方向和资金持续性均不明确。美元重新走强、实际利率反弹可能令两笔同时受损，不能互作对冲。两家A股异常公司的现金流均不足以支持独立入榜。

## 5. 最多三张完整研究／交易卡

### 榜1　等现货确认后，再买有折价的 IM2701

[1月期货收盘比现货低51.51点](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_basis_spread/trade_date=2026-12-11/part-91dfdd7f0bcf094cf80a.parquet)，折价0.84%，但比[上日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_basis_spread/trade_date=2026-12-10/part-97ad2baf46ce08c5e198.parquet)少贴26.98点。市场已经给过一次基差改善的收益。下一笔需要股票本身上涨，不能指望三天拿完一个月的贴水。多头的最强反证是指数基金换样、临近交割和平仓让期指相对坚挺，股票承接实际很弱。若入场后现货涨100点、基差却扩大贴水80点，期货只涨20点，扣3点后每手仅赚3,400元。

|环节|本期条件与边界|
|---|---|
|验证|12月14日收盘，按第8章同一口径，留存900只与换样后中证1000各自的上涨股成交占比均超过50%，中证1000收盘至少6,188.10点。50%是成交过半的判别线，点位为12月10日收盘取两位小数。资料不足或结果相反，本周不沿用信号。|
|试算入口|仅在15日10:00中国数据公布后至当日收盘前，现货仍守住6,188.10，1月合约回到6,110—6,130，贴水不超过80点（因此现货也不能高于6,210），才考虑1手多单。先核合约参数和正常流动性。高开越过区间不追，跌破区间不接。|
|定价依据|[12月10日收6,109.6](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-10/part-b88d9cadf0fa8f61fbf4.parquet)，[11日高6,114.8、低5,934，结6,083.2，成交30,675手、持仓45,219手](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)。入口取前收及前高附近，贴水上限近似前日78.50点。6,030接近11日振幅中点6,024.4，回落至此视为突破失败。目标6,300略低于[4日高位6,318](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-04/part-a7523ba1302d3d4af738.parquet)，中途要越过10日高点6,225.4。均为情景锚。|
|退出|期货到6,030先止损，到6,300先止盈。若持有日收盘现货失守6,135.91或留存组上涨股成交占比退回34.48%及以下，下一可交易时点退出。最迟17日收盘前清仓，避开18日近月到期。1月合约2027年1月15日到期，本次不展期。|

按[中国投资者网2023年合约资料第5页](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/yjs/kj/jyxl_3495/202302/P020230301605501986986.pdf#page=5)每点200元、最小变动0.2点。[CEC 12月11日汇编的11月27日参数](https://chinaexchangecirculars.com/parameters/cffex/im/)列IM2701投机保证金12%、限幅10%、开仓费0.0023%、平今0.023%。按6,130开仓、6,030当日平仓，按此费率仅交易所费用已约306元。该转录仅供预算，交易前需核当日正式标准。手续费、双边滑点与短期占款合计假设2—5点，基准3点即600元，其中按保证金15%、年息3%、3天估计占款约45元，其余留给手续费与冲击。平今或跳价令总成本超过5点时需重估。下表从不利入场端6,130算，兼列若按周五收盘抢先做多的反事实。均为一手人民币，已经退出就不再计后续路径。

|到达目标或时间退出时的情景|按6,130入场净额|按6,084.4抢入净额|
|---|---:|---:|
|扩散延续，先到6,300|+33,400|+42,520|
|换样结束后无后续买盘，退出价等于各自买价|−600|−600|
|先到6,030并成交|−20,600|−11,480|
|低开穿过止损，只能在5,900卖出|−46,600|−37,480|

未见扩散前更倾向第二种路径。[8日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-08/part-454bc7f8dddc91d65c65.parquet)留存组上涨成交占比89.58%，[9日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-09/part-1c40504f6cb0a5351487.parquet)又降到36.80%，10日至11日重演。两次过半都未延续，样本太小，过半只能作为重新研究的起点。按6,130、总成本5点，目标净赚33,000元，对计划损失21,000元约1.57倍。若只能到6,225.4，基准净赚18,480元，低于计划止损。按[MO2701收盘模型](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_radar/part-001.json)平值波动率33.2%作尺度，15日上午至17日收盘约2.2个自然日，对应约158点（6,130 × 33.2% × √(2.2/365)）。目标距离170点，比止损100点更远，跳空和盘中先触及止损均会削弱赔率。若达到上述确认，按6,130重新评为21、15、15、10、10，合计71分，改善来自股票参与，涨高后的赔率仍有限。

名义本金122.6万元，按15%假设占用18.39万元，实际比例按交易日另核。把6,130近似为压力起算结算价，按常规每日10%限制、极端时无法成交且次日仍按同幅计算，一个、两个跌停累计浮亏约12.26万和23.29万元。若首日保证金率又升至20%，按跌后名义要22.07万元，连同当日亏损较初始占用多需约15.94万元。实际限幅取前结算，遇特别安排重算。计划止损不能保证最大损失。

近月IM2612已有升水且接近交割。做多IM同时做空沪深300期货会引入大盘反弹和风险配比误差，等名义也不等波动风险。直接买入看涨期权还要支付时间价值。若只是换样后的短暂反抽，空仓的增量交易损益为零，优于承担上述风险。

## 6. 黄金专题

**黄金更像在修复美元走强时的跌幅，避险买盘还没有连续压过持有成本。** [12月11日 Wind 连续收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/cross_asset/trade_date=2026-12-11/part-3a021ccb52f8515a5a5d.parquet)的纽约金 GC.CMX 为3,753.4美元/盎司，日涨1.30%，较[12月4日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/cross_asset/trade_date=2026-12-04/part-df355d7908d6d8c01bba.parquet)仍跌1.75%。同期美元指数日跌0.17%、周涨0.52%。美国十年实际利率由[12月4日的2.90%](https://fred.stlouisfed.org/series/DFII10)降到约2.79%（11日名义4.88%减[圣路易斯联储11日通胀补偿2.09%](https://fred.stlouisfed.org/series/T10YIE)），实际利率周降11个基点，黄金同期仍跌。美元走势与金价的反向关系更一致，但周五纳斯达克100也反弹，流动性压力缓和是同样合理的解释。

**同一天，结算口径甚至改变涨跌符号。** [CME 12月11日第239号初报，金属第2、4页](https://www.cmegroup.com/daily_bulletin/current/Section62_Metals_Futures_Products.pdf#page=2)列2027年2月黄金期货 GC 结算3,743.70，较前结低2.10美元，不能用连续收盘涨幅给同月期权估值。[沪金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/futures/part-001.json)11日收789.66、结804.22元/克，[12日02:30夜盘末根五分钟线](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/night/part-003.json)为802.24，较前收涨1.59%，较前结仍低0.25%，归属14日。[八个可比月份](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/commodity_context.json)合计增仓3,327手，2月减1,509手、4月增5,225手，单看主力会高估退出。人民币计价另受汇率影响。

最强反证是管理资金的净多头已回升。[CFTC 12月11日发布、截至8日的期货期权合并表](https://www.cftc.gov/dea/options/other_lof.htm)中，黄金088691管理资金多126,159、空24,188，净多101,971等价手，周增9,409，其中4,534来自空头减少。这份[每周披露](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm)没有覆盖周四下跌。[世界黄金协会12月3日](https://www.gold.org/goldhub/gold-focus/2026/12/central-bank-gold-buying-marches-october)统计10月央行净购约40吨，[12月8日](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)统计11月全球实物支持黄金ETF净流出16亿美元、减持21吨。两个月、两类持有人不可轧差，也不能把月度流出延长到本周。接下来一至两周，若实际利率继续下降、美元停止上行，且同月金价恢复、ETF周度持有量回升，才上调做多优先级。若美元走强期间黄金仍持续上涨，则重新评估避险需求。

**买保护要付多少。** 用[CME 12月11日第239号初报期权第1、31页](https://www.cmegroup.com/daily_bulletin/current/Section64_Metals_Option_Products.pdf#page=31)比较2027年4月黄金看涨价差。买一张OG 3800、卖一张OG 4000，结算190.8减113.7，净77.1美元/盎司。对应4月GC结算3,774.5，[美式期权](https://www.cmegroup.com/rulebook/COMEX/1a/115.pdf)3月24日到期，[每组100盎司](https://www.cmegroup.com/rulebook/COMEX/1a/113.pdf)，净支出7,710美元。如两腿完整持有、到期即平行权头寸，未计费用时，不高于3,800亏7,710美元，中间每上涨1美元增加100美元，到3,877.1保本，4,000及以上赚12,290美元。提前指派会带来期货头寸与保证金需求。CME链接滚动更新，以上取自当日初报。

以下只衡量假设按结算建仓、12月23日平掉两腿的风险，单位为美元/组，尚未触发交易。用512步美式期货期权二叉树，年利率假设4.3%，两腿从结算反推年化波动率25.58%、25.34%，剩余103天降至91天。两腿波动率同步移动，另计净权利金融资，往返费用与滑点假设合计2美元/盎司，费用改为1或3美元时损益相应增加或减少100美元。未假设可按结算成交，也未计美元兑人民币变化。

| 4月金价情景 | 波动率降5个百分点 | 不变 | 升5个百分点 |
|---|---:|---:|---:|
| 涨5% | +3,032 | +2,687 | +2,412 |
| 持平 | −678 | −302 | −85 |
| 跌5% | −3,948 | −3,104 | −2,492 |

缺少明确的新买盘时，不值得为这段上行付费。即使涨跌幅对称，波动率不变时下跌损失也更大。[4月微型黄金期货 MGC](https://www.cmegroup.com/rulebook/COMEX/1a/120.pdf)同日结算也为3,774.5，每手10盎司，涨跌5%毛损益约±1,887美元，敞口更小但跳空损失没有封顶。黄金和长债看涨期权合用会重复承担实际利率上行风险，反手空金又暴露在官方买盘和突发避险中。空仓保留了等待金价与资金重新同向的选择。

## 7. AI专题

**上游收到了钱，下游能否靠经营现金覆盖扩张，答案已出现分化。** 三家公司各取最近已披露单季，单位为百万美元，箭头从上年同期指向本期。经营利润采用美国通用会计准则。现金余量按经营现金流减现金购建支出统一计算，未扣并购、股权投资和融资租赁本金。英伟达购建数含无形资产，不能把余量直接当作可分配利润或 AI 业务单独回报。

| 公司及截至日 | 收入 | 经营利润 | 经营现金流 | 现金购建 | 现金余量 |
|---|---:|---:|---:|---:|---:|
| [英伟达 NVDA，10月25日，11月17日发布](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/) | 57,006→115,844 | 36,010→77,520 | 23,750→48,253 | 1,637→4,422 | 22,113→43,831 |
| [博通 AVGO，11月1日，12月9日发布](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-fourth-quarter-and-fiscal-year-2026) | 18,015→35,442 | 7,508→19,436 | 7,703→14,289 | 237→945 | 7,466→13,344 |
| [微软 MSFT，9月30日，10月28日发布](https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast) | 77,673→92,279 | 37,961→45,915 | 45,057→58,000 | 19,394→39,367 | 25,663→18,633 |

英伟达经营利润率从63.2%升至66.9%。净利润同比增加33,377，应收与库存多占用12,469和3,325，应付改善4,647，其余调整净贡献2,273，合计经营现金流增加24,503。现金购建多用2,785，余量增加21,718。其[12月9日10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)披露财务报告内控重大缺陷，管理层认为未造成已发报表错报。治理风险可能压低估值，现有披露尚未推翻当期盈利数据。公司下一季收入指引中点130,000、上下浮动3%，未计入中国数据中心计算收入，毛利率区间71%至72%、经营费用约11,000，以毛利率中点估算，经营利润约81,950，环比只多4,430。销量扩张需要抵消毛利率回落。

设备、芯片与网络订单可能指向同一笔扩产计划。[阿斯麦 ASML 10月14日](https://investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026)公布三季度销售117亿欧元，四季度指引142亿至152亿欧元。博通当季 AI 半导体收入223亿美元，下一季指引260亿美元。英伟达计算与网络分部受整机放量带动，无法把整机中的网络需求再作为独立终端订单。博通经营现金流增量6,586扣除新增购建708，余量增加5,878。三家公司给出的是供应链兑现和管理层预期，股价是否已透支还需同期盈利预期与估值。

微软 Azure 收入增长48%，商业版 Microsoft 365 云收入按披露口径增长17%。两者业务基数不同，软件付费扩张能否跟上算力交付仍需验证。微软经营利润率从48.9%升至49.8%，经营现金流增加12,943，却少于购建增加的19,973，余量减少7,030。净利润同比增量8,882中，OpenAI 投资从亏损到盈利贡献3,293，直接用净利润增幅衡量云回报会偏高。

融资成本在专业云商身上更直接。[CoreWeave（CRWV）11月12日10-Q](https://www.sec.gov/Archives/edgar/data/1769628/000176962826000465/crwv-20260930.htm)显示，三季度收入3,661、经营利润207，净利息费用846，计其他收入13后税前亏626。当季营业成本同比增加814，租金、电力公用事业、配电安装相关折旧摊销分别解释约488、146、119，剩约61。另看前九个月，经营现金5,638减含资本化内部软件的购建23,558，缺口17,920，上年同期缺口4,750。客户预付形成的递延收入变动当期对经营现金贡献3,492，未必按同一速度持续。

最强竞争解释是机房通电、验收、计费落后于付款。接下来两个财报季，若云商现金余量改善、专业云商经营利润追近净利息，同时上游应收占用放缓，便可把分化更多归因于建设时差。若继续靠预收和举债扩张，折现率上行更容易冲击资本密集端。当前没有足够的同日估值与预期差依据为这组多空定价，暂不交易，也不用两只持仓可能重叠的半导体 ETF 代替供应商与客户。

## 8. 中国股指与公司专题

**固定成分、合并观察各月持仓后，仍能看到活跃科技股偏弱，尚看不到全市场一起撤退。** 先看同一合约，再核对成分和资金。下表百分数均为收盘对收盘，次序是1、3、5、20个交易日。持仓按每个交易日四个挂牌月合计，跨月序列包含合约更换。量仓单位为手。

|指数与期货|现货收益 %|同一2612合约收益 %|四个挂牌月合计成交 / 持仓|四个挂牌月合计持仓变化，1 / 3 / 5 / 20日|
|---|---|---|---|---|
|上证50 IH|−0.83 / −0.74 / −0.82 / +0.88|−0.77 / −0.46 / −0.23 / +2.18|57,311 / 107,994|−4,223 / +3,568 / −3,829 / +3,823|
|沪深300 IF|−0.68 / −0.60 / −0.40 / −0.66|−0.63 / −0.34 / +0.32 / +0.63|125,043 / 299,462|−9,523 / +1,525 / −18,142 / −19,960|
|中证500 IC|−1.14 / −0.56 / +1.12 / +0.33|−0.81 / −0.23 / +2.04 / +1.77|187,100 / 296,321|−21,589 / −7,041 / −22,212 / −6,346|
|中证1000 IM|−0.84 / −0.63 / +1.09 / −3.48|−0.46 / −0.48 / +1.93 / −2.14|396,095 / 531,633|−27,378 / −15,776 / −45,613 / −7,885|

依据为[指数分区](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)和期指历史[11月13日](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_history/part-021.json)、[12月4日](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_history/part-040.json)、[8日](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_history/part-042.json)、[10日](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_history/part-045.json)、[11日](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_history/part-046.json)。比对[权益仓16张期货](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)与[商品仓合约](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_derivatives/part-001.json)的收、结、量、仓一致，按数值单位换算的[基差率](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_basis_spread/trade_date=2026-12-11/part-91dfdd7f0bcf094cf80a.parquet)一致。两者同取Wind，只计一次。商品仓[期指修订时间](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_derivatives/part-006.json)为12日11:04，本文不用对昨结涨跌代替对昨收收益。

|合约|12月成交 / 持仓|12月日增仓 / 三个远月净增仓|1月减12月收盘点差，本日 / 前日 / 上周|12月基差五日改善，点|
|---|---:|---:|---:|---:|
|IH|36,480 / 49,883|−4,967 / +744|−26.0 / −26.2 / −23.4|+16.76|
|IF|71,132 / 114,681|−11,429 / +1,906|−30.6 / −28.4 / −27.4|+28.64|
|IC|102,292 / 119,002|−17,793 / −3,796|−67.8 / −70.6 / −66.0|+57.96|
|IM|223,143 / 210,159|−26,947 / −431|−58.2 / −61.4 / −58.2|+50.49|

1月合约11月23日才挂牌，20日前的次月点差不可续接。IM本周基差从−43.80转到+6.69，解释了12月期货较现货多涨的大部分幅度，1月减12月却回到上周原点。周五1、3、6月分别增1,327、减2,726、增968手。近月移仓可以发生，三个远月净额仍然下降。[当月多、空前20席位](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/cffex_member_positions/trade_date=2026-12-11/part-477282881eeae894a320.parquet)各自上报变动合计−18,551、−23,730手，与部分空头回补相容，不识别主动交易方。当日DR007平稳。离岸人民币收盘晚于A股，只能用于下一交易日的风险判断，若人民币贬值加速且回购利率上行，就要重新考虑资金压力。

### 900只留存股给出的检验

[12月11日收盘后生效的调样](https://www.chnfund.com/article/ARf1deb632-d01f-5119-1d9f-3a257578160c)据中国基金报当日报道。[原名单](https://oss-ch.csindex.com.cn/notice/20261127153013-%E9%99%84%E4%BB%B6%EF%BC%9A%E9%83%A8%E5%88%86%E6%8C%87%E6%95%B0%E6%A0%B7%E6%9C%AC%E8%B0%83%E6%95%B4%E5%90%8D%E5%8D%95.pdf#page=3)的100只调出股都在11日旧样本内，100只调入股都不在。按[10日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet)和[11日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/stock_daily/trade_date=2026-12-11/part-4019cb2d7dd95e9414ac.parquet)正成交、有效收益逐股配对，留存900只中收涨股票全天成交额占比由74.36%降到34.48%，11日401只涨。去掉当天成交最大的10只仍仅35.09%。调出组21只涨、上涨成交占14.72%，调入组47只涨、占42.55%。以新名单静态重算11日也只有448只涨、上涨成交占35.79%，没有把新篮子的结果倒填为官方指数。

留存组电子、计算机、通信合计占成交35.68%，其上涨成交占本组14.53%。其他724只等权中位涨幅约0.14%，上涨成交占45.55%。这解释了为什么全A上涨2,925/5,579且[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/sector_rotation/trade_date=2026-12-11/part-ee857c33d304c63cd304.parquet)20/31个上涨，指数仍可能偏弱。上述拆分描述成交分布，不是官方指数点位贡献。固定成员也无法消除留存股权重再平衡的交易。

反证来自[35只宽基ETF](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)的估算净申购204.13亿元。以[上一交易日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/etf_flow/trade_date=2026-12-10/part-c1f342987e91011d44f7.parquet)为基期，份额差乘当日净值，未见折算标记。中证1000五只约+57.46亿元，广发560010一只就占绝对额96.39%，其余合计+2.07亿元。实物申赎可能动用已有证券，无法据此识别现金买方。[融资余额](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/margin_financing/trade_date=2026-12-11/part-f0bef18125b1f86ec0c2.parquet)仅可核沪市共同样本1,682只减少7.41亿元，深、北未齐。不能把不同覆盖范围的数字相抵得到全市场资金方向。

### 偏斜加深，究竟是哪条腿在动

[商品仓模型](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_radar/part-001.json)与[历史两端](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_history/part-045.json)均为 separate_prices_v3 收盘口径，每个标的每到期月14张，选样会变。到期日12月18日和2027年1月15日。HO、IO、MO的1月平值分别13.13%、17.44%、33.20%，相对12月分别高约1.49、1.17、0.00个百分点。12月三组各有至少一翼偏离目标Delta超过0.05，均不报标准25Δ风险逆转。MO2612从6,200切到6,100，认购侧最接近的0.1935仍越界。6,200是样本绝对Gamma最大档，无法据此推断做市商方向或指数会钉在该处。

[MO2701模型明细](https://github.com/farfromexact/China-Commodities-Engine/blob/a4914369983c7700cd5045065bd28ee6ffd5ea1e/data/chat/index_derivatives/part-005.json)中，6,500购、5,700沽收盘Delta为+0.2745、−0.2615，认购IV减认沽IV为32.18%−37.19%＝−5.01个百分点，两翼均值减平值为+1.49个百分点。结算两翼+0.2736、−0.2626也合格，偏斜−4.66个百分点。收盘口径较10日−3.94更负，但10日选的是6,700购、5,800沽。

[权益仓Wind序列](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/analysis/option_expiries/trade_date=2026-12-11/part-8427856c9649ee54bb8f.parquet)另按现货最近有效配对价取均值。MO2612的90张中88张有IV，含模型样本未取的6,300购，所以在同一6,100平值可见31.98%和有效偏斜−3.98个百分点。1月54张均有IV，平值32.65%。检查[10日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/options_surface/trade_date=2026-12-10/part-0dc885ac1513283b7765.parquet)与[11日](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/options_surface/trade_date=2026-12-11/part-1c182eae40b79bd4e0b0.parquet)固定1月6,600购、5,700沽，实际Delta从+0.2515、−0.2517到+0.2234、−0.2641，均在容差内。两腿IV分别从32.51%、36.37%降至31.89%、36.17%。**固定两腿的差由−3.86扩大为−4.28个百分点，主因是认购降得更快。** 数据在12日10:36—10:37补齐，不能用更陡的偏斜证明恐慌买沽。也不因20日已实现波动率49.62%高于前瞻IV就双买，未来必须有足够大的持续波动覆盖时间损耗。

### 哪些个股值得单独追问

**同业、同市值组的两端。** [数据仓全量筛选](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/chat/radar_stock_candidates.json)，本轮核对原始行值。5,583只去掉4只停牌，5,579只可比市值，5,218只兼有申万一级。要求当日成交至少1亿元、12月7—11日复合收益及相对前五日均额倍数齐备，余2,628只。单日同时跑赢或跑输同行、当日总市值五分位组等权中位数至少5个百分点，正99只、负67只。两侧成交额首位同属计算机和最大市值组，基准分别为−1.11%（335只）和−0.49%（1,116只）。以下均为人民币，财务同比均取2026年前三季度合并表，单季另标。

[电科网安 002268.SZ](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/chat/stock_rows/02.csv#L91)收24.58元，当日+5.04%，分别超出6.15和5.53个百分点，五日+45.36%，成交31.88亿元、前五日均额的1.10倍。[公司12月10日异动公告](https://static.cninfo.com.cn/finalpage/2026-12-10/1225717006.PDF)披露抗量子密码新业务尚无收入。[10月30日三季报](https://disc.static.szse.cn/disc/disk03/finalpage/2026-10-30/8c9e86c0-f14f-444a-ba96-579504ef93b1.PDF)显示收入6.46亿元，毛利率43.82%降至37.50%，毛利少0.90亿元。销售、管理及研发费用合计省1.40亿元，其他营业项净拖累0.10亿元，营业亏损收窄0.41亿元，所得税收益缩小约0.41亿元，归母仍亏2.13亿元，扣非亏2.32亿元。销售收现多0.25亿元，采购多付2.80亿元，其他经营净流出增加0.22亿元，经营现金流降至−5.41亿元，扣长期资产购建后−5.87亿元。存货、合同负债较年初各增4.96亿、2.47亿元，项目备货转验收是反证，不能把预收全算作抗量子订单。市值207.86亿元相当于九个月收入32.19倍，非年化估值。等新业务单列收入、存货转回款与毛利率回升，延期则不追。

[华胜天成 600410.SH](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/chat/stock_rows/05.csv#L422)收25.34元，日跌8.95%，分别落后7.84和8.46个百分点，五日−7.85%，成交132.25亿元、前五日均额的1.21倍。[公司12月3日公告](https://static.cninfo.com.cn/finalpage/2026-12-03/1225704243.PDF)披露前三季向华为供货不超过100万元，不能将采购当销售。[10月30日三季报](https://static.cninfo.com.cn/finalpage/2026-10-30/1225643798.PDF)收入38.33亿元，毛利多0.49亿元，毛利率降0.77个百分点至11.09%。公允价值变动收益、资产减值两项同比拖累6.42亿和5.39亿元，投资收益多1.55亿元，其余营业项改善0.55亿元，合计营业利润少9.22亿元。归母亏2.59亿，扣非亏2.19亿元。公司把前三季利润总额下降主要归因于上半年子公司ASL所持GDYN股票大额减值，不能直接外推为算力业务恶化。销售收现多6.06亿元，采购多付0.33亿元，其他经营净额改善0.23亿元，经营现金流增加5.95亿元至4.31亿元，扣购建支出余1.95亿元（分项四舍五入）。第三季单季扣非赚0.78亿元，含股权激励成本调整影响。市值277.85亿元为九个月收入7.25倍。回款改善削弱追空理由，若剔除激励影响仍增利且收现持续覆盖扩产，再评估买入。

公告均早于当日收盘，不能认定为当日冲击。两家公司都没有足够的量价明细把增长拆成单价和销量。行业ETF会抵消这组差异，期指也不能表达单家公司验收风险，两只都不入榜。

## 9. 未来24小时／7天风险与下一窗口地图

北京时间未来24小时覆盖周末，重点是运输与能源消息引发跳空。美国现货股票下一常规窗口为[纽约证券交易所12月14日22:30至15日05:00](https://www.nyse.com/markets/hours-calendars)。下列均为北京时间，事件结果尚未知，判断基准取前述市场价格，不预设一致预期。

| 时间 | 新信息 | 何时影响判断 |
|---|---|---|
| 14日09:30、15日09:30及10:00 | 国家统计局[生产资料价格预告](https://www.stats.gov.cn/fbyg/202302/t20230220_1913649.html)及[2026日程中的房价、工业、投资与零售](https://www.stats.gov.cn/sj/fbrc/bnxxfb/) | 价格回升若只集中于原料，终端销售未跟随，谨慎外推至企业利润 |
| 15日21:30、16日21:30 | [美国劳工统计局11月PPI](https://www.bls.gov/schedule/2026/12_sched.htm)、[人口普查局11月零售](https://www.census.gov/economic-indicators/calendar-listview-2026.html) | 非能源价格与消费若同步偏强并推升实际利率，撤销油跌利好久期的假设。需求疲软伴信用转差也不利股票 |
| 16日23:30 | [EIA美国周度石油报告](https://www.eia.gov/petroleum/supply/weekly/schedule.php) | 成品油同步累库且表观需求走弱，更像需求风险。原油累库同时炼厂降负须分辨检修 |
| 17日21:15、21:45 | [欧洲央行12月11日更新的政策决定及发布会](https://www.ecb.europa.eu/press/calendars/weekly/html/index.en.html) | 若欧元回升拉低美元指数，仍须单看离岸人民币有无跟随 |
| 17日晚至18日凌晨 | 美国财政部计划公告20年及5年通胀保值债续发规模，详见上文日历 | 对比预计130亿、240亿美元。真正拍卖在美国当地22、23日，不能提前交易拍卖结果 |
| 18日05:30、亚洲时段 | [美光11月19日公告的财报电话会](https://investors.micron.com/news/press-release/2026/Micron-Technology-to-Report-Fiscal-First-Quarter-Results-on-December-17-2026/)，[日本银行17日至18日议息](https://www.boj.or.jp/en/mopo/mpmsche_minu/m_ref/mref250731a.pdf) | 资本支出上升但现金回报跟不上，警惕存储链重估。日元快速升值若与亚洲股市走弱重合，收紧隔夜风险，决议未定具体时分 |

中国现货与股指期货下一个常规交易窗口为12月14日09:30—11:30、13:00—15:00，核对[上交所2026年休市安排，2025年12月22日发布](https://www.sse.com.cn/disclosure/dealinstruc/closed/c/c_20251222_10802510.shtml)与[IM合约日历，12月11日汇编](https://futuresclock.com/contracts/cffex-im/)。[12月18日当月股指期货](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)和[股指期权](https://github.com/farfromexact/China-Equity-Engine/blob/f75d578d313f60b9cbe690aadd82fd199fc42e05/data/analysis/option_expiries/trade_date=2026-12-11/part-8427856c9649ee54bb8f.parquet)到期。周一若仅因被动调仓结束而跳升，等收盘验证。周五交割前短端基差收敛的信号价值继续下降，榜1在前一日结束。

## 10. 最终行动四行

**A　继续空仓。** 海外反弹靠科技股，国内留存篮子的上涨成交还不到四成。

**B　榜1 IM2701。** 周一成交参与和指数同时修复才在周二按第5章考虑做多，验证失败或跳空失去价格优势就取消。

**C　榜2 黄金看涨价差。** 下周查实际利率、同月金价及ETF持有量能否相互印证，未改善就不付权利金。

**D　回避新仓。** 不因近月升水追多IM2612，也不因偏斜加深追买MO认沽，前者受交割影响，后者还受认购波动率下降影响。
