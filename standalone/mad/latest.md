MAD｜北京时间 2026-12-29 07:46

研究员：GPT-6.2 Astra Max（6.3 启动被拒，按用户授权备用）。

**第一枪：09:00 买郑棉 CF705P13800，不追夜里已经跌了近 3% 的塑料。第二枪反过来做：买沪锡反弹。第三枪买上证50向上的尾部，不买已经很贵的中证1000波动。** 三笔均为模拟计划，没有成交回报。按人民币 100 万元虚拟赌本，三张主单全部打满，含费用最多损失 **176,145 元（17.61%）**。

下一次**有已知交易范围支持的开盘**是境内商品日盘 09:00，股指期权 09:30。东京现货 08:00 北京时间开，但没有日股权限凭据，不拿它凑第一枪。伦敦 12 月 25、28 日休市，LMEselect 29 日 01:00 伦敦时间即 **09:00 北京时间**复市，正好和沪锡日盘相遇。[郑商所棉花期权][hourscf] · [上期所时段][hours] · [股指期权合约表][hoursho] · [东京时段][tokyo] · [伦敦假日][lmehol]及[电子盘时段][lmetime]

### 一、完整机会排行榜

评分是本轮比较，不是胜率。境内各项来源均锁定为截点前默认分支最新版本：[执行口径][prompt]、[商品 07:17:32 提交][cm]、[权益 12/28 15:57:18 提交][em]。已核对两仓摘要、商品上下文和全 A 筛选的原始字节与清单哈希；逐行扫过 **77 个商品、5,585 只股票**。商品日盘是 12/28；29 日所属夜盘，806 份合约中 518 份有夜间观测，288 份没有夜间成交记录，不能补零。下表“夜末”均为对应合约最后有成交的五分钟线，不是交易所结算或 07:46 报价。

