#!/usr/bin/env python3
"""Exercise 1: Understanding DPO
I AM NOT DONE"""
def dpo_vs_rlhf():
    """Key differences between DPO and RLHF."""
    return {"dpo_needs_reward_model": None, "dpo_simpler": None}
def run_all_tests():
    print("\nTesting Exercise 1: Understanding DPO\n" + "="*60)
    diff = dpo_vs_rlhf()
    assert diff["dpo_needs_reward_model"] == False, "DPO doesn't need reward model!"
    assert diff["dpo_simpler"] == True, "DPO is simpler!"
    print("✓ DPO vs RLHF understood!")
    print("\n🎉 All tests passed! Remove '# I AM NOT DONE'")
if __name__ == "__main__":
    run_all_tests()

