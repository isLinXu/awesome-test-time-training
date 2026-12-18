"""
data.py — Shared model/method data for Awesome-Test-Time-Training visualizations.
All curated records, taxonomy tree, and metadata live here.
"""

# ─────────────────────────────────────────────────────────────────────────────
# TAXONOMY TREE  (hierarchical dict consumed by generate_taxonomy.py)
# ─────────────────────────────────────────────────────────────────────────────
TAXONOMY_TREE = {
    "name": "Test-Time Training (TTT)",
    "description": "Updating model parameters via gradient descent on test instances during inference",
    "children": [
        {
            "name": "TTT Sequence Modeling & Fast Weights",
            "color": "#4ECDC4",
            "description": "Expressive hidden states updated online at test time",
            "children": [
                {
                    "name": "TTT Layers & E2E",
                    "color": "#45B7D1",
                    "description": "Self-supervised hidden state updates for linear-time sequence modeling",
                    "children": [
                        {"name": "TTT-Linear / TTT-MLP", "year": 2024, "arxiv": "2407.04620", "github": "https://github.com/test-time-training/ttt-lm-pytorch"},
                        {"name": "LaCT (TTT Done Right)", "year": 2025, "arxiv": "2505.23884", "github": "https://github.com/a1600012888/LaCT"},
                        {"name": "TTT-E2E", "year": 2025, "arxiv": "2512.23675", "github": ""},
                        {"name": "In-Place TTT", "year": 2026, "arxiv": "2604.06169", "github": ""},
                    ],
                },
                {
                    "name": "Neural Long-Term Memory",
                    "color": "#96CEB4",
                    "description": "Test-time memorization modules with surprise or optimal compression",
                    "children": [
                        {"name": "Titans", "year": 2025, "arxiv": "2501.00663", "github": "https://github.com/lucidrains/titans-pytorch"},
                        {"name": "ATLAS", "year": 2025, "arxiv": "2505.23735", "github": ""},
                        {"name": "DeltaNet", "year": 2024, "arxiv": "2406.06484", "github": "https://github.com/fla-org/flash-linear-attention"},
                        {"name": "Gated DeltaNet", "year": 2024, "arxiv": "2412.06464", "github": "https://github.com/fla-org/flash-linear-attention"},
                    ],
                },
            ],
        },
        {
            "name": "TTT for LLMs, Reasoning & RL",
            "color": "#FF6B6B",
            "description": "Test-time weight updates for abstract reasoning, math, and discovery",
            "children": [
                {
                    "name": "Test-Time SFT & Self-Adapting",
                    "color": "#FF8E8E",
                    "description": "Gradient updates on instance-derived or self-edited data",
                    "children": [
                        {"name": "ARC-TTT", "year": 2024, "arxiv": "2411.07279", "github": "https://github.com/ekinakyurek/ttt"},
                        {"name": "TTT-NN", "year": 2023, "arxiv": "2305.17466", "github": ""},
                        {"name": "SEAL", "year": 2025, "arxiv": "2506.10943", "github": "https://github.com/Continual-Intelligence/SEAL"},
                        {"name": "Self-Guided TTT", "year": 2026, "arxiv": "2607.09415", "github": ""},
                    ],
                },
                {
                    "name": "Test-Time Reinforcement Learning",
                    "color": "#FFB3B3",
                    "description": "Online RL updates at test time using proxy or verifier rewards",
                    "children": [
                        {"name": "TTRL", "year": 2025, "arxiv": "2504.16084", "github": "https://github.com/PRIME-RL/TTRL"},
                        {"name": "TTT-Discover", "year": 2026, "arxiv": "2601.16175", "github": "https://github.com/test-time-training/discover"},
                    ],
                },
            ],
        },
        {
            "name": "Test-Time Adaptation & Shift",
            "color": "#A8E6CF",
            "description": "Self-supervised and entropy-based adaptation under distribution shift",
            "children": [
                {
                    "name": "Self-Supervised TTT",
                    "color": "#88D8B0",
                    "description": "Auxiliary self-supervised objectives at test time",
                    "children": [
                        {"name": "TTT (Sun et al.)", "year": 2019, "arxiv": "1909.13231", "github": "https://github.com/yueatsprograms/ttt_cifar_release"},
                        {"name": "TTT++", "year": 2021, "arxiv": "", "github": "https://github.com/vita-epfl/ttt-plus-plus"},
                        {"name": "TTT-MAE", "year": 2022, "arxiv": "2209.07522", "github": "https://github.com/yossigandelsman/test_time_training_mae"},
                    ],
                },
                {
                    "name": "Entropy & Continual TTA",
                    "color": "#B8F2E6",
                    "description": "Fully test-time adaptation without training-time auxiliary heads",
                    "children": [
                        {"name": "TENT", "year": 2020, "arxiv": "2006.10726", "github": "https://github.com/DequanWang/tent"},
                        {"name": "MEMO", "year": 2021, "arxiv": "2110.09506", "github": ""},
                        {"name": "CoTTA", "year": 2022, "arxiv": "2203.13591", "github": "https://github.com/qinenergy/cotta"},
                        {"name": "EATA", "year": 2022, "arxiv": "2204.02610", "github": ""},
                        {"name": "SAR", "year": 2023, "arxiv": "2302.12400", "github": ""},
                    ],
                },
            ],
        },
        {
            "name": "TTT for Vision, Video & 3D",
            "color": "#DDA0DD",
            "description": "Test-time training for long video generation, 3D reconstruction, and VLMs",
            "children": [
                {
                    "name": "Video & 3D TTT",
                    "color": "#E6B8E6",
                    "description": "Fast-weight memory for long-horizon video and 3D geometry",
                    "children": [
                        {"name": "TTT-Video", "year": 2025, "arxiv": "2504.05298", "github": "https://github.com/test-time-training/ttt-video-dit"},
                        {"name": "TTT3R", "year": 2025, "arxiv": "2509.26645", "github": ""},
                    ],
                },
                {
                    "name": "Multimodal & Embodied TTA",
                    "color": "#D4A5D4",
                    "description": "Test-time adaptation for VLMs and robotic control",
                    "children": [
                        {"name": "TPT (Test-Time Prompt Tuning)", "year": 2022, "arxiv": "2209.07511", "github": ""},
                        {"name": "DiffTPT", "year": 2023, "arxiv": "2308.06038", "github": ""},
                        {"name": "TTT-RL (Control)", "year": 2021, "arxiv": "2007.04309", "github": ""},
                    ],
                },
            ],
        },
        {
            "name": "Theory, Meta-Learning & Systems",
            "color": "#FAD7A0",
            "description": "Fast weights, bilevel meta-learning, ICL theory, and GPU kernels",
            "children": [
                {
                    "name": "Fast Weights & Meta-Learning",
                    "color": "#F9E79F",
                    "description": "Conceptual foundations of learning to adapt at test time",
                    "children": [
                        {"name": "Fast Weights", "year": 2016, "arxiv": "1610.06258", "github": ""},
                        {"name": "MAML", "year": 2017, "arxiv": "1703.03400", "github": ""},
                        {"name": "FWP (Linear Transformers)", "year": 2021, "arxiv": "2102.11174", "github": ""},
                        {"name": "ICL as Gradient Descent", "year": 2022, "arxiv": "2212.07677", "github": ""},
                    ],
                },
                {
                    "name": "Systems & Kernels",
                    "color": "#F5CBA7",
                    "description": "Hardware-efficient Triton/CUDA kernels for TTT and linear attention",
                    "children": [
                        {"name": "TTT-LM Kernels", "year": 2024, "arxiv": "", "github": "https://github.com/test-time-training/ttt-lm-kernels"},
                        {"name": "Flash Linear Attention", "year": 2024, "arxiv": "2312.06635", "github": "https://github.com/fla-org/flash-linear-attention"},
                    ],
                },
            ],
        },
    ],
}

