#!/usr/bin/env python3
"""
Exercise 1: What is Post-Training?

I AM NOT DONE

Welcome to the first exercise! In this exercise, you'll demonstrate your
understanding of what post-training is and why it matters.

Post-training is the process of adapting a pre-trained language model to 
follow instructions, align with human values, and behave in helpful ways.

Your task: Complete the functions below to show your understanding.
"""

def what_is_post_training():
    """
    Return a brief description of what post-training is.
    
    The description should mention 'alignment' or 'instructions'.
    """
    # TODO: Replace the question marks with a proper description
    return "???"


def why_post_training_matters():
    """
    Return a list of reasons why post-training is important.
    
    Should return a list of at least 3 strings.
    """
    # TODO: Fill in at least 3 reasons
    reasons = [
        "???",  # Reason 1
        "???",  # Reason 2
        "???",  # Reason 3
    ]
    return reasons


def post_training_vs_prompting():
    """
    Post-training modifies the model's weights to change its behavior.
    Prompting provides instructions at inference time.
    
    Return True if post-training changes model weights, False otherwise.
    """
    # TODO: Return the correct boolean value
    return None  # Change this!


def main_post_training_techniques():
    """
    Return a dictionary mapping technique names to their descriptions.
    
    The dict should include at least: 'SFT', 'RLHF', 'DPO'
    """
    # TODO: Fill in the techniques
    techniques = {
        "SFT": "???",
        "RLHF": "???",
        "DPO": "???",
    }
    return techniques


# ============================================================
# Tests - Don't modify below this line!
# ============================================================

def test_what_is_post_training():
    """Test that post-training definition is correct"""
    description = what_is_post_training()
    assert isinstance(description, str), "Should return a string"
    assert len(description) > 20, "Description is too short"
    assert "???" not in description, "You need to replace the ???"
    
    # Check that it mentions key concepts
    description_lower = description.lower()
    has_alignment = "align" in description_lower
    has_instructions = "instruct" in description_lower
    has_helpful = "helpful" in description_lower
    
    assert has_alignment or has_instructions or has_helpful, \
        "Description should mention alignment, instructions, or helpful behavior"
    
    print("✓ Test 1 passed: Post-training definition is correct!")


def test_why_post_training_matters():
    """Test reasons for post-training"""
    reasons = why_post_training_matters()
    assert isinstance(reasons, list), "Should return a list"
    assert len(reasons) >= 3, "Should have at least 3 reasons"
    
    for reason in reasons:
        assert isinstance(reason, str), "Each reason should be a string"
        assert len(reason) > 10, f"Reason too short: {reason}"
        assert "???" not in reason, f"You need to replace the ??? in: {reason}"
    
    print("✓ Test 2 passed: Reasons for post-training are valid!")


def test_post_training_vs_prompting():
    """Test understanding of weight modification"""
    result = post_training_vs_prompting()
    assert isinstance(result, bool), "Should return a boolean (True or False)"
    assert result is True, "Post-training DOES change model weights!"
    
    print("✓ Test 3 passed: Correctly identified that post-training modifies weights!")


def test_main_post_training_techniques():
    """Test knowledge of main techniques"""
    techniques = main_post_training_techniques()
    assert isinstance(techniques, dict), "Should return a dictionary"
    
    required_keys = {"SFT", "RLHF", "DPO"}
    assert required_keys.issubset(techniques.keys()), \
        f"Dictionary must include: {required_keys}"
    
    for key, value in techniques.items():
        assert isinstance(value, str), f"Value for {key} should be a string"
        assert len(value) > 10, f"Description for {key} is too short"
        assert "???" not in value, f"You need to replace the ??? for {key}"
    
    print("✓ Test 4 passed: Post-training techniques identified correctly!")


def run_all_tests():
    """Run all tests for this exercise"""
    print("\n" + "="*60)
    print("Testing Exercise 1: What is Post-Training?")
    print("="*60 + "\n")
    
    try:
        test_what_is_post_training()
        test_why_post_training_matters()
        test_post_training_vs_prompting()
        test_main_post_training_techniques()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! Great job!")
        print("Remove '# I AM NOT DONE' from the top to mark as complete.")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}\n")
        print("💡 Hint: Read the function docstrings carefully!")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        exit(1)


if __name__ == "__main__":
    run_all_tests()

