# 全球跨资产 Radar｜现货跌得比期货快，追空还剩多少空间？

北京时间信息截点 2026-12-26 07:21｜研究 v28，收件规则 v26  
[权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json) `829da495c419dbd1eb55c688723b79f736f6e917`  
[商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/radar_screen.json) `a88f05855f61130293ab3aefbbdf7b037d889bec`  
中国日盘 12 月 25 日，已完成夜盘归属 28 日。海外按当地日期，文中交易窗口用北京时间。外部资料 26 日 07:21 起检索，只有截点前可见内容进入判断。

## 1. 结论

**继续空仓。周一首选等中证 1000 股指期货 2027 年 1 月合约 IM2701 反弹失败，再考虑日内空一手。** 对未来一至五日偏弱有中等把握。[周四上涨](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-24/part-f296029ef7f5a8928fbc.parquet)的 588 只成分股中，[381 只在周五跌破周三收盘水平](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)，另有 7 只恰好回到起点。但[期货](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)贴水收窄了 19.70 点。周末 24 小时没有成交窗口，最大遗憾会是周一直接破低。从周五 5904.8 到前低，扣成本只剩 3680 元，回到周四收盘则亏 23440 元。错过这段下跌可以接受。

【I1｜触发12月28日09:30后IM2701先成交至5985或以上，含触价当根在内首根收回5985下方的5分钟线完成后，下一根内按5970至5984.8可卖价试空一手；撤销成交前触及5883.4或以下、6019或以上、确认后下一根结束仍未成交或至11:30未成交，任一即撤】

## 2. 全球仪表盘

