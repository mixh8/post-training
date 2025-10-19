# Module 2: Fine-Tuning Fundamentals

Welcome to Module 2! Now you'll learn how to fine-tune language models on custom datasets.

## 🎯 Learning Objectives

By the end of this module, you will be able to:
- Prepare datasets for fine-tuning
- Format instruction-following data
- Configure training arguments
- Implement a fine-tuning loop
- Understand loss functions for language models
- Evaluate fine-tuned models

## 📚 Prerequisites

- Completed Module 1
- Understanding of PyTorch basics
- Familiarity with HuggingFace transformers

## 📖 Reading Materials

**Required** (70 minutes):
1. "Exploring the Limits of Transfer Learning with T5" - Raffel et al.
2. "The Flan Collection: Fine-tuning Language Models" - Focus on data formatting
3. HuggingFace Fine-tuning Guide - Full tutorial

**Optional**:
- "Super-NaturalInstructions" paper
- "Parameter-Efficient Transfer Learning for NLP"

## 🎥 Video Content

**Required** (45 minutes):
1. HuggingFace - Fine-tuning LLMs (20 min)
2. Training Loops and Optimization (25 min)

See `docs/videos.md` for links.

## 💻 Exercises

This module contains 6 exercises:

### Exercise 1: Dataset Preparation (`sft01.py`)
**Concepts**: Loading datasets, data cleaning, train/val splits
**Time**: 20 minutes

Learn how to prepare raw data for fine-tuning.

### Exercise 2: Instruction Formatting (`sft02.py`)
**Concepts**: Prompt templates, chat formats, special tokens
**Time**: 20 minutes

Format data for instruction-following models.

### Exercise 3: Training Arguments (`sft03.py`)
**Concepts**: Learning rate, batch size, epochs, optimization
**Time**: 15 minutes

Configure hyperparameters for training.

### Exercise 4: Fine-tuning Loop (`sft04.py`)
**Concepts**: Training loop, gradient updates, checkpointing
**Time**: 25 minutes

Implement the core training loop.

### Exercise 5: Loss Functions (`sft05.py`)
**Concepts**: Cross-entropy, masked language modeling, perplexity
**Time**: 20 minutes

Understand how models are trained.

### Exercise 6: Model Evaluation (`sft06.py`)
**Concepts**: Validation metrics, generation quality, overfitting
**Time**: 20 minutes

Evaluate your fine-tuned model.

## 🚀 Getting Started

```bash
python postlings.py --module 2
```

## 💡 Tips

- Start with small datasets for faster iteration
- Monitor training loss to avoid overfitting
- Use gradient accumulation if you run out of memory
- Save checkpoints frequently
- Test generation quality during training

## ✅ Success Criteria

You've completed this module when:
- All 6 exercises pass their tests
- You can fine-tune a small model on custom data
- You understand training hyperparameters
- You can evaluate model quality

## 🔜 Next Steps

After completing this module, move on to **Module 3: RLHF & Reward Modeling** to learn how to align models with human preferences!

---

**Estimated Time**: 2 hours (45 min reading + 45 min video + 30 min exercises)

