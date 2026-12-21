# 商品 Radar｜欧线最后一期要涨多少，多晶硅三四月差能留下多少

北京时间信息截点 2026-12-21 16:21 · 规则 v26 · [商品仓](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/chat/radar_manifest.json) `3fefbe0926a374ac6bb7c42c800b8cf8de59d375`。外部原件于北京时间 12 月 21 日 16:24—16:55 检索，以下按实际观测和发布时间归属。

## 1. 一句话结论

**继续空仓，放弃按 [2,833 点](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/latest.json) 追多集运欧线 2026 年 12 月合约 EC2612。** 马士基第 52 周相对第 51 周的 7.14% 涨幅即使全传，毛利也仅约 109 元/手。【E1｜触发仅作重估，12月25日收盘前多家上海实际离港同口径样本支持末值高于3119.32点且期价不高于2833点；撤销样本不再支持或窗口届满】

## 2. 数据质量与覆盖数表

价格、持仓和现货各自回答不同问题。最影响本轮取舍的限制来自期权和临近交割的月份。

| 资料 | 可核范围 | 能支持的判断 |
|---|---|---|
| [12/21 初筛](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/chat/radar_screen.json)与[合约对照](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/chat/commodity_context.json) | 16:13:12 生成，77 个不同品种。按品种核[研究原表](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/report_input_latest.json)及[同月序列](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/market_state_latest.json) | 主力无切换，液化石油气 PG 的曲线配对切换。20 个观测的同月波动率和曲线可比性分开 |
| [12/18](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/snapshots/2026-12-18.json)与[12/21 Wind 日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/latest.json) | 同代码 806/806，无增退。21 日 15:36:47 版。[结算检查](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/wind_daily/field_quality.json)最近 20 个交易日 80 组未见已证冲突，8 组仍有待核项 | 21 日 806 个结算尚无下一日昨结反查，保留供应商原值。EG2612 单列异常 |
| [夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/night_session/latest.json) | 18 日晚至 19 日凌晨，归 21 日。506 份合约有交易，300 份未见夜间成交，主力 55/77 有值 | 取最后一根有成交的完整 5 分钟线，不充当官方终价。持仓缺失，不拆开平仓 |
| [期权覆盖](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/options/quality_latest.json)与[当日快照](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/options/snapshots/2026-12-21.json.gz) | 64/64 个目标品种，各一个系列，450 个样本。IV、Delta、Gamma 分别有效 358、437、437。360 个正成交样本分别有效 358、360、360。另有 90 个零成交，未知 0 | 15:37:42 生成，16:13:04 有字段更新。成交样本缺 IV 的两腿为 PG2702 购 5100、5450。未覆盖全链 |
| [主力条款](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/chat/contract_terms.json)及[合约目录](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/contract_meta.json) | 对齐 21 日日盘。非主力另核细则 | 静态跳价仅作参考。原始保证金、限幅字段未经核准时不用。仓单为 Wind 原生品种量，不能直接相加或当社会库存 |

**隔离一批看似完整的价格。** 把[上周五快照](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/options/snapshots/2026-12-18.json.gz)和[周一快照](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/options/snapshots/2026-12-21.json.gz)按代码交叉。郑商所 110 腿、大商所 116 腿的结算全部等于昨结。两天重合的 42 和 62 腿，收盘、结算、持仓又逐腿相同，成交与 IV 却有变化。例如[玻璃 3 月 910 购](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/options/latest_shards/2026-12-21/CZCE/FG.json.gz)收 13，14:59:51 买卖在 35—38。异步本身不能证明错误，但这一整组高度重复，故不拿两所这批收结及持仓定成本或判拥挤。

## 3. 商品仪表盘

**最强的日收盘在玻璃，结算涨幅会把多晶硅的强度排到它前面。** 以下据[逐合约日盘](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/latest.json)、[前收与前结](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/snapshots/2026-12-18.json)、[五日同月结算](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/market_state_latest.json)重算。日、五日均为百分比，持仓为手。黄金元/克，原油元/桶，欧线指数点，其余元/吨。郑商所 7 开头为 2027 年。

