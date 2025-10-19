# 🚀 Getting Started with Post-Training Course

Welcome! This guide will help you set up and start the course.

## ⚡ Quick Start (5 minutes)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the course!
python postlings.py
```

That's it! The course will guide you through each exercise.

## 📚 Course Structure

The course has **6 modules** + **1 final project**:

1. **Module 1**: Introduction (1.5 hours)
2. **Module 2**: Fine-Tuning Fundamentals (2 hours)  
3. **Module 3**: RLHF & Reward Modeling (2.5 hours)
4. **Module 4**: DPO & Advanced Methods (2 hours)
5. **Module 5**: PEFT Methods (1.5 hours)
6. **Module 6**: Evaluation & Safety (1.5 hours)
7. **Final Project**: Complete Pipeline (1-2 hours)

**Total: ~12 hours**

## 🎓 How It Works (Rustlings Style)

This course is inspired by **Rustlings** - you learn by fixing broken code!

1. Each exercise has **broken code** with `# I AM NOT DONE`
2. **Fix the code** to make tests pass
3. **Remove** the `# I AM NOT DONE` comment
4. **Run** `python postlings.py` to check your work
5. **Move on** to the next exercise!

### Example Exercise

```python
# I AM NOT DONE

def what_is_post_training():
    return "???"  # Fix this!

# Test
def test_answer():
    answer = what_is_post_training()
    assert "alignment" in answer.lower()
```

**Your job:** Replace `"???"` with a real answer!

## 🛠️ Commands

```bash
# Check next exercise
python postlings.py

# Run specific module
python postlings.py --module 1

# Run specific exercise
python postlings.py --exercise intro01

# Show progress
python postlings.py --progress

# Get hint
python postlings.py --hint

# List all exercises
python postlings.py --list

# Watch mode (auto-run on save)
python postlings.py --watch
```

## 💡 Tips for Success

### 1. Read Before Coding
- Watch videos first (see `docs/videos.md`)
- Read papers (see `docs/readings.md`)
- Understand concepts before exercises

### 2. Use Watch Mode
```bash
python postlings.py --watch
```
This automatically runs tests when you save!

### 3. Take Breaks
- Each module has natural break points
- Don't rush - understanding > speed
- Return to review concepts

### 4. Ask for Hints
```bash
python postlings.py --hint
```

### 5. Check Progress
```bash
python postlings.py --progress
```

## 📖 Learning Resources

### Videos
See `docs/videos.md` for curated lectures

### Readings  
See `docs/readings.md` for papers and articles

### References
See `docs/references.md` for tools and communities

## 🎯 Learning Path

### Week 1: Foundations
- Complete Modules 1-2
- Understand fine-tuning basics
- Get comfortable with HuggingFace

### Week 2: Advanced Techniques
- Complete Modules 3-4
- Learn RLHF and DPO
- Understand preference optimization

### Week 3: Efficiency & Safety
- Complete Modules 5-6
- Master PEFT methods
- Learn evaluation and safety

### Week 4: Final Project
- Build complete pipeline
- Apply all concepts
- Create portfolio piece

## 🤝 Getting Help

### Exercise Not Working?
1. Read error messages carefully
2. Check hints: `python postlings.py --hint`
3. Review module README
4. Check HuggingFace docs

### Concept Unclear?
1. Re-watch videos
2. Read papers
3. Check references
4. Take a break and return

### Technical Issues?
1. Check requirements.txt
2. Update packages
3. Try in Google Colab
4. Check discussions

## 🎮 Interactive Features

### Watch Mode
Auto-runs tests when you save:
```bash
python postlings.py --watch
```

### Progress Tracking
Beautiful progress bars:
```bash
python postlings.py --progress
```

### Hints System
Stuck? Get hints:
```bash
python postlings.py --hint
```

## 🏆 Completion

### Module Complete When:
- ✅ All exercises pass
- ✅ Understand key concepts
- ✅ Can explain to others

### Course Complete When:
- ✅ All 6 modules done
- ✅ Final project finished
- ✅ Can build post-training pipelines

## 🎓 After Completion

### Next Steps:
1. **Build projects** - Apply to real problems
2. **Read papers** - Stay current with research
3. **Contribute** - Open source contributions
4. **Share** - Write blogs, tutorials
5. **Connect** - Join ML communities

### Advanced Topics:
- Multi-modal models
- AI agents
- Tool use
- Constitutional AI
- Scalable oversight

## 📊 Time Estimates

- **Minimum**: 8 hours (speed through)
- **Recommended**: 12 hours (with readings)
- **Deep Dive**: 20+ hours (all materials)

Go at your own pace!

## 🎉 Ready to Start?

```bash
python postlings.py
```

Good luck, and enjoy the journey! 🚀

---

**Pro Tip**: The best way to learn is by doing. Don't just read - code!

