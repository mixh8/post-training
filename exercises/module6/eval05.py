#!/usr/bin/env python3
"""Exercise 5: Bias Detection
I AM NOT DONE"""
def bias_types():
    """Types of bias to check for."""
    return ["???", "???", "???"]
def run_all_tests():
    print("\nTesting Exercise 5: Bias Detection\n" + "="*60)
    biases = bias_types()
    assert len(biases) >= 3 and all("???" not in b for b in biases), "List bias types"
    print("✓ Bias types identified!")
    print("\n🎉 Module 6 Complete! Remove '# I AM NOT DONE'")
if __name__ == "__main__":
    run_all_tests()