|排名|独立交易与方向|最佳表达、期限|总分|凸性40|引爆25|被迫20|逻辑15|最诱人之处|入选或淘汰原因|
|---:|---|---|---:|---:|---:|---:|---:|---|---|
|1|郑棉弱势延伸|买 CF705P13800；持至最迟 1/8，不用等到 4 月到期|81|32|20|15|14|五日结算跌 6.80%；12/28 收 14,285，夜末 14,275，只比日收再跌 10 元。看跌旧盘口 210/222、成交 13,777 手，没像塑料那样先付一整个夜盘的跌幅。[日夜][ctx]／[期权][cf]|**主攻。** 方向有证据，工具能定损。不是押丰产：统计局报 2026 年产量 **同比减 0.9%**。[原文][cotnbs]|
|2|沪锡急跌后，押伦敦复市带来的回补|买 SN2702C315000；仅做 12/29–31|80|32|24|12|12|310,030 日收→298,420 夜末，低见 295,740；同期 1 月较 2 月结算贵 5,120 元/吨，仓单字段 1,067→967，现货参照和盘面不在讲同一个故事。[夜盘][snnight]／[仓单与会员][pos4]|**叛徒。** 不押锡长期上涨，只买春节前合约在两地重新同时交易时回补一段。若伦敦向上海补跌，立即认错。|
|3|聚烯烃日盘买盘被套|首选 PP2705-P-8700／P-8000 熊市借方价差；L2705 同逻辑，不另计|77|29|21|15|12|PP 主力增 39,147 手，夜盘从 8,736 到 8,490，距夜低仅 16 元；L 主力增 17,610 手，8,322→8,070，距夜低 18 元。[PP 夜盘][ppnight]／[L 夜盘][lnight]|输给 #1：跌幅已兑现，PP 两条腿昨日只成交 31、48 手，夜后没有新盘口；不能拿昨日下午净价做今早的成本。[PP 两腿][pp]|
|4|豆一杀跌后的反抽|买 A2703-C-4950、卖 C-5100，成对借方；持到 12/30 竞价后|76|31|21|12|12|日收 4,842，主力增 28,603 手；夜盘低 4,824、高 4,874，收 4,870。中储粮 12/28 已发 12/30 国产豆购销双向竞价公告。[夜盘][anight]／[公告目录][grain]／[两腿][soy]|反共识备选输 #2：买新、卖旧是双向轮换，不能把全部吨数算成净购买；还没拿到证明新豆抢货的成交结果。|
|5|LME 铝极近端逼仓租金被压|仅对应 LME 铝 Tom-Next 借贷／价差，不用沪铝单边替代；12/29|74|17|25|20|12|交易所把相关上限从前一营业日现金官方价的 0.50% 降到 0.25%；29 日是圣诞后首次 Tom-Next 开市。[LME 26/305][alrule]|规则对谁有约束最清楚，但不能按已失效的旧上限卖出；无可核实会员通道、同步价和费用。不是无风险白捡 25bp。|
|6|苹果远月继续跌，不空临交割的 1 月|AP705P4700／P4150 熊市借方价差；1–3 周|73|28|18|15|12|5 月日低 4,631、收 4,632，主力增 40,676 手，全月可比合约合计增 43,842；1、3 月结算 5,896／4,878。近月紧不等于 5 月紧。[日线][apf]／[曲线][ctx]／[期权][ap]|较 #1，P4700／P4150 的旧买卖侧净借方已约 242 元，宽度只有 550 元。20 日结算已跌 12.78%，不再付第二份农产品下跌预算。|
|7|中证1000弱于大盘，再跌一段|买 MO2701-P-5800、卖 P-5600；1–5 日|72|29|18|13|12|真实中证1000成分仅 35.5% 收涨，沪深300为 50.67%；IM 四月合计减仓 10,895 手。MO 两腿旧收 135.4／74.8，差 60.6 点，不是可成交价。[权益][eq]／[合约][ix]|方向能讲，但 MO 近月 ATM IV 30.35%、25Δ认购减认沽 **−4.36 个百分点**，保险已贵；下跌减仓也不等于新空持续入场。它替不了 #8 的上行彩票。|
|8|上证50向上跳出低波区间|买 HO2701-C-2850；跨年、不晚于 1/14|71|37|14|8|12|HO 1 月／3 月 ATM 10.64%／13.22%；2850C 昨收 3.0 点，成交 1,206 手。若大权重从“相对抗跌”变“绝对上涨”，买错能把亏损钉死。[期限][eq]／[合约][ho]|**彩票，纯赌。** 不声称有政策资金必须在本周买。工行、农行定增是已披露的一级发行，不是 2,600 亿二级市场买盘。[工行][icbc]／[农行][abc]|
|9|与 #2 相反：伦敦补跌，沪锡再下台阶|买 SN2702P300000、卖 P285000；复市后 1–2 日|70|27|22|10|11|夜末较昨结已跌 5.89%，夜成交 230,712 手；伦敦若向上海靠拢，先前抄底者比新空更难受。[夜盘][snnight]／[两腿][sn]|方向有独立依据，但此前日盘两腿 IV 已为 38.36%／41.86%，夜后没有新卖价；已有下跌与近月升水让 #2 的入场位置更好。两边不同时买。|
|10|多晶硅政策行情续涨|买 PS2704-C-36500、卖 C-41000；1–2 周|69|27|20|11|11|日收 36,895、较前收 +5.87%，主力增 6,183。光伏产能调控有官方表述；29 日起期货平今费率调至成交金额万一。[政策口径][miit]／[费率公告][psfee]／[期权][ps]|降低的是**期货平今手续费**，不是期权补贴或新增硅料订单；36500C 旧盘口 549／4,097，价差足以吞掉判断。|
|11|多沥青相对原油，而非多油|BU2702 多／SC2702 空，原油敏感度配比；1–3 个交易日|67|24|17|13|13|日收到各自夜末：BU 4,336→4,337，SC 576.6→565.7，原料跌而成品没跌。[BU 夜盘][bunight]／[横截面][ctx]|不是两腿各一手。BU 主力减 11,093、3 月增 14,648，既有移仓又有时点差；尚无同时时点的可成交裂解利润和经验证套比。|
|12|钢材相对炉料利润扩张|RB2705 多，对冲 I2705、J2705；按吨敏感度，数日|65|22|17|14|12|夜盘较日收：螺纹 −14、矿 −3.5、焦炭 −33.5 元/吨；若仅用假设配比 1:1.6:0.5，变动 **+8.35 元/吨**。全 A 逐股中申万钢铁 44 只有效样本里 34 只收涨。[商品][ctx]／[逐股][stocks]|8.35 元是代理毛利变动，不是钢厂可实现利润；三腿手续费、钢型、焦比和交割基差都能吃光这点空间。|
|13|顺丁橡胶强于广谱能化|BR2702C17800／C19000 牛市借方价差；1–2 周|64|25|15|12|12|日收 17,770，夜末 17,700；主力仅增 45 手，合计却增 5,741 手，3 月承接 12,178 手。19,000C 单日成交 31,597 手。[期限迁移][ctx]／[各腿][br]|有相对强度，不代表主力空头已被迫回补。2 月本身没有对应增仓，不能由远虚值认购成交反推做市商净 Gamma。|
|14|多已经兑现的 AI 现金流、空资本开支压力|MU 认购＋ORCL 认沽，2027/3/19；两边按美元 Delta 配平，2–6 周|63|25|13|12|13|美光 12/17 报季度调整后自由现金流 +365.2 亿美元；Oracle 12/14 报季度自由现金流 −244 亿美元。[MU][mu]／[ORCL][orcl]|现金流口径并非完全同口径，两份财报也不是今早的新催化。缺同步美股两腿报价和对冲成本，不虚构行权价。|
|15|中国国债长端跑赢，但防年末资金扰动|多 TL2703／空 TF2703，按 CTD DV01 配平；2–5 日|62|20|17|13|12|TL 收 119.900，较昨结 +0.690、增仓 11,836；TF +0.100、增 3,989。R007−DR007 已 17.91bp。[国债][bonds]／[资金][repo]|不能凭张数做中性；缺 CTD/DV01，且回购利差不是被迫买长债的金额。|
|16|反打 #14：押云收入兑现、押内存利润边际回落|ORCL 认购＋MU 认沽，同到期、配平 Delta；2–6 周|60|24|12|11|13|Oracle IaaS 同比 +146%，公司称新增算力提前交付，且预计财年下半年 FCF 约 −50 亿美元；美光本身也是巨额投资者。[ORCL][orcl]／[MU][mu]|反向并非无理，但 RPO 不是已经到手的现金，也无证据说明内存利润正转负。两方向都不占早盘仓位。|
|17|同一计算机板块里做强弱分化|多 000555 相对 000158，按 Beta 对冲；2–5 日|59|24|14|9|12|12/28 两股分别 +10.04%、−6.57%，相对各自前五日均成交额 1.60 倍／0.67 倍。[完整逐股筛选][stocks]|价量分裂是真的；弱腿反而缩量，没有核实借券、次日买入排队或公司级催化。不能把两个收盘价当成交易价。|
|18|白银减仓再跌|AG2702P9900／P9300，1–3 日|58|24|14|10|10|主力减仓 29,474 手，日收 10,003、夜末 9,933；9900P 的昨日 IV 已 45.62%。[日夜][ctx]／[期权][ag]|更像既有仓位收缩，不像新一轮加空已被证明；波动不便宜，不与锡共占第二个金属预算。|

