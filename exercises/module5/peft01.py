#!/usr/bin/env python3
"""Exercise 1: LoRA Basics
I AM NOT DONE"""
def what_is_lora():
    """Explain LoRA."""
    return "???"
def lora_rank():
    """Typical LoRA rank value."""
    return 0  # Should be 8, 16, 32, etc.
def run_all_tests():
    print("\nTesting Exercise 1: LoRA Basics\n" + "="*60)
    assert "???" not in what_is_lora() and "low" in what_is_lora().lower(), "Explain LoRA"
    print("✓ Test 1: LoRA explanation!")
    assert lora_rank() in [4, 8, 16, 32, 64], "LoRA rank typically 8-64"
    print("✓ Test 2: LoRA rank!")
    print("\n🎉 All tests passed! Remove '# I AM NOT DONE'")
if __name__ == "__main__":
    run_all_tests()

