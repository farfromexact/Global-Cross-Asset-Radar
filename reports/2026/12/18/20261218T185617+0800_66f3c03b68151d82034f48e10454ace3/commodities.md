# 商品 Radar｜欧线提价要兑现多少，12 月合约才值 2842 点？

北京时间信息截点为 2026-12-18 18:38。使用 [China-Commodities-Engine 固定快照](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/radar_manifest.json) `3a2c5cedeecb7b46132f279407d222cee06b2ffb`。公开资料主要于当日 18:40–18:52 回查，只用截点前已发布的信息。全文时间均为北京时间，境外日期按发布地标注。

## 1. 一句话结论

**继续空仓。** 欧线提价可能滞后兑现。21 日[结算运价指数](https://www.sse.net.cn/index/scfisTrace)不高于 2700，且 22 日 [EC2612](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-004.json) 可卖至少 2841.5 点，才按第 7 章重估空单，否则取消。

## 2. 数据质量与覆盖数表

**日终价格能比较强弱，最后成交不保证可以反手卖出。** 本篇对同一合约分别比较收盘和结算，持仓用相邻两日的共同月份。

|范围|有效证据|边界|
|---|---|---|
|[全品种初筛](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/radar_screen.json)与[同合约明细](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/commodity_context.json)|12 月 18 日 15:00 日终，18:27 汇编。五所 77 个品种，含欧线、贵金属及新能源材料；[17 日](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/snapshots/2026-12-17.json)与[18 日](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/index.json)各 806 个合约全部配对，无新增、退出或持仓缺项|72 个主力有成交，粳稻、普麦、早籼稻、强麦、动力煤成交为零。71 组有效近次月，液化气更换曲线配对|
|[结算核查](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/field_quality/part-001.json)与[历史窗口](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-001.json)|18 日 18:04 生成期货快照，17 日 806 个结算均与当日同合约昨结相符；主力按固定月回看 11 月 23 日至 12 月 18 日|当日结算尚无下一日反核，未发现当日缺值或零值修订。交易所逐笔未独立核齐，使用 Wind 日线|
|[夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/night/part-001.json)|17 日晚至 18 日凌晨，归 18 日，18:17 汇编。529 个合约有成交，另 277 个无夜间成交记录；主力有 55 个末值|取有成交的已完成五分钟线末值，非交易所正式收盘。夜间持仓未知|
|[商品期权](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/options_quality/part-001.json)|18 日 18:06，64 个品种、450 个不同合约；逐份核过[样本目录](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/options_index/index.json)对应记录，62 个品种有成交|仅采样行权价，不能推断全链仓位；详见第 8 章|

外部资料单列使用。周度离港结算、船公司费率及单港即期报价各有自己的采样期。缺少可核的逐票舱单或同刻可交割现货时，不把价格映射写成套利收益。

## 3. 商品仪表盘

**结算涨幅高估了从昨收持有到今收能获得的回报。** 全表 77 项，收对收涨／跌／平为 29／43／5，结对结为 55／15／7。26 项严格反号，全是结涨收跌，44 项同向、7 项至少一项为零、无缺失；限非零配对即 26/70。有色与贵金属 14 项从结算 12 涨缩到收盘 2 涨，能源化工按仓库归类含欧线，26 项从 24 涨缩到 14 涨。

表中品种链接为 18 日对应合约，月份链接为同月历史。收／结为 15:00 日线两价，日变分列对 17 日前收／前结，五日为结算对 11 日，均为百分比。持仓变化为主力／所有可比月份，单位手。价格除欧线为点、原油为元/桶、白银为元/千克，其余为元/吨。

|板块与品种|合约|收／结|日收%／日结%|五日结%|持仓变化|
|---|---|---:|---:|---:|---:|
|航运·[欧线](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-004.json)|[EC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-011.json)|3840／3777.5|+2.69／+1.76|+6.66|−168／+1183|
|能源·[原油](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-005.json)|[SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-011.json)|582.4／581.7|+0.54／+3.39|+1.43|−662／−450|
|能源·[液化气](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-007.json)|[PG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-009.json)|5916／5882|+2.05／+4.83|+3.90|+3842／−2629|
|化工·[乙二醇](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-006.json)|[EG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-007.json)|4951／5009|−1.57／+1.77|+0.80|+64483／+12627|
|黑色·[焦煤](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-006.json)|[JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-007.json)|1362／1377.5|−3.37／−1.50|+2.84|−3270／−34620|
|黑色·[焦炭](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-006.json)|[J2705](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-007.json)|1973／2000.5|−3.19／−1.33|+2.28|+267／−11011|
|钢材·[螺纹](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-003.json)|[RB2705](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-014.json)|2947／2959|−0.67／−0.24|−0.77|+66886／+54807|
|金属·[铜](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-002.json)|[CU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-013.json)|90880／91160|−0.37／+1.58|+0.31|+1875／−7189|
|金属·[白银](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-001.json)|[AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-012.json)|10216／10351|−1.28／+2.60|−2.04|−822／+1894|
|材料·[碳酸锂](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-011.json)|[LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-010.json)|91500／91780|+0.73／+1.71|+12.86|+3919／−1314|
|材料·[多晶硅](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-011.json)|[PS2704](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-010.json)|35400／34520|+4.73／+2.18|+10.25|+4778／−388|
|油粕·[豆粕](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-007.json)|[M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-008.json)|2902／2896|+1.54／+1.69|−0.79|−35900／−119349|
|油粕·[菜油](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-009.json)|[OI705](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-002.json)|9195／9262|−0.35／+0.60|−2.36|+5201／−14569|
|养殖·[生猪](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-007.json)|[LH2703](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-008.json)|8655／8725|−1.37／−0.34|−3.27|+10934／+14744|

[逐月明细](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/commodity_context.json)显示，主力和所有可比月份持仓变化严格反号 28/77，44 同向、5 同为零、无缺失，剔零为 28/72。换月三项的原主力 CU2701、J2701、OI703 各减 10744、11228、11897 手。新主力均增仓，全月份均减仓。全市场 44 个主力增仓，汇总各月仅 26 个品种增仓，无法据此区分新多和新空。

**夜间走强，白天回吐更普遍。** 55 个夜盘末值对前收 35 涨 20 跌，对前结 42 涨 13 跌；从夜末到日收 10 涨、44 跌、1 平。20 项从夜末高于前收变为日收低于前收，另有 4 项反向翻转。以下两段为价格增量，末值时间 23:00 在 17 日，凌晨在 18 日。

|合约|前收→夜末→日收|两段增量|夜末时刻|夜末对前收／前结|
|---|---|---:|---|---:|
|[SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/night/part-020.json)|579.3→582.8→582.4|+3.5／−0.4|02:30|+0.60%／+3.59%|
|[PG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/night/part-015.json)|5797→5868→5916|+71／+48|23:00|+1.22%／+4.58%|
|[CU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/night/part-006.json)|91220→91610→90880|+390／−730|01:00|+0.43%／+2.08%|
|[AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/night/part-001.json)|10348→10457→10216|+109／−241|02:30|+1.05%／+3.65%|
|[JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/night/part-010.json)|1409.5→1389→1362|−20.5／−27|23:00|−1.45%／−0.68%|
|[M2705](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/night/part-012.json)|2858→2877→2902|+19／+25|23:00|+0.66%／+1.02%|

## 4. 当前供需与合约定价的分歧

**欧线 12 月已经计入接近整轮提价。要做空，还得证明落地速度慢到能覆盖买卖成本。**

[EC2612 日线](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-004.json)收 2842、结 2830，分别较[前收 2827、前结 2823](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/snapshots/2026-12-17.json)涨 0.53%、0.25%。成交仅 76 手，持仓 1009 手，减少 24 手。主力 EC2701 收 3840，较 12 月高 998 点，两个结算价则差 947.5 点。[七个月份](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/commodity_context.json)增仓 1183 手主要来自 EC2703 与 EC2704，分别增 864、491 手；EC2703 收 2525，对前收涨 8.35%，跨春节的价格也在跳涨，不能只看 1 月。

[上期能源 2026-05-11 标准合约](https://www.shfe.cn/products/futures/index_f/ec_f/standard_ec_f/202605/t20260511_831624.html)及[6 月 18 日《80 问》第 56–58 题](https://www.shfe.com.cn/products/futures/index_f/ec_f/manual/202511/P020251118364288519657.pdf#page=36)规定，日结按成交量加权，现金交割按最后交易日与此前两次发布的 SCFIS 欧线算术平均。[合约日期](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/contract_meta/part-005.json)和[上海航交所 2025-12-05 公告](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)对应 12 月 14、21、28 日。已知[14 日 2497.00 点](https://www.sse.net.cn/index/scfisTrace)，后两次记为 X、Y。按收盘倒推，(3×2842−2497)/2＝**3014.5**，比首期高 20.72%；按结算则要 2996.5。若总成本为 12 点，按收盘做空需后两期均值低于 2996.5，做多要超过 3032.5。中间 36 点均值区间两边都不合算。

**已公布涨价的传导速度，比涨幅本身更重要。** [上海航运交易研究所（筹）6 月 18 日 V5.0 规则](https://www.sse.net.cn/files/pdf/buildingRule.pdf#page=9)取上周一至周日实际离港航班的成交结算，周一 00:00–13:00 采集、15:05 发布。X 对应 14–20 日，Y 对应 21–27 日。[MSC 11 月 11 日](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-nwc-mediterranean-and-black-sea)与[11 月 25 日](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-north-europe-mediterranean-and-black-sea)公布远东至北欧 20／40 尺费率从 3220／4600 提至 3920／5600 美元，15 日起两种箱型均涨 21.74%。部分附加费另计。

若整轮同幅上涨立即覆盖两周，收盘要求兑现公告涨幅的 95.3%。若用每日等货量、按离港日执行的简化情景，X 只覆盖 6/7，Y 覆盖整周，要求兑现率升至 **102.7%**。即使兑现 100%，X、Y 约为 2962、3040，交割均值 2833.04，2842 做空毛利 8.96 点，扣 12 点后每手仍损约 152 元。若两周全覆盖，交割升至 2858.88，空头每手损约 1444 元。天数仅作敏感性分析，实际按箱型、提单、货量及适用计费日入样。

用两组独立观测约束这一推演。

- [12 月 12 日航运市场周报转载](https://finance.sina.com.cn/roll/2026-12-12/doc-inkcvtyv5949457.shtml)所列 11 日欧洲 20／40 尺订舱价周涨 13.2%／15.9%。按[上海航交所 2 月 5 日公布的 25%／75% 权重](https://www.sse.net.cn/cninfo/notice/index/202602/t20260205_1413378.jsp)粗加权约 15.23%。对应离港周的 SCFIS 从 2268.80 涨到 2497.00，仅涨 10.06%，涨幅比约 66%。这只是一周异口径对照，未兑部分有可能延至本周，不能固定套用 66%。
- [Drewry 12 月 17 日](https://www.drewry.co.uk/supply-chain-advisors/world-container-index-assessed-by-drewry)上海至鹿特丹 40 尺现货已周涨 15% 至 4869 美元，亚欧及地中海下周预告停航从 3 班减到 1 班。运力回补支持放缓，提前出货和拥堵支持补涨。[马士基 11 月 25 日修订](https://www.maersk.com/news/articles/2026/11/25/revise-peak-season-surcharge-far-east-asia-north-europe)把北欧旺季费计价起点设在 12 月 14 日，不能给不同船公司统一套 15 日。三类美元报价均不直接换算成指数点。

**换成 1 月更容易成交，承担的是另一段运价。** 3840 较 12 月收盘高 35.12%，剔除已确定的低定盘，较余两期隐含均值只高 27.38%。若 X＝2800，Y＝3229 正好让 12 月按旧收盘毛保本，1 月只需再涨 18.92%。[MSC 12 月 16 日](https://www.msc.com/en/newsroom/customer-advisories/2026/december/price-announcement-trade-from-far-east-to-nwc-mediterranean-and-black-sea)报 1 月 1–14 日 4900／7000 美元，均再涨 25%；[达飞 12 月 15 日](https://www.cma-cgm.com/news/5737/fak-rates-from-asia-to-north-europe)也报 1 月起 40 尺 7000 美元。但[12 月 8 日公布的日历](https://www.sse.net.cn/cninfo/notice/index/202612/t20261208_1481069.jsp)将 1 月三次定盘排在 11、18、25 日，对应 4–24 日离港。若仅 MSC 已明确的 11 天涨 25%，其后回到 3229，等货量均值仅 3652；若维持三周则达 4036。**1 月空单押注的是涨价不能延续，12 月指数够低无法替它作证。**

## 5. 产业链图

**欧线以外，最值得跟踪的是锂盐去库由谁推动。** 以下仓单取 [Wind 品种级仓单原件](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/futures/part-018.json) 17→18 日原生单位，未逐项取得交易所同日确认；只做同品种变化，不与吨数相加。

- **锂矿→锂盐→电池。** [SMM 17 日 16:27](https://news.smm.cn/news/RFKFVDAQ6QDHPEVCKPHJDB2Z75BE2F2AZU3F6EI)电池级现货 90600 元/吨，较 11 日涨 5000；周产量降 3.8%，总库存降 2.4%，盐厂减产、贸易商年末压库，材料厂采购仍谨慎。[国家统计局 15 日](https://www.stats.gov.cn/sj/sjjd/202612/t20261215_1966090.html)公布 11 月汽车动力、储能锂电池产量同比增 36.0% 和 31.6%，只能支持中期消耗。LC 仓单 9992→9902，1 月比 5 月结算高 1000 元/吨；5 月五日已涨 12.86%，不追。SMM 文中 17 日主力 90700 与同版 LC2702 收盘相符，17 日 LC2705 实收 90840，故仅取其产业数据。若下周复产而库存仍降、正极采购转强，需求解释胜出；[路透 16 日](https://www.reuters.com/world/africa/zimbabwe-opens-door-talks-with-lithium-miners-over-looming-export-ban-2026-12-16/)报道的津巴布韦延期谈判若落地，先削弱远端稀缺溢价。另看多晶硅，PS 仓单 11280 持平、全月减仓，不能据反弹认定组件订单扩张。
- **原油→炼厂→液化气及化工。** [美国 EIA 16 日周报表 1](https://ir.eia.gov/wpsr/overview.pdf)截至 11 日商业原油周减 210 万桶、汽油增 310 万桶。[国家统计局 15 日](https://www.stats.gov.cn/sj/zxfbhjd/202612/t20261215_1966079.html)11 月原油加工 5899 万吨，同比降 3.1%。加工偏低可压低原油需求并减少副产气，未必改善炼厂利润。SC 仓单 3181000 不变，1–2 月结算差 +6.8 元/桶，PG 同期 +242 元/吨但仓单 7078→7491、1 月减 9874 手。若进口到港补足、仓单再增而近月价差收窄，PG 强势更像短期货源错配；缺国内可比到岸报价，不做跨境套利。
- **焦煤→焦炭→钢材。** [国家统计局 15 日工业表](https://www.stats.gov.cn/sj/zxfb/202612/t20261215_1966083.html)11 月焦炭、生铁、粗钢产量同比分别降 8.5%、2.0%、2.9%。焦炭供给收缩快于生铁，J2701 比 J2705 结算高 149 元/吨，追空近月有供给风险。焦煤、焦炭收盘跌幅均逾 3%，螺纹仅跌 0.67%，钢厂原料端压力边际减轻，但 JM 仓单 396→16、RB 41239→12900 也可能来自交割注销。等铁水、钢材出库同降才上调需求衰退解释，不能按仓单推社会库存。
- **大豆→豆粕→养殖。** [USDA 17 日发布的出口销售表 801 行](https://esrqs.fas.usda.gov/StaticReports/CWRCommoditySummary.pdf)截至 10 日当周美豆本年度净销售从 226.89 降至 102.65 万吨，周出口从 155.19 降至 126.00 万吨。销售影响远期，装运影响后续到港，均非中国当周压榨。M 仓单 47715 不变，1 月比 5 月结算高 218 元/吨。豆粕反弹而生猪下跌，若延续会挤压养殖端现金利润；两腿月份不同，不据此量化头均亏损。等到港和油厂库存同降再判断紧缺。
- **铜矿→精铜→加工。** 铜仓单 22771→13406，1–2 月结算逆价差 1960 元/吨，但 1 月收盘也从 93100 跌至 92900。近端可交割量收缩与换月同时发生，尚无下游主动补库证明。下一次若仓单回流、逆价差收窄，先撤销短缺解释。

## 6. 统一机会榜

**只保留一个待验证的具体表达。** 五项依次为逻辑、赔率、催化、价格与期限、拥挤与技术。分数只给条件满足后的研究优先级，不代表胜率。

|候选与方向|18 日 15:00 参考及待验价格|持有期|逻辑 /25|赔率 /25|催化 /20|价格 /15|拥挤 /15|总分与状态|
|---|---|---|---:|---:|---:|---:|---:|---|
|1 · 卖 EC2612 一手|收 2842，现价不值得抢跑；X≤2700 后卖价下限 2841.5|12 月 22–28 日|17|11|18|9|3|58，观察|

方向只计一层独立产业线索，Drewry 停航减少与此前报价传导打折支持谨慎看待提价，未排除追补。期价与定盘公式只说明门槛，交投清淡反而拖累执行；同一运价冲击不再另计国际或曲线支持。故受 59 分上限约束。逻辑扣在第二周样本偏强的可能，赔率扣在成本及跳空，催化日期明确但公布晚于收市，参考价贴近门槛，技术项受近月深度限制。EC2701 的交割锚更远，原油期权的费用后优势不足，均不列作新仓。

## 7. 最多三张完整研究／交易卡

### EC2612 空头只在指数与卖价分离时复议

**弱定盘很可能先引发期货下调。** [上期所 11 月 25 日公告](https://www.shfe.com.cn/publicnotice/newsrelease/202611/t20261125_834224.html)列明 11 月 26 日至 12 月 25 日做市合约仅 EC2701、03、04，未列 2612。[唯爱期货 18 日 14:59:59 快照](https://www.iweiai.com/hangqing/ec2612)显示 2836 买一与 2842 卖一各一手。用当时买一卖出，即便假设 X＝2700，仍过不了下表门槛。未来条件尚未发生。

|环节|一手方案，仅用于重估|
|---|---|
|确认和报价|21 日 15:05 官方 X≤2700，即周涨不超过约 8.13%。只看 22 日 09:00 起当日日盘同一时刻买一 F≥2841.5、一手以上，双边价差≤6 点，且能锁住限价。无同时记录、仅见日内高点或当日无成交机会均放弃|
|取消|任何一项不满足不参与。若 21–27 日可比航次已确认集中补涨，足以使 Y 达净保本线，或关键费率上调、停航突增使压力假设失效，独立取消。缺少可比离港成交佐证时只观察|
|退出|若入场后最优卖价达到 F＋50，尝试买回；逻辑失效也提前退出。否则持至 28 日现金交割，不展期。下表目标为交割估值，止损路径不再领取到期收益|
|成本|每点 50 元、每跳 0.5 点。[交易星球 18 日 15:15 更新](https://www.jiaoyixingqiu.com/shouxufei/heyue/ec)列开仓与平昨各万六、平今万十二。[上期所 2024-04-26 刊载的交割说明](https://www.shfe.com.cn/publicnotice/medium/202404/t20240429_801666.html)列交割费万分之 0.2。按 2841.5 点算，开仓约 85 元，加止损平昨共约 172 元、平今约 259 元；若交割则开仓加交割约 88 元。分别核实到期总成本 cD 和提前退出总成本 cS，含手续费、冲击和融资，要求两者各≤12 点（600 元），超出即放弃。F 取买一，不重复扣入场半价差|

**费用足以否决方案。** 22 日至 28 日相隔 6 天，保守按 30% 保证金、年 3%、10 天估算融资约 35 元，给提前退出预留 6 点冲击后，600 元只剩约 265 元付手续费。[中信建投期货 18 日新户公示](https://www.cfc108.com/zxjtqh/kfzx/rszn/gssxfgs/index.shtml)开仓和平昨各万分之 24、平今万分之 48、交割万分之 0.4。按边界价开仓后在 2891.5 止损，仅手续费平昨合计 687.96 元，平今合计 1034.94 元，均已超限。即使只计手续费，按下文 15% 情景持至交割净赚约 3362 元，也小于当日止损的 3535 元。**这一费率下不参与。**

**联立约束。** 交割估值 D＝(2497＋X＋Y)/3，交割净利为 50×(F−D−cD) 元，计划止损净亏 50×(50＋cS) 元。50 点止损为研究假设，约为当日 22 点振幅两倍多，不代表必能成交。要求末周上涨 15% 时净利至少覆盖一次计划损失，并在末周再涨 21.74% 时仍有正余量。令两条路径成本各为 12 点，两项分别要求 F≥(2497＋2.15X)/3＋74，F＞(2497＋(1＋56/46)X)/3＋12。X＝2700 时取更高者并上靠半点为 2841.5，固定用此保守下限。固定 F＝2842 时第一式允许 X 至 2700.93，向下取整至 2700；改用 2836 只容许 2692.56。若两条路径成本都升至 18 点，X＝2700 对应下限升至 2853.5，取消原方案。

**实际风险取决于剩下的那一周。** 在 X＝2700 下，按一手、总成本 600 元算，金额取整，按三期原值均值近似，未计指数更正和交割末位舍入，不能保证边界余量。前一列为旧收盘假设，后一列才是确认后边界。

|未先止损时的 Y 情景|D，点|按 2842 净元|按 2841.5 净元|
|---|---:|---:|---:|
|延续最近约 10% 的结算涨幅，2970|2722.33|+5383|+5358|
|按沪鹿运价周涨 15% 压测，3105|2767.33|+3133|+3108|
|再涨 MSC 整轮幅度，3286.96|2827.99|+101|+76|
|补涨 25%，3375|2857.33|−1367|−1392|

按边界价，Y 净保本 **3291.5**。第一情景对计划损失 3100 元，净盈亏比 1.73、两状态保本胜率 36.65%；第二情景约为 1.00 和 49.93%，净利仅比计划损失多 8.33 元，少卖一跳就不足 1 倍。这些门槛没有对应的可靠胜率。若既未止损也未收敛、交割恰等于入场价，净损 600 元。尤其当 X＝2800、次日只能卖 2780，净保本 Y 降到 3007，末周仅涨约 7.4% 就足以吃掉利润。

**资金与尾部。** [上期能源 9 月 21 日通知](https://www.shfe.com.cn/publicnotice/notice/202609/t20260921_833507.html)与[合约目录原始参数](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/contract_meta/part-005.json)交叉指向 2612 保证金 22%、涨跌幅 20%，并按[《80 问》第 45、61 题](https://www.shfe.com.cn/products/futures/index_f/ec_f/manual/202511/P020251118364288519657.pdf)临交割梯度预备。2841.5 点名义额 142075 元，保证金约 31257 元，24 日起按 30% 约 42623 元，23 日结算前应留足。一般客户单边限额 360 手降至 120 手，一手不触及；自然人可现金交割，仍要符合品种适当性、期商及当期交易限额。临时调整、交割资格或费率未核清不参与。按[上期能源 7 月 6 日风控细则第 16、17、85–87 条](https://www.shfe.cn/regulation/ineregulation/businessmethods/riskcontrol/202607/t20260721_832649.html)，假如持仓已按 2830 结算，随后在非最后交易日出现连续同向单边市，首日涨 20%、次日扩至 23%，假设结算同步封板、忽略取整、仍留 600 元成本，一手累计压力约 28900、67954 元。若继续同方向，第三日常规幅度可至 25%。无法退出还需追加保证金，损失不封顶。

**同窗替代。** 到 28 日同样冒 50 点止损、12 点费用，空 EC2701 一手从 3840 回到 17 日收盘 3739.5 可净得 4425 元，平盘亏 600，止损亏 3100；实际从新卖价起须跌超 12 点才盈利。其成交 12499 手，有做市安排，但 28 日日盘平仓赶不上 Y 发布，更没有 1 月均值收敛保证。买 1 月空 12 月还叠加新一轮提价风险，不是对冲同一周货量。空仓同窗增量损益为零，胜在无需押注期货重新定价与运价补涨的先后顺序。

## 8. 商品期权专项

**原油方向小幅看对，买跨式仍可能亏；欧线本批没有同标的期权可替代。** [12 月 18 日样本](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/options_quality/part-001.json)中，IV、Delta、Gamma 分别有效 351/450、436/450、436/450；有成交的三项均为 351/351，99 个零成交、成交量未知 0。

[SC2702 期权原件](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/options_INE_SC/part-001.json)仅 2027 年 1 月 13 日到期一组，10 行中 9 行成交。580 看涨／看跌成交 538／503 手，收 26.8／24.3、结 30.45／28.75 元/桶。Wind IV 为 41.68%／41.51%，未强配到某一套价格。以本期 ±0.02 Delta 容差，630 看涨 +0.2612、540 看跌 −0.2382 均入围，认购减认沽 IV 为 42.43%−43.63%＝−1.20 个百分点。仅是样本翼差，不能判断期限斜率和做市商方向。[同月 20 次结算收益](https://github.com/farfromexact/China-Commodities-Engine/blob/3a2c5cedeecb7b46132f279407d222cee06b2ffb/data/chat/market_state/part-011.json)样本标准差乘 √252 为 39.41%，与未来一周事件风险不等价。

按[上期能源 2021-06-11 合约](https://www.shfe.com.cn/upload/20210810/1628562594419.pdf)，美式、一手对应 1000 桶。以下仅检验买入 C580、P580 各一手，收盘合计 51.1 元/桶。以期货 582.4、零利率、26 个自然日反解统一 Black 波动率 41.28%；零利率且期货为鞅时，凸性使提前行权无额外价值。两腿最后买卖盘分别取于 14:59:48、14:59:02，历史价差合计 2.45 元/桶。假设往返含费用与滑点 3 元，**不假设两腿同步可得**。下表为 25 日收盘、剩 19 天、不调仓的重估净损益，单位元/桶。

|标的情景|IV 降 10 个百分点|IV 不变|IV 升 10 个百分点|
|---|---:|---:|---:|
|跌 5% 至 553.28|−15.05|−6.31|+3.00|
|不动 582.4|−20.96|−10.40|+0.16|
|涨 5% 至 611.52|−11.27|−2.47|+7.06|

涨 5% 且波动率不变，模型退出值 51.63，只容许往返成本 0.53 元/桶；平盘即使波动率升 10 点，也只比费用假设多 0.16 元。单看方向，期货更直接，却留下跳空风险。另按到期立即抵销行权期货的简化支付，净额为 |期价−580|−54.1 元/桶，保本 525.9／634.1；卖方须承受上跳无上限的损失。库存数据可能触发波动也可能令波动率回落，不买跨式，也不裸卖。

## 9. 下一合法交易窗口风险地图

**今晚能重定价原油，欧线要等到周一。** 据上期所[交易时间](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)与[2026 休市安排](https://www.shfe.com.cn/services/calenderandholidays/holiday/)，18 日周五 21:00 开始的 SC、金银夜盘至 19 日 02:30，铜至 01:00，归 21 日。EC 仅日盘，21 日 08:59–09:00 集合撮合，09:00 连续交易，15:00 收盘。X 在之后公布，不能拿周一收盘成交。

Drewry、MSC 报价早于本次日盘结束，已可影响价格。[上海航运交易研究所（筹）18 日 SCFI](https://www.sse.net.cn/index/singleIndex?indexType=scfi)综合指数 3715.63→3812.91，可核页面未显示欧洲两种箱型分项；外部检索未获得可靠数据，不用综合指数代填，也不假设收盘已完整消化。周末若绕航、燃料附加费或港口延误突变，运价与原油可能同向跳升；未做风险抵销。

## 10. 未来24小时／7天事件

**最早能改变主线的是 21 日离港结算，最晚要防 28 日收市后才揭晓的末次定盘。**

|北京时间|观察与影响|
|---|---|
|18 日晚至 19 日 18:38|跟踪船公司停航、靠港调整与北欧天气引发的实际延误。若恢复运力被延误抵消，撤掉第 7 章的供应放松假设；不预设天气结果|
|21 日 15:05，22 日日盘|以上海航运交易研究所（筹）发布为准，依第 7 章同时验证价格及成本；提前锁舱的货若集中在末周离港，低 X 也不做空|
|23 日 21:30、23:30|[USDA 出口销售公告](https://fas-prod.azureedge.us/report-release-announcement/weekly-export-sales-318)从 24 日提前至 23 日，美东 08:30；若销售、装运继续走低，下调美豆抢购解释。[EIA 排期](https://www.eia.gov/petroleum/supply/weekly/schedule.php)美东 10:30，若汽油转去库且原油继续降，才增强需求解释|
|23 日结算至 25 日|复核 EC 交割保证金、实际限额和做市周期；跟踪下一期 SMM 锂库存与津巴布韦正式政策。[上海航交所 2025-12-05 安排](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411578.jsp)25 日发布 SCFI，重点看欧洲两箱型是否加速，具体公布分钟未核|
|持有期末 28 日|EC2612 最后交易日。15:05 正常发布 Y；若异常，按能源中心公告处理。15:30 后交割结算价不再调整，盘中止损无法覆盖收盘后定盘风险|

## 11. 最终行动四行

A. **继续空仓**，12 月欧线按提价逐日兑现计算的毛利不足以覆盖 12 点成本。  
B. 仅在 21 日指数≤2700 且 22 日 EC2612 买一≥2841.5 时，按第 7 章复议卖一手，任一项不符即取消。  
C. 重点核对 21–27 日实际离港货源是否集中补涨，停航或延误反转时撤销空头判断。  
D. 回避仅凭月差追空 EC2701，也回避支付 SC2702 平值跨式的一周时间损耗。
