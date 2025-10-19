#!/usr/bin/env python3
"""
Exercise 5: Tokenization Basics

I AM NOT DONE

In this exercise, you'll learn about tokenization - how text is converted
to numbers that language models can process.

Understanding tokenization is crucial for post-training because:
- It affects how models see and process text
- Token limits impact context windows
- Special tokens are used for formatting instructions

Your task: Complete the functions to demonstrate tokenization concepts.
"""

from transformers import AutoTokenizer


def load_tokenizer(model_name="gpt2"):
    """
    Load a tokenizer.
    
    Returns:
        tokenizer object
    """
    # TODO: Load the tokenizer
    tokenizer = None  # Replace with actual loading
    
    return tokenizer


def tokenize_text(tokenizer, text):
    """
    Tokenize text and return the token IDs.
    
    Args:
        tokenizer: The tokenizer
        text: String to tokenize
    
    Returns:
        list: List of token IDs
    
    Hint: Use tokenizer.encode()
    """
    # TODO: Encode the text to token IDs
    token_ids = None  # Replace with tokenization
    
    return token_ids


def detokenize_ids(tokenizer, token_ids):
    """
    Convert token IDs back to text.
    
    Args:
        tokenizer: The tokenizer
        token_ids: List of token IDs
    
    Returns:
        str: Decoded text
    
    Hint: Use tokenizer.decode()
    """
    # TODO: Decode token IDs to text
    text = None  # Replace with decoding
    
    return text


def count_tokens(tokenizer, text):
    """
    Count how many tokens a text contains.
    
    Args:
        tokenizer: The tokenizer
        text: String to count tokens for
    
    Returns:
        int: Number of tokens
    
    Hint: Tokenize and count the length
    """
    # TODO: Count tokens
    count = 0  # Replace with actual count
    
    return count


def tokenization_comparison(tokenizer):
    """
    Compare tokenization of different texts.
    
    Return a dictionary showing:
    {
        "short_text": {"text": "Hi", "token_count": X},
        "long_word": {"text": "antidisestablishmentarianism", "token_count": Y},
        "spaces": {"text": "a b c", "token_count": Z},
    }
    
    This demonstrates that tokenization is not always 1-to-1 with words!
    """
    # TODO: Tokenize each text and count tokens
    examples = {
        "short_text": {
            "text": "Hi",
            "token_count": None,  # Fill this in
        },
        "long_word": {
            "text": "antidisestablishmentarianism",
            "token_count": None,  # Fill this in
        },
        "spaces": {
            "text": "a b c",
            "token_count": None,  # Fill this in
        },
    }
    
    # Your code here to fill in token_count for each
    
    return examples


def special_tokens_info(tokenizer):
    """
    Get information about special tokens in the tokenizer.
    
    Return a dictionary with:
    {
        "bos_token": beginning of sequence token (or None),
        "eos_token": end of sequence token (or None),
        "pad_token": padding token (or None),
        "vocab_size": size of vocabulary
    }
    
    Hint: Tokenizers have attributes like tokenizer.bos_token, tokenizer.eos_token, etc.
    """
    # TODO: Extract special token information
    info = {
        "bos_token": None,  # Get from tokenizer
        "eos_token": None,  # Get from tokenizer
        "pad_token": None,  # Get from tokenizer
        "vocab_size": None,  # Get from tokenizer
    }
    
    return info


def why_tokenization_matters():
    """
    Return a list of reasons why understanding tokenization matters for post-training.
    
    Should include at least 3 reasons.
    """
    # TODO: List reasons (think about context limits, special tokens, etc.)
    reasons = [
        "???",
        "???",
        "???",
    ]
    
    return reasons


# ============================================================
# Tests - Don't modify below this line!
# ============================================================

def test_load_tokenizer():
    """Test tokenizer loading"""
    tokenizer = load_tokenizer()
    
    assert tokenizer is not None, "Tokenizer should not be None"
    assert hasattr(tokenizer, 'encode'), "Tokenizer should have 'encode' method"
    assert hasattr(tokenizer, 'decode'), "Tokenizer should have 'decode' method"
    
    print("✓ Test 1 passed: Tokenizer loaded successfully!")
    return tokenizer


def test_tokenize_text(tokenizer):
    """Test tokenization"""
    text = "Hello, world!"
    token_ids = tokenize_text(tokenizer, text)
    
    assert token_ids is not None, "Token IDs should not be None"
    assert isinstance(token_ids, list), "Token IDs should be a list"
    assert len(token_ids) > 0, "Should have at least one token"
    assert all(isinstance(tid, int) for tid in token_ids), "All token IDs should be integers"
    
    print(f"✓ Test 2 passed: Tokenization works! '{text}' → {token_ids}")


