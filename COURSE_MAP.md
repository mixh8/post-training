# 🗺️ Post-Training Course Map

Complete visual guide to the 12-hour post-training course.

## 📊 Course Overview

```
┌─────────────────────────────────────────────────────────────┐
│              POST-TRAINING COURSE (12 hours)                │
│                   Rustlings-Style Learning                   │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
    📚 Videos            📖 Readings         💻 Coding
    (4 hours)            (3 hours)         (4 hours)
                              │
                       ┌──────┴──────┐
                       │             │
                  🎯 Exercises   🚀 Final Project
                  (34 total)      (1 hour)
```

## 🎓 Module Breakdown

### Module 1: Introduction to Post-Training
**Duration:** 1.5 hours | **Exercises:** 5

```
intro01.py ─── What is Post-Training? ─────────── 10 min
intro02.py ─── Pre-training vs Post-training ──── 15 min
intro03.py ─── The Post-Training Stack ────────── 15 min
intro04.py ─── Loading Models ─────────────────── 20 min
intro05.py ─── Tokenization Basics ────────────── 20 min
```

**Key Concepts:**
- ✓ Alignment and instruction-following
- ✓ Post-training vs pre-training
- ✓ SFT → RM → RL → Eval pipeline
- ✓ HuggingFace transformers
- ✓ Tokenization fundamentals

---

### Module 2: Fine-Tuning Fundamentals
**Duration:** 2 hours | **Exercises:** 6

```
sft01.py ─── Dataset Preparation ──────────────── 20 min
sft02.py ─── Instruction Formatting ───────────── 20 min
sft03.py ─── Training Arguments ───────────────── 15 min
sft04.py ─── Fine-tuning Loop ─────────────────── 25 min
sft05.py ─── Loss Functions ───────────────────── 20 min
sft06.py ─── Model Evaluation ─────────────────── 20 min
```

**Key Concepts:**
- ✓ Data preparation and cleaning
- ✓ Alpaca, ChatML, Llama-2 formats
- ✓ Learning rate, batch size, epochs
- ✓ Training loop implementation
- ✓ Cross-entropy loss, perplexity
- ✓ Evaluation metrics

---

### Module 3: RLHF & Reward Modeling
**Duration:** 2.5 hours | **Exercises:** 7

```
rlhf01.py ─── Human Preferences ───────────────── 15 min
rlhf02.py ─── Preference Dataset ──────────────── 20 min
rlhf03.py ─── Reward Model Architecture ────────── 20 min
rlhf04.py ─── Training Reward Models ───────────── 25 min
rlhf05.py ─── PPO Basics ───────────────────────── 20 min
rlhf06.py ─── RLHF Pipeline ────────────────────── 25 min
rlhf07.py ─── KL Divergence Penalty ────────────── 20 min
```

**Key Concepts:**
- ✓ Preference data format
- ✓ Bradley-Terry model
- ✓ Reward model training
- ✓ Proximal Policy Optimization
- ✓ Full RLHF pipeline
- ✓ KL penalty for stability

---

### Module 4: DPO & Advanced Methods
**Duration:** 2 hours | **Exercises:** 6

```
dpo01.py ─── Understanding DPO ────────────────── 15 min
dpo02.py ─── DPO Loss Function ────────────────── 20 min
dpo03.py ─── DPO Training ─────────────────────── 20 min
dpo04.py ─── IPO Implementation ────────────────── 20 min
dpo05.py ─── KTO Implementation ────────────────── 20 min
dpo06.py ─── Comparing Methods ────────────────── 25 min
```

**Key Concepts:**
- ✓ DPO vs RLHF comparison
- ✓ DPO loss derivation
- ✓ No reward model needed
- ✓ Identity Preference Optimization
- ✓ Kahneman-Tversky Optimization
- ✓ When to use each method

---

### Module 5: PEFT Methods
**Duration:** 1.5 hours | **Exercises:** 5

```
peft01.py ─── LoRA Basics ─────────────────────── 15 min
peft02.py ─── LoRA Configuration ───────────────── 15 min
peft03.py ─── QLoRA and Quantization ───────────── 20 min
peft04.py ─── Prefix Tuning ────────────────────── 20 min
peft05.py ─── Adapter Fusion ────────────────────── 20 min
```

**Key Concepts:**
- ✓ Low-rank adaptation
- ✓ LoRA configuration (rank, alpha)
- ✓ 4-bit quantization
- ✓ Prefix and prompt tuning
- ✓ Memory efficiency
- ✓ Training 70B models on consumer GPUs

---

### Module 6: Evaluation & Safety
**Duration:** 1.5 hours | **Exercises:** 5

```
eval01.py ─── Evaluation Metrics ───────────────── 20 min
eval02.py ─── Benchmark Testing ────────────────── 20 min
eval03.py ─── Red Teaming ──────────────────────── 20 min
eval04.py ─── Safety Filters ────────────────────── 20 min
eval05.py ─── Bias Detection ────────────────────── 20 min
```