# ─────────────────────────────────────────────────────────────────────────────
# TIMELINE MODELS  (flat list consumed by generate_timeline.py & seed_from_catalog.py)
# ─────────────────────────────────────────────────────────────────────────────
TIMELINE_MODELS = [
    # Theory & Foundations
    {"name": "Fast Weights", "year": 2016, "month": 10, "category": "Theory", "arxiv": "1610.06258", "github": "", "landmark": True, "desc": "Using fast weights to attend to the recent past (Ba, Hinton et al.)"},
    {"name": "MAML", "year": 2017, "month": 3, "category": "Theory", "arxiv": "1703.03400", "github": "", "landmark": True, "desc": "Model-Agnostic Meta-Learning for fast gradient-based adaptation at test time"},
    {"name": "FWP (Linear Transformers)", "year": 2021, "month": 2, "category": "Theory", "arxiv": "2102.11174", "github": "", "landmark": True, "desc": "Proves linear transformers are secretly fast weight programmers"},
    {"name": "ICL as Gradient Descent", "year": 2022, "month": 12, "category": "Theory", "arxiv": "2212.07677", "github": "", "landmark": True, "desc": "Transformers learn in-context by implicit gradient descent"},
    {"name": "Flash Linear Attention", "year": 2023, "month": 12, "category": "Theory", "arxiv": "2312.06635", "github": "https://github.com/fla-org/flash-linear-attention", "landmark": False, "desc": "Hardware-efficient Triton kernels for linear attention, DeltaNet, and TTT"},

    # Test-Time Adaptation & Distribution Shift
    {"name": "TTT (Sun et al.)", "year": 2019, "month": 9, "category": "Adaptation", "arxiv": "1909.13231", "github": "https://github.com/yueatsprograms/ttt_cifar_release", "landmark": True, "desc": "Foundational Test-Time Training with self-supervision under distribution shifts"},
    {"name": "TENT", "year": 2020, "month": 6, "category": "Adaptation", "arxiv": "2006.10726", "github": "https://github.com/DequanWang/tent", "landmark": True, "desc": "Fully test-time adaptation by entropy minimization without auxiliary heads"},
    {"name": "TTT++", "year": 2021, "month": 12, "category": "Adaptation", "arxiv": "", "github": "https://github.com/vita-epfl/ttt-plus-plus", "landmark": False, "desc": "Analyzes when self-supervised TTT fails or thrives; adds contrastive alignment (NeurIPS 2021)"},
    {"name": "MEMO", "year": 2021, "month": 10, "category": "Adaptation", "arxiv": "2110.09506", "github": "", "landmark": False, "desc": "Single-sample test-time robustness via augmentation and marginal entropy minimization"},
    {"name": "CoTTA", "year": 2022, "month": 3, "category": "Adaptation", "arxiv": "2203.13591", "github": "https://github.com/qinenergy/cotta", "landmark": True, "desc": "Continual test-time domain adaptation against non-stationary distribution drift"},
    {"name": "EATA", "year": 2022, "month": 4, "category": "Adaptation", "arxiv": "2204.02610", "github": "", "landmark": False, "desc": "Efficient anti-forgetting test-time adaptation with sample selection and Fisher regularization"},
    {"name": "TTT-MAE", "year": 2022, "month": 9, "category": "Adaptation", "arxiv": "2209.07522", "github": "https://github.com/yossigandelsman/test_time_training_mae", "landmark": True, "desc": "Test-time training with Masked Autoencoders for visual generalization"},
    {"name": "SAR", "year": 2023, "month": 2, "category": "Adaptation", "arxiv": "2302.12400", "github": "", "landmark": False, "desc": "Sharpness-aware and reliable entropy minimization for wild test-time adaptation"},

    # TTT Sequence Modeling & Fast Weights
    {"name": "DeltaNet", "year": 2024, "month": 6, "category": "Sequence", "arxiv": "2406.06484", "github": "https://github.com/fla-org/flash-linear-attention", "landmark": False, "desc": "Parallelizing linear transformers with the delta rule for associative memory"},
    {"name": "TTT-Linear / TTT-MLP", "year": 2024, "month": 7, "category": "Sequence", "arxiv": "2407.04620", "github": "https://github.com/test-time-training/ttt-lm-pytorch", "landmark": True, "desc": "RNNs with expressive hidden states updated by self-supervised gradient descent at test time"},
    {"name": "Gated DeltaNet", "year": 2024, "month": 12, "category": "Sequence", "arxiv": "2412.06464", "github": "https://github.com/fla-org/flash-linear-attention", "landmark": False, "desc": "Combining gating and delta-rule fast-weight updates for long-context sequence modeling"},
    {"name": "Titans", "year": 2025, "month": 1, "category": "Sequence", "arxiv": "2501.00663", "github": "https://github.com/lucidrains/titans-pytorch", "landmark": True, "desc": "Learning to memorize at test time via surprise-driven neural long-term memory (Google)"},
    {"name": "ATLAS", "year": 2025, "month": 5, "category": "Sequence", "arxiv": "2505.23735", "github": "", "landmark": False, "desc": "Learning to optimally memorize context at test time with high-capacity memory"},
    {"name": "LaCT (TTT Done Right)", "year": 2025, "month": 5, "category": "Sequence", "arxiv": "2505.23884", "github": "https://github.com/a1600012888/LaCT", "landmark": True, "desc": "Large-Chunk Test-Time Training unlocking high GPU utilization across modalities"},
    {"name": "TTT-E2E", "year": 2025, "month": 12, "category": "Sequence", "arxiv": "2512.23675", "github": "", "landmark": True, "desc": "End-to-end test-time training for long context with constant inference latency"},
    {"name": "In-Place TTT", "year": 2026, "month": 4, "category": "Sequence", "arxiv": "2604.06169", "github": "", "landmark": False, "desc": "Scaling TTT by treating final MLP projections as drop-in fast weights"},

    # TTT for LLMs, Reasoning & RL
    {"name": "TTT-NN", "year": 2023, "month": 5, "category": "LLM", "arxiv": "2305.17466", "github": "", "landmark": False, "desc": "Test-time training on nearest neighbors for large language models"},
    {"name": "ARC-TTT", "year": 2024, "month": 11, "category": "LLM", "arxiv": "2411.07279", "github": "https://github.com/ekinakyurek/ttt", "landmark": True, "desc": "The surprising effectiveness of test-time training for abstract reasoning on ARC"},
    {"name": "TTRL", "year": 2025, "month": 4, "category": "LLM", "arxiv": "2504.16084", "github": "https://github.com/PRIME-RL/TTRL", "landmark": True, "desc": "Test-Time Reinforcement Learning on unlabeled test data using majority-vote rewards"},
    {"name": "SEAL", "year": 2025, "month": 6, "category": "LLM", "arxiv": "2506.10943", "github": "https://github.com/Continual-Intelligence/SEAL", "landmark": True, "desc": "Self-Adapting Language Models generating self-edits to update weights at test time"},
    {"name": "TTT-Discover", "year": 2026, "month": 1, "category": "LLM", "arxiv": "2601.16175", "github": "https://github.com/test-time-training/discover", "landmark": True, "desc": "Learning to discover at test time via problem-specific RL for math, code, and kernels"},
    {"name": "Self-Guided TTT", "year": 2026, "month": 7, "category": "LLM", "arxiv": "2607.09415", "github": "", "landmark": False, "desc": "Isolating relevant evidence spans before applying instance-specific test-time updates"},

    # TTT for Vision, Video & 3D
    {"name": "TTT-RL (Control)", "year": 2020, "month": 7, "category": "VisionVideo", "arxiv": "2007.04309", "github": "", "landmark": False, "desc": "Self-supervised policy adaptation during deployment for robotic control"},
    {"name": "TPT (Test-Time Prompt Tuning)", "year": 2022, "month": 9, "category": "VisionVideo", "arxiv": "2209.07511", "github": "", "landmark": False, "desc": "Test-time prompt tuning for zero-shot generalization in vision-language models"},
    {"name": "DiffTPT", "year": 2023, "month": 8, "category": "VisionVideo", "arxiv": "2308.06038", "github": "", "landmark": False, "desc": "Diverse data augmentation via diffusion for test-time prompt tuning"},
    {"name": "TTT-Video", "year": 2025, "month": 4, "category": "VisionVideo", "arxiv": "2504.05298", "github": "https://github.com/test-time-training/ttt-video-dit", "landmark": True, "desc": "One-minute multi-scene video generation with Test-Time Training layers in DiT"},
    {"name": "TTT3R", "year": 2025, "month": 9, "category": "VisionVideo", "arxiv": "2509.26645", "github": "", "landmark": True, "desc": "3D reconstruction framed as test-time training to solve long-sequence forgetting"},
]

# ─────────────────────────────────────────────────────────────────────────────
# META CONFIG
# ─────────────────────────────────────────────────────────────────────────────
META = {
    "title": "Awesome Test-Time Training",
    "subtitle": "Interactive Visualizations — Architecture Taxonomy & Timeline",
    "paper_count": "100+",
    "last_updated": "2026-12",
    "github_url": "https://github.com/isLinXu/awesome-test-time-training",
    "categories": {
        "Sequence":    {"color": "#4ECDC4", "label": "TTT Sequence & Fast Weights"},
        "LLM":         {"color": "#FF6B6B", "label": "TTT for LLMs, Reasoning & RL"},
        "Adaptation":  {"color": "#A8E6CF", "label": "Test-Time Adaptation & Shift"},
        "VisionVideo": {"color": "#DDA0DD", "label": "TTT for Vision, Video & 3D"},
        "Theory":      {"color": "#FAD7A0", "label": "Theory, Meta-Learning & Systems"},
    },
}
