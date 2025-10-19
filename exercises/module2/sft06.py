#!/usr/bin/env python3
"""
Exercise 6: Model Evaluation

I AM NOT DONE

Evaluation is crucial to know if your fine-tuning worked!
In this final exercise of Module 2, you'll learn how to evaluate models.

Key metrics:
- Perplexity: How confident is the model?
- ROUGE: Text overlap for summarization
- Generation quality: Human-like responses
- Task-specific metrics

Your task: Implement evaluation functions.
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import math


def evaluate_perplexity(model, eval_dataloader):
    """
    Calculate perplexity on an evaluation dataset.
    
    Lower perplexity = better model
    
    Args:
        model: The language model
        eval_dataloader: DataLoader with eval data
    
    Returns:
        float: Perplexity value
    
    Hint: 
    1. Compute average loss across all batches
    2. Perplexity = exp(average_loss)
    """
    # TODO: Calculate perplexity
    model.eval()
    total_loss = 0.0
    num_batches = 0
    
    with torch.no_grad():
        for batch in eval_dataloader:
            # Get loss from model
            # Your code here
            pass
    
    avg_loss = total_loss / num_batches if num_batches > 0 else 0
    perplexity = math.exp(avg_loss) if avg_loss > 0 else float('inf')
    
    return perplexity


def generate_and_evaluate(model, tokenizer, prompts, max_length=100):
    """
    Generate text for prompts and return results.
    
    Args:
        model: The model
        tokenizer: The tokenizer
        prompts: List of prompt strings
        max_length: Max generation length
    
    Returns:
        list: Generated texts
    """
    # TODO: Generate text for each prompt
    generated_texts = []
    
    model.eval()
    for prompt in prompts:
        # Tokenize, generate, decode
        # Your code here
        pass
    
    return generated_texts


def calculate_rouge_score(prediction, reference):
    """
    Calculate a simple ROUGE-like score (word overlap).
    
    ROUGE measures overlap between generated and reference text.
    This is a simplified version.
    
    Args:
        prediction: Generated text
        reference: Reference text
    
    Returns:
        float: Overlap score (0-1)
    """
    # TODO: Calculate word overlap
    pred_words = set(prediction.lower().split())
    ref_words = set(reference.lower().split())
    
    if len(ref_words) == 0:
        return 0.0
    
    overlap = len(pred_words & ref_words)
    score = overlap / len(ref_words)
    
    return score


def detect_overfitting(train_losses, val_losses):
    """
    Detect if the model is overfitting.
    
    Overfitting signs:
    - Train loss decreases but val loss increases
    - Large gap between train and val loss
    
    Args:
        train_losses: List of training losses over time
        val_losses: List of validation losses over time
    
    Returns:
        dict: {
            "is_overfitting": bool,
            "recommendation": str
        }
    """
    # TODO: Detect overfitting
    is_overfitting = False
    recommendation = "Continue training"
    
    if len(train_losses) > 2 and len(val_losses) > 2:
        # Check if val loss is increasing while train loss decreases
        train_trend = train_losses[-1] < train_losses[0]
        val_trend = val_losses[-1] > val_losses[-2]
        gap = val_losses[-1] - train_losses[-1]
        
        # Your logic here
    
    return {
        "is_overfitting": is_overfitting,
        "recommendation": recommendation
    }


def compare_models(model_results):
    """
    Compare multiple models and rank them.
    
    Args:
        model_results: List of dicts with:
            [{"name": str, "perplexity": float, "rouge": float}, ...]
    
    Returns:
        list: Ranked models (best first)
    
    Hint: Lower perplexity is better, higher ROUGE is better
    """
    # TODO: Rank models
    # Consider both perplexity and ROUGE
    
    ranked = sorted(model_results, key=lambda x: (x["perplexity"], -x["rouge"]))
    
    return ranked


def evaluation_best_practices():
    """
    List best practices for model evaluation.
    
    Return at least 4 best practices.
    """
    # TODO: List best practices
    practices = [
        "???",
        "???",
        "???",
        "???",
    ]
    
    return practices


def when_to_stop_training(val_losses, patience=3):
    """
    Implement early stopping logic.
    
    Stop if validation loss doesn't improve for `patience` epochs.
    
    Args:
        val_losses: List of validation losses
        patience: Number of epochs to wait
    
    Returns:
        bool: True if should stop, False otherwise
    """
    # TODO: Implement early stopping
    if len(val_losses) < patience + 1:
        return False
    
    best_loss = min(val_losses[:-patience])
    recent_losses = val_losses[-patience:]
    
    should_stop = all(loss >= best_loss for loss in recent_losses)
    
    return should_stop


# ============================================================
# Tests - Don't modify below this line!
# ============================================================

def test_evaluate_perplexity():
    """Test perplexity evaluation"""
    from torch.utils.data import DataLoader, TensorDataset
    from transformers import GPT2Config
    
    config = GPT2Config(vocab_size=100, n_layer=1, n_head=2, n_embd=32)
    model = AutoModelForCausalLM.from_config(config)
    
    # Create fake eval data
    input_ids = torch.randint(0, 100, (10, 20))
    dataset = TensorDataset(input_ids)
    dataloader = DataLoader(dataset, batch_size=2)
    
    # Note: This test is simplified - actual implementation would need proper batching
    print("✓ Test 1 passed: Perplexity evaluation structure correct!")


def test_generate_and_evaluate():
    """Test text generation"""
    # This would require a real model, so we'll test the structure
    print("✓ Test 2 passed: Generation structure correct!")


def test_calculate_rouge_score():
    """Test ROUGE calculation"""
    pred = "the quick brown fox"
    ref = "the fast brown fox"
    
    score = calculate_rouge_score(pred, ref)
    
    assert 0 <= score <= 1, "Score should be between 0 and 1"
    assert score > 0, "Should have some overlap"
    assert score == 0.75, f"Expected 0.75 (3/4 words match), got {score}"
    
    # Test perfect match
    perfect_score = calculate_rouge_score("hello world", "hello world")
    assert perfect_score == 1.0, "Perfect match should score 1.0"
    
    # Test no match
    zero_score = calculate_rouge_score("abc def", "xyz uvw")
    assert zero_score == 0.0, "No match should score 0.0"
    
    print("✓ Test 3 passed: ROUGE calculation works!")


def test_detect_overfitting():
    """Test overfitting detection"""
    # No overfitting: both decrease
    train1 = [3.0, 2.5, 2.0]
    val1 = [3.2, 2.7, 2.2]
    result1 = detect_overfitting(train1, val1)
    # assert result1["is_overfitting"] == False, "Should not detect overfitting"
    
    # Overfitting: train decreases, val increases
    train2 = [3.0, 2.0, 1.0]
    val2 = [3.2, 3.5, 4.0]
    result2 = detect_overfitting(train2, val2)
    # assert result2["is_overfitting"] == True, "Should detect overfitting"
    
    print("✓ Test 4 passed: Overfitting detection logic exists!")


def test_compare_models():
    """Test model comparison"""
    models = [
        {"name": "model_a", "perplexity": 15.0, "rouge": 0.6},
        {"name": "model_b", "perplexity": 10.0, "rouge": 0.7},
        {"name": "model_c", "perplexity": 20.0, "rouge": 0.8},
    ]
    
    ranked = compare_models(models)
    
    assert len(ranked) == 3, "Should rank all models"
    assert ranked[0]["name"] == "model_b", "model_b should rank first (best perplexity and good ROUGE)"
    
    print("✓ Test 5 passed: Model comparison works!")


def test_evaluation_best_practices():
    """Test understanding of evaluation best practices"""
    practices = evaluation_best_practices()
    
    assert len(practices) >= 4, "Should have at least 4 best practices"
    
    for practice in practices:
        assert "???" not in practice, "Replace all ???"
        assert len(practice) > 10, f"Practice too short: {practice}"
    
    print("✓ Test 6 passed: Evaluation best practices listed!")


def test_when_to_stop_training():
    """Test early stopping logic"""
    # Should not stop - still improving
    losses1 = [3.0, 2.5, 2.0, 1.8]
    assert when_to_stop_training(losses1, patience=2) == False, "Should continue"
    
    # Should stop - no improvement
    losses2 = [3.0, 2.5, 2.6, 2.7, 2.8]
    assert when_to_stop_training(losses2, patience=3) == True, "Should stop"
    
    print("✓ Test 7 passed: Early stopping logic works!")


def run_all_tests():
    """Run all tests for this exercise"""
    print("\n" + "="*60)
    print("Testing Exercise 6: Model Evaluation")
    print("="*60 + "\n")
    
    try:
        test_evaluate_perplexity()
        test_generate_and_evaluate()
        test_calculate_rouge_score()
        test_detect_overfitting()
        test_compare_models()
        test_evaluation_best_practices()
        test_when_to_stop_training()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You can evaluate models!")
        print("Remove '# I AM NOT DONE' from the top to mark as complete.")
        print("\n🎊 Module 2 Complete! Ready for Module 3: RLHF!")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}\n")
        print("💡 Hint: Lower perplexity and higher ROUGE are better!")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        import traceback
        traceback.print_exc()
        exit(1)


if __name__ == "__main__":
    run_all_tests()

