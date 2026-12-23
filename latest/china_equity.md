# A 股收盘 Radar｜银行领涨、上证50近乎收平，大小盘差价还值得做吗？

交易日 2026-12-23，北京时间信息截点 2026-12-23 17:21。权益仓 f2ff0571214b7332a44fb6b0309ef26bedf58f2d，商品仓 6dacc74072b3ad9c9982e9528dfe15078d48f5aa。行情为当日日盘，Wind 各模块实际取得时间见下文。

## 1. 市场判断

**继续空仓，明早只在大小盘价差回撤后重新走强时试一组。** 多一手沪深300股指期货 IF2701、空一手中证1000股指期货 IM2701，均为 2027 年 1 月。每组价差 D＝300×IF−200×IM，单位为元，D 上升获利。按[两份合约的收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet) 3911.2 和 5954.4 算，D 为 −17520，距今天 5 分钟收值最高处只剩 2320 元。扣 1600 元后只余 **720 元**，若回落至上午整理区，按计划认错要亏 15900 元。这里不追。

【A1｜触发12月24日上午D的5分钟收值先≤−27880再上穿−27880，随后同步买入价差在−27880至−27000元且总成本≤1600元；撤销入场前同步退出价差≤−31820或≥−15200元，或到11:30】

我对未来 1–5 日的基准判断是大盘相对抗跌、小盘先有反抽，确信度中等。今天[全 A 上涨股只有 717/5575](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/market_breadth/trade_date=2026-12-23/part-6d4708d26001555ba754.parquet)，但上证 50 也仅 24/50 家上涨。银行对大盘的支撑很强，不能推到大盘绝对上涨。昨日 ETF 样本有一只大额申购，今天尚不能确认申购延续。最易错过的是 IM 不反抽就继续落后，按 IF 不动、IM 再跌 30 点，持到该处可净赚 4400 元。这个压力情景须穿过原止盈位，本方案在当前参考价试错且守原目标只能拿 720 元。

## 2. 市场内部发生了什么

**先发生的是全市场回落，大小盘强弱是在下跌中拉开的。** [指数行情](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/index_daily/trade_date=2026-12-23/part-12236ab44f1e8c19c398.parquet)17:01:20 取齐 7 条。[广度](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/market_breadth/trade_date=2026-12-23/part-6d4708d26001555ba754.parquet)17:01:35 更新。下表指数为收盘对前收，成交占比为上涨股成交额除以有收益样本总成交额，均为百分数。

| 样本 | 收盘点 | 当日 | 3日 | 5日 | 20日 | 上涨/有效 | 上涨股成交占比 | 个股收益中位数 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 上证50 | 2764.63 | −0.02 | −0.64 | −0.47 | +0.46 | 24/50 | 43.54 | −0.03 |
| 沪深300 | 3929.45 | −0.68 | −1.53 | −1.65 | +0.80 | 105/300 | 30.20 | −0.73 |
| 中证500 | 6376.70 | −1.67 | −1.56 | −2.83 | +8.26 | 101/499 | 20.32 | −1.46 |
| 中证1000 | 5994.34 | −2.26 | −2.22 | −3.20 | +8.17 | 139/1000 | 18.90 | −2.01 |
| 全A | — | — | — | — | — | 717/5575 | 24.20 | −2.43 |

[21 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/market_breadth/trade_date=2026-12-21/part-1713defff43b98fb776c.parquet)、[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/market_breadth/trade_date=2026-12-22/part-c96102e1fc8edd395996.parquet)、23 日的全 A 上涨占比依次为 84.56%、19.39%、12.86%。站上 20 日线的比例从 74.89% 降至 58.27% 再到 35.95%（分母 5551、5550、5552）。昨天新高/新低 752/173，今天 321/537。今天涨跌停各 35 家，5575 家有标记。成交 1.319 万亿元，较昨 1.443 万亿少约 8.60%。弱势由少数高波动股扩至大量普通股票，跌停数仍不足以支持全市场被迫卖出。

