# Awesome Test-Time Training [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Awesome Test-Time Training — 测试时训练如何重塑推理与记忆">
</picture>

**自动跟踪「Test-Time Training (TTT) / 测试时训练」的开源情报站。**

聚焦五条主线——**TTT 序列建模与快权重**、**大模型测试时训练与强化学习**、**测试时自适应与分布偏移**、**视觉/视频/3D 测试时训练**、**理论、元学习与系统**。每天由 GitHub Actions 从 arXiv、HuggingFace Daily Papers 与 GitHub 自动抓取、打分、去重、归类，持续更新论文清单、项目增速榜、周报与可视化图表；架构谱系树与时间线由精选数据驱动。

[![Last Commit](https://img.shields.io/github/last-commit/isLinXu/awesome-test-time-training?color=blue)](https://github.com/isLinXu/awesome-test-time-training/commits)
[![Track](https://github.com/isLinXu/awesome-test-time-training/actions/workflows/track.yml/badge.svg)](https://github.com/isLinXu/awesome-test-time-training/actions/workflows/track.yml)
[![Build](https://github.com/isLinXu/awesome-test-time-training/actions/workflows/deploy.yml/badge.svg)](https://github.com/isLinXu/awesome-test-time-training/actions/workflows/deploy.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776ab.svg)](scripts)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Auto Update](https://img.shields.io/badge/update-daily-orange.svg)](.github/workflows/track.yml)

| 收录论文 | 近 7 天新论文 | 跟踪仓库 | 累计 star |
| --: | --: | --: | --: |
| <!--STATS:papers-->780<!--/STATS:papers--> 篇 | <!--STATS:papers_new-->+6<!--/STATS:papers_new--> | <!--STATS:repos-->0<!--/STATS:repos--> 个 | <!--STATS:stars-->0<!--/STATS:stars--> |

> 最后自动更新：<!--STATS:updated-->2026-12-18<!--/STATS:updated-->

🔗 **姊妹仓库：**
[Awesome Native Multimodal Models](https://github.com/isLinXu/awesome-native-multimodal-models) ·
[Awesome Visual Reasoning](https://github.com/isLinXu/awesome-visual-reasoning)

---

## 什么是 Test-Time Training (TTT)？

传统机器学习在训练完成后冻结参数，推理时只做前向计算；**Test-Time Training (TTT)** 则在推理阶段直接针对当前测试输入（上下文、问题或数据流）构造自监督 / 代理奖励目标，通过梯度下降在线更新模型参数（或隐藏状态中的快权重）。

| 维度 | 传统冻结推理 | Test-Time Scaling（采样/搜索） | Test-Time Training (TTT) |
| :--- | :--- | :--- | :--- |
| 测试时参数 | 完全冻结 | 完全冻结 | **在线梯度更新**（快权重 / LoRA / 全参） |
| 记忆载体 | 固定长度隐状态 / KV Cache | 生成的 CoT Token | **神经网络权重本身** |
| 典型目标 | 无 | 验证器 / Best-of-N / MCTS | 自监督重建、熵最小化、下一词预测、TTRL |
| 代表工作 | 标准 Transformer | o1 / R1 推理链 | TTT-Linear, Titans, LaCT, TTT-E2E, TTRL, TTT-Discover, TENT |

## 赛道地图

```
                 ┌─────────────────────────────────────────┐
                 │  📐 理论、元学习与系统 (Theory & Systems) │
                 │  Fast Weights / MAML / FWP / Triton 内核 │
                 └────────────────────┬────────────────────┘
                                      │ 思想与底层算子
          ┌───────────────────────────┼───────────────────────────┐
          │                           │                           │
 ┌────────▼────────┐         ┌────────▼────────┐         ┌────────▼────────┐
 │ 🔄 测试时自适应  │         │ 🧠 TTT 序列建模  │         │ 💡 大模型 TTT/RL │
 │ TTT / TENT / MAE│────────▶│ Titans/LaCT/E2E │────────▶│ ARC/TTRL/Discover│
 └────────┬────────┘         └────────┬────────┘         └────────┬────────┘
          │                           │                           │
          └───────────────────────────┼───────────────────────────┘
                                      ▼
                       ┌──────────────────────────────┐
                       │ 🎬 视觉、视频与 3D 测试时训练  │
                       │ TTT-Video / TTT3R / VLM TTA  │
                       └──────────────────────────────┘
```

| 赛道 | 一句话 | 文档 | 必读 | 文档内条目 |
| :-- | :-- | :-- | --: | --: |
| 🧠 **TTT Sequence Modeling & Fast Weights** | 把隐藏状态变成神经网络，推理时在线梯度记忆 | [ttt-sequence.md](docs/ttt-sequence.md) | 5 | <!--STATS:cat_ttt-sequence-->43<!--/STATS:cat_ttt-sequence--> 篇 |
| 💡 **TTT for LLMs, Reasoning & RL** | 在测试题上直接微调或强化学习，激发涌现推理 | [ttt-llm.md](docs/ttt-llm.md) | 4 | <!--STATS:cat_ttt-llm-->82<!--/STATS:cat_ttt-llm--> 篇 |
| 🔄 **Test-Time Adaptation & Distribution Shift** | 面对未知分布偏移，在无标注测试流上实时校准 | [ttt-adaptation.md](docs/ttt-adaptation.md) | 6 | <!--STATS:cat_ttt-adaptation-->608<!--/STATS:cat_ttt-adaptation--> 篇 |
| 🎬 **TTT for Vision, Video & 3D** | 把快权重带入分钟级视频生成、3D 重建与多模态 | [ttt-vision-video.md](docs/ttt-vision-video.md) | 2 | <!--STATS:cat_ttt-vision-video-->22<!--/STATS:cat_ttt-vision-video--> 篇 |
| 📐 **Theory, Meta-Learning & Systems** | 解释测试时梯度下降为何有效，以及 GPU 如何跑得快 | [ttt-theory-systems.md](docs/ttt-theory-systems.md) | 4 | <!--STATS:cat_ttt-theory-systems-->25<!--/STATS:cat_ttt-theory-systems--> 篇 |

## 怎么用

| 你想…… | 去哪 |
| :-- | :-- |
| 30 秒知道最近在发生什么 | [自动周报](docs/digest.md) |
| 交互式浏览谱系与时间线 | [观测台](https://islinxu.github.io/awesome-test-time-training/) · [论文库](https://islinxu.github.io/awesome-test-time-training/papers.html) · [周报](https://islinxu.github.io/awesome-test-time-training/digest.html) · [仓库](https://islinxu.github.io/awesome-test-time-training/repos.html) · [分类树](https://islinxu.github.io/awesome-test-time-training/taxonomy.html) · [时间线](https://islinxu.github.io/awesome-test-time-training/timeline.html) |
| 搞懂某条赛道 | 上面五个赛道文档，每篇都有按 arXiv ID 校验过的必读清单 |
| 找能直接跑的项目 | [项目雷达](docs/projects.md)，按 7 日 star 增速排 |
| 自己改跟踪方向 | 改 [`config/taxonomy.yml`](config/taxonomy.yml)，不用动代码 |

## 现在什么情况

两张图都由 `scripts/render_charts.py` 从 `data/*.json` 直接渲染，随每天的抓取自动重画。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/trend-dark.svg">
  <img src="assets/trend-light.svg" alt="近 12 周论文发布趋势，按赛道堆叠">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/distribution-dark.svg">
  <img src="assets/distribution-light.svg" alt="五条赛道的论文占比">
</picture>

## 快速开始

```bash
git clone https://github.com/isLinXu/awesome-test-time-training.git
cd awesome-test-time-training
pip install -r requirements.txt

# 0) 用精选清单灌入基线（可重复跑）
python scripts/seed_from_catalog.py

# 1) 校验并填充各赛道的「奠基与必读」
python scripts/seed_classics.py

# 2) 抓论文（日常增量默认回溯 45 天；历史回填可传 --since 2019-01-01）
python scripts/fetch_arxiv.py --days 45 --sources arxiv,hf

# 3) 跟踪仓库（建议带 token，未认证搜索限流 10 次/分钟）
GITHUB_TOKEN=ghp_xxx python scripts/track_github.py

# 4) 刷新统计、徽章与周报
python scripts/update_metadata.py

# 5) 重画图表
python scripts/render_charts.py

# 6) 自检
python scripts/check_md.py

# 7) 生成交互式 GitHub Pages 页面（可选）
python scripts/validate.py
python scripts/generate_taxonomy.py
python scripts/generate_timeline.py
python scripts/generate_index.py
python scripts/generate_papers.py
python scripts/generate_digest.py
python scripts/generate_repos.py
```

## 贡献

欢迎三类贡献：**补经典论文**（带 arXiv ID）、**加仓库到种子列表**、**修分类关键词**。
精选模型请改 `scripts/data.py` 并跑 `python scripts/validate.py`。
详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 引用

```bibtex
@misc{awesome-test-time-training,
  title  = {Awesome Test-Time Training},
  author = {Xu Lin},
  year   = {2026},
  url    = {https://github.com/isLinXu/awesome-test-time-training}
}
```
