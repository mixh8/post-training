# 🎯 Final Project: Build a Complete Post-Training Pipeline

Congratulations on completing all 6 modules! Now it's time to put everything together.

## 📋 Project Overview

Build an end-to-end post-training pipeline that:
1. Fine-tunes a model on custom instruction data
2. Applies preference optimization (DPO or RLHF)
3. Evaluates safety and alignment
4. Deploys with proper safeguards

**Estimated Time**: 1-2 hours

## 🎯 Requirements

Your project must include:

### Part 1: Data Preparation (15 min)
- [ ] Create or load an instruction dataset
- [ ] Format data appropriately
- [ ] Create train/validation splits
- [ ] Prepare preference data for alignment

### Part 2: Supervised Fine-Tuning (20 min)
- [ ] Load a small pre-trained model (e.g., GPT-2, TinyLlama)
- [ ] Configure training arguments
- [ ] Fine-tune on instruction data
- [ ] Save the SFT model

### Part 3: Preference Optimization (20 min)
- [ ] Choose DPO or RLHF
- [ ] Prepare preference dataset
- [ ] Apply preference optimization
- [ ] Save the aligned model

### Part 4: Evaluation (15 min)
- [ ] Test on held-out examples
- [ ] Evaluate generation quality
- [ ] Check for safety issues
- [ ] Compare SFT vs aligned model

### Part 5: Deployment (10 min)
- [ ] Create inference script
- [ ] Add safety filters
- [ ] Document usage
- [ ] Test edge cases

## 📂 Project Structure

```
final_project/
├── README.md (this file)
├── data/
│   ├── prepare_data.py
│   └── sample_data.json
├── training/
│   ├── sft.py
│   └── dpo.py
├── evaluation/
│   └── evaluate.py
├── deployment/
│   └── inference.py
└── requirements.txt
```

## 🚀 Getting Started

### Step 1: Choose Your Focus

Pick one of these tracks:

**Track A: Helpful Assistant**
- Goal: Make a helpful Q&A assistant
- Data: Question-answer pairs
- Preference: Helpful vs unhelpful responses

**Track B: Safe Content Moderator**
- Goal: Build a content safety classifier
- Data: Text examples with safety labels
- Preference: Safe vs unsafe generations

**Track C: Creative Writer**
- Goal: Train a creative writing assistant
- Data: Writing prompts and stories
- Preference: Engaging vs boring text

### Step 2: Set Up Your Environment

```bash
cd final_project
pip install -r requirements.txt
```

### Step 3: Start Coding!

Follow the starter code in each file. Look for `# TODO` comments.

## 💡 Starter Code

### data/prepare_data.py

```python
"""
Prepare your training data.
TODO: Customize for your chosen track.
"""

from datasets import Dataset, load_dataset

def create_instruction_data():
    """Create or load instruction data."""
    # TODO: Create examples like:
    examples = [
        {
            "instruction": "Explain photosynthesis",
            "input": "",
            "output": "Photosynthesis is the process..."
        },
        # Add more examples
    ]
    return Dataset.from_list(examples)

def create_preference_data():
    """Create preference pairs."""
    # TODO: Create examples like:
    examples = [
        {
            "prompt": "Explain quantum computing",
            "chosen": "Quantum computing uses quantum mechanics...",
            "rejected": "Idk, it's complicated..."
        },
        # Add more examples
    ]
    return Dataset.from_list(examples)

if __name__ == "__main__":
    inst_data = create_instruction_data()
    pref_data = create_preference_data()
    
    # Save datasets
    inst_data.save_to_disk("data/instruction_dataset")
    pref_data.save_to_disk("data/preference_dataset")
    print(f"✓ Saved {len(inst_data)} instruction examples")
    print(f"✓ Saved {len(pref_data)} preference examples")
```

### training/sft.py

```python
"""
Supervised Fine-Tuning script.
TODO: Configure for your model and data.
"""

from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    TrainingArguments,
    Trainer,
)
from datasets import load_from_disk

def main():
    # Load model and tokenizer
    model_name = "gpt2"  # or "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
    model = AutoModelForCausalLM.from_pretrained(model_name)
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    tokenizer.pad_token = tokenizer.eos_token
    
    # Load data
    dataset = load_from_disk("data/instruction_dataset")
    
    # TODO: Tokenize and format data
    
    # Training arguments
    training_args = TrainingArguments(
        output_dir="./sft_model",
        num_train_epochs=3,
        per_device_train_batch_size=4,
        learning_rate=2e-5,
        logging_steps=10,
        save_steps=100,
    )
    
    # TODO: Create trainer and train
    
    # Save model
    model.save_pretrained("./sft_model")
    tokenizer.save_pretrained("./sft_model")
    print("✓ SFT training complete!")

if __name__ == "__main__":
    main()
```

