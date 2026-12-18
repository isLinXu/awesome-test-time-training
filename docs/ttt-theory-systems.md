# 📐 Theory, Meta-Learning & Systems · 理论、元学习与系统

> 一句话：**解释为什么测试时梯度更新有效，以及如何把它在 GPU 上跑得飞快。**
> 从 2016 Fast Weights 与 2017 MAML，到上下文学习即梯度下降理论，再到 Triton / ThunderKittens 高效算子内核。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/spark-ttt-theory-systems-dark.svg">
  <img src="../assets/spark-ttt-theory-systems-light.svg" alt="Theory, Meta-Learning & Systems 近 12 周论文发布趋势">
</picture>

[← 返回总览](../README.md) · [TTT 序列建模与快权重 →](ttt-sequence.md)

---

## 1. 方法谱系

| 谱系 | 核心机制 | 代表 | 主要权衡 |
| :-- | :-- | :-- | :-- |
| **Fast Weights & Associative Memory** | 将短期工作记忆编码为快速演化的突触权重 | Fast Weights, FWP | 内存带宽与非线性更新并行度 |
| **Bilevel Meta-Learning & ICL Theory** | 外层学习适合内层测试时快速适配的初始化或隐式优化器 | MAML, ICL as GD | 二阶梯度计算开销与稳定性 |
| **Hardware-Efficient Kernels** | 用块并行、对偶形式与融合 Triton/CUDA 内核加速 TTT | TTT-LM Kernels, FLA | 不同隐藏模型结构需定制算子 |

## 2. 🏛 奠基与必读

> 由 `scripts/seed_classics.py` 按 arXiv ID 校验后自动填充；ID 失效会自动剔除，不留死链。

