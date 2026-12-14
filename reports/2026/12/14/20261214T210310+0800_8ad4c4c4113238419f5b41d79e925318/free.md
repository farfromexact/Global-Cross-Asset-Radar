# Free Report｜两艘 LNG 邮轮能替多少艘柴油船补碳缺口？

北京时间信息截点 2026-12-14 20:40。仅用截点前公开原件，未使用行情数据仓。原件于北京时间当日 20:43—20:48 查阅。

**同样两艘船、同样的燃料，拿到甲烷实测值的核验，就可能让船队从需要补缺口变成有余量帮别的船。** 但把今年的余量许给 2030 年的客户很危险。用 [MSC 邮轮 2026-05-20 公布的两艘船核验值](https://www.mscpressarea.com/en_INT/press-releases/msc-cruises-achieves-cruise-industry-first-with-independent-verification-and-flag/) 和[欧洲议会与欧盟理事会 2023-09-22 公布的 FuelEU 海运条例第 4 条](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32023R1805#page=19) 做等能耗对照，两艘双燃料船各用 90% 液化天然气、10% 船用柴油，2026 年的盈余相当于 **8.65 艘**同能耗纯柴油船的缺口。到 2030 年，仅够覆盖约 **1 艘**，连最后这一艘能不能补足，公开数字的精度都不足以确认。

这决定了船东可以向合规伙伴承诺多大的年度供给。最值得核的是分船、分机组的实测资格，随后才是合规范围内的柴油热值占比和靠港用电量。以下是把真实参数放进假设船队的计算，未取得 MSC 两船全年分项燃料账或其合规池分配记录。

## 一次核验怎样改变两笔账

MSC 披露，MSC World Europa 和 MSC Euribia 获得独立核验和船旗国认可，未燃烧逸出的甲烷占用气质量分别为 **1.67% 和 1.48%**，低于中速双燃料奥托循环机的默认值 **3.10%**。法国船级社核查了发动机资料、两套监测计划及计算方法。[设备商瓦锡兰 2026-09-16 披露的同一项目](https://www.wartsila.com/insights/case-study/msc-cruises-verified-methane-slip-data)说明，过程包括测排气、记录负荷、为发动机建档。改变报告因子本身没有让发动机多烧掉一克甲烷。

两笔账都承认甲烷的影响，算法却有区别。

- **FuelEU** 管的是船舶全年用能从生产到使用的温室气体强度。按[欧委会 2025-10-08 版指南表 4.6](https://transport.ec.europa.eu/document/download/d4426ccc-ef46-4292-8b6d-5bf7a620f5ba_en?filename=fueleu_guidance_document_for_shipping_companies.pdf&prefLang=es#page=39)，船上甲烷和氧化亚氮的百年增温系数分别为 25 和 298。法定参照值 91.16 在 2025—2029 年下调 2%，2030 年起下调 6%，目标分别为 89.3368、85.6904 克二氧化碳当量/兆焦。
- **航运碳市场 EU ETS** 计船上排放。[欧委会 2025-11-18 版航运指南及表 4](https://climate.ec.europa.eu/document/download/31875b4f-39b9-4cde-a4e2-fbb8f65ee703_en?filename=policy_transport_shipping_gd1_maritime_en.pdf#page=40)采用 28 和 265。2026 年排放首次把这两种气体纳入交配额范围，2027 年 9 月 30 日前按覆盖排放的 100% 履约。2026 年交的 70% 对应 2025 年排放。

用[条例附件 I、II 的热值和排放因子](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32023R1805#page=43)及[欧委会 2023-12-14 公布的海运监测条例修订附件第 6 页](https://eur-lex.europa.eu/eli/reg_del/2023/2776/oj/eng/pdf#page=6)复算。令 s 为十进制甲烷逸出率，m、n 分别为上述两项增温系数。每兆焦天然气的船上强度为 [(1−s)×(2.750+0.00011×n)+s×m]÷0.0491，柴油为 (3.206+0.00005×m+0.00018×n)÷0.0427。算 FuelEU 再分别加上游 18.5 和 14.4。逸出的气体先从燃烧量中扣掉，避免同时算进燃烧和逸出。

| 同一单位燃料热值 | FuelEU 全链条强度 | ETS 船上强度 |
|---|---:|---:|
| 船用柴油 MDO/MGO | 90.767 | 76.232 |
| 化石 LNG，按 3.10% | 89.203 | 72.525 |
| 化石 LNG，按 1.67% | 82.732 | 65.180 |
| 化石 LNG，按 1.48% | 81.873 | 64.204 |

单位均为克二氧化碳当量/兆焦，数值也等于吨二氧化碳当量/太焦（TJ）。表中比较投入热值，不代表同样航程或运输工作量。

默认值下，天然气只比本期 FuelEU 目标低 0.134 克/兆焦，柴油只要超过总燃料热值的 **8.56%** 就耗尽这点余量。即便如此，每用 1 TJ 气替换同热值的柴油，ETS 口径仍少计约 3.71 吨。若两船各有 900 TJ 天然气全额纳入 ETS，且当年核验继续接受两项实测值，相对按默认值申报，合计少计约 **14,100 吨**。配额由谁买、燃料由谁付、核验成本如何分摊都未知，无法从这个数推出船东利润。

## 到 2030 年，第三艘船能否入池

[条例第 20、21 条](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32023R1805#page=32)允许多船共同履约，池内余额合计须严格为正。分配后，原有盈余的船不能转为赤字，原有赤字不能加大。参池船不能同时预借下期额度，剩余盈余可经核验登记结转给同一艘船。这里单看每年新产生的余额，先剔除历年积累。[欧委会指南第 118 页](https://transport.ec.europa.eu/document/download/d4426ccc-ef46-4292-8b6d-5bf7a620f5ba_en?filename=fueleu_guidance_document_for_shipping_companies.pdf&prefLang=es#page=118)对零余额的表述较宽，本文按[法规第 21 条第 4 款](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ%3AL%3A2023%3A234%3AFULL#page=81)的正余额要求，不将刚好为零列作可承诺的容量。

假设三艘符合入池条件的船，每艘每年计入 1,000 TJ 燃料。甲、乙取两船核验值，各自柴油占比相同，包含点火、辅机和切油运行等全部柴油。丙只用柴油。先不计岸电、可再生燃料或其他调整。按[附件 IV A 的余额公式](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32023R1805#page=50)，每艘取目标减燃料热值加权强度，再乘纳入能量。下表按未舍入值计算，单位为吨二氧化碳当量。

| 年份及假设 | 甲、乙各自柴油占比 | 甲乙余额之和 | 丙的余额 | 三船合计 |
|---|---:|---:|---:|---:|
| 2026，两船都按默认值 | 10% | −45 | −1,431 | −1,476 |
| 2026，采用核验值 | 10% | +12,376 | −1,431 | +10,945 |
| 2030，采用核验值 | 9% | +5,252 | −5,077 | +175 |
| 2030，采用核验值 | 10% | +5,083 | −5,077 | +6 |
| 2030，采用核验值 | 11% | +4,914 | −5,077 | −163 |

**供给变少，买方缺口同时变大。** 目标从 2026 到 2030 年下降 3.6464 克/兆焦，三艘船每艘的年度余额都少 3,646.4 吨。固定 10% 柴油占比，甲乙盈余合计缩小约 59%，丙需要补的量增至原来的 3.55 倍。即使甲乙自己的船都稳稳达标，能帮别人的程度已经大变。

2030 年 10% 这一行的盈余只有 5.82 吨。按表中假设，柴油占比到约 10.034% 就用尽余量。即使两艘混合船完全不变，丙的用能只要从 1,000 TJ 多出约 1.15 TJ，也足以让三船合计转负。若两项披露值都是四舍五入到 0.01 个百分点，分别向上扰动 0.005 个百分点，1,800 TJ 用气对应的盈余就会少约 **40.7 吨**。这只是披露精度压力测试。拿不到更细的数据，不能据此签满第三艘船。

## 哪些条件会改变结论

**靠港用电能改写结算。** [欧委会 FuelEU 指南第 70—71 页](https://transport.ec.europa.eu/document/download/d4426ccc-ef46-4292-8b6d-5bf7a620f5ba_en?filename=fueleu_guidance_document_for_shipping_companies.pdf&prefLang=es#page=70)将岸电计入能量，排放按零计。固定 11% 情景下已经消耗的燃料，账上再计入略高于 **529.94 兆瓦时**合格岸电，就接近填平 163.48 吨缺口，530 兆瓦时也只多约 0.02 吨，每兆瓦时贡献 0.0036×85.6904 吨。这是给定燃料账后的补充量。实际接电也会挤掉船上发电的燃料，须用替换后燃料账重算。

[基尔港 2024-05-30](https://www.portofkiel.com/news-reader-en/shore-power-success.html)证实 MSC Euribia 已接电，[MSC 2025-10-17](https://www.mscpressarea.com/en_US/press-releases/back-to-back-shore-power-connections-in-valletta-malta-mark-important-milestone-f/)也披露 MSC World Europa 在瓦莱塔接电。前者所报逾 150 兆瓦时是三艘邮轮周末合计，不能算给一艘。已有接电事实使无岸电假设偏保守，但还不能证明年度电量越过门槛。上一年留存的合规盈余也可能补足缺口，故表中赤字不能直接推成新增低碳燃料订单。

**核验值不能整船队套用。** [国际清洁交通委员会等 2024-01-25 发布的 FUMES 研究](https://theicct.org/publication/fumes-characterizing-methane-emissions-from-lng-fueled-ships-using-drones-helicopters-and-on-board-measurements-jan24/)对 18 艘低压双燃料四冲程船的尾气羽流测量给出 6.4% 的平均逸出率，低负荷时尤其高。尾气抽测与特定船按负荷核算的全年值不能直接互换。这一反例足以阻止把两艘邮轮当成船队平均值。[欧委会 2025-10-08 版甲烷核验指南第 2 节](https://transport.ec.europa.eu/document/download/9573f03b-a821-46ee-8131-312832b4ca32_en?filename=guidelines_for_reporting_and_verification_actual_methane_cslip_ef.pdf#page=4)要求跟踪部件、设定和运行条件，增加逸出的变动会令原测量失效。

另一个需要重算的时点是两套制度的折算系数发生变化。[欧委会 2026-07-17 的监测合并提案附件](https://eur-lex.europa.eu/resource.html?format=PDF&uri=cellar%3Abef58239-81f4-11f1-bf5e-01aa75ed71a1.0001.02%2FDOC_2#page=2)引用海运监测的增温系数来源，[欧洲议会 2026-12-08 记录的是一读委员会报告提交](https://oeil.europarl.europa.eu/oeil/fr/procedure-file?reference=2026%2F0210%28COD%29)。若只把 FuelEU 船上折算改为 28 和 265，其余假设不动，2030 年 10% 那行会变成 **缺 1,433 吨**。这是一项敏感性计算，未将提案视作生效规则。

因此，评估一份跨过 2030 年的合规供给合同时，我会把**每年新生的余额和可动用的历年结余分开**。前者要看当年实测资格、燃料结构和岸电表，后者要看已经登记、仍留在船上的结余。只拿 LNG 船的艘数估算供给，会同时漏掉核验给今年带来的增量和目标收紧给未来带来的折损。
