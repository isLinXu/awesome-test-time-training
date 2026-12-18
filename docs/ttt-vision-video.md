# 🎬 TTT for Vision, Video & 3D · 视觉、视频与 3D 测试时训练

> 一句话：**把快权重与测试时梯度更新带入分钟级视频生成、3D 重建与多模态。**
> 当上下文从文本扩展到数十万视觉/视频 token，TTT 为长时序一致性与 3D 几何记忆提供了线性复杂度解法。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/spark-ttt-vision-video-dark.svg">
  <img src="../assets/spark-ttt-vision-video-light.svg" alt="TTT for Vision, Video & 3D 近 12 周论文发布趋势">
</picture>

[← 返回总览](../README.md) · [理论、元学习与系统 →](ttt-theory-systems.md)

---

## 1. 方法谱系

| 谱系 | 核心机制 | 代表 | 主要权衡 |
| :-- | :-- | :-- | :-- |
| **Long Video Generation** | 将 TTT 层嵌入视频扩散 Transformer 维持跨镜头一致性 | TTT-Video, LaCT-Video | 多镜头复杂动态场景的训练数据稀缺 |
| **3D Reconstruction & Geometry** | 把 3D 隐状态更新建模为在线测试时梯度下降 | TTT3R | 需控制对齐置信度以防止几何漂移 |
| **VLM & Embodied TTA** | 测试时提示词微调（TPT）或部署期自监督策略适应 | TPT, DiffTPT, TTT-RL | 实时控制与推理延迟约束更严格 |

## 2. 🏛 奠基与必读

> 由 `scripts/seed_classics.py` 按 arXiv ID 校验后自动填充；ID 失效会自动剔除，不留死链。

