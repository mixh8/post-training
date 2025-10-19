# Module 1: Introduction to Post-Training

Welcome to Module 1! This module introduces you to the fundamentals of post-training for large language models.

## 🎯 Learning Objectives

By the end of this module, you will understand:
- What post-training is and why it matters
- The difference between pre-training and post-training
- The modern post-training stack
- How to load and work with pre-trained models
- Basic tokenization concepts

## 📚 Prerequisites

Before starting this module:
- Install all dependencies: `pip install -r requirements.txt`
- Have Python 3.8+ installed
- Basic understanding of transformers architecture

## 📖 Reading Materials

**Required** (45 minutes):
1. "Training language models to follow instructions with human feedback" (InstructGPT) - Focus on sections 1-3
2. Anthropic's "Core Views on AI Safety" blog post
3. HuggingFace Transformers documentation - Model loading section

**Optional**:
- GPT-3 paper introduction
- Constitutional AI paper overview

## 🎥 Video Content

**Required** (30 minutes):
1. What is Post-Training? (10 min)
2. The Modern Post-Training Stack (20 min)

See `docs/videos.md` for links.

## 💻 Exercises

This module contains 5 exercises:

### Exercise 1: What is Post-Training? (`intro01.py`)
**Concepts**: Post-training definition, alignment, instruction-following
**Time**: 10 minutes

Understand the core concepts of post-training and why it's essential for modern LLMs.

### Exercise 2: Pre-training vs Post-training (`intro02.py`)
**Concepts**: Training phases, objectives, data requirements
**Time**: 15 minutes

Learn the key differences between pre-training and post-training phases.

### Exercise 3: The Post-Training Stack (`intro03.py`)
**Concepts**: SFT, reward modeling, RLHF, evaluation
**Time**: 15 minutes

Map out the complete post-training pipeline and understand each component.

### Exercise 4: Loading Models (`intro04.py`)
**Concepts**: HuggingFace transformers, model loading, inference
**Time**: 20 minutes

Get hands-on experience loading and running pre-trained models.

### Exercise 5: Tokenization Basics (`intro05.py`)
**Concepts**: Tokenizers, encoding, decoding, special tokens
**Time**: 20 minutes

Understand how text is processed for language models.

## 🚀 Getting Started

```bash
# Run the course runner
python postlings.py

# Or jump directly to module 1
python postlings.py --module 1

# Or run a specific exercise
python postlings.py --exercise intro01
```

## 💡 Tips

- Read the exercise comments carefully
- Run the code frequently to test your changes
- Use `--hint` flag if you're stuck
- Don't remove test functions - they verify your solution
- Remember to remove `# I AM NOT DONE` when you solve an exercise

## ✅ Success Criteria

You've completed this module when:
- All 5 exercises pass their tests
- You can explain what post-training is
- You can load a model and generate text
- You understand tokenization basics

## 🔜 Next Steps

After completing this module, move on to **Module 2: Fine-Tuning Fundamentals** where you'll implement supervised fine-tuning from scratch!

---

**Estimated Time**: 1.5 hours (30 min reading + 20 min video + 40 min exercises)