[申万行业分区](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/sector_rotation/trade_date=2026-12-23/part-95376cfd62b68eda40e3.parquet)17:01:50 取得 156 行，155 条有效，缺林业Ⅱ，一级 31 个齐全。仅银行、石油石化、煤炭、交通运输收涨。银行 +1.34%，40 涨 0 跌。通信 −3.98%、电子 −3.13%，五日已跌 9.55%、7.16%。剔除这六个行业和行业缺失股，其余仍只有 529/4349 上涨，上涨股成交占 25.60%。剔除银行后，300 与 1000 各为 81/276、128/987，上涨股成交占 23.96% 和 18.32%，领先收窄到 5.64 个百分点。

**换成旧成分，今天的强弱仍成立。** 用[12 月 11 日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)与[14 日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)按代码交叉，核实与[23 日名单和成交](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/stock_daily/trade_date=2026-12-23/part-50da0d4b82cea5bb5bda.parquet)一致的是新名单。固定今天的交易过滤。每格依次列上涨/有效和上涨股成交占比。

| 指数 | 剔除／新增家数 | 旧名单 | 共同留样 | 新名单 |
|---|---:|---:|---:|---:|
| 50 | 5／5 | 25/50 · 49.53% | 23/45 · 48.93% | 24/50 · 43.54% |
| 300 | 30／30 | 105/300 · 32.67% | 99/270 · 32.97% | 105/300 · 30.20% |
| 500 | 50／50 | 98/499 · 19.66% | 92/449 · 21.08% | 101/499 · 20.32% |
| 1000 | 100／100 | 140/1000 · 17.61% | 130/900 · 19.36% | 139/1000 · 18.90% |

四者排序没变。300 与 1000 的成交参与差从 15.06 缩到 11.30 个百分点。市值最大的 300 家只与沪深 300 重合 259 家，最小的 1000 家与中证 1000 **重合零家**，后者 49/997 的冷清不能代替 IM 标的。同行业内两指数有效股票各至少三只的 23 组中，300 有 20 组上涨率领先、18 组成交参与率领先。

**换起点，持续性却大幅变弱。** 按[五日连乘与市值分组](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/chat/radar_stock_candidates.json)，对固定 23 日样本逐股算 (1＋五日收益)/(1＋今日收益)−1。12 月 17–22 日，300 与 1000 有效 300、999 家，中位数 −0.24%、−0.63%，差只有 0.39 个百分点。固定最低和最高市值五分位各 1115 家，同一行业两端均至少五家的 24 组里，前四日小端仅 2 组落后，今天 24 组全落后。中证 1000 过去 20 日仍赢 300 达 7.37 个百分点。今天的冲击可以跨行业，也可能是一次拥挤交易的快速回吐。

数据仓全量筛选，本轮核对原始行值。5584 个不重复代码、8 份各 698 行，剔除 9 家停牌，717 涨、4815 跌、43 平。有效正市值组 5575，行业可比 5213。行情最晚 17:01:48，五日收益有效 5570，成交额对过去五日均值有效 5569。要求两组均可比、历史齐、成交至少一亿元，2348 家中相对两组当日中位数均超出正负 5 个百分点的强弱两端各 120、75 家。各取成交额最大者。

