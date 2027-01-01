# A 股收盘 Radar｜中证1000有849只上涨，多少收复了前日跌幅

交易日 2026-12-31｜北京时间信息截点 2027-01-01 07:30｜研究 v31。权益仓 `bc99474f127b18218ab41dcd8e90dc8240766986`，商品仓 `2f27ad5cac2c47671ef8c2c832ec4f542ad89234`。外部材料1月1日回查，均取截点前信息。

## 1. 市场判断

**继续空仓，不在元旦后开盘追中证1000。** [沪市1至3日休市](https://www.sse.com.cn/disclosure/announcement/general/c/c_20261223_10841920.shtml)，未来24小时没有可放弃的境内成交。最可能漏掉的是节后[中证1000三月期货 IM2703](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)直接冲回5945。5909.6仅作收盘参考，一手扣费可赚6680元，对回落至5832亏15920元。只有回试前高且现货守住、贴水没有异常拉大，才考虑首笔。若先破位就取消，细则见第4节。

[当日4760/5580家上涨](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-31/part-ab7186891ad48e7c0ae6.parquet)，中证1000的上涨股贡献87.19%的成分成交额。但[固定前日下跌名单](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-30/part-9fa967dc704953d91b59.parquet)，[641家中只有298家](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)真正涨回两日前收盘以上。未来1至5个交易日更可能是跌后修复，持续领涨证据偏弱。现货扩散明确，[股指期货总仓回落](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-30/part-8fbea87f5ca3baa2bd31.parquet)，ETF与融资尚无当日确证。对当日广度判断把握高，对持续性把握中等偏低。

## 2. 市场内部发生了什么

[指数原始收盘及收益](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-31/part-da0a3d43f1964c0c534a.parquet)、[三月合约](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)和[基差表](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_basis_spread/trade_date=2026-12-31/part-727a3c03d9531f6ba30f.parquet)按12月31日15:00收盘对齐，基差为期货减现货，基差率除以现货。

| 指数 | 收盘 | 1 / 3 / 5 / 20日涨跌，% | 三月期指 | 收盘 | 基差，点 | 基差率 |
|---|---|---|---|---|---|---|
| 上证50 | 2817.38 | +0.80 / +2.49 / +2.11 / -0.53 | IH2703 | 2790.8 | -26.58 | -0.943% |
| 沪深300 | 3985.80 | +0.89 / +2.20 / +1.43 / -1.83 | IF2703 | 3940.8 | -45.00 | -1.129% |
| 中证500 | 6444.33 | +2.11 / +2.10 / +0.51 / -2.27 | IC2703 | 6335.8 | -108.53 | -1.684% |
| 中证1000 | 6007.67 | +2.18 / +1.86 / -0.93 / -4.88 | IM2703 | 5909.6 | -98.07 | -1.632% |

**从一日换到三日，领涨者就变了。** 中证1000单日跑赢沪深300约1.29个百分点，三日落后0.34，五日落后2.37，二十日落后3.05。[全A前日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-30/part-513d2a2c1dcde4cf5588.parquet)上涨1365/5577，成交1.258万亿元，[本日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-31/part-ab7186891ad48e7c0ae6.parquet)上涨85.30%，下跌711、平109，收益中位数+1.615%，成交1.318万亿元，增加约4.83%。当日上涨家数与中位数描述同一件事。5550家可比股票站上20日线的只有28.67%，20日新高377家、新低593家。按最新成分，中证500有269/500家五日上涨，1000只有391/1000。按五日修复完整度选500，按当日弹性才选1000。

[申万一级31个行业](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/sector_rotation/trade_date=2026-12-31/part-118ebf1dc415aa4d37f1.parquet)有30个上涨、仅12个五日上涨。计算机+6.16%、有色+4.26%，银行−1.64%。156行各级行业中收益、金额各155行有效，换手暂缺。不把行业涨幅当指数贡献。拿掉计算机和有色，[1000仍有744/887家上涨](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)，上涨股成交占84.54%，500为354/455、80.29%。因此单日修复确实扩散。

**上期跟踪**　[12月31日07:44原判](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/6029160698dee5ce98c1c7fa2fd5ebd8cde48a39/reports/2026/12/31/20261231T131012+0800_23541d35c7fbaedfb5fda7fe384c6804/china_equity.md)以最大市值五分位同时领先次大组的行业是否过半为准，原配对和空IM都已撤回。按[31日行值](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)，各组至少10家，22个可比行业仅5个最大组中位收益领先、8个上涨股成交占比领先、两项同时领先3个。门槛改8家、12家，双领先依次3/25、2/18。按原规则撤回弱偏大盘，不倒推盘中成交。

**调样没有制造这次领先。** [12月11日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)与[14日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)的成分标记分别作旧、新名单，新名单与[31日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)相同。固定31日有效行情，分子是上涨家数及这些股票的成交额，分母是相应组有效家数及成交额。全市场总市值前300名仅257家在沪深300，末1000名与中证1000交集为零，不能用微盘组代替IM。

|样本|调出 / 调入|旧名单|共同留样|新名单|
|---|---:|---:|---:|---:|
|上证50|5 / 5|32/50 · 64.14%|29/45 · 64.60%|32/50 · 64.39%|
|沪深300|30 / 30|215/300 · 67.91%|195/270 · 67.57%|218/300 · 68.81%|
|中证500|50 / 50|401/500 · 84.55%|360/450 · 85.03%|399/500 · 84.68%|
|中证1000|100 / 100|855/1000 · 87.56%|766/900 · 88.46%|849/1000 · 87.19%|

1000调出组89/100上涨、上涨股成交占80.04%，调入组83/100、79.20%。换名单后没有翻转，差别在观察起点。

数据仓全量筛选，本轮核对原始行值。[筛选正文](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_stock_candidates.json)与[同批广度](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/market_breadth/trade_date=2026-12-31/part-ab7186891ad48e7c0ae6.parquet)吻合，八份明细[1](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/01.csv)、[2](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/02.csv)、[3](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/03.csv)、[4](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/04.csv)、[5](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/05.csv)、[6](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/06.csv)、[7](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/07.csv)、[8](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/08.csv)共5587个不重代码，剔除7家停牌，5580家有成交、收益和分组市值，行业缺364家。按申万一级和市值五分位等权中位数分开比较。五日收益有效5569家，前五日成交额倍数有效5564家。双可比5216家，兼有历史且当日成交至少1亿元的2245家里，较两组当日中位数同时高或低至少5个百分点的各159、52家。两端各取成交额最大者。五日复利取[25日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-25/part-c84f0573b083767040dd.parquet)、[28日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-28/part-d11c3559882ad8e001c9.parquet)、[29日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-29/part-fe1f17ecf566f0672718.parquet)、[30日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-30/part-9fa967dc704953d91b59.parquet)、[31日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)，量比基期从[24日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-24/part-f296029ef7f5a8928fbc.parquet)到30日，相关报价最晚31日16:06:59取得。

[紫金矿业601899，06表358行](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/06.csv)涨8.90%，较行业和规模组各高6.71、7.56个百分点。[东方海洋002086，01表616行](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/stock_rows/01.csv)跌9.98%，各低11.20、11.64点。前者放量至4.14倍，后者仅0.68倍。两端说明同日仍有个股分化，均不作为指数持续性的额外一票。

## 3. 最值得分辨的两种解释

**资金在系统性增加小盘风险，还是前日失地上的集中回补？** 第一种解释预期前日受压股不只止跌，还能收复原价，尤其是前日成交大的股票。第二种允许多数反弹、多数还没回本。把[30日成分行情](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-30/part-9fa967dc704953d91b59.parquet)与[31日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-31/part-67b0a62ea62e31d4343e.parquet)按代码连接，取31日成分中30日下跌、两天均交易者。用两日复利，绝对值不超过10⁻¹⁰按平盘。

|前日下跌样本|31日反弹|两天严格转正|含恰好收复|严格转正者占31日 / 30日该组成交|
|---|---:|---:|---:|---:|
|沪深300|77/93|53/93|54/93|44.97% / 38.42%|
|中证500|213/237|147/237|151/237|56.63% / 50.27%|
|中证1000|586/641|298/641|319/641|49.51% / 41.15%|

1000若把21家刚好回本者计入，31日成交权重变为50.88%，换回30日固定权重只有42.65%。500在上述口径下都略过半。若再剔除计算机和有色，按30日固定成交权重，500和1000严格收复者分别占45.22%（130家，样本220家）和36.02%（249家，样本573家）。500相对领先，能否过半却取决于行业范围。

**先前跌得更深，会不会就解释了差距？** 500和1000的前日下跌组跌幅中位数分别为1.37%和2.14%。按前日绝对跌幅每1个百分点分组，组内各自用前日成交额加权，组间统一按500的成交分布。保留500全237家与1000中627家（原组成交的92.76%）。1000严格收复率从41.15%升到49.36%，500仍为50.27%，差距只剩0.91个百分点。初始跌幅能解释大部分差异，不能据此认定资金更青睐500。

今天偏向修复解释。若把更完整的修复换成交易，IC2703收6335.8，贴水108.53点，现货到20日线6451.91仅余7.58点，基差不变一手毛利约1516元；1000到20日线还有75.32点，但失败风险也大。两者不能简单按上涨家数选工具。

**资金证据只到前一日。** [31日ETF](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-31/part-8f8f1da7c95758804c93.parquet)有35个产品，净值和份额联合确认0只。[摘要](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/chat/radar_screen.json)对前一交易日也显示可用0，回到[30日原件](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/etf_flow/trade_date=2026-12-30/part-b06bd154f0f389d2a959.parquet)可见31日16:05:37前补齐的35只，净值确认、无事件标识，折算比例字段为空。下表只用原件已核对的份额变动乘净值，按七组各5只估算，最大贡献除以组内各项绝对值之和，未独立证明零拆分。

| 12月30日跟踪指数 | 估算净额，亿元 | 最大单只及净额 | 占绝对额 | 余下净额 |
|---|---|---|---|---|
| 000016.SH | +7.17 | 510050.SH +6.05 | 84.0% | +1.12 |
| 000300.SH | +9.29 | 159919.SZ +4.97 | 50.5% | +4.32 |
| 000510.SH | +1.10 | 159338.SZ +5.79 | 35.7% | -4.69 |
| 000688.SH | +20.03 | 588060.SH +15.86 | 72.7% | +4.17 |
| 000852.SH | +15.52 | 159845.SZ +7.24 | 41.6% | +8.28 |
| 000905.SH | -1.93 | 159922.SZ -2.98 | 64.1% | +1.05 |
| 399006.SZ | +11.40 | 159915.SZ +9.09 | 79.7% | +2.31 |
| 全样本 | +62.58 | 588060.SH +15.86 | 17.9% | +46.71 |

[30日逐股](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-30/part-9fa967dc704953d91b59.parquet)融资余额3900家合计20119.97亿元，与[29日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/stock_daily/trade_date=2026-12-29/part-fe1f17ecf566f0672718.parquet)同有值3899家减少84.83亿元。全样本余额差−84.56亿元，[融资买入减偿还−84.75亿元，独立EDB两融余额21809.23亿元](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-30/part-3936515a018d1695cf71.parquet)，样本与口径不同。[31日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/margin_financing/trade_date=2026-12-31/part-84eed2437f67fb39b7ce.parquet)没有当日有效逐股融资余额或可用EDB余额。不能据此声称年末加杠杆。

**四个品种都在减仓，无法判断哪一方主动。** [中金所各月行情](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)对[前收](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-30/part-8fbea87f5ca3baa2bd31.parquet)。当日[商品仓合约](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/index_derivatives/part-001.json)同合约16份收盘、结算、量、仓逐项一致，同源只计一次。

| 品种 | 1 / 2 / 3 / 6月收盘，点 | 各月持仓日变，手 | 合计成交 | 总持仓 | 总仓日变 | 1月减3月 |
|---|---|---|---|---|---|---|
| IH | 2811.0 / 2796.8 / 2790.8 / 2747.4 | -1443 / +325 / -2110 / -43 | 54535 | 104110 | -3271 | 20.2 |
| IF | 3981.4 / 3957.2 / 3940.8 / 3866.0 | -1786 / +2332 / -2940 / +1516 | 110059 | 310546 | -878 | 40.6 |
| IC | 6430.0 / 6374.2 / 6335.8 / 6164.6 | -4785 / +1919 / -243 / -898 | 169344 | 285025 | -4007 | 94.2 |
| IM | 5995.0 / 5946.0 / 5909.6 / 5741.8 | -6461 / +2064 / -14891 / -1430 | 333844 | 512652 | -20718 | 85.4 |

IM2703日减14891，二月只增2064，单靠换月解释不了。[28日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-28/part-005253ae6ed740399dbc.parquet)和[24日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)IM总仓为498842、479155手，三日和五日仍各增13810、33497手。三月基差从−97.59到−98.07点，按现指作分母反而从−1.660%到−1.632%。[31日席位缺报](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/manifest.json)，最近[30日十三个合约多空各前20](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/cffex_member_positions/trade_date=2026-12-30/part-c298898902c641fa2cbe.parquet)中，IM2703多榜持多增13992、空榜持空增14472，名单不同也早一天，不能把31日减仓定性为空头离场。

**下行保护报价仍相对更贵，降温程度取决于如何选腿。** [权益仓12月31日逐腿](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-31/part-ea2aefffeafa18a28ae1.parquet)最晚16:08:47取得，含ETF共1946份，1797份有IV，只有18行含买卖一。商品仓同日股指期权样本[一](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/index_derivatives/part-001.json)、[二](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/index_derivatives/part-002.json)、[三](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/index_derivatives/part-003.json)、[四](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/index_derivatives/part-004.json)、[五](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/index_derivatives/part-005.json)可比126腿的收盘、量和仓相同，只算一次。以下均为年化波动率，认购减认沽，实测Delta距正负0.25各不超过0.05才报RR25。

[Wind到期汇总](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/analysis/option_expiries/trade_date=2026-12-31/part-58f35b28ba687d6635c9.parquet)取最靠近现指的有效配对执行价，两腿IV均值，原始小数乘100。2027年1月15日到期，上证50的HO 2800为10.90%，沪深300的IO 4000为14.21%，中证1000的MO 6000为28.14%，对应20日实现波动7.74%、9.21%、27.78%。中证500的IC没有这里的同标的期权，借MO会引入风格误差。

[30日MO一月](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-30/part-0cfff43335727bb38ac0.parquet)平值5900为29.78%，固定6000为29.405%。滚动两翼从6100购、5600沽的29.13%与33.19%（Δ 0.2797、−0.2404）移至[31日](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-31/part-ea2aefffeafa18a28ae1.parquet)6200购、5800沽的27.16%与30.43%（0.2814、−0.2848），RR25从−4.06到−3.27个百分点。但固定后一对，前日29.57%减30.71%只有−1.14点，反而变陡，且前日沽Δ −0.4127越界。固定与滚动的信号不一致，不能断言尾部风险消退。二、三月MO平值28.46%、27.45%，近月不见突出的事件溢价。

另按[商品仓收盘模型](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/index_radar/part-001.json)和[同版历史](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/index_derivatives/radar_history.json)，两日均为 separate_prices_v3、close，一月MO各14腿，平值30.3234%降至28.218%。[31日MO与IO两翼](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/index_derivatives/part-006.json)中，MO收盘Δ 0.2823、−0.2838，RR25约−3.54点，蝶式即两翼均值减平值约+0.66点，结算单算近同。IO收盘Δ 0.2703、−0.2527，RR25约−0.24点，结算Δ 0.2716、−0.2515，约−0.42点。[一月HO](https://github.com/farfromexact/China-Commodities-Engine/blob/2f27ad5cac2c47671ef8c2c832ec4f542ad89234/data/chat/index_derivatives/part-005.json)收盘沽Δ −0.1890，MO二、三月购Δ 0.1934、0.1999，均越界。两套IV不拼接。MO样本6200处Gamma集中，不知道谁持哪一侧。

**限损的代价可算。** [MO2701-C-6000与P-6000收盘](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/options_surface/trade_date=2026-12-31/part-ea2aefffeafa18a28ae1.parquet)为134.8、138.8点，每点100元。各买一手跨式权利金27360元。假设1月8日收盘尚余7天，Black 76、年息1.5%、往返每腿180元含费滑点和占资，按一月远期5800、6000、6200顺序，净损益如下。三月IM与它不等价。

|退出IV|买一手认购，元|买跨式，元|
|---|---:|---:|
|23%|−12278 / −6038 / +7863|−4961 / −12477 / −4667|
|28%|−11253 / −4382 / +8955|−2913 / −9163 / −2485|
|33%|−10075 / −2725 / +10198|−556 / −5850 / +2|

若持至到期，认购净额为超过6000的正部乘100再减13660元，跨式为距6000的绝对点数乘100再减27720元。即使猜对上涨，若时间流失且隐波回落，轻微修复也付不起权利金。

## 4. 下一次怎么验证

**下一收盘只检验一件事。** 固定上述641家和30日成交权重，1月4日收盘算12月30日起三日累计严格转正股票所占权重。超过一半才上调为持续修复，否则维持短反弹看法。若停牌或缺价，把未知部分分别全算成功、全算失败，区间跨过50%就不改判。过半是本次多数检验。它只解释收盘，不能拿收盘结果为当早开仓背书。

**【I3】只在原突破位附近检验一手。** [IM2703日线](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-31/part-753c652d8b8b7c99dc8a.parquet)收5909.6，结5920.8，成交217781手，持仓262877手，2027年3月19日到期。[12月30日高点5865](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-30/part-8fbea87f5ca3baa2bd31.parquet)是回试上界，下面给5点容差。[12月24日高点5977](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/futures_daily/trade_date=2026-12-24/part-f0619558c63482bbd33f.parquet)作目标，与[现指20日线6082.99、5日线5929.79](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-31/part-da0a3d43f1964c0c534a.parquet)按当前98点贴水映射的5985、5832相近。后者作止损。限价带和容差是本次判断，不能当成统计支撑位。

【I3｜触发1月4日09:35至10:30首次卖一5860至5865且中证1000不低于5950、卖一减现指不低于负110点；撤销首触不同步或条件不齐、首笔未成、先见期指不高于5832或不低于5977、现指低于5950或10:30到时】

[中金所日历转载](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50571)与[合约表](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf#page=1)对应1月4日09:30连续开市。09:35前只记撤销事件。按交易所行情先后逐笔查期指成交和一手卖一，同一北京时间秒取现指最新可见值，不用未来刷新。撤销优先，首次触区只试一次，限实际卖一不超5865，不追单。按贴水98点不变，卖一5865对应现指5963，确有交集。现指5950约是[31日高低](https://github.com/farfromexact/China-Equity-Engine/blob/bc99474f127b18218ab41dcd8e90dc8240766986/data/index_daily/trade_date=2026-12-31/part-da0a3d43f1964c0c534a.parquet)中点5947上取整，跌穿提示突破回吐。110点是相对98再放12点的主观容差，用来排除主要由贴水扩大造成的便宜。没有同步记录、交易条款未核或超成本即不做。

[每点200元](https://hicend.com.cn/ftpfile/static/file/upload/file/202207/19/XmLdsYVN6jKbP12Y.pdf#page=1)，一手往返400元假设含费用及可能平今差异300、滑点两跳80、占资20，不展期。入后按首个足量买一到5977或跌至5832退出，现指破5950或同秒买一减现指低于负110点也先退，最迟1月8日14:55平。5865成交只容许现指5950至5975，5860则为5950至5970。若现指只回6007.67，目标仍需贴水收窄至30.67点。若贴水不变则需6075点，超过31日高6027.81。33点止损只及31日合约振幅172.8点的19%。实际卖出取更早事件的报价，止损不封顶。无加仓。

|一手起点|到5977|原价止时|到5832|跳至5772.2|净利损比 / 两态保本率|
|---|---:|---:|---:|---:|---:|
|5909.6参考|+13080|−400|−15920|−27880|0.82 / 54.90%|
|5865条件|+22000|−400|−7000|−18960|3.14 / 24.14%|

单位元，保本卖价为买价加2点。表中价位只在未先因其他条件退出时成立，例如现指5955、贴水123点同时触发两项止损。若直接奔向31日高5945，提前承担风险可得6680元，等回踩会错过。若回踩但现指仍在6007.67，卖一5865意味着贴水142.67，直接撤销。若入后下一跳现指涨至5990却贴水扩大至140，按5850卖出仍亏3400元。若反弹只到5909.6，5865入净赚8520元，保本率升至45.10%。没有胜率依据，避免把第一目标当最可能结果。

[12月31日参数转载](https://chinaexchangecirculars.com/zh/parameters/cffex/im/)中费率文件日期为21日，按开仓万分之0.23、平今2.3，5865原价往返约297元，滑点三跳加占资即超预算。如按600元重算，5865起目标与止损为+21800和−7200元。按昨结12%假设保证金约14.21万元，非实际账户标准，比例每升3点多约3.55万元。按昨结5920.8连续一、两日各跌10%且以板价结算做静态压力，5865起约亏10.77万、21.42万元，未计扩板与强平。买入一月平值认购能限损，却要另付时间价值，不能消掉标的与三月期货之间的基差。

四个指数的下行风险会受同一冲击影响。只允许这一笔条件研究。IC贴水若扩大10点，即使现货摸到20日线，扣400元后仍约亏884元。把IC也按一手、33点反向退出、同样400元成本比较，计划损失7000元，到20日线净利1116元，与I3条件价同风险的22000元差距很大。该等风险算例不构成IC指令。IM若缺少价格与基差交集，继续空仓，不用IC或认购替代。
