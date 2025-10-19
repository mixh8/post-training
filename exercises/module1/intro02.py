#!/usr/bin/env python3
"""
Exercise 2: Pre-training vs Post-training

I AM NOT DONE

In this exercise, you'll learn the key differences between pre-training
and post-training phases of language model development.

Pre-training: Large-scale training on web text to learn language patterns
Post-training: Fine-tuning on specific tasks to align with human preferences

Your task: Complete the comparison functions below.
"""

def pretraining_objective():
    """
    What is the main objective of pre-training?
    
    Return one of:
    - "next_token_prediction"
    - "instruction_following"
    - "conversation"
    - "preference_optimization"
    """
    # TODO: Choose the correct objective
    return "???"


def pretraining_data_size():
    """
    Pre-training typically uses how much data compared to post-training?
    
    Return one of: "much_less", "similar", "much_more"
    """
    # TODO: Choose the correct answer
    return "???"


def post_training_focuses_on():
    """
    Return a list of what post-training focuses on.
    
    Should include concepts like alignment, safety, instructions, etc.
    At least 3 items.
    """
    # TODO: Fill in what post-training focuses on
    focuses = [
        "???",
        "???",
        "???",
    ]
    return focuses


def training_costs():
    """
    Return a dictionary comparing pre-training and post-training costs.
    
    Keys: 'pretraining', 'posttraining'
    Values: One of 'very_high', 'high', 'moderate', 'low'
    """
    # TODO: Fill in the cost comparison
    costs = {
        "pretraining": "???",
        "posttraining": "???",
    }
    return costs


def when_to_pretrain():
    """
    When should you pre-train a model from scratch?
    
    Return True or False for each scenario:
    {
        "creating_foundation_model": True/False,
        "adapting_to_specific_task": True/False,
        "teaching_instruction_following": True/False,
        "new_language_or_domain": True/False,
    }
    """
    # TODO: Fill in when pre-training makes sense
    scenarios = {
        "creating_foundation_model": None,  # Should you pre-train?
        "adapting_to_specific_task": None,  # Should you pre-train?
        "teaching_instruction_following": None,  # Should you pre-train?
        "new_language_or_domain": None,  # Should you pre-train?
    }
    return scenarios


def data_quality_comparison():
    """
    Compare data requirements for pre-training vs post-training.
    
    Return a dictionary with:
    {
        "pretraining": {"quantity": "high/low", "quality": "high/low"},
        "posttraining": {"quantity": "high/low", "quality": "high/low"}
    }
    """
    # TODO: Fill in the data requirements
    comparison = {
        "pretraining": {
            "quantity": "???",  # high or low?
            "quality": "???",   # high or low?
        },
        "posttraining": {
            "quantity": "???",  # high or low?
            "quality": "???",   # high or low?
        }
    }
    return comparison


# ============================================================
# Tests - Don't modify below this line!
# ============================================================

def test_pretraining_objective():
    """Test understanding of pre-training objective"""
    objective = pretraining_objective()
    assert objective == "next_token_prediction", \
        "Pre-training primarily uses next token prediction (language modeling)"
    print("✓ Test 1 passed: Pre-training objective is correct!")


def test_pretraining_data_size():
    """Test understanding of data scale"""
    size = pretraining_data_size()
    assert size == "much_more", \
        "Pre-training uses MUCH MORE data (billions/trillions of tokens) than post-training"
    print("✓ Test 2 passed: Data size comparison is correct!")


def test_post_training_focuses_on():
    """Test understanding of post-training goals"""
    focuses = post_training_focuses_on()
    assert isinstance(focuses, list), "Should return a list"
    assert len(focuses) >= 3, "Should have at least 3 focus areas"
    
    # Check for key concepts (case insensitive)
    all_focuses = " ".join(focuses).lower()
    key_concepts = ["align", "instruct", "safe", "helpful", "honest", "harmless", "preference"]
    
    has_key_concept = any(concept in all_focuses for concept in key_concepts)
    assert has_key_concept, \
        "Should mention concepts like alignment, instructions, safety, preferences, etc."
    
    for focus in focuses:
        assert "???" not in focus, "Replace the ??? with actual focus areas"
    
    print("✓ Test 3 passed: Post-training focus areas are correct!")


def test_training_costs():
    """Test understanding of cost differences"""
    costs = training_costs()
    assert costs["pretraining"] in ["very_high", "high"], \
        "Pre-training is very expensive (millions of dollars)"
    assert costs["posttraining"] in ["moderate", "low", "high"], \
        "Post-training is generally much cheaper than pre-training"
    
    # Post-training should be cheaper
    cost_order = {"low": 1, "moderate": 2, "high": 3, "very_high": 4}
    assert cost_order[costs["posttraining"]] < cost_order[costs["pretraining"]], \
        "Post-training should be cheaper than pre-training"
    
    print("✓ Test 4 passed: Training cost comparison is correct!")


def test_when_to_pretrain():
    """Test understanding of when to pre-train"""
    scenarios = when_to_pretrain()
    
    # Creating foundation model: YES, pre-train
    assert scenarios["creating_foundation_model"] is True, \
        "You should pre-train when creating a foundation model"
    
    # Adapting to specific task: NO, use post-training
    assert scenarios["adapting_to_specific_task"] is False, \
        "You should use post-training, not pre-training, for specific tasks"
    
    # Teaching instruction following: NO, that's post-training
    assert scenarios["teaching_instruction_following"] is False, \
        "Instruction following is learned in post-training, not pre-training"
    
    # New language or domain: YES, might need pre-training
    assert scenarios["new_language_or_domain"] is True, \
        "New languages or specialized domains often benefit from pre-training"
    
    print("✓ Test 5 passed: Understanding of when to pre-train is correct!")


def test_data_quality_comparison():
    """Test understanding of data quality requirements"""
    comparison = data_quality_comparison()
    
    # Pre-training: high quantity, can be lower quality
    assert comparison["pretraining"]["quantity"] == "high", \
        "Pre-training needs HIGH quantity data (billions of tokens)"
    assert comparison["pretraining"]["quality"] == "low", \
        "Pre-training can use lower quality web-scraped data"
    
    # Post-training: lower quantity, but HIGH quality
    assert comparison["posttraining"]["quantity"] == "low", \
        "Post-training needs relatively LOW quantity (thousands to millions of examples)"
    assert comparison["posttraining"]["quality"] == "high", \
        "Post-training needs HIGH quality curated data"
    
    print("✓ Test 6 passed: Data quality comparison is correct!")


def run_all_tests():
    """Run all tests for this exercise"""
    print("\n" + "="*60)
    print("Testing Exercise 2: Pre-training vs Post-training")
    print("="*60 + "\n")
    
    try:
        test_pretraining_objective()
        test_pretraining_data_size()
        test_post_training_focuses_on()
        test_training_costs()
        test_when_to_pretrain()
        test_data_quality_comparison()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! Excellent work!")
        print("Remove '# I AM NOT DONE' from the top to mark as complete.")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}\n")
        print("💡 Hint: Think about the scale and goals of each training phase!")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        exit(1)


if __name__ == "__main__":
    run_all_tests()

