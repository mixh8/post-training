#!/usr/bin/env python3
"""
Exercise 5: Loss Functions

I AM NOT DONE

Understanding loss functions is crucial for training language models.
The loss function tells the model what it should learn.

For language models:
- Cross-entropy loss: Standard for next-token prediction
- Perplexity: Measures how "surprised" the model is
- Masking: Only compute loss on certain tokens

Your task: Implement and understand loss calculations.
"""

import torch
import torch.nn.functional as F
import math


def cross_entropy_loss_simple(logits, targets):
    """
    Compute cross-entropy loss manually.
    
    Cross-entropy = -sum(target * log(prediction))
    
    For language models, this measures how well the model
    predicts the next token.
    
    Args:
        logits: Model predictions (batch_size, vocab_size)
        targets: True token IDs (batch_size,)
    
    Returns:
        torch.Tensor: Loss value
    
    Hint: Use F.cross_entropy(logits, targets)
    """
    # TODO: Compute cross-entropy loss
    loss = None  # Replace with cross-entropy calculation
    
    return loss


def perplexity_from_loss(loss):
    """
    Calculate perplexity from cross-entropy loss.
    
    Perplexity = exp(loss)
    
    Lower perplexity = better model
    - Perplexity of 1: Perfect predictions
    - Perplexity of vocab_size: Random guessing
    
    Args:
        loss: Cross-entropy loss value
    
    Returns:
        float: Perplexity
    """
    # TODO: Calculate perplexity
    ppl = 0.0  # Replace with calculation
    
    return ppl


def masked_loss(logits, labels, pad_token_id=-100):
    """
    Compute loss only on non-padded tokens.
    
    In instruction tuning, we often don't want to compute loss
    on the instruction part, only on the response.
    
    Tokens with label == pad_token_id are ignored.
    
    Args:
        logits: Model predictions (batch_size, seq_len, vocab_size)
        labels: True labels (batch_size, seq_len)
        pad_token_id: Token ID to ignore (default: -100)
    
    Returns:
        torch.Tensor: Masked loss
    
    Hint: F.cross_entropy has an ignore_index parameter
    """
    # TODO: Compute masked loss
    # Reshape logits and labels appropriately
    
    loss = None  # Replace with masked loss calculation
    
    return loss


def understand_loss_values():
    """
    Match loss values to their meanings.
    
    Return a dictionary:
    {
        "perfect_model": 0.0,  # Loss when model is perfect
        "random_model_1000_vocab": X,  # Loss when randomly guessing from 1000 tokens
        "good_model": Y,  # Loss for a well-trained model
        "overfitting": Z  # What happens to train loss when overfitting
    }
    
    Hints:
    - Random guessing: loss ≈ log(vocab_size)
    - Good models: loss around 2.0-3.0
    - Overfitting: train loss decreases, val loss increases
    """
    # TODO: Fill in the loss values
    return {
        "perfect_model": None,  # What's the loss when perfect?
        "random_model_1000_vocab": None,  # log(1000) ≈ 6.9
        "good_model": None,  # Typical good loss value
        "overfitting": "???"  # "decreases" or "increases" or "stays_same"
    }


def gradient_of_loss(logits, targets):
    """
    Compute gradients of loss with respect to logits.
    
    This demonstrates backpropagation.
    
    Args:
        logits: Model predictions requiring gradients
        targets: True targets
    
    Returns:
        torch.Tensor: Gradients with respect to logits
    
    Hint: 
    1. Compute loss with cross_entropy
    2. Call loss.backward()
    3. Return logits.grad
    """
    # TODO: Compute gradients
    logits.requires_grad = True
    
    # Compute loss
    loss = None  # Replace with loss calculation
    
    # Backward pass
    # Your code here
    
    return logits.grad


def why_mask_instruction_tokens():
    """
    Explain why we mask instruction tokens during training.
    
    Return a list of reasons (at least 2).
    """
    # TODO: Provide reasons
    reasons = [
        "???",
        "???",
    ]
    
    return reasons


def loss_vs_metrics():
    """
    Explain the difference between loss and evaluation metrics.
    
    Return a dictionary:
    {
        "loss_purpose": "what loss is for",
        "metrics_purpose": "what metrics are for",
        "example_metric": "name a metric besides loss"
    }
    """
    # TODO: Fill in the differences
    return {
        "loss_purpose": "???",
        "metrics_purpose": "???",
        "example_metric": "???"
    }


# ============================================================
# Tests - Don't modify below this line!
# ============================================================

def test_cross_entropy_loss_simple():
    """Test cross-entropy loss calculation"""
    # Create fake predictions
    logits = torch.randn(4, 100)  # 4 examples, 100 vocab size
    targets = torch.randint(0, 100, (4,))  # 4 target token IDs
    
    loss = cross_entropy_loss_simple(logits, targets)
    
    assert loss is not None, "Loss should not be None"
    assert isinstance(loss, torch.Tensor), "Loss should be a tensor"
    assert loss.item() > 0, "Loss should be positive"
    assert 0 < loss.item() < 10, f"Loss seems unreasonable: {loss.item()}"
    
    print(f"✓ Test 1 passed: Cross-entropy loss computed! Loss: {loss.item():.4f}")