<!-- table:start classics -->
| 日期 | 论文 | 作者 | 为什么必读 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2025-04-07 | **One-Minute Video Generation with Test-Time Training** | Karan Dalal, Daniel Koceja et al. | TTT-Video：把 TTT 层嵌入视频扩散 Transformer，首次生成分钟级多镜头连贯视频 | [📄 2504.05298](https://arxiv.org/abs/2504.05298) |
| 2025-09-30 | **TTT3R: 3D Reconstruction as Test-Time Training** | Xingyu Chen, Yue Chen et al. | TTT3R：将 3D 重建模型的状态更新统一为测试时训练，显著缓解长序列遗忘 | [📄 2509.26645](https://arxiv.org/abs/2509.26645) |
<!-- table:end classics -->

## 3. 📄 自动跟踪的最新论文

> 每日由 GitHub Actions 从 arXiv 抓取、打分、去重后写入；按提交日期倒序，表内最多保留 1000 条，更早的仍留在 `data/papers.json`。

<!-- table:start papers -->
| 日期 | 论文 | 作者 | 核心贡献 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-12-07 | **TAP3R: Temporal Annealing of Pacing for Recurrent 3D Reconstruction** | Yichuan Deng, Mohan Cao et al. | Streaming 3D reconstruction requires recurrent models to integrate new observations while retai… | [📄 2612.12180](https://arxiv.org/abs/2612.12180) `cs.CV` |
| 2026-11-25 | **Linear-Time Online Visual Geometry Transformer with Hybrid Architecture** | Haoyu Kang, Pingzhi Li et al. | Transformer-based 3D reconstruction models such as VGGT and $π^3$ predict cameras… | [📄 2611.33650](https://arxiv.org/abs/2611.33650) `cs.CV` |
| 2026-11-19 | **Risk-Controlled Test-Time Adaptation for Vision-Language-Action Models** | Zixuan Liu, Hashem Haghbayan et al. | Retrieval-augmented vision-language-action (VLA) models enable efficient test-time adaptation b… | [📄 2611.26438](https://arxiv.org/abs/2611.26438) `cs.CV` |
| 2026-11-10 | **What Entropy-Based View Selection Cannot See: An Audit of Test-Time Adaptation for Vision-Language Models** | Sivasuthan Sukumar, Uthayasanker Thayasivam | Vision-language models such as CLIP can classify images into categories they were never explici… | [📄 2611.14686](https://arxiv.org/abs/2611.14686) `cs.CV` |
| 2026-11-06 | **Training-Free Active Test-Time Adaptation for Vision-Language Models** | Jihwan Bang, Sumyeong Ahn et al. | Test-time adaptation (TTA) for vision-language models (VLMs) is usually studied in a fully unsu… | [📄 2611.09084](https://arxiv.org/abs/2611.09084) `cs.CV` |
| 2026-10-10 | **Verify, Act, Distill: Turning Test-Time Compute into Test-Time Adaptation for Vision-Language-Action Models** | Kaneyoshi Hiratsuka, Satoshi Yamamori et al. | Test-time compute (TTC), which scores multiple candidate actions at inference time… | [📄 2610.14885](https://arxiv.org/abs/2610.14885) `cs.RO` |
| 2026-09-29 | **Credit-Guided Policy Improvement for Test-time Adaptive Vision-Language Navigation** | Yang Li, Sijia Zhang et al. | Test-time adaptation for vision-language navigation (TTA-VLN) enables pretrained policies to ad… | [📄 2609.37591](https://arxiv.org/abs/2609.37591) `cs.RO` |
| 2026-09-18 | **Info3R: Information-Adaptive Test-Time Training for 3D Reconstruction** | Sunghyun Baek, Hanna Bae et al. | Transformer-based models have recently achieved strong performance on 3D reconstruction from im… | [📄 2609.21938](https://arxiv.org/abs/2609.21938) `cs.CV` |
| 2026-05-16 | **Rethinking the State Update Gate for Long-Sequence Recurrent 3D Reconstruction** | Kejun Ren, Lei Jin et al. | Streaming 3D reconstruction under a strict constant-memory budget hinges on how the recurrent s… | [📄 2605.16981](https://arxiv.org/abs/2605.16981) `cs.CV` |
| 2026-05-10 | **Attention Itself Could Retrieve.RetrieveVGGT: Training-Free Long Context Streaming 3D Reconstruction via Query-Key Similarity Retrieval** | Zichen Zou, Xiaosong Jia et al. | Visual Geometry Grounded Transformer (VGGT) advances 3D reconstruction via scalable Transformer… | [📄 2605.09644](https://arxiv.org/abs/2605.09644) `cs.CV` |
| 2026-04-27 | **Majorization-Guided Test-Time Adaptation for Vision-Language Models under Modality-Specific Shift** | Lixian Chen, Mingxuan Huang et al. | Vision--language models can face asymmetric visual and textual shifts at deployment… | [📄 2604.24602](https://arxiv.org/abs/2604.24602) `cs.CV` |
| 2026-04-08 | **Mem3R: Streaming 3D Reconstruction with Hybrid Memory** | Changkun Liu, Jiezhi Yang et al. | Streaming 3D perception is well suited to robotics and augmented reality… | [📄 2604.07279](https://arxiv.org/abs/2604.07279) `cs.CV` |
| 2025-09-01 | **TTT3R** | — | 3D reconstruction framed as test-time training to solve long-sequence forgetting | [📄 2509.26645](https://arxiv.org/abs/2509.26645) `catalog` |
| 2025-07-11 | **BayesTTA: Continual-Temporal Test-Time Adaptation for Vision-Language Models via Gaussian Discriminant Analysis** | Shuang Cui, Jinglin Xu et al. | Vision-language models (VLMs) such as CLIP achieve strong zero-shot recognition but degrade sig… | [📄 2507.08607](https://arxiv.org/abs/2507.08607) `cs.CV` |
| 2025-04-01 | **TTT-Video** | — | One-minute multi-scene video generation with Test-Time Training layers in DiT | [📄 2504.05298](https://arxiv.org/abs/2504.05298) [💻](https://github.com/test-time-training/ttt-video-dit) `catalog` |
| 2024-11-26 | **Semantic Anchor Transport: Robust Test-Time Adaptation for Vision-Language Models** | Shambhavi Mishra, Julio Silva-Rodriguez et al. | Large pre-trained vision-language models (VLMs), such as CLIP… | [📄 2411.17002](https://arxiv.org/abs/2411.17002) `cs.CV` |
| 2024-05-23 | **A Lost Opportunity for Vision-Language Models: A Comparative Study of Online Test-Time Adaptation for Vision-Language Models** | Mario Döbler, Robert A. Marsden et al. | In deep learning, maintaining model robustness against distribution shifts is critical… | [📄 2405.14977](https://arxiv.org/abs/2405.14977) `cs.CV` |
| 2024-03-18 | **TTT-KD: Test-Time Training for 3D Semantic Segmentation through Knowledge Distillation from Foundation Models** | Lisa Weijler, Muhammad Jehanzeb Mirza et al. | Test-Time Training (TTT) proposes to adapt a pre-trained network to changing data distributions… | [📄 2403.11691](https://arxiv.org/abs/2403.11691) `cs.CV` |
| 2024-03-01 | **Spurious Feature Eraser: Stabilizing Test-Time Adaptation for Vision-Language Foundation Model** | Huan Ma, Yan Zhu et al. | Vision-language foundation models have exhibited remarkable success across a multitude of downs… | [📄 2403.00376](https://arxiv.org/abs/2403.00376) `cs.CV` |
| 2023-08-01 | **DiffTPT** | — | Diverse data augmentation via diffusion for test-time prompt tuning | [📄 2308.06038](https://arxiv.org/abs/2308.06038) `catalog` |
| 2022-09-01 | **TPT (Test-Time Prompt Tuning)** | — | Test-time prompt tuning for zero-shot generalization in vision-language models | [📄 2209.07511](https://arxiv.org/abs/2209.07511) `catalog` |
| 2020-07-01 | **TTT-RL (Control)** | — | Self-supervised policy adaptation during deployment for robotic control | [📄 2007.04309](https://arxiv.org/abs/2007.04309) `catalog` |
<!-- table:end papers -->
