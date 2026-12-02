# Historical Reports

GPT 完整研究每轮一个目录，路径为 `reports/YYYY/MM/DD/<批次>/`。同一目录中可打开 `global.md`、`commodities.md`、`free.md` 和 `china_equity.md`，同名 JSON 保存各篇全文。历史上分两次提交的同一轮按收件标识归组，各自的清单保留原提交时间。仅生成部分报告的批次收录实际篇目。[最新四篇](../latest/) · [按批次查历史](../manifests/runs.json)

旧版晨晚报按北京时间报告日期归档。

```text
reports/YYYY/MM/YYYY-MM-DD_morning.md
reports/YYYY/MM/YYYY-MM-DD_morning.json
reports/YYYY/MM/YYYY-MM-DD_evening.md
reports/YYYY/MM/YYYY-MM-DD_evening.json
```

同一日期、同一版本重复运行时更新同一路径，由Git历史保留修订。每个JSON必须与同名Markdown配对，并在 `manifests/reports.json` 中保留唯一记录。