| 品种与主力 | 收 / 结 | 收对前收 / 结对前结 | 五日结算 | 主力 / 可比全月持仓增减 |
|---|---:|---:|---:|---:|
| 铁矿石I2705 | 614.5 / 619.5 | -1.52 / -0.88 | -0.96 | +46,862 / +47,221 |
| 螺纹钢RB2705 | 2940 / 2952 | -0.24 / -0.24 | +0.07 | -14,410 / -29,179 |
| 玻璃FG703 | 923 / 908 | +5.01 / +1.91 | +6.20 | +147,182 / +126,706 |
| 纯碱SA705 | 1030 / 1021 | +2.08 / +1.69 | +3.24 | +43,471 / +60,434 |
| 铜CU2702 | 92220 / 91760 | +1.47 / +0.66 | +2.75 | +2,578 / -11,679 |
| 黄金AU2702 | 790.66 / 790.32 | -0.43 / -0.91 | -1.23 | -1,755 / +687 |
| 原油SC2702 | 576.7 / 584.6 | -0.98 / +0.50 | +7.33 | +313 / -541 |
| 苯乙烯EB2702 | 8840 / 8920 | -0.58 / -0.15 | +7.89 | +28,823 / -2,998 |
| 乙二醇EG2702 | 4954 / 4958 | +0.06 / -1.02 | +4.80 | +13,451 / -11,289 |
| 多晶硅PS2704 | 34925 / 35450 | -1.34 / +2.69 | +10.09 | +4,636 / +5,827 |
| 碳酸锂LC2705 | 89800 / 90120 | -1.86 / -1.81 | +6.27 | +1,242 / -1,667 |
| 豆粕M2705 | 2964 / 2936 | +2.14 / +1.38 | +1.42 | +51,525 / +14,680 |
| 红枣CJ705 | 5310 / 5290 | +3.01 / +3.32 | -2.31 | -10,011 / -24,838 |
| 尿素UR703 | 1841 / 1836 | +1.21 / +1.60 | +3.44 | +10,273 / +3,837 |
| 欧线EC2701 | 3806.5 / 3795 | -0.87 / +0.46 | +5.37 | -1,582 / +169 |

77 对日收益中，13 对反号、58 对同号、6 对至少一端为零（收零 5、结零 6），缺值 0，剔零后反号 13/71。主力与各月总持仓变化有 21 对反号、51 对同号、5 对双零，缺值 0，非零中反号 21/72。[分月增减](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/chat/commodity_context.json)显示乙二醇 1 月减 36,705 手、2 月增 13,451 手，全月仍减。欧线 1 月减 1,582 手、3 月增 1,791 手，总量只增 169 手。两者都不支持从单月增减判定多空方向。

[夜盘分合约记录](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/night_session/latest.json)按前收→夜盘末根→日收拆点数。玻璃 FG703 为 879→896→923（18 日 23:00，+17、+27），乙二醇 EG2702 为 4,951→4,966→4,954（同刻，+15、−12），原油 SC2702 为 582.4→587.4→576.7（19 日 02:30，+5、−10.7），黄金 AU2702 为 794.08→792.32→790.66（同刻，−1.76、−1.66）。油在夜间涨过，日收已全吐回。改对前结 581.7，夜末涨 0.98%，仍是同一段变化。金属中铜逆势，红枣减仓反弹后五日仍跌，缺鲜果分级库存增量，均不追单边。

## 4. 当前供需与合约定价的分歧

