#!/usr/bin/env python3
"""
Exercise 2: Instruction Formatting

I AM NOT DONE

Different models use different formats for instructions. Learning to format
data correctly is crucial for successful fine-tuning.

Common formats:
- Alpaca: "### Instruction:\n{instruction}\n\n### Response:\n{response}"
- ChatML: "<|im_start|>user\n{prompt}<|im_end|>\n<|im_start|>assistant\n{response}<|im_end|>"
- Llama-2: "[INST] {instruction} [/INST] {response}"

Your task: Implement various formatting functions.
"""


def format_alpaca_style(instruction, input_text, output):
    """
    Format data in Alpaca style.
    
    Format:
    ### Instruction:
    {instruction}
    
    ### Input:
    {input_text}
    
    ### Response:
    {output}
    
    (Skip the Input section if input_text is empty)
    
    Args:
        instruction: The instruction/task
        input_text: Optional input context
        output: Expected output
    
    Returns:
        str: Formatted string
    """
    # TODO: Format in Alpaca style
    formatted = "???"
    
    return formatted


def format_chat_style(messages):
    """
    Format data in chat/conversation style.
    
    Format each message as:
    <|im_start|>{role}
    {content}<|im_end|>
    
    Args:
        messages: List of dicts with 'role' and 'content'
                  e.g., [{"role": "user", "content": "Hello"}, 
                         {"role": "assistant", "content": "Hi!"}]
    
    Returns:
        str: Formatted conversation
    """
    # TODO: Format as chat conversation
    formatted = ""
    
    return formatted


def format_llama2_style(instruction, response):
    """
    Format data in Llama-2 style.
    
    Format:
    [INST] {instruction} [/INST] {response}
    
    Args:
        instruction: The instruction
        response: The response
    
    Returns:
        str: Formatted string
    """
    # TODO: Format in Llama-2 style
    formatted = "???"
    
    return formatted


def add_eos_token(text, eos_token="</s>"):
    """
    Add end-of-sequence token to text.
    
    This helps the model learn when to stop generating.
    
    Args:
        text: The text to add EOS to
        eos_token: The EOS token (default: "</s>")
    
    Returns:
        str: Text with EOS token
    """
    # TODO: Add EOS token if not already present
    if eos_token not in text:
        text = text  # Add EOS token
    
    return text


def create_prompt_template(template_style="alpaca"):
    """
    Create a reusable prompt template function.
    
    Args:
        template_style: One of "alpaca", "chat", "llama2"
    
    Returns:
        function: A function that formats data in the specified style
    """
    # TODO: Return the appropriate formatting function
    if template_style == "alpaca":
        return None  # Return the alpaca formatting function
    elif template_style == "chat":
        return None  # Return the chat formatting function
    elif template_style == "llama2":
        return None  # Return the llama2 formatting function
    else:
        raise ValueError(f"Unknown template style: {template_style}")


def batch_format_dataset(dataset, format_function):
    """
    Apply a formatting function to an entire dataset.
    
    Args:
        dataset: List of dicts with instruction data
        format_function: Function to format each example
    
    Returns:
        list: List of formatted strings
    """
    # TODO: Apply format_function to each example in dataset
    formatted_data = []
    
    return formatted_data


def why_formatting_matters():
    """
    Explain why proper formatting is crucial for fine-tuning.
    
    Return a list of at least 3 reasons.
    """
    # TODO: List reasons
    reasons = [
        "???",
        "???",
        "???",
    ]
    
    return reasons


# ============================================================
# Tests - Don't modify below this line!
# ============================================================

def test_format_alpaca_style():
    """Test Alpaca formatting"""
    # With input
    result1 = format_alpaca_style(
        "Summarize this text",
        "Artificial intelligence is transforming the world.",
        "AI is changing everything."
    )
    
    assert "???" not in result1, "Replace the ???"
    assert "### Instruction:" in result1, "Should have ### Instruction:"
    assert "### Input:" in result1, "Should have ### Input: when input is provided"
    assert "### Response:" in result1, "Should have ### Response:"
    assert "Summarize this text" in result1, "Should contain instruction"
    assert "AI is changing everything" in result1, "Should contain output"
    
    # Without input
    result2 = format_alpaca_style(
        "Say hello",
        "",
        "Hello!"
    )
    
    assert "### Input:" not in result2, "Should skip ### Input: when empty"
    assert "### Instruction:" in result2, "Should have instruction"
    assert "### Response:" in result2, "Should have response"
    
    print("✓ Test 1 passed: Alpaca formatting works!")


