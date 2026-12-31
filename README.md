# Global Cross-Asset Radar

全球跨资产、商品、开放选题、A 股收盘研究与独立雷达的报告归档仓库。

最新四篇位于 [`latest/`](latest/) 目录，每篇均保存原始 Markdown 正文与配套 JSON：
[全球](latest/global.md) · [商品](latest/commodities.md) · [Free Report](latest/free.md) · [A 股](latest/china_equity.md) · [最新指针 `latest/run.json`](latest/run.json)

翻阅往期时，进入 [`reports/YYYY/MM/DD/<run_id>/`](reports/) 即可阅读同一批次归档的各篇报告；各领域最新文件所属的 `run_id` 记录在 `latest/run.json` 的 `report_runs` 字段中，可按 `run_id` 在 [`manifests/runs.json`](manifests/runs.json) 定位历史清单与校验哈希。[日常启动语](https://github.com/farfromexact/AI-prompt-repository/blob/main/START_HERE.md)

## 本地阅读器

在仓库根目录使用 Python 3.12 创建环境并启动 Streamlit。

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
```

打开 [本机阅读器](http://127.0.0.1:8501/)。下次启动只需执行最后一行。

- **翻阅**　用左右方向键或「上一期」「下一期」翻阅同一栏目。切换主报告栏目时优先保留批次，标注「最新」的栏目会打开该栏最新一期。相同正文只列一次，原始批次可以在标题下切换。
- **检索**　按 `/` 或 `⌘ K`（Windows 为 `Ctrl K`）输入关键词，回车搜索全部栏目。选择结果后可跳转到文内匹配位置。按 `Esc` 退出搜索。
- **阅读**　从目录直达章节，在原文链接旁下载 Markdown。Martin Luk 选股另有候选名单、CSV 和 K 线图。选定报告后可收藏带 `?report=` 的本机地址。
- **宽表**　表头和横向滑条会停在阅读区顶部。可拖动滑条、点左右箭头，或直接左右拖动表格。用鼠标选中文字时按住 `Alt`（Mac 为 `Option`）。点「放大」展开表格，点「关闭」或按 `Esc` 回到原来的行和列。

阅读器只读取本地归档。它会核对最新指针和历史文件，收录主报告、独立雷达和历史晨晚报。收件稿、最新版副本、测试样例与回测实验不计入篇数。同步仓库后刷新页面即可读取新报告。

## 独立雷达

[RELIC1 原版全球双榜](standalone/relic1/) · [RELIC1A 期货优先版](standalone/relic1a/) · [RELIC2](standalone/relic2/) · [MAD](standalone/mad/) · [DEGEN](standalone/degen/) · [Martin Luk 选股](standalone/martin_luk/)

点击各入口查看最新一期和历史列表。每份定稿单独归档。标准四篇的 `inbox/gpt/`、`receipts/gpt/`、`reports/`、`latest/` 和 `manifests/runs.json` 保持独立。历史 [RELIC 回测](experiments/relic/) 也单独保留。

运行[对应提示词](https://github.com/farfromexact/AI-prompt-repository#readme)后，主 Agent 在本仓 `main` 上新建 `standalone/<入口>/inbox/<id>.md`。入口用小写，ID 用北京时间截点加随机后缀，例如 `20261227-1500-a3k728vm`。正文首行保留各提示词指定的标题和北京时间截点，每个文件只有一份完整报告。MAD 和 DEGEN 的计划与实际成交分开记录。本仓公开，提交的是定稿全文。

[Archive Standalone Radar](https://github.com/farfromexact/Global-Cross-Asset-Radar/actions/workflows/archive-standalone.yml) 收到新稿后只在相应的 `standalone/<入口>/` 下写入。

| 文件 | 用途 |
|---|---|
| `history/YYYY/MM/<批次>.md` 和同名 JSON | 按研究截点归档，保留正文原件和内容校验值 |
| `latest.md` 和 `latest.json` | 按研究截点取最新一期，同一截点按提交时间和 ID 排序 |
| `README.md` 和 `index.json` | 本入口的历史列表和机器可读索引 |
| `receipts/<id>.json` | 对应提交的结果、正文和 JSON 链接 |

后台先推送并回读历史文件，再更新目录、最新版与回执。仅当本次回执为 `archived` 且 `source.path`、`source.commit` 与提交一致时确认成功。重复内容复用原件，修订使用新 ID。旧稿补交不挤掉较新截点的报告。归档只校验文件完整性，不确认研究结论或成交。若需要复查，手动运行该工作流，选 `check` 在临时仓库自检，或选 `publish` 复核独立收件队列。

### Martin Luk 选股

[最新一期](standalone/martin_luk/latest/) · [全部记录](standalone/martin_luk/) · [历史 K 线](standalone/martin_luk/charts/) · [启动语及提交格式](https://github.com/farfromexact/AI-prompt-repository#martin-luk-选股启动语)

此入口也只收一份 Markdown。由于包含图表和名单，最新版在 `standalone/martin_luk/latest/`，历史正文、JSON 和 CSV 在同入口的 `reports/YYYY/MM/`，对照图在 `charts/YYYY/MM/`。每份回执同时记录交易日、股票仓提交、候选数、四个文件的链接和校验值。

后台按提交中指定的 China-Equity-Engine 版本读取已发布的日线，校验分区后绘制截至所选交易日的 K 线，不调用实时行情。无候选时保留空表和当期空名单说明。取数或绘图失败时保留失败回执，上一期仍可查看。按研究截点排序，不以后台完成时间决定最新一期。

## 当前仓库与数据引擎分工

- **[AI-prompt-repository](https://github.com/farfromexact/AI-prompt-repository)**：维护 GPT 研究入口、各领域章节规则、v17 共用研究质量门禁（`Radar Research Quality Gate`）与收件归档协议。研究由人工从 `START_HERE.md` 启动，不启用定时自动生成。
- **[China-Commodities-Engine](https://github.com/farfromexact/China-Commodities-Engine)**：提供中国五所商品期货日盘、夜盘、市场状态、仓单/代理基差、商品期权样本，以及中金所股指期货/期权、国债期货和银行间回购数据。研究锁定截点前提交，读取 `data/chat/radar_manifest.json` 与 `data/chat/radar_screen.json` 并按需下钻具体分片。`Physical / External` 层已退役，现货、供需及海外背景由研究过程独立检索一手公开来源。
- **[China-Equity-Engine](https://github.com/farfromexact/China-Equity-Engine)**：提供 A 股指数、全市场广度、大小盘风格、板块及资金模块摘要与原始分区，同样通过固定提交下的 `data/chat/radar_manifest.json` 与 `data/chat/radar_screen.json` 读取。当前流程不访问已停用的 `China-Options-Engine` 或 `China-Stock-Engine`。
- **Global-Cross-Asset-Radar（本仓库）**：负责归档校验、JSON 封装、字节回读与历史索引，不执行行情采集、模型推理或自动下单。

## 目录结构

```text
.
├── inbox/gpt/                      # 人工研究提交的单文件收件目录（radar-<id>.md 或 china-equity-<id>.md）
├── receipts/gpt/                   # 对应收件的归档回执（archived / failed 状态与全文链接）
├── standalone/                     # 独立收件、历史、最新版、索引和回执
│   └── {relic1,relic1a,relic2,mad,degen,martin_luk}/
├── latest/
│   ├── run.json                    # 各领域最新报告指针与所属 run_id
│   ├── global.{md,json}
│   ├── commodities.{md,json}
│   ├── free.{md,json}
│   └── china_equity.{md,json}
├── reports/
│   ├── YYYY/MM/DD/<run_id>/{global,commodities,free,china_equity}.{md,json}
│   └── YYYY/MM/YYYY-MM-DD_{morning|evening|commodities_morning|commodities_evening}.{md,json}  # 冻结历史晨晚报
├── manifests/
│   ├── runs.json                   # 手动收件批次索引（radar_runs_v2，兼容保留历史 v1 条目）
│   └── reports.json                # 历史晨晚报结构化索引（冻结兼容）
├── scripts/
│   ├── gpt_publish.py              # GPT 收件解析、版式校验、Git 回读与归档发布器（与提示词仓同名脚本同字节）
│   ├── standalone_publish.py       # 独立报告归档，共用 Git 读写工具
│   ├── check_report_health.py      # 存量可读性与归档健康检查
│   ├── validate_reports.py         # 历史结构化报告校验器
│   └── validate_markdown_reports.py
└── .github/workflows/
    ├── archive-gpt-inbox.yml       # 监听 inbox/gpt/*.md 执行收件归档，或手动运行 self-test
    ├── archive-standalone.yml      # 只监听独立入口的收件
    └── validate-reports.yml        # 校验代码回归测试与存量报告可读性检查
```

## GPT 四篇合跑与单篇归档协议

GPT v29 的全球和商品篇各保留一张机会表，展开五个分项。总分的“现”对应参考价，“条”对应条件价。逐腿报价、可信度、条件价和撤销条件按方案号在表下核对。历史收件仍按原版本校验。格式见 [GPT 收件范本](https://github.com/farfromexact/AI-prompt-repository/blob/main/prompts/human_readable/archive.md)。本地预检用 `python scripts/gpt_publish.py --check WORK/radar-demo-v29.md --v29`。

1. **写入范围**：完整四篇按顺序以 `<!-- radar:global -->`、`<!-- radar:commodities -->`、`<!-- radar:free -->`、`<!-- radar:china_equity -->` 分隔，一次写入 `inbox/gpt/radar-<唯一标识>.md`；单篇 A 股写入 `inbox/gpt/china-equity-<唯一标识>.md`。人工启动只向 `inbox/gpt/` 写入收件文件，不在仓内另建 `qa/` 目录。
2. **独立成篇与结构校验**：`scripts/gpt_publish.py` 将收件拆分为独立报告文件，核验单篇独立标题与北京时间信息截点、全球 1—10 章与商品 1—11 章顺序、正文就近内联来源链接，以及统一机会榜（单表无重复、五项分值上限与总和、未评分原因）与最终行动的对应关系，拦截合稿序号与外泄的内部工作流标题。
3. **两阶段回读与回执**：发布器先写入 `reports/YYYY/MM/DD/<run_id>/` 并从 Git 对象库逐文件核对字节与 SHA-256，验证无误后再更新 `manifests/runs.json`、`latest/` 与 `receipts/gpt/<同名>.json`。已归档收件如需改稿须使用新文件名。
4. **质量认证边界**：归档回执与 JSON 中的 `research_quality: not_certified_by_archive_tool` 表明后台工具仅证明存档字节完整；研究质量评分与反方审查在研究工作区独立完成，不与文件校验混淆。

每次推送打开 `Archive GPT Inbox` 的运行摘要，可看到本次各收件的回执和归档清单。“其他收件待处理”列出其他文件的问题。手动选择 `publish` 并填入收件路径，可复核单份报告或批次。留空会核验整个收件队列。

## 数据与引用纪律

- 核心事实与数字在正文首次出现处直接附可点击 Markdown 链接；仓库行情链接到固定提交下的具体文件或分片，公开资料链接到央行、统计机构、交易所、公司公告或可靠报道原件。
- 交易所价格、成交和持仓总量属于观测事实；期货总持仓（OI）不直接解释为单边多空或机构净方向。
- 期权 IV、RR25、Greeks、PCR 和样本 Gamma 均受采样范围与模型假设约束，不外推为全市场或做市商净头寸；IC 无直接对应的中金所中证500期权，使用代理工具须注明跟踪误差。
- 商品近远月价差不等于现货基差；Wind 代理基差、延迟披露模块（如未核实单位的 ETF 份额或未就绪两融数据）按实际边界说明，不补猜数值。

## 校验与日常维护

收件发布器自检与本地检查：

```sh
python scripts/gpt_publish.py --self-test
python scripts/gpt_publish.py --check path/to/submission.md
```

历史晨晚报与仓库校验回归测试（`validate-reports.yml` 默认运行可读性检查与校验器单元测试，绿色仅代表归档可读及测试通过）：

```sh
python scripts/check_report_health.py --output-json current-health.json
python scripts/check_report_health.py --scope audit --output-json archive-advice.json
python -m unittest discover -s tests -p "test_*.py"
```

如需对早期历史结构化晨晚报执行原严格审计，可在 Actions 手动触发 `Validate Radar Reports` 并勾选 `strict_audit`，或本地运行 `python scripts/validate_reports.py --scope full` 与 `python scripts/validate_markdown_reports.py`。
