#!/usr/bin/env python3
"""Exercise 7: KL Divergence Penalty
I AM NOT DONE"""
import torch
def why_kl_penalty():
    """Why do we need KL penalty in RLHF?"""
    return ["???", "???"]
def kl_penalty_coefficient():
    """Typical KL coefficient value."""
    return 0.0  # Should be around 0.1-0.2
def run_all_tests():
    print("\nTesting Exercise 7: KL Divergence Penalty\n" + "="*60)
    reasons = why_kl_penalty()
    assert len(reasons) >= 2 and all("???" not in r for r in reasons), "Explain KL penalty"
    print("✓ Test 1: KL penalty understanding!")
    coef = kl_penalty_coefficient()
    assert 0.05 <= coef <= 0.3, "KL coefficient typically 0.1-0.2"
    print("✓ Test 2: KL coefficient!")
    print("\n🎉 Module 3 Complete! Remove '# I AM NOT DONE'")
if __name__ == "__main__":
    run_all_tests()

