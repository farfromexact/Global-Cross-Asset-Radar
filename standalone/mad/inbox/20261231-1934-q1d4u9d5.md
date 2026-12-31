MAD｜北京时间 2026-12-31 19:34

# 年末最后一场收盘竞价，主攻 IonQ，反手买油，彩票押美股急跌

**下一次开盘，买 IONQ 上涨、USO 上涨、SPY 下跌。** 主攻抓指数基金必须完成的配置，叛徒推翻昨晚的原油空头判断，彩票押季度期权到期前的加速下跌。三张主单合计最多亏 **178,549 元**。

虚拟赌本 **1,000,000 元人民币**，已确认持仓 **0 笔**，历史成交回报缺失。沿用[本策略上一版](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/9d46254813a59eb0b7377da74045b9a243c9c1a3/standalone/mad/latest.md)的交易范围。本版取代此前尚未执行的美股计划，包括 FCX 和当日到期的 IONQ，不重复占用额度。以下全是模拟订单。

**第一枪的时间由交易权限决定。** [上期所][holiday]、[上期能源][ine]、[大商所][dce]、[郑商所][czce]今晚均无夜盘，[港交所][hk]也无收市后交易。美股股票盘前和部分指数期权已开市。[Cboe 交易时段与名单][gth]及[年末安排][usday]确认，SPY 期权今晚 **20:30** 开始延长交易，IONQ、USO 常规期权 **22:30** 开盘。账户延长交易权限未核实，沿用历史常规盘范围时，第一枪在 **22:30**。已有延长交易权限则把 SPY 提前至 **20:30**，两个窗口互斥。国内商品[1月4日08:55集合竞价、09:00连续交易][holiday]，中国股指期权[1月4日][cffday] [09:30开盘][cfftime]。

### 一、完整机会排行榜

