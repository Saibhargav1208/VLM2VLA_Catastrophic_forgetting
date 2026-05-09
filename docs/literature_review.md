# Literature Review

## 1. The Core Inspiration — VLM2VLA

**Paper:** Actions as Language: Fine-Tuning VLMs into VLAs Without Catastrophic Forgetting  
**Authors:** Hancock et al., Princeton University, 2025  
**Link:** https://arxiv.org/abs/2509.22195

### What They Did
- Identified that catastrophic forgetting in VLA training is caused by a **distribution mismatch** between VLM pretraining data and robot action tokens
- Proposed representing robot actions as **natural language** instead of special tokens
- Enabled **LoRA-only** fine-tuning, preserving the VLM backbone
- Validated over 800 real-world robot experiments + VQA benchmarks

### Key Takeaway for Our Work
The same distribution mismatch problem exists in autonomous driving. Driving actions (waypoints, speed, steering) are also represented as alien numeric tokens, causing the same forgetting phenomenon.

---

## 2. The AD-Specific Problem — Catastrophic Forgetting Benchmark

**Paper:** The Blind Spot of Adaptation: Quantifying and Mitigating Forgetting in Fine-tuned Driving Models  
**Link:** https://arxiv.org/abs/2604.04857

### What They Did
- Created a 180K scene benchmark (FidelityDrivingBench) to **quantify** catastrophic forgetting in AD
- Showed existing VLA methods suffer significant knowledge degradation
- Proposed Drive Expert Adapter (DEA) — prompt-space routing as their solution

### Gap for Our Work
Their solution (prompt-space routing) is architecturally complex. VLM2VLA's data-centric approach (language actions + LoRA) is simpler and more elegant — and hasn't been applied to AD yet.

---

## 3. Key VLA Baselines in Autonomous Driving

### EMMA (Waymo, 2024)
- arXiv: 2410.23262
- End-to-end VLA for driving with detection + planning
- Uses full fine-tuning → suffers catastrophic forgetting

### OpenDriveVLA (2025)
- arXiv: 2503.23463
- Language-guided planning with spatially-grounded actions
- Strong baseline on nuScenes

### Senna (2024)
- arXiv: 2410.22313
- Dual-system: VLM for reasoning + E2E model for control
- Relevant because it separates language and action heads

### EMMA / ECoT style
- Use chain-of-thought reasoning before action prediction
- Related to our natural language action approach

---

## 4. LoRA & Parameter-Efficient Fine-Tuning

### LoRA (Hu et al., 2022)
- Low-Rank Adaptation — adds small trainable matrices to frozen backbone
- Key insight from VLM2VLA: LoRA only works well when fine-tuning data is distributionally close to pretraining data

### VLA-GSE (2025)
- arXiv: 2605.06175
- Generalized and Specialized Experts for VLA fine-tuning
- Confirms LoRA alone under-adapts for precise control — we need good action verbalization to compensate

---

## 5. Research Gap Summary

| Problem | Existing Solution | Gap |
|---|---|---|
| Catastrophic forgetting in robot VLAs | VLM2VLA (language actions + LoRA) | Not applied to AD |
| Catastrophic forgetting in AD VLMs | FidelityDrivingBench + DEA (prompt routing) | Complex; data-centric approach not tried |
| VLA for AD | EMMA, OpenDriveVLA, Senna | All use full fine-tuning; all forget VLM knowledge |

**Our contribution:** Apply VLM2VLA's language-action paradigm to autonomous driving, with a novel driving action verbalization strategy.
