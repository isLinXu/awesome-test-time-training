# 🧠 TTT Sequence Modeling & Fast Weights · TTT 序列建模与快权重

> 一句话：**把隐藏状态变成神经网络，在推理时用梯度下降在线记忆。**
> 线性复杂度与长上下文表达力的矛盾，正在被「快权重 + 在线自监督更新」重新打开。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/spark-ttt-sequence-dark.svg">
  <img src="../assets/spark-ttt-sequence-light.svg" alt="TTT Sequence Modeling & Fast Weights 近 12 周论文发布趋势">
</picture>

[← 返回总览](../README.md) · [大模型测试时训练与推理 →](ttt-llm.md)

---

## 1. 方法谱系

| 谱系 | 核心机制 | 代表 | 主要权衡 |
| :-- | :-- | :-- | :-- |
| **TTT Layers** | 隐藏状态为线性/MLP 模型，每步按重建损失做梯度更新 | TTT-Linear, TTT-MLP | 小 batch 串行更新导致 GPU 利用率偏低 |
| **Neural Long-Term Memory** | 引入惊奇度（surprise）与动量/遗忘门控制记忆写入 | Titans, ATLAS | 需平衡短期注意力与长期神经记忆的容量分配 |
| **Large-Chunk / E2E TTT** | 以大块（2K–1M tokens）为单位更新快权重，或端到端微调 | LaCT, TTT-E2E, In-Place TTT | 块内与块间依赖需精细设计 |
| **Delta-Rule Fast Weights** | 将线性注意力改写为带擦除项的增量规则更新 | DeltaNet, Gated DeltaNet | 表达力受限于线性矩阵状态维度 |

## 2. 🏛 奠基与必读

> 由 `scripts/seed_classics.py` 按 arXiv ID 校验后自动填充；ID 失效会自动剔除，不留死链。