**最后一期必须再涨 6.92%，才追得上下午三点的期价。** [上海航运交易研究所（筹）12 月 21 日四期表](https://www.sse.net.cn/index/scfisTrace)的欧洲基本港指数依次为 2,190.87、2,268.80、2,497.00、2,900.68，最新周涨 16.2%。按[6 月 18 日编制办法](https://www.sse.sh.cn/cninfo/notice/index/202606/P020260618666003631655.pdf)第 1.3、2、3.2 节，取上周一至周日实际离港成交舱单，分箱型剔除两端各 10% 箱量，再按指数方法加权。**今天 15:05 才发布，15:00 收盘无法交易这条新信息。**

[上期能源交割细则第 216—220 条](https://www.shfe.cn/regulation/ineregulation/businessmethods/delivery/202606/t20260626_832297.html)及[2026 发布日历](https://www.sse.net.cn/cninfo/notice/index/202512/t20251205_1411580.jsp)确定 12 月 14、21、28 日三次算术平均现金交割。设末期为 X，交割价为 (5,397.68 + X) ÷ 3。[EC2612 当日](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/latest.json)收 2,833、结 2,829.5，成交 194 手、持仓 895 手，较前日减 114 手。对应 X 分别为 3,101.32 和 3,090.82。**这是盘后重算的保本线**，无法据此声称市场已在公告后完成重定价。12 月 28 日 15:30 前若未正常发布，须遵循能源中心公告。

三个比较说明为何两边都不够稳。

- [华泰期货 12 月 18 日航运日报，新浪转载](https://stock.finance.sina.com.cn/stock/go.php/vReport_Show/kind/11/rptid/850905469444/index.phtml)跟踪马士基第 50、51、52 周每大柜 3,600、4,200、4,500 美元这一组报价。只采用同系列开价线索，剔除文末把 2,497 误标成 12 月 7 日的日期。按第 51 周比例，2,900.68 × 4,500 / 4,200 = 3,107.87。换第 50 周，2,497 × 4,500 / 3,600 = 3,121.25。价格相同，起点就能改变净利符号。
- [航运界 12 月 12 日](https://finance.sina.com.cn/money/future/wemedia/2026-12-12/doc-inkcweqf2862671.shtml)及[19 日](https://finance.sina.com.cn/money/future/wemedia/2026-12-19/doc-inkerrwx8929809.shtml)转述上海至欧洲基本港 11→18 日订舱报价，20 尺 2,969→3,049 美元，40 尺 4,707→4,859 美元。仅作涨幅映射，下一期分别约 2,979 和 2,994，偏向空头。不能把美元报价直接当指数点，亦不能混用两种箱型的绝对价。
- [Drewry 12 月 17 日](https://www.drewry.co.uk/supply-chain-advisors/world-container-index-assessed-by-drewry?stream=business)上海至鹿特丹每大柜 4,869 美元，与 4,859 仅差 10 美元，周涨却达 15%。只要部分早先高涨幅订舱延迟离港，最新订舱涨幅就低估末期，空头可能受损。亚欧及地中海下周公布的停航由 3 班降至 1 班，又限制涨价外推。优先用最近同系列周比作中性压力情景，因与待测航次相邻。不同承运人、订舱提前期和甩柜让它缺乏点预测精度。

[主力 EC2701 与 3 月 EC2703](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/chat/report/part-019.json)另看[具体合约](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/latest.json)。1 月收 3,806.5，较本次定盘高 31.23%，较 12 月收盘隐含的末期仍高 22.74%。3 月收 2,562。春节前后的 1,244.5 点折价要由未来各自三次均值解释，买 1 月并未买到便宜的 12 月尾款。

## 5. 产业链图

**集运。下一次上涨要靠旧订舱转成新离港，或者再涨一轮。** MSC [11 月 11 日](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-nwc-mediterranean-and-black-sea)与[11 月 25 日](https://www.msc.com/en/newsroom/customer-advisories/2026/november/price-announcement-trade-from-far-east-to-north-europe-mediterranean-and-black-sea)的远东至北欧公告中，12 月 1—14 日至 15—31 日，20 尺由 3,220 升至 3,920 美元，40 尺由 4,600 升至 5,600 美元。两档均涨 21.74%，这组公告里 21 日没有第二次提价。若整条航线从第 50 周起照此比例传导，折扣不变，末值约 2,497 × 56/46 = 3,039.83，追多亏 1,325 元/手。另作独立检验，若第 51 周仍有 f 比例的等效舱位按旧价、第 52 周全部按新价，则末值为 2,900.68 ÷ (1−f×10/56)。追多要 **f 大于 39.25%**。旧价生效日只占上一周一天，若航次均匀且按公告日切价，仅有 1/7。实际船期集中、前期锁价和延迟离港都可能推高 f。这是对尚未兑现的旧价比例提出要求，不能从公告推算真实箱量。

**玻璃—纯碱。玻璃去库可以伴随纯碱需求下降。** [光大期货 12 月 21 日上午转引隆众](https://finance.sina.com.cn/money/future/fmnews/2026-12-21/doc-inkeweav7746330.shtml)，截至 17 日一周，浮法玻璃产量 96.81 万吨，同比降 10.61%，厂库 6,380.5 万重箱，周降 151.2 万、同比仍高 8.96%。纯碱企业库存 135.96 万吨，周降 7.29 万吨。[郑商所手册第 20 页](https://www.czce.com.cn/cn/content_file/sspz/cjqh/pzjs/qh/2025/12/220904da91a94ed88666287b7f9f2f20.pdf#page=20)给出吨玻璃重碱耗用 0.18—0.23 吨。按 0.20，浮法单项每周同比少用约 2.30 万吨。发货恢复也能让两端厂库一起下降。[国家统计局 12 月 15 日](https://www.stats.gov.cn/xxgk/sjfb/zxfb2020/202612/t20261215_1966084.html)公布 1—11 月房屋竣工面积同比降 27.7%，还看不出需求能接棒。

[沙河样本 18 日上午](https://www.glass.sh.cn/52/24057.html)至[21 日 10:58](https://www.glass.sh.cn/52/24132.html)综合指数从 910.69 降至 909.20 元/吨。玻璃收盘却涨 44 元，走势相差 45.49 元，时点、品质、货地不同，不能称作基差。用[同为 2027 年 3 月的 FG703 和 SA703](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/latest.json)，粗算玻璃扣碱价从[879−0.2×989](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/snapshots/2026-12-18.json)升至 923−0.2×1,006，即每吨提高 40.6 元。若燃料、运费等增加同样多，利润增量消失。现货补涨并在产量稳定下去库才支持需求接棒。[原生仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/chat/futures/part-018.json)18→21 日玻璃 364→364、纯碱 951→951，未见同步消耗。

**乙二醇—聚酯。买现货紧张和买二月上涨相差两个时间段。** [生意社 21 日早盘](https://www.100ppi.com/qb/?pid=798)的进口聚酯级港口货 500 吨起售，相对 EG2701 报价，12 月 22 日前 +480 至 +530、25 日前 +440 至 +460、1 月 25 日前 +310 至 +330 元/吨。同样交至 12 月 25 日，18 日早盘中点 485、临收 452.5，今天 450，分别少 35 和 2.5。急货相对一月下旬中点贵 185 元，交期差已很大。报价缺同一仓库交割、税运和成交证明，只用相对时序。

[1、2、3 月日收](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/latest.json)为 5,062、4,954、4,845 元，连续两段各差 108 和 109。EG2612 仅成交 137 手，最高 5,380，所报结算 5,551 超过最高，不能拿与 1 月的 509 元差作可交易价差。[12 月 17—18 日装置与聚酯跟踪](https://finance.sina.com.cn/money/future/fmnews/2026-12-21/doc-inkeweav7746330.shtml)给境内乙二醇负荷 73.65%、聚酯约 76%，前者下滑、后者亦弱。海外重启消息还须看到实际船货，晚到可以推高急货，同时压低远端预期。仓单 2,957 持平。若同交期基差继续降、1−2 月差收缩，放弃短缺外推。反之先查到港及卸货，不能只看换月增仓。

**硅料—硅片。3 月比 4 月贵 1,865 元，货物若符合新升水标准，能留下的只有 135 元。** [广期所 4 月 1 日通知转载](https://www.gzjkqh.com/col13/13388)和[细则附表 4.1、4.2](https://np-newsimg.dfcfw.com/download/A2_cms_f_20260401174246838245?abc3433.pdf=&direct=1#page=16)显示，PS2704 起基准品纳入合格颗粒硅，符合更高标准的特定块状品升水 2,000 元/吨。[3 月、4 月收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/latest.json)为 36,790、34,925，结算 37,380、35,450 元。假设能接 3 月货并在 4 月以升水品交出，按收盘每吨只剩 34,925+2,000−36,790=135 元，按结算只剩 70 元，尚未计成本。品质不合格更差。

[广期所原公布费率，新华财经 2024 年 12 月 20 日转述](https://www.cnfin.com/dz-lb/detail/20241220/4161272_1.html)按仓储 4 元/吨日、交割 1 元/吨作压力基准。以 30 天、年化 3% 资金、两次交割各 1 元估算，总成本约 213 元，按收盘亏 78 元/吨。两次交割和仓储后仅余 13 元，资金年率须低于约 0.43%，还没有计质检、转注册和滑点。即使后续仓储费减半，3% 融资仍不划算。按年化 3% 和原仓储费，收盘价差留下的毛利只够持有约 18.94 天。货权与品牌能否接续也未证实，价差没有必然收敛机制。[InfoLink 12 月 16 日](https://market-report.infolink-group.com/energy-article/cn/)当周未观察到硅料现货成交，前期混包料少量成交 32—33 元/千克，配额尚属传闻。[仓单](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/chat/futures/part-018.json)11,280 持平。先看合格料成交和硅片订单，再判断是否存在独立于品级的短缺。

**内外铜。税后差额给的是摩擦预算。** 依[能源中心双合约问答第 13 问](https://www.ine.cn/upload/20201116/1605510692747.pdf#page=12)及[增值税法第十条](https://zhejiang.chinatax.gov.cn/art/2024/12/26/art_25716_84101.html)，按 13% 测算。[1 月 CU2701、BC2701](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/latest.json)收 94,240、84,830，沪铜除以 1.13 再减国际铜得 −1,432 元/吨，2 月 92,220、82,780 得 −1,169 元。改结算仍为 −1,379、−1,306。即使有适格主体和货源，1 月跨区转售的税运、融资、品牌转换若吃掉 1,432 元，差额就用完。[上期所 10 月 29 日已暂停 CU 保税交割](https://www.shfe.com.cn/publicnotice/notice/202610/t20261029_833879.html)，不能假设两仓单直接等价互换。沪铜仓单 13,406→11,375 仅说明该口径下降。

## 6. 统一机会榜

| 方案号 | 工具与方向 | 参考价及时点 | 持有期 | 五项评分 | 证据可信度 | 执行状态 | 触发与撤销 |
|---|---|---|---|---|---|---|---|
| E1 | EC2612 多1 | EC2612=2833点×50@2026-12-21 15:00日收 | 至12月28日现金交割 | 未评分（基准目标扣费为负） | 商品1层/低 | 放弃 | 【E1｜触发仅作重估，12月25日收盘前多家上海实际离港同口径样本支持末值高于3119.32点且期价不高于2833点；撤销样本不再支持或窗口届满】 |

实体层支持运价上行，不能证明再涨的幅度。几家运价调查与航商报价共同反映同一轮提价，合并为一层。近月收盘和持仓都下降，1 月溢价有旺季含义，国际航线与本地采样重叠，无同标的期权独立支持。价格余量是主要否决项。多晶硅跨月还要承担品级、注册与实物交割，玻璃需要现货跟上，均不升级为新仓。

## 7. 最多三张完整研究／交易卡

### 【E1】欧线 12 月，为什么连回到 2,800 也不自动买

| 工具与方向 | 观察与退出 | 风险边界 |
|---|---|---|
| EC2612 多 1 手，放弃 | 只在【E1】窗口重估，情景按 12 月 28 日现金交割 | 不假设中途能止损，末期持平每手亏 3,644 元，实际损失可能更大 |

**无有效入场单。** 以下是检验被放弃交易的边界。若只做一次选择，我愿意错过延迟离港带来的跳涨。按[标准合约](https://www.shfe.cn/products/futures/index_f/ec_f/standard_ec_f/202605/t20260511_831624.html)一手每点 50 元、每跳 0.5 点即 25 元。[12 月 18 日费率转录](https://www.quantcont.com/shouxufei/heyue/ec)列开仓万六，按 2,833 约 85 元。假设建仓至现金交割共 300 元，含开仓 85、交割与经纪费用预留 110、冲击 3 跳 75、按约 4.53 万元年化 4% 占用六日约 30，无展期。费用若为 600 元，多头末期门槛升至 3,137.32。

再按[长江期货 12 月 7 日公示的公司最高标准](https://www.cjfco.com.cn/main/customerservice/tradingguide/gssxfbzgs/index.shtml)测试，开仓万分之 24、交割万分之 0.8。以 2,833 开仓、2,835.18 交割，含上述冲击与资金成本共 456.30 元。周涨幅全传时净亏约 347 元，改用第 50 周为起点也转亏。这是单家公司收费上限，实际费率因账户而异。

设未来真实参考价为 P，按收盘价作比较，**多头要 X > 3P−5,397.68+18，空头要 X < 3P−5,397.68−18**。假设入场在 22 日，持有五个交易日至 28 日正常交割，表为每手人民币，忽略交割价末位取整。空仓增量为零。

| 末期情景 | X | 三次均价 | 多 2,833 | 空 2,833 | 多 2,800 |
|---|---:|---:|---:|---:|---:|
| 离港延迟，补涨 15%（取 Drewry 周幅压力） | 3,335.78 | 2,911.15 | +3,608 | −4,208 | +5,258 |
| 固定第 50 周比例 | 3,121.25 | 2,839.64 | +32 | −632 | +1,682 |
| 最近一周涨幅全传 | 3,107.87 | 2,835.18 | −191 | −409 | +1,459 |
| 最新 40 尺订舱周比 | 2,994.35 | 2,797.34 | −2,083 | +1,483 | −433 |
| 价格持平 | 2,900.68 | 2,766.12 | −3,644 | +3,044 | −1,994 |

全传路径最多容纳 109 元总成本，买价需低于 2,829.18，按跳价至多 2,829。改用 2,829.5 的结算参考仍亏约 16 元。按 2,833，末值需比本期高 7.54%，相当于传导报价涨幅的 105.5%，仅靠这一步提价做不到。反手空的门槛是 3,083.32，最新订舱周比支持它，但全传情景已亏。

若在 2,800 重算，多头仍需 3,020.32。仅传一半亏 267 元，全传相对不涨的净盈亏比 0.73，二态保本概率 57.74%，没有样本证明胜率能到这里。更关键的是，期价跌 33 点会把隐含末期下修 99 点，超过全传情景相对新保本线的 87.55 点余量。**若运价同步下修，便宜的期价并没有改善赔率。** 第 6 章只允许在可比离港信息先可见、随后有满足条件的价格时重估，不把 28 日公布后的结果用于入场。按现有报价，逻辑失效时不持有，也不假设中途能止损。

按[9 月 21 日合约特例](https://www.shfe.com.cn/publicnotice/notice/202609/t20260921_833507.html)、[风险细则第 85—87 条](https://www.shfe.cn/regulation/ineregulation/businessmethods/riskcontrol/202607/t20260721_832649.html)和[华创期货 12 月 18 日提示](https://www.hcqh.net/news/view/20360)，以结算 2,829.5 静态估算，交易所 22% 约 31,125 元，23 日结算起按不低于 30% 备约 42,443 元，[公司示例 32%](https://www.hcqh.net/news/view/20356)约 45,272 元。以昨结为基准的等比例 20% 压力，一次逆向约 28,295 元，两次连续跌停多头约 50,931 元、两次连续涨停空头约 62,249 元。未计取整和动态调整，实际可能提保、无量或处置异常。保证金不封顶亏损。

## 8. 商品期权专项

**黄金跨式需要的不只是方向，而且要足够快。** [沪金 2027 年 2 月合约 AU2702 的 16 腿](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/options/latest_shards/2026-12-21/SHFE/AU.json.gz)中，14 腿有成交、14 腿有 IV。2027 年 1 月 25 日到期，792 档购沽收 22.10、23.44 元/克，成交各 170、255 手，结算 25.72、27.40，分别使用收盘与结算会让跨式成本相差 7.58 元/克。两腿 Wind IV 均 22.92%，高于[同标的 20 日结算实现波动率](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/market_state_latest.json)20.43%。832 购、752 沽实际 Delta 为 0.2569、−0.2458，认购减认沽为 23.49%−24.56%=−1.07 个百分点。没有第二个可比到期，无法判断期限错位。

以[合约单位](https://www.shfe.com.cn/regulation/exchangerules/productrules/202512/t20251231_829960.html)1,000 克假设各买一手，收盘权利金合计 45,540 元。14:59:20 与 14:59:58 的卖一之和为 46.80 元/克，两个时点不同。下表以收盘基准加每组共 1,200 元的双腿往返摩擦和资金成本测试，取美式期货期权二叉树 400 步，利率假设 1.5%，365 日制，12 月 21 日到 28 日剩余 35→28 天，两腿同调。按给定 IV 起始模型值 44.77，入场仍按更贵的收盘数扣减，差异已含在下表。

| 12 月 28 日标的相对 790.66 | 隐波 19.92% | 22.92% | 25.92% |
|---|---:|---:|---:|
| −4% | −2,981 | +988 | +5,174 |
| 平盘 | −11,913 | −6,677 | −1,442 |
| +4% | −3,339 | +1,018 | +5,612 |

单位元/组。1,200 元是偏乐观的成本估计。仅按两笔异时卖一指示入场，较收盘就多付 1,260 元，哪怕退出和融资免费，也要从表内各格再扣 60 元。若再花 1,140 元，总摩擦至 2,400 元，三列各再减 1,200 元，涨跌 4% 且隐波不动也都亏。若持至到期并立刻消除行权所得期货敞口，理论支付为 1,000×期货价与792之差的绝对值，原成本下打平约 745.26 或 838.74 元/克。到期前平仓与此支付不能叠加。纯方向若用一手期货，4% 波动对应约 31,626 元毛盈亏，碰上反向跳空需追加保证金。假日跳价和汇率足以使卖跨式的尾部损失超过所收权利金，买卖两边均不做。

[多晶硅 PS2704 期权](https://github.com/farfromexact/China-Commodities-Engine/blob/3fefbe0926a374ac6bb7c42c800b8cf8de59d375/data/options/latest_shards/2026-12-21/GFEX/PS.json.gz)2027 年 3 月 5 日到期。8 腿中 6 腿有成交和 IV。35,500 档双边 IV 平均 37.97%，20 日实际 31.59%，40,000 购和 32,000 沽的 Delta 为 0.2694、−0.2686，认购贵 7.24 个波动率点。上行跳跃已收取明显溢价。35,500 购临收买卖 1,229／2,232 元，成交仅 84 手，不能用收盘合成完整曲面或推测卖方净仓位。

## 9. 下一合法交易窗口风险地图

[上期所 2026 休市安排](https://www.shfe.com.cn/services/calenderandholidays/holiday/)与[日夜时段](https://www.shfe.com.cn/services/calenderandholidays/tradinghours/)显示，今晚 20:55 相关夜盘开始集合申报，21:00 起连续交易，归 22 日。铜至次日 01:00，黄金、原油至 02:30。日盘已包含上一夜的价格变化。日盘结束后，[路透所引北京时间 15:37 行情](https://www.reuters.com/business/energy/oil-prices-rise-supply-worries-stoked-by-middle-east-attacks-2026-12-21/)显示 WTI 二月 80.65 美元/桶，只能与[18 日 CME 初报](https://www.cmegroup.com/daily_bulletin/current/Section61_Energy_Futures_Products.pdf)同月 80.69 作比较。内外油种、汇率和运保费不匹配，没有可锁的跨境价差。

欧线无夜盘，22 日 08:55 申报、08:59 撮合、09:00 连续交易，届时才有机会观察第二期公布后的价格。3 月与 1 月若因航线中断同时上涨，价差可能先扩大。玻璃与纯碱会共同暴露于地产和能源成本，纸面跨品种抵消不保证利润稳定。上述风险不能当成互相独立的新仓相加。

## 10. 未来24小时／7天事件

| 北京时间 | 新信息与改判 |
|---|---|
| 21 日夜至 22 日日盘 | 看 SC2702 能否保住日收、乙二醇本周同交期报价是否恢复，以及玻璃现货是否跟涨。急货独涨不支持二月普涨。油运再受阻可能同时推升进口成本与黄金波动 |
| 22—25 日 | 观察上海实际离港结构与延迟船舶。按【E1】只重估。23 日结算前准备近月提保，低成交下价差扩大会进一步吃掉小额边际 |
| 23 日 23:30 | [EIA 例行周报](https://www.eia.gov/petroleum/supply/weekly/schedule.php)。若原油、汽油同时去库且馏分油也走强，才比单一原油去库更支持终端紧张 |
| 25 日凌晨 | [CME 圣诞提前结算表](https://www.cmegroup.com/tools-information/holiday-calendar/files/2026/christmas-holiday-settlement-times-2026.pdf#page=1)对应黄金 01:30、能源 02:30，节前清淡可能放大跳价。天气若阻塞运输，须分厂库与在途，不能把单周去库全算成消费 |
| 28 日 15:00 后 | 欧线到期，15:05 计划公布第三期。若超时，按能源中心规则处理。没有可核的独立农业或公司定时事件能改变本次排序，不给豆粕单日上涨附加催化 |

## 11. 最终行动四行

A. 继续空仓，最近一轮报价涨幅全传也没有覆盖欧线多头成本。  
B. 【E1】限于重估，满足第 6 章全部条件再按第 7 章复算，不预挂单。  
C. 22 日日盘看实际离港与订舱的时间差，25 日收盘结束观察。  
D. 回避把硅料品级差当无风险月差，也不在郑商所和大商所重复报价上买波动。
