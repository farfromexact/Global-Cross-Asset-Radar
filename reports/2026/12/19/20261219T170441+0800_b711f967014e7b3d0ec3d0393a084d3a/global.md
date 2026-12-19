# 全球跨资产 Radar：美欧日同步加息与地缘油运脉冲下的空仓等待

**研究截点**：2026-12-19 16:36（北京时间，周六）｜**规则提交**：`farfromexact/AI-prompt-repository` [`630b5128`](https://github.com/farfromexact/AI-prompt-repository/commit/630b51287debe02d9ba6f0e3e6f4e0c1c87120f2)（`on_demand_2026-12-14_v25`）｜**锁定数据提交**：`China-Commodities-Engine` [`64d30240`](https://github.com/farfromexact/China-Commodities-Engine/commit/64d30240868fd4710a7bd513c1725624373a648b)（EOD `2026-12-18`，夜盘归属 `2026-12-21` 至 `2026-12-19 02:30`）｜`China-Equity-Engine` [`d58f861b`](https://github.com/farfromexact/China-Equity-Engine/commit/d58f861bab227e6ed94448fbb331cb0598d5e5f8)（收盘 `2026-12-18`）

## 1. 结论

**空仓读者当前首选行动：继续空仓，保留现金，等待 2026-12-21（周一）中国 LPR/A 股脱离交割日后的收盘检验与 2026-12-23（周三）21:30 美国 Q3 GDP 终值及 11 月 PCE 落地。** 本轮跨资产、商品与国内股债候选经独立核查与反推后，无一笔同时具备完整可执行盘口、干净的对冲比例与正向持有收益；下一次可观察的优先条件候选是**沪铝 `SHFE:AL2702` 多头**（条件为核实独跌 8.89% 的基本面真因且重新站稳 `19,235` 元/吨）与**欧线集运 `INE:EC2701` 逢高做空**（条件为 `SCFIS` 增速钝化或跌破 12-18 结算价 `3,777.5`）。基准判断为**中等偏低确信度的防御观望**：美欧日三大央行刚完成同步加息 25bp（[Fed 12-09](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)、[ECB 12-17](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEwImHFETiQTkRYLIX_eH2-uI97ACQurb1WPDiGJrA6-mXPb4m-6LX7CvhfeeH-BNrE20djtWkYJQKnarEaJFdjgEqFX2jtGfNy_nynWtILU57WJTy7UWniGzdCI1R9Lp964hoop7yfdYfBvFrY1AhnK4a1ik_f5WVSngwo3Hicrw0rwn11qlDCwnXdX7f0oV11H26zECh8MocI6CVVIpTS_jjaZ8BlxXii)、[BOJ 12-18](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGbvmEQ7aDvPyk_hja4o_1lMHQ1FaCaMk0p7hFcYC5wYlnK65DEcAeBugr7J5JSNNGu7WrJB3mhIyK7rn8CwLcVApkIimyPSYA8ZdjEX1wLOsfYuioqDBCAwM7Z1Z9MnyrGA_VtGvqxiRFxHib-mgnUSA==)），波斯湾油轮遇袭把布伦特推至 90 美元关口，而国内跨年流动性与数据延迟（12-18 `etf_flow`、`margin_financing` 未确认）叠加中金所期权 `valid_books=0`，现金本身在 `GC001 1.425%` / `GC007 1.360%` 抬升环境中拥有清晰的等待价值。若周一 A 股脱离交割日后全市场广度与 `AL`/`EC` 给出右侧信号，再按第 5 章卡片条件重新评估入场。

## 2. 全球仪表盘

美国利率曲线已锚定至高实际利率区间，中国利率则维持极端低位，形成近 350bp 的 10Y 倒挂。以下按可比口径分表列示，来源严格区分仓库 Wind 固定提交数据与外部一手/二手公开源。

### 2.1 美国利率与主要央行

| 指标 | 最新值 | 日/近期变化 | 数据日期与口径 | 一句经济解释 |
|---|---:|---:|---|---|
| 美债 2Y（`G0000887`） | 4.81% | +10bp（12-17） | 2026-12-17 [Treasury.gov](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/textview?field_tdr_date_value_month=202612) / [Eq Screen](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json) | 计入 Fed 2027 年继续加息路径 |
| 美债 5Y | 4.82% | — | 2026-12-17/18 [Treasury.gov](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/textview?field_tdr_date_value_month=202612) | 曲线腹地仍近乎平坦 |
| 美债 10Y（`G0000891` / `DGS10`） | 4.99%（12-18 约 4.98%） | +9bp（12-17） | 2026-12-17 [FRED DGS10](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhe6llhYr9KH27WPjv5KFlPMQZ6Iu4AGXVeMj7iCr4HN--lpDpjbJuwZCJe6h2UD9eryydyeCqgyJ69ekk5tGNEzSo_Kpo2uS3q6PytIEB_dEa7JBlDPitNOA47UM=) / 12-18 市场收盘 | 逼近 5% 整数心理关口 |
| 美债 30Y | 5.38%（12-18 约 5.37–5.38%） | — | 2026-12-17 [Treasury.gov](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/textview?field_tdr_date_value_month=202612) / 12-18 市场收盘 | 长端期限溢价与供给压力高位运行 |
| 10Y TIPS 实际利率（`DFII10`） | 2.86%（12-18 约 2.82%） | — | 2026-12-17 [FRED DFII10](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHK5XzYBSLd8XUsMxPr0iB0D_JsUUAv0FV__SShhgLXWOuIMxhxm0otqBORHC_x8Mo7pYi6UAWIYJi-yPGpXmwYCYCe90UQv9P_zWlB4plbFbbkGylPn9-XOiG0pbo0) / 12-18 市场报价 | 紧缩压力几乎全部由实际利率承担 |
| 2s10s / 2s30s / 10Y 盈亏平衡 | +18bp / +57bp / 2.13% | — | 由 2026-12-17 Treasury.gov 实算 | 市场压低中期通胀补偿，与油价飙升形成张力 |
| Fed / ECB / BOJ 政策利率 | 4.00–4.25% / DFR 2.75% / ~1.5% | 各 +25bp | 12-09 / 12-17 / 12-18 官方决议 | 全球三大发达市场央行罕见同步收紧 |

*宏观锚点*：BLS 11 月美国 CPI 整体环比 **-0.1%**、同比 **+3.7%**，核心环比 **+0.2%**、同比 **+2.9%**（[BLS CPI](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGDUBqMdudOCyLgCx8Xyuokkaycq79vTDq29pzzCrkHyhTgeXArFdiiPK0yjfCuZmF4LBDfnkQFCISgMK1ZE0tkA8FcjtSPWi-8QdyfaeCtefe-m5E8sc1CF5cdJUOhL0La)）；11 月非农就业 **-6,000 人**、失业率 **4.0%**（[BLS NFP](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFeMA9-COxJD0LqzDx1isnkeCtLCqveENMUVBMtqqmBiiEycWkBBHqTmhtT7kun4LgUtdPN70VCTQoe7f_XdLvqKHXDvdacg-ESU3vjL7mhDbgMskmjE0IaHunwELrc5344OtpkTA==)）。2026-12-18 美债官方长端表格待 T+1 更新，表中 12-18 的 10Y/30Y 为二手市场收盘参考。

### 2.2 汇率、全球权益、波动率与商品传导

| 指标 | 最新值 | 可比日变化 | 日期与来源 | 一句经济解释 |
|---|---:|---:|---|---|
| 美元指数 `USDX.FX` | 106.0641（12-18 约 106.45） | -0.49%（12-17） | 2026-12-17 [Eq Screen](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json) / 12-18 聚合 | 鹰派加息周期支撑美元强势区间 |
| 离岸人民币 `USDCNH.FX` | 6.7133（12-18 约 6.7129） | -0.08%（12-17） | 2026-12-17 [Eq Screen](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json) | 349.92bp 倒挂下汇率依旧异常坚挺 |
| 标普 500 `SPX.GI` / 纳指综指 | 7,301.33 / 24,888.18 | +1.46% / +1.92% | 2026-12-18 市场收盘（12-17 本地 SPX 7,196.60 +3.19%、NDX 27,406.29 +4.39%） | AI 监管担忧缓释触发两日逼空修复 |
| 日经 225 `N225.GI` / 韩国 `KS11.KS` | 60,482.35 / 5,150.48 | +1.20% / -0.06% | 2026-12-18 [Eq Screen](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json) | 亚太科技股未完全追随隔夜美股涨幅 |
| `VIX.GI` | 17.39（12-17 本地 20.38） | -14.67%（12-17 -14.26%） | 2026-12-18 市场收盘 / [Eq Screen](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json) | 股权隐波迅速回落，但高利率与油价未消散 |
| WTI / Brent 原油 | $81.25 / $90.01–90.02/桶 | 周涨 +5.25% / +6.2% | 2026-12-18 结算（12-17 本地 `CL.NYM` 81.17 +3.11%） | 波斯湾油轮遇袭叠加 EIA 去库 |
| 上海原油 `INE:SC2702` | 日结 581.7 / 夜盘 587.4 元/桶 | 1D 结 +3.39%、3D +6.97% | 2026-12-18 / 12-19 02:30 [Comm Context](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json) | 按 6.7060 汇率折 $87.59/桶，紧跟布伦特地缘溢价 |
| COMEX 黄金 / `SHFE:AU2702` | 约 $3,669–3,674/oz / 夜盘 792.32 元/克 | AU 1D 结 +0.88% / 5D -0.83% | 2026-12-18（12-17 本地 `GC.CMX` 3,714.2 +1.03%） | 高实际利率压制上行，央行与 ETF 承接下方 |
| LME 铜 3M / `SHFE:CU2702` | $11,920/t / 夜盘 91,210 元/吨 | CU 1D 结 +1.58%、3D +4.36% | 2026-12-18 [Comm Context](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/commodity_context.json) | 精矿短缺与风险偏好修复支撑铜价 |

*数据局限说明*：`EUR/USD` 与 `USD/JPY` 在二手聚合源间报价存偏差（`EUR/USD` 约 1.0668–1.0717，`USD/JPY` 约 161.79），`MOVE`（约 87.84）与美信用 OAS（HY 约 3.71%、IG 约 1.03%）缺少截止日官方直出值，故不据之作精确交易定价。

### 2.3 中国股指、国债期货与资金分层（2026-12-18 收盘，已核两仓）

| 指数/期货 | 收盘价 | 1D 变化 | 2701 / 2703 / 2706 基差（年化） | 期权 2701 ATM IV（Wind / v3） |
|---|---:|---:|---|---|
| 上证50 `000016.SH` / `IH` | 2,782.57 | +0.37% | -15.97(-7.48%) / -56.17(-8.10%) / -105.57(-7.61%) | `HO2701`: 11.58% / 12.06% |
| 沪深300 `000300.SH` / `IF` | 3,990.70 | -0.05% | -24.90(-8.13%) / -77.50(-7.79%) / -163.10(-8.20%) | `IO2701`: 15.53% / 16.03% |
| 中证500 `000905.SH` / `IC` | 6,477.87 | -0.89% | -49.47(-9.95%) / -157.27(-9.74%) / -330.27(-10.22%) | 无同标的 CFFEX 期权 |
| 中证1000 `000852.SH` / `IM` | 6,130.16 | -1.18% | -39.16(-8.33%) / -149.76(-9.80%) / -326.76(-10.69%) | `MO2701`: 29.10% / 29.46% |

*(基差=期货收盘−现货收盘，权益仓 [Eq Screen](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json)；v3 源自商品仓 [Index Radar](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/index_radar/part-001.json)，两套口径各自核验不拼接。)*

| 利率/国债期货 | 收盘价/利率 | 1D 变化 | 持仓变动/说明 | 来源 |
|---|---:|---:|---|---|
| `TS2703` / `TF2703`（2Y/5Y） | 102.846 / 107.165 | -0.060 / -0.150 pt | 主力 OI -2,827 / -7,722 | [Treasury Futures](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/treasury_futures/part-001.json) |
| `T2703` / `TL2703`（10Y/30Y） | 110.615 / 119.140 | -0.180 / -0.550 pt | 主力 OI -9,987 / -9,701（四合约合计减仓 30,237 手） | [Treasury Futures](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/treasury_futures/part-001.json) |
| 10Y 中债收益率 `S0059749` | 1.4908% | -1.1bp（12-17） | 创低位，较美债 10Y 倒挂 349.92bp | [Eq Screen](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_screen.json) |
| `DR001` / `DR007` / `R007` | 1.2829% / 1.2914% / 1.3467% | 0.0 / 0.0 / +0.54bp | 银行间平稳，`R007-DR007`=+5.53bp | [Funding](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/funding/part-001.json) |
| `GC001` / `SZ_R001` | 1.425% / 1.400% | +24.5 / +26.0bp（3D 均 +46bp） | 交易所隔夜跨周抬升，不代表系统性紧缩 | [Funding](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/funding/part-001.json) |

*印证与背离*：全球最鲜明的信号是**“美欧日同步收紧 + 原油破 $90”与“VIX 回落至 17.39 + 10Y 盈亏平衡仅 2.13%”并存**；中国国内则是**“国债期货全线放量减仓下跌”与“中小盘跌 -1.18%”共振**，不支持典型避险买长债逻辑，更符合年末降杠杆及输入性通胀外溢扰动。注：`DR001/007/014` 在 12-17 与 12-18 数值完全一致，提示可能是源端重复或极稳，解读保持克制。

## 3. 当前定价与关键分歧

1. **美债高实际利率（2.86%）vs 低通胀补偿（2.13%）与油价地缘脉冲（$90）**。市场当前定价为“美欧日央行同步加息能迅速压平中东能源冲击”，因此美股两日大涨、VIX 暴跌。另一套解释则是：11 月整体 CPI 仍高达 **3.7% YoY**，霍尔木兹油轮遇袭与欧线集运 20D 暴涨 **+29.21%** 若持续至 2027 年 Q1，将迫使 10Y 盈亏平衡通胀上修，进而通过折现率重新挤压 AI 高资本开支资产。**判别观测**：2026-12-23 21:30 BJT 公布的 11 月核心 PCE 及随后美债 10Y 能否站稳 5.05% 上方。
2. **中美 10Y 极端倒挂（349.92bp）vs 人民币坚挺在 6.7133**。静态利差强烈指向美元走强（理论 1Y CIP 远期约 `6.4949–6.5290`，负掉期贴水 `1,843–2,184 pips`），但实际即期并未贬值。另一套解释是庞大的贸易顺差与年末结汇刚需压制了资本外流，同时中国央行已在 11 月 3 日宣布上调外汇存款准备金率 2pp 至 6%（11-15 生效，[中国政府网](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGpo4_ewrVYesMaMl8Uat1xUCDown9DiXymnOUoTGpTep9J34NrzXSOfWiUJ9r3MSshT_bhZn9SmkIQI8_qcyQsFx6bxf3gv7xS9Xqx3KOGNdQdkUTBzbBkK-h7Iq0NrdLoUEsetejrUNdGDcFHy5u-THfmCvEzt7fCYwJzUFnMB4fDphDIBXE=)），意图防止单边过快升值而非引导贬值。**判别观测**：年末结汇退潮后 `USD/CNH` 能否放量突破 `6.78` 或反向跌破 `6.58`。
3. **中国资产内部“强外生供给脉冲”vs“弱内生需求定价”**。能源化工（`PG2702` 3D +12.34%、`MA703` 20D +13.89%、`SC2702` 3D +6.97%）与欧线（`EC2701` 20D +29.21%）反映强烈外部成本与航运中断预期；而国内黑色系（`JM2705` 日收 -3.37%、`RB2705` 20D -0.94%）与全 A 广度（1,631 涨 / 3,727 跌）指向内需修复偏弱。**判别观测**：周一起（12-21）A 股脱离交割日后的小大盘强弱与 `SCFIS` 实际结算增速能否承接高预期。

## 4. 统一机会榜

本榜仅列具备具体可交易工具与可核定价依据的条件候选（“继续空仓”为表外基准，不占榜次、不打分）。商品相关候选严格执行五层独立证据上限；缺实时报价者留空总分。

| 榜次与主题 | 具体工具/组合及方向 | 参考价及时点 | 持有期 | 五项评分（逻/赔/催/价/拥）与总分 | 当前吸引力与行动状态 |
|---|---|---|---|---|---|
| **榜1** 沪铝基差与内外倒挂修复 | `SHFE:AL2702` 做多（5吨/手） | 19,215 元/吨（夜盘 12-19 01:00；日结 19,160 / 日收 19,025） | 1–3 周 | 17/17/12/12/8=66（2层支持上限≤69） | 观察，条件等待（排雷独跌真因与站稳 19,235） |
| **榜2** 欧线宣涨溢价均值回归 | `INE:EC2701` 逢高做空（50元/点，现金交割） | 3,840.0 点（日收 12-18 15:00；日结 3,777.5） | 1–4 周（LTD 2027-01-25） | 16/16/14/10/8=64（2层支持上限≤69） | 观察，条件等待（SCFIS 钝化或跌破 3,777.5） |
| **榜3** A股大盘 vs 小盘风格均值回归 | 多 3 手 `IH2703.CFE` / 空 2 手 `IM2703.CFE` | 2,726.4 / 5,980.4（12-18 15:00 收盘） | 2–4 周 | 15/13/12/10/11=61 | 观察，条件等待（资金流补齐且 5D 风格转负） |
| **榜4** 中美利差与外汇存准率不对称 | `USD/CNH` 6M–1Y 看涨价差（如 6.70–6.90 Call Spread） | 即期参考 6.7133（12-17 Wind） | 6–12 个月 | **未评分**（缺实时掉期点与期权费报价） | 线索，待补报价（暂不下单） |

*排序与剔除说明*：榜 1（`AL2702`）领先是因为它是唯一同时存在明确内外/现货双贴水且没有致命乘数错配或确定性负 Carry 陷阱的候选；扣分点在于 20D 独跌 -8.89% 原因尚未完全排雷，且 `AL2701/02` 呈 +355 元/吨 Back 已暗示春节累库预期。若拿掉榜 1 与同一有色因子，最强不同驱动机会是榜 2（`EC2701` 航运宣涨透支回归），但它受制于无夜盘、无期权与 12-18 尾盘逼空（收盘高于结算 +62.5 点）。榜 3 与 A 股篇同选大盘防御观察视角，但海外鹰派高利率并未给 `IH/IM` 增添额外正 Carry 优势——反而因 `IM2703` 年化贴水 -9.80% 深于 `IH2703` -8.10%，组合面临确定性负基差损耗（`-1.55%/yr`）。**明确淘汰的初轮设想**：`TL2703` 空头（缺 CTD/DV01/IRR，错把 -30,237 手年末减仓当建空）、`EB2702/BZ2702` 1:1 价差（大商所官方乘数 `BZ=30吨` vs `EB=5吨` 形成 6:1 错配且 `BZ` 流动性极薄）、`HO/MO` 波动率 RV（中金所 18 个到期月全部 `valid_books=0`，且 `588000` 不可替代 `MO`）。

## 5. 最多三张完整研究／交易卡

以下三张均为 **`research_only` 条件研究卡**。默认空仓基准（继续持有现金）在所有关键数据缺口补齐前优于立即市价开仓。

### 卡片 1：条件做多 `SHFE:AL2702`（1 手 = 5 吨）
市场隐含 2027 年中东复产与印尼投产导致显著过剩，推动 `AL2702` 20D 重挫 **-8.89%**；我们的分歧在于当前国内低社会库存（约 42–43 万吨）与 LME Cash-3M 仍存 **$167/t Back**（3M $2,705/t 含 13% 增值税按 6.7060 汇率折约 **20,498 元/吨**），较 SMM 华东 A00 现货（19,940 元/吨）贴水达 **725–915 元/吨**。最强反证是氧化铝 `AO2701/02` 偏弱 Contango（-0.19%）、Fed 加息压制金属及春节季节性累库（`AL2701/02` +355 元/吨 Back）。相比裸多期货，若实盘确认条件触发可对比 `AL2702` 看涨期权价差（`sample=14/pos_vol=12`）封顶跳空风险。

| 要素 | 条件参数（研究口径，不含未验证实盘保证金） |
|---|---|
| 准确合约与配比 | 做多 `SHFE:AL2702` 1 手（5 吨/手，含税实物交割，[SHFE](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEd2MYGKWWzdmZu9H_24zRzOrE-q-xuKXQ3fyY7FaxySymnwVe7mkrii6366x4BNsOwu7aIqjVcDL_BIwGZ-dAGDhq0YaLHk2T91Tcy87dP-7w-66LCO__c0qGlExvrJ9cAzTomYBYaFxBRW-iZ16O5qljQqzwOla6Y)） |
| 参考价与名义金额 | 夜盘 `19,215` 元/吨（名义 `96,075` 元/手，2026-12-19 01:00） |
| 核心入场条件 | 核实独跌 8.89% 无突发政策利空后，日盘重新站稳 `19,240`（高于前收盘 19,235）且增仓配合 |
| 放弃条件 | 周度社库单周骤增 >3 万吨或 SMM A00 现货跌破 `19,500` |
| 止损 / 目标 / 退出 | 止损 `18,800`｜目标 `19,940`（平水当前现货）｜时间退出 15 个交易日 |
| 成本后 G / L（假设双边费+滑点 100 元/手） | 目标净利 **+3,400 元** / 计划净损 **-2,300 元**｜净盈亏比 **1.48**｜两状态保本胜率 **40.4%** |

*退出时点情景与压力*：好情景（19,940）净赚 **+3,400 元**；基准情景（19,590，修复一半基差）净赚 **+1,650 元**；坏情景（触发止损 18,800）净亏 **-2,300 元**；单跌停压力（-6%，-1,154 元/吨）单手亏 **-5,870 元**，双跌停（-12%）亏 **-11,640 元**。改判点：LME 3M 有效跌破 `$2,600/t` 即撤回多头逻辑。

### 卡片 2：条件做空 `INE:EC2701`（1 手 = 50 元/点，现金交割）
市场定价在 `3,840` 点（收盘，较结算 `3,777.5` 尾盘拉升 +62.5 点），相对 12-14 `SCFIS`（`2,497` 点，[SSE](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHtsRKH34fcklzXf4AbZheRKZ6p7KqlSoQBeI6AApYeMLvjOYni7MFu2zVbtWMVZgpy1cA27Ar__dmhBlQi9vU0mbtpJOVZK0rX-z0u5sUSv_S2tV3BUbmdpRckP4Mo7juBMwxU0JPpyreAjz97g==)）升水 **+53.8%**，相对 MSC/CMA CGM 2027-01-01 至 01-14 提涨函 **$7,000/FEU**（名义折 `$3,500/TEU`）仍高出 **+340 点（+9.7%）**；按 12-18 `SCFI` 欧线 `$3,049/TEU`（[SSE](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE1iQ81SbA2esCvjoszD17HWldDvPesnpVwETjnZVQwC91CTCtIbK5JG-zqh58iCwgpAyLjWI1jKlOg1f-orumkJy6oG4j2RNmrSl-Vt2LhiVNuET9ubN1DwijjQsR26w==)）向 `$3,500/TEU` 兑现 70%–80% 反推，理论对应 `3,365–3,410` 点。最强反证是春节前抢运+极端空班+中东外溢可能令 20 尺柜高价与附加费短暂撑破 3,800；且 `EC` **无夜盘、无期权**，裸空跳空风险极高。

| 要素 | 条件参数（研究口径） |
|---|---|
| 准确合约与规则 | 做空 `INE:EC2701` 1 手（50 元/点，现金交割=LTD 前三期 `SCFIS` 均值，LTD `2027-01-25`，[INE](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGB91LQGZIqqKYMt9yEu9HtogG538WFBpfCNKEoc572HoUSEx1QP3NH_su68djnH8gLY_ggwD9I-GUV7NfT7wpfXoDy6W22C0Gqv593FKSIWg-hLEJDS-17Ad7lwMln_eYHu5lbRjihVx-l2zJWpQ==)） |
| 参考价与名义金额 | 日盘收盘 `3,840.0` 点（名义 `192,000` 元/手；结算 `3,777.5` 点，2026-12-18 15:00） |
| 核心入场条件 | **不左侧摸顶**；等 12-21 / 12-28 `SCFIS` 环比增速钝化，且日盘收盘有效跌破 `3,770` |
| 放弃条件 | `SCFIS` 突破 `3,100` 点或船司再发 1 月下半月涨价函并爆舱 |
| 止损 / 目标 / 退出 | 止损 `4,100`｜目标 `3,250`（约 50%–70% 兑现下沿）｜时间退出 `2027-01-11` 首个计价周前 |
| 成本后 G / L（假设双边费+滑点 250 元/手） | 目标净利 **+25,750 元** / 计划净损 **-16,750 元**｜净盈亏比 **1.54**｜两状态保本胜率 **39.4%** |

*退出时点情景与压力*：好情景（3,250）净赚 **+25,750 元**；基准情景（3,500）净赚 **+13,250 元**；坏情景（止损 4,100）净亏 **-16,750 元**；单涨停压力（约 +12% / +452 点）单手亏 **-22,850 元**。改判点：1 月前两周即期 `SCFI` 欧线实际成交破 `$6,000/FEU`（名义等效 `$3,000+/TEU` 以上且继续陡升）即取消空头候选。

### 卡片 3：条件相对价值 多 3 手 `IH2703` / 空 2 手 `IM2703`
大盘（`000016` +0.37%、`HO2701` ATM IV 11.58%–12.06%）与小盘（`000852` -1.18%、`MO2701` ATM IV 29.10%–29.46%、`RR25 -3.01pp`）周五剧烈背离。但当前 `small_minus_large_20d` 仍达 **+7.61pp**，且两仓 `etf_flow`/`margin_financing` 延迟；更关键的是基差结构逆风：若现货 91 天不动，多 3 手 `IH2703`（2,453,760 元）赚 `+50,554` 元，空 2 手 `IM2703`（2,392,160 元）亏 `-59,904` 元，**季度净失血 `-9,349` 元（按均名义折合 `-1.55%/yr`，展期至 2706 则扩至 `-4.46%/yr` 级）**，并残留 `+61,600` 元净多头。

| 要素 | 条件参数（研究口径） |
|---|---|
| 组合腿与配比 | 多 `IH2703.CFE` 3 手（×300） / 空 `IM2703.CFE` 2 手（×200） |
| 参考价与名义 | `IH2703` 2,726.4 / `IM2703` 5,980.4（2026-12-18 收盘，总毛名义 4,845,920 元） |
| 核心入场条件 | 12-18 延迟资金流补齐确认大盘净申购、小盘融资降温，且 `small_minus_large_5d` 连续转负 |
| 放弃/止损/目标 | 止损：相对价差逆行 `-3%`（或 `000852/000016` 破 `2.28`）｜目标：相对价差走阔 `+4%`｜持有 20 个交易日 |
| 成本后 G / L（含 20d 负 Carry -2,055、假设双边 5bp 成本 2,423 元） | 目标净利 **+92,441 元** / 计划净损 **-77,167 元**｜净盈亏比 **1.20**｜两状态保本胜率 **45.5%** |

*退出时点情景与风险*：好情景（IH 跑赢 IM +4%）净赚 **+92,441 元**；基准情景（+1.5%）净赚 **+31,713 元**；坏情景（IM 跑赢 IH +4%）净亏 **-100,780 元**。赔率明显逊于前两张商品卡，且负 Carry 确定存在，因此排在榜 3 等待右侧确认。

## 6. 黄金专题

当前黄金同时交易两股反向力量：**鹰派实际利率压制（12-17 美债 10Y TIPS 2.86%、Fed 加息至 4.00%–4.25% 且点阵图指引 2027 年再加 2 次至 ~4.6%）** vs **官方与结构性配置承接（全球黄金 ETF 截至 11 月末持仓约 4,254 吨，Q1–Q3 全球央行净购金约 675 吨，+6% YoY）**。这一对冲让现货黄金在美元指数站上 106 附近仍维持在 **`$3,639–3,674/oz`**（本地 `SHFE:AU2702` 日结 `797.54` 元/克、夜盘 `792.32` 元/克，折算与 COMEX 基本吻合；`AU2701/02` 呈极平的 `-0.01%` 曲线）。

所谓“政策信用期权”只是经济比喻，并非合同限损——当实际利率维持近 2.9% 高位时，裸多期货仍面临显著的估值回撤风险（12 月上旬已自 $3,760+ 回落至 $3,612–3,650 区间）。**当前价吸引力评估**：中性偏低，暂不建议追多或左侧重仓抄底。若未来 3–6 个月配置黄金，**看涨价差（Call Spread）优于裸多微型/标准期货**（控成本并降低高利率阴跌损耗）；“长债期权+黄金”组合在当前通胀补偿仅 2.13% 的环境下仍受共同的“二次再通胀+加息超预期”因子威胁；反向做空则须直面央行刚性买盘与中东地缘避险跳空。**下一决定性观察**：12-23 美国 11 月核心 PCE 若明显降温、推动 10Y TIPS 有效跌回 2.60% 下方，黄金才有机会重新启动趋势性配置窗口。

## 7. AI专题

本周四（12-17）美股 `NDX` 大涨 **+4.39%**、Nvidia 单日暴涨近 12%，直接诱因是美商务部长参议院听证会未释出额外出口管制实锤，叠加大模型算力融资传闻引发超跌回补。但决定 2027 年 AI 股价定价的不是题材热度，而是**资本开支与自由现金流（FCF）的错位能否收敛**。

以近期披露的三大关键节点为例：**Oracle** FY2Q 营收 $221 亿（+38% YoY）、OCI 云基础设施 +146% 至 $100 亿，但重申 FY27 Capex 高达 **$900–950 亿**，前置投入直接压低近端 FCF 转负；**Broadcom** 给出 1 月季度营收指引 **$387 亿**（其中 AI 半导体定制芯片+网络 **$260 亿**），验证芯片与网络环节仍是最直接的现金收割机；**Micron** 12-17 财报超预期印证 HBM 与数据中心存储景气。行业整体年化 AI 资本开支逼近 ~$7,300 亿，而在 **10Y 美债 4.99% / 10Y TIPS 2.86%** 的高折现率环境下，市场正在剧烈区分“已兑现收入与正 FCF 的上游硬瓶颈（定制芯片/网络/HBM）”与“依靠外部融资支撑远期云合同、近端 FCF 承压的资本开支方”。

*对中国的镜像验证*：尽管隔夜 `NDX` 大涨 +4.39%，12-18 A 股**科创50仅微涨 +0.28%**，创业板指反跌 **-1.19%**，通信（-1.81%）、电子（-1.46%）、计算机（-1.21%）领跌，且 `588000.SH` 2027-01 ATM IV 仍高达 **41.15%** 并呈现罕见正偏度（`RR25=+1.27pp`）。这意味着外围逼空利好未能改变境内科技成长的拥挤获利了结，用期权或 ETF 表达 AI 分歧时须先核对成分权重与高 IV 耗时损耗，不能简单假设半导体 ETF 等同于现金流防御因子。

## 8. 中国股指与公司专题

2026-12-18（周五，中金所 2612 月/季合约交割日）A 股全市场成交 **1.3564 万亿元**，有效收益 5,578 只股票中 **1,631 涨（29.24%）/ 3,727 跌（66.82%）/ 220 平**，风格 `small_minus_large_1d` 为 **-1.13pp**（5D -0.12pp、20D 仍高达 **+7.61pp**）。交割后四类期指主力切换至 2703：`IH`/`IF` 存续新增对到期持仓比仅 **53.8% / 50.5%**，而 `IC`/`IM` 高达 **77.1% / 84.7%**，且 `IC`/`IM` 远月年化贴水仍深达 **-9.74% 至 -10.69%**。

期权维度（严禁拼接两套口径，也剔除 `dte=0` 到期畸变噪声）：Wind 口径 `HO2701` ATM IV **11.58%**、`IO2701` **15.53%**、`MO2701` **29.10%**（`RR25 -3.01pp`，`MO2702 -4.06pp`）；商品仓 v3 `index_history`（[part-054.json](https://github.com/farfromexact/China-Commodities-Engine/blob/64d30240868fd4710a7bd513c1725624373a648b/data/chat/index_history/part-054.json)）独立证实过去 20D `MO2701` ATM IV 已回落 **-8.27pp**（`HO2701 -2.60pp`、`IO2701 -3.26pp`），但周五 `MO2701` `RR25` 再度转陡 **-0.59pp**（至 -2.69pp），说明下方崩盘保护需求尚未消散。叠加国债期货四合约放量减仓下跌（`-30,237` 手）、交易所隔夜 `GC001` 三日飙升 +46bp 至 1.425%，更偏向年末减杠杆而非系统性避险。

*独立公司线索核查（数据仓全量筛选，本轮核对原始 CSV 行值，有效分母 5,217 双可比 / 2,433 门槛样本，来自 [radar_stock_candidates.json](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/radar_stock_candidates.json)）*：
- **正向线索 `688347.SH`（华虹宏力）—— 暂不入榜（观察）**：[stock_rows/08.csv#L20](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/08.csv#L20) 核实收盘 **190.30 元（+4.84%）**、成交 **54.89 亿元**（前 5 日均值的 1.19 倍）、市值 **3,782.22 亿元**（Q5），相对电子中位（-1.46%）超额 **+6.30pp**、相对 Q5 中位（-0.55%）超额 **+5.40pp**，但 5D 仍跌 **-5.34%**。核查披露：12-17～18 无新增异动公告；2026 年三季报（收购华力微并表）Q3 营收 **67.06 亿元（+13.95% YoY）**、归母净利 **8.35 亿元（+136.14% YoY）**，12-03 新增 5,900.58 万股配套募资股份登记（发行价 128.06 元/股，[新浪公告](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHyE62aJ3Cau1scQS_k0ELQO1HOnqRZe-Dj_ps2t9iHR-EJEbxZ0qBFwy9iydtjHoXmc-_ff79dQov25ffKP0tIGs3_asfo9U46ydMcG2J62k8SBba3GuUVx-bpn3Gk60HSytxO3N1-802gHsXRBzPP08Pe3FsW-1ZyVTo7V3yLmrj-0s9DDDUxufYL6gVIbp8H27IxgMN1NBX)）。属外围半导体反弹+连跌后修复，直接追高不如观察其能否收复 5D 跌幅。
- **负向线索 `002086.SZ`（东方海洋）—— 剔除（不作宏观看法）**：[stock_rows/01.csv#L616](https://github.com/farfromexact/China-Equity-Engine/blob/d58f861bab227e6ed94448fbb331cb0598d5e5f8/data/chat/stock_rows/01.csv#L616) 核实收盘 **6.20 元（-8.28%）**、成交 **41.43 亿元**、市值 **121.45 亿元**（Q4），相对农林牧渔超额 **-7.90pp**、相对 Q4 超额 **-7.32pp**，5D 仍涨 **+3.68%**。核查披露：12-16 公告董事会“14 选 7”仅选出 5 人、仍空缺 2 席（控制权博弈未定），且前三季度营收 2.47 亿元、归母净利 **-6,793.11 万元**（[新浪财经](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHE97Cix-FavC3bp0RQH5nFpdrqv4tCvN7nSJjGR1_VLDBel-GF40omAZrnD5hQyamOCBbScxYNCXO4Ih2-HvTfSGWQmy4HJxNFXemipLgcVtRxGU_qwqgE27V-i98ymLmaLjpm3avE3Z9qEctEl0FVYMeaXdK-lgCORf_0PFMfI9hquxgGi6qXfGarZqYG7EhMeZJqJvVexUM=)）。属纯个体事件与高换手退潮，不具行业代表性。

本轮重点公司入榜 **0 家**（淘汰原因如上，避免凑单）。

## 9. 未来24小时／7天风险与下一窗口地图

| 时间（BJT） | 事件 / 市场窗口 | 影响资产 | 关键关注点与应对 |
|---|---|---|---|
| **12-21（周一）09:00 / 09:30** | 中国商品日盘 / A 股、期指、国债开盘；**中国 12 月 LPR 报价** | `AL2702`、`EC2701`、`IH/IM`、`TL` | 下一国内合法开市窗口。若 LPR 按预期不动（1Y 3.00% / 5Y 3.50%），重点检验 A 股广度与 `AL2702`、`EC2701` 卡片触发 |
| **12-21（周一）** | 日本央行加息至 ~1.5% 正式生效 | `USD/JPY`、套息资产 | 观察套息平仓是否扰动亚太流动性与美债需求 |
| **12-21（周一）午后** | 新一期 `SCFIS` 欧线指数发布 | `INE:EC2701` | 若环比增速钝化且跌破 3,770 满足卡片 2 触发；若跃升破 3,100 则取消空头候选 |
| **12-23（周三）** | 欧洲央行 +25bp（DFR 2.75%）生效 | `EUR/USD`、欧债 | 关注欧债长端与美元指数联动 |
| **12-23（周三）21:30** | 美国 **Q3 GDP 终值 + 11 月 PCE/核心 PCE + 耐用品订单** | 美债 2/10/30Y、黄金、AI 科技、原油 | 节前最后高波动数据窗口；若核心 PCE 偏热推动美债 10Y 站稳 5.05% 上方，维持高现金并回避黄金/长债左侧抄底 |
| **12-24（周四）至 12-25（周五）** | 平安夜美股提前收市（BJT 12-25 02:00）/ 圣诞欧美港休市（A 股正常） | 全球原油、黄金、美股 | 流动性骤降易放大跳空，不建议在 12-23 后新开裸海外头寸 |

## 10. 最终行动四行

- A. 现在做什么：继续空仓并保留现金，等待 12-21 国内脱离交割日与 12-23 美国 PCE 落地，因为当前无一笔候选同时具备完整盘口、干净配比与正向持有收益。
- B. 等条件的候选：核实独跌 8.89% 无突发利空且重新站稳 `19,240` 后按卡片 1 观察 `SHFE:AL2702` 多头，或等 `SCFIS` 增速钝化且跌破 `3,770` 后按卡片 2 观察 `INE:EC2701` 空头（榜 3 `IH/IM` 需补齐资金流与 5D 风格转负）。
- C. 继续观察：12-21 中国 LPR、补齐后的 12-18 `etf_flow`/`margin_financing`、`SCFIS` 欧线及 12-23 21:30 BJT 美国核心 PCE 与 Q3 GDP 终值。
- D. 应回避的新仓：回避 `TL2703` 空头（缺 CTD/DV01 且逆宽松）、`EB2702/BZ2702` 1:1 价差（6:1 乘数错配）、以及基于 `valid_books=0` 离线报价的 `HO/MO` 波动率 RV（含误用 `588000` 替代 `MO`）。