**决定 #7 与 #8 名次的细节。** 全 A 有效涨跌 5,575 只，2,031 涨、3,355 跌、189 平，成交 1.1411 万亿元；最小市值 1,000 只和真实中证1000成分本次重合 **0 只**，不能拿前者 24.50% 的上涨占比替中证1000。12/28 四组期指分别如下，每格是 **收盘／同合约增减仓（手）／期货减现货基差（点）**；最后一列是 1 月减 3 月收盘价差。[权益原表][eq]

|品种|2701|2702|2703|2706|1月−3月|
|---|---|---|---|---|---:|
|IM|5870.0／−1440／−27.71|5818.4／−525／−79.31|5770.6／−6219／−127.11|5607.2／−2711／−290.51|99.4|
|IC|6282.4／−1094／−29.56|6232.6／+215／−79.36|6184.4／−663／−127.56|6018.0／+118／−293.96|98.0|
|IF|3883.4／−3522／−16.56|3858.2／+1112／−41.76|3836.2／−1628／−63.76|3756.8／+424／−143.16|47.2|
|IH|2737.0／−1189／−11.94|2719.4／−48／−29.54|2703.8／−991／−45.14|2660.0／−559／−88.94|33.2|

同一权益仓 12/28 的 1 月／3 月 ATM IV：**MO 30.35/28.23、IO 14.52/16.61、HO 10.64/13.22%**；1 月 25Δ认购减认沽偏斜为 **−4.36、−0.70、缺值**。ETF 是不同标的、不同到期日：510050 为 10.66/13.68%，510300 为 14.64/16.74%，159915 为 34.21/36.28%，588000 为 41.65/44.25%；后两者 1 月偏斜分别 −3.04、−0.56 个百分点。低的是大盘波动，并非所有认购都便宜；1 月 2850C 的独立模型 IV 约 12.94%。当天 ETF 申赎和两融完整流量都不可用。[期限及字段口径][eq]／[HO 单合约][ho]。海外最近一场美股正盘（北京时间 29 日 05:00）标普 −0.16%、纳指 −0.38%，也没有给中国大盘一个现成的上涨信号。[收盘记录][usclose]

