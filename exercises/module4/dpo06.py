#!/usr/bin/env python3
"""Exercise 6: Comparing Methods
I AM NOT DONE"""
def when_to_use_dpo_vs_rlhf():
    """When to use DPO vs RLHF."""
    return {"use_dpo_when": ["???"], "use_rlhf_when": ["???"]}
def run_all_tests():
    print("\nTesting Exercise 6: Comparing Methods\n" + "="*60)
    comp = when_to_use_dpo_vs_rlhf()
    assert all("???" not in str(v) for v in comp.values()), "Fill in comparisons"
    print("✓ Method comparison understood!")
    print("\n🎉 Module 4 Complete! Remove '# I AM NOT DONE'")
if __name__ == "__main__":
    run_all_tests()

