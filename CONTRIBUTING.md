# 贡献指南

这个仓库有两种内容：**人写的判断** 和 **机器抓的数据**。两者的贡献方式不同。

---

## 1. 推荐一篇论文 / 一个项目

最省事的方式：直接开 Issue，标题写 `[paper] 论文名` 或 `[repo] owner/name`。

请附上：

- arXiv 链接（`https://arxiv.org/abs/XXXX.XXXXX`）或仓库链接
- **一句话说明它属于哪条赛道**，以及为什么值得收
- 赛道 id：`ttt-sequence` / `ttt-llm` / `ttt-adaptation` / `ttt-vision-video` / `ttt-theory-systems`

维护者会把它加进对应的 `classics`（奠基/必读）或 `github_seed`（长期跟踪）。

如果这是架构或范式上的里程碑工作，请同时改 [`scripts/data.py`](scripts/data.py) 的 `TIMELINE_MODELS` 与 `TAXONOMY_TREE`，然后跑：

```bash
python scripts/validate.py
```

> 请不要直接往 `docs/*.md` 的论文表里手工加行——那些表由脚本维护，
> 手工加的行没有对应的 `data/papers.json` 记录，下次跑脚本可能被截断掉。

## 2. 改进自动分类（收益最大）

分类逻辑全在 [`config/taxonomy.yml`](config/taxonomy.yml)。

| 现象 | 改哪里 |
| :-- | :-- |
| 某类工作总收不进来 | 在对应赛道的 `arxiv_queries` 加查询式，或 `keywords.strong` 加词 |
| 收进来一堆离题的论文 | 加到 `negative`，或把过宽的词从 `strong` 降到 `medium` |
| 赛道之间抢论文 | 调 `keywords` 权重，让该赛道的关键词更「专有」 |
| 某个仓库明显不属于本赛道 | 加到 `github_blocklist` |

改完请本地验证：

```bash
python scripts/fetch_arxiv.py --dry-run --days 30 --sources arxiv
```

## 3. 提交前自检

```bash
python scripts/seed_classics.py
python scripts/fetch_arxiv.py --dry-run
python scripts/update_metadata.py --dry-run
python scripts/render_charts.py
python scripts/check_md.py
python scripts/validate.py
```
