# Post-Training Course 🚀

Welcome to the comprehensive 12-hour course on Post-Training for Large Language Models! This course is designed in the style of Rustlings - you'll learn by fixing and completing interactive coding exercises.

## 📚 Course Overview

This course covers the complete landscape of post-training techniques used to align, fine-tune, and improve large language models after their initial pre-training phase.

**Total Duration:** ~12 hours
- **Video Content:** ~4 hours
- **Readings:** ~3 hours  
- **Coding Exercises:** ~4 hours
- **Final Project:** ~1 hour

## 🎯 Learning Objectives

By the end of this course, you will be able to:
- Understand the post-training landscape and when to use different techniques
- Implement supervised fine-tuning (SFT) for language models
- Build reward models for RLHF
- Implement RLHF using PPO and other RL algorithms
- Apply Direct Preference Optimization (DPO) and variants
- Use Parameter-Efficient Fine-Tuning (PEFT) methods like LoRA
- Evaluate and test aligned models
- Deploy post-trained models safely

## 📋 Prerequisites

- Python 3.8+
- Basic understanding of neural networks and transformers
- Familiarity with PyTorch
- Basic understanding of machine learning concepts

## 🚀 Getting Started

### Installation

```bash
# Clone this repository (or you're already here!)
cd post-training

# Install dependencies
pip install -r requirements.txt

# Verify installation
python postlings.py --help
```

### Running the Course

```bash
# Start from the beginning
python postlings.py

# Run a specific module
python postlings.py --module 1

# Run a specific exercise
python postlings.py --exercise intro01

# Check your progress
python postlings.py --progress

# Get hints for current exercise
python postlings.py --hint
```

## 📖 Course Modules

### Module 1: Introduction to Post-Training (1.5 hours)
- What is post-training and why it matters
- The post-training stack overview
- Setting up your environment
- **Exercises:** 5 exercises covering basics

### Module 2: Fine-Tuning Fundamentals (2 hours)
- Supervised Fine-Tuning (SFT)
- Instruction tuning
- Data preparation and formatting
- Training loops and optimization
- **Exercises:** 6 exercises on SFT implementation

### Module 3: RLHF & Reward Modeling (2.5 hours)
- Human feedback and preferences
- Building reward models
- Proximal Policy Optimization (PPO)
- RLHF pipeline implementation
- **Exercises:** 7 exercises on reward modeling and RLHF

### Module 4: DPO & Advanced Methods (2 hours)
- Direct Preference Optimization
- IPO, KTO, and other variants
- When to use DPO vs RLHF
- **Exercises:** 6 exercises on preference optimization

### Module 5: PEFT Methods (1.5 hours)
- Low-Rank Adaptation (LoRA)
- QLoRA and quantization
- Prefix tuning and prompt tuning
- **Exercises:** 5 exercises on PEFT methods

### Module 6: Evaluation & Safety (1.5 hours)
- Evaluation metrics for aligned models
- Red-teaming and adversarial testing
- Safety benchmarks
- **Exercises:** 5 exercises on evaluation

### Final Project (1 hour)
Build a complete post-training pipeline that:
- Fine-tunes a model on custom data
- Applies preference optimization
- Evaluates safety and alignment
- Deploys with proper safeguards

## 🎓 How to Use This Course

1. **Watch the Videos:** Each module has curated video content (see `docs/videos.md`)
2. **Read the Materials:** Comprehensive readings in each module's `README.md`
3. **Complete Exercises:** Fix the broken code in each exercise file
4. **Run Tests:** Use `python postlings.py` to verify your solutions
5. **Final Project:** Apply everything you've learned

## 🔧 Exercise Format

Each exercise follows this pattern:

```python
# exercises/module1/intro01.py

# I AM NOT DONE

"""
Exercise: Understanding Post-Training
Fix the code below to make the test pass!
"""

def what_is_post_training():
    # TODO: Return the correct answer
    return "???"  # Fix this!

# Test
def test_answer():
    answer = what_is_post_training()
    assert "alignment" in answer.lower()
    print("✓ Correct!")
```

Remove the `# I AM NOT DONE` comment when you've solved it!

## 📚 Additional Resources

- `docs/readings.md` - All course readings and papers
- `docs/videos.md` - Video lectures and tutorials
- `docs/references.md` - Additional resources and tools
- `solutions/` - Reference solutions (try solving first!)

## 🤝 Contributing

Found a bug or want to improve an exercise? Contributions welcome!

## 📜 License

MIT License - feel free to use for learning and teaching!

## 🙏 Acknowledgments

Inspired by:
- Rustlings (rust-lang)
- HuggingFace TRL library
- Anthropic, OpenAI, and DeepMind research

---

**Ready to start?** Run `python postlings.py` and begin your post-training journey! 🚀

