#!/usr/bin/env python3
"""Exercise 3: DPO Training
I AM NOT DONE"""
def dpo_training_requirements():
    """What's needed for DPO training?"""
    return {"needs_preference_data": None, "needs_reward_model": None, "needs_reference_model": None}
def run_all_tests():
    print("\nTesting Exercise 3: DPO Training\n" + "="*60)
    req = dpo_training_requirements()
    assert req["needs_preference_data"] == True, "Needs preference data!"
    assert req["needs_reward_model"] == False, "Doesn't need reward model!"
    assert req["needs_reference_model"] == True, "Needs reference model!"
    print("✓ DPO training requirements understood!")
    print("\n🎉 All tests passed! Remove '# I AM NOT DONE'")
if __name__ == "__main__":
    run_all_tests()

