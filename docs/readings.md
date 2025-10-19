# 📚 Course Readings

Essential papers and articles for each module. Read these to deepen your understanding of post-training techniques.

---

## Module 1: Introduction to Post-Training

### Required Reading
1. **Training language models to follow instructions with human feedback** (InstructGPT)
   - Ouyang et al., OpenAI (2022)
   - [Paper](https://arxiv.org/abs/2203.02155)
   - ⏱️ 30 minutes

2. **The Alignment Problem**
   - Anthropic Blog
   - [Link](https://www.anthropic.com/index/core-views-on-ai-safety)
   - ⏱️ 15 minutes

### Optional Reading
- "Language Models are Few-Shot Learners" (GPT-3) - Brown et al. (2020)
- "Constitutional AI: Harmlessness from AI Feedback" - Bai et al. (2022)

---

## Module 2: Fine-Tuning Fundamentals

### Required Reading
1. **Exploring the Limits of Transfer Learning with T5**
   - Raffel et al., Google (2020)
   - [Paper](https://arxiv.org/abs/1910.10683)
   - ⏱️ 45 minutes

2. **The Flan Collection: Fine-tuning Language Models**
   - Longpre et al., Google (2023)
   - [Paper](https://arxiv.org/abs/2301.13688)
   - ⏱️ 25 minutes

3. **HuggingFace Fine-tuning Guide**
   - [Documentation](https://huggingface.co/docs/transformers/training)
   - ⏱️ 20 minutes

### Optional Reading
- "Parameter-Efficient Transfer Learning for NLP" - Houlsby et al. (2019)
- "Super-NaturalInstructions" - Wang et al. (2022)

---

## Module 3: RLHF & Reward Modeling

### Required Reading
1. **Learning to Summarize from Human Feedback**
   - Stiennon et al., OpenAI (2020)
   - [Paper](https://arxiv.org/abs/2009.01325)
   - ⏱️ 35 minutes

2. **Training a Helpful and Harmless Assistant with RLHF**
   - Bai et al., Anthropic (2022)
   - [Paper](https://arxiv.org/abs/2204.05862)
   - ⏱️ 40 minutes

3. **Proximal Policy Optimization Algorithms**
   - Schulman et al., OpenAI (2017)
   - [Paper](https://arxiv.org/abs/1707.06347)
   - ⏱️ 30 minutes

4. **The Bradley-Terry Model**
   - Wikipedia / Tutorial
   - ⏱️ 15 minutes

### Optional Reading
- "Deep Reinforcement Learning from Human Preferences" - Christiano et al. (2017)
- "Scaling Laws for Reward Model Overoptimization" - Gao et al. (2022)
- "Open Problems in RLHF" - Nathan Lambert blog

---

## Module 4: DPO & Advanced Methods

### Required Reading
1. **Direct Preference Optimization (DPO)**
   - Rafailov et al., Stanford (2023)
   - [Paper](https://arxiv.org/abs/2305.18290)
   - ⏱️ 45 minutes

2. **KTO: Model Alignment as Prospect Theoretic Optimization**
   - Ethayarajh et al. (2024)
   - [Paper](https://arxiv.org/abs/2402.01306)
   - ⏱️ 30 minutes

3. **A General Theoretical Paradigm to Understand Learning from Human Preferences**
   - Azar et al., DeepMind (2023)
   - [Paper](https://arxiv.org/abs/2310.12036)
   - ⏱️ 40 minutes

### Optional Reading
- "Self-Rewarding Language Models" - Yuan et al. (2024)
- "RLAIF: Scaling Reinforcement Learning from AI Feedback" - Lee et al. (2023)

---

## Module 5: PEFT Methods

### Required Reading
1. **LoRA: Low-Rank Adaptation of Large Language Models**
   - Hu et al., Microsoft (2021)
   - [Paper](https://arxiv.org/abs/2106.09685)
   - ⏱️ 30 minutes

2. **QLoRA: Efficient Finetuning of Quantized LLMs**
   - Dettmers et al., UW (2023)
   - [Paper](https://arxiv.org/abs/2305.14314)
   - ⏱️ 35 minutes

3. **The Power of Scale for Parameter-Efficient Prompt Tuning**
   - Lester et al., Google (2021)
   - [Paper](https://arxiv.org/abs/2104.08691)
   - ⏱️ 25 minutes

### Optional Reading
- "Prefix-Tuning" - Li & Liang (2021)
- "AdapterHub" - Pfeiffer et al. (2020)
- "DoRA: Weight-Decomposed Low-Rank Adaptation" (2024)

---

## Module 6: Evaluation & Safety

### Required Reading
1. **Holistic Evaluation of Language Models (HELM)**
   - Liang et al., Stanford (2022)
   - [Paper](https://arxiv.org/abs/2211.09110)
   - ⏱️ 40 minutes

2. **Red Teaming Language Models**
   - Perez et al., Anthropic (2022)
   - [Paper](https://arxiv.org/abs/2202.03286)
   - ⏱️ 30 minutes

3. **TruthfulQA: Measuring How Models Mimic Human Falsehoods**
   - Lin et al., OpenAI (2021)
   - [Paper](https://arxiv.org/abs/2109.07958)
   - ⏱️ 25 minutes

### Optional Reading
- "Measuring Massive Multitask Language Understanding" (MMLU)
- "BIG-Bench: A Benchmark for Large Language Models"
- "Constitutional AI" - Bai et al. (2022)

---

## Final Project Preparation

### Required Reading
1. **Llama 2: Open Foundation and Fine-Tuned Chat Models**
   - Touvron et al., Meta (2023)
   - [Paper](https://arxiv.org/abs/2307.09288)
   - ⏱️ 50 minutes
   - End-to-end example of full post-training pipeline

2. **The Practical Guide to LLM Fine-Tuning**
   - HuggingFace Blog
   - [Link](https://huggingface.co/blog/llm-fine-tuning)
   - ⏱️ 20 minutes

---

## Additional Resources

### Books
- "Reinforcement Learning: An Introduction" - Sutton & Barto
- "Natural Language Processing with Transformers" - Tunstall et al.

### Blog Series
- **HuggingFace Blog**: Latest techniques and tutorials
- **Anthropic Research**: Alignment and safety
- **OpenAI Research**: RLHF and InstructGPT
- **Nathan Lambert's Blog**: Post-training deep dives
- **Sebastian Ruder's Blog**: NLP insights

### Technical Documentation
- [HuggingFace TRL Library](https://huggingface.co/docs/trl)
- [PyTorch FSDP Guide](https://pytorch.org/tutorials/intermediate/FSDP_tutorial.html)
- [DeepSpeed Documentation](https://www.deepspeed.ai/)

### Research Groups to Follow
- OpenAI Safety
- Anthropic
- DeepMind Alignment
- Stanford CRFM
- Berkeley AI Research (BAIR)
- EleutherAI

---

**Reading Strategy:**
1. Start with required readings before each module
2. Skim abstracts and conclusions first
3. Deep dive into methodology sections
4. Keep notes on key concepts
5. Return to optional readings for deeper understanding

**Estimated Total Reading Time:** ~8 hours (including required readings only)

