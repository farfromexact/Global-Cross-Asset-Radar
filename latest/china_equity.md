# A 股收盘 Radar｜普涨之后，谁已经收复失地？

交易日 2026-12-31｜北京时间信息截点 2027-01-01 08:37｜研究 v31。权益仓 `bc99474f127b18218ab41dcd8e90dc8240766986`，商品仓 `2f27ad5cac2c47671ef8c2c832ec4f542ad89234`。外部原件于 1 月 1 日回查，仅采用截点前可见材料。

## 1. 市场判断

**继续空仓，节后先看沪深 300 一月期货回踩，不抢中证 1000 的第一波。** [全 A 4760/5580 家上涨](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-31/part-ab7186891ad48e7c0ae6.parquet)，但只有 28.67% 的可比股票站上 20 日线。未来 1 至 5 日基准是跌后修复，趋势反转的把握偏低。[IM 四个月合计减 20,718 手](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)，[当天 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-31/part-8f8f1da7c95758804c93.parquet) 与[融资](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-31/part-84eed2437f67fb39b7ce.parquet)均不能确认新增买盘。若广度能传到中期趋势，才改判为小盘持续领涨。

[休市至 1 月 3 日](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50592)，未来 24 小时没有国内成交机会。最容易踏空的是 4 日 IF2701 直接越过[3995.2](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)。按[3981.4](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)先做一手，到这里净得 3690 元，对应前收止损净亏 11,550 元。只在第 4 节价格与贴水同时合适时重估，跳过区间不追。

## 2. 市场内部发生了什么

[30 日 1365/5577 家上涨](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-30/part-513d2a2c1dcde4cf5588.parquet)，[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-31/part-ab7186891ad48e7c0ae6.parquet)上升到 85.30%，下跌 711、平 109，中位数 +1.61%，上涨股成交占 79.96%。有效成交 1.3184 万亿，较前日 1.2576 万亿增 4.83%。20 日线上比例从 20.47% 升至 28.67%，31 日分母 5550；同口径 20 日新高 377、新低 593。涨停 81、跌停 30。反弹确有扩散，弱趋势仍占多数。

[申万一级 31 个行业](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/sector_rotation/trade_date=2026-12-31/part-118ebf1dc415aa4d37f1.parquet)中 30 个上涨，计算机 +6.16%、有色 +4.26%，银行 −1.64%。[把计算机与有色拿掉](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)，仍有 5105 只有效股票，其中 84.29% 涨；300 内剩 268 家、187 家涨。计算机与有色的成交占比分别为 14.10% 和 6.72%，不能把成交占比视作指数点数贡献。行业分区有可用行情，未用未完成的行业成分汇总凑齐覆盖。

**把 12 月 31 日的价格固定住，只换名单。** 用[11 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)与[14 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)成分标记，按代码取交集。14 日与[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)四组一致。每格为上涨家数/有效家数和上涨股成交额占有效总额。

|指数|调出 / 调入|旧名单|共同留样|新名单|
|---|---|---|---|---|
|上证50|5 / 5|32/50，64.14%|29/45，64.60%|32/50，64.39%|
|沪深300|30 / 30|215/300，67.91%|195/270，67.57%|218/300，68.81%|
|中证500|50 / 50|401/500，84.55%|360/450，85.03%|399/500，84.68%|
|中证1000|100 / 100|855/1000，87.56%|766/900，88.46%|849/1000，87.19%|

排名没有翻转。[按总市值排序的前 300](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_screen.json)与沪深 300 重合 257 家，末 1000 与中证 1000 重合 **0 家**。末组 995 个有效样本有 862 家上涨，20 日线上只占 8.10%（分母 988），不能用这个极弱的起点推断 IM 弹性。

