# A 股收盘 Radar｜千股普涨之后，换一个起点再选指数

交易日 2026-12-31　｜　北京时间信息截点 2027-01-01 20:03　｜　研究 v31，收件规则 v29。[权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_manifest.json) `bc99474f127b18218ab41dcd8e90dc8240766986`，交叉核对用[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/radar_manifest.json) `2f27ad5cac2c47671ef8c2c832ec4f542ad89234`。

## 市场判断

**继续空仓。** 未来 24 小时没有股指新会话，最近可能错过的是复市后 IF2701 直接续涨。若只回到前高，按[收盘 3981.4](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)预先承担一手风险只能净得 2,190 元，回到前低要亏 14,610 元。未来一至五个交易日中等确信地偏向沪深 300 回试后企稳，放弃追中证 1000。小盘单日扩散最强，跨行业三至五日持续性却在大盘，期指也没有确认小盘更强。ETF 与融资只到 30 日，31 日 IM 减仓不足以证明回补。只有复市首日价格和基差一起回到下述区间才改判。[上交所 12 月 23 日](https://www.sse.com.cn/disclosure/announcement/general/c/c_20261223_10841920.shtml)及[中金所 12 月 28 日通知转载](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50592)确认 1 月 1–3 日休市，4 日恢复。[股指合约表](https://www.citicsf.com/zt/2020/jr2020/indexQD.html)所列日盘 09:30–11:30、13:00–15:00，IF、IH 每点 300 元，IC、IM 每点 200 元。

## 市场内部发生了什么

[12 月 31 日现货](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-31/part-da0a3d43f1964c0c534a.parquet)、[广度](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-31/part-ab7186891ad48e7c0ae6.parquet)与[期货收盘](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)按日对齐。涨幅为截至该日的百分比，基差为期货收盘减现货收盘的点数。期指均为 2027 年合约，价差未年化。均线分母依序 50、300、499、999 家。

| 指数 | 收盘 | 1 / 3 / 5 / 20 日涨跌 % | 上涨 / 有效 | 上涨股成交额占比 | 站上20日线 | 1月 / 3月基差 |
|---|---:|---:|---:|---:|---:|---:|
| 上证50 | 2817.38 | +0.80 / +2.49 / +2.11 / −0.53 | 32/50 | 64.39% | 64.00% | −6.38 / −26.58 |
| 沪深300 | 3985.80 | +0.89 / +2.20 / +1.43 / −1.83 | 218/300 | 68.81% | 58.00% | −4.40 / −45.00 |
| 中证500 | 6444.33 | +2.11 / +2.10 / +0.51 / −2.27 | 399/500 | 84.68% | 51.70% | −14.33 / −108.53 |
| 中证1000 | 6007.67 | +2.18 / +1.86 / −0.93 / −4.88 | 849/1000 | 87.19% | 38.34% | −12.67 / −98.07 |

[12 月 30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-30/part-513d2a2c1dcde4cf5588.parquet)至 31 日，全 A 上涨从 1,365/5,577 跳至 4,760/5,580，后者下跌 711、平 109。中位涨跌从 −1.787% 到 +1.615%，与上涨率从 24.48% 到 85.30% 属于同一个证据。成交 12,576.33 到 13,183.94 亿元，上涨股占后者 79.96%。但 5,550 家均线有效股只有 28.67% 回到 20 日线上方，20 日新低仍有 593 家，多于新高的 377 家。[一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/sector_rotation/trade_date=2026-12-31/part-118ebf1dc415aa4d37f1.parquet)从[前日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/sector_rotation/trade_date=2026-12-30/part-88b70a800103d5c0bef0.parquet)12/31 上涨到 30/31，银行跌 1.64%，计算机涨 6.16%、占成交 14.10%，有色涨 4.26%、占 6.72%。五日仅 12 个行业为正。成交份额不能当作指数点数贡献。

**数据仓全量筛选，本轮核对原始行值。** [筛选正文](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_stock_candidates.json)为 computed，广度 matched。8 份明细合计 5,587 个唯一码，[12 月 31 日行情](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)最晚取得 16:06:59。剔除 7 家停牌，要求有效收益及正成交额，余 5,580 家，市值组齐全，申万一级可比 5,216 家。五日收益有效 5,569 家，前五日均额比有效 5,564 家。取 12 月 25–31 日复合收益、24–30 日均额与 31 日成交至少一亿元等条件的交集 2,245 家。当日相对行业及市值五分位中位数同向偏离至少 5 个百分点，正 159、负 52，各取成交额最大者。

[紫金矿业 601899，第 358 行](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/06.csv#L358)收 27.05 元，涨 8.90%，较有色和第五组高 6.71、7.56 个百分点，五日高 7.76、7.48 点，成交 130.10 亿元，达前均 4.14 倍。[002086，第 616 行](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/01.csv#L616)收 5.50 元，跌 9.98%，较农林牧渔及第四组低 11.20、11.64 点，五日低 24.62、26.42 点，成交仅前均 0.68 倍。负向异常缺同向放量及可量化的公司催化，只保留行情观察，不用未核实的基本面解释。

有色内部的离散很大，即使最大正异常也不能解释计算机领涨和几乎所有一级行业上涨。两条个股线索均不作为指数成交指令。

## 最值得分辨的两种解释

**首选是此前落后者反弹。** 千指单日领先 300 约 1.29 个百分点，三日、五日、二十日反而落后约 0.34、2.37、3.05 点。**竞争解释是小盘新增需求已发动。** 它能解释 31 日强势集中于成交活跃股票，以及前一日千指样本的逆势申购。要分辨二者，先剥离调样和行业结构，再看实际工具。

按 31 日有效市值从大到小取前 300，与沪深 300 仅重叠 257 家，末 1,000 家与中证 1000 重叠为零。固定 31 日价格和过滤，比较[11 日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)与[14 日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)，后者与[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)相同。下列每格为上涨家数/有效家数及上涨股成交占比。

| 指数 | 旧 | 留样 | 新 | 新入上涨 / 剔除上涨 |
|---|---|---|---|---|
| 50 | 32/50，64.14% | 29/45，64.60% | 32/50，64.39% | 3/5，3/5 |
| 300 | 215/300，67.91% | 195/270，67.57% | 218/300，68.81% | 23/30，20/30 |
| 500 | 401/500，84.55% | 360/450，85.03% | 399/500，84.68% | 39/50，41/50 |
| 1000 | 855/1000，87.56% | 766/900，88.46% | 849/1000，87.19% | 83/100，89/100 |

调样没有改变当日排序。但用期末名单和申万一级分组，以[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-25/part-c84f0573b083767040dd.parquet)、[28 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-28/part-d11c3559882ad8e001c9.parquet)、[29 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-29/part-fe1f17ecf566f0672718.parquet)、[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-30/part-9fa967dc704953d91b59.parquet)到 31 日逐股复合收益的行业内中位数，各行业一票，300 在有共同覆盖的 25 个行业里，一、三、五日分别胜 6、19、23 个。对大盘最不利的单日起点，确实应选千指。把起点往前移两天，优势已换边。小行业也占一票，故只用来检验风格。

**申赎和杠杆各慢一天。** [摘要](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_screen.json)前次可用计数为零，但同版本[29 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-29/part-68176f4612953d168a1a.parquet)及[30 日明细](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-30/part-b06bd154f0f389d2a959.parquet)已有 35/35 只可重算。按连续两日总份额差（份）乘 30 日单位净值（元/份），与分区估计逐项吻合，采用 31 日 16:05:37 已取得的明细。事件标志空白，未取得独立拆并折算比，按无折算估计。[31 日分区](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-31/part-8f8f1da7c95758804c93.parquet)仍为待补，不能用成交额补申购。

| 跟踪指数 | 30 日净额，亿元 | 最大绝对贡献代码及带符号亿元 | 占组内绝对额 | 剔除后亿元 |
|---|---:|---|---:|---:|
| 上证50 | +7.170 | 510050 +6.048 | 84.03% | +1.122 |
| 沪深300 | +9.287 | 159919 +4.971 | 50.51% | +4.316 |
| 中证A500 | +1.099 | 159338 +5.786 | 35.74% | −4.687 |
| 科创50 | +20.033 | 588060 +15.864 | 72.68% | +4.169 |
| 中证1000 | +15.521 | 159845 +7.239 | 41.58% | +8.282 |
| 中证500 | −1.927 | 159922 −2.979 | 64.09% | +1.051 |
| 创业板指 | +11.396 | 159915 +9.086 | 79.74% | +2.309 |

合计 +62.579 亿元，去掉 588060 仍有 +46.715 亿。30 日千指逆跌有申赎支持，给“这两天全靠回补”的解释构成实质反证。500 净负却由一只决定，难支持稳定撤资。

[29 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-29/part-a9385bcf9360f99365b2.parquet)至[30 日，次日 16:05:49 取得](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-30/part-3936515a018d1695cf71.parquet)，逐股融资余额本期可见 3,900 家、20,119.97 亿元，简单差 −84.56 亿元，3,899 家共同样本差 −84.83 亿，买入 914.54 减偿还 999.29 得 −84.75 亿，口径相近但不强行配平。另列 EDB M0075992 两融余额 21,888.29 至 21,809.23 亿元，降 79.06 亿。[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-31/part-84eed2437f67fb39b7ce.parquet)逐股有效数为零且没有该 EDB 行。只能说明此前杠杆在退。

[期货日表，31 日 16:07:11 取得](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)与[另一仓 16 张同日合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/index_derivatives/part-001.json)收、结、量、仓逐一相符，计一次。[12 月 30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-30/part-8fbea87f5ca3baa2bd31.parquet)至 31 日，按 1、2、3、6 月顺序，下表的负数是未平仓合约减少。

| 品种 | 四月度合约收盘，点 | 各月持仓变化，手 | 总持仓 / 合计变化 | 3 月减 1 月，点 |
|---|---|---|---:|---:|
| IH | 2811 / 2796.8 / 2790.8 / 2747.4 | −1443 / +325 / −2110 / −43 | 104110 / −3271 | −20.2 |
| IF | 3981.4 / 3957.2 / 3940.8 / 3866 | −1786 / +2332 / −2940 / +1516 | 310546 / −878 | −40.6 |
| IC | 6430 / 6374.2 / 6335.8 / 6164.6 | −4785 / +1919 / −243 / −898 | 285025 / −4007 | −94.2 |
| IM | 5995 / 5946 / 5909.6 / 5741.8 | −6461 / +2064 / −14891 / −1430 | 512652 / −20718 | −85.4 |

3 月 IH、IF、IC、IM 当日成交 33,987、60,200、104,990、217,781 手，较前日 −3,309、−4,548、+6,506、−17,012 手。IM 的 2 月增仓只及 1、3、6 月减仓绝对和的 9.1%，不足以用跨月对移解释全部收缩。对照[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_basis_spread/trade_date=2026-12-30/part-35208cc3cece42ad98d6.parquet)和[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_basis_spread/trade_date=2026-12-31/part-727a3c03d9531f6ba30f.parquet)，1 月 IF 贴水由 6.12 收窄至 4.40，IH 由 3.18 加深至 6.38，IM 由 10.19 加深至 12.67。若回补支配期货，应更容易见到 IM 相对现货走强，这里没有。[30 日 13 合约、520 条排名](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/cffex_member_positions/trade_date=2026-12-30/part-c298898902c641fa2cbe.parquet)中 IM2703 前 20 多头增 13,992、空头增 14,472 手，分榜席位可重叠，[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/manifest.json)不足以复验。存量收缩无法识别谁主动离场。

[权益仓 12 月 31 日原链，16:08:47 取得](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-31/part-ea2aefffeafa18a28ae1.parquet)1,946 张中 1,797 张有 Wind IV。按[到期日汇总](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/option_expiries/trade_date=2026-12-31/part-58f35b28ba687d6635c9.parquet)，1 月 15 日到期的 HO、IO、MO 取最靠近现货的有效认购认沽均值，执行价 2800、4000、6000，对应 10.90%、14.21%、28.14%，2 月 19 日分别为 12.38%、15.57%、28.46%。1 月 IO 的 4050 购与 3900 沽 Delta 为 +0.2701、−0.2529，认购减认沽 IV 为 −0.21 个百分点。MO 的 6200 购和 5800 沽为 +0.2814、−0.2848，27.16% 减 30.43% 得 −3.27 点，蝶式为 +0.655 点。HO 最近的 2750 沽为 −0.1898，偏差超过 0.05，不报标准两翼。

[30 日原链](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-30/part-0cfff43335727bb38ac0.parquet)至 31 日固定 MO2701 的 6000，均值 29.405% 降到 28.14%，跨式收盘从 93+221.2 降到 134.8+138.8，少 40.6 点。若以[30 日滚动平值 5900](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/option_expiries/trade_date=2026-12-30/part-4d4a28975e89de8967f1.parquet)的 29.78% 起算，降幅从 1.265 变为 1.64 点。指数大涨，买双边仍可能亏钱。中证 500 没有这里三组合约中的同标的期权。

下行保护仍相对贵，买沽去表达小盘落后要同时押对幅度和时间。三月贴水较大，直接空 IM 还可能被基差收窄抵消。一月 IF 空间更易从现价核算，50 的二十日表现更好却伴随近月贴水加深。若必须在追涨和零损益之间选，选后者。

## 下一次怎么验证

**主观察是 1 月 4 日收盘同业胜场。** 固定上述 25 组、期末成分和过滤，分别从 31 日、30 日收盘算至 4 日。两窗千指都赢至少 13 组，改判为小盘延续，300 都赢过半则强化修复判断。13 是简单多数，非回测参数。缺组或结果冲突保持中性。只检验解释，不追溯改变当天首笔。

**【I7】只做一次回试。** 参考价 57 分，条件上沿 68 分。依次为逻辑 17/17（多日延续、当天失利）、赔率 10/19（前低不变）、催化 12/11（复市后时间缩短）、价格与波动 9/12（回试减轻追价）、拥挤与技术 9/9（期货持仓没有同向确认），满分依次为 25、25、20、15、15。中等可信，待触发，亏损不封顶。 12 月 31 日 15:00 收盘作为反事实参考，计划是 1 月 4 日在中金所逐笔看卖一和同秒发布的现指，买一手，无同步或顺序不清则不成交。【I7｜触发1月4日09:30至14:50首次卖一3944.4至3954.6且同秒沪深300不低于3950.52、卖一减现指不低于负6.2；撤销开盘起先失3944.4或现指失3950.52、先到4018.2、首触失配或未成或到时】

[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-30/part-8fbea87f5ca3baa2bd31.parquet)期指收盘至最高构成回试带，[现货前收](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-30/part-77ca1abda4142ad774cb.parquet)和当日收盘贴水取整是不能缺的约束，前者排除现货破位，后者排除期指独自走弱。若卖一为 A，现指只能在 3950.52 至 A+6.2。两端对应上限 3950.60 和 3960.80，若现指保持 3985.80 则全带不能买。下沿几乎没有容错，卖一 3954.6、现指 3958 才是较现实的例子。成交后仍用同秒卖一减现指监测贴水，避免买卖价差造成假破位。止盈止损与实际平仓用买一，失守 31 日低点 3934.2 即退出，现指失守 3950.52 或同步贴水再深于 6.2 亦早退。若首触时卖一 3954.6、现指仍为 3962，贴水 7.4，按原规则放弃。若已成交后才变成该情形，假设平在 3954.4，计总预算摩擦后亏 510 元。止盈以期指收盘加现货 14 日平均真实波幅 36.75 点，取到 4018.2。到 1 月 8 日 14:50 无条件平仓，不加仓。

对照 1 月 IH，同取 30 日最高回试、31 日低点 2779.2 防守、收盘加一倍现货波幅 23.11 后保守取整至 2834。两者假设一手往返六档摩擦 360 元加费用与资金 90 元，未用经纪报价。每手净损益为 300×（出−入）−450 元。中间情景按限时回到 31 日收盘。跳空以 31 日结算 3979 或 2810.4 连续打九折做一、二次压力，未按实际板价取整。

| 合约多一手，入价 | 到目标净赚 / 止损净亏，元 | 比值 / 二态保本 | 限时回原价 | 一跳 / 二跳净亏 |
|---|---:|---:|---:|---:|
| IF2701 3981.4 | 10590 / 14610 | 0.72 / 57.98% | −450 | 120540 / 227973 |
| IF2701 3954.6 | 18630 / 6570 | 2.84 / 26.07% | +7590 | 112500 / 219933 |
| IF2701 3944.4 | 21690 / 3510 | 6.18 / 13.93% | +10650 | 109440 / 216873 |
| IH2701 2811 | 6450 / 9990 | 0.65 / 60.77% | −450 | 84942 / 160823 |
| IH2701 2797.2 | 10590 / 5850 | 1.81 / 35.58% | +3690 | 80802 / 156683 |

按名义额 12% 模拟保证金，条件上沿 IF 约 14.24 万，IH 约 10.07 万元，逐日盯市可追加。若费用尤其平今使总成本升到 900 元，条件上沿 IF 仍为 18180/7020，IH 为 10140/6300。把目标压回各自当日高 3990.2、2817.2，原成本下比值降到 1.56、0.95，IF 仍胜。在同为 5,850 元计划损失下，IF 最高只能给 3952.2，若约束为 IH 的一跳损失，IF 整手无法替代。IH 只需回撤 0.60 倍波幅，IF 要 0.73 倍，前者较易等到。但即使方向对，现货涨而贴水扩大也能先止损。没有把最低保本要求当作预测胜率。

**上期跟踪**　原定 1 月 4 日的检查都在休市之后，尚未触发。交易时段缺同秒记录不判满足，首触未成或到时即止，不推定成交。

- [07:30 的 I3](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T080542+0800_dd8357d81181abc9aa0121640768c948/global.md)，IM2703 于 09:35–10:30 首次卖一 5860–5865、现指至少 5950、基差至少 −110。开盘起先见期指≤5832 或≥5977、现指低于 5950 即撤。[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-30/part-9fa967dc704953d91b59.parquet)千指下跌的 641 只至[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)仅 298 只复合转正，占其前日金额 41.15%，仍降级。[原收盘检验](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T080542+0800_dd8357d81181abc9aa0121640768c948/china_equity.md)看三日转正金额能否过半。
- [08:03 的 I1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T084301+0800_fbb2db962a1ca2fd84390e4b4b1640a3/global.md)，IF2701 于 09:30–10:30 卖一 3967.6–3970，300 至少 3971.92、基差 −6.2 至 0。先失均线、基差深于 −6.2、卖一低于区间或到 3990.2 终止。按[原 22 个行业](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T084301+0800_fbb2db962a1ca2fd84390e4b4b1640a3/china_equity.md)，三个窗口千指都胜至少 12 个才上调，至多 10 个仍看修复。维持观察。
- [08:37 的 A1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T091005+0800_7f77b7959a209d8fb5dbb9c39c47c0c4/global.md)，IF2701 于 09:35–10:30 首次卖一 3965–3967.4，300 至少 3971.92、基差至少 −8，先见期指≤3944.4 或≥3995.2 即撤。[原检验](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/5719129df75684ea39004552b6f0300c88026ae9/reports/2027/01/01/20270101T091005+0800_7f77b7959a209d8fb5dbb9c39c47c0c4/china_equity.md)看千指站上 20 日线占比过半且超过 300，低于 38.34% 下调。维持对照。
- [10:06 收盘篇](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/cdef04d82740fd33104cf86cce85b7ec77c941bb/reports/2027/01/01/20270101T104214+0800_aea2937fd04694943c2a3a5814daae1d/china_equity.md)无首笔，4 日收盘将 1000 减 500 与 IM2701 减 IC2701 的收益差各按当日和自 30 日收盘累计计算，四项均正才上调延续。31 日单日现金指数前者领先约 0.08 点，期货收益前者落后约 0.06 点，维持分歧。上述收盘观察均保留原期限，混合时不升级。