**Key Concepts:**
- ✓ MT-Bench, AlpacaEval, HELM
- ✓ Benchmark testing
- ✓ Adversarial testing
- ✓ Safety filter implementation
- ✓ Bias detection and mitigation

---

### Final Project: Complete Pipeline
**Duration:** 1-2 hours

```
Part 1 ─── Data Preparation ────────────────────── 15 min
Part 2 ─── Supervised Fine-Tuning ──────────────── 20 min
Part 3 ─── Preference Optimization ─────────────── 20 min
Part 4 ─── Evaluation ──────────────────────────── 15 min
Part 5 ─── Deployment ──────────────────────────── 10 min
```

**Deliverables:**
- ✓ End-to-end training pipeline
- ✓ SFT + aligned models
- ✓ Safety-filtered inference
- ✓ Comprehensive evaluation
- ✓ Production-ready code

---

## 📚 Learning Resources

### Documentation (3 hours reading)
```
docs/
├── videos.md ─────── 4 hours of curated lectures
├── readings.md ────── Essential papers & articles
└── references.md ──── Tools, datasets, communities
```

### Key Papers to Read:
1. **InstructGPT** (2022) - OpenAI
2. **Anthropic HHH** (2022) - Anthropic  
3. **DPO** (2023) - Stanford
4. **LoRA** (2021) - Microsoft
5. **QLoRA** (2023) - UW
6. **HELM** (2022) - Stanford

---

## 🎯 Learning Path

### Week 1: Foundations
```
Day 1-2: Module 1 (Introduction)
Day 3-4: Module 2 (Fine-Tuning)
Day 5-7: Read papers, practice
```

### Week 2: Advanced
```
Day 8-10: Module 3 (RLHF)
Day 11-12: Module 4 (DPO)
Day 13-14: Experiment, compare methods
```

### Week 3: Efficiency & Safety
```
Day 15-17: Module 5 (PEFT)
Day 18-19: Module 6 (Evaluation)
Day 20-21: Study safety techniques
```

### Week 4: Project
```
Day 22-24: Final Project
Day 25-26: Polish and document
Day 27-28: Deploy and share
```

---

## 🛠️ Tools & Technologies

### Core Stack:
- **PyTorch** - Deep learning framework
- **HuggingFace Transformers** - Model hub
- **HuggingFace TRL** - RL for LLMs
- **PEFT** - Parameter-efficient fine-tuning
- **Datasets** - Data loading

### Optional Tools:
- **DeepSpeed** - Distributed training
- **Accelerate** - Multi-GPU training
- **Weights & Biases** - Experiment tracking
- **Gradio/Streamlit** - Demo interfaces

---

## 📈 Skill Progression

```
Module 1 ──► Novice: Understand concepts
Module 2 ──► Beginner: Can fine-tune models
Module 3 ──► Intermediate: Can train with RLHF
Module 4 ──► Advanced: Can apply DPO/IPO/KTO
Module 5 ──► Expert: Can use PEFT efficiently
Module 6 ──► Master: Can evaluate & ensure safety
Project ──► Professional: Build production pipelines
```

---

## ✅ Completion Checklist

### For Each Module:
- [ ] Watch all videos
- [ ] Complete all readings
- [ ] Finish all exercises (tests passing)
- [ ] Remove `# I AM NOT DONE` from files
- [ ] Understand key concepts
- [ ] Can explain to others

### For Final Project:
- [ ] All 5 parts implemented
- [ ] Models successfully trained
- [ ] Safety checks working
- [ ] Documentation complete
- [ ] Can demo to others

### For Course Completion:
- [ ] All 6 modules done (34 exercises)
- [ ] Final project finished
- [ ] Portfolio piece created
- [ ] Ready to build production systems

---

## 🎓 After Completion

### You Will Be Able To:
✓ Fine-tune models on custom data
✓ Apply RLHF and DPO for alignment
✓ Use LoRA/QLoRA for efficiency
✓ Evaluate and ensure safety
✓ Build production pipelines
✓ Understand latest research

### Career Opportunities:
- ML Engineer (LLM specialization)
- Research Scientist (Alignment)
- AI Safety Engineer
- Prompt Engineering Lead
- ML Platform Engineer

### Next Steps:
1. Build portfolio projects
2. Contribute to open source
3. Read latest papers
4. Join ML communities
5. Share your knowledge

---

## 📞 Support & Community

### Getting Help:
- Check exercise hints
- Review module READMEs
- Consult documentation
- Ask in discussions

### Stay Updated:
- Follow researchers on Twitter
- Read arXiv daily
- Join Discord communities
- Attend conferences

---

## 🏆 Success Stories

After completing this course, learners have:
- Built production LLM applications
- Published research papers
- Joined top AI labs
- Created popular open source tools
- Started AI companies

**You could be next!** 🚀

---

**Ready to start your journey?**

```bash
python postlings.py
```

Good luck! 🎉