<!-- table:start classics -->
| 日期 | 论文 | 作者 | 为什么必读 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2016-10-20 | **Using Fast Weights to Attend to the Recent Past** | Jimmy Ba, Geoffrey Hinton et al. | Fast Weights（NeurIPS 2016）：Hinton/Ba 提出快权重记忆，现代 TTT 层的直接思想先驱 | [📄 1610.06258](https://arxiv.org/abs/1610.06258) |
| 2017-03-09 | **Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks** | Chelsea Finn, Pieter Abbeel et al. | MAML（ICML 2017）：双层元学习范式——学会一个适合在测试时做几步梯度更新的初始化 | [📄 1703.03400](https://arxiv.org/abs/1703.03400) |
| 2021-02-22 | **Linear Transformers Are Secretly Fast Weight Programmers** | Imanol Schlag, Kazuki Irie et al. | Schlag 等（ICML 2021）：证明线性注意力本质上就是快权重编程器 | [📄 2102.11174](https://arxiv.org/abs/2102.11174) |
| 2022-12-15 | **Transformers learn in-context by gradient descent** | Johannes von Oswald, Eyvind Niklasson et al. | von Oswald 等（ICML 2023）：揭示 Transformer 的上下文学习等价于隐式梯度下降 | [📄 2212.07677](https://arxiv.org/abs/2212.07677) |
<!-- table:end classics -->

## 3. 📄 自动跟踪的最新论文

> 每日由 GitHub Actions 从 arXiv 抓取、打分、去重后写入；按提交日期倒序，表内最多保留 1000 条，更早的仍留在 `data/papers.json`。

<!-- table:start papers -->
| 日期 | 论文 | 作者 | 核心贡献 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-12-16 | **Internalizing the Unspoken: Test-Time Self-Distillation for Implicit Response Control in Speech Language Models** | Yuxiang Wang, Kunyu Feng et al. | In a long spoken conversation, the right reply often depends on a state the user never restates… | [📄 2612.25816](https://arxiv.org/abs/2612.25816) `cs.CL` |
| 2026-12-02 | **Test-Time Self-Supervised Learning for Motion Diffusion from Occluded Videos** | Zihao Wu, Bohan Zeng et al. | Occlusions in monocular video leave 3D human motion underconstrained… | [📄 2612.03722](https://arxiv.org/abs/2612.03722) `cs.CV` |
| 2026-11-26 | **Fast Weights Recurrent Transformer** | Ivan Anokhin, Daria Yasafova et al. | The key--value (KV) cache of softmax attention can be viewed as a nonlinear fast-weight network… | [📄 2611.36210](https://arxiv.org/abs/2611.36210) `cs.LG` |
| 2026-08-31 | **Can Video World Models Track Unobserved World States?** | Joonghyuk Shin, Yicong Hong et al. | Video world models are increasingly used as simulators… | [📄 2608.30692](https://arxiv.org/abs/2608.30692) `cs.CV` |
| 2026-08-13 | **StreamTTT: Reconciling Real-Time Perception and Long-Term Memory in Streaming VLMs** | Joya Chen, Zeyun Zhong et al. | Humans effortlessly perceive the present while remembering the past… | [📄 2608.13416](https://arxiv.org/abs/2608.13416) `cs.CV` |
| 2026-06-22 | **Self-Modulating Quantum Fast-Weight Programmers for Efficient Adaptive Sequential Learning** | Samuel Yen-Chi Chen, Yifeng Peng et al. | Recent advances in quantum machine learning have motivated efficient models for sequential data… | [📄 2606.24933](https://arxiv.org/abs/2606.24933) `quant-ph` |
| 2026-05-25 | **Do Language Models Need Sleep? Offline Recurrence for Improved Online Inference** | Sangyun Lee, Sean McLeish et al. | Transformer-based large language models are increasingly used for long-horizon tasks… | [📄 2605.26099](https://arxiv.org/abs/2605.26099) `cs.CL` |
| 2026-05-06 | **FAAST: Forward-Only Associative Learning via Closed-Form Fast Weights for Test-Time Supervised Adaptation** | Guangsheng Bao, Hongbo Zhang et al. | Adapting pretrained models typically involves a trade-off between the high training costs of ba… | [📄 2605.04651](https://arxiv.org/abs/2605.04651) `cs.LG` |
| 2026-04-22 | **Where to Bind Matters: Hebbian Fast Weights in Vision Transformers for Few-Shot Character Recognition** | Gavin Money, Sindhuja Penchala et al. | Standard transformer architectures learn fixed slow-weight representations during training and… | [📄 2605.02920](https://arxiv.org/abs/2605.02920) `cs.NE` |
| 2026-03-23 | **MemDLM: Memory-Enhanced DLM Training** | Zehua Pei, Hui-Ling Zhen et al. | Diffusion Language Models (DLMs) offer attractive advantages over Auto-Regressive (AR) models… | [📄 2603.22241](https://arxiv.org/abs/2603.22241) `cs.CL` |
| 2026-02-01 | **Mixture-of-Top-k Attention: Efficient Attention via Scalable Fast Weights** | Qishuai Wen, Zhiyuan Huang et al. | The vanilla self-attention mechanism in Transformers can be viewed as a two-layer fast-weight M… | [📄 2602.01219](https://arxiv.org/abs/2602.01219) `cs.LG` |
| 2025-10-17 | **SNOO: Step-K Nesterov Outer Optimizer - The Surprising Effectiveness of Nesterov Momentum Applied to Pseudo-Gradients** | Dominik Kallusky, Vinay Rao et al. | The rapid development of large language models (LLMs) has driven the demand for more efficient… | [📄 2510.15830](https://arxiv.org/abs/2510.15830) `cs.LG` |
| 2025-08-11 | **Fast weight programming and linear transformers: from machine learning to neurobiology** | Kazuki Irie, Samuel J. Gershman | Recent advances in artificial neural networks for machine learning… | [📄 2508.08435](https://arxiv.org/abs/2508.08435) `cs.LG` |
| 2025-08-07 | **Modeling Rapid Contextual Learning in the Visual Cortex with Fast-Weight Deep Autoencoder Networks** | Yue Li, Weifan Wang et al. | Recent neurophysiological studies have revealed that the early visual cortex can rapidly learn… | [📄 2508.04988](https://arxiv.org/abs/2508.04988) `cs.CV` |
| 2025-01-27 | **Upside Down Reinforcement Learning with Policy Generators** | Jacopo Di Ventura, Dylan R. Ashley et al. | Upside Down Reinforcement Learning (UDRL) is a promising framework for solving reinforcement le… | [📄 2501.16288](https://arxiv.org/abs/2501.16288) `cs.LG` |
| 2024-02-27 | **Learning to Program Variational Quantum Circuits with Fast Weights** | Samuel Yen-Chi Chen | Quantum Machine Learning (QML) has surfaced as a pioneering framework addressing sequential con… | [📄 2402.17760](https://arxiv.org/abs/2402.17760) `quant-ph` |
| 2023-12-01 | **Flash Linear Attention** | — | Hardware-efficient Triton kernels for linear attention, DeltaNet, and TTT | [📄 2312.06635](https://arxiv.org/abs/2312.06635) [💻](https://github.com/fla-org/flash-linear-attention) `catalog` |
| 2022-12-01 | **ICL as Gradient Descent** | — | Transformers learn in-context by implicit gradient descent | [📄 2212.07677](https://arxiv.org/abs/2212.07677) `catalog` |
| 2022-10-09 | **Fine-Tuning Pre-trained Transformers into Decaying Fast Weights** | Huanru Henry Mao | Autoregressive Transformers are strong language models but incur O(T) complexity during per-tok… | [📄 2210.04243](https://arxiv.org/abs/2210.04243) `cs.LG` |
| 2022-06-28 | **Short-Term Plasticity Neurons Learning to Learn and Forget** | Hector Garcia Rodriguez, Qinghai Guo et al. | Short-term plasticity (STP) is a mechanism that stores decaying memories in synapses of the cer… | [📄 2206.14048](https://arxiv.org/abs/2206.14048) `cs.NE` |
| 2021-02-01 | **FWP (Linear Transformers)** | — | Proves linear transformers are secretly fast weight programmers | [📄 2102.11174](https://arxiv.org/abs/2102.11174) `catalog` |
| 2020-12-29 | **Meta Learning Backpropagation And Improving It** | Louis Kirsch, Jürgen Schmidhuber | Many concepts have been proposed for meta learning with neural networks (NNs), e.g… | [📄 2012.14905](https://arxiv.org/abs/2012.14905) `cs.LG` |
| 2019-07-19 | **Lookahead Optimizer: k steps forward, 1 step back** | Michael R. Zhang, James Lucas et al. | The vast majority of successful deep neural networks are trained using variants of stochastic g… | [📄 1907.08610](https://arxiv.org/abs/1907.08610) `cs.LG` |
| 2017-03-01 | **MAML** | — | Model-Agnostic Meta-Learning for fast gradient-based adaptation at test time | [📄 1703.03400](https://arxiv.org/abs/1703.03400) `catalog` |
| 2016-10-01 | **Fast Weights** | — | Using fast weights to attend to the recent past (Ba, Hinton et al.) | [📄 1610.06258](https://arxiv.org/abs/1610.06258) `catalog` |
<!-- table:end papers -->
