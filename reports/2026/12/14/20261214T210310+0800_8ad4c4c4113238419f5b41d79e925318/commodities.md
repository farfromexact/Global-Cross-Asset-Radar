# 商品雷达｜欧线提价要有多少落到离港结算

北京时间 2026-12-14 20:40 截点，行情取 China-Commodities-Engine 提交 [fc6079cf0f6858b3ae165259a50b0b01cf962d8c](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/manifest.json)，外部资料于当晚 20:42–20:53 回查，仅使用截点前可见内容。以下时间均为北京时间，另注者除外。

## 1. 一句话结论

**继续空仓。** [欧线首期涨10.1%](https://www.sse.net.cn/index/scfisTrace)，按此前的[EC2612收盘价](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-004.json)反推，余两期均值还要高出首期22.8%。12月21日定盘至少3100点、次日不高于2850点才复核做多，任一落空即取消。

## 2. 数据质量与覆盖数表

同月走势和移仓可以分辨，低成交月份的收盘价只能用来反推门槛。

|资料|覆盖与判断边界|
|---|---|
|日盘与历史|[12月14日15:00日终](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/report/part-001.json)，[16:03汇总](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-001.json)，[16:09筛查](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/radar_screen.json)。77品种806份合约，按[11日原表](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/snapshots/2026-12-11.json)逐一配对，无新增、退出或缺仓。主力有成交72个。历史采用[11月17日至12月14日20个交易日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-001.json)同一合约，五日以[12月7日](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/snapshots/2026-12-07.json)为基期。|
|夜盘|[Wind五分钟线](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-001.json)于12日08:46汇总，11日晚至12日凌晨归14日。526合约有成交末值，280无有效成交线，主力有末值55个。非交易所最终收盘，不能推断夜盘持仓方向。|
|商品期权|[14日16:04样本](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_quality/part-001.json)覆盖申报的64个品种、458份合约。IV、Delta、Gamma分别有效359/458、446/458、446/458，有成交的361份中分别359/361、361/361、361/361。零成交97，成交量未知0。历史双边报价420份，未覆盖完整链条。|
|修订与合约条件|[字段复核](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/field_quality/part-001.json)显示14日期货806份结算尚待后续昨结验证，11日期货核对无冲突。11日商品期权19份对本日昨结不符，隔离跨日比较。14日有成交却缺IV的为[燃油FU2701P5000](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_SHFE_FU/part-001.json)和[钯PD2702-P-220](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_GFEX_PD/part-001.json)。[合约目录](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/contract_meta/part-001.json)能核到期，乘数、保证金和限板另查。|
|独立产业资料|运价取12日货代访谈及14日盘后航交所数据，铜库存取14日14:38发布的调研，海外油价最晚用14日18:35的盘中观测。时间与地点各异，均不作同步套利依据。|

## 3. 商品仪表盘

能源化工跌势最广，结算口径放大了部分跌幅。[逐月配对及夜盘基准](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/commodity_context.json)显示，77个主力收盘对前收为24涨、48跌、5平，结算对昨结为13涨、56跌、8平，严格反号16/77，另有8个涉及零值。主力与各月总持仓变化反号26/77，另5个两者均零。两组均无缺值。去掉零成交主力，反号分别为16/72和26/72。

下表为14日主力。收、结对应各自前值，五日为结算变化，均为%。价格除原油元/桶、白银元/千克、欧线点外为元/吨。持仓为主力和同品种全部可比月份的日变化，单位手。合约链接给出期货原始行，五日链接给出同合约窗口。

|板块与品种|合约|收盘|收/前收|结/昨结|五日|主力 / 总持仓变化|
|---|---|---:|---:|---:|---:|---:|
|能源·原油|[SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-005.json)|546.4|−2.11|−5.02|[−6.84](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-012.json)|+6306 / +4759|
|化工·甲醇|[MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-009.json)|3002|−4.67|−4.73|[−0.23](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-002.json)|+91990 / −46762|
|对二甲苯|[PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-009.json)|7744|−2.71|−4.89|[−3.67](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-003.json)|+33349 / +30028|
|精对苯二甲酸|[TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-011.json)|5660|−2.85|−4.19|[−2.02](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-005.json)|+8574 / −84468|
|乙二醇|[EG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-006.json)|4671|−4.30|−4.79|[−5.57](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-007.json)|+27549 / +27685|
|黑色·铁矿石|[I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-006.json)|619|−2.29|−2.04|[−3.84](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-007.json)|+52682 / +61436|
|螺纹钢|[RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-003.json)|2938|−1.04|−1.07|[−2.80](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-014.json)|+140823 / +108893|
|金属·铜|[CU2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-002.json)|91020|−1.26|−1.27|[−1.87](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-013.json)|+4242 / +24960|
|白银|[AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-001.json)|10227|+0.27|−2.62|[−4.59](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-012.json)|−6930 / −2486|
|新能源·碳酸锂|[LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-011.json)|85060|+1.60|+4.28|[+1.31](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-010.json)|+4541 / −18377|
|多晶硅|[PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-011.json)|32330|+2.37|+2.84|[+3.45](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-010.json)|+2483 / −104|
|农产品·玉米|[C2703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-005.json)|2160|+0.98|+0.51|[−0.14](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-006.json)|−10078 / −96098|
|豆粕|[M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-007.json)|2877|−0.66|−0.82|[−0.07](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-008.json)|+83041 / +65574|
|苹果|[AP705](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-008.json)|4949|+2.74|+2.16|[−1.66](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-001.json)|−17433 / −23361|
|航运·集运欧线|[EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-004.json)|3609|−0.74|+1.69|[+8.74](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-011.json)|−1182 / −97|

按[原行业分类](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/radar_screen.json)，能化26个中22个跌，扣除归在其中的欧线仍有21/25跌，黑色建材9/10跌。甲醇1月减143588手，足以解释3月增仓而该品种总持仓下降。五个换主力品种中，[乙二醇原主力EG2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-006.json)减25715手，2703与2704还分别增12633、9757手。其余原主力SA701、JM2701、V2701、NI2701分别减46163、27640、58321、1111手，[新主力及各月变化](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/commodity_context.json)没有给出买卖方身份。

从11日前收拆到最后有成交五分钟线，再到14日收盘，[原油](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-020.json)558.2→547.6（12日02:30）→546.4，两段−10.6、−1.2，夜盘对前收−1.90%、对前结−4.52%。[白银](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-001.json)10199→10339（同刻）→10227，先增140再减112，夜盘对前收+1.37%、对前结−2.16%，收盘仍略涨。[甲醇](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-012.json)3149→3057（11日23:00）→3002，两段都跌。[铁矿](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-009.json)633.5→635.5（同刻）→619，主要跌幅发生在夜盘之后。55个主力末值中17个对前收、前结方向相反，另1个对前收持平。

## 4. 当前供需与合约定价的分歧

**12月欧线需要两周内再涨一轮，船公司宣布涨价只解决了第一步。** [上期能源2026年7月25日交割细则第216至220条](https://www.shfe.com.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)规定末三个发布值等权平均现金交割。[合约目录EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/contract_meta/part-005.json)末日为12月28日，按[航交所2025年12月5日日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)取14、21、28日。[航交所2026年6月第5版规则](https://www.sse.net.cn/cninfo/notice/index/202606/P020260618663282893229.pdf#page=5)采前周一至周日实际离港结算价，[例行发布时间](https://www.sse.net.cn/cninfo/notice/index/202606/P020260618663282893229.pdf#page=9)为周一15:05。[12月14日航交所历史表](https://www.sse.net.cn/index/scfisTrace)欧洲航线由2268.80升至2497.00点，[东方财富当日15:08转航交所](https://qhweb.eastmoney.com/news/202612143954648235.html)及[新华财经当日快讯](https://www.cnfin.com/kx/detail/20261214/4508584_1.html)确认涨10.1%。实际首发秒点未核，15:00前无法据此成交。

[EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-004.json)前收2887.5、今收2876，昨结2878、今结2881，收跌0.40%、结涨0.10%，持仓1134手、减23，同品种合计减97。记后两期为X、Y，按收盘反推 **X＋Y＝3×2876−2497＝6131**，均值3065.5，比首期高22.77%。按结算门槛3073。即使未来每周重复10.1%的环比涨幅，三期均值仅2757.7，低于收盘118.3点。若X只有2800，Y要3331。这里计算的是交割保本，未扣费，也未假定期货代表无偏预测。

反对做空的关键在生效日。[马士基11月19日公告](https://www.maersk.com/news/articles/2026/11/19/rate-increase-far-east-to-north-europe-mediterranean)从12月14日起提价，首次可能反映于21日的X，假如船舶延至21日后才开，则顺延至Y或更晚。[12月10日另一函](https://www.maersk.com/news/articles/2026/12/10/far-east-to-north-europe-mediterranean)从1月4日生效，无法进入本月三个样本。[赫伯罗特11月船期通知](https://www.hapag-lloyd.com/en/services-information/news/2026/11/shipping-from-far-east-to-north-europe--here-s-a-schedule-update1.html)列出15日上海NE3停航，也列出当日NE1替代，不能把整船当作净减运力。

能落实多少？[华泰期货12月9日航运日报公开转载](https://www.nxny.com/report/view_6550334.html)记录马士基第50周报价3600美元/大箱，第51、52周分项报价4300、4510，正文另列4200、4500，取两组检验。[财联社12月12日采访运去哪](https://fund.eastmoney.com/a/202612123954233532.html)给出的中旬实际成交约4500美元/大箱，另引上海至鹿特丹最低报4606。成交、船公司开价与多港多箱型结算各有口径。

只把首期2497与第50周3600作比例情景。若指数与同船司报价同比例变动，两组报价对应交割约2869、2844，前者距收盘仅7点。若两周都能实现4500，涨幅25%，按首期等比例外推每期3121.25，交割2913.2。要覆盖2876，至少要把这25%涨幅传入指数的91.1%，算入12点成本要传入约94%。只传八成则交割约2830。**价格已经要求提价大体兑现。** 最脆弱的是用单船司开价代表上周成交基数，故只等实测X，不能拿美元报价直接换指数。

## 5. 产业链图

**欧线运力 → 离港价格 → 交割。** 短期停航可能强化提价，延航却可把高价货推到12月27日之后。近月有三期硬约束，1月仍暴露于新调价和春节前出货。[EC2701减1182、EC2703增1070](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/commodity_context.json)，[1月减3月收盘差](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-004.json)1431.5点。即使12月涨价兑现，1月提前出货也可能挤压3月需求，不能只看价差大就买3月卖1月。

**原油 → PX → PTA。** 原料跌价没有给加工端留下同样多的空间。用[长江期货2023年12月18日第9页单耗](https://www.cjfco.com.cn/ueditor/jsp/upload/file/20231218/1702892103964042257.pdf#page=9)估算每吨PTA的盘面原料差。3月[TA703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-011.json)减0.655倍[PX703](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-009.json)，结算由5964−0.655×8174＝610.03升至622.03，扩大12元。换[前收](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/snapshots/2026-12-11.json)5826与7960、11日23:00的[5714](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-024.json)与[7758](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-018.json)、14日收盘5660与7744，差值却为612.20→632.51→587.68元。日盘回吐44.83元。1至5月逐月配对，收盘差全部缩小。3月盘面只能覆盖587.68元其他同口径成本，若PX不动，PTA至少反弹24.52元才恢复前收差。若PX反弹100元，PTA须涨90.02元才够。[14日Wind品种仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-019.json)中PTA从15915降到15255，PX两日均零，均保留供应商原生单位，未从交易所确认吨数。近端可交货减少可支撑PTA，须见现货加工差与远月同向回升才考虑利润修复，外部检索未获得可靠数据确认同期可比厂价与全成本。

**铜冶炼 → 区域库存 → 近月交割。** [Mysteel 14日14:38发布，经东方财富转载](https://qhweb.eastmoney.com/news/202612143954634324.html)显示全国电解铜现货库存6.65万吨，较7日多0.41，上海反降0.47，江苏增0.99。剔除江苏，其余合计减0.58万吨。同期[Wind铜仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-019.json)11日至14日从11280升至23195，增加11915原生单位，不能和社会库存相加。[CU2612减CU2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-002.json)收盘差由3630收至2930元，1月减2月仍有2490元。[12月合约15日到期](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/contract_meta/part-002.json)，集中交仓压低临月溢价与全国需求走弱均能解释近月走软。只有交割后上海也累库、1月溢价同步收窄，才更支持后者。地方紧张消退能降低下游接货成本，直接追空远月未必受益。

**矿石 → 高炉 → 螺纹。** 矿价跌幅超过成材，吨钢原料压力可能缓和。[Wind仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-019.json)铁矿4800→5100、螺纹47558→49058，均为11日至14日各自原生单位。供给到港集中与钢厂减产都可压矿，若地产开工仍弱且螺纹继续累库，成本节约容易让给买方。先等钢厂实际消耗与成材去库同向，不用矿、钢两个价格直接推钢厂净利。锂盐则见[仓单13098→13328](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-019.json)与5月涨价并存，叠加全月减仓，等连续去库再认短缺。

## 6. 统一机会榜

最值得跟踪的是12月欧线，当前赔率仍不足以用真实资金验证。

|方案及参考时点|持有窗口|逻辑 /25|赔率 /25|催化 /20|价格 /15|拥挤 /15|总分与行动|
|---|---|---:|---:|---:|---:|---:|---|
|买1手[EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-004.json)，14日收2876点|确认后最早22日至28日现金交割|18|10|17|8|5|58，观察，现价放弃|

分数只评2876，未把更低的条件价计入。供需层有实测离港运价与货代成交支持提价，二者合算一层。期限结构把兑现期限限定在两周内，却已经计入大部分涨幅。单船司映射不稳，逻辑扣7，中性净利太小，赔率扣15，定盘日期明确但可能延船，催化扣3，价格缺缓冲扣7。成交仅109手，[上期所11月24日公布的12月做市名单](https://www.shfe.com.cn/services/trading/marketmaker/202611/t20261124_834194.html)仅含欧线1、3、4月，拥挤与流动性扣10。价格、期权和外盘均无独立看多确认，遵守单层59分上限。

## 7. 交易卡｜集运欧线 12 月合约

### EC2612多头｜只在强定盘与低期价同时出现时重估

上涨兑现与成交价便宜需要同时满足，最常见的障碍是定盘越强，低价越难买到。[上期能源2026年2月10日合约文本](https://www.shfe.com.cn/regulation/ineregulation/businessmethods/others/202308/t20230811_800624.html)列每点50元、最小变动0.5点。下列为一手、人民币、无汇兑和展期的条件测算。交割均价按算术值估计，报价最小变动不直接套用到指数或交割均价。

|环节|可核条件|
|---|---|
|确认|12月21日15:05后核对航交所欧线X，至少3100点，相当于上文4500美元情景中约97%的涨幅传入。未达到或延发、修订后不足即取消。|
|价格与时限|仅22日连续竞价，最早09:00，核可成交卖价不超过2850点且有1手深度。再核实际限板、保证金、费用与持至现金交割资格。无报价、单边封板、成本超标、出现可核的末周集中延船或当日未成交，均放弃。当前信号尚未到期。|
|退出|按28日现金交割计，不设必须依赖成交的盘中止损。中性目标2899，乐观2999，不利情景2799。末日15:30后交割价不调整，末期未按时发布时，能源中心可按规则另定。若已持仓后指数改规、无法正常发布或资格有变，尝试首个可交易时点退出，按实价重算。以提前跌至2750可平作压力，2850入场净亏5600元，此后不再计交割收益。|

预算单手全程8至12点，以12点即600元扣算，其中交易与交割费用预算3点、买卖价差及滑点压力8点、资金成本1点，按6.56万元、年化约4%、6天约43元。按[九期网12月11日更新的EC2612开仓费率](https://www.9qihuo.com/shouxufei/ec)万分之六估算，2850点一手开仓约85.50元。[上期能源2023年8月17日通知](https://www.zjlnqh.com/index.php?s=news&c=show&id=9706)列交割金额万分之零点二，按2899约2.90元，[2025年12月23日减免通知](https://www.hicend.com/Pc/CustomerService/jygg/14530)排除欧线。以上为费率参照，交易费、交割费及经纪加收费合计超过150元即重算。实际成交后仍留摩擦压力，不能视作确定会发生的交割滑点。

设X恰为3100，Y以持平为中性，上下300点约一成，接近首期单周变化幅度。以12月28日交割为目标和时间退出，净额＝50×〔(2497＋X＋Y)/3−成交价−12〕。

|末期Y|交割点位|按2876参考净额|按2850条件价净额|
|---|---:|---:|---:|
|3400，继续提涨|2999|+5550|+6850|
|3100，维持第二期|2899|+550|+1850|
|2800，延船或折价|2799|−4450|−3150|

参考价需要Y至少3067才保本，条件价为2989。在2850买入，按中性目标与不利情景比较，净盈亏比仅0.59，二态保本胜率63%，按2876参考则为0.12和89%。只有Y再涨9.68%到3400，比较两端时，2876与2850的净盈亏比才分别为1.25与2.17，二态保本胜率44.5%与31.5%。没有证据证明真实胜率过线。若Y退回2497，2850买入亏8200元，2800只是用于比较的下行情景，实际损失可能更大。即使末期仍较首期上涨，若回到2950，条件单也亏650元。若X未确认便假设按2876买，随后两周都只延续10.1%增速，按相同12点成本净亏约6516元。

**联立边界。** 以乐观与不利两端净盈亏比至少2作为观察门槛，X＝3100时可付至(2999＋2×2799)/3−12＝2853.67，向下留至2850。X再升每30点，两端交割各抬10点，仍不抬限价。固定2876不动时，2850这一独立约束永远不能满足。即使X刚达标，也需要市场把末期压到2953点或更低才有机会，可能来自临月卖盘，也可能对应真实需求转弱。若摩擦升至20点，上限降到2845.67，2850的净盈亏比只剩1.82，原候选取消。固定X＝3100、下行情景Y＝2800，2850买入要盈亏比达2，乐观情景的Y至少3367。按中性目标Y＝3100要求盈亏比达1，限价2837，要求达到2倍，连续上限2820.33，按0.5点向下取2820。因此2850只触发重估，仍不建议开仓。

**保证金与尾部。** [兴证期货11月27日结算表](https://www.xzfutures.com/article/10126882/index.html)列16日、23日结算起交易所保证金比例为22%、30%，分别对应末日前第七、第二个交易日（17日、24日）开市前已换档，按2850静态名义142500元，需31350、42750元，相差11400元。该公司客户例为38%、46%，对应54150、65550元。交易所合约常规参数不能代替临时调整，[迈科期货12月14日通知](https://www.mkqh.com/front/serviceinfo/38799)列15日EC2612幅度20%，不能外推至入场日。若以2850为冲击起算、连续按20%下移，一次、两次含成本权益压力约29100、51900元。实际按前结及届时规则变化，可能追加保证金，现金交割也不能消除中间强平风险。

**替代。** 同为一手、同在22日至28日，[EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/futures/part-004.json)成交15454手，流动性较好，却没有12月定盘收敛约束。按14日收3609、假设全程10点费用，28日若报3750、3609、3450，分别净赚6550、亏500、亏8450元。上下约4%参照[该月20日年化波动34%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-011.json)折算四个交易日约4.3%。12月兑现而1月运力恢复时仍会亏损。未来买价未知，不用今天的价格锁定收益。空仓同窗损益零，既不承担临月流动性，也不承担1月提价失败，现阶段优先。

## 8. 商品期权专项

原油买跨式需要价格大幅偏离，单靠海外反弹不足以支付时间价值。欧线没有本批对应期权，原油也无法对冲指定航次的延误。

[14日SC2702期权10份原始记录](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/options_INE_SC/part-001.json)只覆盖2027年1月13日一个到期日。以标的结算544.7选样本最近执行价540，[上期能源2021版手册第9页](https://www.shfe.com.cn/content/2021_sc_options/Handbook.pdf#page=9)为美式，每手1000桶。C540与P540成交233、181手，持仓147、204手，Wind IV为43.12%、42.88%，局部均值43.00%，高于[标的同合约20日结算收益年化实际波动35.37%](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/market_state/part-012.json)。C600的Delta为+0.2531，P510为−0.2741，按距绝对0.25不超过0.02，后者超界。两者IV相减43.62%−43.73%＝−0.11个百分点，仅作邻近比较，不报标准25Δ风险逆转、期限结构或做市商持仓。

买入各一手的收盘价30.80＋24.25＝55.05元/桶，结算合计63.35。末次卖价分别32.85和25.30，记录差14.5秒，不能当作同步成交。为测试持有一周，用零利率Black-76近似美式期货期权，按实际天数/365，30天收盘组合对标的546.4反解共同波动44.14%，结算组合对544.7反解约51.02%。两者与供应商值不同，分开使用。忽略提前行权和曲面变化，21日余23天，按收盘组合加假设4元/桶全程摩擦重估。

|21日标的元/桶|波动降至35%|约持平44%|升至53%|
|---|---:|---:|---:|
|490|−2.92|+2.78|+9.50|
|546.4|−20.64|−10.93|−1.21|
|600|+6.57|+12.37|+19.39|

表内为每桶净损益，每组乘1000。跌至490但事件后隐波回落仍亏，若成本再多4元，490与44%的小赚也转亏。另看持至到期，按同一支出假设，净额每桶为标的与540的绝对差减59.05，保本480.95及599.05，行权后期货另有保证金风险。没有证据支持一周内持续大幅波动，放弃买跨，供应冲击跳空可令裸卖损失远超权利金，也不卖。只押方向的期货没有时间耗损，但当前油价方向也缺少独立确认。

## 9. 下一合法交易窗口风险地图

**今晚能重估油价，欧线只能等明早。** 按[上期所2026年休市安排](https://www.shfe.com.cn/services/calenderandholidays/holiday/)与[交易时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)，11日晚已纳入14日交易日。今晚20:55开始夜盘集合竞价申报，21:00进入15日连续交易，原油、金银至次日02:30。按[郑商所2023年9月8日通知](https://www.czce.com.cn/cn/rootfiles/2023/10/18/1697226838884489-1697226838904727.pdf#page=48)及[广州金控期货时段表](https://www.gzjkqh.com/col14/list)，PX、PTA等到23:00。[EC无夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/fc6079cf0f6858b3ae165259a50b0b01cf962d8c/data/chat/night/part-007.json)，15日08:55起集合竞价，09:00起连续交易。盘后首期定盘或引发跳空，不能假设以14日价格入场。

[美联社12月14日报道](https://apnews.com/article/stocks-markets-rates-ai-oil-12f8d875dd55c856d37575647ac9437c)上周五布伦特跌6%至84.77美元/桶，国内14日交易已具备吸收条件。[路透14日伦敦稿](https://new.streetinsider.com/Commodities/Oil+rebounds+from+4-month+lows+on+continued+attacks+in+Middle+East/27468835.html)在18:35记录布伦特85.95、WTI 78.24美元/桶，均反弹。截点伦敦冬令时12:40，距[ICE布伦特常规收市23:00](https://www.ice.com/products/219/Brent-Crude-Futures)还有10小时20分。盘中涨幅含中国收市前部分，合约、品级、汇率与运费未配对，不据此推境内外价差。若海运受阻，油和运费可能同涨，欧线实际离港又可能延迟，油、聚酯和运价头寸不能简单相互抵消。

## 10. 未来24小时／7天事件

决定欧线是否进入下一步的是21日实际离港结算，此前的数据只能改变对提价兑现程度的预期。

|北京时间|新证据与改判方向|
|---|---|
|12月15日上海船期、10:00国内数据|核赫伯罗特替代船实际离港，若能接走原航次货量，减舱对运价的支持变弱。[国家统计局2025年12月25日日程](https://www.stats.gov.cn/xw/tjxw/tzgg/202512/t20251224_1962137.html)计划公布11月工业与地产数据。若生产回升而地产仍弱，更警惕钢材累库。铜12月合约当日到期，交割后再验区域紧张。|
|16日结算及23:30|欧线近月保证金按第7章复核。[美国EIA周报日程](https://www.eia.gov/petroleum/supply/weekly/schedule.php)为周三美东10:30，[美国NIST 2026年2月9日更新](https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst)确认已退出夏令时。若商业原油与成品油同时去库，比单纯原油因炼厂提负而减少更能反驳需求偏弱。|
|17日21:30|按[美国农业部出口销售常规日程](https://apps.fas.usda.gov/info/factsheets/expsls.pdf#page=2)观察大豆、玉米销售。若对华净销售和装船同步放量，再看国内豆粕库存能否下降，单周签约不等于已到港。|
|至20日24:00、21日15:05|天气或港口拥堵若把高价航次推迟到下周，X会偏弱，若低价航次推迟，X反可虚高。核实际开航分布，再按第7章判断，21日收盘不能使用盘后公布值成交。|

## 11. 最终行动四行

A. 继续空仓，欧线首期上涨仍不足以覆盖余下两期的提价门槛。  
B. 只等第7章EC2612多头，21日X至少3100且22日买价不高于2850才重估，成本或交割约束不符即取消。  
C. 15日看上海替代航次与铜交割，16日看美国油品库存，21日以欧线实际定盘作决定。  
D. 回避直接追多EC2701、依据结算差追多PTA加工利润及裸卖原油波动，三者分别暴露于跨月错配、收盘反转和跳空。
