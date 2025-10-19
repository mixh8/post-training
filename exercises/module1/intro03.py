#!/usr/bin/env python3
"""
Exercise 3: The Post-Training Stack

I AM NOT DONE

In this exercise, you'll learn about the complete post-training pipeline
and understand how different components work together.

The typical post-training stack:
1. Supervised Fine-Tuning (SFT) - Teach instruction following
2. Reward Modeling (RM) - Learn human preferences
3. Reinforcement Learning (RL) - Optimize for rewards
4. Evaluation - Test safety and capabilities

Your task: Complete the functions to demonstrate your understanding.
"""

def post_training_pipeline_order():
    """
    Return the post-training stages in the correct order.
    
    Return a list with these items in order:
    - "SFT" (Supervised Fine-Tuning)
    - "Reward Modeling"
    - "RL" (Reinforcement Learning / RLHF)
    - "Evaluation"
    """
    # TODO: Put these in the correct order
    pipeline = ["???", "???", "???", "???"]
    return pipeline


def what_is_sft():
    """
    Describe what Supervised Fine-Tuning (SFT) does.
    
    Return a dictionary:
    {
        "input": "what kind of data",
        "output": "what it produces",
        "goal": "what it achieves"
    }
    """
    # TODO: Fill in the details
    return {
        "input": "???",
        "output": "???", 
        "goal": "???"
    }


def what_is_reward_modeling():
    """
    Describe what reward modeling does.
    
    Return a dictionary:
    {
        "input": "what kind of data",
        "output": "what it produces",
        "purpose": "why we need it"
    }
    """
    # TODO: Fill in the details
    return {
        "input": "???",
        "output": "???",
        "purpose": "???"
    }


def what_is_rlhf():
    """
    Describe RLHF (Reinforcement Learning from Human Feedback).
    
    Return a dictionary:
    {
        "stands_for": "full name",
        "uses_reward_model": True/False,
        "algorithm": "name of RL algorithm typically used",
        "goal": "what it optimizes for"
    }
    """
    # TODO: Fill in the details
    return {
        "stands_for": "???",
        "uses_reward_model": None,
        "algorithm": "???",
        "goal": "???"
    }


def alternative_to_rlhf():
    """
    What is a modern alternative to RLHF that doesn't need a reward model?
    
    Return the name (should be "DPO" or similar).
    """
    # TODO: Fill in the alternative method
    return "???"


def why_multiple_stages():
    """
    Why do we need multiple stages instead of just doing SFT?
    
    Return a list of reasons (at least 2).
    """
    # TODO: Provide at least 2 reasons
    reasons = [
        "???",
        "???",
    ]
    return reasons


def key_challenges():
    """
    What are the key challenges in post-training?
    
    Return a dictionary mapping challenge areas to descriptions:
    {
        "data": "challenge with data",
        "optimization": "challenge with optimization",
        "evaluation": "challenge with evaluation"
    }
    """
    # TODO: Fill in the challenges
    return {
        "data": "???",
        "optimization": "???",
        "evaluation": "???"
    }


# ============================================================
# Tests - Don't modify below this line!
# ============================================================

def test_post_training_pipeline_order():
    """Test understanding of pipeline order"""
    pipeline = post_training_pipeline_order()
    assert len(pipeline) == 4, "Pipeline should have 4 stages"
    
    # Correct order
    expected = ["SFT", "Reward Modeling", "RL", "Evaluation"]
    assert pipeline == expected, \
        f"Incorrect order. Expected {expected}, got {pipeline}"
    
    print("✓ Test 1 passed: Pipeline order is correct!")


def test_what_is_sft():
    """Test understanding of SFT"""
    sft = what_is_sft()
    
    assert "???" not in str(sft.values()), "Replace all ???"
    
    # Check key concepts
    all_text = " ".join(str(v).lower() for v in sft.values())
    assert any(word in all_text for word in ["instruction", "demonstration", "example"]), \
        "SFT input should mention instructions or demonstrations"
    assert any(word in all_text for word in ["model", "instruct", "follow"]), \
        "SFT should teach instruction following"
    
    print("✓ Test 2 passed: SFT understanding is correct!")