数据仓全量筛选，本轮核对原始行值。[筛选正文与八片 CSV 索引](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_stock_candidates.json)为 computed，广度 matched，5587 行去重同数，剔除停牌 7 家，要求正成交和有效收益。市值可比 5580，行业缺 364，双可比 5216；五日收益可算 5569。成交至少一亿元、有历史和两组基准的 2245 家中，单日同时跑赢两组中位数至少 5 个百分点的 159 家，落后同幅 52 家。[紫金矿业](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/06.csv#L358)涨 8.90%，超行业及市值组 6.71、7.56 个百分点；[东方海洋](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/01.csv#L616)跌 9.98%，相对值为 −11.20、−11.64。前者说明金属行情在个股上放大，后者说明普涨不会自动修复每个高成交标的。两者均不承担指数方向判断。指数、广度、个股最晚取得分别为 16:06:15、16:06:29、16:06:59，衍生品期权至 16:08:47。

## 3. 最值得分辨的两种解释

一种解释是小盘开始持续领涨。另一种是此前卖得最重的股票弹得最猛。**把起点往前挪，第二种解释更有力。** 固定当日成分，剔除有色及无行业标记者，按[25 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-25/part-c84f0573b083767040dd.parquet)、[28 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-28/part-d11c3559882ad8e001c9.parquet)、[29 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-29/part-fe1f17ecf566f0672718.parquet)、[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-30/part-9fa967dc704953d91b59.parquet)和[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)每日收益连乘。50、300、500、1000 各 46、280、479、946 家，五日中位数依次 +2.01%、+1.15%、+0.32%、−1.16%。三日则为 +1.52%、+1.55%、+0.77%、+0.79%。50 在五日占优，三日与 300 几乎持平，故大盘内部没有稳定赢家。选 IF 是因为覆盖面和近月贴水，保留反证。

**股指交易集中在中小盘反弹，五日结果仍由大盘领先。** [12 月 31 日指数原表，收对收，%](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-31/part-da0a3d43f1964c0c534a.parquet)与[同日四类期指](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)。基差是期货收盘减现货收盘再除现货，表内依次为 2027 年 1、2、3、6 月。

|现货 / 期指|收盘点|1 / 3 / 5 / 20 日收益 %|四个月基差 %|四个月持仓日变，手|合计|
|---|---:|---|---|---|---:|
|上证50 / IH|2817.38|0.80 / 2.49 / 2.11 / −0.53|−0.23 / −0.73 / −0.94 / −2.48|−1443 / +325 / −2110 / −43|−3271|
|沪深300 / IF|3985.80|0.89 / 2.20 / 1.43 / −1.83|−0.11 / −0.72 / −1.13 / −3.01|−1786 / +2332 / −2940 / +1516|−878|
|中证500 / IC|6444.33|2.11 / 2.10 / 0.51 / −2.27|−0.22 / −1.09 / −1.68 / −4.34|−4785 / +1919 / −243 / −898|−4007|
|中证1000 / IM|6007.67|2.18 / 1.86 / −0.94 / −4.88|−0.21 / −1.03 / −1.63 / −4.43|−6461 / +2064 / −14891 / −1430|−20718|

[同日 Wind 期指明细](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/index_derivatives/latest.json)与权益仓 16 张合约收、结、量、仓一致。IM2703 收 5909.6，结 5920.8；相对[昨收 5781.8](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-30/part-8fbea87f5ca3baa2bd31.parquet)涨 2.21%，价差从约 −97.59 到 −98.07 点。二月增仓 2064 手远不够抵消三月减仓。同向的多空双方都在减总敞口，无法区分谁主动。[12 月 30 日席位原表](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/cffex_member_positions/trade_date=2026-12-30/part-c298898902c641fa2cbe.parquet)仅覆盖 13 张合约各自多空前 20，IM2703 两榜分别增 13,992、14,472 手。[权益仓 31 日同榜](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/manifest.json)未获有效观测。[牛牛股 31 日按合约汇总](https://niuniugu.cn/seo/futures) IM2703 前二十净空 22,095 手，[另一汇总](https://fearandgreed.cn/futures)报日增 1629 手；倒推前值 20,466 与 30 日仓内空榜 224,062 减多榜 203,890 得 20,172 不同。暂不采用日变判断谁在平仓，两个转载也不作独立证据。

**波动率只给出压力缓和的证据。** [31 日 Wind 合约](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-31/part-ea2aefffeafa18a28ae1.parquet)共 1946 条、1797 条有 IV，[按最近现货执行价配对](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/option_expiries/trade_date=2026-12-31/part-58f35b28ba687d6635c9.parquet)。1 月 15 日到期的 HO、IO、MO 分别对应 50、300、1000，IC 没有同标的的这三种期权。对[30 日同代码](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-30/part-0cfff43335727bb38ac0.parquet)固定 2800、4000、6000 档，两腿 IV 均值分别 9.99→10.90%、13.93→14.21%、29.405→28.14%。MO 若滚动 5900→6000 则是 29.78→28.14%。6000 认购、认沽收盘共 273.6 点，乘 100 为 27,360 元，未计费到期要离开 5726.4 至 6273.6 才赚钱。期内还受时间和降波侵蚀，不能据此直接双买。

[商品仓历史](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/index_derivatives/radar_history.json)、[当期模型](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/index_derivatives/radar_latest.json)均为 separate_prices_v3、收盘口径。每月 14 个合约的模型与 Wind 全链分开。MO 一月收盘平值 30.32→28.22%，二月 27.50→26.64%；一月认购 6200 与认沽 5800 实际 Δ 为 +0.282、−0.284，IV 27.11% 与 30.65%，购减沽 −3.54 个百分点，蝶差 +0.66。[结算两翼](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/index_derivatives/latest.json)同样合格、方向一致。IO 一月 4050/3900 的收盘 Δ +0.270/−0.253、结算 +0.272/−0.251，风险逆转分别 −0.24/−0.42。HO 一月认沽约 −0.189，离目标超 0.05，不报标准偏斜。样本 Gamma 峰不代表做市商净头寸。

**资金最容易被错配一天。** [12 月 30 日 35 只 ETF](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-30/part-b06bd154f0f389d2a959.parquet)在 31 日 16:05 前后补齐。确认列为浮点 1.0，[程序按布尔对象筛选](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/equity_research.py#L97)使[上期摘要](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_screen.json)显示零只可用。逐只以 30 日减[29 日份额](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-29/part-68176f4612953d168a1a.parquet)乘 30 日每份净值，均与明细估值一致，无折算事件标志。31 日确认列为零，重复份额不等于零申赎。下表单位亿元，每组五只，集中度是最大单只绝对额除以组内绝对额之和。

|跟踪指数|30 日估算净申购|最大贡献及金额|集中度|剔除后净额|
|---|---:|---|---:|---:|
|50|7.17|510050 +6.05|84.0%|1.12|
|300|9.29|159919 +4.97|50.5%|4.32|
|500|−1.93|159922 −2.98|64.1%|1.05|
|1000|15.52|159845 +7.24|41.6%|8.28|
|A500|1.10|159338 +5.79|35.7%|−4.69|
|科创50|20.03|588060 +15.86|72.7%|4.17|
|创业板|11.40|159915 +9.09|79.7%|2.31|

合计 +62.58，最大 588060 占绝对额 17.92%，其余 +46.72。中证 1000 在下跌日已有承接迹象，反驳纯粹回补，但无法外推至 31 日。[30 日融资](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-30/part-3936515a018d1695cf71.parquet)3900 家余额合计约 2.012 万亿元，[29 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-29/part-fe1f17ecf566f0672718.parquet)至[30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-30/part-9fa967dc704953d91b59.parquet)共同 3899 家余额减少 84.83 亿元，3900 家当日买入减偿还 −84.75 亿元。独立 EDB 两融余额 21,809.23 亿元，含融券，范围也不同。31 日无可用的同口径增量。

## 4. 下一次怎么验证

**主观察是 1 月 4 日收盘时中证 1000 站上 20 日线的比例。** [30 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-30/part-513d2a2c1dcde4cf5588.parquet)26.93% 至[31 日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-31/part-ab7186891ad48e7c0ae6.parquet)38.34%，300 为 48% 至 58%。以同一成分、有效均线样本超过 50% 为本次多数门槛；若 1000 过半且领先 300，才上调为小盘持续领涨。仅过半未领先，维持混合判断；低于 38.34% 则下调反弹延续预期。这是收盘观察，不否决当早首笔，也不用于加仓。

**沪深 300 股指期货 2027 年 1 月（IF2701）多一手，只等回踩。** [12 月 31 日收 3981.4、结 3979、量 32,234 手，1 月 15 日到期](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)。[现指 3985.80，20 日线 3971.9195、55 日线 4018.10](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-31/part-da0a3d43f1964c0c534a.parquet)。[中金所合约细则第 2–3 页](https://www.e-cffex.com.cn/u/cms/www/202001/17094839o7w3.pdf)每点 300 元，每跳 0.2 点。[中金所元旦安排转发](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50592)与[上交所 12 月 23 日公告](https://www.sse.com.cn/disclosure/announcement/general/c/c_20261223_10841920.shtml)均指向 1 月 4 日；期指 09:25 起集合、09:30 连续，确认后才取卖一。

【A1｜触发1月4日09:35至10:30首次卖一3965至3967.4且同秒沪深300不低于3971.92、卖一减指数不低于负8点；撤销开盘起先见期货不高于3944.4或达到3995.2、首次入区缺同步或条件不齐或未成、10:30到时】

区间上沿为现货 20 日线减当前贴水 4.3973 点后向下取一跳，下沿约为同一均线减[前一交易日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-30/part-8fbea87f5ca3baa2bd31.parquet)约 6 点的贴水。−8 是容许再扩大约 2 点的研究界限，避免期货独弱制造便宜。若卖一为 3967.4，现货只能在 3971.92 至 3975.4 之间，3965 时上界降到 3973。现货不动则根本买不到。按同秒现指与足量盘口首次入区判定，记录中断即撤。成交后先见买一≤3944.4（前收）或≥4019.2（[12 月 10 日高](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-10/part-b88d9cadf0fa8f61fbf4.parquet)）即平，最迟 1 月 6 日 14:55 平，不加仓。[12 月 18 日高 3995.2](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-18/part-9880d1fbd9cac4c533bb.parquet)是较近阻力，若先冲到那里再回落，原先的承接假设已变。

[12 月 30 日参数参考](https://quantcont.com/shouxufei/heyue/IF)按开仓万分之 0.23、平今万分之 2.31，费约 303 元，双边滑点两跳 120 元，其余占资及杂费 27 元，往返按 450 元，实际费率须重核。按 12% 示意，参考名义 119.44 万，保证金约 14.33 万，比例上调 3 个百分点多占约 3.58 万元。

|起点，点|到目标|到前收退出|仅到 3995.2|平价退出|跳至 3934.2|净利损比 / 保本率|
|---|---:|---:|---:|---:|---:|---:|
|3981.4|+10,890|−11,550|+3,690|−450|−14,610|0.94 / 51.47%|
|3967.4|+15,090|−7,350|+7,890|−450|−10,410|2.05 / 32.75%|

单位元。两态门槛不代表胜率。以计划损失为 1，近阻力仅值 0.32 或 1.07。若总摩擦增至 800 元，后者变为 7540/7700＝0.98，价格优势很薄。持至时限才适用中间情景。现货即使从 3973 升到 3980，贴水若扩到 16 点，3967.4 入、3964 出仍亏 1470 元。按结算连续跌 10% 且板价结算，条件价一板、两板压力约亏 11.63 万、22.38 万，锁板与追保可突破计划，止损不封顶。

**换成 IM 会怎样？** 统一到 1 月 6 日 14:55，若仅回 31 日日高，IF 在参考价、条件上限分别净赚 2190、6390 元。[IM 每点 200 元](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf#page=1)，往返假设 400 元（手续费及占资 320、滑点两跳 80），从 5909.6 或[前日高 5865](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-30/part-8fbea87f5ca3baa2bd31.parquet)到 5945 则赚 6680、15,600 元，绝对金额 IM 领先。把两者失效位都放在 30 日收盘，即反弹被吞没，IM 到 5781.8 分别亏 25,960、17,040 元，前述收益相对计划损失为 0.26、0.92，IF 为 0.19、0.87。**若只赌回日高，IM 仍略优，不能据此追 IF。**

把目标延伸至[IM 近两周的 5977](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)和 IF 的 4019.2，IM 两种起点净赚 13,080、22,000，折合风险的 0.50 和 1.29，低于 IF 的 0.94 和 2.05。IM 保持 98 点贴水需要现货到 6075，超过 31 日高 6027.81。IF 保持约 4.4 点贴水需现货到 4023.6，也要跨过 55 日线。选择 IF 要求大盘多日优势延续，确信有限。若风险只许比较 7350 元，连一手 IM 的回撤风险也装不下，不能假设能分割手数。这是同口径估值对照，不恢复旧触发。跨品种多 IF 空 IM 一手各约 119 万名义，20 日现货年化波动却为 9.21% 和 27.78%，会叠加小盘空头和贴水收窄的风险。继续空仓保留全部计划风险。

**上期跟踪**　[1 月 1 日 07:30 原案](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/598b1507c7a3ac4b17c2a5e67be2053760dfae91/reports/2027/01/01/20270101T080542+0800_dd8357d81181abc9aa0121640768c948/china_equity.md) I3 买 IM2703 的 4 日 09:35–10:30 窗口尚未开始。原要求首次卖一 5860–5865、现指至少 5950、基差至少 −110；开盘先到 5832 以下或 5977 以上（均含）、现指破 5950、首触失配或未成即撤。未触发，不继承委托，因贴水约束和风格换窗翻转而降为观察，不延后。固定 30 日下跌的 641 家和当日金额，31 日两日收益严格转正 298 家，前日金额权重 41.15%（排除浮点误差）。4 日收盘三日累计严格转正权重是否过半仍按原定复核，缺价上下界跨半就不改判。
