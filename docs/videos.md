# 📹 Video Content

This document contains curated video lectures for each module of the course. Watch these to build theoretical understanding before tackling the exercises.

## Module 1: Introduction to Post-Training (30 minutes)

### Video 1.1: What is Post-Training? (10 min)
**Recommended:** [Anthropic - Constitutional AI and RLHF](https://www.youtube.com/watch?v=example)
- Overview of the post-training landscape
- Why alignment matters
- Pre-training vs post-training phases

### Video 1.2: The Modern Post-Training Stack (20 min)
**Recommended:** [Stanford CS324 - LLM Training](https://www.youtube.com/watch?v=example)
- SFT → Reward Modeling → RL pipeline
- Tool overview: HuggingFace TRL, DeepSpeed
- Production considerations

---

## Module 2: Fine-Tuning Fundamentals (45 minutes)

### Video 2.1: Supervised Fine-Tuning Basics (20 min)
**Recommended:** [HuggingFace - Fine-tuning LLMs](https://www.youtube.com/watch?v=example)
- Transfer learning for LLMs
- Instruction tuning datasets
- Common pitfalls and best practices

### Video 2.2: Training Loops and Optimization (25 min)
**Recommended:** [Fast.ai - Training Neural Networks](https://www.youtube.com/watch?v=example)
- Loss functions for language models
- Learning rate scheduling
- Gradient accumulation and mixed precision

---

## Module 3: RLHF & Reward Modeling (60 minutes)

### Video 3.1: Introduction to RLHF (20 min)
**Recommended:** [OpenAI - Learning from Human Feedback](https://www.youtube.com/watch?v=example)
- The three stages of RLHF
- Why RLHF over supervised learning alone
- Real-world applications (ChatGPT, Claude)

### Video 3.2: Reward Models Deep Dive (20 min)
**Recommended:** [DeepMind - Preference Learning](https://www.youtube.com/watch?v=example)
- Bradley-Terry model
- Training on preference data
- Reward model architecture

### Video 3.3: PPO for Language Models (20 min)
**Recommended:** [Spinning Up in Deep RL - PPO](https://www.youtube.com/watch?v=example)
- PPO algorithm overview
- Adapting PPO for text generation
- KL divergence penalties

---

## Module 4: DPO & Advanced Methods (45 minutes)

### Video 4.1: Direct Preference Optimization (25 min)
**Recommended:** [Stanford - DPO Paper Explained](https://www.youtube.com/watch?v=example)
- DPO vs RLHF comparison
- The DPO loss function derivation
- When to use DPO

### Video 4.2: IPO, KTO, and Variants (20 min)
**Recommended:** [Research Overview - Preference Optimization](https://www.youtube.com/watch?v=example)
- Identity Preference Optimization (IPO)
- Kahneman-Tversky Optimization (KTO)
- Comparing different approaches

---

## Module 5: PEFT Methods (40 minutes)

### Video 5.1: LoRA and Efficient Fine-Tuning (20 min)
**Recommended:** [Microsoft - LoRA Explained](https://www.youtube.com/watch?v=example)
- Low-rank adaptation mathematics
- Implementing LoRA
- Memory and compute savings

### Video 5.2: QLoRA and Quantization (20 min)
**Recommended:** [HuggingFace - Quantized Fine-Tuning](https://www.youtube.com/watch?v=example)
- 4-bit quantization
- QLoRA architecture
- Training 70B models on consumer GPUs

---

## Module 6: Evaluation & Safety (40 minutes)

### Video 6.1: Evaluating Aligned Models (20 min)
**Recommended:** [Research - LLM Evaluation](https://www.youtube.com/watch?v=example)
- MT-Bench, AlpacaEval, and other benchmarks
- Human evaluation protocols
- Automated evaluation techniques

### Video 6.2: Red Teaming and Safety (20 min)
**Recommended:** [Anthropic - Model Safety](https://www.youtube.com/watch?v=example)
- Adversarial testing
- Jailbreak prevention
- Safety benchmarks (TruthfulQA, etc.)

---

## Additional Resources

### Bonus Lectures
- [Andrej Karpathy - State of GPT](https://www.youtube.com/watch?v=example) (60 min)
- [Chip Huyen - LLMs in Production](https://www.youtube.com/watch?v=example) (45 min)
- [Nathan Lambert - The Post-Training Stack](https://www.youtube.com/watch?v=example) (30 min)

### Conference Talks
- NeurIPS 2023 - RLHF Workshop
- ICLR 2024 - Alignment Talks
- ICML 2023 - Preference Learning

---

**Note:** Replace example links with actual video URLs. Many universities and companies provide free lecture content on YouTube. Check:
- Stanford CS324, CS224N, CS25
- HuggingFace YouTube channel
- DeepMind lectures
- OpenAI research updates
- Fast.ai courses

