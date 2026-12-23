# 全球跨资产 Radar｜油价跳涨之后，哪一段相对收益还买得到？

北京时间信息截点 2026-12-23 17:21。研究 v27，收件规则 v26。权益仓 f2ff0571214b7332a44fb6b0309ef26bedf58f2d，商品仓 6dacc74072b3ad9c9982e9528dfe15078d48f5aa。海外以当地已完成市场为准，公开原件于北京时间 12 月 23 日 17:23 起查阅，仅采用截点前可见信息。

## 1. 结论

**继续空仓。明早最值得做的是等大小盘差价回撤后重新走强，只试一组。** 多一手沪深300股指期货 IF2701、空一手中证1000股指期货 IM2701，均为 2027 年 1 月。每组价差 D＝300×IF−200×IM，单位为元，D 上升获利。

[12 月 23 日两腿收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet)对应 −17520 元，过去一天已经涨了 21640 元。以[当天 5 分钟共同收值高点](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_intraday_5m/trade_date=2026-12-23/part-e91f20fca7ef7c2f7290.parquet)为目标，现价再追只剩净收益 720 元，失效要损失 15900 元。我倾向于未来一至两个交易日小盘反弹后再度落后，确信度中等。美国实际利率一周走高，但信用和股债波动尚未同步失控，更适合减少市场整体涨跌的影响。

【A1｜触发12月24日上午D的5分钟收值先≤−27880再上穿−27880，随后同步买入价差在−27880至−27000元且总成本≤1600元；撤销入场前同步退出价差≤−31820或≥−15200元，或到11:30】

24 小时内最容易错过的是 IM 直接续跌。若 IF 不变、IM 再跌 30 点，不受原目标约束的追涨者可净赚 4400 元。这个假设已经越过原目标，不能把这段全部算成同一策略的等待代价。

## 2. 全球仪表盘

**美国一周的利率上行，一半来自实际利率，一半来自通胀补偿。** 这两股力量对黄金、科技估值和期限溢价的作用不同。以下海外市场日变动对前一当地交易日，周变动按 12 月 22 日对 15 日，亚洲 23 日对 16 日。利率为年率，变化单位基点。

| 美债和信用 | 最近值 | 日变动 | 周变动 | 对决策的意义 |
|---|---:|---:|---:|---|
| 2 年 | 4.85% | −1 | +18 | 短端没有交易快速宽松 |
| 5 年 | 4.86% | 0 | +20 | 中段也在抬升 |
| 10 年 | 5.02% | 0 | +18 | 长久期估值仍受约束 |
| 30 年 | 5.41% | 0 | +17 | 长端高位，未单独失控 |
| 30 减 2 年 | 56 bp | +1 | −1 | 周内近似平移 |
| 10 年实际／通胀补偿 | 2.86%／2.16% | −1／+1 | +9／+9 | 油价冲击只解释一部分 |
| 投资级／高收益 OAS，21 日 | 96／357 bp | −1／−8 | −7／−34 | 对 15 日，尚缺 22 日确认 |