**美国利率高，风险资产却没一起下跌。** 这限制了把国内卖压外推到所有市场的理由。美国 24 日为缩短交易日，25 日圣诞休市，[纽交所](https://www.nyse.com/trade/hours-calendars)美东 24 日 13:00 收市，[CME 25 日无新结算](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/christmas-holiday-settlement-times-2026.pdf#page=1)。

### 利率与汇率

[美国财政部曲线的二次分发](https://hubtrade.co/en/yield-curve?view=tips)与[Wind 24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)两端重合值一致。实际利率取[同日 TIPS 表](https://commoditieschart.net/us-real-interest-rates)，通胀取[圣路易斯联储](https://fred.stlouisfed.org/series/T10YIE)。[美财政部动态表](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202612&type=daily_treasury_yield_curve)未返回表体。[联储 5 年](https://fred.stlouisfed.org/series/DGS5)、[30 年](https://fred.stlouisfed.org/series/DGS30)和[10 年实际](https://fred.stlouisfed.org/series/DFII10)直读更新到 22 日，用于交叉核对历史。周变化相对[17 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-17/part-eeec716dcdcad4c28667.parquet)。利率变动单位为基点。

| 美国 12 月 24 日 | 水平 | 日 / 周变化 | 含义 |
|---|---:|---:|---|
| 2 年 / 5 年 | 4.85% / 4.86% | −1 / +4，−1 / +4 | 中短端几乎水平 |
| 10 年 / 30 年 | 5.04% / 5.43% | +1 / +5，+1 / +5 | 长端仍需额外补偿 |
| 30 年减 2 年 / 10 年减 2 年 | 58 / 19 bp | 均 +2 / +1 | 小幅陡峭化 |
| 10 年实际 / 盈亏平衡通胀 | 2.87% / 2.17% | +1 / +1，0 / +4 | 一周名义上行主要来自通胀补偿，日内来自实际利率 |

[新华财经 25 日报道的纽约尾盘](https://finance.eastmoney.com/a/202612253964173949.html)为 4.855%、4.864%、5.030%、5.434%，5 年变动符号与曲线不同。不同报价时点不拼接。按 24 日曲线，10 年减 2 年也与[联储利差](https://fred.stlouisfed.org/series/T10Y2Y)相符。

[美联储 12 月 9 日](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm?v=2)加息至 4%—4.25%，[2027 年底政策利率中位数](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm)为 4.6%。2 年收益率高于当前中点 72.5 bp，不能全折成预期加息次数。期限溢价与路径无法单从两点分离。[财政部 11 月 4 日再融资安排](https://home.treasury.gov/news/press-releases/sb0678)中 12 月 2、5、7 年计划发行 690、700、440 亿美元。若拍卖弱而短端不动，更支持供给压力；若短端同步上调且美元走强，则对长久期股票和黄金都不利。

| 汇率与时点 | 最新 | 日 / 周变化 | 解释 |
|---|---:|---:|---|
| [美元指数、美元兑离岸人民币，24 日 Wind](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet) | 106.1144、6.6809 | −0.20% / +0.05%，−0.42% / −0.48% | 离岸人民币相对更强，25 日未得同口径新收盘 |
| [25 日东京 17 时](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261225.pdf#page=1)美元兑日元、欧元兑美元中点 | 161.82、1.0710 | −0.06% / +0.42%，+0.22% / −0.13% | 对比[24 日](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261224.pdf#page=1)和[18 日](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261218.pdf#page=1)，不等于纽约收盘 |

[新华社 25 日发布的前夜纽约尾市](https://www1.xinhuanet.com/fortune/20261225/8927c2c3e6054eb287b21b9e28ee59e2/c.html)美元指数 106.091，与 Wind 略异。人民币升值会压低美元计价原料的人民币成本，也抵消部分外盘黄金涨幅。它没能阻止 A 股普跌，不能把这轮卖压简单归于美元走强。

### 权益、商品与风险

下表海外价格为[24 日源日行，最晚 25 日 16:09 补核](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)，日变动对前一有效日，周变动取五个交易日。海外收盘按下一 A 股交易时段归属，不倒填 24 日中国收盘。

| 资产 | 价格 | 日 / 五日 | 对行动的意义 |
|---|---:|---:|---|
| 标普 500 / 纳斯达克 100 | 7430.93 / 28003.51 | +0.71% / +3.26%，+0.50% / +2.18% | [标普收盘报道](https://finance.eastmoney.com/a/202612253963740431.html)和[纳指数据](https://fred.stlouisfed.org/series/NASDAQ100)支持风险偏好修复，科技并未领跑 |
| VIX / [美国高收益债 OAS](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) | 14.82 / 23 日 355 bp | −5.48% / −27.28%，信用日收窄 3 bp | 暂无股债同步恐慌证据；MOVE 同日值未可靠核到 |
| [日经 225，25 日收](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-25/part-5e5a355ca849eb418f64.parquet) | 60245.04 | −0.61% / −0.39% | [日经编制方](https://indexes.nikkei.co.jp/nkave/archives/summary?dt=11272026&idx=nk225)与[18 日基准](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-18/part-1a5f43349ae49287919a.parquet)，亚洲并未照搬美国反弹 |
| COMEX 金、铜连续，美元/盎司、美元/磅 | 3651.5、5.5125 | +0.28% / −1.69%，+0.07% / +0.46% | 特定交货紧张与避险需求应分开 |
| NYMEX WTI 连续，美元/桶 | 80.63 | −0.68% / −0.67% | 仅作背景，不替代交割月或结算 |

[标普官网](https://www.spglobal.com/spdji/en//indices/equity/sp-500/)和[Cboe](https://www.cboe.com/data/quotes/vix/metrics/)动态页未能直接取到 24 日收盘行，[联储 VIX](https://fred.stlouisfed.org/series/VIXCLS)可核至 23 日 15.68。从[10 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-10/part-11e212759a6f80b3aab3.parquet)到[17 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-17/part-eeec716dcdcad4c28667.parquet)、再到[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)，10 年美债收益率逐日变化依次为 −5/−2/−2/+6/+9 和 −1/+4/0/+1/+1 bp，五次变化的样本标准差从 5.97 降至 1.87 bp。短窗实现波动无法代替期权报价。缺少同日美股广度、杠杆和债券隐含波动数据，不能宣称全面去杠杆或风险完全解除。

**油价中最容易读错的是库存。** [路透 24 日结算报道](https://www.reuters.com/business/energy/oil-prices-drop-supply-fears-recede-after-trump-rules-out-immediate-iran-action-2026-12-24/)布伦特 90.80、WTI 80.93 美元/桶，美国暂缓立即军事行动缓解了伊朗风险担忧。后者与连续收盘相差 0.30，口径不同，不当作错价。[EIA 23 日原表](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm)显示截至 18 日一周，含战略储备原油下降 283.3 万桶，战略储备下降 366.1 万桶，**商业原油反增 82.8 万桶**，汽油也增 87.7 万桶。[炼厂开工率](https://www.eia.gov/dnav/pet/PET_PNP_WIUP_DCU_NUS_4.htm)从 97.5% 到 97.6%。高开工并未带来普遍短缺，裂解利润缺同步产品报价，不从产量反推。

[上海原油 2 月、3 月](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)日收 568、564.3 元/桶，[26 日 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)为 573.1、568.2，近月升水从 3.7 扩至 4.9。航运受阻可先推高到岸成本，再影响通胀补偿。若无新增运输损失，不能仅凭国内夜盘押外盘补涨。

### 中国市场

[25 日现货](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-25/part-aaeb32b1aa31691f9796.parquet)与[同月期货](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)收盘。每格依次为现货点位、日收益、五日收益、2027 年 1 月期货收盘和基差。基差一律期货减现货。

| 指数 | 现货 | 日 / 五日 | 近月收盘 / 基差，点 | 同标的 1 月 Wind 平值 IV |
|---|---:|---:|---:|---:|
| 上证50 | 2751.70 | −0.27% / −1.11% | IH2701 2742 / −9.70 | HO 10.61% |
| 沪深300 | 3902.84 | −0.68% / −2.20% | IF2701 3885 / −17.84 | IO 14.71% |
| 中证500 | 6317.77 | −1.46% / −2.47% | IC2701 6287.8 / −29.97 | 无同标的股指期权 |
| 中证1000 | 5930.48 | −2.21% / −3.26% | IM2701 5904.8 / −25.68 | MO 30.19% |

[平值口径](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet)为最近现货收盘的有效认购认沽配对。[25 日国债期货](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/treasury_futures/latest.json) TS、TF、T、TL 的 2703 合约收 102.790、107.050、110.450、119.260，较前结 −0.030、−0.040、−0.065、−0.220 净价点。缺同合同周序列、CTD 与 DV01，不报精确久期比。债券也跌，长债没有自动对冲股票。

[回购 25 日](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/funding/latest.json)对[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-24/part-16d819594a2d9f896c7a.parquet)与[18 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cross_asset/trade_date=2026-12-18/part-1a5f43349ae49287919a.parquet)，银行间加权 DR007 为 1.3009%（+5.36 / −3.84 bp）、R007 为 1.3973%（+5.89 / +5.06 bp），上交所 GC007 收 1.440%（−1.5 / +8 bp）。R007 高出 DR007 9.64 bp，周前仅 0.74 bp，非银所在的广义资金市场相对承压。DR001 持平在 1.2125%，同组三期限未全部重复。分层能解释防御偏好，不能证明强制卖出。

**Human Attention Radar｜人类注意力雷达**

截点前 24 小时盲扫[百度](https://top.baidu.com/board?tab=realtime)、Google Trends [美国](https://trends.google.com/trending?geo=US&hl=en-US&hours=24)／[德国](https://trends.google.com/trending?geo=DE&hl=de)／[日本](https://trends.google.com/trending?geo=JP&hl=ja&hours=24)／[巴西](https://trends.google.com/trending?geo=BR&hl=pt-BR)，另看 [GitHub 日榜](https://github.com/trending)和 [HN](https://news.ycombinator.com/)。观察于 07:21 附近，另核[美](https://trends.google.com/trending?geo=US&hl=en-US&hours=168)[德](https://trends.google.com/trending?geo=DE&hl=de&hours=168)七日及[巴西四小时](https://trends.google.com/trending?geo=BR&hl=pt-BR&hours=4)窗口。榜单滚动且无统一绝对快照时间，不推断加速。美国“what stores are open on christmas”搜索 100 万以上、榜示增幅 1000%，节日查询不足以证明消费增长。

[日本榜](https://trends.google.com/trending?geo=JP&hl=ja&hours=24)「ゆうちょ銀行 不正アクセス」搜索 1 万以上，榜示增幅 1000%。日本邮储银行[25 日公告](https://www.jp-bank.japanpost.jp/aboutus/press/2026/pdf/pr26122501.pdf#page=1)明确 24 日停用国际汇款网站，早于[30 日原定维护](https://www.jp-bank.japanpost.jp/news/2026/news_id002560.html)。约 4.5 万是注册人数，确认泄露信息涉及汇款人 379 名、收款人 360 名，未确认异常汇款或波及其他服务。若每名注册人都少做一笔[收费 3000 日元的汇款](https://www.jp-bank.japanpost.jp/ryokin/rkn_others.html)，收入少 1.35 亿日元，仅相当于[11 月 13 日公布的半年合并经常收入](https://www.jp-bank.japanpost.jp/news/2026/pdf/nw26111301.pdf) 17166.47 亿日元的 0.0079%。这是敏感性，赔付和信誉损失可能更大。

25 日东京 15:30，[7182](https://finance.yahoo.co.jp/quote/7182.T/history)从 2831.5 跌至 2808 日元，[银行业 ETF 1615](https://finance.yahoo.co.jp/quote/1615.T/history)从 652.4 跌至 646.5，个股相对领先 7.4 bp。[共同社报道](https://kumanichi.com/articles/2073213)在当地 23:20，银行公告未标时分，收盘不能证明已消化。按[东证日历](https://www.jpx.co.jp/corporate/about-jpx/calendar/)及[交易时间](https://www.jpx.co.jp/equities/trading/domestic/01.html)，28 日北京时间 08:00 看同业表现。只有证实波及核心业务或出现实质损失且相对价格未充分反映，才重估空头。限于汇款网站并恢复就放弃。


## 3. 当前定价与关键分歧

**分歧一是现货的卖压能否传递给期货。** 25 日 13:45 至 15:00，[IM2701](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-25/part-337153f51bf937f0df36.parquet)从 5884.4 涨到 5904.8，持仓从 109029 增至 115544 手。[现货](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/index_intraday_5m/trade_date=2026-12-25/part-7c7194665e4eab4fbf37.parquet)同期只从 5922.3371 涨到 5930.4760。贴水缩小贡献期货反弹的 60.1%。这可能是套保需求下降，也可能是期货先看到了反弹。若现货再跌 20 点，但期货贴水从 25.676 点回到零，做空期货反而每手毛亏约 1135 元。

美股反弹、离岸人民币偏强与国内普跌同在，说明不能把外盘再跌作为这笔空头的基本假设。中国非银资金相对偏贵，长债又未提供保护，仍应防国内卖压延续。我更看重反弹能否留住涨幅。若周一这 381 家里有过半收回周三收盘水平之上，弱势延续的判断就失去主要依据。

**分歧二是铜价反映终端抢货，还是可交付供应偏少。** [25 日日收](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/latest.json)至[26 日 01:00 夜盘末根](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)，上海期货交易所沪铜 CU2701 减 CU2702 从 95690−92830＝2860 扩至 96760−93590＝3170 元/吨。同期上期能源国际铜 BC2701 减 BC2702 从 86170−83430＝2740 扩到 87210−84170＝3040 元/吨。按[交易所税价示例](https://www.shfe.com.cn/upload/ifd/20211011/1633918961952.pdf#page=54)把沪铜价差除以 1.13 作粗略比较，保税月差反而比折算值高出 209、235 元/吨。可交割品牌、地点、发票时点不同，差额不能锁定为套利利润。

[SMM 25 日 14:29 调查](https://news.metal.com/newscontent/KIF3YRVLTLPLAAS6MZHXSNT3KFLVPHU7TCDMW5A-year-end-available-supplies-continue-to-tighten-shanghai-spot-copper-premiums-surpass-4000-yuanmt-smm-shanghai-spot-copper)中上海 1 号铜对 1 月平均升水 4150 元/吨，平水铜实际成交升水 4050—4100 元/吨，但部分下游在消化旧单。两处近端一起偏贵支持交付紧张，暂不能外推为全球再通胀。新到货增加且成交升水下台阶会先削弱近月，再削弱通胀交易。

## 4. 统一机会榜

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| I1 | IM2701 空1 | IM2701=5904.8点×200@2026-12-25 15:00收盘 | 12月28日日内 | 19/16/12/12/9=68 | 非商品/中 | 待触发 | 【I1｜触发12月28日09:30后IM2701先成交至5985或以上，含触价当根在内首根收回5985下方的5分钟线完成后，下一根内按5970至5984.8可卖价试空一手；撤销成交前触及5883.4或以下、6019或以上、确认后下一根结束仍未成交或至11:30未成交，任一即撤】 |

【I1】胜在同一批股票直接显示反弹失守，卖价和认错价也有历史参照。主要扣分来自贴水修复、周末跳空和缺少该条件的样本胜率。海外风险资产修复压低了追跌的排序，非银资金分层只支持保留日内试单，没有把期限延长到过夜。

**最强的独立驱动是沪铜近月交付紧张。** 以接下来的一个日盘比较，多 1 手 CU2701、空 1 手 CU2702，[每腿 5 吨](https://www.shfe.cn/regulation/exchangerules/productrules/202512/t20251231_829954.html)，往返每吨预算 80 元（[手续费](https://hq.9qihuo.com/shouxufei/heyue/cu)约 30、滑点 40、资金 10）。在 3170 再扩一个夜盘的 310 元赚 1150 元，退回日收亏 1950 元，每承担一元该情景损失仅赚 0.59 元。要达到【I1】目标情景的 1.61 倍，按同一 2860 下行参照，须扩到约 3878。缺乏一个日盘再扩 708 的证据，若月差明显回落、到货仍紧，排序会改变。即使铜和股票的驱动不同，资金收紧也可能逼迫近月多头减仓，两笔不能互当保险。

境外最有竞争力的是日元反弹。[日本央行 18 日决议](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf#page=1)将利率升至 1.5%，21 日起生效，25 日美元兑日元仍比 18 日高 0.68。以东京 17 时 161.82 中点模拟卖美元买日元，假设双边各跨半个当时报价差，合计 0.14 日元/美元。按美日政策利率差 2.625% 粗估，持有一天另付 0.0116，实际掉期点未核。回到 18 日的 161.14 赚约 0.528，反向到 25 日高点 162.05 亏 0.382。即使一个交易日收复整周跌幅也仅 1.38 倍，七天后约 1.02 倍。若点差缩至[24 日](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261224.pdf#page=1)的 0.02，一天比值可升至 2.48。排序对假日点差很敏感，仍缺的是让汇率在一天内走回一周前位置的新催化。美债实际利率上行可能同时打击日元和黄金。除非日本政策路径出现额外上修并且价格仍有空间，不做这笔反转。

## 5. 最多三张完整研究／交易卡

### 【I1】中证 1000 的反弹在哪里失效

现货下挫而贴水缩小，持有期货空头已经付出代价。我的分歧在于，若连周四反弹起点都收不稳，仍会有人利用反弹退出。最强反证是基差继续修复并带动现货转强。因此只试一次，按价格认错，不等收盘广度。

| 项目 | 首笔与退出规则 |
|---|---|
| 工具 | IM2701 空一手，2027 年 1 月到期。[25 日 15:00](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)收 5904.8 点，结算 5909.6 点。依据[中金所休市安排，中信期货 2025-12-17 转载](https://www.citicsf.com/e-futures/content/000509/819778)及[合约表](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf#page=1)，乘数 200 元/点，最小跳动 0.2 点 |
| 触发、撤销 | 按榜中【I1】执行。可跳空开在参照价之上，最早 09:35、最晚 11:25 获得完整确认。撤销优先，无法还原先后或跳过报价区间不计成交 |
| 依据 | [24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)开盘 5985，收盘 6019。前者对应反弹起点，后者代表收复周五全部跌幅。目标取周五低点，部分回落参照[周三收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet) |
| 退出 | 成交后到 5883.4 止盈，触及 6019 止损，最迟 28 日 14:55 全平，三者取先。不加仓，不展期 |
| 成本 | [九期量化 25 日 23:43 费率快照](https://hq.9qihuo.com/shouxufei/heyue/IM)折合开仓加平今约 301 元，滑点及资金等预留约 299 元，基准合计 3 点。开仓前核费率、保证金、限幅和深度，无法核实或总成本超过 5 点不做 |

以区间不利端 5970 计算，赚的是期货回落。净损益＝（5970−买回价−3）×200 元。以计划止损损失为风险分母，空仓同期增量损益为零。

| 28 日内情景 | 买回点位 | 每手净损益 | 相对止损损失 |
|---|---:|---:|---:|
| 卖压延续 | 5883.4 | +16720 元 | +1.61 |
| 基准，部分回落到时间退出 | 5954.4 | +2520 元 | +0.24 |
| 原地结束 | 5970 | −600 元 | −0.06 |
| 修复到周四收盘 | 6019 | −10400 元 | −1.00 |
| 跳回周五高点才可平 | 6077 | −22000 元 | −2.12 |

仍有贴水可以收窄，基准只取部分回落。仅含目标和止损两种结果时，保本需 38.35% 走到目标。若盈利只到部分回落，则要 80.50%。若两种赢法占全部交易的比例分别为 p、q，余下全为止损，净期望为正须 27120p＋12920q＞10400。它解释了为何只保留有利价格下的一手尝试，不能证明统计优势。

**等待买到什么，又付出多少？** 若在[周五成交均价](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-25/part-337153f51bf937f0df36.parquet)约 5955.8 下方一跳卖空，按同一目标和止损，赚 13840 元对亏 13280 元。改到 5972 止损仅容 16.4 点，窄于周五上午五分钟振幅中位数 20.4 点。[周三均价](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-23/part-e91f20fca7ef7c2f7290.parquet)为 6031.17，[周四 10:45](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-24/part-77a1f18a0d4a4fe16bef.parquet)最高 6033.6、收 6030.8，下一根却冲至 6077.8。一次回落确认也会出错。确认后从 5984.8 滑到 5970 会少赚 2960 元，再低就放弃。按 5 点成本与最低 1.5 倍的主观要求，价格下限为（5883.4＋1.5×6019）÷2.5＋5＝5969.76。这给出了等反弹的边界。

若从周五收盘就空，达到同样的 1.5 倍需跌到 5726，意味着破低后还要跌 157.4 点。暂时拿不出足够的独立证据。换成买认沽还要支付下行偏斜，改做多大盘空小盘又会承担金融权重回吐的风险。

按 5970 一手名义 119.4 万元，保证金按 12% 和 20% 假设占用 14.33 万和 23.88 万元。以周五结算为基数，按 10% 标准限幅、首日涨停价成为次日结算基准的压力假设，封板无法退出，一个和两个涨停约亏 10.67 万和 23.67 万元，未计被迫隔夜的额外成本及取整。追加保证金可能早于恢复交易。


## 6. 黄金专题

**眼下更像实际利率约束下的配置需求。** 过去五个交易日外盘金跌 1.69%，美元指数只涨 0.05%，10 年实际利率仅升 1 bp。高实际利率能解释持有成本，单靠它解释不了这段跌幅。油价风险缓解、VIX 回落和美股反弹更支持短期避险溢价被挤出。

结构支撑来自[世界黄金协会 11 月 3 日报告](https://www.gold.org/news-and-events/press-releases/central-bank-buying-and-etf-inflows-support-gold-demand-q3)，三季度央行净买入 321 吨，同比增 42%。[12 月 21 日周报](https://www.gold.org/download/file/21490/WMM_21_Dec_2026_Twice_the_fun.pdf#page=16)显示截至 18 日当周全球黄金 ETF 增约 4.2 吨，完整数据覆盖资产的 74.3%，仍可能修订。[同份周报持仓表](https://www.gold.org/download/file/21490/WMM_21_Dec_2026_Twice_the_fun.pdf#page=15)列 COMEX 管理基金净多 341 吨。央行数据频率低，持仓披露有滞后，均不能证明圣诞周仍有边际买盘。持仓已有多头也是快速反弹假设的反证。

[沪金 2027 年 2 月 AU2702](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/commodity_context.json)从前收 788.42 跌至 25 日日收 781.72，[26 日 02:30](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/night_session/latest.json)又到 787.50 元/克，合计跌 0.12%。4 月和 6 月同期为 789.38、791.12。24 日外盘按 3651.5 美元/盎司×6.6809÷31.1034768 约合 784.33 元/克，时间与月份不同，不能据此交易内外盘价差。

[25 日上期所品种的 Wind 期权抽样](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/options/latest_shards/2026-12-25/SHFE/AU.json.gz)只覆盖 2027 年 1 月 25 日到期的 AU2702。行权价 784 的购、沽 IV 为 22.43%、22.32%。824 购和 752 沽的 Delta 为 +0.2209、−0.2718，IV 为 22.87%、23.31%。购减沽为 −0.44 个百分点，看不到上行保险最抢手的证据。本次抽样的 16 份合约都在同一到期月，无法给三至六个月结构定价。

未来一至两周，若实际利率回落、美元走弱且 ETF 继续净流入，金价却仍不能收复本周损失，就降低对配置需求的判断。若实际利率维持高位而金价和持有量同升，才更支持政策信用担忧。所谓“政策信用期权”只是比喻。

- 看好温和反弹时，三至六个月买低行权价认购、等量卖高行权价认购，放弃上方部分收益以降低净权利金。横盘耗时、事件后降波可能侵蚀价值，下跌时净支出有风险，提前退出还受两腿偏斜影响。缺同到期两腿报价，无法判断封顶收益能否覆盖成本。
- [COMEX 微型黄金](https://www.cmegroup.com/markets/microsuite/metals)每手 10 盎司，金价每变 100 美元，毛损益 1000 美元，另有美元兑人民币风险。线性合约没有权利金保护。央行买盘和夜盘收复大部分跌幅也让追空缺少余量。
- 衰退可使黄金和长债认购同时获益，供给型通胀却可能伤害长债，实际利率陡升时两者都可能亏。缺同期限报价与可靠对冲比，维持空仓。

## 7. AI专题

**芯片商的销售已变成现金，云商的利润增长还赶不上现金投入。** 以下为最近披露单季同比，十亿美元。两家公司财季结束日不同，现金购置取现金流量表，英伟达包含无形资产。

| 公司、财季末、发布日期 | 营业收入 | 营业利润 | 经营现金流 | 现金购置 |
|---|---:|---:|---:|---:|
| [英伟达 NVDA，10 月 25 日，11 月 17 日](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/) | 57.01 → 115.84 | 36.01 → 77.52 | 23.75 → 48.25 | 1.64 → 4.42 |
| [亚马逊 AMZN，9 月 30 日，10 月 29 日](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx) | 180.17 → 201.94 | 17.42 → 28.08 | 35.53 → 42.42 | 35.10 → 77.26 |

英伟达营业利润率由 63.2% 升至 66.9%。净利同比多 33.38，应收与存货多占 15.79，其他现金流调整净增加约 6.92，经营现金流多 24.50，差额含取整。扣购置及相关本金后自由现金流为 43.78。计算芯片和网络同时受益于整机交付，不能把同一批订单算成两次独立的终端需求。

亚马逊 AWS 营业利润率由 34.6% 升至 38.7%，贡献集团营业利润增量的 59.5%，剩余来自其他分部。集团现金购置同比多 42.16，经营现金流仅多约 6.90，计回处置及激励后单季自由现金流从正 1.30 变为负 33.46。按现有现金购置和处置水平，回到收支平衡需要经营现金流多约 79%。集团支出不能全归 AWS。新容量上线后，若收入增速和利润率保持而购置放缓，缺口可缩小。若利用率下行、折旧上升，利润才会跟随承压。

上游设备有另一种收入来源。[阿斯麦 10 月 14 日](https://www.investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026)披露存量设备管理收入 33 亿欧元，在新增设备放缓时仍有服务需求。[维谛 10 月 28 日业绩](https://www.sec.gov/Archives/edgar/data/1674101/000162828026067707/q32026exhibit991vrt10282026.htm)中有机销售增长 55%，供电和冷却能先于终端付费放量，扩建若延期也会先受影响。[微软同日电话会](https://www.microsoft.com/en-us/Investor/events/fy-2027/earnings-fy-2027-q1)称 Copilot 等提升每用户收入，部分第三方容量交付却有延迟。软件有付费迹象，尚不足以证明每一笔扩建都能收回成本。

**真正可能改变芯片估值的是客户融资与回款。** [英伟达 12 月 9 日 10-Q 附注 10 及第 4 项](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)显示，部分云商买其设备，公司也承诺购买云服务，约 320 亿美元的承诺会随第三方使用等减少。SB Energy 项下约 4.25 GW 的 OpenAI 租约相关担保上限 1050 亿美元，融资、建设交付、租约生效和违约等条件影响赔付。不能把采购与担保相加当作损失。公司认定披露控制无效，经追加程序后仍认为报表公允。若终端使用率不足，回款变慢和承诺负担可能同时出现。

按[Global X 12 月 24 日持仓市价](https://www.globalxetfs.com/funds/xylg?id=0)每股 141.83 美元及季度稀释股数 241.86 亿粗估，假设年化自由现金流收益率要求 5%，每季须有 428.8 亿美元，略低于本季 437.8 亿，上季仅约 213.4 亿，上年同期约 220.9 亿。若要求 6%，每季须有 514.5 亿。前者很依赖维持高现金流，后者即使本季没有恶化也会产生估值压力。按下季指引中点收入 1300 亿、毛利率 71.5%、营业费用 110 亿粗算，营业利润约 819.5 亿美元，且多一周。验证要看每周交付、应收和存货占用。

暂不做多芯片空云商。削减扩建可先改善云商现金流、再减少芯片订单，两腿会一起亏。未取得能隔离上述敞口的一对 ETF 同日成分权重和匹配期限的期权价格，不用行业名称代理现金回报，也不给未经定价的期权组合排位。


## 8. 中国股指与公司专题

**大盘相对抗跌能经受换样检验，能否继续靠它对冲则取决于金融股。** [权益仓期货](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)与[商品仓逐张原件](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/latest.json)的 16 份合约，25 日日盘收盘、结算、成交量和持仓逐项一致。下表按[指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-25/part-aaeb32b1aa31691f9796.parquet)、[1 月固定合约历史](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/radar_history.json)与[12 月 18 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)等交易日收盘计算，收益均为百分比，量仓单位手，跨期单位点。20 日基准为 11 月 27 日。

| 指数与 2027 年 1 月期货 | 现货 1 / 3 / 5 / 20 日 | 期货 1 / 3 / 5 / 20 日 | 1 月成交 / 持仓 / 日增 | 四个合约月合计持仓 / 日增 | 1 月减 3 月 |
|---|---|---|---:|---:|---:|
| 上证50 IH | −0.27 / −0.49 / −1.11 / −2.93 | −0.02 / −0.38 / −0.89 / −2.63 | 11037 / 22207 / −19 | 94503 / +3006 | 35.6 |
| 沪深300 IF | −0.68 / −1.36 / −2.20 / −3.94 | −0.56 / −1.29 / −2.04 / −4.15 | 24334 / 64469 / +2282 | 290540 / +8837 | 48.0 |
| 中证500 IC | −1.46 / −2.58 / −2.47 / +0.07 | −1.27 / −2.45 / −2.19 / +0.36 | 30349 / 62974 / +2343 | 275868 / +10303 | 106.2 |
| 中证1000 IM | −2.21 / −3.30 / −3.26 / −0.88 | −1.90 / −3.19 / −3.06 / +0.02 | 61221 / 115544 / +5235 | 509737 / +30582 | 97.6 |

1、2、3、6 月合计增仓中，IM2703 一个月份就占 18956 手。[当日各自前二十席位](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cffex_member_positions/trade_date=2026-12-25/part-c374cf10bc90ae0325c0.parquet)多、空分别增 15763、15300 手，无法识别为单边开空。[3 月基差](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_basis_spread/trade_date=2026-12-25/part-33d4c579ff0fb71ad3d6.parquet)依次为 −45.30、−65.84、−136.17、−123.28 点。卖 3 月 IM 多承受 97.6 点贴水，若改空近买远，主要赚月差收窄，周五从[前日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)的 102.8 点已缩小 5.2 点。远月也会跟跌，不足以替代方向单。

### 大盘的优势有多稳

[周五全 A](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-25/part-dfd280a3da56dd1c4cc1.parquet)有 735/5577 家上涨，成交 12349.95 亿元，上涨股占成交的 24.50%，[前一日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-24/part-d5434910042db23b2ee1.parquet)为 64.12%。[申万一级行业](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/sector_rotation/trade_date=2026-12-25/part-7ed6f3ef07e242d88909.parquet)中电子跌 3.89%、通信跌 3.51%，银行涨 0.75%、非银涨 0.82%。剔除前两者，行业可识别股仍只有 681/4596 家上涨。剔除后两者，300 和千指的上涨股成交额占比却为 21.61% 和 25.83%，从大盘领先翻成落后。这是行业剔除测试，不能当成官方指数点数归因。

固定[周五成交与收益](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)，换用[调样前 11 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[调样后 14 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)成分。各格为上涨家数/有效家数、上涨股成交占比。

| 指数 | 旧名单 | 共同留样 | 新名单 | 新入 / 剔除 |
|---|---|---|---|---|
| 上证50 | 24/50，48.42% | 21/45，47.52% | 21/50，42.00% | 5/5 |
| 沪深300 | 122/300，35.68% | 109/270，35.29% | 109/300，31.33% | 30/30 |
| 中证500 | 141/500，23.25% | 140/450，28.63% | 153/500，27.92% | 50/50 |
| 中证1000 | 196/1000，25.64% | 184/900，25.98% | 198/1000，26.36% | 100/100 |

500 对千指的金额优势由 −2.39 个百分点变为 +1.56，300 对千指则一直领先。市值最小 1000 家与千指没有交集，市值最大 300 家与 300 指数重合 257 家。再固定[周四上涨股](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-24/part-f296029ef7f5a8928fbc.parquet)，两天收益连乘严格跌破周三收盘的千指成分占 381/588，300 占 67/143。按这批股票周五成交额再算，分别只占 48.42%、56.83%，各去前三大成交股又变为 51.42%、50.63%。多 IF 空 IM 会把结果押在少数权重股上，单做 IM 更贴近反弹失守的判断。

[23 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-23/part-6d2c8c6874ca4e734798.parquet)至[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-24/part-51948924956957e9fdd5.parquet)份额之差乘 24 日单位净值，35 只 ETF 可算。千指组净申购约 11.59 亿元，去掉 159845 后转为净赎回 16.59 亿元。300 组净申购约 31.45 亿元，去掉 510300 后仅余 2.05 亿元。前一日摘要与明细可用数不符，以逐只复算为准。[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-25/part-e11449a5a1e5eea1a860.parquet)截至 16:11 无一只当日份额与净值同时确认。[24 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-24/part-cd1031951364772e5f2c.parquet)3898 家可比余额减少 13.97 亿元，[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-25/part-4ffa9f0c5898de86e011.parquet)有效数为零，缺同日两融总额。不能把周五卖压归给某类机构。人民币相对坚挺限制外流解释，回购分层和长债回落则保留国内资金压力的可能。

### 期权买了什么

[股指模型摘要](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/radar_latest.json)、[两日记录](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/radar_history.json)均为 separate_prices_v3，默认收盘口径，每个到期月 14 份样本。年化波动率和两翼差已从小数转换。收盘偏斜按购减沽，要求两个 Delta 与目标的距离各不超过 0.05，结算另用[逐合约明细](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/latest.json)。

| 1 月系列 | 24 日 → 25 日收盘平值 IV | 25 日结算平值 IV | 收盘两翼 Delta | 收盘 RR25 / BF25，百分点 | 3 月收盘平值 IV |
|---|---:|---:|---|---|---:|
| HO | 10.759% → 10.642% | 10.633% | +0.2325 / −0.2599 | −0.369 / +0.422 | 13.065% |
| IO | 15.088% → 14.764% | 14.759% | +0.2274 / −0.2597 | −0.748 / +0.667 | 16.226% |
| MO | 28.984% → 30.282% | 30.287% | +0.2549 / −0.3063 | 沽腿超界，不报 | 27.708% |

MO 结算沽腿 −0.3069 同样不合格。1 月样本 Gamma 持仓集中在 6200，不能反推做市商净方向。另按[权益仓 25 日 Wind](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)的 1 月 15 日到期全组 54/54 个有效 IV，6200 购、5600 沽 Delta 为 +0.2549、−0.2392，购减沽为 28.62%−33.67%＝−5.05 个百分点。与商品仓选腿不同，不能拼接。[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-24/part-555ec03de6923816fb59.parquet)为 53/54 有效，固定 5900 购沽均值从 30.235% 到 30.19%，[滚动平值](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-24/part-e0d90cd892d4c4433033.parquet)却从 6100 换到 5900，看起来从 28.59% 升到 30.19%。不愿为这次换档支付深虚值沽的保险费。买沽价差能降低成本，却封住破位收益，横盘耗时和隐波回落仍可使看对小跌的人亏钱。没有周一确认后的同步报价，不给出虚构的权利金损益。

### 两家公司的利润与回款

**数据仓全量筛选，本轮核对原始行值。** [八份明细及筛选规则](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_stock_candidates.json)共 5585 个不同代码，25 日最晚取得 16:09:52。去掉 8 家停牌，5577 家成交、收益、市值有效，363 家缺行业。余下 5214 家再要求 21—25 日收益、前五日均额可算且当日成交至少 1 亿元，得 2279 家。同时高于或低于行业、市值五分组当日中位数至少 5 个百分点的有 130、139 家。取两端成交最大者。以下为按代码查到的季报和公告，不能保证覆盖截至 25 日的全部临时披露。两家均不入榜。

**[电科网安 002268.SZ](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/02.csv#L90)** 收 28.55 元，涨 5.16%，超行业、同市值组 8.00、6.21 个百分点，五日仍领先 5.89、4.91 个百分点。[10 月 30 日三季报](https://disc.static.szse.cn/disc/disk03/finalpage/2026-10-30/8c9e86c0-f14f-444a-ba96-579504ef93b1.PDF#page=1)显示，前三季同比，收入从 7.57 亿降至 6.46 亿元，毛利率从 43.82% 降至 37.50%。按去年毛利率，收入下降少赚约 0.49 亿，毛利率下降再少约 0.41 亿。归母亏 2.13 亿，扣非亏 2.32 亿，非经常项目净贡献约 0.19 亿。

经营现金净额从 −2.63 亿到 −5.41 亿。[现金流量表](https://disc.static.szse.cn/disc/disk03/finalpage/2026-10-30/8c9e86c0-f14f-444a-ba96-579504ef93b1.PDF#page=8)显示，流入增 0.725 亿，购货和其他经营付现分别多 2.801 亿、1.910 亿，职工付现和税费分别少 1.043 亿、0.167 亿。扣长期资产购置约 0.46 亿，仍缺 5.87 亿。存货比年初增 4.96 亿，合同负债增 2.47 亿。备货若顺利验收可释放现金，若延期则占压更大。[12 月 22 日异动公告](https://static.cninfo.com.cn/finalpage/2026-12-22/1225737093.PDF#page=1)所涉新业务尚无收入，按其 29.65 元对应静态市盈率 434.75 倍同分母折到周五约 419 倍。静态盈利基数太小，先核年末交付、毛利和回款。行业 ETF 无法表达单个合同验收，直接持股又先承担估值风险，选择空仓。

**[瑞芯微 603893.SH](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/07.csv#L245)** 收 213.21 元，跌 10%，落后行业和市值组 5.26、8.95 个百分点，五日相对行业仅落后 0.34 个百分点。[10 月 27 日三季报](https://static.cninfo.com.cn/finalpage/2026-10-27/1225627336.PDF#page=1)及[交易所公告入口](https://www.sse.com.cn/assortment/stock/list/info/announcement/index.shtml?productId=603893)中可核前三季收入同比从 31.41 亿升至 44.49 亿元，毛利率从 41.77% 升至 46.37%。收入增加按旧毛利率贡献 5.46 亿毛利，毛利率改善贡献 2.04 亿。未将收入增量硬拆为销量和提价。归母从 7.80 亿增至 13.32 亿，扣非 13.01 亿，非经常净贡献约 0.31 亿。

经营现金从 8.47 亿到 8.82 亿，[经营流入](https://static.cninfo.com.cn/finalpage/2026-10-27/1225627336.PDF#page=11)增 13.74 亿，购货、职工、税费、其他付现分别多 11.13 亿、1.60 亿、0.53 亿、0.13 亿，几乎用完增量。存货比年初增 6.30 亿，扣长期资产购置后只余约 5.48 亿。以市值 902.72 亿元反推，若给当年盈利 40 倍或 60 倍，四季度分别须赚约 9.25 亿或 1.72 亿，三季度是 4.73 亿。倍数只是情景。直接股票最能体现库存转销售的弹性，若库存周转和回款不改善，也最易同时受估值与利润挤压。未见足以把一天跌幅解释为独立错价的证据，个股和行业 ETF 都不抄底。

## 9. 未来24小时／7天风险与下一窗口地图

**未来 24 小时没有上述候选的合法成交窗口。** 周末意外先改变周一开盘位置，跳过入场区间就接受错过。下表为北京时间，海外另标当地时间，未知市场预期不填共识。

| 北京时间 | 窗口与依据 | 哪种结果会改变判断 |
|---|---|---|
| 28 日 07:00、07:50 | [微型黄金](https://www.cmegroup.com/markets/microsuite/metals)按芝加哥 27 日周日 17:00 常规开市，[日本央行日历](https://www.boj.or.jp/en/about/calendar)东京 28 日 08:50 意见摘要 | 先看黄金对假日消息的反应。日央行已升息，只有更快的后续紧缩信号才改变日元判断 |
| 28 日 08:00、09:00、09:30 | 东京股票 09:00 当地开盘，[上期所](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)铜日盘续市，中金所股指连续交易 | 邮储看相对银行表现。铜看近月溢价与到货。[伦敦 28 日仍休市](https://www.lme.com/en/trading/trading-venues/trading-times)，暂缺伦铜确认。股指按【I1】 |
| 28 日 15:00 后、22:30 | A 股收盘复查，纽约 28 日 09:30 现货开盘 | 比较修复家数与成交额，随后看美股反弹能否延续，不能把晚间价格倒填到日盘 |
| 28—30 日，按美国当地 28、29 日安排换算 | [美国财政部暂定拍卖日程](https://home.treasury.gov/system/files/221/Tentative-Auction-Schedule.pdf#page=1)，先 2 年和 5 年，再 7 年，准确钟点未核 | 发行规模已预告。相对发行前交易收益率明显走高且长端独弱才强化供给解释，短端一起跳升重审政策路径 |
| 30 日 23:30 | [EIA 周报日历](https://www.eia.gov/petroleum/supply/weekly/schedule.php)常规美东周三 10:30 | 只看商业库存和成品油是否同去库，战略储备单独下降不升级供需判断 |
| 31 日 03:00 | [联储 12 月会议纪要](https://www.federalreserve.gov/newsevents/2026-december.htm)，美东 30 日 14:00 | 若支持进一步紧缩的范围扩大且实际利率上行，下调黄金和高估值成长吸引力 |
| 31 日日收前 | [铜 1 月持仓调整提示](https://www.ciccfutures.com.cn/ywdt/93659.jhtml)及[元旦交易安排](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834543.html)，当晚无上期所夜盘 | 交割约束可能压过现货逻辑，不将年末挤压直接外推到节后 |

本周没有核到足以改变上述首选的重点公司定期业绩时点。若公司更新客户付款、担保或交付安排，先重算可回收现金，再判断估值。

## 10. 最终行动四行

A. 继续空仓，最可能错过【I1】对应的下跌，但追空到前低的空间过小。  
B. 【I1】只决定下一次是否试空一手，按第五章退出，不加仓。  
C. 12 月 28 日收盘看 381 家中能否有至少 191 家收复周三收盘水平并站到其上，过半即将偏弱判断调回中性。  
D. 回避追买沪铜近月价差和深虚值股指认沽，前者已计入交付紧张，后者须额外支付偏斜溢价。
