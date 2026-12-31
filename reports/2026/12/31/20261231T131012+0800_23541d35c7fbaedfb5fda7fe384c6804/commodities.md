# 商品 Radar｜不锈钢比镍贵出的部分，出口核验能解释多少？

北京时间信息截点 2026-12-31 07:44｜研究 v31，收件规则 v29。商品仓 `e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7`。外部资料12月31日回查，取截点前可证发布值，Wind与另查行情分列。 政策与镍链资料约08:01—08:15、挂牌资料08:40—08:51、期权资料08:45—08:56检索，12:46—12:53复查规则和披露时序，均为北京时间。

本文保留07:44时点的判断，实际交付晚于截点。下文“今天”和“未来24小时”从该截点起算，已过的观察或交易窗口不顺延，不能据此补做，也不推定成交。

## 1. 一句话结论

**继续空仓。** 未来24小时最可能错过大连三月玉米C2703续跌10元，一手空头扣费约赚70元。北港库存消化变慢，但收购也在减速，提前空要承担260元计划损失。

【K1｜触发仅观察31日日盘玉米能否下探2108；撤销本期不开仓，14:30结束观察】

收购均价若继续下降才值得重算卖压，但本窗口没有可核的新报安排，价格反弹也不重启。钢镍差缺同步成交依据，只作成本研究。

## 2. 数据质量与覆盖数表

**可以判断各月价格与持仓分化，不能把每个夜盘末值当作同时成交。**

|口径与北京时间|能用到哪一步|
|---|---|
|[全表](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/radar_screen.json)31日07:13生成，[逐月上下文](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/commodity_context.json)|77个不同品种全部读取。[29日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-29.json)与[30日16:10生成的日终](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/latest.json)各806张合约全部匹配，无新增退出。现主力各20个交易日，近次月72对，69对有标准分|
|[归属30日的夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/2026-12-30.json) / [归属31日的夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/latest.json)|前者513/806，后者07:13生成，观察528/795，另267无正成交分钟线，JR目录及WH五个月份共11张未入请求。均有55个现主力可分段。末笔已完成五分钟收盘，未确认交易所夜收，夜仓空缺|
|[字段修订](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/field_quality/part-001.json)、[12月15日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-15.json)和[16日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-16.json)|广期所15日48项零结算在17:01修复，次日昨结吻合。20日80组查过、9组待核，无已知未解错配。30日无下一日同约昨结时保留待核，26个零成交期权原始零结算按缺值|
|[30日逐约参数](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/contract_meta.json)及[条款](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/contract_terms.json)|77个主力乘数匹配，动态跳价、保证金与限幅缺，用12月19日复核的静态跳价与后述当期参数分别校核，执行前仍核交易所及经纪标准|
|[仓单记录](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/futures/part-018.json)、[期权质量](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/options/quality_latest.json)|仓单30日、31日07:01取得，76品种，EC现金交割。期权30日16:12，64品种454份，交易和定价覆盖见第8章|