def test_perplexity_from_loss():
    """Test perplexity calculation"""
    loss = 2.3  # Good model
    ppl = perplexity_from_loss(loss)
    
    assert ppl > 0, "Perplexity should be positive"
    assert abs(ppl - math.exp(2.3)) < 0.01, f"Perplexity should be exp(loss), got {ppl}"
    
    # Test that lower loss = lower perplexity
    low_loss = 1.0
    high_loss = 5.0
    assert perplexity_from_loss(low_loss) < perplexity_from_loss(high_loss), \
        "Lower loss should give lower perplexity"
    
    print(f"✓ Test 2 passed: Perplexity calculation correct! Loss {loss} → PPL {ppl:.2f}")


def test_masked_loss():
    """Test masked loss computation"""
    batch_size, seq_len, vocab_size = 2, 10, 100
    
    logits = torch.randn(batch_size, seq_len, vocab_size)
    labels = torch.randint(0, 100, (batch_size, seq_len))
    
    # Mask some tokens
    labels[:, :5] = -100  # Mask first 5 tokens
    
    loss = masked_loss(logits, labels, pad_token_id=-100)
    
    assert loss is not None, "Loss should not be None"
    assert loss.item() > 0, "Loss should be positive"
    
    print(f"✓ Test 3 passed: Masked loss computed! Loss: {loss.item():.4f}")


def test_understand_loss_values():
    """Test understanding of loss values"""
    values = understand_loss_values()
    
    assert values["perfect_model"] is not None, "Fill in perfect model loss"
    assert values["perfect_model"] == 0.0, "Perfect model has loss of 0"
    
    assert values["random_model_1000_vocab"] is not None, "Fill in random model loss"
    assert 6.5 < values["random_model_1000_vocab"] < 7.5, \
        f"Random model with 1000 vocab should have loss ≈ 6.9, got {values['random_model_1000_vocab']}"
    
    assert values["good_model"] is not None, "Fill in good model loss"
    assert 1.0 < values["good_model"] < 4.0, \
        f"Good model should have loss 2-3, got {values['good_model']}"
    
    assert values["overfitting"] == "decreases", \
        "Train loss DECREASES when overfitting (while val loss increases)"
    
    print("✓ Test 4 passed: Understanding of loss values is correct!")


def test_gradient_of_loss():
    """Test gradient computation"""
    logits = torch.randn(2, 10, requires_grad=True)
    targets = torch.randint(0, 10, (2,))
    
    grads = gradient_of_loss(logits, targets)
    
    assert grads is not None, "Gradients should not be None"
    assert isinstance(grads, torch.Tensor), "Gradients should be a tensor"
    assert grads.shape == logits.shape, "Gradients should match logits shape"
    
    print("✓ Test 5 passed: Gradient computation works!")


def test_why_mask_instruction_tokens():
    """Test understanding of masking"""
    reasons = why_mask_instruction_tokens()
    
    assert len(reasons) >= 2, "Provide at least 2 reasons"
    
    for reason in reasons:
        assert "???" not in reason, "Replace all ???"
        assert len(reason) > 10, f"Reason too short: {reason}"
    
    # Check for key concepts
    all_text = " ".join(reasons).lower()
    key_concepts = ["response", "output", "generate", "instruct", "learn", "focus"]
    assert any(c in all_text for c in key_concepts), \
        "Should mention focusing on response/output generation"
    
    print("✓ Test 6 passed: Understanding of masking rationale!")


def test_loss_vs_metrics():
    """Test understanding of loss vs metrics"""
    diff = loss_vs_metrics()
    
    assert "???" not in str(diff.values()), "Replace all ???"
    
    # Loss is for training/optimization
    assert any(word in diff["loss_purpose"].lower() for word in ["train", "optim", "learn", "gradient"]), \
        "Loss purpose should mention training/optimization"
    
    # Metrics are for evaluation
    assert any(word in diff["metrics_purpose"].lower() for word in ["evaluat", "assess", "measur", "quality"]), \
        "Metrics purpose should mention evaluation"
    
    # Should provide example metric
    assert len(diff["example_metric"]) > 2, "Provide an example metric"
    
    print("✓ Test 7 passed: Understanding of loss vs metrics!")


def run_all_tests():
    """Run all tests for this exercise"""
    print("\n" + "="*60)
    print("Testing Exercise 5: Loss Functions")
    print("="*60 + "\n")
    
    try:
        test_cross_entropy_loss_simple()
        test_perplexity_from_loss()
        test_masked_loss()
        test_understand_loss_values()
        test_gradient_of_loss()
        test_why_mask_instruction_tokens()
        test_loss_vs_metrics()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You understand loss functions!")
        print("Remove '# I AM NOT DONE' from the top to mark as complete.")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}\n")
        print("💡 Hint: Loss = -log(probability of correct token)")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        import traceback
        traceback.print_exc()
        exit(1)


if __name__ == "__main__":
    run_all_tests()

