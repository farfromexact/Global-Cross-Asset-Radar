# Free Report｜天气预报的备份，不是再买一套模型

北京时间信息截点：2026 年 12 月 17 日 19:44。仅使用公开一手资料，无数据仓输入。

欧洲这颗新气象卫星最容易被忽略的价值，不是让下一场风暴预测立即更准，而是让某些海冰产品不必等同一个上游恢复。今年 10 月，欧洲海洋与海冰卫星应用中心（OSI SAF）的三种产品在同一次处理链故障期间缺发，**17 小时 20 分钟**后才补齐。补齐档案，不等于客户当时有数据。法国国家空间研究中心（CNES）12 月 15 日公告，MetOp-SG-B1 计划于北京时间 12 月 18 日 08:36 发射；在本轮截点，它还不能算作可调用备份。[OSI SAF 10 月 2 日事件通报](https://osi-saf.eumetsat.int/community/list-of-service-messages/sea-ice-products-late)；[CNES 12 月 15 日发射公告](https://cnes.fr/sites/default/files/2026-12/CP040-2026_-_Pre_VA272.pdf#page=1)。

## 纸面上有备份，决策时未必有

OSI SAF 在 8 月 31 日通知，从 9 月 1 日起，日本 GOSAT-GW 卫星的 AMSR3 成为其海冰产品的主要卫星输入。AMSR2 的部分产品在过渡期继续，但两项旧海冰浓度产品（OSI-410-a、OSI-408-a）只经 FTP 发布，通知没有给出确定时延；另一份保留的气候资料产品 OSI-438 是 16 天时延版，不是两天版。日本气象厅 9 月 2 日也确认已把 AMSR3 用于海冰分析。能够判断的是依赖同一输入的路径变多了，不是全球只剩一个海冰观测源。[OSI SAF 8 月 31 日换源与时延公告](https://osi-saf.eumetsat.int/community/list-of-service-messages/operational-release-amsr3-based-sea-ice-products-1st-september)；[日本气象厅 9 月 2 日发布](https://www.jma.go.jp/jma/press/2609/02a/20260902_nwp.html)。

10 月 1 日 14:45 至 10 月 2 日 08:05 UTC，OSI-410-g、OSI-408-g 和 OSI-404-d 因处理链异常同时缺发，随后补发，跨午夜相隔 17 小时 20 分。10 月 19 日 05:00 至 23 日 03:00 UTC 的另一事件是源头机构维护，计划窗口 94 小时；OSI SAF 23 日更新时称仍未收到输入，未确认实际恢复时间。第一次未公开具体故障节点，两次通知不能证明所有依赖都独立。即使有两颗卫星，如果两路最终共用出现故障的处理器，也可能一同迟到。[OSI SAF 10 月 2 日处理异常](https://osi-saf.eumetsat.int/community/list-of-service-messages/sea-ice-products-late)；[10 月 20 日上游维护](https://osi-saf.eumetsat.int/community/list-of-service-messages/missing-amsr3-products)；[10 月 23 日状态更新](https://osi-saf.eumetsat.int/community/list-of-service-messages/missing-amsr3-products-update)。

## 多一台仪器的边际价值，取决于哪里的数据没来

B1 的被动微波成像仪 MWI 提供来自另一颗卫星、不同仪器的海冰浓度输入。OSI SAF 计划在二级海冰浓度产品 OSI-410-e 中分发 MWI 与 AMSR3 的反演结果。如果是 AMSR3 原始数据不来，且 B1 在所需地区有有效观测、地面链正常，MWI 才可能及时接替。如果是共同加工或分发节点停止，仅新增 MWI 观测无效；还要能从独立路径加工交付，并证明客户能及时使用。B1 上的散射计 SCA 与 MWI 可相互校验、补盲：SCA 给出海面风矢量，MWI 风产品给风速而非风向；二者共用航天器，不是彼此的航天器备份。[OSI SAF 12 月 2 日 B1 产品计划](https://osi-saf.eumetsat.int/community/stories/how-will-metop-sg-b1-improve-osi-saf-products-portfollio)；[ESA 10 月 23 日载荷清单](https://www.esa.int/articles/about-us/directorates/earth-observation-programmes/meteorological-missions/metop-second-generation/metop-sg-b1-weather-satellite-arrives-at-europe-s-spaceport)。

时钟本身会翻转价值。OSI SAF 为这颗星规划两套**海风**产品：全球全轨版本目标观测后 150 分钟内交付，区域直收版目标不超过 30 分钟，范围限于欧洲地面网可见的欧洲及北极区域。假设港口要在过境后 90 分钟内复核风况，区域版若按目标交付，可再留 60 分钟；全球版若用满目标，会晚 60 分钟。把期限延至 180 分钟，全球版按目标也赶得上，快速版的价值从有无变成额外决策时间。例子没有算等待过境的时间，不是实测，不把风场目标外推给海冰。做下一班作业的人要速度；做长期气候统计的人更需要不缺档、换源前后可比。[OSI SAF 全球与区域海风产品说明](https://osi-saf.eumetsat.int/community/stories/how-will-metop-sg-b1-improve-osi-saf-products-portfollio)。

OSI SAF 的 11 月 25 日开发说明预计 B1 的 SCA 与 MWI 海风产品在 2028 年可用；上述算例是未来服务设计，不是发射后一两周的改善，也不能给海冰产品定上线日。[OSI SAF 海风产品开发说明](https://osi-saf.eumetsat.int/community/stories/new-osi-saf-product-development-radiometer-wind-product)。

## 两套模型算两票吗？要看在防哪种错误

ECMWF 的业务说明显示，机器学习预报 AIFS ENS v2 与物理模型 IFS 的集合成员按成员共享初始条件，AIFS 将其重投影到自身网格。它们可以对未来演变给出不同答案，但一致不能视为对初始观测的两次独立确认。ECMWF 11 月 3 日公开的 AIFS-DOP 原型直接用最近 30 小时的观测，不需要业务 IFS 大气分析作初值；仍沿用同一套观测预处理基础设施。初步剥离实验中，去掉单台微波仪器影响较小，去掉整组微波温度探测通道则使误差明显增大。最强反证是已有其他传感器、浮标和模型背景能消化单点失效，不能把共享初值解读为每次都会一起看错。[ECMWF AIFS ENS v2 业务说明](https://confluence.ecmwf.int/spaces/FCST/pages/620418893/Implementation%2Bof%2BAIFS%2BENS%2Bv2)；[ECMWF 11 月 3 日 AI-DOP 原型和剥离实验](https://www.ecmwf.int/en/about/media-centre/aifs-blog/2026/observations-forecasts-bringing-ai-dop-real-time)。

发射、数据发布和进入决策也不是一回事。作为近邻对照，MetOp-SG-A1 于 2025 年 8 月 13 日发射；到 2026 年 3 月 11 日，ECMWF 才开始将其无线电掩星资料用于业务同化，按日期相隔 210 天；微波探测仪在 8 月进入业务。至 11 月 27 日技术披露，红外仪 IASI-NG 的通道已从 8,461 增至 16,921，ECMWF 仍先试用与旧仪器等效的一组通道。210 天是特定仪器、特定机构的历史间隔，不是 B1 的预测工期。[ESA 的 A1 与 B1 任务说明](https://www.esa.int/articles/about-us/directorates/earth-observation-programmes/meteorological-missions/metop-second-generation/metop-sg-b1-weather-satellite-arrives-at-europe-s-spaceport)；[ECMWF 11 月 27 日同化试验与使用时间](https://www.ecmwf.int/en/about/media-centre/science-blog/2026/early-exploitation-eumetsats-metop-d-satellite)。

## 怎样验证这笔数据保险

做两次离线断流演练：先从输入样本移除 AMSR3；再保留双路输入，模拟共同加工器不可用。在固定海域、固定决策时间，看替代产品是否到齐、距观测有多旧，以及独立冰图能否证实替代后的冰缘判断。ESA 的 Sentinel-1 雷达已能支持高分辨率冰情监测；若既有路径在特定航段已经够用，MWI 就可能只改善交叉核验，不改变航运决策。美国 NSIDC 的换源对照也有约束：2025 年 7 月 10 日两版产品的北半球海冰范围相差 12 万平方公里（AMSR2 版较低），格陵兰附近冰缘位置也不同。这是同日不同产品的观测差，不是海冰实际突变，也不是 MWI 的估计误差。[ESA Sentinel-1 海冰应用说明](https://www.esa.int/articles/about-us/directorates/earth-observation-programmes/copernicus/sentinel-1/oceans-and-ice)；[NSIDC 2025 年特别报告第 28 号，图 4–5](https://nsidc.org/sites/default/files/documents/technical-reference/nsidc-special-report-28.pdf#page=10)。

不能把产品、提供方或模型的个数，当成已买到的风险分散。真正值得入账的是主源断掉时，同一海域、同一时限内，仍能用足够可比的口径作出判断。在看到两类断流的独立交付结果以前，不据此调整航运或保险尾部损失假设。