[葵花籽油](https://www.cjfco.com.cn/main/a/20261110/83507.shtml)、[氢氧化锂](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50524)、[瓦楞原纸](https://www.shfe.com.cn/publicnotice/notice/202611/t20261127_834270.html)另核挂牌安排。[SO705](https://www.iweiai.com/hangqing/SO705)、[LI2706](https://www.iweiai.com/hangqing/li2706)、[CM2705](https://www.iweiai.com/hangqing/cm2705)的公开行情页滚动，未能固定截点快照，不以新页面倒填，也不并入仓内统计。[新增期权目录报道](https://finance.sina.com.cn/roll/2026-12-26/doc-inkfminr6622511.shtml)还涉及焦炭、热卷等，未将64种当成全市场。未取得可比交割口径时，外部检索未获得可靠数据，保留区域报价，不拿代理基差做交易依据。

## 3. 商品仪表盘

**能源化工26种中18个收跌、19个结算下跌，焦煤和铁矿却在三个时段走向相反。** 12月30日收盘/结算，涨跌按同一准确合约，分别对[29日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-29.json)及[23日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-23.json)收盘/结算，单位%。除白银元/千克、原油元/桶、欧线指数点外均元/吨。持仓为同月和全部可比月份的日变动，手。

|品种及合约|收/结|日%|五日%|主力/合计|
|---|---:|---:|---:|---:|
|[原油 SC2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-020.json)|555.8/566.9|-3.81/-1.17|−5.32/-5.26|2075/8324|
|[甲醇 MA703](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-018.json)|3109/3172|-4.34/-2.07|−3.87/-2.91|-89345/-159264|
|[液化石油气 PG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-019.json)|5663/5705|-3.69/-3.91|−3.66/-4.65|-5049/-6811|
|[聚丙烯 PP2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-019.json)|8273/8388|-3.08/-2.29|−3.54/-3.06|-7979/-18007|
|[纯苯 BZ2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-019.json)|7435/7542|-2.17/0.20|−1.51/-1.98|-2707/-2191|
|[PVC V2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-020.json)|5365/5322|1.04/0.95|+3.49/2.33|88408/88585|
|[焦煤 JM2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-019.json)|1377/1372|1.96/0.92|−1.29/-0.87|5201/19883|
|[铁矿石 I2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-019.json)|606.5/607|-0.74/-1.46|−2.41/-2.49|13784/35930|
|[白银 AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-020.json)|9886/9900|-2.09/-0.95|+0.66/0.48|-4345/12228|
|[氧化铝 AO2703](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-020.json)|2629/2636|0.57/1.15|−1.09/-1.05|15682/-14887|
|[不锈钢 SS2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-021.json)|13455/13440|-0.11/0.19|−1.57/-2.11|-5937/9121|
|[碳酸锂 LC2705](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-020.json)|85580/85660|1.42/0.94|−5.14/-5.64|6285/3471|
|[玉米 C2703](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-019.json)|2128/2130|-0.23/-0.28|−0.47/-0.56|31008/56315|
|[红枣 CJ705](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-017.json)|5020/4970|2.45/1.02|−3.92/-5.87|-11499/-18407|
|[集运指数（欧线） EC2703](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-020.json)|2267.5/2248|0.47/-2.11|−12.23/-11.44|81/-427|

与不锈钢配对看，[沪镍NI2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-021.json)30日收109850、结110010元/吨，对29日111460、111790跌1.44%、1.59%，五日跌2.61%、3.44%。[29日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-29.json)至[30日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-30.json)二月持仓少948手，三月多9327手，12个可比月份合计多10383手。两品种都可能有移仓，夜间增减仓未知。

[逐行重算](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/commodity_context.json)按未舍入值异号计，收盘与结算日收益77对，双非零70中14反号（收涨结跌9、反向5），含零7、缺0。主力与可比总持仓77对，双非零71中13反号（主增总减5、反向8），含零6、缺0。RR粳米、EC、SS两项都反号。用结算跌幅判断欧线日收方向，或只看白银主力推断全市场减仓，都会看错。

换主力仅两种。[铸造铝合金](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/futures/part-001.json)AD2702从17815到17675、仓−1385，AD2703从17445到17385、仓+1284，全月−145。[线材](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/futures/part-004.json)WR2701从3225到3263、仓−11，WR2707为3288不变、零成交、仓6手未变，全月−10。[棉纱换曲线](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/radar_screen.json)不延接旧价差。

|[29日收](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-29.json)→[前夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/2026-12-30.json)→[30日日收](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/latest.json)→[本夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/latest.json)|四次报价|三段增量|本夜对日收/日结%|
|---|---|---|---|
|MA703 23:00|3250→3205→3109→3066|−45/−96/−43|−1.38/−3.34|
|C2703 23:00|2133→2138→2128→2118|+5/−10/−10|−0.47/−0.56|
|JM2705 23:00|1350.5→1363.5→1377→1389|+13/13.5/12|+0.87/+1.24|
|I2705 23:00|611→608.5→606.5→602|−2.5/−2/−4.5|−0.74/−0.82|
|SS2702 01:00|13470→13475→13455→13645|+5/−20/+190|+1.41/+1.53|
|NI2702 01:00|111460→110730→109850→110010|−730/−880/+160|+0.15/0|
|SC2702 02:30|577.8→566.5→555.8→549|−11.3/−10.7/−6.8|−1.22/−3.16|
|AG2702 02:30|10097→9840→9886→9632|−257/+46/−254|−2.57/−2.71|

夜末对日收和日结有55对，双非零51对中10对反号，另4对含零、22个缺夜价。23时为30日晚，凌晨为31日。前夜对前收33涨21跌1平，随后日间15涨39跌1平，53个双非零里34个转向。能源连续下跌有别于白银的日间修复后再跌。PVC夜末5332，对收盘跌0.62%，对结算仍涨0.19%，日间逆势增仓尚不足以推断夜盘也获承接。

**上期跟踪**　[12月26日12:53的S2、B2](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/b99788d952c89873337a0fabaeda0d51227e2a96/reports/2026/12/26/20261226T131754+0800_8032254ed08199422a2833380e504b82/commodities.md)及[11:18的S1、B1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/b99788d952c89873337a0fabaeda0d51227e2a96/reports/2026/12/26/20261226T113848+0800_d4f6366b5074a58d66f2eae2e0844b33/commodities.md)均限28日日盘。[28日全会话](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-28.json)白糖SR705最高5127，低于两次卖档下沿5131、5155，未见触发证据，S2另须SR701卖一≤5077。顺丁橡胶BR2702区间17320—17935覆盖B1买档17320—17350和17900撤销线，B2仅观察17640且二三月差>380。缺同步双腿、时序及分窗盘口，B1路径未知，B2不能确认。S2、B2于10:00结束，S1、B1日盘结束到期，记录不全者依原约撤销。[07:21的C1](https://github.com/farfromexact/Global-Cross-Asset-Radar/blob/b99788d952c89873337a0fabaeda0d51227e2a96/reports/2026/12/26/20261226T074340+0800_48a985377c4819bb44632196dbde3a72/commodities.md)多沪铜CU2701空CU2702，同步可买差2770—2800且费用≤80，先见可卖差≤2690或现货联合反证撤。28日两腿收差3350，无法还原10:15前顺序，路径未知且到期。30日收差已到3520，BR二三月差仅315，糖五月收5149也不重启旧案。

## 4. 当前供需与合约定价的分歧

**甲醇库存还在降，外轮数字却无法支持给三月多头设一个到港门槛。** [光大期货30日15:52](https://finance.sina.com.cn/money/future/2026-12-30/doc-inkfwyuk0844657.shtml)报太仓小单3700—3710元/吨，三月3066比现货低端低634元，约17.1%。现货与三月的时间、品质及履约成本不同，不能等同套利空间。[新华财经30日](https://www.cnfin.com/yw-lb/detail/20261230/4515970_1.html)转引隆众港存47.92万吨、周降2.26万吨，甲醇制烯烃开工78.38%、每吨亏逾2000元。

光大同篇还列外轮4.41万吨、下周预估到港15万吨、开工90.34%。[隆众23日发布](https://qhweb.eastmoney.com/news/202612233962231572.html)已把4.41明确记入截至23日一周的50.18万吨库存，当周去库5.76万吨。[国泰君安27日周报](https://stock.finance.sina.com.cn/stock/go.php/vReport_Show/kind/11/rptid/851765543044/index.phtml)复核这一组，90.34%也属18—24日。按该周同口径倒推，除显性外轮外的合计净流出约10.17万吨，内贸进出和提货都在其中。不能沿用4.41再和下一周的2.26相加。15万吨预测未标具体起止日，外轮抵港还要等泊、卸入监测库，再赶调查截点，未核实际时滞，撤回固定兑现比例。

[30日另一则转述](https://www.sina.cn/news/detail/5381825908180749.html)的7.1万吨未能与隆众原表核齐，仅测敏感度。若7.1与当周去库同范围，则净流出9.36万吨。若随后真正入库7.5万吨，库存降至46.06万吨，若净流出再降20%则为47.932万吨，几乎走平。用错周的6.67当平库量会算成48.75万吨，方向翻转。重估须同时看到注明调查周的卸货入库、内贸和期末库存，且修正后的三月曲线仍给足空间。此次只保留低库存支持，船期不触发开仓。

[MA701、703、705同月行情](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/latest.json)从29日收3440/3250/2977到30日3378/3109/2879，再到[23时](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/latest.json)3371/3066/2863。一三月差从190扩至305，三五月差却由273缩到203。近端紧缺收益更多留在一月，追多三月仍在为比五月高203元的保障付钱。一月临交割，五月对眼前船期不敏感。三月成交254.62万手、持仓111.16万手，[12个月合计](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/commodity_context.json)减15.93万手，已在去杠杆。夜低3063、末值仅高3元，尚无可靠反转。

**玉米要分清反弹的原因。** [农业农村部12月10日供需表](https://scs.moa.gov.cn/jcyj/202612/t20261210_6490149.htm)的2026/27年度产量30600、进口600、国内消费30835、出口1，结余变化364万吨。用[国家统计局11日实产](https://www.stats.gov.cn/sj/zxfbhjd/202612/t20261211_1966059.html)30990.7替换产量，静态结余变化754.7万吨，多出约4.62天消费，仍可能被饲用需求上修吸收。[中粮期货30日转引钢联](https://stock.finance.sina.com.cn/stock/go.php/vReport_Show/kind/11/rptid/851955091432/index.phtml)显示25日北方四港库存258.1万吨、周增1.8，下海量42.1、少14.2，库存覆盖从4.55升到6.13周。149家深加工周消费少2.52万吨，另95家库存增10.71%，不混分母。

反证是[辽宁11月25日](https://lcj.ln.gov.cn/lswzcb/xwdt24/tjxx/2026112615150197832/index.shtml)、[12月5日](https://lcj.ln.gov.cn/lswzcb/xwdt24/tjxx/2026120714260085870/index.shtml)、[15日](https://lcj.ln.gov.cn/lswzcb/xwdt24/tjxx/2026121612070424997/index.shtml)、[25日](https://lcj.ln.gov.cn/lswzcb/xwdt24/tjxx/2026123013463586496/index.shtml)累计收购868.1、943.2、997.8、1042.3万吨，十天增量一路放慢到44.5。[29日省内监测](https://lcj.ln.gov.cn/lswzcb/xwdt24/tjxx/2026123013471054019/index.shtml)平均收购2131、进厂2142元，三月夜末已低13、24元。卖压能否赶在增储前释放比年度总量更要紧。

[Wind仓单分片](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/futures/part-018.json)取30日对29日品种原生计数，玉米105238→110538，甲醇4405→4405，镍76699→76543，不锈钢41825→41454，原油3181000不变。[公开汇总](https://www.bulktrade.cn/?list_87/dr20261230_c271c13a.html=)与玉米数相合，[另一汇总](https://data.bywl.top/warehouse/)为166753，未核交易所逐库表，且[部分交割库暂停业务](https://www.ghlsqh.com.cn/company/news/show-29491.html)，只承认登记增加，不折算三月可交割吨数。

## 5. 产业链图

**原油到化工，价格先跌，区域紧张仍有溢价。** [美国能源信息署12月30日周报](https://www.eia.gov/petroleum/supply/weekly/archive/2026/2026_12_30/download/summary.txt)显示，至25日当周，商业原油增500万桶至4.283亿桶，比五年同期高1%。馏分油增440万桶，四周表观消费同比−7%，支持炼厂对原油的拉动变弱。但汽油减50万桶，丙烷与丙烯合计减520万桶，油品不能一律看空。

**这500万桶中有多少可以外推？** [同日平衡表第1页第13—17行](https://www.eia.gov/petroleum/supply/weekly/archive/2026/2026_12_30/download/overview.pdf)按千桶/日计，商业累库速度由118升至709，表列增量590（各格独立取整）。包含战略储备的总累库速度由−405变+179，变化584。炼厂投入少225、出口少85有利累库，但进口少420，净进口反而少335。最敏感的是平衡调整从−336变+391，摆动727。机械锁在零或上周水平、其他行不动，商业库存一周增量分别约为(709−391)×7＝223万桶、(709−727)×7＝−13万桶。这只测外推风险，库存实测仍用原值，调整项没有独立的供给含义。若下期调整回落仍累库且馏分油继续弱，才更像持续宽松。

[新华社31日05:33](https://www.xinhuanet.com/fortune/20261231/f419bf571dc84005b8e8f97cdc0daa7d/c.html)与[路透30日结算报道](https://live.euronext.com/en/financial-news/oil-down-3-us-inventories-rise-prices-still-sharply-year)对应的纽约轻油、布伦特2027年2月分别为76.36、87.03美元/桶，日跌3.26%、2.62%，布油溢价从10.44扩大至10.67美元。[每经06:05快讯](https://www.nbd.com.cn/articles/2026-12-31/4692156.html)报主力77.43、85.45，未列月份及结算时点，舍弃这组数。路透调查原预期去库210万桶，意外已很大，继续追空还得有新一轮供需下修。

按[美国能源信息署12月30日公布的纽约港汽油](https://www.eia.gov/dnav/pet/hist/EER_EPMRU_PF4_Y35NY_DPGD.htm)、[超低硫柴油](https://www.eia.gov/dnav/pet/hist/EER_EPD2DXL0_PF4_Y35NY_DPGD.htm)和[库欣原油](https://www.eia.gov/dnav/pet/hist/RWTCD.htm)估算，12月29日每桶3∶2∶1裂解毛差为(2×2.225＋2.985)×42÷3−80.90＝23.19美元，22日输入2.304、3.388、86.64，毛差25.30美元，柴油单项由55.66缩到44.47。跨区未扣运费与加工损耗，只检验边际变化。 [ICE到期表](https://www.ice.com/products/219/brent-crude-futures/expiry)显示布油2027年2月合约已于当地12月30日到期，不与下一主力相连。上海原油SC2701日量仅13手，夜末00:35也仅6手。看二月减三月，日收8.9、夜盘同刻8.6元/桶，仍有近端溢价。[UKMTO 29日海峡事件](https://www.ukmto.org/-/media/ukmto/products/20261229-ukmto_warning_279_26.pdf?rev=0a2db7c551c94303a03f6ac5969332c6#page=1)与[30日美国讨论军事行动的媒体报道](https://www.axios.com/2026/12/30/trump-iran-meeting-national-security-team)支持检查运输中断，尚不能证明甲醇船延期。若国内价差倒挂结束且仓单增加，能源下跌向化工成本传导才更可信。

**粮食到加工，采购节奏可以压过增产。** [玉米跨月](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/commodity_context.json)一月减16257手、五月增25106手、三月也增31008手。[三五月末值](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/night/part-005.json)远月贵43元，跨到五月还有[仓储与注销](https://www.hsqh.net/col230/4842)成本。饲料或深加工提前锁粮会先抬三月，新增收储亦然。三月比一月少交割扰动，比五月更直接承接春节前售粮。新粮到港快而下海量仍弱才有第二段卖压。

**镍铁到不锈钢，比例费不足以单独解释钢价。** [印尼贸易部12月22日](https://www.kemendag.go.id/index.php/berita/siaran-pers/kemendag-sosialisasikan-kebijakan-tata-kelola-ekspor-sda-strategis)披露1月1日起启用NADI，38号条例新增两个须技术核验的镍生铁税号。[Katadata 12月23日报道](https://katadata.co.id/berita/energi/6b2ba039d0dc1/fee-ekspor-dsi-ancam-gerus-25-keuntungan-industri-pengolahan-nikel)的服务费为出口离岸货值的0.5%加每份合同上传费250万印尼盾。[30日行业仍争取过渡期](https://www.shangbaoindonesia.com/read/2026/12/30/economy-1798625024)。以[SMM 30日15:33高镍铁到港含税1034.5元/镍点](https://news.smm.cn/live/detail/GGS7L34EEOK3GZEKTIT43F3LOBUC5YB4BRPN3II)作比例敏感度，按[304钢含镍8%情景](https://www.shfe.com.cn/content/2019-SS/QA.pdf#page=17)，若每镍点价格上涨0.5%并全部转嫁，钢的成本增加1034.5×0.005×8＝41.38元/吨。实际计费基数是离岸货值，到港含税价另含运保和税费。还要知道每单吨数、品位、汇率和供应商让利才能分摊固定费。电解镍110600折1106元/镍点，直接差71.5与原文贴水55.25口径不同，两者均高于上述5.17元/镍点的变化。炉型和铁元素也限制纯镍替代。

[30日收盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/latest.json)至[31日01时末值](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/latest.json)，二月钢涨190、纯镍涨160元/吨，钢减0.08倍纯镍从4667升至4844.2，扩大177.2。固定纯镍时，仅解释差值需镍铁涨22.15元/镍点。按实际两腿变化，其他成本不动、全部转嫁，需涨（177.2＋0.08×160）÷8＝23.75元/镍点，约为比例费敏感度的4.6倍。三月同口径差也扩144.8，二月只多扩32.4。若是普遍的成材重估，就只有这32.4有相对回落的理由，且也未必收回。

更强的反证来自[方正中期25日调查](https://stock.finance.sina.com.cn/stock/go.php/vReport_Show/kind/11/rptid/851532507034/index.phtml)，24日89库钢库存96.57万吨、周降4.27%，[高碳铬铁也涨](https://news.smm.cn/keywords/%E5%BA%93%E5%AD%98?page=4)。可能是钢端独强。只空钢会直接承担去库风险，配镍仍有铬、废钢和不同镍源的残差。一单放行只证明该批通过核验，装船、海运、清关入库、钢厂消耗旧料后，新价才能逐步影响实际成本。单看4日含税价，即使未超1040，也可能仍是旧货。连续多批通关、同口径到港价稳定且成材转累库，才支持更广的收窄。若去库持续，或港口滞留并伴随到港升水，就放弃这一解释。

**焦煤对铁矿，供给分化胜过钢需复苏。** [Mysteel 28日口岸调查](https://list1.m.mysteel.com/zhishi/jinkoumeixingqing.html)甘其毛都通关缩量、库存低于220万吨，[45港21至27日到货](https://www.cnfin.com/kx/detail/20261228/4514591_1.html)却增42.1万吨至2609.6万吨。钢厂进口矿库存8767.83万吨除以日耗274.72万吨约31.92天，恢复前值31.60天要日耗约277.46万吨。[安粮期货29日样本](https://stock.finance.sina.com.cn/stock/go.php/vReport_Show/kind/11/rptid/851911575285/index.phtml)支持铁矿偏弱。若通关恢复或铁水反弹，价差收敛。五月矿已从611到602，追空特别怕节前补库，回到610.5附近才值得重算，暂不与甲醇并押国内工业放缓。

**运输到交割，节后有几周能降价比眼下的运价更重要。** [12月28日SCFIS欧线3196.04](https://www.sse.net.cn/index/singleIndex?indexType=scfis)，[EC2701、2703](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/futures/part-004.json)收3768.5、2267.5，结3765、2248点，收差1501、结差1517。[指数编制规则](https://www.sse.net.cn/cninfo/notice/index/202606/P020260618663282893229.pdf#page=5)按上一周离港结算运价，按[日历](https://en.sse.net.cn/eninfo/Bulletin/202612/t20261208_1481071.shtml)和[交割三期均值](https://www.shfe.com.cn/products/futures/index_f/ec_f/manual/202511/P020251118364288519657.pdf#page=36)，一月看11、18、25日，三月看15、22、29日，尚无一期锁定。若首期都是3196.04，余两期平均须达4054.73和1803.23点才能打平收盘。若从3768.5每周低6%，九周约2159，七周约2444，判断相反。[马士基复航安排](https://www.maersk.com/news/articles/2026/11/16/structural-changes-ae1-ae2-ae3-gemini-trans-suez)利于释放运力，[春节停航](https://www.maersk.com/it-it/news/articles/2026/12/11/chinese-new-year-blank-sailings-far-east-europe)会减少有效降价周。油轮遇袭未证明集装箱改航，确认前不接三月下跌。

新能源方面，[12月工业硅调查](https://www.cnfeol.com/jinshugui/)增26950吨、[多晶硅](https://cn.investing.com/news/stock-market-news/article-3732326)少9996吨。按[单位消耗1.08](https://www.htfc.com/wz_upload/png_upload/20260914/1789355310547be9122.pdf#page=5)估，合计边际宽松约37746吨，未含有机硅和出口。[25日社会库存](https://news-pro.smm.cn/article/FYPHYP2ALB7YKT72KLMH337A7VYHVJSS6VU6KNA)反降1.5万吨。若一月多晶硅降至7.5万吨，工业硅从329540降至326084吨就能抵消新增需求降幅，故只看排产验证。

## 6. 统一机会榜

**空仓排在所有新仓之前。** 可核单腿中，三月玉米的库存压力比甲醇反弹有更直接的供需依据。玉米已跌至区域收购价下方，反弹时又难辨是否有人抢粮。钢镍的价差可以计算，尚不能作为一个可执行的组合定价。

现=参考价，条=条件价，分数不代表胜率

| 方向 | 总分 | 逻辑25 | 赔率25 | 催化20 | 价与波15 | 技术15 | 预期持有 | 阶段 | 工具 | 亏损封顶 |
|---|---|---|---|---|---|---|---|---|---|---|
| K1 新粮压力 | 现57 | 17 | 10 | 12 | 8 | 10 | 4日 | 受限 | C2703 空1 | 否 |
| M1 甲醇修复 | 现53 | 14 | 11 | 12 | 9 | 7 | 3日 | 受限 | MA703 多1 | 否 |
| N1 钢镍差收窄 | 未评分 | 13 | — | 10 | 8 | 7 | 3至6日 | 受限 | NI2702 多2；SS2702 空5 | 否 |

- K1｜C2703=2118元/吨×10@2026-12-30 23:00五分钟末值｜商品2层/中｜现价｜【K1｜触发仅观察31日日盘玉米能否下探2108；撤销本期不开仓，14:30结束观察】
- M1｜MA703=3066元/吨×10@2026-12-30 23:00五分钟末值｜商品2层/中｜现价｜【M1｜触发仅观察31日日盘能否回到3109；撤销本期不开仓，15:00结束观察】
- N1｜NI2702=110010元/吨×1@2026-12-31 01:00五分钟末值；SS2702=13645元/吨×5@2026-12-31 01:00五分钟末值｜商品1层/低｜未评分（未证实两腿可按该配比同步锁定，组合成本后赔率不可核）｜【N1｜触发仅观察1月4日至5日放行与镍铁到港报价；撤销本期不开仓，5日14:55结束观察】

- 【K1】价格下跌且主力、各月合计持仓增加算价格量仓一层，北港库存覆盖升至6.13周及加工放缓合算实体一层。增仓不识别空头。采购放慢、收购价仍高限制现价赔率。第7章解释为何不给等待分。
- 【M1】港口低库存与近端曲线各一层。夜末贴近低点，三月相对五月走弱。若同周实卸与库存证实继续去库，且三月相对五月转强，再评估能否超过玉米。本期无可靠条件价。
- 【N1】只把境外收费相对价差变动较小计作一层间接依据。去库和跨月同涨削弱逻辑，通关到补库的时差削弱催化，差值加速也可能反映成材重估。仅列可判断的分项，不给现价、条件价总分。

## 7. 最多三张完整研究／交易卡

**三张卡都只做情景研究，无开仓或加仓安排。** 各方案内用同一退出日比较参考价、假设起点与空仓。净比为目标净利除以计划净损，门槛为净损除以两者之和，未给路径概率。中途退出以最先出现者为准，跳空按实际可退价计。所有合约均2027年，[到期](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/contract_meta.json)甲醇与玉米3月12日，钢镍2月15日，测算均在到期前结束，不加仓、不展期、不交割。报价、[跳价](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/contract_terms.json)、交易时段与有效条款须复核。

**【K1】大商所玉米C2703空一手的代价。** [30日23时末值](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/latest.json)2118元/吨，日收2128、结2130。[参数转录](https://www.9qihuo.com/shouxufei/c)10吨，1元一跳，保证金7%、限幅6%。【K1｜触发仅观察31日日盘玉米能否下探2108；撤销本期不开仓，14:30结束观察】

[辽宁省粮储局发布序列](https://lcj.ln.gov.cn/lswzcb/xwdt24/tjxx/index.shtml)显示第49至52期分别发布于12月9、16、23、30日，连续四个周三。[30日第52期](https://lcj.ln.gov.cn/lswzcb/xwdt24/tjxx/2026123013471054019/index.shtml)对应29日玉米平均收购价2131元/吨。未核到31日14:30前能发布下一笔同口径均价的安排或临时渠道。反弹时缺了这笔信息，就难以排除当地抢粮。不给条件分，撤回本窗口首笔。即使临时看到低于2131的值，也只核对地区、发布时间及买粮原因，不追溯使用此前的期价。若收购均价回升，或北港下海量恢复到前周56.3万吨附近，或东北新增收储确认库点并于1月6日或之前起收，卖压判断减弱。

以[30日全日高](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-30.json)2140上一跳2141作失效参照。[三月玉米20日结算波动率](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/report/part-019.json)年化7.60%，按2118×7.60%÷√252约10元一天，四个交易日约20元，下沿取2098。夜高2126，回到日收2128需反弹约一个日幅。若五月留在2161，三月2128时远月仍高33，月差只作观察。

用[3日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-03.json)收盘作起点，[4日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-04.json)至[30日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-30.json)共19次，C2703当日高点较前收至少高10元的5次为[10日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-10.json)2156（+13）、[14日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-14.json)2162（+23）、[17日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-17.json)2170（+12）、[21日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-21.json)2164（+11）、[25日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-25.json)2160（+34）。其中[17日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/2026-12-17.json)、[21日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/2026-12-21.json)、[25日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/2026-12-25.json)夜盘已满足，不能把5/19当今日日盘概率。

仅为检验提前做空的得失，假定从31日日盘起算，2098或2141先到即退，若买粮反证先到则按首个可买回价测损益，最迟1月6日14:50退出。下表2128仅检验反弹10元的价值，不代表能等到价格与新报同时出现。

|空头起点|2098|2118|2141|保本|净比|两态门槛|
|---|---:|---:|---:|---:|---:|---:|
|2118|170|−30|−260|2115|0.65|60.47%|
|2128|270|70|−160|2125|1.69|37.21%|

按每手10×（入价−回补价）减30元，含手续费8、两跳20及资金预留2元。基准是售粮偏慢，先横在2118附近。若首日直接到2108并退出，按完整费用预算净赚70元。若反弹至2128而需求未变，按此价起算，回到2118同样只赚70元。若涨因抢粮或收储，放弃可避开越过2141才在2158买回的430或330元损失。两种行情可以先给出同一个价格。到价原因没有确认，不能只选好的一边。

若只能到2108，2128起算、总耗35元时赚亏各165元。总耗60元时赚140对亏190，等利损起点升到2130.5，超出2128—2130的整个比较区间。按2130结算占用1491元。依[大商所风险管理办法第十九条（2024年12月4日修订文本转发）](https://www.jingduqh.com/news/2715.html)测压，正常6%，若首日形成不利单边市且按2257结算，次日幅度9%，保证金11%，占用约2483元，另备盯市损失。若次日再至约2460，2118起算首板和两板净损1420、3450元，2128起算1320、3350元。涨跌停板取整与临时调整会改变结果。

**【M1】郑州甲醇2027年3月只做损益对照。** [MA703夜末](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/night/part-012.json)3066元/吨，夜开3078、高3093、低3063。30日收3109、结3172。【M1｜触发仅观察31日日盘能否回到3109；撤销本期不开仓，15:00结束观察】

假设一手10吨，按[12月16日同月结算](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/market_state/part-002.json)3016止损、3172止盈，最迟1月5日14:55退出。费用14、两跳20、资金2，合计36元，保本3069.6元/吨。3066回到3109净赚394，持平亏36，触3016亏536，冲3172才赚1024。远目标净比1.91、两态门槛34.36%，按较可信的日收则为0.74和57.63%。若只能以夜开3078进入，到3109只赚274对亏656，门槛70.54%。[较高费率](https://www.xzfutures.com/article/10099976/index.html)和双倍滑点下总耗约73，再少37元。

[二月、五月](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/latest.json)若不动在3168、2863，三月回3172要二三差由102到−4、三五由203到309。缺少节前后全曲线共同回升的证据。即使时点一致，实物去库也未必能在退出前推升三月。按3109等利损入价3058.9，低于夜低，只凭回调也不参与。若首日直接修复到夜高3093且退出，按完整费用预算可能少赚234元。

[交易参数](https://chinaexchangecirculars.com/zh/parameters/czce/ma/)及[费率](https://www.9qihuo.com/shouxufei/MA)一般保证金7%、限幅6%，按3172占2220元，若经纪12%占3806元。按[风控规则](https://www.czce.com.cn/cn/uploadfile/2022/09/06/20220906164758217.pdf#page=4)以首日2981、结算也在首板且扩至9%约2712测压，现价亏886、3576元。提保至11%需3279元，另有浮亏。

**【N1】多沪镍NI2702两手、空不锈钢SS2702五手仅作价格对照。** [31日01时](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/latest.json)分别110010、13645元/吨。镍1吨/手、钢5吨/手，按每吨钢定义S＝钢价−0.08×镍价。【N1｜触发仅观察1月4日至5日放行与镍铁到港报价；撤销本期不开仓，5日14:55结束观察】

[上期所10月23日通知](https://www.shfe.com.cn/publicnotice/notice/202610/t20261023_833816.html)把镍和不锈钢分别列入套利指令品种，跨品种组合另行通知。[11月26日上期发〔2026〕412号](https://www.shfe.com.cn/publicnotice/notice/202611/t20261126_834231.html)列明12月7日起支持热轧卷板与螺纹钢的跨品种组合。未核到能把二月镍多2手和不锈钢空5手作为一组同时全部成交的机制。同秒足量报价仍可能只成一腿，撤单也无法锁住紧急平仓成本。同步锁定是必要条件，故撤回整组，也不采用分腿替代。以下只算两腿都能按假定价格变动时的经济敞口，不计作空仓所错过的收益。

**改变样本就得不到同一个入场区间。** 以[25日收差4701.8](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-25.json)为前高和完全修复情景。[2日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-02.json)至[30日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-30.json)二月同约收差的20个日变化样本标准差76.37。前高加两倍日幅和41.38元费用传导约4896，取整再加两跳钢价得到4900—4910。只看[16日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-16.json)以来10个变化，标准差90.53，同法为4924.2，已在区间之外。固定镍110000、钢13700在算术上给出4900，既不能证明可成交，也没有理由坚持较低的界线。5000相对4900再扩约一个近期日幅，仅作压力边界。

按[上期所6月30日通知](https://www.shfe.com.cn/publicnotice/notice/202606/t20260630_832357.html)，NI2702与SS2702一般持仓保证金分别为12%、7%，常规限幅10%、5%。结合[镍业务细则第二十九条](https://www.shfe.com.cn/index/othercontents/2026_Futures-Options/rules-1.pdf#page=5)、[9月24日发布的不锈钢业务细则第四十七条](https://www.shfe.com.cn/regulation/exchangerules/productrules/202608/t20260831_833156.html)和[7月6日发布的风险控制办法第五、八、十三条](https://www.shfe.com.cn/regulation/exchangerules/otherrules/202606/t20260622_832192.html)，交割月前第一月首个交易日适用10%，前一交易日结算调整，多项标准取高。故31日结算起及1月5日情景均按镍12%、钢10%计。固定[30日两腿结算](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/latest.json)110010与13440元/吨，不计抵扣，2×110010×12%＋25×13440×10%＝60002.4元，比节前7%钢保证金口径多10080元。

每组净额为2×镍价变化−25×钢价变化−费用，即25×（起始S−退出S）−费用。每腿每次各一跳，镍2×10、钢5×25，往返290元。手续费预算64，资金按60002.4元年化3%计，8天或3天四舍五入为39或15元。分别从31日和1月5日起，统一到1月8日14:55，先触对应目标或5000便停止计价。价差原地退出亏393或369元。下表金额为元，门槛只针对4701.8与5000两种端点。

|起点S|完全回落4701.8|回到4844.2|扩大至5000|保本S|净比|两态门槛|
|---|---:|---:|---:|---:|---:|---:|
|4844.2|3167|−393|−4288|4828.48|0.74|57.52%|
|4900（假设）|4586|1026|−2869|4885.24|1.60|38.48%|

**更可信的是高差延续。** 三月同步走阔与成材去库都反对完全修复。二月仅收回多扩的32.4至4811.8，参考组只赚417，对亏4288，净比0.097、两态门槛91.14%。若扩大后也只收回32.4，4900起算仅赚441，对亏2869，门槛86.68%。即使一批放行且4日镍铁报价未超过1040元/镍点（1034.5加上述比例费约数），也无法排除旧料定价。阻运或去库加快更不能按原目标计。每次三跳、资金6%时，八天总耗约1013，收回32.4仍亏203。

**同一次冲击要分清起算价。** 以夜末为起点，按30日结算分别施加镍跌10%、钢涨5%，不取整板价约99009、14112，计393元后损34070元。若两腿均形成不利单边市且按板价结算，次日按13%、8%扩板，保证金按15%、10%约64983元，另有浮亏。再触板约86138、15241，累计损约88036元。若4900的假设组到达相同端点，入差与费用合计改善1419元，仍损约86617元。若直接对夜末各冲击−10%、+5%，则损39451元。后者只测相关性断裂。流动性消失可能造成更大损失，保证金与5000都不能封顶。

**用同一笔计划损失挑战空仓。** 以约530元风险、同到1月5日14:55为比较窗口，玉米两手对甲醇一手，保留各自全程费用预算60、36元，不把玉米四日目标前移。若先触失效位，分别损520、536元。到时仍在起点各亏60、36元。玉米跌至2108、甲醇回夜高3093且均未先失效，分别赚140、234元。玉米跌到2103才以240元超过后者。按各自首个不利停板，损失却是2840与886元，计划风险相近也不能消除尾差。这里只用整数手比较，实际评估的第一笔均是一手。

甲醇修复的收益较大，但需三月扭转日夜连跌，低库存与一月溢价未能阻止三五月差走弱。玉米延续有库存消化放慢支持，故更担心错过它。若下海量恢复且甲醇同周去库与曲线同步增强，取舍才可能反转。玉米若只跌10元，净利70对计划损260，尚无把握覆盖78.79%的两态门槛。钢镍实际组合赔率无法核实，即使按上面的理想化测算，收回32.4的净比也低于玉米的0.27。空仓交易损益为零，优于提前跨年押注。能源反弹可能同时抬升运粮和炼钢成本，不叠加相关风险。

## 8. 商品期权专项

**期货更直接，买波动最值得算的是棉花，扣完假期损耗仍缺优势。** [期权抽样](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/options/latest.json)与[研究字段](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/options/quality_latest.json)在5080个目录代码中选454份，成交354、零成交100、成交未知0。IV、Delta、Gamma全样本依次为354/454、442/454、442/454，正成交各354/354。历史双边420/454，正成交352/354。63个品种444份标的同主力，另10份[动力煤](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/options_CZCE_ZC/part-001.json)标的ZC702而主力ZC701，全部零成交。每品种仅一个到期，不能建期限曲面。 [上期所8月31日上市通知](https://www.shfe.com.cn/publicnotice/notice/202608/t20260831_833171.html)明确热卷和不锈钢期权9月10日上市，不锈钢首日标的为SS2612和SS2701。仓内这批样本没有不锈钢期权，未核到SS2702对应的同刻可比权利金。不能把其他月份套到二月，也不能用一条期权腿保证钢镍同时成交。

[局部曲面](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/options/surface_latest.json)59组平值有效，58组有历史双边、仅21组两腿时间戳相同。两翼实际绝对Delta距0.25不超过0.05有25组，收紧至0.025剩14组。平值以日收或结算分别反推美式IV，与[12月2日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-02.json)至[30日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-30.json)21次同约价格的20个日收益样本标准差乘√252比较。两种口径都折价14、都溢价24、方向翻转21。[白银AG2702](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/options_SHFE_AG/part-001.json)收盘IV/RV为47.20/51.44%，结算51.32/30.72%，大跌后旧9900平值已远离9632，不据结算卖波动，跳空、提保和提前指派可能压倒时间收入。

[棉花CF705逐腿](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/options_CZCE_CF/part-001.json)4月13日到期，14400认购/认沽日收328/382、结341/373，历史卖价348/372，持仓8050/13721。15000购和13800沽Delta为+0.2525、−0.2669，IV 11.91%减13.12%＝−1.21个百分点。平值Wind 11.74%，收盘反算11.62%低于RV16.67%，结算11.69%低于15.65%。但[25日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-25.json)及[28日](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/snapshots/2026-12-28.json)两天下跌贡献约74%收盘收益平方和，拿掉后RV仅9.37%。[夜盘](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/night_session/latest.json)23时14390，较日收14365仅涨25。

用美式期货期权CRR二叉树900步、ACT/365、年率1.5%重估。买14400跨式各一手、[每手5吨](https://www.czce.com.cn/cn/uploadfile/2024/02/07/20240207153916162.pdf#page=1)，31日09时按夜末及收盘反算两腿IV 11.31%/11.94%起算，余103.25天，模型合计707.53元/吨。1月4日14:55余约99天，往返价差30元/吨、[费用](https://www.czce.com.cn/cn/rootfiles/2019/01/23/1545635406459523-1545635406473007.pdf#page=1)和资金合计约7元，共157元。未做动态对冲。下表为同组退出净额，元，未把模型当成交。

|期货退出|两腿IV各降2点|不变|各升2点|
|---|---:|---:|---:|
|13960|−343|158|682|
|14390|−826|−230|366|
|14820|−316|211|760|

即使涨约3%，竞买后波动消退仍亏。若按历史卖价合计720买到，到期毛损益另为5×（期货与14400绝对差−720），未计摩擦最大亏3600元。缺持续冲击不付这笔钱。

[甲醇MA703C3150](https://github.com/farfromexact/China-Commodities-Engine/blob/e746d1fc4d90cac563f8fad3e0d19ba3a738e6a7/data/chat/options_CZCE_MA/part-001.json)2月3日到期，日收105.5，历史买卖104.5/107.5，IV31.69%。按上法在3066、余34.25天重估82.85。1月5日余29天，往返摩擦及资金假设34元/手，3172与3109且IV降至28%，分别约赚245、亏69元。3066、IV不变亏126元，3016、IV升至37%仍亏141元。若按模型成本持有至到期，净额约10×max(期价−3150,0)−862.5元。要把总损控制在期货现价计划损536元内，最高仅能付50.2元/吨。未见对应报价。

## 9. 下一合法交易窗口风险地图

**截点后首个日盘是31日，下一次国内夜盘要等1月4日。** [上期所28日](https://www.shfe.com.cn/publicnotice/notice/202612/t20261228_834672.html)、[能源中心18日](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834540.html)、[郑商所29日安排转发](https://www.bocifco.com/newsinfo.aspx?cid=3&id=50588)、[大商所25日通知](https://chinaexchangecirculars.com/zh/notices/dce-7f977cedf3d4aa130b3c/)、[广期所18日安排](https://chinaexchangecirculars.com/zh/notices/gfex-2555be2fe3b4a42ec6d2/)均按北京时间。31日主要商品连续交易09:00—10:15、10:30—11:30、13:30—15:00，[甲醇交易办法](https://www.czce.com.cn/cn/uploadfile/2023/04/27/20230427112409129.pdf#page=7)下不把08:55撤单窗口当新开仓。1月1—3日休市，4日08:55集合竞价，09:00连续交易，有夜盘的品种当晚再开。

30日23:00之后的[美国库存公布](https://www.eia.gov/petroleum/supply/weekly/schedule.php)已落在上海原油交易时段，不能把全部跌幅再算给甲醇。凌晨03:00的[美联储纪要](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261230a.htm)晚于国内夜盘，利率压力和海运尾部风险可能同时出现。若假期阻运，钢和甲醇同涨会令钢镍空腿承压。节前不能依赖外盘对冲国内停板，玉米缺少同口径收购新报的可见时间，钢镍不能核实同步锁定。两者均不设开仓窗口。

## 10. 未来24小时／7天事件

- 31日09:30，[国家统计局日程](https://www.stats.gov.cn/sj/fbrc/ljxxfb/202512/t20251224_1962137.html)发布采购经理指数。11月[制造业新订单49.4、建筑业新订单45.5](https://www.stats.gov.cn/sj/zxfbhjd/202611/t20261130_1965955.html)，若双双回到50以上，优先重估铁矿弱需求，不能由此认定库存在降。
- 31日15:30、16:00，[商品棉竞卖](https://www.cottonchina.org.cn/news/news_showa.php?articleid=323624&newstime=2026-12-30)与[中棉竞买](https://www.cottonchina.org.cn/news/news_showa.php?articleid=323619&newstime=2026-12-30)在日收后。后者五月加800元起拍，[前日同类](https://www.cottonchina.org.cn/news/news_showa.php?articleid=323575&newstime=2026-12-29)相同，看成交量与质量调整后基差，首个可用窗口是1月4日。
- 1月1日印尼核验生效，4—5日按【N1】查多批放行、船期和镍铁含税报价，区分新旧货。本期不凭单次放行重启。4日15:05欧线指数反映12月28日—1月3日离港，若明显弱于一月隐含均价，下调近端判断，最早5日验证盘面。
- 5—6日复核东北收储库点与港口流量，公告无固定时分，下海量恢复则下调玉米卖压。6日23:30按[能源信息署常规日历](https://www.eia.gov/petroleum/supply/weekly/schedule.php)查库存，重点看剔除平衡项摆动后是否仍宽松，不延长研究窗口。

## 11. 最终行动四行

A. 继续空仓，接受错过【K1】三月玉米再跌约10元，区域收购放慢使首笔空头的收益不足以覆盖反弹风险。  
B. 【K1】本期无开仓或加仓条件，反弹至日收也不做，第7章仅比较不同起点。  
C. 31日14:30前观察C2703能否下探2108，随后用港口下海量与收购均价检验卖压。  
D. 回避【N1】分腿入场和【M1】抢反弹，前者不能确认同步成交，后者仍缺同周实卸支持。
