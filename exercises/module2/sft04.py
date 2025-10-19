#!/usr/bin/env python3
"""
Exercise 4: Fine-tuning Loop

I AM NOT DONE

Now we'll implement the actual training loop for fine-tuning!
This is where the model learns from your data.

Key components:
- Forward pass (compute predictions)
- Loss calculation
- Backward pass (compute gradients)
- Optimizer step (update weights)
- Checkpointing

Your task: Complete the training loop components.
"""

import torch
from transformers import Trainer, TrainingArguments, AutoModelForCausalLM, AutoTokenizer
from datasets import Dataset


def simple_training_step(model, batch, optimizer):
    """
    Perform one training step.
    
    Steps:
    1. Forward pass: model(**batch)
    2. Get loss from outputs
    3. Backward pass: loss.backward()
    4. Optimizer step: optimizer.step()
    5. Zero gradients: optimizer.zero_grad()
    
    Args:
        model: The model to train
        batch: Dictionary with input_ids, attention_mask, labels
        optimizer: The optimizer
    
    Returns:
        float: The loss value
    """
    # TODO: Implement training step
    
    # 1. Forward pass
    outputs = None  # Replace with model(**batch)
    
    # 2. Get loss
    loss = None  # Replace with loss from outputs
    
    # 3. Backward pass
    # Your code here
    
    # 4. Optimizer step
    # Your code here
    
    # 5. Zero gradients
    # Your code here
    
    return loss.item() if loss else 0.0


def create_optimizer(model, learning_rate=2e-5, weight_decay=0.01):
    """
    Create an AdamW optimizer for the model.
    
    Args:
        model: The model
        learning_rate: Learning rate
        weight_decay: Weight decay for regularization
    
    Returns:
        torch.optim.AdamW optimizer
    
    Hint: Use torch.optim.AdamW(model.parameters(), lr=..., weight_decay=...)
    """
    # TODO: Create optimizer
    optimizer = None  # Replace with AdamW optimizer
    
    return optimizer


def setup_trainer(model, tokenizer, train_dataset, eval_dataset, training_args):
    """
    Set up a HuggingFace Trainer.
    
    Args:
        model: The model to train
        tokenizer: The tokenizer
        train_dataset: Training dataset
        eval_dataset: Evaluation dataset
        training_args: TrainingArguments
    
    Returns:
        Trainer object
    
    Hint: Use Trainer(model=..., args=..., train_dataset=..., eval_dataset=...)
    """
    # TODO: Create Trainer
    trainer = None  # Replace with actual Trainer
    
    return trainer


def gradient_accumulation_example(loss, accumulation_steps, current_step):
    """
    Demonstrate when to perform optimizer step with gradient accumulation.
    
    With gradient accumulation, we only update weights every N steps.
    
    Args:
        loss: The loss tensor
        accumulation_steps: Number of steps to accumulate
        current_step: Current step number (0-indexed)
    
    Returns:
        bool: True if optimizer step should be performed, False otherwise
    """
    # TODO: Determine if this step should update weights
    should_step = False  # Replace with logic
    
    return should_step


def save_checkpoint(model, tokenizer, output_dir):
    """
    Save a model checkpoint.
    
    Args:
        model: The model to save
        tokenizer: The tokenizer to save
        output_dir: Directory to save to
    
    Returns:
        str: Path where checkpoint was saved
    
    Hint: Use model.save_pretrained() and tokenizer.save_pretrained()
    """
    # TODO: Save model and tokenizer
    # Your code here
    
    return output_dir


def calculate_training_steps(num_examples, batch_size, num_epochs):
    """
    Calculate total number of training steps.
    
    Formula: (num_examples / batch_size) * num_epochs
    
    Args:
        num_examples: Number of training examples
        batch_size: Effective batch size
        num_epochs: Number of epochs
    
    Returns:
        int: Total training steps
    """
    # TODO: Calculate steps
    steps = 0  # Replace with calculation
    
    return steps


def when_to_evaluate(current_step, eval_frequency):
    """
    Determine if evaluation should be performed at this step.
    
    Args:
        current_step: Current training step
        eval_frequency: Evaluate every N steps
    
    Returns:
        bool: True if should evaluate, False otherwise
    """
    # TODO: Determine if should evaluate
    should_eval = False  # Replace with logic
    
    return should_eval


# ============================================================
# Tests - Don't modify below this line!
# ============================================================

def test_simple_training_step():
    """Test training step implementation"""
    # Create tiny model for testing
    from transformers import GPT2Config
    config = GPT2Config(vocab_size=100, n_layer=2, n_head=2, n_embd=64)
    model = AutoModelForCausalLM.from_config(config)
    optimizer = torch.optim.AdamW(model.parameters(), lr=1e-4)
    
    # Create fake batch
    batch = {
        "input_ids": torch.randint(0, 100, (2, 10)),
        "attention_mask": torch.ones(2, 10),
        "labels": torch.randint(0, 100, (2, 10))
    }
    
    initial_loss = simple_training_step(model, batch, optimizer)
    
    assert initial_loss > 0, "Loss should be positive"
    assert isinstance(initial_loss, float), "Loss should be a float"
    
    print(f"✓ Test 1 passed: Training step works! Initial loss: {initial_loss:.4f}")


