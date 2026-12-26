# A 股收盘 Radar｜反弹一天后，谁还守得住周三的价格？

交易日 2026-12-25，信息截点北京时间 2026-12-26 12:53。[权益仓](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json) `829da495c419dbd1eb55c688723b79f736f6e917`， [商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/chat/radar_screen.json) `a88f05855f61130293ab3aefbbdf7b037d889bec`。行情为 Wind，同一版本重算。

## 市场判断

**继续空仓。未来一至五个交易日偏弱，最强现价候选是空 IM2701，更愿意做的是中证 1000 一月期指反弹空，确信中等。** [周五 IM2701](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)收 5904.8。现价追空到前低 5883.4 只赚 2780 元，回到 6019 却要亏 24340 元。未来 24 小时[休市，按 2025 年 12 月 17 日中金所通知](https://www.citicsf.com/e-futures/content/000509/819778)，无法抢到周末消息前的价格。周一直接续跌会失去这一段。反弹到上周五成交均价附近、现货还没收复周三收盘时，才愿承担一手风险。

【I2｜触发28日09:30至10:30首次买一5956–5960且现货<5994.34；撤销当日先成交≤5883.4或≥6019、现货先达5994.34、记录不全、首次未成或到时】

[25 日广度](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-25/part-dfd280a3da56dd1c4cc1.parquet)为 735 涨、4788 跌、54 平，5577 个有效收益中仅 13.18% 上涨。[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-24/part-d5434910042db23b2ee1.parquet)上涨过半，20 日收盘新低家数却已升到 979。周五扩大到 2759，说明周四的回升没能修复大量股票的中期损伤。ETF 和融资尚不能证明周五出现增量承接或集体赎回。成交、持仓与资金申赎各有独立口径。周五期指日线、五分钟线、会员榜及期权原件最晚取得分别为 16:10:04、16:10:26、16:11:08、16:11:32。

## 市场内部发生了什么

[25 日指数](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-25/part-aaeb32b1aa31691f9796.parquet) 16:09:28 取得，广度 16:09:36、逐股行情最晚 16:09:52、[申万行业](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/sector_rotation/trade_date=2026-12-25/part-7ed6f3ef07e242d88909.parquet) 16:09:55。指数换手字段 0/7，以个股成交额核活跃度。

|现货|收盘点|1日 / 3日 / 5日 / 20日，%|上涨家数|上涨股成交额占比|
|---|---:|---|---:|---:|
|上证50|2751.70|−0.27 / −0.49 / −1.11 / −2.93|21/50|42.00%|
|沪深300|3902.84|−0.68 / −1.36 / −2.20 / −3.94|109/300|31.33%|
|中证500|6317.77|−1.46 / −2.58 / −2.47 / +0.07|153/500|27.92%|
|中证1000|5930.48|−2.21 / −3.30 / −3.26 / −0.88|198/1000|26.36%|

从[23 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/market_breadth/trade_date=2026-12-23/part-6d4708d26001555ba754.parquet)到 24、25 日，全 A 上涨比例 12.86% → 52.81% → 13.18%，上涨股成交占比 24.20% → 64.12% → 24.50%。周五成交 1.235 万亿元，日增 2.42%，收益中位数 −3.21%。20 日收盘新低比例从 979/5550 跃至 2759/5551，增加 32.06 个百分点，另一个按日低判断的新低指标为 2372/5551，两项不相加。31 个一级行业只有 5 个上涨，银行 +0.75%、非银 +0.82%，电子跌 3.89% 且仅 20/496 涨，通信五日跌 12.25%。抛压广，行业权重放大了指数差异。

**换名单仍是大盘占优，换行业权重则未必。** 固定[25 日同批股票](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)的成交和涨跌，取[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)与[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)成分标志，14 日与 25 日名单一致。300 换 30 只，1000 换 100 只。旧、共同、新名单依次如下。

|样本|旧名单|留样|新名单|
|---|---|---|---|
|300 上涨数／有效数，涨股成交占比|122/300，35.68%|109/270，35.29%|109/300，31.33%|
|1000 同口径|196/1000，25.64%|184/900，25.98%|198/1000，26.36%|

300 新入 30 家无一上涨，成交 342.50 亿元，替换后领先从 10.05 缩至 4.97 个百分点。剔银行与非银，300 为 70/254、21.61%，1000 为 184/972、25.83%，成交口径翻转。把剩下共同 23 行业各自的上涨股成交占比等权平均又是 36.18% 对 28.20%，300 在 14 个行业领先。大盘防守真实存在，但对冲组合会押注金融权重持续受益。20 日 1000 仍领先 300 达 3.07 个百分点，短期走弱不足以外推整月。

按[市值交集](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json)，前 300 和沪深 300 重合 257 家，后 1000 和中证 1000 重合 **0 家**。后千有收益 996 家，只有 3.31% 上涨。其 20 日新低 629/988，对应指数成分仅 339/999。用微盘跌幅估算 IM 利润会高估空头空间。

[数据仓全量筛选，本轮核对原始行值](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_stock_candidates.json)。8 个 CSV 分块合计 5585 家，8 家停牌，行业可比 5214 家，有五日收益 5568 家。对 12 月 21–25 日收益、[前五日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-18/part-9cbe687ff12890f3ef3e.parquet)成交均值均可算、当日成交≥1 亿元且有行业和总市值五分位参照的 2279 家，分别与两组当日中位数比较，双超 5 个百分点 130 家，双低 5 点 139 家。以成交额最大的正负各一例核查，计算五日复利和相对行业强弱。

[电科网安 002268，第 90 行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/02.csv)收 28.55，+5.157%，减计算机 −2.844% 和最高市值组 −1.049%，超额 +8.001、+6.205 点。五日 +3.555%，超行业 5.888 点，成交仅为此前五日均额 1.000 倍。[瑞芯微 603893，第 245 行](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/stock_rows/07.csv)收 213.21，−10%，相对电子和同市值组差 −5.259、−8.951 点。五日 −9.288%，仅比电子弱 0.341 点，成交 1.197 倍。前者是局部强势，后者的五日结果更像行业共振。 两例都不足以单独改变指数选择。

## 最值得分辨的两种解释

**基准判断是现货连续承压，竞争解释是集中减险临近结束。** 先看前者。按[24 日逐股](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-24/part-f296029ef7f5a8928fbc.parquet)与[25 日逐股](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/stock_daily/trade_date=2026-12-25/part-b0a7e518f9da836975ce.parquet)的两日收益连乘，周四上涨的 588 家 1000 成分中，有 381 家到周五反而跌破周三水平，成交 969.59 亿元，占指数成分成交 37.01%。剔掉电子 84 家仍有 297 家。连乘距 1 不足 10⁻⁸ 视作走平，避免浮点误差多计一只。同口径沪深 300 为 67/143＝46.85%，小于中证 1000 的 64.80%。这比只看周五下跌家数更能识别买盘是否被套。

**反面证据来自期货。** [两仓 16 个合约](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/latest.json)逐一对过[收、结、量、仓](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet)，一致。下表均为 25 日，按 2027 年 1、2、3、6 月顺序。[基差](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_basis_spread/trade_date=2026-12-25/part-33d4c579ff0fb71ad3d6.parquet)为期货收盘减现货，单位点，持仓单位手。

|品种|四个月基差|各月增仓|合计量／持仓／增仓|
|---|---|---|---|
|IH|−9.7 / −29.7 / −45.3 / −91.7|−19 / 173 / 2862 / −10|40341 / 94503 / 3006|
|IF|−17.8 / −42.8 / −65.8 / −144.0|2282 / 956 / 4433 / 1166|78588 / 290540 / 8837|
|IC|−30.0 / −87.6 / −136.2 / −302.2|2343 / 659 / 5099 / 2202|123958 / 275868 / 10303|
|IM|−25.7 / −75.7 / −123.3 / −287.5|5235 / 1678 / 18956 / 4713|293937 / 509737 / 30582|

IM 三月合约成交 193140 手，持仓 264488 手。增仓主要在三月，四个月都增，不能只用移仓解释。[会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/cffex_member_positions/trade_date=2026-12-25/part-c374cf10bc90ae0325c0.parquet)为 12 合约各自多空前二十，IM 一月双榜重合 14 席的多减空日变动合计 −986，三月 16 席反为 +792，未见一致加空。指数下跌时一月贴水却由[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet) 45.37 点（[现货 6064.3711](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-24/part-fbeaa4e0ae6144c75a5a.parquet)）收至 25.68 点。三月对一月又低 97.6 点，做空三月要多承担贴水收敛风险。

[五分钟数据](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-25/part-337153f51bf937f0df36.parquet)显示，11:30 至 15:00，IM2701 从 5941.6 到 5904.8，持仓从 106654 到 115544，增加 8890 手。上午先减仓，午后增仓下行。若主要是期指空头抢跑，理应更易观察到贴水扩大，实际四个月均收窄。现货更弱，反弹挤压空头的风险仍在。[证监会 25 日通报](https://www.csrc.gov.cn/csrc/c100028/c7680206/content.shtml)涉及增量政策和稳市机制，[财联社 19:27 报道](https://api3.cls.cn/share/article/2573220?app=&os=CailianpressWeb&sv=845)在收盘后，未披露对中证 1000 的买入规模，不能给周五跌幅归因。

[Wind 期限表](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-25/part-04a1de3a40fe105fde60.parquet)按最近现货的有效购沽配对，年化百分数，1 月 15 日／2 月 19 日上证 50 HO 为 10.61/11.86、沪深 300 IO 为 14.71/15.83、中证 1000 MO 为 30.19/29.355。近月两翼实际 Δ 分别约 +.232/−.260、+.227/−.261、+.255/−.239，均在 0.05 容差内，购减沽 RR25 为 −0.31、−0.61、−5.05 个百分点。IC 无同标的中金所期权。MO 一月持仓 PCR 0.692，不给它方向解释。

**认沽权利金普涨，固定档隐波的涨幅却远小于滚动平值。** [24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/analysis/option_expiries/trade_date=2026-12-24/part-e0d90cd892d4c4433033.parquet)到 25 日，MO 一月平值从 6100 移到 5900，IV 看似从 28.59% 升至 30.19%。[原腿前日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-24/part-555ec03de6923816fb59.parquet)与[当日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)对齐，5900 购沽平均从 (30.35＋30.12)/2＝30.235% 到 30.19%，6100 从 28.59% 到 28.80%。固定 6200 购减 5600 沽由 −5.20 收至 −5.05，前日 Δ 为 +.352/−.181，不能称固定 25Δ。同月匹配的 27 档认沽收价全涨，26 档有双日 IV，其中 22 档上升。5900 沽权利金 124.2→165.4，IV 30.12%→30.19%，5600 沽 IV 33.50%→33.67%。滚动 RR 从 −4.19 变 −5.05，包含了换档。 [另一套模型](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/radar_latest.json)用远期选档，收盘平值 30.282%，[结算](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/latest.json) 30.287%，5700 沽 Δ 约 −.306/−.307，超容差，不补 RR。

**资金证据只到周四。** [25 日 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-25/part-e11449a5a1e5eea1a860.parquet) 35 只待披露，确认 0。[摘要](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/chat/radar_screen.json)中 research_context 的前日栏标可用 0，drilldown 前日明细已确认 35 只，但[24 日分区](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/etf_flow/trade_date=2026-12-24/part-51948924956957e9fdd5.parquet) 35 只均已确认净值，25 日 16:08 补得，事件标志空白，以份额变动乘净值估计，仅归 24 日。各组五只，集中度分母取净申赎绝对值之和。

|跟踪|合计亿元|绝对贡献最大产品及净额|集中度|其余净额|
|---|---:|---|---:|---:|
|50|−0.71|510050 −1.25|68.0%|+0.54|
|300|+31.45|510300 +29.39|89.6%|+2.05|
|500|−8.76|510500 −7.12|77.9%|−1.64|
|1000|+11.59|159845 +28.18|62.1%|−16.59|

[25 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-25/part-4ffa9f0c5898de86e011.parquet)沪深北同样本分别 0/1681、0/1860、0/357，无独立 EDB 当日总额。[24 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/margin_financing/trade_date=2026-12-24/part-cd1031951364772e5f2c.parquet)全 A 匹配 3898 家，样本融资余额 2.0452 万亿，可比变动 −13.97 亿元，买入减偿还 −14.01 亿元，EDB 两融总额 2.2137 万亿。25 日 16:08:55 已取得前日数据。不能把这些数字解释成周五流量。

## 下一次怎么验证

**28 日收盘只盯上述 381 家。** 至少 191 家三日累计回到周三收盘或更高，就撤回反弹容易失败的基准判断。按原组周五成交额权重的恢复比例过半才视作大额成交同步修复。另按上次约定看去金融后 1000 上涨股成交占比是否过半。两者混合便降低确信，不加强风格押注。这些只作收盘解释，不追溯否决早盘首笔，不加仓。

[IM2701 一月合约](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-25/part-0098ee617079360f132b.parquet) 25 日 15:00 收 5904.8、结 5909.6，成交 61221、持仓 115544。参考价做空，最先能赚的是再探 5883.4 那 21.4 点。分别按[12 月 7 日同约低点](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-07/part-55df58ac6f17c5f256bb.parquet) 5852.2 与[24 日收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet) 6019 设目标、失效。前者是有过承接的价区，后者是周五下跌全部回吐。[周五 48 根五分钟线](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_intraday_5m/trade_date=2026-12-25/part-337153f51bf937f0df36.parquet)的成交额÷量÷200＝5955.77，午后最高 5956，故比较卖在 5956–5960。留 4 点为假设，不等额外收线。若[周三现货收盘](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/index_daily/trade_date=2026-12-23/part-12236ab44f1e8c19c398.parquet) 5994.3403 已收复，反弹已修复最近两日损失，撤销。

[合约](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf#page=1)每点 200 元，跳 0.2 点，2027 年 1 月 15 日到期。按[东亚期货 12 月 18 日费表](https://www.eafutures.com/sxfbz.html)开万分之 0.92、最贵平今万分之 9.2，正常认错时约 1218 元以内，预留 1240，加申报 2、共四跳 160、融资及余量 98，往返 1500 元。比[交易所参数转录](https://chinaexchangecirculars.com/zh/parameters/cffex/im/)高，作为统一保守预算。[保证金示例](https://www.eafutures.com/bzjbz)按 15% 计，参考约 17.71 万、5956 约 17.87 万，若提到 20% 另备约 6 万及浮亏。

|一手空单，元|目标 5852.2|失效 6019|净比／两态保本|到时 5904.8|跳空到 6077|
|---|---:|---:|---|---:|---:|
|参考 5904.8|+9020|−24340|0.37 / 72.96%|−1500|−35940|
|条件 5956|+19260|−14100|1.37 / 42.27%|+8740|−25700|
|条件 5960|+20060|−13300|1.51 / 39.87%|+9540|−24900|

只要持有至 30 日 14:55 时仍未触及两端就退出，原价平损失 1500。若早到 5883.4 后只回原处，不能把浮盈当兑现。按 5909.6 连续两次涨 10% 且首板在板价结算，参考损失约 12.07 万／25.07 万，5956 约 11.04 万／24.04 万，未取整且可能无法平仓。按一手不追加，统一用 24340 元计划损失预算衡量，未用部分留现金。

**关键是目标是否现实。** 若直接跌一倍现货 14 日真实波幅均值 156.39 点且基差稳定，期货可到 5748.4，现价空净赚 29780。但只跌到 5883.4 就反弹，参考价可取净利只剩 2780，条件价 5956 也只剩 13020，低于计划损失。现货跌 20 点而贴水收完，期货反升至约 5910.4，参考空单仍亏 2620。不能用深跌情景倒推高胜率。

[28 日 09:25 竞价申报、09:29 撮合](https://www.citicf.com/e-futures/csc/question/6)，自当日第一笔成交记录撤销条件，09:30 起用同一秒的指数更新与一手买一，首次满足【I2】就按该价限价卖，未即成即撤。撤销优先，现货四舍五入到两位比较。开盘越区不追，未触撤销线仍可在首次回区且满足两条件时参与，超时即撤。买回看一手卖一，≤5852.2 或≥6019 即平，其余按时平。维持贴水 25.676 时，期货 5956 对应现货 5981.676，可行。若贴水恢复 45.37 点则对应 6001.37，已撤销。反弹可能只是贴水缩窄，保留这个窗口的代价是错过直落一段。[27 日 09:30 工业数据](https://www.stats.gov.cn/sj/fbrc/bnxxfb/)只改变解释，不能提前成交。

按逻辑、赔率、催化、价与波、技术，现价 17/8/12/9/10＝56，条件 16/17/11/12/9＝65，反弹改善净收益空间，也削弱趋势。上限和阈值为研究假设。[23 日](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/futures_daily/trade_date=2026-12-23/part-0181792af62732197680.parquet)收 5954.4 后次日高 6077.8，半个现货真实波幅止损会先出局。多一手[IF2701](https://www.bocifco.com/newsinfo.aspx?cid=4&id=42089)配空一手 IM，名义约 116.55 万对 118.10 万，按每腿 1500 元，同一退场时刻 IF 须涨逾 5 点才改善空单，波动和行业不等权。空仓损益为零。

同一退出日若改买 MO2701-P-5900 一张，按[收价](https://github.com/farfromexact/China-Equity-Engine/blob/829da495c419dbd1eb55c688723b79f736f6e917/data/options_surface/trade_date=2026-12-25/part-e772af3efcfdd510e23f.parquet)165.4 点×100 加往返 300 元（费用 120、价差 180），不行权放弃时最多损失 16840 元，低于 24340 预算。[远期模型](https://github.com/farfromexact/China-Commodities-Engine/blob/a88f05855f61130293ab3aefbbdf7b037d889bec/data/index_derivatives/radar_latest.json)输入 5911.21、年化 IV 30.282%、利率假设 1.5%，Black-76 以 21/365 年回代 165.40。假设远期与 IM 同点变动，30 日剩 16 天，IM 跌 52.6、横盘、涨 114.2 点的净损益为 +178、−2468、−7216 元。第一种若波降至 26% 则 −1907，升至 34% 则 +1992。判断方向正确仍可能亏。若等到 5956 必须按届时权利金重算。另看 1 月 15 日到期，指数结算 5852.2 时内在价值仅 47.8 点，扣成本亏 12060 元。

**上期跟踪。** [26 日 11:18 的 A1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/1d638719b39f98ca6f2c135cd4649c0746d26c42/reports/2026/12/26/20261226T113848+0800_d4f6366b5074a58d66f2eae2e0844b33/china_equity.md) 为空 IM2701，28 日连续交易至 14:30 首次可卖 6020–6040，日内先成交≤5890 或≥6080、顺序不明、首次未成或超时撤销，最迟 29 日 14:55 退出。[07:21 的 I1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/1d638719b39f98ca6f2c135cd4649c0746d26c42/reports/2026/12/26/20261226T074340+0800_48a985377c4819bb44632196dbde3a72/china_equity.md) 先摸 5985，含当根首次五分钟收回下方，下一根 5970–5984.8 卖，先到 5883.4 或 6019、下一根未成或 11:30 到期即撤，当日 14:55 平。两案均尚未到窗，未触发、无已知撤销，按原期限跟踪，不并行。前者须越过周五午后全部成交区，后者在收复午后高点后才做空。两者均降为观察。