12/22 美东约 15:30 [财政部国债平价曲线](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202612)与[曲线转录](https://velmere.si/en/tools/yield-curve)，周基线见圣路易斯联储 [2 年](https://fred.stlouisfed.org/series/DGS2)、[5 年](https://fred.stlouisfed.org/series/DGS5)、[10 年](https://fred.stlouisfed.org/series/DGS10)、[30 年](https://fred.stlouisfed.org/series/DGS30)。10 年名义减[盈亏平衡通胀](https://fred.stlouisfed.org/series/T10YIE)倒算实际，15 日[实际](https://fred.stlouisfed.org/series/DFII10)为 2.77%。[投资级](https://fred.stlouisfed.org/series/BAMLC0A0CM)、[高收益](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)利差为 ICE BofA 指数。

[美联储 12/9](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)加息 25 bp 至 4%–4.25%，[点阵表](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)2027 年末中位数 4.6%。两年期高于政策中点 72.5 bp，含风险补偿，不能直读成加息次数。[Kim–Wright 十年期限溢价](https://fred.stlouisfed.org/series/THREEFYTP10)18 日估计 87.79 bp，较 15 日高 7.29 bp，属于另一套模型分解，不在实际与通胀之上再加一次。

| 汇率、股票和商品 | 最近值 | 日／周变化 | 解释 |
|---|---:|---:|---|
| 美元指数 | 106.131 | −0.05%／+0.30% | 美元未随美债同步急涨 |
| EUR/USD、USD/JPY | 1.0690、161.68 | −0.16%／−0.40%，+0.04%／−0.22% | 欧洲定盘，日元套息压力未显著释放 |
| USD/CNH | 6.7110 | +0.03%／+0.07% | 美中十年差约 350 bp，离岸汇率反应有限 |
| 标普500、纳斯达克100 | 7318.07、27528.26 | −0.42%／+6.16%，−1.33%／+7.00% | 美东 22 日收盘，科技日内落后、周内仍领先 |
| 日经225、韩国综指 | 60196.63、5223.44 | −1.34%／+3.73%，+0.97%／+3.65% | 23 日当地收盘，亚洲内部有分化 |
| VIX、MOVE | 17.35、86.89 | +0.35／−8.05，−0.04／−5.71 点 | 股波略升，债波未呼应 |
| WTI、COMEX 金连续 | 84.52 美元/桶、3615.8 美元/盎司 | +3.31%／+11.04%，−0.52%／−2.93% | 同一冲击没有让两种实物资产同涨 |

[Wind 22 日分区](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/cross_asset/trade_date=2026-12-22/part-e834e3ad75b0cb0761ef.parquet)共 25 条，23 日 17:01 取得，与[15 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/cross_asset/trade_date=2026-12-15/part-39c993eebbf0b341a74a.parquet)同列比较。[23 日新增](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/cross_asset/trade_date=2026-12-23/part-76d0009072c633969f67.parquet)只含日韩两条，17:02:56 取得，对照[16 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/cross_asset/trade_date=2026-12-16/part-b59dde130af178620116.parquet)。中债 10 年 22 日 1.5207%，日升 0.57 bp。利差不能直接换算外汇套息回报，还缺短端融资、远期点及汇率风险。[ECB 欧元美元](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html)与[欧元日元](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-jpy.en.html)用 22 日欧洲参考价，172.84÷1.0690 得美元日元。

股票复核见编制方经 FRED 发布的[标普](https://fred.stlouisfed.org/series/SP500)、[纳指100](https://fred.stlouisfed.org/series/NASDAQ100)、[日经官方](https://indexes.nikkei.co.jp/nkave/archives/data/)、[韩综媒体收盘记录](https://www.stcn.com/article/detail/4392526.html)、[VIX](https://fred.stlouisfed.org/series/VIXCLS)和[MOVE 行情](https://uk.investing.com/indices/ice-bofaml-move-historical-data)。韩国交易所动态页未取得可比终值。香港[华盛 16:22 收市稿](https://www.hstong.com/news/detail/26122316110739332)报恒指涨 1.63%，未取得编制方静态全表，仅作方向背景。美股 16 日重起算，标普、纳指 100 到 22 日分别涨 4.93%、4.86%，科技持续跑输的证据很弱。

**中国股债没有给出一致的避险信号。** [四指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/index_daily/trade_date=2026-12-23/part-12236ab44f1e8c19c398.parquet)与[期货基差](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_basis_spread/trade_date=2026-12-23/part-2421977702de99c022da.parquet)按同一 23 日收盘，1 月减现货为负即贴水。日、五日为现货百分比。

| 现货 | 收盘点 | 日／五日 | 1 月期货收／结 | 基差点／% | 1 月期权 ATM，Wind 年化 |
|---|---:|---:|---:|---:|---:|
| 上证50 | 2764.63 | −0.02／−0.47 | IH2701 2753.4／2753.4 | −11.23／−0.41 | HO 11.55% |
| 沪深300 | 3929.45 | −0.68／−1.65 | IF2701 3911.2／3911.6 | −18.25／−0.46 | IO 15.255% |
| 中证500 | 6376.70 | −1.67／−2.83 | IC2701 6335.6／6339.2 | −41.10／−0.64 | 无同标的中金所期权 |
| 中证1000 | 5994.34 | −2.26／−3.20 | IM2701 5954.4／5956.8 | −39.94／−0.67 | MO 30.56% |

期权见[1 月 15 日到期行](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/analysis/option_expiries/trade_date=2026-12-23/part-f4952ff721204bc316a4.parquet)。两仓[同日衍生品](https://github.com/farfromexact/China-Commodities-Engine/blob/6dacc74072b3ad9c9982e9528dfe15078d48f5aa/data/index_derivatives/latest.json)16 份期指收、结、量、仓一致，均来自 Wind。未取得中金所与中证动态页完整逐合约静态回传，[15:00 中证1000 行情](https://quote.cfi.cn/quote.aspx?client=phone&stockid=30849)四舍五入一致。

[国债期货 23 日 17:07 原件](https://github.com/farfromexact/China-Commodities-Engine/blob/6dacc74072b3ad9c9982e9528dfe15078d48f5aa/data/treasury_futures/latest.json)中，2、5、10、30 年 2027 年 3 月合约 TS2703、TF2703、T2703、TL2703 收 102.816、107.080、110.515、119.550，结算对昨结依次 +0.008、−0.005、0、+0.050 净价点，持仓各减 1931、2985、4295、4293 手。未核 CTD 和 DV01，不能据此推现金债收益或对冲比。

[回购 22 日源表](https://github.com/farfromexact/China-Commodities-Engine/blob/6dacc74072b3ad9c9982e9528dfe15078d48f5aa/data/funding/latest.json)23 日 08:26 生成，未见三期限整组重复。隔夜、7 天、14 天年化依次为 DR 1.2120%／1.2683%／1.3617%，R 1.2595%／1.3316%／1.4778%，沪市 GC 1.130%／1.300%／1.375%。前两组为银行间交易加权，GC 为交易所收盘。R007−DR007 为 6.33 bp，14 天差 11.61 bp。跨年资金分层值得留意，不能拿昨天的利率认定今天有杠杆强平。

## 3. 当前定价与关键分歧

**第一处分歧是海外运输风险会不会演变成全面的风险收缩。** [路透 12/22](https://www.reuters.com/business/energy/oil-holds-steady-middle-east-risks-offset-rising-supply-2026-12-22/)报布伦特与 WTI 近月结算 93.90、84.34 美元/桶，日升 3.29、2.67 美元，两者相差 9.56，前日为 8.94。近月连续收与单月结算分列。[期限结构二手报价](https://www.goodman-macro.com/articles/20261223-commodities/)布油 2 月对 3 月升水 2.56，WTI 为 1.14 美元。海运约束的定价比内陆原油更明显。

[IEA 12/11](https://www.iea.org/reports/oil-market-report-december-2026)估算 11 月霍尔木兹通行量约 1180 万桶/日，绕行下降 88 万至 600 万。同期陆上库存增 5700 万桶，局部运输紧张和陆上累库可以共存。[EIA 截至 12/11 周](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)商业原油、汽油、馏分油各变动 −207.4、+310.9、+63.7 万桶，三项合增 167.2 万，扩大到全部非战略商业库存则减 88.7 万。用 15 日美湾[汽油](https://fred.stlouisfed.org/series/DGASUSGULF)、[柴油](https://fred.stlouisfed.org/series/DDFUELUSGULF)与[库欣 WTI](https://fred.stlouisfed.org/series/DCOILWTICO)算 (2×2.320＋2.968)×42÷3−77.73＝28.78 美元/桶，低于 11 日 29.43。跨地毛差未扣运费，不能代表随后事件后的炼厂利润。若成品油也持续去库、实际利率与信用利差同步升，才把运输冲击升级为广泛挤压。

**第二处是中国大小盘差价有没有独立的基差收益。** [22 日两腿](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)收 3935.6、6099.2，D 为 −39160。[现金指数](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/index_daily/trade_date=2026-12-22/part-1ac3be613721ad8d3d97.parquet)照同一乘数映射，从 −39569.96 到 −20033.36 元。期货一天改善 21640 元，现货解释 19536.60 元，占 90.28%，剩余 2103.40 元来自两腿相对贴水变化。即使 300 不动、1000 再跌 0.2%，只贡献约 2398 元。若两腿贴水同时消失，先损失 2513 元，方向正确仍会亏。

## 4. 统一机会榜

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| A1 | IF2701 多1；IM2701 空1 | IF2701=3911.2点×300@2026-12-23 15:00收盘；IM2701=5954.4点×200@2026-12-23 15:00收盘 | 1至2个交易日 | 19/4/14/4/7=48 | 非商品/中 | 待触发 | 【A1｜触发12月24日上午D的5分钟收值先≤−27880再上穿−27880，随后同步买入价差在−27880至−27000元且总成本≤1600元；撤销入场前同步退出价差≤−31820或≥−15200元，或到11:30】 |

分数评价收盘参考价，主要扣在已走过的空间和短期反转风险。行业内相对弱势与前日小盘 ETF 赎回提供不同证据，20 日价格表现是实质反证。价格回试后的净比在下节另算。境外最强不同驱动是布伦特相对 WTI 走强，油轮风险已经拉宽价差，出口替代可能让 WTI 追上，暂时买不到足够便宜的差价。

## 5. 最多三张完整研究／交易卡

**【A1】只做回试后相对卖压重新出现的一段。** 不是所有反弹都值得卖。[12/23 两腿的 48 组共同 5 分钟收值](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_intraday_5m/trade_date=2026-12-23/part-e91f20fca7ef7c2f7290.parquet)中，10:35、13:25、14:20 的 D 各为 −31820、−27880、−15200 元。13:30 一度回到 −28400，13:35 已到 −25700。若重演，价格也可能直接跳过入场带。上述位置是交易假设，未用日内极值拼接两腿。

| 项目 | 一组执行与风险 |
|---|---|
| 方向和价格 | 依【A1】，多 IF2701 空 IM2701 各 1 手，均 1 月 15 日到期。两腿名义 117.336、119.088 万元。每腿最小变动 0.2 点，分别 60、40 元。名义接近，行业和市场敏感度仍不同 |
| 位置依据 | 以午后相对走强初段为回试区，恢复到 14:20 高点作目标，退回上午整理区即放弃。只靠价格回落容易接到彻底反转，故要收复一次 |
| 持有与退出 | 成交后按同步退出价差到 −15200 止盈、到 −31820 止损，触及即平，最迟 12 月 25 日 14:55 平两腿，不展期。 |
| 验证和增仓 | 24 日收盘看 300 上涨率能否仍领先 1000 超过 10.55 个百分点。只作解释，用一半差距检验持续性。两日案不加仓 |

只看 24 日上午。信号 D 用两份同一时标、均有成交的 5 分钟收盘配对，至少先后两根，09:35 首读、最快 09:40 那根公布后才有资格。买入价差用 IF 卖一和 IM 买一，退出价差用反向一档，两腿须同步足量。开市起每次同步报价先查撤销，撤销优先且不重启。首次上穿后若信号又回到线下，不再追，等新的上穿。两腿不能同时完成就平掉孤腿，计入实际损失。总成本条件指入场时估计的全程预算，超支风险自负。按[中银国际期货 12/16 费表](https://bocifco.com/newsinfo.aspx?cid=7&id=49925)示例，开仓万分之 0.92、平今 2.99、平昨 0.92。以参考名义合计 236.424 万元、每腿每边各一跳滑点合 200 元计，平今往返约 1,124 元，隔夜约 635 元。统一按 1,600 元算，含额外冲击和假设年息 3% 的两日资金约 58 元。[华创期货 12/23 15:19 发布的次日表](https://www.hcqh.net/news/view/20369)列两腿交易所 12%、公司 15%、限幅 10%。以结算 3911.6、5956.8 计，不抵扣约占 28.38 万或 35.47 万元，实际按适用条款核价。

若 IF 固定 3911.2，IM 6001.8–6006.2 对应整个入场带。价格必须在信号公布后仍可得。下表以入场较差端 3911.2／6001.8 演算，逐腿毛额为 300×IF 变动及 −200×IM 变动，最后扣 1600 元。先触及退出即停止，跳空单列。

| 路径 | 退出 IF／IM | IF 毛额 | IM 毛额 | 净额，元 |
|---|---:|---:|---:|---:|
| 重测当日最强区 | 3907.6／5937.4 | −1080 | +12880 | +10200 |
| 回到 23 日收盘水平，按时退出 | 3911.2／5954.4 | 0 | +9480 | +7880 |
| 时间到而价格不变 | 3911.2／6001.8 | 0 | 0 | −1600 |
| 反转并在计划位退出 | 3911.4／6026.2 | +60 | −4880 | −6420 |
| 跳回 22 日收值 | 3935.6／6099.2 | +7320 | −19480 | −13760 |

我更信部分修复。跨行业参与差有支撑，但 20 日涨幅仍偏向中小盘，暂不把历史更远高点当常态。区间两端目标净赚 11080／10200，计划净损 5540／6420，净比 2.00／1.59，二态保本率 33.33%／38.63%，并非胜率。只恢复到收盘，较差端净比降到 1.23。若要求净比至少 1.5，成本 1600 元反推 D 不得高于 −26772，实际留至 −27000。成本升到 2000 时边界变为 −27172，原案成本条件也已失效。

同一两日窗口若现在追，净赚 720 对净亏 15900，二态保本率 95.67%。即使把目标放远至 −10520，仍是 5400 对 15900。若等到明日收盘才判，就放弃了上午的首笔。假设明早先触发并成交，随后价差恢复到今日收盘，等待会少赚 7880–8760 元。若走势反转，等待也能避开一组损失。空仓的交易损益为零。单空一手 IM 同样 30 点反抽便毛亏 6000 元，以 23 日收盘名义计，两份期货同时涨 1%，组合毛损约 175 元，但相关性破裂时保护消失。

以结算为基准，IF 跌停、IM 涨停同步各 10%，一组冲击约 23.65 万元。假设连续同幅并按板价再结算，两板约 47.31 万元。不能平仓、临时提保、单腿暴露都会突破计划。若同时押油价上行，能源冲击结束引发小盘反弹时可能两边都亏，不叠加。

把油差也放到 1–2 日窗口，每等量桶若再扩或回吐 0.62 美元，假设全程摩擦 0.06 美元，净为 +0.56／−0.68，二态保本率 54.84%。按相同计划损失折算，盈利约为损失的 0.82 倍，低于回试方案。仅作收益风险单位比较，美元与人民币、跨所保证金和合约时钟没有对齐，不作可成交配对。今晚通胀数据落地也不能用昨夜结算价开仓。

## 6. 黄金专题

**黄金这一周更像在交易实际利率，避险买盘还没抵消持有成本。** [12 月 15 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/cross_asset/trade_date=2026-12-15/part-39c993eebbf0b341a74a.parquet)至[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/cross_asset/trade_date=2026-12-22/part-e834e3ad75b0cb0761ef.parquet)，Wind 纽约黄金连续收盘从 3724.90 降到 3615.80 美元/盎司，同期实际利率上升 9 bp、美元升 0.30%。油价急涨的最后一天，实际利率和美元微降，黄金也跌，说明利率解释不了全部变化。[路透 22 日](https://www.reuters.com/world/india/gold-steadies-markets-await-us-inflation-data-rate-clues-2026-12-22/)所列 2027 年 2 月期金结算 3607.30 美元，跌 0.8%，不接入连续收盘序列。

最有力的反证在持有者构成。

- [外汇局 12/7 储备表](https://www.safe.gov.cn/en/file/file/20261207/98745280e8cf40f4a831a96e7230f13b.pdf?n=pdf)显示中国 11 月黄金从 7830 万增到 7894 万盎司，增约 19.91 吨。[世界黄金协会 12/8 月报](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12)同期全球实物支持 ETF 减 21 吨至 4254 吨。两类持有人方向相反，直接相抵会遗漏其他国家和场外市场。
- [12/21 周报第 16–17 页](https://www.gold.org/download/file/21490/WMM_21_Dec_2026_Twice_the_fun.pdf#page=16)截至 18 日的初值是流入 5.359 亿美元、增 4.2 吨。单只 SPDR 就有 6.523 亿美元，剔除后约流出 1.164 亿。204 只中 82 只资料完整，覆盖资产 74.3%。因此还不能认定增配已扩散。
- [CFTC 12/14 仅期货表，088691](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2026/futures/other_lf121426.htm)基金管理人多 132002、空 24373，净 107629 手，相当于总持仓 364820 的 29.50%，比 8 日增 8778。该快照早于本周下跌。多头减仓是竞争解释，不能直接断言已经发生。

[沪金 AU2702 原件](https://github.com/farfromexact/China-Commodities-Engine/blob/6dacc74072b3ad9c9982e9528dfe15078d48f5aa/data/latest.json)显示 23 日收 778.56 元/克，前收 778.32，结算 778.90 对昨结 784.22。上海与纽约的时钟、汇率和溢价不同。[1 月 25 日到期期权](https://github.com/farfromexact/China-Commodities-Engine/blob/6dacc74072b3ad9c9982e9528dfe15078d48f5aa/data/chat/options_SHFE_AU/part-001.json)中，776 购、沽收 23.60、21.26 元/克，年化 IV 23.87%、24.11%，高于同月近 20 次结算收益折年波动 17.70%。816 购与 744 沽 Δ 约 +0.269、−0.265，IV 为 23.94%、25.32%。下行保护偏贵，期限只有一个月，不用它给半年保费定价。[合约参数](https://github.com/farfromexact/China-Commodities-Engine/blob/6dacc74072b3ad9c9982e9528dfe15078d48f5aa/data/chat/contract_terms.json)中沪金期货每手 1000 克，0.02 元一跳为 20 元。

三至六个月看涨价差适合押实际利率回落，损失按净支出限定、上行也封顶。缺同期限成对报价，不能断言便宜。[微型黄金期货](https://www.cmegroup.com/markets/microsuite/metals)每手 10 盎司，逆向 100 美元即毛损 1000 美元。黄金和长债看涨期权一起买，会在通胀推升实际利率时同时损耗。反向追空又要承担官方增持和风险事件跳涨。**现在都放弃。** 接下来一至两周，若美十年实际回到 2.77% 附近且剔除 SPDR 的流量转正，金价仍过不了前述周初水平，我会下调利率解释的权重，先查持仓出清。

## 7. AI专题

**上游每季能留住的现金在增加，云厂商得先付账。** 两家经营利润都在增长，最大的区别是新增经营现金能否覆盖新增设备投入。按最新已披露单季同比，单位为百万美元。支出取现金流量表的现金购置额，下表末列为经营现金减该项，不含非现金租赁承诺。

| 公司、单季截至 | 营收 | 毛利率 | 营业利润 | 净利润 | 经营现金 | 购置支出 | 扣后现金 |
|---|---:|---:|---:|---:|---:|---:|---:|
| [微软 MSFT 10/28](https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast)，9/30 | 92279 | 67.79% | 45915 | 36629 | 58000 | 39367 | 18633 |
| 上年同期 | 77673 | 69.05% | 37961 | 27747 | 45057 | 19394 | 25663 |
| [英伟达 NVDA 11/17](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx)，10/25 | 115844 | 74.8% | 77520 | 65287 | 48253 | 4422 | 43831 |
| 上年同期 | 57006 | 73.4% | 36010 | 31910 | 23750 | 1637 | 22113 |

**微软的缺口是 7030。** 经营现金增 12943，设备支出增 19973。净利同比增 8882 中，仅 OpenAI 投资从损失 3086 到收益 207 就贡献 3293。剔除此项的净利仍从 30833 增至 36422。净利增量加折旧摊销及其他 3597、股份支付 151、递延税 2118，再减投资和衍生品损益调整变化 4138，得 10610。余下 2333 来自经营资产负债变化，其中其他长期资产多占用 5995、其他长期负债多提供 4717，余项净增 3611。

Azure 收入增 48%，Microsoft 365 商业云报告增长 17%，按公司对上年确认时点的调整为 18%。商业剩余履约义务增 73% 至 6770 亿美元，转成可回收现金仍需交付。要恢复去年同期扣后现金，固定支出则经营现金要到 65030，再增 12.12%。固定经营现金则支出须回到 32337。设备先付、利用率后升可以解释这一季，若后续订单持续转收入而回款仍赶不上折旧和购置，才更像资本回报恶化。

**英伟达的利润兑现强，回款速度仍是反证。** 数据中心收入 1076 亿美元，增 110%。净利增 33377，应收、库存分别多占用 12469、3325，余项净贡献 6920，其中应付贡献 4647，经营现金净增 24503。购置支出含无形资产，再扣设备及无形资产本金 54、上年 24，公司口径自由现金为 43777、22089。下季指引收入 1300 亿美元上下 3%，未计中国数据中心计算收入。毛利率指引 71%–72% 已含明显回落。取中值，毛利约 929.5 亿美元，毛利率每低一点少 13 亿。收入若低于 1261 亿且毛利率低于 71%，再叠加应收恶化，才会明显改变我对上游的判断。

[阿斯麦 ASML 10/14](https://investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026)三季度收入 116.62 亿欧元，毛利率 57.5%，四季度指引 142–152 亿、约 57%。设备交付和升级先受产能建设影响。英伟达与思科的 USFP 光模块计划说明带宽密度和功耗约束仍在，[维谛技术 Vertiv 12/1](https://investors.vertiv.com/news/news-details/2026/Vertiv-Marks-10-Years-Builds-for-the-Next-Era-of-AI-Infrastructure/)强调机房供电、冷却与投产。二线设备商能否获利还取决于交付验收和应收周转，不能把合作公告换算成利润。现有披露不足以把每种产品的提价与放量逐一拆开。

我更愿跟踪供应商现金兑现，但不做多芯片、空云。若客户削减支出，云端现金可立刻改善，设备及芯片订单却先受损，两腿同亏。实际利率上升还可能让两端盈利增长而估值一起下调。以上指引提供可验证的经营门槛，没有可靠的同步远期估值和市场共识来证明市场低估了它。未确认同日 ETF 穿透权重，不用两只基金替代两种现金流。没有同到期波动报价也不买事件期权。

## 8. 中国股指与公司专题

**最清楚的是今天卖压偏向小盘。持有二十天的人看到的却是小盘大幅跑赢后回吐。** 这也是我只做短期价差、不押持续切换的原因。美元与中美利差变化没有把离岸人民币推入急跌。国内长债微升、持仓减少，跨年回购有分层，暂不足以支持系统性融资紧张。海外信用和波动率未共振，使我把国内相对价值排在单空 IM 或跨市场押避险之前。

下表按 **1／3／5／20 个交易日** 排列。比较同一 2027 年 1 月合约和同一标的，收盘对收盘，量、仓和价差均为两端之差。跨期用 1 月减 3 月，基差用 1 月减现货。基准日期依次为 12/22、18、16、11/25。原数见[12/23 期货](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet)、[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)、[18 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)、[16 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-16/part-bacaca3f57b78a472308.parquet)、[11/25](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/futures_daily/trade_date=2026-11-25/part-00000.parquet)及各日现货（[23](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/index_daily/trade_date=2026-12-23/part-12236ab44f1e8c19c398.parquet)、[22](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/index_daily/trade_date=2026-12-22/part-1ac3be613721ad8d3d97.parquet)、[18](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/index_daily/trade_date=2026-12-18/part-4125cd187544bbca459a.parquet)、[16](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/index_daily/trade_date=2026-12-16/part-12b29378ba150f550e55.parquet)、[11/25](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/wind_market_pack_20261201/parquet/index_daily/trade_date=2026-11-25/part-00000.parquet)）。11 月下旬合约上市不久，二十日量仓增长含移仓影响。

| 合约 | 现货涨跌 % | 期货涨跌 % | 今日成交／持仓，手 | 3 月收盘／跨期，点 |
|---|---|---|---:|---:|
| IH2701 | −0.02／−0.64／−0.47／+0.46 | +0.04／−0.48／+0.07／+2.48 | 10758／21817 | 2715.4／38.0 |
| IF2701 | −0.68／−1.53／−1.65／+0.80 | −0.62／−1.38／−1.28／+2.96 | 25979／64477 | 3855.6／55.6 |
| IM2701 | −2.26／−2.22／−3.20／+8.17 | −2.37／−2.24／−3.17／+10.74 | 64505／117255 | 5850.2／104.2 |
| IC2701 | −1.67／−1.56／−2.83／+8.26 | −1.70／−1.44／−2.75／+11.06 | 32461／63431 | 6226.4／109.2 |

| 品种 | 成交量变化，手 | 持仓变化，手 | 基差变化，点 | 跨期变化，点 |
|---|---|---|---|---|
| IH | −906／−3982／+4279／+9166 | −846／+1056／+9898／+20216 | +1.55／+4.74／+14.80／+53.82 | +0.6／−2.2／−8.6／−3.8 |
| IF | −1273／−6688／+7620／+22001 | +391／+1458／+20861／+59597 | +2.70／+6.65／+14.95／+81.19 | +0.4／+3.0／+0.2／+6.2 |
| IM | −3648／−18405／+10027／+52595 | +2861／−4189／+31903／+105430 | −6.47／−0.78／+3.20／+124.61 | −5.0／−6.4／−2.8／+7.8 |
| IC | −4168／−9901／+3551／+26848 | +572／−1609／+19784／+57946 | −1.33／+8.37／+6.22／+144.71 | +4.0／+1.4／+4.0／+14.6 |

IH、IF、IC、IM 四个月合计日持仓变动为 −1570、+781、+3200、+14861 手。IM 当中 3 月增 8947，比 1 月更多。[IM2701 会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/cffex_member_positions/trade_date=2026-12-23/part-c7686ef7c03a07ec857d.parquet)多、空前 20 席各增 2894、1827，两组名单不同。不能把增仓定性为净空。空 1 月多 3 月今天毛赚 5 点即 1000 元，但它押的是近端贴水比远端扩得快。若现货先跌、近月贴水反而收窄，跨期会亏。与卖小盘风险的出发点不同。

**谁在卖，证据只有一半。** [23 日广度](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/market_breadth/trade_date=2026-12-23/part-6d4708d26001555ba754.parquet)中 717/5575 上涨，较[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/market_breadth/trade_date=2026-12-22/part-c96102e1fc8edd395996.parquet)的 19.39% 降到 12.86%。[申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/sector_rotation/trade_date=2026-12-23/part-95376cfd62b68eda40e3.parquet)有 27/31 下跌，通信 −3.98%、电子 −3.13%。银行涨 1.34%，40 涨 0 跌。去掉银行，300 与 1000 上涨比仍为 81/276、128/987，上涨股票成交额占各组比为 23.96%、18.32%。这能量出银行抬高了多少参与差，缺正式自由流通权重时不估指数点数贡献。

固定[23 日交易过滤](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/stock_daily/trade_date=2026-12-23/part-50da0d4b82cea5bb5bda.parquet)，用[11 日成分](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14 日成分](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)对照。300 换 30 家、1000 换 100 家。依旧名单、共同、新名单顺序，300 为 105/300、99/270、105/300，上涨股成交占比 32.67%、32.97%、30.20%。1000 为 140/1000、130/900、139/1000，对应 17.61%、19.36%、18.90%。方向不翻转。市值最小 1000 家与中证 1000 成分零重合。两指数各至少三家成分的 23 个行业中，300 有 20 个上涨率领先。反过来，固定今天样本剔除今天，12 月 17–22 日四个交易日两组中位回报差仅 0.39 个百分点。

[当天 ETF 份额和净值](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/etf_flow/trade_date=2026-12-23/part-9f934e41a1a965e3744e.parquet)确认 0/35。[前一交易日已补齐](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/etf_flow/trade_date=2026-12-22/part-b92adfdd4ca87458bc08.parquet)按每只份额增减乘净值，300 五只合计净申购 121.84 亿元，去除 510300 变成净赎回 1.11 亿。1000 五只净赎回 46.24 亿，去除 512100 仍净赎回 27.13 亿。[22 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/margin_financing/trade_date=2026-12-22/part-cc0f69e8ec89e0cd23d1.parquet)共同样本 3897 家净偿还 87.99 亿元，1000 组反而净买入 4.66 亿。全市场两融余额另为 22231.30 亿。因此我给小盘赎回较高权重，不把大盘持续获增配或小盘被迫平仓当成事实。

**期权已对小盘左尾收费。** 1 月 15 日到期，以下平值按年化百分数，风险逆转为购减沽，蝶式为两翼均值减平值，后两项单位百分点。两侧各距绝对 Δ 0.25 不超过 0.05 才保留。[权益仓逐合约行](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/options_surface/trade_date=2026-12-23/part-53843192d78b4ffb01e2.parquet)及[分期限表](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/analysis/option_expiries/trade_date=2026-12-23/part-f4952ff721204bc316a4.parquet)按 Wind 现货附近配对，[商品仓当日](https://github.com/farfromexact/China-Commodities-Engine/blob/6dacc74072b3ad9c9982e9528dfe15078d48f5aa/data/index_derivatives/radar_latest.json)和[历史](https://github.com/farfromexact/China-Commodities-Engine/blob/6dacc74072b3ad9c9982e9528dfe15078d48f5aa/data/index_derivatives/radar_history.json)采用 separate_prices_v3。后者按收盘单算，使用平价远期，假设利率 1.5%，每个所列月份每品种取 14 腿局部样本。

| 期权 | 平值档 | Wind 平值／逆转／蝶式 | 购、沽档与 Δ | v3 收盘平值／逆转／蝶式 | v3 购、沽档与 Δ |
|---|---:|---|---|---|---|
| HO | 2750 | 11.55／−0.28／0.20 | 2800、2700，+.2911、−.2566 | 11.826／−.487／.211 | 2800、2700，+.2929、−.2549 |
| IO | 3950 | 15.255／−.96／.555 | 4000、3800，+.2910、−.2365 | 15.588／−.772／.561 | 4000、3800，+.2902、−.2382 |
| MO | 6000 | 30.56／−4.46／1.34 | 6300、5600，+.2438、−.2265 | 31.303／−3.376／.888 | 6300、5700，+.2432、−.2879 |

[定价两套逐腿记录](https://github.com/farfromexact/China-Commodities-Engine/blob/6dacc74072b3ad9c9982e9528dfe15078d48f5aa/data/index_derivatives/latest.json)中 MO 收盘远期 5955.886，结算远期 5955.686。结算重选仍为 6300、5700，Δ +.2432、−.2879，平值 31.303%、逆转 −3.355。前日同版收盘平值档 6100 为 28.699%，看跌翼 Δ 约 −.317，故不报两日逆转变化。[22 日 Wind 固定 6000 档](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/options_surface/trade_date=2026-12-22/part-0376d4eb3146d065fafb.parquet)购、沽 28.45%、28.44%，今天均为 30.56%。2、3 月平值为 29.735%、28.46%。在 Wind 的 54 条 1 月 MO 行中，6200 档持仓 17773/186056，按行汇总的绝对 Gamma 敞口占 14.70%，仅表示集中度。

若单买中证 1000 看跌 MO2701-P-6000，23 日收 209 点，每点 100 元，另假设摩擦与资金共 2 点。用 v3 收盘远期作起点，12 月 25 日退出时余 21 日，按 365 日制、1.5% 年息、1500 步欧式期货二叉树重估。净损益单位元/手，未假设已成交。

| 远期相对起点变化 | IV 26% | 31.1293% | 36% |
|---|---:|---:|---:|
| −100 点 | +1940 | +4667 | +7302 |
| 不动 | −3933 | −1023 | +1751 |
| +100 点 | −8745 | −5815 | −3033 |

到期按 100×[最大值(6000−交割结算指数，0)−211]，保本 5789，计假设成本最多损失 21100 元。近端下跌若同时缩波，买沽的收益会大减。它能封顶亏损，无法隔离全市场上涨。相较之下【A1】保留相对强弱，代价是跳空风险。

**两家异动公司，均未入榜。** 数据仓全量筛选，本轮核对原始行值。[筛选正文](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/chat/radar_stock_candidates.json)八份各 698 行，去重 5584，剔除九只停牌后 717 涨、4815 跌、43 平，市值组有效 5575，行业可比 5213，五日回报和成交倍数各有效 5570、5569。限两组均齐、历史齐、成交至少一亿元的 2348 家，当日同时超出两组中位数 5 个百分点以上或落后 5 个百分点以上，各 120、75 家，各取成交最大者。下列价格为 23 日收盘，财报为前三季累计，同比同口径。单季另标。

**[摩尔线程 688795](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/chat/stock_rows/08.csv#L311)。** 352 元，涨 5.09%，比电子和同市值组中位数高 8.81、6.44 个百分点。五日涨 8.44%，分别领先 14.73、10.06 个百分点。成交为前五日均值 1.32 倍。若只看股价，很容易把出货、盈利、收款当成同一件事。

[10/29 三季报](https://static.cninfo.com.cn/finalpage/2026-10-29/1225636387.PDF)按人民币亿元计。收入从 7.846 增至 32.886，毛利率从 61.87% 降至 53.71%。归母从 −7.235 升至 +0.377，扣非仍为 −1.307。非经常净额 1.684，其中补助和金融相关损益税前约 0.910、0.895。第三季度归母 0.493、扣非 0.201，是经营正在改善的证据，不能用九个月亏损否定。

经营现金从 −14.995 降至 −33.092。销售收款增加 25.726，采购付款增加 40.639，解释净流出扩大约 14.91，其他净支出增加约 3.18。以期末对年初作粗核，存货、应收、预付增加 20.305、5.602、8.166，应付增加约 0.178、合同负债减约 0.084，合计占用约 33.98。与经营现金低于归母的 33.469 差约 0.51，含非现金调整和口径差，不能再把它加到现金收支上。长期资产支出 8.175，扣后 −41.267。[12/3 回购进展](https://static.cninfo.com.cn/finalpage/2026-12-03/1225703082.PDF)只证明到 11 月底未回购。

市值 1654.50 亿元除前三季收入为 50.31 倍。即使假设全年按 40 倍销售额检验，四季度也需约 8.48 亿收入。这个门槛没有为回款定价。若下季扣非保持正值且存货转为现金，持股才直接受益。若毛利再跌且采购付款仍跑得更快，放量可能继续消耗股东资金。

**[二六三 002467](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/chat/stock_rows/02.csv#L275)。** 收 6.76 元，跌 8.77%，落后通信及同市值组 5.02、6.67 个百分点。五日仅跌 0.15%，仍领先 4.24、1.81 个百分点，成交为前五日均值 1.31 倍。[12/22 异动核查](https://static.cninfo.com.cn/finalpage/2026-12-22/1225737577.PDF)未提示应披露未披露重大事项，不能把今天回落归因于新订单取消。

[10/28 三季报](https://static.cninfo.com.cn/finalpage/2026-10-28/1225628503.PDF)按人民币万元计。收入 69014.98，增 16.85%，公司提及海外专线业务量增长。归母 7582.56 转为 −1030.81，扣非 1931.88，非经常 −2962.69。投资收益合计从 4409.09 转为 −3919.77，涉及苏州龙遨所投银诺医药的价值变动，投资收益与非经常净额有重合，不重复扣除。第三季度归母 894.27、扣非 1236.97。

少数股东损益 664.65，合并净利 −366.16。经营现金 8886.37，同比从 9547.97 下降，仍比合并净利高 9252.53。收到销售款 82119.98、其他款 1470.60，减采购 52366.86、职工 17158.31、税费 1433.45、其他支出 3745.59，恰得 8886.37。长期资产支出 19048.92 后净余 −10162.55。市值 93.65 亿元相当于前三季收入 13.57 倍。只有专线放量转成的经营净现金可以覆盖扩建，回落才可能提供便宜的直接敞口。若投资收益反弹而收费和回款不跟，不改判断。

两家公司分别暴露于存货去化和专线利用率。行业 ETF 权重和业务纯度未核实，指数期货只能降低部分市场波动，对冲不了回款时间。此处宁可保留现金。

## 9. 未来24小时／7天风险与下一窗口地图

**今晚先分辨通胀和实际利率，明早才有中国股指开仓窗口。** 下表均为北京时间。比较基线是上次公布值和已观察的市场价格，没有使用未核实的一致预期。

| 时间 | 事件和观察 | 改变判断的结果 |
|---|---|---|
| 23 日 21:30 | [BEA 日历](https://www.bea.gov/news/schedule)排定 11 月个人收入支出和第三季度 GDP 第三次估计，[10 月核心 PCE 环比为 0.3%](https://bea.gov/news/2026/personal-income-and-outlays-october-2026) | 核心加速且实际利率超过 2.87%，会压低我对黄金和高估值科技的兴趣。若物价降速、实际利率回落，更警惕次日小盘领涨 |
| 23 日 23:30 | [EIA 周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)，截至 18 日 | 原油和两项成品同时去库才明显改变炼化需求判断，数据不含此后运输扰动 |
| 24 日 00:30、02:00 | [280 亿美元浮息债续发](https://fiscaldata.treasury.gov/static-data/published-reports/auctions-query/announcements/A_20261217_5.pdf)、[240 亿美元五年期通胀保值债](https://fiscaldata.treasury.gov/static-data/published-reports/auctions-query/announcements/A_20261217_6.pdf)竞争投标截止 | 后者若比投标前收益率高且二级市场延续上行，实际利率压力更可信。强需求只削弱供给解释 |
| 24 日 09:25 起 | [中金所休市安排](https://www.citicsf.com/e-futures/content/000509/819778)（2025-12-17，中信期货转载）及[股指细则](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/l6qSBL4l8kHvTpes.pdf#page=1)（2022-07-18）对应北京时间 12 月 24 日 09:25 开始集合竞价，09:30–11:30、13:00–15:00 连续竞价，两腿均无夜盘。 | 跳开时用第 5 章的同步退出报价先判撤销。下午不补首笔，收盘广度只负责检验 |
| 24–28 日 | [港股通 12/17 安排](https://www.sse.com.cn/services/hkexsc/disclo/announ/c/c_20261217_10841110.shtml)及[华夏基金 12/21 公告](https://www.sse.com.cn/disclosure/fund/announcement/c/new/2026-12-21/513190_20261221_TEPI.pdf) | 24 日港股通仅上午，华夏中证港股通内地金融 ETF（513190）在 24、25 日暂停申赎，二级市场仍交易，28 日恢复。价差扩大不等于成分股新增需求 |
| 28–30 日 | [美国财政部暂定拍卖](https://home.treasury.gov/system/files/221/Tentative-Auction-Schedule.pdf)美东 28 日两年及五年、29 日七年，主要观察北京时间次日凌晨，具体以发行公告为准 | 中段利率继续领涨，才增强政策路径持续上移的判断。若长债独弱，优先查期限溢价和供给 |

[纽交所日历](https://www.nyse.com/trade/hours-calendars)美东 23 日 09:30–16:00 对应北京 23 日 22:30 至 24 日 05:00。美东 24 日 13:00 提前收市，对应北京 25 日 02:00，25 日休市。假日前缩短时段会降低隔夜价格的代表性。为说明跨境申赎风险，假设以 2% 溢价买 513190，恢复时按净值卖出，合计摩擦占买入金额 0.2%，则以人民币计的净值要涨 1.02×1.002−1＝2.204% 才够。这里的溢价是假设。未把未经公司确认的业绩日期、央行传言排进日历。

## 10. 最终行动四行

A. 继续空仓，放弃追买【A1】，现价到首个目标只够净赚 720 元。  
B. 【A1】按第 5 章条件只试一组，不加仓。  
C. 23 日 21:30 起观察美国核心通胀与十年实际利率是否同向，判断隔夜小盘反弹风险。  
D. 回避单空 IM、追买近月 MO 看跌及叠加押注油价上行，防范缩波和风险偏好反转。

