# 商品 Radar｜欧线涨价，近月还给买方留了多少

北京时间 2026-12-15 17:12 截点。China-Commodities-Engine [23b98381268258b21b94ceaabbd364ea3abda39b](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/radar_manifest.json)。外部原件于北京时间当日17:13–17:30核读，仅用截点前已公开材料。

## 1. 一句话结论

继续空仓。按[欧线 EC2612 收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-004.json)和[已公布定盘](https://www.sse.net.cn/index/scfisTrace)，余下两期均值还须高出21.42%。12月21日看实际离港价，次日重估，涨幅被跳空吃掉就放弃追多。

## 2. 数据质量与覆盖数表

|可作什么判断|样本与限制|
|---|---|
|日盘方向与移仓|[12月15日15:00日终](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/overview.json)，期货15:24生成、17:01修订，[17:02更新的筛选](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/radar_screen.json)含77品种、806合约。能源化工26个含欧线，农牧油脂14、有色贵金属14、黑色建材10、软商品等10、新能源材料3。主力72个有成交，5个无成交。|
|价格是否可比|[同月比较](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/commodity_context.json)覆盖12月14、15日共同774份合约，新增和退出各32份不进持仓差。[逐日核价](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/field_quality/part-001.json)前一日774份有后续昨结可核，当日806份均有结算值，尚无次日昨结交叉核验。只用现版有效数。|
|夜盘与风险|[夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/night/part-001.json)自14日晚起归15日，07:34生成。55个主力有成交五分钟线，22个无夜间成交记录。用末根有量线，不能确认交易所最终夜收或夜间持仓。合约参数不全，会员多空榜不可用。|
|期权与产业|[15:25期权](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/options_quality/part-001.json)为64个品种的选档样本。外部运价、船期、生产和库存按各自发布日期使用。外部检索未获得可靠数据来核定全上海欧洲线实际剩余舱位和同口径逐票成交，报价只用于情景。|

## 3. 商品仪表盘

**结算口径52跌，收盘只剩35跌。** [全表](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/commodity_context.json)对齐同一合约，收盘对前收涨、跌、平36、35、6，结算对昨结19、52、6。28/77严格反号，其中23个收涨结跌、5个收跌结涨。剔除两只主力切换品种后仍有27/75反号。5个两端皆零，另2个仅一端为零，无缺值。主力与可比各月合计持仓变化22/77反号，其中18个主增总减、4个主减总增，6个同为零，无缺值。剔除两只换月后仍有22/75反号。持仓含多空配对。

价格除欧线为点、原油为元/桶、黄金为元/克、白银为元/千克外均为元/吨。日变按收盘、结算分别对各自前值，五日按同月结算。合约链接为当日明细，五日及持仓分别见[甲醇](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/report/part-016.json)、[纯碱](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/report/part-017.json)、[大商所](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/report/part-018.json)、[能源金属等](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/report/part-019.json)、[钢锌](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/report/part-020.json)及上方全表。

|板块与主力|收 / 结|日变% 收 / 结|五日%|持仓变化 主力 / 可比合计（手）|
|---|---:|---:|---:|---:|
|[欧线 EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-004.json)|3672.5 / 3644.5|+1.76 / +1.19|+12.10|+325 / +1354|
|[原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-005.json)|545.5 / 543.8|-0.16 / -0.17|-5.82|+1675 / -52|
|[液化气 PG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-007.json)|5300 / 5236|-1.65 / -3.71|-4.66|+3515 / +6024|
|[甲醇 MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-008.json)|3003 / 2973|+0.03 / -2.30|-3.19|-3968 / -79445|
|[纯碱 SA705](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-010.json)|984 / 984|-0.51 / -0.51|-2.28|+116348 / -31756|
|[燃料油 FU2703](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-002.json)|3491 / 3492|-1.75 / -2.16|-6.00|+4361 / +6715|
|[焦煤 JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-006.json)|1357.5 / 1341.5|+3.23 / +1.48|+0.37|+39799 / +11917|
|[焦炭 J2701](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-006.json)|2195.5 / 2188.5|+1.43 / +1.04|+0.78|+1487 / +4988|
|[螺纹 RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-003.json)|2949 / 2941|+0.37 / -0.31|-2.74|+35048 / +22856|
|[铜 CU2701](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-002.json)|90000 / 89690|-1.12 / -2.13|-4.65|-5917 / +4394|
|[锌 ZN2702](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-004.json)|23005 / 22845|+0.41 / -1.72|-3.30|-337 / -4355|
|[黄金 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-001.json)|798.66 / 795.82|-0.13 / -0.54|-1.84|-1094 / -1738|
|[白银 AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-001.json)|10124 / 10036|-1.01 / -2.47|-6.94|-6133 / +3036|
|[豆粕 M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-007.json)|2844 / 2857|-1.15 / -1.31|-1.38|+84562 / -6355|
|[多晶硅 PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-011.json)|32300 / 32170|-0.09 / -0.09|+5.46|+1396 / -4099|

双焦领涨，欧线五日更强。液化气、银弱，甲醇结算下挫却收回前收。换月的燃油原主力FU2701减3187手、锌原主力ZN2701减5894手，不能把新主力变动当成全品种增减。7组近次月配对切换、5个品种无有效配对，未拼接曲线。

|前收 / 前结 → 夜末 → 日收|末根北京时间|夜末对前收 / 前结|日收较夜末|
|---|---|---:|---:|
|[JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/night/part-010.json) 1315 / 1322 → 1340 → 1357.5|14日23:00|+1.90% / +1.36%|+17.5|
|[MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/night/part-012.json) 3002 / 3043 → 2983 → 3003|14日23:00|−0.63% / −1.97%|+20|
|[PG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/night/part-015.json) 5389 / 5438 → 5253 → 5300|14日23:00|−2.52% / −3.40%|+47|
|[SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/night/part-020.json) 546.4 / 544.7 → 543.3 → 545.5|15日02:30|−0.57% / −0.26%|+2.2|
|[AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/night/part-001.json) 10227 / 10290 → 9927 → 10124|15日02:30|−2.93% / −3.53%|+197|

[欧线无夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/night/part-007.json)。EC2612前收2876、昨结2881，今日分别跌0.78%和1.01%，持仓减72手。EC2701前收3609、昨结3601.5，方向相反。全月净增1354手中1104手在EC2703，不能归于1月。

## 4. 当前供需与合约定价的分歧

**欧线已经在涨，多头还需要两次离港价合计足够高。** [12月15日Wind日线第250、251项，从0计](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-004.json)显示，EC2612收2853.5、结2852，成交271手，持仓1062手。EC2701收3672.5、结3644.5，成交16169手，持仓27832手。两月收盘差819点，结算差792.5点，远月更贵。[同月历史](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/market_state/part-011.json)中1月从12月8日结算3251已涨12.10%。

按[上期能源交割细则第58、216至220条，7月25日版](https://www.shfe.com.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)、[到期日](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/contract_meta/part-005.json)和[发布日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)，12月现金交割取14、21、28日三次均值。[航研所12月14日欧线](https://www.sse.net.cn/index/scfisTrace)从2268.80升至2497，余下两次X、Y须合计6063.5点才能兑付收盘，平均3031.75点。换成结算价则需3029.5点。1月取[1月11、18、25日](https://www.sse.net.cn/cninfo/notice/index/202612/t20261208_1481069.jsp)，没有一笔定盘与12月重合，按收盘需较2497高47.08%。

最能反驳直接做空的证据来自[12月11日上海出口周报，12日转载](https://finance.sina.com.cn/roll/2026-12-12/doc-inkcvtyv5949457.shtml)。欧洲20、40尺订舱价2969、4707美元，周涨13.2%、15.9%。若整个结算指数连续两周同速增长，解2497×[1+(1+r)+(1+r)²]/3=2853.5，只需每周约13.656%。分别套入两档速度，交割约2841.11和2915.07。高档足以推翻做空，低档不足以支持追多。两种速度仅作压力测试，订舱和离港存在时差，[12月11日全国CCFI欧洲线](https://www.sse.net.cn/index/singleIndex?indexType=ccfi)只涨4.1%，亦不可替作定盘。

**同一张涨价函，收费口径足以改变盈亏。** MSC远东至北欧20/40尺FAK从[11月11日公告的12月上半月3220/4600美元](https://www.msc.com/pt/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-nwc-mediterranean-and-black-sea)变为[11月25日公告的12月15–31日3920/5600美元](https://www.msc.com/ja/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-north-europe-mediterranean-and-black-sea)。两档均涨21.739%。仅把涨幅作为全市场一次跃升的假设，若两周全部实现，定盘2858.88，仅余5.38点。

- 两期报价已含燃料与排放控制区附加费。若另列的CLS、CRS每标准箱20+90美元都实际同额收取，且符合海运附加费口径，涨幅分别变成700/3330、1000/4820。套入同一试算得2846.93、2842.37，均低于近月。两端仅为单箱型情景。[11月4日海盗及运河费通知](https://www.msc.com/en/newsroom/customer-advisories/2026/november/prs-and-sct-trade-from-asia-to-mediterranean-and-black-sea-regions)只涵盖地中海和黑海，不能移入北欧。
- [6月18日SCFIS规则§1–3](https://www.sse.net.cn/cninfo/notice/index/202606/P020260618663282893229.pdf)以实际离港周为准，计美元海运相关箱费，分箱剔两端各10%箱量、限制单家份额后按定基指数合成。[欧洲20/40尺权重25%/75%](https://www.sse.net.cn/cninfo/notice/index/202602/t20260205_1413378.jsp)，不能直接加权美元报价。21日覆盖14–20日，若每日箱量相同、15日起全额传导、次周维持，则首周只得6/7增量，定盘2833.04。
- 14日覆盖7–13日，尚未直接执行15日新费率。若市场此前已消化整轮涨幅的10%，后两期均按2497×(1+21.739%)/(1+10%×21.739%)计，定盘降到2815.77。即使该比例只到1.23%，也足以抹掉毛利。反过来，[11月下半月MSC同档](https://www.msc.com/de/newsroom/customer-advisories/2026/october/price-announcement-trade-from-fareast-to-nwc-mediterranean-and-black-sea)与12月上半月报价相同，11月30日至12月14日指数仍涨13.97%。单家调价无法给市场涨幅封顶。

## 5. 产业链图

**航运｜停航挤压当周舱位，改线可能改善其后周转。** [马士基11月20日](https://www.maersk.com/news/articles/2026/11/20/ae3-week-51-cancellation-dec)取消15日上海651W，[赫伯罗特同航次](https://www.hapag-lloyd.com/en/services-information/news/2026/11/shipping-from-far-east-to-north-europe--here-s-a-schedule-update1.html)给出同日650W替代。不可重复计为两次减班。[马士基11月25日](https://www.maersk.com/news/articles/2026/11/25/revise-peak-season-surcharge-far-east-asia-north-europe)列14日起北欧旺季费750/1500美元，这是费率水平，不能叠加到另一家报价。若替代航次吸收货量，价格传导可能弱于公告。

**原油｜近月偏紧与炼厂需求偏弱可以共存。** [SC2701与2702](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-005.json)结算559.3与543.8，相差15.5元/桶，近月减2371手，次月增1675手，全月减52手。[国家统计局15日披露](https://www.stats.gov.cn/sj/zxfb/202612/t20261215_1966079.html)11月规上原油加工5899万吨，同比降3.1%，降幅收窄5个百分点。[美国EIA 12月9日公布](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)截至4日商业原油不含租赁库存周增236.1万桶、汽油增441.5万桶。地理与油种不同，不能据此卖出国内近月或推算炼厂利润。

**煤焦钢｜原料强，成材跟不上。** [JM2701、2705结算](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-006.json)1491、1341.5，1月减33250手削弱5月增仓含义。若煤成本持续而钢材无法提价，挤压钢厂利润。[15日10时统计局](https://www.stats.gov.cn/sj/zxfbhjd/202612/t20261215_1966083.html)11月生铁6129万吨、粗钢6788万吨，同比分别降2.0%、2.9%。原煤总量降7.7%不能直接代替炼焦煤供给。等铁水和成材去库同时改善，再考虑需求解释。

**农产品｜豆粕5月增仓不能证明供应转松。** [1月结算3103、5月2857](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-007.json)，1月减102546手大过5月增仓。[Wind品种仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/futures/part-018.json)12月14日至15日豆粕47715→47715、焦煤396→396、原油3181000→3181000，均为各品种Wind原生单位，未获交易所复核。单日持平不能代理油厂、钢厂或港口库存。先看大豆到港与压榨是否真的抬升可售量。

## 6. 统一机会榜

**本期空榜。** 近月买入依赖高传导率，卖出又暴露于连续涨价。1月流动性好却要押注新的三次离港价，1:1多12月空1月还会因1月继续走强亏损，两腿没有共同交割锚。焦煤缺成材确认，原油近端与海外库存相冲突。以上仅作否决检验，不给缺乏可验证赔率的方向打分。下一次重估看21日定盘与次日价格。

## 7. 研究卡｜近月的成本上限

**EC2612买入一手至12月28日现金交割，否决。** [合约每点50元、每跳0.5点](https://www.shfe.com.cn/products/futures/index_f/ec_f/standard_ec_f/202601/t20260121_830168.html)。[中银国际期货2024年9月问答](https://www.bocifco.com/newsinfo.aspx?cid=3&id=49314)说明自然人可参与，须具备交易权限且经纪商允许持有。[上期能源2025年12月通知转载](https://www.hicend.com/Pc/CustomerService/jygg/14530)所列2026年交割费豁免排除欧线。将开仓、滑点、交割和资金成本合计假设为3点或6点，分别取6跳与12跳测试有限余量，非实际费率。以下按15日收盘2853.5作比较，不假设在收盘后能成交。

|至交割情景|定盘点数|扣3点 元/手|扣6点 元/手|
|---|---:|---:|---:|
|两周均实现全部一次涨幅|2858.88|+119|−31|
|第一周仅覆盖6天|2833.04|−1173|−1323|
|已有10%提前消化|2815.77|−2037|−2187|

只取前两种路径、扣3点，净盈亏比0.102，两状态保本胜率90.8%。这组压力情景没有概率依据，且连续涨价能突破上表。持平退出也要损失成本。空仓无此损失。1月在12月28日仍未交割，同期退出价不能由12月指数推出。

21日读到X后，22日若新价为F、全成本为c点，末次Y必须高于3(F+c)−2497−X才值得继续研究。即使X、Y都达3039.83，扣3点的最高正收益价也仅2855.5，扣6点降至2852.5。仍假设X为3039.83，若F为2855.5，扣3点只赚约19元，Y回到2497则亏约9028元。**仅当新价满足约束、且实际离港与后续订舱足以覆盖成本和误差，才重新评估。** 超价、收费未明或兑现不足均放弃。无已触发交易，无足以保护末次定盘的止损，最后一笔在收盘后才发布。

[中金财富12月14日表](https://www.ciccfutures.com.cn/bzjjzdtb/93745.jhtml)单列EC2612保证金38%、首板20%、次板23%。按15日结算2852和该表静态压力，一手保证金约54188元。若连续按板价结算，忽略跳点取整，一板、两板价格损失约28520、54758元，未计费用，可能无流动性且须追加保证金。这只是券商示例，不能据此认定后续实际参数。

## 8. 商品期权专项

**不买原油跨式，也不裸卖。** [Wind选档](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/options_quality/part-001.json)全样本456份，IV、Delta、Gamma分别有效365、385、385份。有成交366份，分别365、366、366份，成交未知0份，历史双边报价357份。覆盖不等于完整曲面或做市商持仓。

[SC2702美式期权，2027年1月13日到期](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/options_INE_SC/part-001.json)十档合约中八份有成交。对结算543.8，样本最近540认购、认沽成交436、137手，Wind IV 41.93%、42.48%，均值42.21%，比[同合约20日结算实现波动32.92%](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/market_state/part-011.json)高9.29个百分点。600购Δ0.2405、500沽Δ−0.2294，按本次保守的绝对Delta偏差≤0.02，沽端超限。购减沽IV为−1.61个百分点，只是邻档差，不报标准25Δ偏斜或期限斜率。

[原始零结算标记](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/field_quality/part-001.json)仍在，现版540两腿非零结算31.50、27.70，次日核验未到。收盘价28.90、23.75相加52.65元/桶，仅为参考。末次卖价29.00、24.10分属14:59:34及14:59:54，不能当同步成交。按收盘合计、不提前行权、到期立即对冲期货且未扣费，须低于487.35或高于592.65才盈利。小涨小跌仍可能亏；提前退出时横盘耗时、事件后降波都会伤害买方，升波可能缓冲，跳空则使卖方单侧损失扩大。即使到期涨至580，跨式每桶仍亏12.65元，跌至500也亏12.65元，若停在540则损失全部52.65元，均未含成本。缺可靠持有期退出价，不把隐波差当收益。单边期货省权利金，却承担方向与保证金风险。

## 9. 下一合法交易窗口风险地图

按[上期所时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)和[休市表](https://www.shfe.com.cn/services/calenderandholidays/holiday/)，15日20:59起集合撮合、21:00连续交易，原油和金银至16日02:30，归16日。前述夜盘与15日10时工业数据已在日收之前，不能再次当催化。外部检索未获得可靠数据将15时后海外变动与境内同月同步配对。运费与油价若同受航路扰动，不能假设可互相对冲。

欧线仅有日盘，16日08:59起集合撮合、09:00连续。21日15:05获知的运价，最早在22日同一窗口反应，若跳空则按第7章放弃。28日15:00期货先收，15:05才有末次指数，15:30后交割结算价不再调整。

## 10. 未来24小时／7天事件

- **15日晚至16日日盘**，复核新费率实际折让及停航替代承接。无新离港指数，把重复报价当作已知消息。
- **16日23:30**，[美国EIA周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)按美东周三10:30。若原油与汽油同步去库且SC近月升水继续扩大，削弱库存偏宽解释。只见美国去库不改国内方向。
- **20日至22日**，[马士基12月亚太更新](https://www.maersk.com/~/media_sc9/maersk/news/news/files/2026/asia-pacific-december-2026-en.pdf#page=4)计划20日上海AE3转苏伊士，须看实际开航，不能预记运力释放。21日15:05核X，22日按新价重算。把持续涨价与一次跳涨区分开，前者才可能显著突破第4章的一次调价情景。

## 11. 最终行动四行

A. 继续空仓，欧线近月在一次涨价情景下留给成本和时差的空间太小。  
B. EC2612只在21日离港价和22日新价同时满足第7章约束后重估，超价即撤。  
C. 16日晚看美国油品库存，20日核欧洲航次。  
D. 回避用EC2701替代近月交割交易，也不为原油单一事件追买跨式。
