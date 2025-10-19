#!/usr/bin/env python3
"""Exercise 3: QLoRA and Quantization
I AM NOT DONE"""
def qlora_bits():
    """QLoRA typically uses how many bits?"""
    return 0  # Should be 4
def why_qlora():
    """Why use QLoRA?"""
    return ["???", "???"]
def run_all_tests():
    print("\nTesting Exercise 3: QLoRA and Quantization\n" + "="*60)
    assert qlora_bits() == 4, "QLoRA uses 4-bit quantization"
    print("✓ Test 1: QLoRA quantization!")
    reasons = why_qlora()
    assert len(reasons) >= 2 and all("???" not in r for r in reasons), "Explain QLoRA benefits"
    print("✓ Test 2: QLoRA understanding!")
    print("\n🎉 All tests passed! Remove '# I AM NOT DONE'")
if __name__ == "__main__":
    run_all_tests()

