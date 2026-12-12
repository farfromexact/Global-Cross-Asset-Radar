# A 股收盘 Radar｜中证1000的升水，最后五分钟发生了什么

实际交易日 2026 年 12 月 11 日。北京时间信息截点 2026 年 12 月 12 日 12:19。锁定[权益 a087a937](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/chat/radar_manifest.json)和[商品 fc0086a2](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/radar_manifest.json)，按[规则 0d3beb2](https://github.com/farfromexact/AI-prompt-repository/blob/0d3beb2cd2eac3251c82a54320acc0a093d52953/compiled/human_readable/radar_run.md)研究。外部原件于北京时间 12 日 12:22—12:44 查阅。权益快照无统一时刻。[各模块时间](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/chat/radar_screen.json)显示指数取至 11 日 15:31，广度和行业补至 12 日 10:36，ETF、两融至 10:37。

## 市场判断

**继续空仓，周一先看上涨股票能否重新占到全 A 成交额的一半以上。** 未来一至五个交易日偏向行业轮动，确信度中等。暂不追 IM，也不按科技股下跌去空整个市场。周五[IM2612 收 6,142.6 点](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)，比[中证1000 收盘](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)高 6.69 点。这个收盘升水容易高估买盘，真正支持多头的是一部分 ETF 的份额增加，能否延续还得过调样后的第一关。

## 市场内部发生了什么

| 截面 | 周五观察 | 如何解读 |
|---|---|---|
| [现货指数](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/index_daily/trade_date=2026-12-11/part-a6ccc31f35f1c7317043.parquet)，收盘对前收 | 上证50 −0.83%，沪深300 −0.68%，中证500 −1.14%，中证1000 −0.84% | 千指相对300当日 −0.17、五日 +1.49、二十日 −2.82 个百分点，只有周度相对强 |
| [全 A](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/market_breadth/trade_date=2026-12-11/part-28aa17c408dab3471f7b.parquet)与[周四](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/market_breadth/trade_date=2026-12-10/part-d81ef88d65c61d4c90a9.parquet) | 2,925 涨、2,479 跌、175 平，占有效 5,579 家的 52.43%、44.43%、3.14%，中位 +0.17% | 上涨比例从 83.71% 回落。站上二十日线的比例却为 66.03%（5,549 家有值），六十日线仅 20.75%（5,485 家） |
| [逐股成交](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/stock_daily/trade_date=2026-12-11/part-4019cb2d7dd95e9414ac.parquet)对[前日](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/stock_daily/trade_date=2026-12-10/part-53176c8a2d10c8201d0d.parquet) | 17,247.15 亿元，增加 2.74%。上涨股只占成交额 37.21% | 总市值最大五分之一贡献 64.97% 成交额，其中 434/1,116 家上涨。最小组 721/1,116 家上涨，只占成交额 2.25% |
| [申万一级](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/sector_rotation/trade_date=2026-12-11/part-ee857c33d304c63cd304.parquet) | 31 个中 20 个上涨。电子 −2.64%、计算机 −2.30%、通信 −1.65%，轻工制造 +1.31% | 三行业 952 股占全 A 成交额 40.99%，其中上涨股所占金额仅 17.48% |

把电子、计算机、通信剔出，余下 4,627 家的上涨家数占比为 58.57%，上涨股成交额占比从全样本的 37.21% 升到 **50.91%**。这是行业集中承压的证据。余下市场按金额也只略过半，所以很难称为全面增配。成交额按股票当日收益符号归类，买卖双方都参与成交，不能当成资金净流入。

[数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/chat/radar_stock_candidates.json)。5,583 家剔除 4 家停牌，要求成交额为正且收益有效。市值五组覆盖 5,579 家，申万一级与市值同时可比 5,218 家。要求 7—11 日复合收益和此前 4、7—10 日平均成交额可算、周五成交至少一亿元，余 2,628 家。日涨跌同时偏离两个组中位数至少 5 个百分点的上、下侧分别 99、67 家。两个方向成交额最大的恰好同属计算机、同在最大市值组。

[电科网安 002268](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/chat/stock_rows/02.csv#L91)收 24.58 元，日涨 5.04%，比行业与规模中位数高 6.15、5.53 个百分点，五日 +45.36%，成交为前五日均值 1.10 倍。[华胜天成 600410](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/chat/stock_rows/05.csv#L422)收 25.34 元，日跌 8.95%，两项差值 −7.84、−8.46 个百分点，五日 −7.85%，成交 1.21 倍。同一风格内部差异很大。[电科网安 12 月 10 日公告](https://static.cninfo.com.cn/finalpage/2026-12-10/1225717006.PDF)提示估值风险，[华胜天成 11 月 28 日公告](https://big5.sse.com.cn/site/cht/www.sse.com.cn/disclosure/listedinfo/announcement/c/new/2026-11-28/600410_20261128_ZYOS.pdf#page=3)只说明当时核查结果。单日极值不足以判断行业订单或公司盈利发生拐点。

## 最值得分辨的两种解释

**我更倾向于存量仓位调整叠加定向承接。** 最强竞争解释是小盘已有持续新增需求，期货升水提前定价。可以把两种解释拆开检验。

第一，拆开收盘升水。[现货五分钟线](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/analysis/index_intraday_5m/trade_date=2026-12-11/part-121c7fdd6bba479af1d5.parquet)与[期指五分钟线](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_intraday_5m/trade_date=2026-12-11/part-55c34f51c48f276e94b2.parquet)显示，14:55 至 15:00，中证1000 从 6,144.9127 降至 6,135.9113，IM2612 从 6,144.2 降至 6,142.6。期减现从 −0.71 变为 +6.69，最后一段扩大 7.40 点，原因是现货跌了 9.00 点、期货只跌 1.60 点。期货这一段增仓 1,006 手。周四[同一时间的现货](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/analysis/index_intraday_5m/trade_date=2026-12-10/part-a8b21bae17eb061505ce.parquet)与[合约](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_intraday_5m/trade_date=2026-12-10/part-899eddf99b6be869161a.parquet)基差从 −9.25 到 −17.10。两天均取 14:55，改善仍有 8.54 点，明显小于收盘比较的 23.78 点。不能把全天变化都推给收盘竞价。

千指最后五分钟成交占比从 1.56% 升到 2.77%，300 从 1.46% 升至 3.01%。[上交所 11 月 27 日公告](https://big5.sse.com.cn/site/cht/www.sse.com.cn/market/sseindex/diclosure/c/c_20261127_10839235.shtml)及[财联社 12 月 11 日转述中证指数调整](https://www.cls.cn/detail/2559302)显示多只指数收盘后换样，千指更换 100 只。时间重合足以要求再观察一天，不能仅凭五分钟总量认定调仓金额。

第二，查移仓。[四个到期月](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_daily/trade_date=2026-12-11/part-7396d07b24354bebdabc.parquet)对[前日同合约](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/futures_daily/trade_date=2026-12-10/part-e20c1d6e6dd14afe9e30.parquet)，依次按 2612、2701、2703、2706 列持仓变化，单位手。

| 品种 | 12 月 | 1 月 | 3 月 | 6 月 | 合计 |
|---|---:|---:|---:|---:|---:|
| IH | −4,967 | +933 | +21 | −210 | −4,223 |
| IF | −11,429 | +2,381 | −526 | +51 | −9,523 |
| IC | −17,793 | +995 | −3,375 | −1,416 | −21,589 |
| IM | −26,947 | +1,327 | −2,726 | +968 | −27,378 |

IM 其余三个月份合计还少了 431 手，移仓对不上全部减量。[11 日会员原榜](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/cffex_member_positions/trade_date=2026-12-11/part-477282881eeae894a320.parquet)及[席位聚合](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/analysis/member_concentration/trade_date=2026-12-11/part-6e639b977992dc590416.parquet)中 IM2612 多空前二十分别减 18,551 和 23,730 手。空侧减得更多，与回补相容，榜单成员并不固定，不能认定机构翻多。16 份合约只有 15 份有这两张榜，缺 IH2701，不能填零。[另一仓同日行情](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_derivatives/part-001.json)四项逐一相符。[8、10 日修订记录](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/field_quality/part-001.json)中 IF、IH、IC 共 24 个结算价仍跨仓不一，本文只用收盘和持仓作比较。

第三，最有力的反证来自 ETF。[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)对[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/etf_flow/trade_date=2026-12-10/part-c1f342987e91011d44f7.parquet)，35 只中 26 增、4 减、5 不变。按[份额变动乘当日单位净值](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/equity_features.py#L185-L202)估算净申购 204.13 亿元，事件标记均为空，折算比例缺失，不能当作逐只证实未折算。外部逐日表可对上 33 只当日份额和净值，例见[广发中证1000](https://www.etf.run/etf/SSE/560010)和[易方达创业板](https://www.etf.run/etf/SZSE/159915)，两只贡献约 54%。[159361](https://www.etf.run/etf/SZSE/159361)、[588080](https://www.etf.run/etf/SSE/588080)仅核至前日单位，剔除后仍有 175.43 亿元。[另一仓四只参考 ETF](https://github.com/farfromexact/China-Commodities-Engine/blob/fc0086a222f04391cdf1a19fb3ce06c66e286ca5/data/chat/index_derivatives/part-005.json)原始份额均与前日相同。按权益仓补采，外部逐日表也确认[510050](https://www.etf.run/etf/SSE/510050)、[510300](https://www.etf.run/etf/SSE/510300)、[510500](https://www.etf.run/etf/SSE/510500)、[512100](https://www.etf.run/etf/SSE/512100)均增份，故忽略另一仓的零变化。按[跟踪指数汇总](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/analysis/etf_index_flows/trade_date=2026-12-11/part-5b9909068145e4c71478.parquet)，中证1000 样本 57.46 亿中，广发一只约 55.38 亿。它完全可能有真实申购，也可能包含对冲和换样需要，不能认作全市场单边买盘。

[两融 11 日更新](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/margin_financing/trade_date=2026-12-11/part-f0bef18125b1f86ec0c2.parquet)按[前期可观测名单作覆盖参照](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/equity_margin.py)，沪市 1,682/1,682，深市 0/1,859，北交所 0/355。与[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/margin_financing/trade_date=2026-12-10/part-e21cd7e9a11c73d0ebcb.parquet)相比，同样本融资余额少 7.41 亿元，仅指 1,682 只。全 A 余额和变动、市场两融总额均待披露，不用它们确认去杠杆。

第四，保护需求仍有价格。[Wind 期权明细](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/options_surface/trade_date=2026-12-11/part-1c182eae40b79bd4e0b0.parquet)和[到期统计](https://github.com/farfromexact/China-Equity-Engine/blob/a087a937191b06bddda284832d71372643b9421c/data/analysis/option_expiries/trade_date=2026-12-11/part-8427856c9649ee54bb8f.parquet)中，指数期权 764 条有 667 条 IV。按现货最近有效配对执行价，12 月 18 日／1 月 15 日 HO 为 11.24%／12.56%，IO 15.66%／17.24%，MO 31.98%／32.65%。一月 MO 认购与认沽 Delta +0.272、−0.264，认购 IV 减认沽 IV 为 −4.13 个百分点。近月 IO、HO 两翼不全，IC 无同标的直接对应品种。保护昂贵与反弹能并存，不能从偏斜推出净空头。

## 下一次怎么验证

**12 月 14 日 15:00，重算全 A 上涨股成交额占比。** 仍剔除停牌、零成交与无收益样本，50% 取成交额多数线，作为本期验证条件。若过半且沪深300 收回周五五日均线 4,002.10 点，再把 IF2701 多头列入 15 日数据后的复核，周五参考收盘 3,950.8 点。若只剩剔除三行业后过半，维持轮动判断。若连剔除后也跌破一半且 300 跌破周五低点 3,952.37，取消多头。信号混合继续空仓，单靠 IM 临收盘升水不改变决定。