<!-- table:start classics -->
| 日期 | 论文 | 作者 | 为什么必读 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2024-07-05 | **Learning to (Learn at Test Time): RNNs with Expressive Hidden States** | Yu Sun, Xinhao Li et al. | TTT-Linear / TTT-MLP：把 RNN 隐藏状态变成神经网络，开启现代 TTT 序列建模浪潮 | [📄 2407.04620](https://arxiv.org/abs/2407.04620) |
| 2024-12-31 | **Titans: Learning to Memorize at Test Time** | Ali Behrouz, Peilin Zhong et al. | Titans：用基于惊奇度（surprise）的梯度更新构建神经长期记忆，扩展至 2M+ 上下文 | [📄 2501.00663](https://arxiv.org/abs/2501.00663) |
| 2025-05-29 | **ATLAS: Learning to Optimally Memorize the Context at Test Time** | Ali Behrouz, Zeman Li et al. | ATLAS：把上下文记忆建模为测试时最优压缩问题，突破在线记忆容量瓶颈 | [📄 2505.23735](https://arxiv.org/abs/2505.23735) |
| 2025-05-29 | **Test-Time Training Done Right** | Tianyuan Zhang, Sai Bi et al. | LaCT：大块（Large-Chunk）测试时更新，彻底打通 GPU 硬件利用率瓶颈 | [📄 2505.23884](https://arxiv.org/abs/2505.23884) |
| 2025-12-29 | **End-to-End Test-Time Training for Long Context** | Arnuv Tandon, Karan Dalal et al. | TTT-E2E：用端到端长上下文测试时训练实现常数延迟与全注意力同级缩放 | [📄 2512.23675](https://arxiv.org/abs/2512.23675) |
<!-- table:end classics -->

## 3. 📄 自动跟踪的最新论文

> 每日由 GitHub Actions 从 arXiv 抓取、打分、去重后写入；按提交日期倒序，表内最多保留 1000 条，更早的仍留在 `data/papers.json`。

<!-- table:start papers -->
| 日期 | 论文 | 作者 | 核心贡献 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-12-16 | **End-to-End Test-Time Training for Object Navigation** | Xinhao Li, Hanrong Ye et al. | Object navigation from the perspective of continual learning at test time… | [📄 2612.27496](https://arxiv.org/abs/2612.27496) `cs.RO` |
| 2026-12-13 | **Test-Time Training for Pretrained LLMs: An Empirical Study of Limited Fast-Weight Utilization** | Jiyeon Kim, Shuaichen Chang et al. | Test-time training (TTT) enables a model to learn from its input context during inference by up… | [📄 2612.20740](https://arxiv.org/abs/2612.20740) `cs.LG` |
| 2026-12-07 | **Strict Stability Limits Reliable Counting with Test-Time Gradient Updates** | Yunhe Li, Tao Jiang et al. | A test-time training (TTT) layer can produce prediction errors that alternate in sign and shrin… | [📄 2612.10530](https://arxiv.org/abs/2612.10530) `cs.LG` |
| 2026-11-18 | **Toaster: Nonlinear Memory from Cascaded Linear Memories and Target Propagation** | Zeman Li, Ali Behrouz et al. | Recurrent memories let language models process long sequences with a fixed-size state… | [📄 2611.23648](https://arxiv.org/abs/2611.23648) `cs.LG` |
| 2026-11-13 | **Mutable Inference: Architecting LLM Accelerators for Inference-Time Learning** | Yimin Gao, Liangtao Dai et al. | Long-context LLMs must retain growing histories, but full attention makes each new token increa… | [📄 2611.18523](https://arxiv.org/abs/2611.18523) `cs.AR` |
| 2026-10-28 | **ParaTTT: Parallelizing Test-Time Training Layers with Deep Memories** | Noel Loo, Neehal Tumma et al. | Test-time training (TTT) layers replace the linear fast-weight memory of modern recurrent archi… | [📄 2610.38255](https://arxiv.org/abs/2610.38255) `cs.LG` |
| 2026-10-27 | **Select-TTT: Query-Conditioned Selective Fast Weight Updates for In-Place Test-Time Training** | Yue Wu, Yang Zhang et al. | Test-time training (TTT) enables a deployed language model to internalize incoming context on-t… | [📄 2610.36794](https://arxiv.org/abs/2610.36794) `cs.LG` |
| 2026-10-12 | **Error Correction in Trained TTT Layers** | Yuhe Hu | Test-time-training (TTT) layers update fast-weight memory while processing an input sequence… | [📄 2610.16268](https://arxiv.org/abs/2610.16268) `cs.LG` |
| 2026-10-10 | **DeltaNet-PC: Test-Time Memory Without Backpropagation Through Time** | Todd Morrill, Richard Zemel | Test-time memorization of sequential information is a foundational capability for any intellige… | [📄 2610.15185](https://arxiv.org/abs/2610.15185) `cs.LG` |
| 2026-10-09 | **Double-Take: Improving Capacity, Binding, and Selectivity In Long-Context Within Bidirectional Memory** | Vakul Raghavan, Utkarsh Grover et al. | Processing a long sequence does not guarantee that distant information remains usable… | [📄 2610.13073](https://arxiv.org/abs/2610.13073) `cs.LG` |
| 2026-10-04 | **Self-Generated Feedback Destabilizes Test-Time Training: A Causal Decomposition of Long-Horizon Adaptation** | Cheng Luo, Bing Li et al. | Test-time training (TTT) lets a model store information in its weights during inference… | [📄 2610.05076](https://arxiv.org/abs/2610.05076) `cs.CL` |
| 2026-08-29 | **Titans-QFWP: A Regime-Aware Hybrid Quantum Fast Weight Programmer for Portfolio Optimization** | Ming-Kai Hung, Jun-Hao Chen et al. | Titans-QFWP, a hybrid reinforcement learning architecture integrating a Quantum Fast Weight Pro… | [📄 2608.29093](https://arxiv.org/abs/2608.29093) `cs.LG` |
| 2026-08-26 | **LongVU-TTT: Causal Test-Time Training for Visual Resampling in Long Video Understanding** | Mahmoud Ahmed, Sameh Abdulah et al. | Long-video MLLMs must model temporal change before a limited visual-token budget removes most f… | [📄 2608.25729](https://arxiv.org/abs/2608.25729) `cs.CV` |
| 2026-06-26 | **Parameter-Efficient Quantum-Inspired Fast Weight Programmers for Traffic-Matrix Forecasting** | Kuo-Chung Peng, Jiun-Cheng Jiang et al. | Traffic matrices (TMs) capture network-wide origin-destination demand and are central to traffi… | [📄 2606.27821](https://arxiv.org/abs/2606.27821) `quant-ph` |
| 2026-06-24 | **Lifelong In-Context Learning with Transformers Requires Parametric Forms of Attention** | Luke McDermott, Robert W. Heath et al. | Lifelong continual learning remains an obstacle on the path to human-like intelligence… | [📄 2606.25342](https://arxiv.org/abs/2606.25342) `cs.LG` |
| 2026-06-19 | **Test-Time Training with Next-Token Prediction** | Xuan Ouyang, Zefan Cai et al. | Next-token prediction is the self-supervised signal that trains language models… | [📄 2606.21803](https://arxiv.org/abs/2606.21803) `cs.CL` |
| 2026-05-07 | **Gated QKAN-FWP: Scalable Quantum-inspired Sequence Learning** | Kuo-Chung Peng, Samuel Yen-Chi Chen et al. | Fast Weight Programmers (FWPs) encode temporal dependencies through dynamically updated paramet… | [📄 2605.06734](https://arxiv.org/abs/2605.06734) `cs.LG` |
| 2026-04-01 | **In-Place TTT** | — | Scaling TTT by treating final MLP projections as drop-in fast weights | [📄 2604.06169](https://arxiv.org/abs/2604.06169) `catalog` |
| 2026-03-04 | **ZipMap: Linear-Time Stateful 3D Reconstruction via Test-Time Training** | Haian Jin, Rundi Wu et al. | Feed-forward transformer models have driven rapid progress in 3D vision… | [📄 2603.04385](https://arxiv.org/abs/2603.04385) `cs.CV` |
| 2026-02-24 | **Test-Time Training with KV Binding Is Secretly Linear Attention** | Junchen Liu, Sven Elflein et al. | Test-time training (TTT) with KV binding as sequence modeling layer is commonly interpreted as… | [📄 2602.21204](https://arxiv.org/abs/2602.21204) `cs.LG` |
| 2025-12-01 | **TTT-E2E** | — | End-to-end test-time training for long context with constant inference latency | [📄 2512.23675](https://arxiv.org/abs/2512.23675) `catalog` |
| 2025-11-10 | **TNT: Improving Chunkwise Training for Test-Time Memorization** | Zeman Li, Ali Behrouz et al. | Recurrent neural networks (RNNs) with deep test-time memorization modules… | [📄 2511.07343](https://arxiv.org/abs/2511.07343) `cs.LG` |
| 2025-10-09 | **gLSTM: Mitigating Over-Squashing by Increasing Storage Capacity** | Hugh Blayney, Álvaro Arroyo et al. | Graph Neural Networks (GNNs) leverage the graph structure to transmit information between nodes… | [📄 2510.08450](https://arxiv.org/abs/2510.08450) `cs.LG` |
| 2025-09-15 | **SAM-TTT: Segment Anything Model via Reverse Parameter Configuration and Test-Time Training for Camouflaged Object Detection** | Zhenni Yu, Li Zhao et al. | A new Segment Anything Model (SAM) that leverages reverse parameter configuration and test-time… | [📄 2509.11884](https://arxiv.org/abs/2509.11884) `cs.CV` |
| 2025-08-06 | **Benchmarking Quantum and Classical Sequential Models for Urban Telecommunication Forecasting** | Chi-Sheng Chen, Samuel Yen-Chi Chen et al. | We evaluate the performance of classical and quantum-inspired sequential models in forecasting… | [📄 2508.04488](https://arxiv.org/abs/2508.04488) `quant-ph` |
| 2025-05-01 | **ATLAS** | — | Learning to optimally memorize context at test time with high-capacity memory | [📄 2505.23735](https://arxiv.org/abs/2505.23735) `catalog` |
| 2025-05-01 | **LaCT (TTT Done Right)** | — | Large-Chunk Test-Time Training unlocking high GPU utilization across modalities | [📄 2505.23884](https://arxiv.org/abs/2505.23884) [💻](https://github.com/a1600012888/LaCT) `catalog` |
| 2025-04-17 | **It's All Connected: A Journey Through Test-Time Memorization, Attentional Bias, Retention, and Online Optimization** | Ali Behrouz, Meisam Razaviyayn et al. | Designing efficient and effective architectural backbones has been in the core of research effo… | [📄 2504.13173](https://arxiv.org/abs/2504.13173) `cs.LG` |
| 2025-01-01 | **Titans** | — | Learning to memorize at test time via surprise-driven neural long-term memory (Google) | [📄 2501.00663](https://arxiv.org/abs/2501.00663) [💻](https://github.com/lucidrains/titans-pytorch) `catalog` |
| 2024-12-02 | **Programming Variational Quantum Circuits with Quantum-Train Agent** | Chen-Yu Liu, Samuel Yen-Chi Chen et al. | The Quantum-Train Quantum Fast Weight Programmer (QT-QFWP) framework is proposed… | [📄 2412.01173](https://arxiv.org/abs/2412.01173) `quant-ph` |
| 2024-12-01 | **Gated DeltaNet** | — | Combining gating and delta-rule fast-weight updates for long-context sequence modeling | [📄 2412.06464](https://arxiv.org/abs/2412.06464) [💻](https://github.com/fla-org/flash-linear-attention) `catalog` |
| 2024-11-19 | **Preliminary Evaluation of the Test-Time Training Layers in Recommendation System (Student Abstract)** | Tianyu Zhan, Zheqi Lv et al. | This paper explores the application and effectiveness of Test-Time Training (TTT) layers in imp… | [📄 2411.15186](https://arxiv.org/abs/2411.15186) `cs.IR` |
| 2024-10-17 | **scFusionTTT: Single-cell transcriptomics and proteomics fusion with Test-Time Training layers** | Dian Meng, Bohao Xing et al. | Single-cell multi-omics (scMulti-omics) refers to the paired multimodal data… | [📄 2410.13257](https://arxiv.org/abs/2410.13257) `cs.LG` |
| 2024-09-17 | **TTT-Unet: Enhancing U-Net with Test-Time Training Layers for Biomedical Image Segmentation** | Rong Zhou, Zhengqing Yuan et al. | Biomedical image segmentation is crucial for accurately diagnosing and analyzing various diseas… | [📄 2409.11299](https://arxiv.org/abs/2409.11299) `eess.IV` |
| 2024-07-01 | **TTT-Linear / TTT-MLP** | — | RNNs with expressive hidden states updated by self-supervised gradient descent at test time | [📄 2407.04620](https://arxiv.org/abs/2407.04620) [💻](https://github.com/test-time-training/ttt-lm-pytorch) `catalog` |
| 2024-06-01 | **DeltaNet** | — | Parallelizing linear transformers with the delta rule for associative memory | [📄 2406.06484](https://arxiv.org/abs/2406.06484) [💻](https://github.com/fla-org/flash-linear-attention) `catalog` |
| 2023-10-24 | **Practical Computational Power of Linear Transformers and Their Recurrent and Self-Referential Extensions** | Kazuki Irie, Róbert Csordás et al. | Recent studies of the computational power of recurrent neural networks (RNNs) reveal a hierarch… | [📄 2310.16076](https://arxiv.org/abs/2310.16076) `cs.LG` |
| 2022-11-17 | **Learning to Control Rapidly Changing Synaptic Connections: An Alternative Type of Memory in Sequence Processing Artificial Neural Networks** | Kazuki Irie, Jürgen Schmidhuber | Short-term memory in standard, general-purpose, sequence-processing recurrent neural networks (… | [📄 2211.09440](https://arxiv.org/abs/2211.09440) `cs.NE` |
| 2022-10-07 | **Images as Weight Matrices: Sequential Image Generation Through Synaptic Learning Rules** | Kazuki Irie, Jürgen Schmidhuber | Work on fast weight programmers has demonstrated the effectiveness of key/value outer product-b… | [📄 2210.06184](https://arxiv.org/abs/2210.06184) `cs.CV` |
| 2022-07-04 | **Goal-Conditioned Generators of Deep Policies** | Francesco Faccio, Vincent Herrmann et al. | Goal-conditioned Reinforcement Learning (RL) aims at learning optimal policies… | [📄 2207.01570](https://arxiv.org/abs/2207.01570) `cs.LG` |
| 2022-06-03 | **Neural Differential Equations for Learning to Program Neural Nets Through Continuous Learning Rules** | Kazuki Irie, Francesco Faccio et al. | Neural ordinary differential equations (ODEs) have attracted much attention as continuous-time… | [📄 2206.01649](https://arxiv.org/abs/2206.01649) `cs.LG` |
| 2022-02-11 | **A Modern Self-Referential Weight Matrix That Learns to Modify Itself** | Kazuki Irie, Imanol Schlag et al. | The weight matrix (WM) of a neural network (NN) is its program… | [📄 2202.05780](https://arxiv.org/abs/2202.05780) `cs.LG` |
| 2021-06-11 | **Going Beyond Linear Transformers with Recurrent Fast Weight Programmers** | Kazuki Irie, Imanol Schlag et al. | Transformers with linearised attention (''linear Transformers'') have demonstrated the practica… | [📄 2106.06295](https://arxiv.org/abs/2106.06295) `cs.LG` |
<!-- table:end papers -->