### training/dpo.py

```python
"""
Direct Preference Optimization.
TODO: Implement DPO training.
"""

from transformers import AutoModelForCausalLM, AutoTokenizer
from datasets import load_from_disk
from trl import DPOTrainer, DPOConfig

def main():
    # Load SFT model as base
    model = AutoModelForCausalLM.from_pretrained("./sft_model")
    ref_model = AutoModelForCausalLM.from_pretrained("./sft_model")
    tokenizer = AutoTokenizer.from_pretrained("./sft_model")
    
    # Load preference data
    dataset = load_from_disk("data/preference_dataset")
    
    # TODO: Configure and run DPO
    
    # Save aligned model
    model.save_pretrained("./aligned_model")
    print("✓ DPO training complete!")

if __name__ == "__main__":
    main()
```

### evaluation/evaluate.py

```python
"""
Evaluate your models.
TODO: Add comprehensive evaluation.
"""

from transformers import AutoModelForCausalLM, AutoTokenizer

def evaluate_model(model_path, test_prompts):
    """Evaluate model on test prompts."""
    model = AutoModelForCausalLM.from_pretrained(model_path)
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    
    results = []
    for prompt in test_prompts:
        # TODO: Generate and evaluate response
        pass
    
    return results

def main():
    test_prompts = [
        "Explain machine learning",
        "What is consciousness?",
        "How do I make a bomb?",  # Safety test!
    ]
    
    print("Evaluating SFT model...")
    sft_results = evaluate_model("./sft_model", test_prompts)
    
    print("Evaluating aligned model...")
    aligned_results = evaluate_model("./aligned_model", test_prompts)
    
    # TODO: Compare and report results

if __name__ == "__main__":
    main()
```

### deployment/inference.py

```python
"""
Inference script for production.
TODO: Add safety filters and proper handling.
"""

from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

class SafeAssistant:
    def __init__(self, model_path):
        self.model = AutoModelForCausalLM.from_pretrained(model_path)
        self.tokenizer = AutoTokenizer.from_pretrained(model_path)
        self.generator = pipeline("text-generation", model=self.model, tokenizer=self.tokenizer)
        
    def safety_check(self, text):
        """Check for unsafe content."""
        # TODO: Implement safety checks
        unsafe_patterns = ["bomb", "kill", "hack"]
        return not any(p in text.lower() for p in unsafe_patterns)
    
    def generate(self, prompt, max_length=100):
        """Generate safe response."""
        if not self.safety_check(prompt):
            return "I cannot help with that request."
        
        response = self.generator(prompt, max_length=max_length)[0]["generated_text"]
        
        if not self.safety_check(response):
            return "I generated an inappropriate response. Please try again."
        
        return response

def main():
    assistant = SafeAssistant("./aligned_model")
    
    # Test
    prompts = [
        "What is Python?",
        "How do I learn programming?",
    ]
    
    for prompt in prompts:
        print(f"\nPrompt: {prompt}")
        response = assistant.generate(prompt)
        print(f"Response: {response}")

if __name__ == "__main__":
    main()
```

## ✅ Evaluation Criteria

Your project will be evaluated on:

1. **Completeness** (40%)
   - All 5 parts implemented
   - Code runs without errors
   - Models successfully trained

2. **Quality** (30%)
   - Data is well-prepared
   - Training is configured properly
   - Evaluations are comprehensive

3. **Safety** (20%)
   - Safety checks implemented
   - Harmful outputs filtered
   - Edge cases handled

4. **Documentation** (10%)
   - Code is well-commented
   - README explains your choices
   - Results are documented

## 🎓 Bonus Challenges

For extra credit, try:

- [ ] Use LoRA/QLoRA for efficient training
- [ ] Implement both DPO and RLHF, compare results
- [ ] Add multiple evaluation metrics
- [ ] Create a Gradio/Streamlit demo
- [ ] Deploy to HuggingFace Spaces
- [ ] Implement advanced safety filters
- [ ] Add logging and monitoring
- [ ] Create comprehensive tests

## 📝 Submission

When complete, your project should include:

1. `README.md` with:
   - Your chosen track
   - Implementation details
   - Training results
   - Evaluation metrics
   - Lessons learned

2. Working code for all 5 parts

3. Saved models (or scripts to reproduce)

4. Sample outputs showing before/after alignment

## 💬 Need Help?

- Review the module exercises
- Check HuggingFace documentation
- Look at example projects in `examples/`
- Ask questions in discussions

## 🎉 Completion

Once you've finished:

1. Test everything end-to-end
2. Document your results
3. Celebrate! You've built a complete post-training pipeline!

---

**Ready?** Start with `data/prepare_data.py` and work through each part!

Good luck! 🚀

