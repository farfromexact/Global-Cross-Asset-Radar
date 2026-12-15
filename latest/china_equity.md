# A 股收盘 Radar｜中盘相对占优，领涨行业之外的承接却在退

交易日 2026-12-15　·　信息截点 北京时间 2026-12-15 17:12　·　[China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine/tree/9a84e0e6df290cb6069a3ca504e81c11cf869ca0) `9a84e0e6df290cb6069a3ca504e81c11cf869ca0`。衍生品交叉核对另用 [China-Commodities-Engine](https://github.com/farfromexact/China-Commodities-Engine/tree/23b98381268258b21b94ceaabbd364ea3abda39b) `23b98381268258b21b94ceaabbd364ea3abda39b`。

## 1. 市场判断

**继续空仓。12月16日收盘先看中证1000里，今天三个领涨行业之外的股票，能否同时拿回上涨家数和上涨股成交额的多数。** 今天中证500涨0.53%，中证1000涨0.35%，沪深300跌0.17%，但全A只有38.49%的有效样本上涨。[指数收盘](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/index_daily/trade_date=2026-12-15/part-ac92909773405e7d0513.parquet)和[全市场广度](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/market_breadth/trade_date=2026-12-15/part-2793adad609d462d0ce0.parquet)指向不同的交易体验。

未来1—5个交易日，基准判断是行业轮动，中盘相对大盘仍有韧性，确信度中等。对中证500能否持续胜过中证1000、全市场能否上行，确信度低。15日[ETF申赎](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/etf_flow/trade_date=2026-12-15/part-a805191af1dfa44549f3.parquet)有效0/35，[逐股融资](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/margin_financing/trade_date=2026-12-15/part-cfb96305fd64e5b6691a.parquet)相对上个完整样本覆盖0/3897，独立市场两融行也未到。资金证据只到14日。

## 2. 市场内部发生了什么

[7条指数](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/index_daily/trade_date=2026-12-15/part-ac92909773405e7d0513.parquet)收盘和涨跌幅齐全，15:23取得，换手率全缺。[广度](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/market_breadth/trade_date=2026-12-15/part-2793adad609d462d0ce0.parquet)含17:02补录字段。下表上涨成交占比以有效收益样本成交额为分母，衡量上涨股票承接了多少交易。

|范围|收盘点位及日涨跌|上涨／有效|上涨成交占比|个股中位数|
|---|---:|---:|---:|---:|
|全A|—|2147/5578|50.30%|−0.37%|
|沪深300|3991.33，−0.17%|113/300|50.40%|−0.26%|
|中证500|6556.75，+0.53%|271/499|59.61%|+0.16%|
|中证1000|6195.61，+0.35%|539/1000|58.98%|+0.20%|
|科创50|1343.80，+0.80%|31/50|68.79%|+0.36%|
|总市值后1000|—|197/998|22.79%|−0.88%|

全A中另有3261跌、170平，4只停牌无成交。对比[14日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/market_breadth/trade_date=2026-12-14/part-6e8729d3571d222fc22a.parquet)，成交从14990亿附近降至13605亿元，上涨占比由67.10%降至38.49%，但5547个可比均线样本中仍有74.40%站在20日线上。一日参与度收缩，尚不足以确认趋势反转。[按代码核交集](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-15/part-ce9c3aaa3606d89d9d31.parquet)，总市值前300与沪深300重合260只，后1000与中证1000重合零只。把中证1000的强势推及最小市值组，会把方向看反。

**调样没有制造中盘优势，却改变了大盘的成交读数。** 对照[11日旧名单](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)和[14日新名单](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)，[15日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-15/part-ce9c3aaa3606d89d9d31.parquet)三项成分标记沿用14日。以下固定15日有成交、有收益的行，每格依次为上涨家数／有效家数、上涨成交占比。

|指数|调出／调入|旧名单|共同留样|新名单|
|---|---:|---:|---:|---:|
|300|30/30|108/300，46.75%|96/270，46.88%|113/300，50.40%|
|500|50/50|266/499，59.30%|244/449，58.65%|271/499，59.61%|
|1000|100/100|518/1000，58.55%|472/900，57.23%|539/1000，58.98%|

[申万一级31个行业](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/sector_rotation/trade_date=2026-12-15/part-f337a45a3eb3ce061587.parquet)仅9个收涨，二级林业缺值不影响一级统计。汽车、电子、机械设备分别涨1.21%、1.12%、0.81%，计算机跌1.56%。汽车近5日涨6.93%，电子为1.63%，强度并不整齐。

**全 A 的两条异常，指向了不同的问题。** 数据仓全量筛选，本轮核对原始行值。[六期行情及筛选](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/chat/radar_stock_candidates.json)分八片，共 5,582 家，最晚取数 17:02:41。剔除 4 家停牌后 5,578 家有效，均可按正总市值分五组，362 家缺行业。要求 12 月 9–15 日五日复利和相对 8–14 日前五日均额可算、当日成交至少 1 亿元，双可比样本从 5,216 缩至 2,440。日收益同时高于或低于申万一级和市值组中位数至少 5 个百分点，正向 130 家、负向 105 家。各取成交额最大者。

[北方华创 002371](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/chat/stock_rows/02.csv#L187)成交 79.56 亿元，为前五日均额 1.32 倍，涨 7.87%，超电子及最高市值组 7.33、7.78 个百分点。五日涨 3.63%，超额缩至 4.84、3.09 点。[拓维信息 002261](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/chat/stock_rows/02.csv#L84)成交 55.12 亿元，仅为均额 0.60 倍，跌 6.44%，落后计算机和同一市值组 5.10、6.53 点。五日跌 26.86%，落后 25.10、27.40 点。改用[申万二级](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-15/part-ce9c3aaa3606d89d9d31.parquet)，后者日差只有 4.948 点。一个对期限敏感，一个对行业分组敏感。同属最高市值组的科技股分化，单日信号不足以选股。

## 3. 最值得分辨的两种解释

**解释一，中盘内部的轮动。解释二，普遍的中小盘行情才刚开始。** 区别在于拿掉领涨行业后还有多少股票接力。

锁住[11日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)、[14日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)、[15日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-15/part-ce9c3aaa3606d89d9d31.parquet)三期共同成分，要求后两日都有交易和收益，以15日申万一级固定分类。剔除行业缺值和当天最强三行业，中证1000余677只，14日505只上涨、上涨成交占70.71%，15日只剩302只（44.61%）、上涨成交占44.57%。500的356只从267涨、72.16%降到179涨、48.14%，300的212只从147涨、66.84%降到61涨、34.04%。500相对占优，行业外的成交仍未过半。

这个剔除法有事后选择偏差。换成[前一日前三](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/sector_rotation/trade_date=2026-12-14/part-07ede54d1c194959661c.parquet)汽车、纺织服饰、建筑装饰，500为224/422、56.21%，1000为425/821、56.85%，300为90/251、47.17%。回到11日旧名单，剔15日前三，500为186/385、48.24%，300为73/240、34.76%。所以行业外是否过半取决于删哪组，500对300的相对强弱更稳定。

再让三组持有相同的行业权重。沿用共同留样，每个指数至少有3只的一级行业共22个，依次覆盖300、500、1000中的264、416、813只。行业内逐股等权，再对行业等权，15日上涨率为37.26%、53.59%、45.82%，平均收益−0.216%、+0.291%、+0.069%。500在18个行业跑赢300、16个跑赢1000。把14日纳入，逐股复合两日收益再平均，胜出行业数变成18和10。结果支持中盘相对大盘有韧性，尚不能据此稳定选出500或1000。

指数本身也有这个问题。[中证1000减沪深300](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/style_relative_performance/trade_date=2026-12-15/part-1d79144529c7823b10bc.parquet)近1、5、20日分别为+0.53、+0.89、+1.32个百分点。[500相对1000](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/index_daily/trade_date=2026-12-15/part-ac92909773405e7d0513.parquet)从[8日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/index_daily/trade_date=2026-12-08/part-0eda4559c0fb8e432a75.parquet)收盘算领先0.179个百分点，从[10日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/index_daily/trade_date=2026-12-10/part-e317fad50c468efc0208.parquet)收盘算落后0.193个百分点。

**资金为何会给出相反答案。** [14日融资](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/margin_financing/trade_date=2026-12-14/part-0e7ebe333d766b790bfd.parquet)在15日15:22取得。中证1000融资余额按变动名单少79.96亿元，逐股核回[11日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-11/part-d065e7e2c0bd9c1de7f9.parquet)与[14日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/stock_daily/trade_date=2026-12-14/part-e4c228a436b972275c7f.parquet)，同有余额的847只却增加8.35亿元。当日独有84只对应356.73亿元，前日独有93只对应445.04亿元，净差−88.31亿元。沪深300账面多225.66亿元，共同270只却少2.35亿元。全A有融资余额3897只，合计20656.83亿元，共同3896只增加39.43亿元，买入减偿还39.44亿元。EDB M0075992的市场两融余额为22313.01亿元，另计融券等口径。

[14日ETF样本](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/etf_flow/trade_date=2026-12-14/part-db31da3ca039c8f306c7.parquet)在15日15:22补齐，每组5只，份额变化乘当日已确认净值，35只均无事件标记，折算比例列为空。按权益仓份额单位估算，样本净申购45.83亿元，剔除科创50一组后是净赎回17.49亿元。最大占比的分母是组内各产品估计额绝对值之和。全样本最大单只588080占绝对额126.40亿的29.50%，剔除后余+8.53亿。该基金[11日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/etf_flow/trade_date=2026-12-11/part-dd74cf1c6f3b165f36f3.parquet)至14日增27.36亿份，乘1.3631元得37.29亿元。两日35只产品的净资产总额字段全部原值不动，不能用其核当日规模，亦不能把估算申赎视作等额股票买盘。

|跟踪指数|净额（亿元）|最大单只及净额（亿元）|最大占比|剔除后净额（亿元）|
|---|---:|---:|---:|---:|
|科创50|+63.32|588080 +37.29|58.90%|+26.02|
|创业板指|+20.16|159915 +16.84|83.52%|+3.32|
|沪深300|+1.39|510300 +1.43|42.31%|−0.04|
|上证50|−2.28|510050 −1.96|85.84%|−0.32|
|中证A500|−7.08|159352 −3.24|43.70%|−3.84|
|中证1000|−14.79|512100 −9.01|60.92%|−5.78|
|中证500|−14.88|510500 −13.36|88.73%|−1.53|

**期指近月减仓不够证明空头回补。** [15日期指](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/futures_daily/trade_date=2026-12-15/part-8c8109283a250d99be17.parquet)与[14日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/futures_daily/trade_date=2026-12-14/part-0355c742a64ccdc344aa.parquet)的16个代码完全相同，收盘、持仓约15:24取得，IC、IF、IH结算15:23:58取得，IM结算17:02:52补入。下表月份依次为2612、2701、2703、2706，[基差](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/futures_basis_spread/trade_date=2026-12-15/part-2e4cc2135f780538cde9.parquet)为期货收盘减现货收盘，单位点。

|产品|收盘价|基差|持仓日增减（手）|合计变化|
|---|---|---|---|---:|
|IF|3986／3954／3898.6／3815|−5.33／−37.33／−92.73／−176.33|−14109／+4264／+6724／+2602|−519|
|IH|2770.8／2750.2／2703／2654.8|−7.12／−27.72／−74.92／−123.12|−4274／+576／+2258／+1100|−340|
|IC|6558.2／6494／6379／6197.8|+1.45／−62.75／−177.75／−358.95|−13244／+5711／+8501／+2179|+3147|
|IM|6199.4／6144.4／6031.2／5851.2|+3.79／−51.21／−164.41／−344.41|−19275／+9159／+12282／+4825|+6991|

两仓[同会话16个合约](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_derivatives/part-001.json)收盘、结算、成交与持仓一致，四个近月基差率经小数转百分数也一致。IM远三月增26266手，足以覆盖近月减量。[15日会员榜](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/cffex_member_positions/trade_date=2026-12-15/part-bc863d643e8f99cd3e9a.parquet)17:03取得，15份合约各列多空前20，缺IH2701。IM2612多、空榜各减12926、14048手，IM2701各增6118、6686手。两边共同迁往远月是合理解释，榜单无法识别同一资金，也不能证明新增净多。

**波动率的期限差还要区分时钟。** [Wind逐腿](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/options_surface/trade_date=2026-12-15/part-b27ffb77d0539c84b7fd.parquet)及[期限表](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/analysis/option_expiries/trade_date=2026-12-15/part-f7d3c83a1947fc22eef8.parquet)中，2196条合约有1983条IV，相关指数期权无有效双边盘口，IV和Delta最晚17:03补入。12月18日到期的HO 2800、IO 4000、MO 6200按最近现货有效配对，认购认沽IV均值依次为10.465%、15.46%、28.76%。[14日同执行价](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/options_surface/trade_date=2026-12-14/part-a01d4a95f546aba10c15.parquet)依次为10.81%、14.50%、28.62%，两天最近档未变。MO近月最接近25Δ的购6300为0.3148、沽6100为−0.3064，两侧均超±0.05，不能计算合格RR25。1月15日MO购6600和沽5800为0.2242与−0.2613，购减沽29.32%−32.85%=−3.53个百分点。14日滚动用6500/5700为−3.30，固定6600/5800则为−2.34，换腿会低估偏斜变化。

同为6200，MO2612两腿收80、78.4，MO2701收202、251。按剩余3、31个自然日粗除以天数平方根，跨式从近到远为91.45、81.36点。若用3和22或23个交易日作敏感性，远档变96.58或94.46点，排序翻转。这个比率没有校正远期平值与贴现。Wind近月28.76%低于次月30.41%（30.58%和30.24%均值），按年化总方差差额推远段，3/31自然日得30.58%，保持报价改用3/22或3/23权重得30.66%或30.65%，方向未变。

另用[同一组收盘价](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_derivatives/part-003.json)检验[Black-76](https://github.com/farfromexact/China-Commodities-Engine/blob/23b98381268258b21b94ceaabbd364ea3abda39b/data/chat/index_derivatives/part-005.json)。固定远期6201.19、6146.24和假设年利率1.5%，逐腿反解再平均。按3/365和31/365得35.32%、31.47%，改成3/252及22/252或23/252得29.35%、31.04%或30.36%。只改模型时钟就能翻转排序。两套IV分别看，跨月价差也未核实能同步成交。

## 4. 下一次怎么验证

12月16日收盘固定今天划定的677只，不随明日行业排名变化。仍取有成交且收益有效的股票，披露新分母。上涨家数及上涨股成交额均超过一半，才将判断改为中证1000内部扩散，若全数有效至少要339只上涨。两个指标都不过半则维持行业集中判断。结果分裂或缺报足以改变多数时，继续观察。过半是本次多数检验，不能直接推断全市场转强。如果按上述22行业等权计算，500当日平均收益不再高于300，撤回中盘偏好。

**为什么即便判对相对强弱，仍不值得提前买。** 只作压力比较。[每手乘数](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/yjs/kj/jyxl_3495/202302/P020230301605501986986.pdf#page=5)IC、IM均200元/点，IF为300元/点。对比多一手IC2701或IM2701、空一手IF2701，按收盘名义净多分别11.26万、4.27万元，均有方向残余。近月18日到期，跨越五个交易日还需换月，故比较1月腿。

以15日收盘做静态压力，假设未来1—5日沪深300持平，两个多头指数分别领先0.20个百分点，每组两腿往返摩擦合计假设400元。基差不动，净额约+2223、+2078元。若各自基差退回[14日](https://github.com/farfromexact/China-Equity-Engine/blob/9a84e0e6df290cb6069a3ca504e81c11cf869ca0/data/futures_basis_spread/trade_date=2026-12-14/part-477e9274c59dc36b9afa.parquet)，IC、IM分别失去16.153、14.527点，IF空腿仅收回2.329点。IC组合净额降至−309元，IM组合−128元，需分别领先0.224、0.210个百分点才保本。若往返成本升至800元，回吐情景进一步降至−709、−528元。0.20个百分点只取接近换起点后的排序差作压力，成本也属假设，均无成交或胜率保证。

以[中金财富12月14日表](https://www.ciccfutures.com.cn/bzjjzdtb/93745.jhtml)列示的15%保证金率和10%涨跌停幅度作压力参考。按15日收盘名义、两腿相加且不抵扣，估算保证金分别37.28万、36.23万元。若分别发生多腿跌10%、空腿涨10%的反向跳空，含400元成本的压力损失约24.89万、24.19万元。若连续两次同样比例反向跳空，分别约49.63万、48.30万元，均可能超过初始占用，流动性消失还会面临追保。以上是按名义金额的压力假设，实际限价依结算价计算，保证金取决于经纪商和抵扣规则。

按[休市安排](https://news.bjd.com.cn/2025/12/17/11469627.shtml)与[合约时段](https://www.investor.org.cn/xxzx/tjzl/tjnrgmjytx/bk/kj/jyxl_3370/202302/P020230222374992894556.pdf#page=26)，北京时间16日09:30进入连续交易，届时还看不到当日收盘广度。待16日收盘资料齐备后，最早17日再用同步报价重估。以上均为研究观察，未设置入场指令。
