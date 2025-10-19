#!/usr/bin/env python3
"""Exercise 5: PPO Basics
I AM NOT DONE"""
def what_is_ppo():
    """Explain PPO."""
    return "???"
def ppo_clip_range():
    """Typical PPO clip range."""
    return 0.0  # Should be 0.2
def run_all_tests():
    print("\nTesting Exercise 5: PPO Basics\n" + "="*60)
    assert "???" not in what_is_ppo() and len(what_is_ppo()) > 20, "Explain PPO"
    print("✓ Test 1: PPO explanation!")
    assert 0.1 <= ppo_clip_range() <= 0.3, "PPO clip is typically 0.2"
    print("✓ Test 2: PPO clip range!")
    print("\n🎉 All tests passed! Remove '# I AM NOT DONE'")
if __name__ == "__main__":
    run_all_tests()

