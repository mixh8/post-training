#!/usr/bin/env python3
"""
Exercise 3: Training Arguments

I AM NOT DONE

Training hyperparameters significantly impact model performance and training time.
In this exercise, you'll learn to configure training arguments properly.

Key hyperparameters:
- Learning rate: How fast the model learns
- Batch size: Number of examples per update
- Epochs: Number of passes through the data
- Warmup: Gradual learning rate increase
- Weight decay: Regularization

Your task: Complete the configuration functions.
"""

from transformers import TrainingArguments


def create_basic_training_args(output_dir="./outputs"):
    """
    Create basic training arguments for fine-tuning.
    
    Should include:
    - output_dir: Where to save model
    - num_train_epochs: 3
    - per_device_train_batch_size: 4
    - per_device_eval_batch_size: 4
    - learning_rate: 2e-5
    
    Args:
        output_dir: Directory to save outputs
    
    Returns:
        TrainingArguments object
    """
    # TODO: Create TrainingArguments with the specified parameters
    training_args = None  # Replace with actual TrainingArguments
    
    return training_args


def choose_learning_rate(model_size, task_type):
    """
    Choose an appropriate learning rate based on model size and task.
    
    General guidelines:
    - Small models (<1B params): 2e-5 to 5e-5
    - Medium models (1B-10B): 1e-5 to 2e-5
    - Large models (>10B): 1e-6 to 1e-5
    - Full fine-tuning: Lower LR
    - LoRA/PEFT: Higher LR (1e-4 to 5e-4)
    
    Args:
        model_size: "small", "medium", or "large"
        task_type: "full" or "peft"
    
    Returns:
        float: Recommended learning rate
    """
    # TODO: Return appropriate learning rate
    lr = 0.0  # Replace with logic
    
    return lr


def calculate_effective_batch_size(per_device_batch_size, gradient_accumulation_steps, num_devices=1):
    """
    Calculate the effective batch size.
    
    Effective batch size = per_device_batch_size * gradient_accumulation_steps * num_devices
    
    Args:
        per_device_batch_size: Batch size per GPU
        gradient_accumulation_steps: Number of accumulation steps
        num_devices: Number of GPUs
    
    Returns:
        int: Effective batch size
    """
    # TODO: Calculate effective batch size
    effective_bs = 0  # Replace with calculation
    
    return effective_bs


def choose_batch_size(available_memory_gb, model_size_gb):
    """
    Suggest a batch size based on available GPU memory.
    
    Rule of thumb: batch_size ≈ (available_memory - model_size * 2) / model_size
    The *2 factor accounts for gradients and optimizer states.
    
    Return a power of 2 (1, 2, 4, 8, 16, etc.)
    
    Args:
        available_memory_gb: GPU memory in GB
        model_size_gb: Model size in GB
    
    Returns:
        int: Suggested batch size (power of 2)
    """
    # TODO: Calculate suggested batch size
    suggested_bs = 1  # Replace with calculation
    
    return suggested_bs


def warmup_steps_calculation(total_training_steps, warmup_ratio=0.1):
    """
    Calculate number of warmup steps.
    
    Warmup helps stabilize training by gradually increasing learning rate.
    Typically 5-10% of total steps.
    
    Args:
        total_training_steps: Total number of training steps
        warmup_ratio: Fraction of steps for warmup (0.0 to 1.0)
    
    Returns:
        int: Number of warmup steps
    """
    # TODO: Calculate warmup steps
    warmup_steps = 0  # Replace with calculation
    
    return warmup_steps


def create_advanced_training_args(
    output_dir="./outputs",
    learning_rate=2e-5,
    num_epochs=3,
    batch_size=4,
    use_fp16=True,
):
    """
    Create advanced training arguments with best practices.
    
    Should include:
    - Basic args (output_dir, lr, epochs, batch_size)
    - fp16=use_fp16 (mixed precision training)
    - gradient_accumulation_steps=2
    - warmup_ratio=0.1
    - weight_decay=0.01 (regularization)
    - logging_steps=10
    - evaluation_strategy="steps"
    - eval_steps=50
    - save_strategy="steps"
    - save_steps=100
    - save_total_limit=3 (keep only 3 checkpoints)
    - load_best_model_at_end=True
    
    Args:
        output_dir: Output directory
        learning_rate: Learning rate
        num_epochs: Number of epochs
        batch_size: Batch size per device
        use_fp16: Whether to use mixed precision
    
    Returns:
        TrainingArguments object
    """
    # TODO: Create comprehensive TrainingArguments
    training_args = None  # Replace with actual TrainingArguments
    
    return training_args


def training_time_estimate(num_examples, batch_size, num_epochs, seconds_per_batch=1.0):
    """
    Estimate training time.
    
    Formula: (num_examples / batch_size) * num_epochs * seconds_per_batch
    
    Args:
        num_examples: Number of training examples
        batch_size: Effective batch size
        num_epochs: Number of epochs
        seconds_per_batch: Time per batch (default: 1 second)
    
    Returns:
        dict: {"steps": int, "hours": float}
    """
    # TODO: Calculate training steps and estimated hours
    estimate = {
        "steps": 0,
        "hours": 0.0
    }
    
    return estimate


# ============================================================
# Tests - Don't modify below this line!
# ============================================================

