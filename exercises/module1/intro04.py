#!/usr/bin/env python3
"""
Exercise 4: Loading Models

I AM NOT DONE

In this exercise, you'll get hands-on experience loading and using
pre-trained models with the HuggingFace transformers library.

This is your first coding exercise! You'll work with actual models.

Your task: Complete the functions to load and use a small language model.
"""

from transformers import AutoModelForCausalLM, AutoTokenizer
import torch


def load_model_and_tokenizer(model_name="gpt2"):
    """
    Load a pre-trained model and its tokenizer.
    
    Args:
        model_name: Name of the model to load (default: "gpt2")
    
    Returns:
        tuple: (model, tokenizer)
    
    Hint: Use AutoModelForCausalLM and AutoTokenizer from transformers
    """
    # TODO: Load the model and tokenizer
    # Use AutoModelForCausalLM.from_pretrained() and AutoTokenizer.from_pretrained()
    
    model = None  # Replace with actual model loading
    tokenizer = None  # Replace with actual tokenizer loading
    
    return model, tokenizer


def generate_text(model, tokenizer, prompt, max_length=50):
    """
    Generate text from a prompt using the model.
    
    Args:
        model: The language model
        tokenizer: The tokenizer
        prompt: Text prompt to continue
        max_length: Maximum length of generated text
    
    Returns:
        str: Generated text
    
    Hint: 
    1. Tokenize the prompt with tokenizer(prompt, return_tensors="pt")
    2. Generate with model.generate()
    3. Decode with tokenizer.decode()
    """
    # TODO: Implement text generation
    
    # Step 1: Tokenize the input prompt
    inputs = None  # Replace with tokenization
    
    # Step 2: Generate tokens
    with torch.no_grad():
        outputs = None  # Replace with model.generate()
    
    # Step 3: Decode the generated tokens to text
    generated_text = None  # Replace with decoding
    
    return generated_text


def count_parameters(model):
    """
    Count the number of trainable parameters in a model.
    
    Args:
        model: The PyTorch model
    
    Returns:
        int: Number of trainable parameters
    
    Hint: Iterate over model.parameters() and count those with requires_grad=True
    """
    # TODO: Count trainable parameters
    count = 0
    
    # Your code here
    
    return count


def get_model_size_mb(model):
    """
    Estimate the model size in megabytes.
    
    Args:
        model: The PyTorch model
    
    Returns:
        float: Approximate size in MB
    
    Hint: Each parameter is typically 4 bytes (float32)
    """
    # TODO: Calculate model size
    # Get parameter count and multiply by 4 bytes, then convert to MB
    
    num_params = count_parameters(model)
    size_mb = 0  # Calculate this!
    
    return size_mb


def model_device(model):
    """
    Check which device the model is on (CPU or CUDA).
    
    Args:
        model: The PyTorch model
    
    Returns:
        str: "cuda" or "cpu"
    
    Hint: Check next(model.parameters()).device
    """
    # TODO: Get the device
    device = None  # Get the device from model parameters
    
    return str(device).split(':')[0] if device else "cpu"


# ============================================================
# Tests - Don't modify below this line!
# ============================================================

def test_load_model_and_tokenizer():
    """Test model and tokenizer loading"""
    print("Loading model and tokenizer (this may take a moment)...")
    
    model, tokenizer = load_model_and_tokenizer("gpt2")
    
    assert model is not None, "Model should not be None"
    assert tokenizer is not None, "Tokenizer should not be None"
    
    # Check types
    assert hasattr(model, 'generate'), "Model should have a 'generate' method"
    assert hasattr(tokenizer, 'encode'), "Tokenizer should have an 'encode' method"
    assert hasattr(tokenizer, 'decode'), "Tokenizer should have a 'decode' method"
    
    print("✓ Test 1 passed: Model and tokenizer loaded successfully!")
    return model, tokenizer


def test_generate_text(model, tokenizer):
    """Test text generation"""
    prompt = "The future of artificial intelligence is"
    
    generated = generate_text(model, tokenizer, prompt, max_length=30)
    
    assert generated is not None, "Generated text should not be None"
    assert isinstance(generated, str), "Generated text should be a string"
    assert len(generated) > len(prompt), "Generated text should be longer than prompt"
    assert prompt in generated or prompt.strip() in generated, \
        "Generated text should contain the original prompt"
    
    print(f"✓ Test 2 passed: Text generation works!")
    print(f"  Generated: {generated[:100]}...")


def test_count_parameters(model):
    """Test parameter counting"""
    count = count_parameters(model)
    
    assert count > 0, "Parameter count should be positive"
    assert isinstance(count, int), "Parameter count should be an integer"
    
    # GPT-2 has about 124M parameters
    assert 100_000_000 < count < 200_000_000, \
        f"GPT-2 should have ~124M parameters, got {count:,}"
    
    print(f"✓ Test 3 passed: Parameter count is correct! ({count:,} parameters)")


def test_get_model_size_mb(model):
    """Test model size calculation"""
    size = get_model_size_mb(model)
    
    assert size > 0, "Model size should be positive"
    assert isinstance(size, (int, float)), "Size should be a number"
    
    # GPT-2 should be around 500 MB in float32
    assert 400 < size < 600, \
        f"GPT-2 should be ~500 MB, got {size:.1f} MB"
    
    print(f"✓ Test 4 passed: Model size calculated correctly! ({size:.1f} MB)")


def test_model_device(model):
    """Test device detection"""
    device = model_device(model)
    
    assert device in ["cpu", "cuda"], f"Device should be 'cpu' or 'cuda', got {device}"
    print(f"✓ Test 5 passed: Model device detected! (running on {device})")


def run_all_tests():
    """Run all tests for this exercise"""
    print("\n" + "="*60)
    print("Testing Exercise 4: Loading Models")
    print("="*60 + "\n")
    
    try:
        # Test 1: Load model
        model, tokenizer = test_load_model_and_tokenizer()
        
        # Test 2: Generate text
        test_generate_text(model, tokenizer)
        
        # Test 3: Count parameters
        test_count_parameters(model)
        
        # Test 4: Model size
        test_get_model_size_mb(model)
        
        # Test 5: Device
        test_model_device(model)
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You can load and use models!")
        print("Remove '# I AM NOT DONE' from the top to mark as complete.")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}\n")
        print("💡 Hint: Check the HuggingFace transformers documentation!")
        print("   https://huggingface.co/docs/transformers/")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        import traceback
        traceback.print_exc()
        exit(1)


if __name__ == "__main__":
    run_all_tests()