按[本次 MAD 原文](https://github.com/farfromexact/AI-prompt-repository/blob/ece269564b9315c45c622583ed4630ab79b98718/MAD.md)逐笔评分，先排榜再选三发。所有时刻均为北京时间，美股合约到期日按交易所当地日期。C 为认购，P 为认沽。未特别注明的买权、买沽均为买入，配对期权均为双腿付权利金。

国内数据锁定[股票仓清单][em]、[商品仓清单][cm]对应的默认分支版本。表中“日收”为12月31日收盘，股指数据最晚16:08:47取得，商品数据16:21:13生成。商品“夜收”为12月30日晚至31日凌晨、归属31日交易日的最后有成交五分钟线。商品持仓变化按同代码比昨日，跨月合计取可比合约。美股“昨收”为美东12月30日收盘，期权历史盘口均为旧价。没有实时卖价的开仓成本一律按估值处理。

|排名|独立交易与方向|最佳表达（合约、结构、期限）|总分|凸性40|引爆25|被迫20|逻辑15|最诱人之处|入选角色或具体淘汰原因|
|---:|---|---|---:|---:|---:|---:|---:|---|---|
|1|IonQ 入指前最后一轮抢筹|IONQ 2027-01-08 C35，备1/15 C35，持至1/4美股开盘后|89|34|25|19|11|[标普12/28更正公告][sp]确认1/4开盘前纳入中盘400。今晚是此前最后一次收盘竞价。[正股19:26][ion]34.09美元，尚未越过昨高34.51。|**主攻**。买跨年期限，完整覆盖收盘竞价和生效日。|
|2|中东运输风险继续抬升油价|USO 1/15 C140，备C145，至1/6|84|34|24|15|11|[路透19:30][oil]WTI 81.12美元、涨6.2%，布油89.46、涨6.1%。[USO 19:10][uso]137.06，较昨收涨5.18%。|**叛徒**。反押昨晚第一名SC认沽。跨年期间供应风险压过了库存增量。|
|3|美股季度到期向下穿透|SPY 12/31 P720，备P718，当晚到期|83|38|25|12|8|[JPM基金文件][jpm]确认年末重置。12/20[第三方估计][gamma]的关键区域为SPX 7245–7250。[SPY 19:28][spy]727.57，距折算区域约0.83%。|**彩票**。到期日和对冲窗口确定，方向及当前净Gamma未知。按纯赌。|
|4|沪铜节后回吐关税跳涨|CU2702P96000，1/25到期，持至1/7|80|33|19|16|12|[沪铜][fu2]日收98950，曾触99700。[外盘19:02][cule]伦铜12144.35美元/吨、纽约铜6.0533美元/磅，较[15:20][cusmm]均回落。[P96000][ocu]15:00报1310/1350，IV25.23%。|输给第2名。国内1/4才开，跳空可能一次走完，低仓单仍可能引爆反向逼仓。|
|5|美国本土铜矿获取更高售价|FCX 1/15 C60，至1/7|79|31|24|13|11|[白宫公告][tariff]确定1/1 13:01起征15%。[FCX三季报][fcq]确认美国矿山主要按COMEX月均价销售。[19:05正股][fcx]55.79，涨11.51%。|输给第2名。盘前已跳近六美元，[昨收C60][fc60]0.01/0.12完全失去开仓参考价值。|
|6|IonQ 入指兑现后反跌|IONQ 1/15 P32，1/4起持一周|78|31|21|15|11|[正股][ion]从12/28收29.57涨至33.92，两个交易日涨14.71%。[三季报][ionsec]经营亏损4.33亿美元，认股权证公允价值收益8.96亿美元。|输给第1名。卖压窗口晚于今晚的被动配置，[昨收P32](https://www.optionistics.com/quotes/option-prices?optsym=IONQ++270115P00032000)1.20/1.70，价差过宽。|
|7|比特币跨年上破空头防线|IBIT 1/8 C30，至1/5|77|33|23|13|8|[19:18 IBIT](https://stockanalysis.com/etf/ibit/history/)28.89，较昨收27.30涨5.82%。[08:41到期样本](https://www.dcforecasts.com/analysis/bitcoin-options-new-year-2027-puts-out-of-money/)显示1/1有10081 BTC认沽、7622 BTC认购待到期。[到期时刻](https://support.deribit.com/hc/en-us/articles/25944688876957-Contract-Introduction-Policy)为16:00。|输给第3名。多数认沽已远离实值，[昨收C30](https://www.optionistics.com/quotes/option-prices?optsym=IBIT++270108C00030000)0.15/0.17已陈旧，ETF休市期间无法卖平。|
|8|反押FCX盘前过度反应|FCX 1/15 P55，至1/6|76|31|24|11|10|[19:02纽伦铜][cule]按每吨2204.62磅粗算纽约溢价9.89%。[FCX盘前][fcx]涨11.51%，海外矿山收入还受LME定价影响。|输给第3名。跨市场月份和交割差异未消除，持续提价足以令认沽损失全部权利金。|
|9|银行年末集中卖出结束，权重股反弹|HO2701-C-2800，至1/7，备510050一月C2.90|75|31|19|14|11|[全A分片][stocks]银行42只中41跌1平，[郑州银行日收](https://cn.investing.com/equities/bank-zhengzhou-historical-data)1.70持平。[银行ETF](https://finance.sina.com.cn/money/fund/aiassistant/etfsp/2026-12-31/doc-inkfzctn0995993.shtml)跌1.70%。[HO][eq]近月IV10.90%，C2800收29.2。|输给第2名。低波动率很诱人，缺少1/4强制回补的证据。|
|10|长端美债再跌，押通胀重估|TLT 1/15 P78，至1/14|75|32|22|11|10|[美联储12月纪要][fed]显示多名与会者认为还需收紧。[19:18 TLT](https://stockanalysis.com/etf/tlt/history/)78.40，[昨收P78](https://www.optionistics.com/quotes/option-prices?optsym=TLT+++270115P00078000)0.21/0.22，IV10.53%。|输给第3名。最强催化是[1/8非农和1/13 CPI][bls]，今天美债还在[次日03:00提前收市](https://www.sifma.org/news/press-releases/sifma-fixed-income-market-close-recommendations-in-the-u-s-the-u-k-and-japan-for-new-years-day-holiday-2026)。|
|11|甲醇进口收紧，继续逼空|MA703C3350，2/3到期，持至1/8|74|31|19|14|10|[23:00夜收3066，日收3218][ctx]，结算却跌1.26%。[前20席位][d3]空减58857手、多减6456手。[C3350][oma]15:00报72/77.5，IV32.21%。|输给第2名。全月份已减150478手，空头可能已大量退出。[进口和下游](https://finance.sina.com.cn/money/future/fmnews/2026-12-31/doc-inkfytck8957977.shtml)的影响相反。|
|12|Aveanna 入小盘600前抢筹|AVAH 1/15 C15，或现金股，至1/5美股开盘|74|27|20|18|9|[标普公告][sp]确认1/5开盘前加入。[12/30收盘](https://stockanalysis.com/stocks/avah/history/)13.39美元，成交452万股，较12/28仅涨0.68%。|输给第1名。还有1/4的完整交易日，期权可执行报价缺失。|
|13|反向AI交易，多算力供给、空扩张中的云厂|NVDA 2/19 C140＋MSFT 2/19 P450，按美元Delta配平，持3周|73|30|20|12|11|[英伟达11/17财报][nvq]数据中心收入同比增110%，下季收入指引1300亿美元。[微软10/28财报][msq]经营现金580亿、购建资产393.67亿美元。1/7 00:30有[英伟达投资者问答][nvc]。|输给第1名。反向比第28名更有短期弹性，但[英伟达认购](https://www.optionistics.com/quotes/option-prices?optsym=NVDA++270219C00140000)昨IV48.91%，[微软认沽](https://www.optionistics.com/quotes/option-prices?optsym=MSFT++270219P00450000)昨18.20/20.70，双腿昂贵。|
|14|中证1000与500继续逼空|MO2701-C-6000，备510500一月C6.50，至1/6|73|29|19|15|10|[Wind日收][eq]IM一月5995，三月5909.6，三月减14891手。MO C6000收134.8，IV28.14%，较昨降1.28个百分点。[中证500成分][b500]399涨94跌7平。|输给第3名。回补已经发生，突破IM6029才会进一步挤压剩余空头。|
|15|油价战争溢价消失，库存重新主导|USO 1/15 P130，至1/8|72|30|22|10|10|[EIA 12/30公布][eia]商业原油增496万桶。[美方会议报道][ir]尚无最终打击决定。[昨收P130](https://www.optionistics.com/quotes/option-prices?optsym=USO+++270115P00130000)3.50/3.65。|输给第2名。战争风险再定价已经对应真实油价上涨，反向下跌缺少明确解除时间。|
|16|美股年末空头回补，反押三连跌|SPY 12/31 C730，日内|72|31|24|10|7|[SPY昨收][spy]729.61，日低726.93，盘前仍在低点上方。[昨收C730](https://www.optionistics.com/quotes/option-prices?optsym=SPY+++261231C00730000)2.56/2.58。|输给第3名。向上反转依赖资金流方向，季末重置不保证买股，权利金更重。|
|17|工业硅二次击穿8100|SI2702-P-8100，1/8到期，持至1/5|71|31|19|12|9|[日低8105、收8185][fu11]。[仓单][d4]5055升至5383。[P8100][osi]14:59:59报26/27，IV12.89%，与20日实现波动12.95%接近。|输给第3名。首次下破失败，二月减6249手而三月增6788手，移仓削弱了杀跌判断。|
|18|PTA成本冲击后多头延续|TA703C6000，2/3到期，持至1/8|71|27|19|14|11|[23:00夜收5846、日收6248][ctx]，三月增106051手，全月份增72668手，成交量Z值2.57。[C6000][ota]15:00报320.5/402.5，IV27.86%。|输给第2名。日收已比昨收高6.58%，期权买卖差82元，成本传导还要承受下游抵制。|
|19|黄金避险与商品指数加权|GLD 1/15 C330，至1/13|70|28|20|12|10|[19:22 GLD](https://stockanalysis.com/etf/gld/history/)325.59。[GSCI公告][gsci]1/8开始年度换仓，黄金参考权重7.24%升至8.94%。[沪金][ctx]02:30收758.68，日收769.80。|输给第2名。[昨收C330](https://www.optionistics.com/quotes/option-prices?optsym=GLD+++270115C00330000)IV25.36%；黄金合约生产权重变动很小，参考权重升幅不能直接推算净买量。|
|20|菜粕新增空头压不下去，向上反杀|RM703C2125，2/3到期，持至1/8|70|29|17|14|10|[前20空增29145手、多增19464手][d4]，期货只比昨收低4元，收2127。[C2125][orm]15:00报41.5/46.5，IV15.68%。|输给第3名。向上越2142有机会逼空，但1月收2108、3月2127，近月现货压力仍在。|
|21|沪铜低仓单造成第二轮逼仓|CU2702C96000，1/25到期，持至1/8|69|26|19|14|10|[仓单][d1]5965降至5689。[现货均价][cusmm]101235，二月收98950。[认购][ocu]15:00报4200/4388，IV25.03%，略低于[20日实现波动][cs]26.66%。|输给第4名。1月减15521手，2月增10333手，全品种反减4753手。外盘已经回落。|
|22|Aptiv 离开标普500的卖盘|APTV 1/15 P35，持至1/5美股开盘|69|25|20|16|8|[标普更正表][sp]列1/5退出500、加入600。[昨收](https://stockanalysis.com/stocks/aptv/history/)36.66，较12/28低2.84%。|输给第1名。小盘基金有反向买盘，公告正文和表格存在日期表述差异，旧期权报价不可用。|
|23|液化气进口风险再跳一档|PG2702-C-6300，1/19到期，持至1/7|69|30|18|13|8|[昨夜5714、日收6128][ctx]，涨8.21%，增6042手，日高6129。[C6300][opg]14:59:58报123/159.4，IV38.62%，低于20日实现42.62%。|输给第2名。期货几乎收在最高，买卖差36.4元，国内假期增加支付溢价的可能。|
|24|郑棉继续空头回补|CF705C15000，4/13到期，持2至3周|68|28|16|13|11|[前20空减16258手、多减9388手][d1]，五月收14425，一月收15200。[C15000][ocf]15:00报125/130，IV11.31%，明显低于[实现波动][cs]15.80%。|输给第2名。是低IV候选，跨月贴水很深，[2027关税方案](https://gss.mof.gov.cn/gzdt/zhengcefabu/202612/P020261228401057044201.pdf#page=1)延续部分配额外棉花滑准税，没有新增进口冲击。|
|25|小盘普涨后再度补跌|MO2701-P-6000/P5800借方价差，至1/8|68|27|19|13|9|[小盘相对大盘][eq]单日赢1.29个百分点，5日、20日仍输2.37、3.05个百分点。[09:30 PMI][pmi]小型企业仅47.0。[两腿日收][mo]138.8/68。|输给第14名。认沽偏斜已贵，日收差额70.8点只是估值，且849只成分股上涨。|
|26|特斯拉交付不达预期|TSLA 1/8 P380，至1/5|68|32|20|9|7|[公司12/29汇总][tesla]四季度交付均值481871辆，中位484831辆。[19:16正股](https://stockanalysis.com/stocks/tsla/history/)386.56，[昨收P380](https://www.optionistics.com/quotes/option-prices?optsym=TSLA++270108P00380000)6.40/6.75。|输给第3名。发布具体时刻未核实，预期已低于三季度486532辆，缺独立下修证据，纯赌。|
|27|锡空头撤退后再冲32万|SN2702C320000，1/25到期，至1/8|67|28|18|13|8|[01:00夜收289180、日收306000][ctx]，二月减仓21.71%，[仓单][d4]777降至663。[C320000][osn]15:00报5826/6000。|输给第4名。IV36.44%高于实现28.48%，减仓式反弹需要新增买方接力。|
|28|常设方向，多AI现金流、空资本开支敏感股|MSFT 2/19 C470＋NVDA 2/19 P130，美元Delta配平，持3至5周|67|26|18|11|12|[微软][msq]云收入同比增30%。[微软19:44前最近有效价，18:44](https://stockanalysis.com/stocks/msft/history/)460，[英伟达19:18](https://stockanalysis.com/stocks/nvda/history/)135.80。昨收[微软认购](https://www.optionistics.com/quotes/option-prices?optsym=MSFT++270219C00470000)23.80卖价、[英伟达认沽](https://www.optionistics.com/quotes/option-prices?optsym=NVDA++270219P00130000)6.90卖价。|输给第13名。微软经营现金减购建资产由上年同期256.63亿降至186.33亿美元，自身正承受资本开支压力。|
|29|白银跨年挤空与指数增配|SLV 1/15 C40，至1/13|67|28|21|10|8|[19:31 SLV](https://stockanalysis.com/etf/slv/history/)37.99，昨收36.42。[彭博10/29公告][bcom]白银目标权重升至4.56%。[沪银][ctx]02:30收9632，日收10113，减26012手。|输给第3名。[SLV C40](https://www.optionistics.com/quotes/option-prices?optsym=SLV+++270115C00040000)昨IV46.66%，[沪银C11000][oag]14:59:59卖200、IV49%，第二跳已很贵。|
|30|纯碱增仓突破|SA705C1120，4/13到期，持至1月下旬|66|26|17|13|10|[夜收1026、日收1048][ctx]，五月增76262手，可比合约增39556手。[C1120][osa]15:00报18.5/19.5。|输给第20名。IV20.58%对实现13.02%，部分增仓来自一月减仓28045手。|
|31|美国小盘融资压力|IWM 1/15 P260，至1/13|66|26|22|10|8|[昨收262.45、18:56报261.66](https://stockanalysis.com/etf/iwm/history/)，昨天跌1.55%。[P260](https://www.optionistics.com/quotes/option-prices?optsym=IWM+++270115P00260000)昨卖2.39、IV17.04%。|输给第3名。就业和利率交易窗口更长，缺少同样清晰的当晚加速位置。|
|32|权重股失守，低波动率保险兑现|HO2701-P-2750，至1/8|66|28|18|11|9|[12/30 IH总增14026手][ihy]，今天仅回吐3271手。[P2750][ho]日收7.2点，[近月ATM IV][eq]10.90%。|输给第9名。IH日收2811高于昨日最高2797.2，向下跌穿2779.2才会明显压迫追涨仓。|
|33|美天然气库存超预期下降|UNG 1/8 C9，持至次日02:00|65|28|24|7|6|[EIA发布日历](https://ir.eia.gov/ngs/schedule.html?src=email)今晚23:30公布储气。[19:32 UNG](https://stockanalysis.com/etf/ung/history/)8.84，12/28曾跌11.45%。|输给第3名。[C9](https://www.optionistics.com/quotes/option-prices?optsym=UNG+++270108C00009000)昨IV68.24%，缺可靠实际提取量优势，纯赌。|
|34|铁矿远月再失600|I2705-P-600，4/19到期，持至1月下旬|65|24|17|13|11|[日收][fu6]五月606.5、九月591，五月低600.5。[P600][oi]14:59:50报18.4/19.2，IV17.32%。|输给第20名。夜盘602后回到昨收，新增下行动能不足，实现波动仅12.98%。|
|35|苯乙烯供应收紧|EB2702-C-9100，1/19到期，至1/8|65|27|17|12|9|[夜收8544、日收8998][ctx]，增31281手。[仓单][d2]2440降至0。[C9100][oeb]14:59:47报178/182、IV27.35%，贴近实现27.14%。|输给第2名。仓单注销不等于现货耗尽，涨幅已经接近5%。|
|36|World Acceptance 被动剔除|WRLD 1月近月平值认沽，约110档，估值，至1/5美股开盘|64|20|20|17|7|[标普][sp]确认1/5退出小盘600。[昨收](https://stockanalysis.com/stocks/wrld/history/)112.10，全日成交仅15.30万股。|输给第1名。薄流动性可能放大卖压，也可能令期权无法成交，具体挂牌和盘口未核实。|
|37|社保新规生效，沪深300补涨|IO2701-C-4000，至1/8|64|24|18|13|9|[1/1生效的财政部办法](https://tfs.mof.gov.cn/caizhengbuling/202612/t20261207_4006050.htm)规定股票等合计上限40%。[IO日收][eq]35点，近月IV14.21%，沪深300收3985.80。|输给第9名。额度上限没有规定立即买入量，ETF净申赎尚不可得。|
|38|烧碱库存压力继续向下|SH703P1320，2/3到期，持至1/15|64|26|16|13|9|[三月收1436][ctx]、减1.64%，增7465手，[仓单][d4]52升至382。[P1320][osh]15:00报7/8。|输给第20名。IV25.14%已显著超过实现16.60%，仓单绝对基数低。|
|39|锌跟随有色冲高|ZN2702C24600，1/25到期，至1/8|63|26|18|10|9|[01:00夜收23705，日收24430][ctx]，[成交量Z值][cs]3.22。[C24600][ozn]14:59:58报260/302，IV13.98%，实现13.33%。|输给第4名。期权不贵，缺锌自身新增供给缺口，铜价回吐会拖累跟涨。|
|40|真实利率上升压制黄金|GLD 1/15 P320，至1/14|63|28|18|9|8|[12月联储纪要][fed]保留再加息路径。[GLD昨收](https://stockanalysis.com/etf/gld/history/)322.23，[P320](https://www.optionistics.com/quotes/option-prices?optsym=GLD+++270115P00320000)昨IV25.84%。|输给第19名。盘前已反弹，海外冲突和一月指数调整会抵消实际利率压力。|
|41|豆一近高远低，三月被迫补涨|A2703-C-5100，2/24到期，持至1/15|62|24|17|12|9|[夜收4834、日收4917][ctx]，一月与三月结算差107，三月减仓10.87%。[C5100][oa]14:59:53报27/28，IV12.46%。|输给第24名。近月交割影响明显，全品种减46617手，没有新资金接棒证据。|
|42|Axiom 分拆进入标普500|AXMVV预发行股票，1/4转AXM，至1/5|62|13|23|15|11|[纳斯达克分拆通知](https://www.nasdaqtrader.com/TraderNews.aspx?id=ECA2026-947)与[标普更正][sp]指向AXM。[昨收](https://uk.finance.yahoo.com/quote/AXMVV/history/)59.80，日内57.03至70美元。|输给第1名。原有FLEX持有人会获分派，净新增需求未知，预发行权限和结算未核实。|
|43|生猪近月塌陷向三月传导|LH2703-P-7800，2/24到期，持至1月下旬|61|23|16|13|9|[一月收7480、三月8300][fu7]，结算近月折价7.86%。[P7800][olh]14:59:54报137.5/140。|输给第34名。IV28.45%对实现13.93%，一月剩余持仓仅466手。|
|44|谷物指数降权与玉米下跌|C2703-P-2100，2/24到期，至1/14|61|24|16|11|10|[三月收2125][ctx]，增43058手。[P2100][oc]14:59:56报13/13.5，IV7.64%。[彭博年度权重][bcom]谷物降至历史低位，[USDA报告](https://fas.usda.gov/report-release-announcement/world-agricultural-production-73)排在1/12。|输给第20名。海外指数对国内玉米的传导弱，当日较昨收只跌0.14%。|
|45|商品指数同步降低WTI相对权重|买BNO、配USO 1/15 P130，按Delta配比，1/7至1/14|59|14|19|14|12|[GSCI][gsci]WTI参考权重17.79%降至15.90%，布油上升。[BCOM][bcom]布油8.59%、WTI6.41%。[19:05 BNO](https://stockanalysis.com/etf/bno/history/)60.00。|输给第2名。调仓远于当晚，基金滚动月份和实际跟踪规模影响价差，双腿存在方向残差。|
|46|棕榈油强于豆油|P2705-C-10200＋Y2705-P-8200，持至1月下旬|59|23|16|10|10|[五月棕榈油收9596、豆油8216][ctx]，分别增11818、减8428手。[棕榈认购][op]14:58:10卖232.5，[豆油认沽][oy]14:59:09卖243。|输给第24名。棕榈油仓单2900增至3840，双腿同时损耗时间价值。|
|47|铂续涨，钯反弹乏力|PT2702-C-356，1/8到期，至1/6|59|24|18|10|7|[铂收349.65、钯221.85][ctx]，铂量Z值2.34。[铂认购][opt]14:59:14报3.8/6.25，IV42.28%。|输给第3名。距离到期很短，单张买卖差已超过买价六成。|
|48|鸡蛋近月高价退出后远月下探|JD2702-P-2800，1/19到期，至1/8|58|24|16|10|8|[一二月结算3128/2862][ctx]，二月减21603手，收2855。[P2800][ojd]14:59:58报22.5/23。|输给第43名。月差虽大，历史偏离并不极端，减仓多于新增卖压。|
|49|玻璃空头集中离场|FG703C970，2/3到期，至1/15|58|24|15|11|8|[夜收914、日收929][ctx]，全月份减68789手，近月结算贴水3.64%。[认购][ofg]15:00报12.5/14。|输给第30名。[仓单][d2]260升至1098，IV24.86%高于实现16.82%。|
|50|铝超跌后跟随铜反弹|AL2703C18800，2/22到期，至1/15|57|22|16|10|9|[夜收17540、日收18075][ctx]，成交量Z值3.61，20日结算跌14.14%。[认购][oal]14:59:30报217/263。|输给第39名。全月份减35861手，IV20.19%对实现14.76%，回补已发生。|
|51|多晶硅反弹失败|PS2704-P-32000，3/5到期，持至1月下旬|57|24|14|11|8|[四月日收35115][ctx]，3日结算跌4.66%，20日仍涨10.14%。[P32000][ops]14:59:33报680/709，IV34.83%。|输给第17名。四月减仓1132手，仓单持平，缺新增强制卖盘。|
|52|欧线集运一月溢价回落|空EC2701、多EC2703，1比1，持至1/11|55|12|18|15|10|[一月3770、三月2300][fu4]。[12/28现货指数](https://www.sse.net.cn/index/singleIndex?indexType=scfis)3196.04，[下次发布](https://www.sse.net.cn/cninfo/notice/index/202612/t20261208_1481069.jsp)为1/4。|输给第4名。按[每点50元](https://www.shfe.com.cn/products/futures/index_f/)计，近月涨10%、远月跌10%一组约亏30350元，连续跳空损失更大，缺封顶结构。|
|53|苹果交割紧张向远月扩散|AP705C5200，3/29到期，持3周|54|21|14|11|8|[一月收6100、三月4753、五月4632][fu8]，一三月结算差22.66%。[C5200][oap]15:00报110/120。|输给第41名。近月剩1162手，五月减16216手，近月交割溢价未向远月传导。|
|54|高硫燃料油相对低硫走强|FU2703C4200，2/15到期，至1/15|53|21|16|9|7|[FU三月收3783，LU收4493][ctx]，各增14521、11499手。一二月FU结算差10.24%，LU为负0.50%。[C4200][ofu]14:59:58报132.5/326。|输给第23名。FU一月仅成交172手、LU一月仅1手，近月报价容易误导，认购买卖差极大。|
|55|合成橡胶成本推动反弹|BR2703C18400，2/22到期，至1/15|53|21|15|10|7|[换月明细][ctx]三月同合约夜收17080、日收17595，增4127手，二月减21553手。[C18400][obr]14:59:57报335/495。|输给第35名。全月份减20919手，主力切换带来假繁荣。同日OP、SS亦换月，三月同合约分别增2956、减3200手，均无独立突破依据。|
|56|网络安全板块节后惯性|信息安全ETF 159613现金多头，1/4至1/6|52|12|18|12|10|[全A分片][stocks]申万计算机334只中326只涨，启明星辰五日涨44.16%。[ETF日收](https://finance.sina.com.cn/money/fund/aiassistant/etfsp/2026-12-31/doc-inkfzcte8945657.shtml)涨8.63%。|输给第14名。[启明星辰12/30公告](https://vip.stock.finance.sina.com.cn/corp/view/vCB_AllBulletinDetail.php?id=12791834&stockid=002439)称AI安全收入占比较小，主题已非常拥挤。|
|57|国内铜矿股盈利重估|紫金矿业601899现金多头，持2至4周|52|12|18|12|10|[全A候选][stocks]紫金收27.05，涨8.90%，成交130.1亿元、为此前五日均值4.14倍。[半年报](https://static.cninfo.com.cn/finalpage/2026-08-22/1225493321.PDF#page=5)披露矿产铜53.4万吨。|输给第5名。铜、金和海外矿山的混合敞口削弱美国关税溢价的直接收益，国内价格已经先涨。|
|58|国债长端去杠杆后的回补|30年国债ETF 511090现金多头，持1至2周|47|10|17|10|10|[国债期货日收][tl]TL2703报119.68，前结120.39，减14073手；T2703报110.525，减13212手。|输给第10名。长端可能继续受油价冲击，ETF当日准确盘口未核到，不使用无保护期货。|
|59|保险股换股价差收敛|多CRBG、空EQH，股数1.55516比1，至合并结算|47|3|20|17|7|[合并协议](https://ir.equitableholdings.com/news-and-events/investor-releases/news-details/2026/Corebridge-Financial-and-Equitable-Holdings-Announce-Transformational-Merger/default.aspx)及[12/21公告](https://ir.equitableholdings.com/news-and-events/investor-releases/news-details/2026/Corebridge-Financial-and-Equitable-Holdings-Receive-All-Required-Approvals-and-Consents-Merger-Transaction-Expected-to-Close-on-January-1-2027/default.aspx)预计1/1交割。[CRBG昨收](https://stockanalysis.com/stocks/crbg/history/)31.97，折合49.7185美元，[EQH](https://stockanalysis.com/stocks/eqh/history/)49.82。|输给第1名。毛价差只有0.20%，借券和换股失败风险无法在本计划内封顶。|
|60|东方海洋极端下跌后反弹|002086现金股，1/4至1/6，纯赌|41|11|16|9|5|[全A负向候选][stocks]收5.50，日跌9.98%、五日跌27.73%，成交27.89亿元。|输给第56名。[公司12/8风险公告](https://static.cninfo.com.cn/finalpage/2026-12-08/1225712188.PDF#page=3)披露前三季仍亏6793万元，成交额亦仅为此前五日均值0.68倍。|

**第9、14、25、32、37名的胜负手**

[全A八个分片][stocks]共5587只，停牌7只，有效5580只，4760涨、711跌、109平，成交1.3184万亿元。按涨、跌、平排列，[上证50][b50]为32、15、3，[沪深300][b300]为218、74、8，[中证500][b500]为399、94、7。[中证1000公开统计][b1000]为848、134、18，Wind同日成分上涨849只，相差1只，交易判断沿用Wind。市值最小1000只有效样本上涨86.63%，与中证1000成分并不重合。

[12/31期指日收与持仓][eq]按2027年1、2、3、6月排列。每格依次为收盘点数、同合约持仓变化、对现货基差，末列为近月减次月的连续三段价差。

|合约|1月|2月|3月|6月|跨期价差（点）|
|---|---|---|---|---|---|
|IM|5995／−6461／−12.7|5946／+2064／−61.7|5909.6／−14891／−98.1|5741.8／−1430／−265.9|49／36.4／167.8|
|IC|6430／−4785／−14.3|6374.2／+1919／−70.1|6335.8／−243／−108.5|6164.6／−898／−279.7|55.8／38.4／171.2|
|IF|3981.4／−1786／−4.4|3957.2／+2332／−28.6|3940.8／−2940／−45.0|3866／+1516／−119.8|24.2／16.4／74.8|
|IH|2811／−1443／−6.4|2796.8／+325／−20.6|2790.8／−2110／−26.6|2747.4／−43／−70.0|14.2／6／43.4|

[12/30至31日持仓][ihy]最有信息量的是IC三月。昨天增5630手，今天仅减243手，价格却从6195升至6335.8。若1/4上跳越过[今日高点6373][ixf]，此前押跌的一侧有继续回补压力。IM三月昨天增16913手、今天减14891手，回补空间相对小了。反向若IM一月跌破5856、IH一月跌破2779.2，今天追涨的仓位先承压。增仓本身不能识别主动买卖方。

[期权期限与偏斜][eq]取12/31收盘，1月、2月ATM IV及同期25Δ认购减认沽偏斜依次如下，偏斜单位为波动率百分点。

|标的|1月IV|2月IV|1月偏斜|2月偏斜|
|---|---:|---:|---:|---:|
|MO|28.14%|28.46%|−3.27|−3.41|
|IO|14.21%|15.57%|−0.21|−0.32|
|HO|10.90%|12.38%|缺|+0.39|
|50ETF 510050|10.83%|11.52%|缺|缺|
|300ETF 510300|14.29%|15.50%|缺|−0.35|
|500ETF 510500|24.23%|25.67%|缺|缺|
|创业板ETF 159915|31.50%|34.31%|−3.79|−2.20|
|科创50ETF 588000|38.55%|40.85%|−2.18|−0.53|

**国内最便宜的事件保险是HO近月。** HO2800日收认购29.2、认沽20.8，合计50点，约为指数的1.77%。MO6000同口径273.6点，约4.55%。HO缺近月25Δ偏斜，无法据此认定左尾没有定价。[期权原件][eq]的股指有效盘口缺失，[补充快照][ixbook]16:20:52取得但供应商时钟未核，不能充当可成交价格。ETF份额和当日融资数据未齐，资金方向不作推断。

商品方面，76个品种及795份期货合约均按[行情清单][manifest]核对。[期权样本][cs]覆盖64个品种456张合约，其中374张有正成交及IV。本文引用的商品盘口只代表对应的抽样合约和当时买卖一档。没有把缺报价的行权价当零成本，也没有从持仓倒推出做市商Gamma。

### 二、三发实战子弹

**主攻 IONQ，叛徒 USO，彩票 SPY。** 三发风险分别来自指数换股、石油供应和美股季度期权到期。油价继续暴涨时，USO与SPY认沽可能同时受益，存在这部分共同风险。没有一发达到错价、催化、赔率全部核实的重锤标准。

[16:30在岸人民币收盘](https://www.cls.cn/detail/2578567)为6.6688。预算按每美元最高7.00元，并预留每张2美元往返费用。[股票期权][occ]与[ETF期权][etp]仅使用标准100股合约。表中权利金以美元/股表示，亏损上限含预留费用，均按全损计算。

|子弹（榜上名次）|几点|合约、方向、数量与成本上限|最多亏|哪里走人（赚/错）|
|---|---|---|---:|---|
|彩票 #3 · 固定2%，纯赌|12/31 20:30–21:00，有延长权限时。否则22:30–23:00|买开 **SPY 2026-12-31 P720 ×60张，限0.45美元**。权利金≤2700美元。|**19740元**|买一≥5.60全部卖平。SPY五分钟收≥730.50退出。1/1 02:30仍未跌破721.50退出。最迟04:40清。|
|主攻 #1 · 有想法8%|12/31 22:30–23:00|买开 **IONQ 2027-01-08 C35 ×77张，限1.45美元**。权利金≤11165美元。|**79233元**|买一≥3.20卖平。正股五分钟收≤32.05或入指取消即退出。1/1 04:45仍未越过34.51则清。突破后持过收盘竞价，1/4 22:30起平仓，最迟23:00清。|
|叛徒 #2 · 有想法8%|12/31 22:30–23:00|买开 **USO 2027-01-15 C140 ×29张，限3.90美元**。权利金≤11310美元。|**79576元**|买一≥8.40卖平。USO五分钟收≤133.70或正式宣布解除相关海运封锁即退出。1/5 04:45仍未上破140则清，最迟1/6 04:45清。|

#### 开盘满30分钟仍零成交，撤主单换以下备单

|替换时刻|同方向限价买开|权利金上限|含费最多亏|止盈及失效|
|---|---|---:|---:|---|
|SPY 21:00或23:00，按实际采用的开盘窗口|SPY 2026-12-31 P718 ×95张，≤0.28美元|2660美元|19950元|买一≥3.60卖平，沿用730.50失效及02:30、04:40时限。|
|IONQ 23:00|IONQ 2027-01-15 C35 ×13张，≤2.15美元|2795美元|19747元|买一≥4.50卖平，沿用32.05失效、入指条件及主单时限。|
|USO 23:00|USO 2027-01-15 C145 ×12张，≤2.35美元|2820美元|19908元|买一≥5.20卖平，沿用133.70失效、海运条件及主单时限。|

#### 主攻 #1｜IonQ 的买家有最后期限

- **谁被迫买。** [标普更正表][sp]规定1/4开盘前取代EQH进入中盘400。[IJH截至12/30][ijh]资产1189.07亿美元。12/29美东17:06[第三方测算][flow]跟踪资金合计可能需要买逾5000万股，实际未执行量未知。[纽交所收盘失衡期][nyse]为1/1 04:50–05:00。
- **市场漏算什么。** [12/30收盘C35][ion8]报1.34/1.38，成交2363张、持仓8112张，IV82.21%。[1/15备单][ion15]1.95/2.07，IV87.05%。用19:26正股34.09和旧IV估值，常规开盘约1.30、2.05美元。跨年期限能容纳竞价冲击。
- **赔率。** 主单每张含费147美元，目标回收320美元，净赚约1.18倍风险；备单217美元对应450美元，净赚1.07倍。到期全成本平衡价36.47、37.17美元，计划在到期前退出。
- **最强反证。** [12/29和30日][ion]合计已成交1.322亿股，股价两日上涨14.71%。预先买入的套利盘可能比剩余被动需求更大，开盘后跌破前收32.05就撤。

#### 叛徒 #2｜库存看空已经兑现，反手买运输风险

- **谁被迫买。** 昨晚押库存增加，今天[SC2702][fu5]从夜收549升至573.3，日内接近最高。海外石油用户和持有空头的资金面临跨年跳空。[美方讨论][ir]尚无最终军事决定，[19:30油价][oil]已经重新定价。
- **市场漏算什么。** [USO标的规则][usof]跟踪原油期货基准。[C140美东12/30 15:58][us140]成交0.99，旧盘口0.99/1.06、持仓2549张、IV36.67%。[C145昨收][us145]0.51/0.57、IV39.11%。以19:10正股137.06、压力IV45%估值，常规开盘约3.84、2.21美元。
- **赔率。** 主单每张含费392美元，目标回收840美元，净赚1.14倍风险；备单237美元对应520美元，净赚1.19倍。到期平衡价143.92、147.37美元。若IV升至50%，主单估值约4.40，超过限价。
- **最强反证。** [EIA][eia]截至12/25库存4.28269亿桶，周增496万桶。假期流动性也可能放大涨幅。USO跌回133.70附近意味着盘前涨幅已回吐约一半。

#### 彩票 #3｜把急跌的赔付买到十倍以上

- **谁被迫卖。** [季末重置][jpm]叠加到期，若SPX跌入7245–7250且对手盘实际为负Gamma，动态对冲可能加速抛售。[昨日SPX][eq]7331.44、[SPY][spy]729.61，按比例折算约721.0–721.5美元。今晚[21:30初请失业金日历](https://terminal.hyperstocks.io/economic-calendar/2026-12-31)提供第一项数据冲击。
- **市场漏算什么。** [P720昨收][spy720]0.29/0.30，持仓25651张；[P718昨收][spy718]0.20/0.21，持仓4181张。供应商到期前记录出现相同IV和零Delta，弃用该组希腊值。以19:28正股727.57、假设当日年化IV30%估值，20:30约0.44/0.24美元，22:30约0.28/0.13美元。
- **赔率。** 主单每张含费47美元，目标回收560美元，净赚10.91倍风险；备单30美元对应360美元，净赚11倍。临近到期两者均需SPY约714.40，较盘前再跌1.81%。接受权利金全亏。
- **最强反证。** 季末重置也会解除旧对冲，真实净Gamma没有披露。即使跌到721.50仍可能全亏。止盈只认可成交买价，不能用标的触及某个价位替代期权成交。

**执行约束**

- 三张主单满额风险 **178549元，占17.85%**。逐组取主备中较高者，组合最坏预算 **178759元，占17.88%**，低于40万元上限。若先有已确认损失，后续每组按剩余赌本的相应比例向下取整减张，不增加原定张数。重锤额度本轮不用。
- 所有估值按19:34截点前最新可核标的价、相应剩余日历时间、年利率4.125%、零分红的Black–Scholes近似计算。0DTE用实际剩余小时。估值不含临时流动性溢价，开盘实价和IV尚未取得。汇率、手续费均为预算假设，实际含费成本不得突破人民币上限。
- 仅限价买开，SPY每次最多10张，IONQ最多5张，USO最多3张，同时受实际卖量约束。要求有可执行双边价，主备SPY买卖差≤0.05美元，IONQ≤0.15美元，USO≤0.20美元。延长时段只用具有相应交易资格的限价单，失效由标的五分钟收盘触发后限价卖平。
- 主备各最多挂30分钟。主单有任何成交，取消备单资格；部分成交后转亏立即撤余。零成交须先核销原单再换备单。超过成本、标的已失效、收到计划时相应窗口已结束，均不补挂过期订单。禁止摊平、裸卖和追加本金。
- 退出以卖平实际持有张数为限。跳空、停牌或没有买盘可能使提前退出失败。SPY须在券商截止前落实[放弃自动行权安排](https://www.optionseducation.org/referencelibrary/faq/options-exercise)，不形成股票空头。其余两组同样不行权接股。无法落实则该合约不进入模拟成交账。

### 三、昨日逐发尸检与累计账本

[12/30早版][y1]与[12/30晚版][y2]分别核销计划。下面的行情仅用于检验判断，所有订单均缺成交回报。

|昨日子弹|截至12/31 19:34的尸检|
|---|---|
|07:33 主攻 · I2705-P-620，备P600|[12/30期货][ys]高613、低603.5、收606.5，未碰613.5失效线。[今日日低600.5、收606.5][fu6]，方向一度兑现，14:50时限已过。P620未入本次样本，[备P600][oi]日收19.1，缺逐笔成交。|
|07:33 叛徒 · CF705C14200，备C14400|[昨日低14215、收14365][ys]，低点包含前夜，不能确认09:00后五分钟是否跌破14240。[今日五月收14425][fu8]，[备C14400][ocf]收360。回补方向部分成立，未确认入场。|
|07:33 彩票 · IONQ C34，备C35|美股开盘前已被晚版替换。[昨收33.92、最高34.51][ion]，不重复计算一笔纸面收益。|
|19:30 主攻 · SC2702P540，备P510|[夜盘][scnight]547开、553.9高、546.3低、02:30收549，未触558失效线。[12/30 23:30库存][eia]增496万桶。原定02:15退出，之后日盘反弹至573.3不能倒算成旧仓亏损。两档均缺有效时段成交记录。|
|19:30 叛徒 · HO2701-P-2750，备P2800|原定今早开仓，已被[07:30版][todayam]替换。[IH2701][ixf]收2811，高于旧2805失效线。[P2750][ho]收7.2。旧方向受损，没有已确认仓位。|
|19:30 彩票 · IONQ 12/31 C35，备C36|[昨日日内低31.45][ion]低于32.05参考线，五分钟先后顺序未知。[C35昨收0.36][y35]、[C36昨收0.18][y36]均高于原0.20/0.10入场限价。没有开盘两段逐笔与回报，盈亏未核。|

**今日早、午版续接。** [早版][todayam]SI2702日内8105至8240，穿过8205参考位，P8100收27；HO C2800收29.2，IH收2811。[午版][noon]HO P2750收7.2，IH收盘已越2805失效线。三笔国内计划的开仓窗口全部结束，缺五分钟成交路径和回报。午版FCX、IONQ美股单尚未到开盘，由本版替换。

|风险分档|已确认成交笔数|累计已实现盈亏|未平仓盈亏|本版主单预算|
|---|---:|---|---|---:|
|纯赌2%，不含彩票|0|未核|未核|0元|
|有想法8%|0|未核|未核|158809元|
|重锤20%|0|未核|未核|0元|
|彩票固定2%|0|未核|未核|19740元|

[历史索引][history]已有研究记录，缺少成交账。请补充实际模拟成交的合约、时间、方向、数量、价格、费用及剩余仓位，才能核算累计盈亏。当前仍以100万元虚拟本金计算风险。

**最终模拟指令。SPY 12/31 P720 限0.45美元买60张，IONQ 1/8 C35 限1.45美元买77张，USO 1/15 C140 限3.90美元买29张。到时撤余，零成交按表换单，三组最多亏178759元。**

[holiday]: https://www.shfe.com.cn/publicnotice/notice/202612/t20261228_834672.html
[ine]: https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834540.html
[dce]: https://www.eastmoneyfutures.com/pages/notice-detail.html?channelID=936&newscode=202612253964368855
[czce]: https://www.eastmoneyfutures.com/pages/notice-detail.html?channelID=936&newscode=202612293966788547
[hk]: https://www.hkex.com.hk/-/media/HKEX-Market/Services/Circulars-and-Notices/Participant-and-Members-Circulars/SEHK/2026/MO_DT_247_26_c.pdf#page=2
[gth]: https://www.cboe.com/notices/content/?id=62044
[usday]: https://www.cboe.com/notices/content/?id=62780
[cffday]: https://www.bocifco.com/newsinfo.aspx?cid=3&id=50571
[cfftime]: https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/yjs/kj/jyxl_3495/202302/P020230301605501986986.pdf#page=11
[em]: https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_manifest.json
[eq]: https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_screen.json
[stocks]: https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_stock_candidates.json
[cm]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/radar_manifest.json
[cs]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/radar_screen.json
[ctx]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/commodity_context.json
[manifest]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/manifest.json
[ys]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/snapshots/2026-12-30.json
[fu2]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/futures/part-002.json
[fu4]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/futures/part-004.json
[fu5]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/futures/part-005.json
[fu6]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/futures/part-006.json
[fu7]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/futures/part-007.json
[fu8]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/futures/part-008.json
[fu11]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/futures/part-011.json
[d1]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/commodity_details/part-001.json
[d2]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/commodity_details/part-002.json
[d3]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/commodity_details/part-003.json
[d4]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/commodity_details/part-004.json
[scnight]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/night/part-020.json
[ihy]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/index_history/part-068.json
[ixf]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/index_derivatives/part-001.json
[ho]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/index_derivatives/part-002.json
[mo]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/index_derivatives/part-003.json
[ixbook]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/index_books/part-001.json
[tl]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/treasury_futures/part-001.json
[ocu]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_SHFE_CU/part-001.json
[oma]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_CZCE_MA/part-001.json
[osi]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_GFEX_SI/part-001.json
[ota]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_CZCE_TA/part-001.json
[orm]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_CZCE_RM/part-001.json
[opg]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_DCE_PG/part-001.json
[ocf]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_CZCE_CF/part-001.json
[osn]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_SHFE_SN/part-001.json
[oag]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_SHFE_AG/part-001.json
[osa]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_CZCE_SA/part-001.json
[oi]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_DCE_I/part-001.json
[oeb]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_DCE_EB/part-001.json
[osh]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_CZCE_SH/part-001.json
[ozn]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_SHFE_ZN/part-001.json
[oa]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_DCE_A/part-001.json
[olh]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_DCE_LH/part-001.json
[oc]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_DCE_C/part-001.json
[op]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_DCE_P/part-001.json
[oy]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_DCE_Y/part-001.json
[opt]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_GFEX_PT/part-001.json
[ojd]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_DCE_JD/part-001.json
[ofg]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_CZCE_FG/part-001.json
[oal]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_SHFE_AL/part-001.json
[ops]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_GFEX_PS/part-001.json
[oap]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_CZCE_AP/part-001.json
[ofu]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_SHFE_FU/part-001.json
[obr]: https://github.com/farfromexact/China-Commodities-Engine/blob/9101bd1ce02817bab8271950ab86b020729505dc/data/chat/options_SHFE_BR/part-001.json
[b50]: https://www.legulegu.com/stockdata/index-basic-composition?indexCode=000016.SH
[b300]: https://www.legulegu.com/stockdata/index-basic-composition?indexCode=000300.SH
[b500]: https://www.legulegu.com/stockdata/index-basic-composition?indexCode=000905.SH
[b1000]: https://legulegu.com/stockdata/index-basic-composition?indexCode=000852.SH
[pmi]: https://www.stats.gov.cn/sj/zxfb/202612/t20261231_1966220.html
[sp]: https://press.spglobal.com/2026-12-28-C-O-R-R-E-C-T-I-O-N-S-P-Dow-Jones-Indices
[ijh]: https://www.ishares.com/us/products/239763/ishares-core-sp-mid-cap-etf
[flow]: https://www.nasdaq.com/articles/index-funds-have-buy-ionq-stock-jan-4-heres-what-i-expect-after
[nyse]: https://www.nyse.com/trade/trading-information?force_isolation=true
[ion]: https://stockanalysis.com/stocks/ionq/history/
[ionsec]: https://www.sec.gov/Archives/edgar/data/1824920/000119312526449829/R4.htm
[ion8]: https://www.optionistics.com/quotes/option-prices?optsym=IONQ++270108C00035000
[ion15]: https://www.optionistics.com/quotes/option-prices?optsym=IONQ++270115C00035000
[y35]: https://www.optionistics.com/quotes/stock-option-chains/IONQ?date=2026-12-30&expirations=0&greeks=0&nonstd=-1&putcall=all&range=ntm&strike=35
[y36]: https://www.optionistics.com/quotes/stock-option-chains/IONQ?date=2026-12-30&expirations=0&greeks=0&nonstd=-1&putcall=all&range=ntm&strike=36
[oil]: https://new.streetinsider.com/Reuters/Oil%2Bprices%2Bup%2B5%25%2Bafter%2Breport%2Bthat%2BUS%2Bis%2Bweighing%2Bnew%2BIran%2Bstrikes/27528672.html
[ir]: https://www.axios.com/2026/12/30/trump-iran-meeting-national-security-team
[eia]: https://www.eia.gov/dnav/pet/PET_STOC_WSTK_A_EPC0_SAX_MBBL_W.htm
[uso]: https://stockanalysis.com/etf/uso/history/
[usof]: https://www.uscfinvestments.com/uso
[us140]: https://uk.finance.yahoo.com/quote/USO/options/?straddle=false&strike=140&type=all
[us145]: https://www.optionistics.com/quotes/option-prices?optsym=USO+++270115C00145000
[spy]: https://stockanalysis.com/etf/spy/history/
[spy720]: https://www.optionistics.com/quotes/option-prices?optsym=SPY+++261231P00720000
[spy718]: https://www.optionistics.com/quotes/option-prices?optsym=SPY+++261231P00718000
[jpm]: https://am.jpmorgan.com/content/dam/jpm-am-aem/americas/us/en/literature/brochure/BRO-HE.pdf#page=1
[gamma]: https://spotgamma.com/why-spx-7250-matters-into-year-end/
[tariff]: https://www.whitehouse.gov/presidential-actions/2026/12/further-strengthening-actions-taken-to-adjust-imports-of-copper-into-the-united-states/
[cule]: https://metalsmarket.org/market-price/cu
[cusmm]: https://news.smm.cn/news/5TXA3D72WMW3AJANKVTH3UW76GT2ECELSYDUGQY
[fcq]: https://www.sec.gov/Archives/edgar/data/831259/000083125926000051/fcx-20260930.htm
[fcx]: https://stockanalysis.com/stocks/fcx/history/
[fc60]: https://www.optionistics.com/quotes/option-prices?optsym=FCX+++270115C00060000
[fed]: https://www.federalreserve.gov/monetarypolicy/files/fomcminutes20261209.pdf#page=10
[bls]: https://www.bls.gov/schedule/2027/01_sched_list.htm
[msq]: https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast
[nvq]: https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027/
[nvc]: https://investor.nvidia.com/events-and-presentations/events-and-presentations/event-details/2027/Investor-and-Financial-Analyst-QA--2027-KrPxGetkOl/default.aspx
[tesla]: https://ir.tesla.com/press-release/delivery-consensus-fourth-quarter-2026
[gsci]: https://www.spglobal.com/spdji/en/documents/indexnews/announcements/20261106-1485662/1485662_spgsci2027cpwindexannouncement.pdf#page=1
[bcom]: https://www.prnewswire.com/news-releases/bloomberg-commodity-index-2027-target-weights-announced-302924229.html
[occ]: https://www.theocc.com/clearance-and-settlement/clearing/equity-options-product-specifications
[etp]: https://www.cboe.com/exchange-traded-stock/etp-options-spec/
[y1]: https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/9d46254813a59eb0b7377da74045b9a243c9c1a3/standalone/mad/history/2026/12/20261230-0733-ab83e4a2e52a25a668172e44.md
[y2]: https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/9d46254813a59eb0b7377da74045b9a243c9c1a3/standalone/mad/history/2026/12/20261230-1930-3e3aabfd53190290861bf5c3.md
[todayam]: https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/9d46254813a59eb0b7377da74045b9a243c9c1a3/standalone/mad/history/2026/12/20261231-0730-a086c61eba72b5bfc26f5113.md
[noon]: https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/9d46254813a59eb0b7377da74045b9a243c9c1a3/standalone/mad/latest.md
[history]: https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/9d46254813a59eb0b7377da74045b9a243c9c1a3/standalone/mad/index.json