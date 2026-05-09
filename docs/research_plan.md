# Research Plan

## Title (Working)
**"Driving as Language: Preventing Catastrophic Forgetting in VLA Models for Autonomous Driving via Natural Language Action Representation"**

---

## Problem Statement

Fine-tuning VLMs on autonomous driving data causes catastrophic forgetting — the model loses its general reasoning and semantic understanding. Existing AD-VLA methods (EMMA, OpenDriveVLA, Senna) all use numeric action tokens + full fine-tuning, which is the root cause. We adapt VLM2VLA's insight to fix this in the AD domain.

---

## Research Questions

1. Can driving actions (waypoints, speed, steering) be faithfully verbalized as natural language?
2. Does language-based action representation reduce distribution mismatch in AD fine-tuning?
3. Does LoRA-only training on verbalized driving data preserve VLM world knowledge?
4. Does preserved world knowledge translate to better generalization on out-of-distribution driving scenarios?

---

## Methodology

### Phase 1: Action Verbalization Design
Convert raw driving actions into natural language descriptions.

**Input (raw):**
```
waypoints: [(1.2, 0.1), (2.4, 0.3), (3.6, 0.2)]
speed: 28.5 km/h
steering: -0.03 rad
```

**Output (verbalized):**
```
"Maintain current lane, drive straight ahead at approximately 30 km/h, 
apply slight left steering correction over the next 3 seconds."
```

Key design choices to explore:
- Level of abstraction (high-level intent vs. low-level kinematics)
- Temporal horizon (3s, 5s, 10s descriptions)
- Handling multi-agent interactions in language

### Phase 2: Dataset Preparation
- **Primary:** nuScenes dataset (driving + QA annotations)
- **Secondary:** Waymo Open Dataset
- Create paired (scene, instruction, verbalized action) triplets

### Phase 3: Model Training
- **Backbone:** Gemma-3-12B or LLaVA-1.6
- **Fine-tuning:** LoRA only (rank=16, alpha=32)
- **Action decoder:** Small MLP to convert language → waypoints

Compare:
| Config | Fine-tuning | Action Format |
|---|---|---|
| Full FT + tokens | Full | Numeric tokens |
| LoRA + tokens | LoRA | Numeric tokens |
| **Ours: LoRA + language** | **LoRA** | **Natural language** |

### Phase 4: Evaluation

**Driving Task (In-Distribution)**
- L2 displacement error at 1s, 2s, 3s horizons
- Collision rate
- Route completion rate

**Driving Task (Out-of-Distribution)**
- Rare/long-tail scenarios
- Novel object interactions
- Adverse weather conditions

**VLM Knowledge Preservation**
- MMMU benchmark
- MMStar benchmark
- VQA benchmarks (TextVQA, DocVQA)
- Compare against: base VLM, full fine-tuned VLA, LoRA + token VLA

---

## Expected Contributions

1. **Novel action verbalization framework** for autonomous driving — first systematic method to describe driving actions in natural language
2. **Empirical proof** that VLM2VLA's paradigm transfers to AD
3. **New benchmark results** on catastrophic forgetting in AD using existing FidelityDrivingBench
4. **Practical insight** for the AD community: you don't need to destroy your VLM to teach it to drive

---

## Timeline

| Phase | Task | Duration |
|---|---|---|
| 1 | Literature review & gap formalization | Week 1-2 |
| 2 | Action verbalization design & dataset prep | Week 3-5 |
| 3 | Baseline implementation & training | Week 6-9 |
| 4 | Our method implementation & training | Week 9-12 |
| 5 | Evaluation & ablations | Week 13-15 |
| 6 | Paper writing | Week 16-20 |

---

## Target Venues

- **CVPR 2026 / ICCV 2026** — Primary targets
- **IROS / ICRA 2026** — Robotics/AD conferences
- **NeurIPS 2026** — If results are strong