def test_what_is_reward_modeling():
    """Test understanding of reward modeling"""
    rm = what_is_reward_modeling()
    
    assert "???" not in str(rm.values()), "Replace all ???"
    
    all_text = " ".join(str(v).lower() for v in rm.values())
    assert any(word in all_text for word in ["preference", "comparison", "ranking", "human"]), \
        "Reward modeling uses preference/comparison data"
    assert any(word in all_text for word in ["score", "reward", "value"]), \
        "Reward model outputs scores/rewards"
    
    print("✓ Test 3 passed: Reward modeling understanding is correct!")


def test_what_is_rlhf():
    """Test understanding of RLHF"""
    rlhf = what_is_rlhf()
    
    # Check full name
    stands_for = rlhf["stands_for"].lower()
    assert "reinforcement" in stands_for and "human" in stands_for and "feedback" in stands_for, \
        "RLHF stands for Reinforcement Learning from Human Feedback"
    
    # Uses reward model
    assert rlhf["uses_reward_model"] is True, \
        "RLHF uses a reward model"
    
    # Algorithm
    algorithm = rlhf["algorithm"].upper()
    assert "PPO" in algorithm, \
        "RLHF typically uses PPO (Proximal Policy Optimization)"
    
    # Goal
    assert "???" not in rlhf["goal"], "Replace the ??? in goal"
    
    print("✓ Test 4 passed: RLHF understanding is correct!")


def test_alternative_to_rlhf():
    """Test knowledge of RLHF alternatives"""
    alternative = alternative_to_rlhf().upper()
    assert "DPO" in alternative, \
        "DPO (Direct Preference Optimization) is the main alternative to RLHF"
    
    print("✓ Test 5 passed: RLHF alternative identified!")


def test_why_multiple_stages():
    """Test understanding of why we need multiple stages"""
    reasons = why_multiple_stages()
    
    assert len(reasons) >= 2, "Provide at least 2 reasons"
    
    for reason in reasons:
        assert "???" not in reason, "Replace all ???"
        assert len(reason) > 10, f"Reason too short: {reason}"
    
    # At least one should mention something about quality, alignment, or optimization
    all_reasons = " ".join(reasons).lower()
    key_concepts = ["quality", "align", "optim", "prefer", "safe", "better"]
    assert any(concept in all_reasons for concept in key_concepts), \
        "Reasons should relate to improving quality, alignment, or safety"
    
    print("✓ Test 6 passed: Understanding of multi-stage approach is correct!")


def test_key_challenges():
    """Test understanding of post-training challenges"""
    challenges = key_challenges()
    
    required_keys = {"data", "optimization", "evaluation"}
    assert required_keys.issubset(challenges.keys()), \
        f"Must include keys: {required_keys}"
    
    for key, value in challenges.items():
        assert "???" not in value, f"Replace ??? in {key}"
        assert len(value) > 10, f"Challenge description for {key} too short"
    
    print("✓ Test 7 passed: Key challenges identified!")


def run_all_tests():
    """Run all tests for this exercise"""
    print("\n" + "="*60)
    print("Testing Exercise 3: The Post-Training Stack")
    print("="*60 + "\n")
    
    try:
        test_post_training_pipeline_order()
        test_what_is_sft()
        test_what_is_reward_modeling()
        test_what_is_rlhf()
        test_alternative_to_rlhf()
        test_why_multiple_stages()
        test_key_challenges()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You understand the stack!")
        print("Remove '# I AM NOT DONE' from the top to mark as complete.")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}\n")
        print("💡 Hint: Think about the full pipeline: SFT → RM → RL → Eval")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        exit(1)


if __name__ == "__main__":
    run_all_tests()