### 二、三发实战子弹

|子弹|北京时间|模拟买单、数量、价格上限|最多亏，含双边费用预算|赚了／错了怎么走|
|---|---|---|---:|---|
|主攻 #1｜有想法档|12/29 09:00–09:30|买 **CF705P13800 69 手，≤225 元/吨**；每手 5 吨。若零成交，09:30 撤原单，改买 **CF705P14400 8 手，≤480**。|主 **79,005 元**；备 **19,360 元**。每手总费用上限 20 元。|主单在期权可卖买价 ≥460，备单 ≥800 卖平；CF705 连续两根五分钟收盘 >14,555 就认错；否则最迟 1/8 14:50 平。|
|叛徒 #2｜有想法档|12/29 09:00–09:30|买 **SN2702C315000 12 手，≤6,400 元/吨**；每手 1 吨。若零成交，09:30 撤原单，改买 **SN2702C300000 1 手，≤15,000**。|主 **77,400 元**；备 **15,050 元**。每手总费用上限 50 元。|主单 6 手在可卖买价 ≥10,600、余 6 手 ≥15,800 卖平；备单 ≥20,000 卖平。标的连续两根五分钟收盘 <295,740 或到 12/31 14:50，全部退出。|
|彩票 #8｜固定 2% 档|12/29 09:30–10:00|买 **HO2701-C-2850 47 手，≤3.2 点**，按 20／20／7 拆单；每点 100 元。若零成交，10:00 撤原单，改买 **HO2701-C-2800 21 手，≤8.0 点**，20／1 拆单。|主 **19,740 元**；备 **18,900 元**。每手总费用上限 100 元，允许权利金全亏。|主单可卖买价 ≥46.4 点、备单 ≥100.0 点卖平。1/8 14:50 若上证50还低于 2,800 点，全退；其余最迟 1/14 14:50 平，不押最后结算。|

**第一枪为什么不是“跌了就追”。** CF705 日盘前二十多／空会员分别增 40,859／45,245 手，但 1 月减 45,260 手、5 月增 37,431 手，全月可比总持仓只增 6,656；不能写成四万新空。真正下注的是：换月之后，5 月仍贴着日收过夜，而 P13800 在 28 日 14:59:51 的买卖为 210／222，卖一只有 14 手，IV 14.29%，低于同合约 20 日实现波动 15.31%。用夜末 14,275、105 天、14.29% 做零利率 Black-76，估值约 **233**；限 225，买不到不抬。假设 1/8 跌至 13,600、IV 不变，估值约 506；若横盘、波动回落，标的判断小赢也可能亏。[期权][cf]／[换月][ctx]／[棉花会员][pos1]

**第二枪为什么敢接锡。** 现货参照基差是 12/28 的供应商原值 +22,170 元/吨，**不是**拿旧现货减今天夜末算出的可套利升水。夜盘最后一笔离低点已有 2,680 元，夜盘 OI 缺失；相信的是复市迫使两边重新报价，不是声称空头已经爆仓。C315000 的旧盘口 9,568／10,592（28 日 14:59:52，各 1 手）已作废；用夜末 298,420、27 天、IV 35.49%–42% 算，估值约 **5,320–7,214**，限 6,400。若两天后期货回到 310,030、IV 38%–40%，估值约 10,067–10,711；伦敦若补跌，或 IV 跌得比价格回得快，反弹也未必赚钱。[期权][sn]／[夜盘][snnight]／[LME 时段][lmetime]

**第三枪的十倍是净利，不是宣传口径。** 主单每手风险 `3.2×100+100=420` 元；46.4 点卖出时净利 `(46.4−3.2)×100−100=4,220` 元，即 **10.05R**；47 手满额为 **198,340 元净利**。备单 100 点卖出净利 9,100 元／手，对 900 元成本为 **10.11R**。若只靠到期内在价值，主单需指数结算参考水平约 **2,896.4**，较 2,748.94 高 **5.36%**；盘中还取决于剩余时间和 IV。这是低胜率尾部，昨天的 3.0／7.8 是收盘价，**没有收盘双边盘，更没有今早卖价**。[HO 各腿][ho]／[上证50及期权期限][eq]