def test_create_basic_training_args():
    """Test basic training arguments creation"""
    args = create_basic_training_args("./test_output")
    
    assert args is not None, "Should return TrainingArguments"
    assert isinstance(args, TrainingArguments), "Should be TrainingArguments instance"
    assert args.output_dir == "./test_output", "Output dir should be set"
    assert args.num_train_epochs == 3, "Should train for 3 epochs"
    assert args.per_device_train_batch_size == 4, "Train batch size should be 4"
    assert args.learning_rate == 2e-5, "Learning rate should be 2e-5"
    
    print("✓ Test 1 passed: Basic training arguments created!")


def test_choose_learning_rate():
    """Test learning rate selection"""
    # Test small model, full fine-tuning
    lr1 = choose_learning_rate("small", "full")
    assert 1e-5 <= lr1 <= 1e-4, f"Small model full FT should use 1e-5 to 1e-4, got {lr1}"
    
    # Test large model, full fine-tuning
    lr2 = choose_learning_rate("large", "full")
    assert 1e-6 <= lr2 <= 1e-5, f"Large model full FT should use lower LR, got {lr2}"
    
    # Test PEFT (higher learning rate)
    lr3 = choose_learning_rate("small", "peft")
    assert lr3 > lr1, "PEFT should use higher LR than full fine-tuning"
    
    print("✓ Test 2 passed: Learning rate selection logic is correct!")


def test_calculate_effective_batch_size():
    """Test effective batch size calculation"""
    # Simple case
    eff_bs1 = calculate_effective_batch_size(4, 2, 1)
    assert eff_bs1 == 8, f"4 * 2 * 1 should be 8, got {eff_bs1}"
    
    # With multiple GPUs
    eff_bs2 = calculate_effective_batch_size(4, 4, 2)
    assert eff_bs2 == 32, f"4 * 4 * 2 should be 32, got {eff_bs2}"
    
    print("✓ Test 3 passed: Effective batch size calculation works!")


def test_choose_batch_size():
    """Test batch size selection"""
    # Large GPU (80GB) with small model (2GB)
    bs1 = choose_batch_size(80, 2)
    assert bs1 >= 8, f"Should suggest large batch size, got {bs1}"
    assert bs1 in [1, 2, 4, 8, 16, 32], "Should be power of 2"
    
    # Small GPU (16GB) with large model (8GB)
    bs2 = choose_batch_size(16, 8)
    assert bs2 >= 1, f"Should suggest valid batch size, got {bs2}"
    assert bs2 <= bs1, "Smaller memory should suggest smaller batch"
    
    print("✓ Test 4 passed: Batch size selection logic is reasonable!")


def test_warmup_steps_calculation():
    """Test warmup steps calculation"""
    steps1 = warmup_steps_calculation(1000, 0.1)
    assert steps1 == 100, f"10% of 1000 should be 100, got {steps1}"
    
    steps2 = warmup_steps_calculation(500, 0.05)
    assert steps2 == 25, f"5% of 500 should be 25, got {steps2}"
    
    print("✓ Test 5 passed: Warmup steps calculation works!")


def test_create_advanced_training_args():
    """Test advanced training arguments"""
    args = create_advanced_training_args(
        output_dir="./advanced_output",
        learning_rate=1e-4,
        num_epochs=5,
        batch_size=8,
        use_fp16=True
    )
    
    assert args is not None, "Should return TrainingArguments"
    assert args.learning_rate == 1e-4, "Learning rate should be set"
    assert args.num_train_epochs == 5, "Epochs should be set"
    assert args.per_device_train_batch_size == 8, "Batch size should be set"
    assert args.fp16 == True, "FP16 should be enabled"
    assert args.warmup_ratio > 0, "Should have warmup"
    assert args.weight_decay > 0, "Should have weight decay"
    assert args.save_total_limit > 0, "Should limit saved checkpoints"
    
    print("✓ Test 6 passed: Advanced training arguments configured!")


def test_training_time_estimate():
    """Test training time estimation"""
    estimate = training_time_estimate(
        num_examples=10000,
        batch_size=10,
        num_epochs=3,
        seconds_per_batch=1.0
    )
    
    assert "steps" in estimate, "Should include steps"
    assert "hours" in estimate, "Should include hours"
    assert estimate["steps"] == 3000, f"Should be 3000 steps, got {estimate['steps']}"
    # 3000 steps * 1 second = 3000 seconds = 0.833 hours
    assert 0.8 <= estimate["hours"] <= 0.9, f"Should be ~0.83 hours, got {estimate['hours']}"
    
    print(f"✓ Test 7 passed: Training time estimation works!")
    print(f"  {estimate['steps']} steps ≈ {estimate['hours']:.2f} hours")


def run_all_tests():
    """Run all tests for this exercise"""
    print("\n" + "="*60)
    print("Testing Exercise 3: Training Arguments")
    print("="*60 + "\n")
    
    try:
        test_create_basic_training_args()
        test_choose_learning_rate()
        test_calculate_effective_batch_size()
        test_choose_batch_size()
        test_warmup_steps_calculation()
        test_create_advanced_training_args()
        test_training_time_estimate()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You can configure training!")
        print("Remove '# I AM NOT DONE' from the top to mark as complete.")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}\n")
        print("💡 Hint: Check the TrainingArguments documentation!")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        import traceback
        traceback.print_exc()
        exit(1)


if __name__ == "__main__":
    run_all_tests()