def test_format_chat_style():
    """Test chat formatting"""
    messages = [
        {"role": "user", "content": "What is AI?"},
        {"role": "assistant", "content": "AI is artificial intelligence."},
        {"role": "user", "content": "Thanks!"},
    ]
    
    result = format_chat_style(messages)
    
    assert "<|im_start|>" in result, "Should use <|im_start|> token"
    assert "<|im_end|>" in result, "Should use <|im_end|> token"
    assert "user" in result, "Should include user role"
    assert "assistant" in result, "Should include assistant role"
    assert "What is AI?" in result, "Should include message content"
    
    # Should have 3 message starts (one per message)
    assert result.count("<|im_start|>") == 3, "Should format all messages"
    
    print("✓ Test 2 passed: Chat formatting works!")


def test_format_llama2_style():
    """Test Llama-2 formatting"""
    result = format_llama2_style(
        "Explain quantum computing",
        "Quantum computing uses quantum mechanics..."
    )
    
    assert "???" not in result, "Replace the ???"
    assert "[INST]" in result, "Should have [INST] token"
    assert "[/INST]" in result, "Should have [/INST] token"
    assert "Explain quantum computing" in result, "Should include instruction"
    assert "Quantum computing" in result, "Should include response"
    
    print("✓ Test 3 passed: Llama-2 formatting works!")


def test_add_eos_token():
    """Test EOS token addition"""
    text1 = "Hello world"
    result1 = add_eos_token(text1, "</s>")
    
    assert "</s>" in result1, "Should add EOS token"
    assert result1.endswith("</s>"), "EOS should be at the end"
    
    # Should not duplicate
    result2 = add_eos_token(result1, "</s>")
    assert result2.count("</s>") == 1, "Should not duplicate EOS token"
    
    print("✓ Test 4 passed: EOS token addition works!")


def test_create_prompt_template():
    """Test prompt template creation"""
    # Test alpaca template
    alpaca_fn = create_prompt_template("alpaca")
    assert alpaca_fn is not None, "Should return a function"
    assert callable(alpaca_fn), "Should be callable"
    
    # Test chat template
    chat_fn = create_prompt_template("chat")
    assert chat_fn is not None, "Should return a function"
    
    # Test llama2 template
    llama_fn = create_prompt_template("llama2")
    assert llama_fn is not None, "Should return a function"
    
    print("✓ Test 5 passed: Prompt template creation works!")


def test_batch_format_dataset():
    """Test batch formatting"""
    dataset = [
        {"instruction": "Task 1", "input": "", "output": "Output 1"},
        {"instruction": "Task 2", "input": "", "output": "Output 2"},
        {"instruction": "Task 3", "input": "", "output": "Output 3"},
    ]
    
    # Simple format function for testing
    def simple_format(example):
        return f"{example['instruction']} -> {example['output']}"
    
    results = batch_format_dataset(dataset, simple_format)
    
    assert len(results) == 3, "Should format all examples"
    assert all(isinstance(r, str) for r in results), "All results should be strings"
    assert "Task 1 -> Output 1" in results[0], "Should apply format function"
    
    print("✓ Test 6 passed: Batch formatting works!")


def test_why_formatting_matters():
    """Test understanding of formatting importance"""
    reasons = why_formatting_matters()
    
    assert isinstance(reasons, list), "Should return a list"
    assert len(reasons) >= 3, "Should have at least 3 reasons"
    
    for reason in reasons:
        assert "???" not in reason, "Replace all ???"
        assert len(reason) > 10, f"Reason too short: {reason}"
    
    print("✓ Test 7 passed: Understanding of formatting importance!")


def run_all_tests():
    """Run all tests for this exercise"""
    print("\n" + "="*60)
    print("Testing Exercise 2: Instruction Formatting")
    print("="*60 + "\n")
    
    try:
        test_format_alpaca_style()
        test_format_chat_style()
        test_format_llama2_style()
        test_add_eos_token()
        test_create_prompt_template()
        test_batch_format_dataset()
        test_why_formatting_matters()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You can format instructions!")
        print("Remove '# I AM NOT DONE' from the top to mark as complete.")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}\n")
        print("💡 Hint: Pay attention to the exact format strings!")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        import traceback
        traceback.print_exc()
        exit(1)


if __name__ == "__main__":
    run_all_tests()

