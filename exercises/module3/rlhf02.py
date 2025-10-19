#!/usr/bin/env python3
"""
Exercise 2: Preference Dataset
I AM NOT DONE
"""

from datasets import Dataset

def create_preference_example():
    """Create one preference example."""
    return {
        "prompt": "???",
        "chosen": "???",
        "rejected": "???"
    }

def convert_to_preference_dataset(examples):
    """Convert list to HF Dataset."""
    return Dataset.from_list(examples)

def validate_preference_pair(prompt, chosen, rejected):
    """Check if preference pair is valid."""
    if not prompt or not chosen or not rejected:
        return False
    if chosen == rejected:
        return False
    return True

# Tests
def run_all_tests():
    print("\nTesting Exercise 2: Preference Dataset\n" + "="*60)
    
    ex = create_preference_example()
    assert "???" not in str(ex.values()) and all(v for v in ex.values()), "Create valid example"
    print("✓ Test 1: Preference example created!")
    
    dataset = convert_to_preference_dataset([ex])
    assert dataset is not None and len(dataset) > 0, "Convert to dataset"
    print("✓ Test 2: Dataset conversion works!")
    
    assert validate_preference_pair("prompt", "good", "bad") == True
    assert validate_preference_pair("prompt", "same", "same") == False
    print("✓ Test 3: Validation logic correct!")
    
    print("\n🎉 All tests passed! Remove '# I AM NOT DONE'")

if __name__ == "__main__":
    run_all_tests()

