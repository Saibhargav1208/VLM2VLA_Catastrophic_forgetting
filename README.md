# VLM2VLA for Autonomous Driving — Preventing Catastrophic Forgetting

> **Research Project:** Adapting the VLM2VLA paradigm to autonomous driving by representing driving actions as natural language, enabling LoRA-only fine-tuning that preserves the VLM's foundational world knowledge.

---

## 🔥 Motivation

Fine-tuning Vision-Language Models (VLMs) on driving data to create Vision-Language-Action (VLA) models suffers from a critical problem: **catastrophic forgetting** — the model loses its general reasoning, semantic understanding, and language capabilities once it learns to produce driving actions.

The root cause: a **distribution mismatch** between the VLM's internet-scale pretraining data and the robotics/driving fine-tuning data (numeric tokens, waypoints, steering angles).

**This project extends the VLM2VLA paradigm (Hancock et al., 2025) to autonomous driving** by representing low-level driving actions as natural language descriptions, allowing LoRA-only adaptation without destroying the VLM backbone.

---

## 💡 Core Idea

Instead of outputting raw numeric tokens like:

```
<waypoint: 0.23, -0.11, 0.87> <speed: 32.4> <steer: -0.05>
```

We output natural language:

```
"Decelerate to 30 km/h, maintain current lane, steer slightly left to follow the curve ahead."
```

This keeps the fine-tuning data distribution close to what the VLM was pretrained on — making lightweight LoRA sufficient and catastrophic forgetting avoidable.

---

## 🏗️ Architecture

```
Multi-Camera Images + Route Instruction
            │
            ▼
  ┌─────────────────────────┐
  │   VLM Backbone (LoRA)   │   ← Fine-tuned with LoRA ONLY
  │   e.g. Gemma-3 / LLaVA  │
  └─────────────────────────┘
            │
            ▼
  Natural Language Action
  "Slow down, merge right..."
            │
            ▼
  ┌─────────────────────────┐
  │   Lightweight Action    │
  │   Decoder               │   ← Converts text → waypoints/trajectory
  └─────────────────────────┘
            │
            ▼
       🚗 Vehicle Control
```

---

## 🆚 Comparison with Prior Work

| Approach | Action Format | Fine-tuning | Catastrophic Forgetting |
|---|---|---|---|
| Standard VLA (EMMA, OpenDriveVLA) | Numeric tokens | Full fine-tuning | ✅ Severe |
| Dual-system VLA (Senna) | Hybrid | Full fine-tuning | ✅ Moderate |
| **Ours** | **Natural language** | **LoRA only** | **❌ Minimal** |

---

## 📐 Proposed Evaluation

### Driving Performance
- Dataset: nuScenes, Waymo Open Dataset
- Metrics: L2 displacement error, collision rate, route completion

### Catastrophic Forgetting (VLM Knowledge Preservation)
- Benchmarks: MMMU, MMStar, VQA benchmarks
- Baseline: Base VLM scores before fine-tuning
- Goal: Show our method stays close to base VLM scores, unlike full fine-tuning baselines

### Ablations
| Config | Action Format | Fine-tuning |
|---|---|---|
| Baseline | Numeric tokens | Full fine-tuning |
| Ablation 1 | Numeric tokens | LoRA |
| Ablation 2 (Ours) | Natural language | LoRA |

---

## 📂 Repository Structure

```
VLM2VLA_Catastrophic_forgetting/
│
├── README.md                   # This file
├── docs/
│   ├── literature_review.md    # Key related papers
│   └── research_plan.md        # Detailed research roadmap
│
├── src/
│   ├── data/
│   │   └── action_verbalizer.py    # Converts driving actions → natural language
│   ├── models/
│   │   └── vlm2vla_ad.py           # Model architecture
│   └── training/
│       └── lora_trainer.py         # LoRA fine-tuning pipeline
│
├── experiments/
│   └── configs/                # Training configs
│
└── requirements.txt
```

---

## 📚 Key References

- **VLM2VLA** — Hancock et al., 2025. *Actions as Language: Fine-Tuning VLMs into VLAs Without Catastrophic Forgetting.* [arXiv:2509.22195](https://arxiv.org/abs/2509.22195)
- **Catastrophic Forgetting in AD** — *The Blind Spot of Adaptation.* [arXiv:2604.04857](https://arxiv.org/abs/2604.04857)
- **EMMA** — Waymo, 2024. [arXiv:2410.23262](https://arxiv.org/abs/2410.23262)
- **OpenDriveVLA** — 2025. [arXiv:2503.23463](https://arxiv.org/abs/2503.23463)
- **Senna** — 2024. [arXiv:2410.22313](https://arxiv.org/abs/2410.22313)

---

## 🗺️ Roadmap

- [ ] Literature review & gap analysis
- [ ] Design action verbalization strategy for driving
- [ ] Implement LoRA fine-tuning pipeline on nuScenes
- [ ] Evaluate VQA preservation vs. baselines
- [ ] Ablation studies
- [ ] Write paper

---

## 👤 Author

**Saibhargav** | Autonomous Driving & Foundation Models Research