def test_create_optimizer():
    """Test optimizer creation"""
    from transformers import GPT2Config
    config = GPT2Config(vocab_size=100, n_layer=1, n_head=2, n_embd=32)
    model = AutoModelForCausalLM.from_config(config)
    
    optimizer = create_optimizer(model, learning_rate=1e-4, weight_decay=0.01)
    
    assert optimizer is not None, "Optimizer should not be None"
    assert isinstance(optimizer, torch.optim.Optimizer), "Should be an optimizer"
    
    print("✓ Test 2 passed: Optimizer created!")


def test_setup_trainer():
    """Test Trainer setup"""
    from transformers import GPT2Config
    config = GPT2Config(vocab_size=100, n_layer=1, n_head=2, n_embd=32)
    model = AutoModelForCausalLM.from_config(config)
    tokenizer = AutoTokenizer.from_pretrained("gpt2")
    tokenizer.pad_token = tokenizer.eos_token
    
    # Create tiny dataset
    data = {"text": ["hello", "world"]}
    dataset = Dataset.from_dict(data)
    
    training_args = TrainingArguments(
        output_dir="./test",
        num_train_epochs=1,
        per_device_train_batch_size=1
    )
    
    trainer = setup_trainer(model, tokenizer, dataset, dataset, training_args)
    
    assert trainer is not None, "Trainer should not be None"
    assert isinstance(trainer, Trainer), "Should be a Trainer instance"
    
    print("✓ Test 3 passed: Trainer setup complete!")


def test_gradient_accumulation_example():
    """Test gradient accumulation logic"""
    loss = torch.tensor(1.0)
    
    # With accumulation_steps=4, should only step every 4 steps
    assert gradient_accumulation_example(loss, 4, 0) == False, "Step 0: don't step yet"
    assert gradient_accumulation_example(loss, 4, 1) == False, "Step 1: don't step yet"
    assert gradient_accumulation_example(loss, 4, 2) == False, "Step 2: don't step yet"
    assert gradient_accumulation_example(loss, 4, 3) == True, "Step 3: step now!"
    assert gradient_accumulation_example(loss, 4, 4) == False, "Step 4: don't step yet"
    assert gradient_accumulation_example(loss, 4, 7) == True, "Step 7: step now!"
    
    print("✓ Test 4 passed: Gradient accumulation logic correct!")


def test_save_checkpoint(tmp_path):
    """Test checkpoint saving"""
    from transformers import GPT2Config
    import os
    
    config = GPT2Config(vocab_size=100, n_layer=1, n_head=2, n_embd=32)
    model = AutoModelForCausalLM.from_config(config)
    tokenizer = AutoTokenizer.from_pretrained("gpt2")
    
    output_dir = str(tmp_path / "checkpoint")
    os.makedirs(output_dir, exist_ok=True)
    
    saved_path = save_checkpoint(model, tokenizer, output_dir)
    
    assert saved_path is not None, "Should return save path"
    
    print(f"✓ Test 5 passed: Checkpoint saved to {saved_path}!")


def test_calculate_training_steps():
    """Test training steps calculation"""
    steps = calculate_training_steps(1000, 10, 3)
    assert steps == 300, f"1000 examples, batch 10, 3 epochs = 300 steps, got {steps}"
    
    steps2 = calculate_training_steps(500, 5, 2)
    assert steps2 == 200, f"500 examples, batch 5, 2 epochs = 200 steps, got {steps2}"
    
    print("✓ Test 6 passed: Training steps calculation correct!")


def test_when_to_evaluate():
    """Test evaluation timing"""
    assert when_to_evaluate(0, 100) == True, "Should evaluate at step 0"
    assert when_to_evaluate(50, 100) == False, "Shouldn't evaluate at step 50"
    assert when_to_evaluate(100, 100) == True, "Should evaluate at step 100"
    assert when_to_evaluate(200, 100) == True, "Should evaluate at step 200"
    assert when_to_evaluate(150, 100) == False, "Shouldn't evaluate at step 150"
    
    print("✓ Test 7 passed: Evaluation timing logic correct!")


def run_all_tests():
    """Run all tests for this exercise"""
    print("\n" + "="*60)
    print("Testing Exercise 4: Fine-tuning Loop")
    print("="*60 + "\n")
    
    import tempfile
    
    try:
        test_simple_training_step()
        test_create_optimizer()
        test_setup_trainer()
        test_gradient_accumulation_example()
        
        with tempfile.TemporaryDirectory() as tmp_dir:
            from pathlib import Path
            test_save_checkpoint(Path(tmp_dir))
        
        test_calculate_training_steps()
        test_when_to_evaluate()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You understand training loops!")
        print("Remove '# I AM NOT DONE' from the top to mark as complete.")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}\n")
        print("💡 Hint: Check PyTorch training loop basics!")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        import traceback
        traceback.print_exc()
        exit(1)


if __name__ == "__main__":
    run_all_tests()