- [摩尔线程 688795，第 311 行](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/chat/stock_rows/08.csv#L311)涨 5.09%，超电子和同市值组 8.81、6.44 个百分点，五日 +8.44%，成交为此前五日均值 1.32 倍。电子行业内仍有集中买盘，不能据此上调整个板块。
- [二六三 002467，第 275 行](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/chat/stock_rows/02.csv#L275)跌 8.77%，落后通信和同市值组 5.02、6.67 个百分点，五日却只跌 0.15%，两组相对收益仍为正。今天的抛压含前期强势股回吐。两项均不单独开仓。

## 3. 最值得分辨的两种解释

**我更倾向于短期风险收缩，最强反例是几只大 ETF 与银行暂时托高了大盘。** 如果只有大额申购在起作用，剔银行、固定行业后不该仍有如此广的参与差。但 ETF 证据确实很集中。

[当日份额及净值](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/etf_flow/trade_date=2026-12-23/part-9f934e41a1a965e3744e.parquet)17:02:34 仍是 0/35 确认。[摘要](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/chat/radar_screen.json)的前日样本可用数也显示 0，回查[22 日源分区](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/etf_flow/trade_date=2026-12-22/part-b92adfdd4ca87458bc08.parquet)，35 行净值均确认、异常标记均空，23 日 17:00:29 补齐。逐只以份额变化（份）乘净值（元）复算，与分区估值相符。下表仅说明 **22 日**，每组五只，单位亿元，集中度分母是组内绝对额之和。

| 跟踪指数 | 估算净申购 | 最大绝对贡献产品 | 占比 | 剔除后 |
|---|---:|---|---:|---:|
| 上证50 | +30.26 | 510050 | 99.21% | −0.24 |
| 沪深300 | +121.84 | 510300 | 96.93% | −1.11 |
| 中证500 | −16.83 | 510500 | 57.26% | +16.59 |
| 中证1000 | −46.24 | 512100 | 41.33% | −27.13 |
| 中证A500 | −9.06 | 563360 | 48.84% | −4.26 |
| 科创50 | +37.42 | 588080 | 69.08% | +11.57 |
| 创业板指 | +24.40 | 159952 | 48.37% | +12.60 |

510300 增 30.474 亿份×4.035 元，贡献 122.96 亿元，35 只合计 +141.78 亿。更扎实的证据在赎回一侧，中证 1000 剔去最大一只仍净赎回。谁在买、是否对冲，份额本身回答不了。

[22 日融资与 EDB](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/margin_financing/trade_date=2026-12-22/part-cc0f69e8ec89e0cd23d1.parquet)23 日 17:00:41 更新，3897 家共同样本融资余额 20564.96 亿，买入 1137.35 亿减偿还 1225.34 亿为 −87.99 亿，与同样本余额变动相符。300 组净偿还 58.71 亿，1000 组净买入 4.66 亿，这一点反对小盘单方面去杠杆。独立 EDB 全市场两融余额为 22231.30 亿元。[23 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/margin_financing/trade_date=2026-12-23/part-f525608eddcb63c8d1b7.parquet)逐股与 EDB 都待披露。

[23 日期指](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet)较[22 日](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_daily/trade_date=2026-12-22/part-f62ed1426ce6b347ce2e.parquet)，按 2701、2702、2703、2706 顺序，IM 各增 2861、1360、8947、1693 手，合计 +14861，不能由这四个月之间的移仓单独解释。IF 为 +391、+1314、−1316、+392，合计 +781。IH、IC 合计 −1570、+3200。两仓[日终原件](https://github.com/farfromexact/China-Commodities-Engine/blob/6dacc74072b3ad9c9982e9528dfe15078d48f5aa/data/index_derivatives/latest.json)16 份合约收、结、量、仓相符。[会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/cffex_member_positions/trade_date=2026-12-23/part-c7686ef7c03a07ec857d.parquet)IM2701 多空各前 20 席分别增 2894、1827 手，2703 分别增 7899、6199 手。两边名单不完全重叠，不能据此推定净空或回补。

[1 月 15 日期权期限表](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/analysis/option_expiries/trade_date=2026-12-23/part-f4952ff721204bc316a4.parquet)及[逐腿行情](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/options_surface/trade_date=2026-12-23/part-53843192d78b4ffb01e2.parquet)最晚 17:02:54。Wind 按现货最近有效配对取均值，HO/IO/MO 的执行价 2750/3950/6000，年化 IV 11.55%/15.255%/30.56%，25Δ 认购减认沽为 −0.28/−0.96/−4.46 个百分点。MO 的 6300 购与 5600 沽 Δ 为 +0.2438/−0.2265，2、3 月平值降至 29.735%、28.46%。短期保护贵，买沽还要跑赢时间损耗。IC 没有同标的中金所期权。

今天恰逢[沪](https://www.sse.com.cn/assortment/options/disclo/update/c/c_20261216_10840948.shtml)、[深](https://www.szse.cn/option/notice/notify/t20261217_624453.html?updatetime=short) ETF 期权 12 月到期。用同一张期限表，沪市 510500 减 510300 的当月平值 IV 差 +75.14 个百分点，深市 159922 减 159919 却是 −30.36。换成同日看到的 1 月 27 日到期，分别 +11.975、+11.945。到期时剩余时间太短，微小报价差和执行价选择会扭曲反推，不能把当月异象当成方向信号。

## 4. 下一次怎么验证

**主观察是 24 日收盘后，固定今天两套指数名单重算上涨率差。** 若 300 领先仍超过今天 21.1 个百分点的一半，支持短期延续。若转负，撤回持续性判断。落在 0 至 10.55 之间，或两组上涨股成交占比反向，按混合处理。阈值是本期检验假设。辅助只看成交占比差和同日 ETF 剔除最大单只后的方向。三者只用于解释和决定是否值得重估后续风险，不否决上午第一笔，本案不自动加仓。

按[5 分钟配对](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_intraday_5m/trade_date=2026-12-23/part-e91f20fca7ef7c2f7290.parquet)，23 日有 48 个共同时间点，10:35、13:25、14:20 的 D 是 −31820、−27880、−15200 元。把下午相对走强最初的区域作为回试点。直接接回撤无法分辨反转，所以要求先跌回、再收复。若一直走强而不回试，放弃。以上价位是本次路径假设，没有回测胜率。

[中金所休市安排](https://www.citicsf.com/e-futures/content/000509/819778)（2025-12-17，中信期货转载）及[股指细则](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/l6qSBL4l8kHvTpes.pdf#page=1)（2022-07-18）对应北京时间 12 月 24 日 09:25 开始集合竞价，09:30–11:30、13:00–15:00 连续竞价，两腿均无夜盘。只看 24 日上午。信号 D 用两份同一时标、均有成交的 5 分钟收盘配对，至少先后两根，09:35 首读、最快 09:40 那根公布后才有资格。买入价差用 IF 卖一和 IM 买一，退出价差用反向一档，两腿须同步足量。开市起每次同步报价先查撤销，撤销优先且不重启。首次上穿后若信号又回到线下，不再追，等新的上穿。两腿不能同时完成就平掉孤腿，计入实际损失。成交后按同步退出价差到 −15200 止盈、到 −31820 止损，触及即平，最迟 12 月 25 日 14:55 平两腿，不展期。

总成本条件指入场时可估计的全程预算，实际损失没有封顶。按[中银国际期货 12/16 费表](https://bocifco.com/newsinfo.aspx?cid=7&id=49925)示例，开仓万分之 0.92、平今 2.99、平昨 0.92。以参考名义合计 236.424 万元、每腿每边各一跳滑点合 200 元计，平今往返约 1,124 元，隔夜约 635 元。统一按 1,600 元算，含额外冲击和假设年息 3% 的两日资金约 58 元。[华创期货 12/23 15:19 发布的次日表](https://www.hcqh.net/news/view/20369)列两腿交易所 12%、公司 15%、限幅 10%。以结算 3911.6、5956.8 计，不抵扣约占 28.38 万或 35.47 万元，实际按适用条款核价。

按入场较差端 −27000，IF 维持 3911.2 时对应 IM 6001.8，信号先于可成交报价。回到今日收盘净赚 7880 元，回到日内强点净赚 10200 元，认错净亏 6420 元，不动亏 1600 元。目标与止损二态净比 1.59，保本胜率 38.63%，时间退出也可能发生。若只能恢复到收盘，净比降到 1.23。若跳回[22 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_intraday_5m/trade_date=2026-12-22/part-ad2af618ea6947206e99.parquet)的 −39160 元，亏 13760 元。极端情况下两腿反向各走一个 10% 板，按昨结算基准毛冲击约 23.65 万元，两次同幅约 47.31 万元。追加保证金和单腿无法平仓均可能使损失突破计划。

[现货与期货基差](https://github.com/farfromexact/China-Equity-Engine/blob/f2ff0571214b7332a44fb6b0309ef26bedf58f2d/data/futures_basis_spread/trade_date=2026-12-23/part-2421977702de99c022da.parquet)显示 IF、IM 近月贴水 18.249、39.9403 点。若两者一起收敛，今天的组合先损失 2513 元。即使 300 不动而 1000 下跌 0.2%，也只贡献约 2398 元，仍不够补基差和成本。首笔只承担相对抛压在回试后重现的风险，贴水本身不提供买点。