def test_detokenize_ids(tokenizer):
    """Test detokenization"""
    original = "Hello, world!"
    token_ids = tokenize_text(tokenizer, original)
    decoded = detokenize_ids(tokenizer, token_ids)
    
    assert decoded is not None, "Decoded text should not be None"
    assert isinstance(decoded, str), "Decoded text should be a string"
    assert original in decoded or original.strip() in decoded, \
        f"Decoded text should contain original. Got: {decoded}"
    
    print(f"✓ Test 3 passed: Detokenization works! {token_ids} → '{decoded}'")


def test_count_tokens(tokenizer):
    """Test token counting"""
    text = "The quick brown fox"
    count = count_tokens(tokenizer, text)
    
    assert count > 0, "Token count should be positive"
    assert isinstance(count, int), "Token count should be an integer"
    # This text should tokenize to roughly 4-5 tokens
    assert 3 <= count <= 10, f"Expected ~4 tokens, got {count}"
    
    print(f"✓ Test 4 passed: Token counting works! '{text}' has {count} tokens")


def test_tokenization_comparison(tokenizer):
    """Test tokenization comparison"""
    examples = tokenization_comparison(tokenizer)
    
    assert "short_text" in examples, "Should have 'short_text' example"
    assert "long_word" in examples, "Should have 'long_word' example"
    assert "spaces" in examples, "Should have 'spaces' example"
    
    for key, example in examples.items():
        assert example["token_count"] is not None, f"Fill in token_count for {key}"
        assert example["token_count"] > 0, f"Token count should be positive for {key}"
    
    # Long word should tokenize to multiple tokens
    assert examples["long_word"]["token_count"] > 1, \
        "Long words usually split into multiple tokens"
    
    print("✓ Test 5 passed: Tokenization comparison complete!")
    print(f"  'Hi' → {examples['short_text']['token_count']} tokens")
    print(f"  'antidisestablishmentarianism' → {examples['long_word']['token_count']} tokens")
    print(f"  'a b c' → {examples['spaces']['token_count']} tokens")


def test_special_tokens_info(tokenizer):
    """Test special token extraction"""
    info = special_tokens_info(tokenizer)
    
    assert "vocab_size" in info, "Should include vocab_size"
    assert info["vocab_size"] is not None, "Fill in vocab_size"
    assert info["vocab_size"] > 1000, "Vocabulary should have many tokens"
    
    # GPT-2 has vocab size of 50257
    assert 40000 < info["vocab_size"] < 100000, \
        f"GPT-2 vocab should be ~50k, got {info['vocab_size']}"
    
    print(f"✓ Test 6 passed: Special tokens info extracted!")
    print(f"  Vocab size: {info['vocab_size']:,}")
    print(f"  EOS token: {info['eos_token']}")
    print(f"  BOS token: {info['bos_token']}")
    print(f"  PAD token: {info['pad_token']}")


def test_why_tokenization_matters():
    """Test understanding of tokenization importance"""
    reasons = why_tokenization_matters()
    
    assert isinstance(reasons, list), "Should return a list"
    assert len(reasons) >= 3, "Should have at least 3 reasons"
    
    for reason in reasons:
        assert isinstance(reason, str), "Each reason should be a string"
        assert len(reason) > 10, f"Reason too short: {reason}"
        assert "???" not in reason, f"Replace ??? in: {reason}"
    
    print("✓ Test 7 passed: Understanding of tokenization importance!")


def run_all_tests():
    """Run all tests for this exercise"""
    print("\n" + "="*60)
    print("Testing Exercise 5: Tokenization Basics")
    print("="*60 + "\n")
    
    try:
        tokenizer = test_load_tokenizer()
        test_tokenize_text(tokenizer)
        test_detokenize_ids(tokenizer)
        test_count_tokens(tokenizer)
        test_tokenization_comparison(tokenizer)
        test_special_tokens_info(tokenizer)
        test_why_tokenization_matters()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You understand tokenization!")
        print("Remove '# I AM NOT DONE' from the top to mark as complete.")
        print("\n🎊 Module 1 Complete! Ready for Module 2: Fine-Tuning!")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}\n")
        print("💡 Hint: Check tokenizer methods: encode(), decode(), vocab_size")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        import traceback
        traceback.print_exc()
        exit(1)


if __name__ == "__main__":
    run_all_tests()