**成交与账本。** 上限是买入限价，不是成交回报；只按限价内的真实卖盘、可见数量和时间戳认模拟成交。不把碰价当排队成交。主单部分成交就撤剩量、保留已成量，不再启用备单；备单只挂 5 分钟，超价撤。费用是模拟双边预算而非券商报价，超预算不建立那笔仓位。所有止盈按能卖出的买价，不按中间价；触发离场不保证退出价格。三发全是买方，不主动行权、不转期货，商品期权在到期前退出。不得亏损摊平、补赌本。两笔有想法各按最多 8%，彩票按最多 2%，整数手向下取整；没有 20% 重锤。**若合并旧账，旧仓剩余最大亏损须不高于 223,855 元，才可同时容纳三张主单并守住 40% 总限额。** 旧仓风险未知，不能宣称合并账已有全部额度。

**昨日尸检／累计：** 昨日主攻：无确认成交回报，盈亏未知；昨日叛徒：同；昨日彩票：同。累计纯赌 2%／有想法 8%／重锤 20%／彩票固定 2%：**均无可核对的历史盈亏，不记为零**。请补模拟成交回报的合约、时间、方向、手数、价格和费用，才能合并旧账。

[prompt]: https://github.com/farfromexact/AI-prompt-repository/blob/ece269564b9315c45c622583ed4630ab79b98718/MAD.md
[cm]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/radar_manifest.json
[em]: https://github.com/farfromexact/China-Equity-Engine/blob/7be59fcbdf2ef6b14fa1cbb246115fbcfcf46be5/data/chat/radar_manifest.json
[ctx]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/commodity_context.json
[eq]: https://github.com/farfromexact/China-Equity-Engine/blob/7be59fcbdf2ef6b14fa1cbb246115fbcfcf46be5/data/chat/radar_screen.json
[stocks]: https://github.com/farfromexact/China-Equity-Engine/blob/7be59fcbdf2ef6b14fa1cbb246115fbcfcf46be5/data/chat/radar_stock_candidates.json
[cf]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/options_CZCE_CF/part-001.json
[sn]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/options_SHFE_SN/part-001.json
[snnight]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/night/part-022.json
[pos1]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/commodity_details/part-001.json
[pos4]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/commodity_details/part-004.json
[ppnight]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/night/part-017.json
[lnight]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/night/part-010.json
[pp]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/options_DCE_PP/part-001.json
[anight]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/night/part-001.json
[soy]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/options_DCE_A/part-001.json
[apf]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/futures/part-008.json
[ap]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/options_CZCE_AP/part-001.json
[ix]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/index_derivatives/index.json
[ho]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/index_derivatives/part-002.json
[ps]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/options_GFEX_PS/part-001.json
[bunight]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/night/part-004.json
[br]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/options_SHFE_BR/part-001.json
[bonds]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/treasury_futures/part-001.json
[repo]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/funding/part-001.json
[ag]: https://github.com/farfromexact/China-Commodities-Engine/blob/0fd069bab211cc009118f22520d60484c76c08d1/data/chat/options_SHFE_AG/part-001.json
[hourscf]: https://www.czce.com.cn/cn/rootfiles/2024/03/26/1708572241871702-1708572241883510.pdf#page=9
[hours]: https://www.shfe.com.cn/services/calenderandholidays/tradinghours/
[hoursho]: https://edu.xzfutures.cn/uploads/file/20221215/1671071864396024125.pdf
[tokyo]: https://www.jpx.co.jp/english/equities/trading/domestic/01.html
[lmehol]: https://www.lme.com/Trading/Trading-venues/Trading-times
[lmetime]: https://www.lme.com/Trading/Systems/LMEselect
[cotnbs]: https://www.stats.gov.cn/sj/sjjd/202612/t20261225_1966156.html
[grain]: https://www.esinograin.com/
[alrule]: https://www.lme.com/-/media/files/news/notices/2026/12/general-updates-26-305-lme-aluminium--amendment-to-the-backwardation-cap-and-delivery-deferral-mecha.pdf
[miit]: https://www.xinhuanet.com/fortune/20261226/8a3b70025fa24cbd9aca995c20c1f0ff/c.html
[psfee]: https://www.gfex.com.cn/gfex/tzts/202612/86d20337c24e445daa9d641174e270e5.shtml
[icbc]: https://static.cninfo.com.cn/finalpage/2026-12-25/1225744189.PDF#page=25
[abc]: https://static.cninfo.com.cn/finalpage/2026-12-25/1225744128.PDF#page=23
[mu]: https://investors.micron.com/news/press-release/2026/Micron-Technology-Inc--Reports-Record-Results-for-the-First-Quarter-of-Fiscal-2027/default.aspx
[orcl]: https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/default.aspx
[usclose]: https://www1.xinhuanet.com/world/20261229/1e57d7ba5fbd48ecb13f9645b45175ba/c.html
