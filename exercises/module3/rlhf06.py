#!/usr/bin/env python3
"""Exercise 6: RLHF Pipeline
I AM NOT DONE"""
def rlhf_pipeline_stages():
    """Return the 3 stages of RLHF in order."""
    return ["???", "???", "???"]
def run_all_tests():
    print("\nTesting Exercise 6: RLHF Pipeline\n" + "="*60)
    stages = rlhf_pipeline_stages()
    assert len(stages) == 3, "RLHF has 3 stages"
    assert "???" not in str(stages), "Fill in stages"
    expected = ["SFT", "Reward", "RL"]
    assert all(any(e.lower() in s.lower() for e in expected) for s in stages), "Should be SFT, Reward Model, RL"
    print("✓ RLHF pipeline stages correct!")
    print("\n🎉 All tests passed! Remove '# I AM NOT DONE'")
if __name__ == "__main__":
    run_all_tests()

