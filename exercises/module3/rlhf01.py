#!/usr/bin/env python3
"""
Exercise 1: Human Preferences
I AM NOT DONE

Understanding human preferences is the foundation of RLHF.
"""

def preference_data_format():
    """Return dict showing how preference data is structured."""
    return {
        "prompt": "???",
        "chosen": "???",
        "rejected": "???"
    }

def why_preferences_better_than_ratings():
    """Return at least 2 reasons."""
    return ["???", "???"]

def bradley_terry_model():
    """
    Bradley-Terry: P(y1 > y2) = exp(r1) / (exp(r1) + exp(r2))
    Return True if this is correct.
    """
    return None  # True or False

# Tests
def run_all_tests():
    print("\nTesting Exercise 1: Human Preferences\n" + "="*60)
    
    pref = preference_data_format()
    assert all("???" not in str(v) for v in pref.values()), "Fill in preference format"
    assert all(k in pref for k in ["prompt", "chosen", "rejected"]), "Need all keys"
    print("✓ Test 1: Preference format correct!")
    
    reasons = why_preferences_better_than_ratings()
    assert len(reasons) >= 2 and all("???" not in r for r in reasons), "Provide 2 reasons"
    print("✓ Test 2: Understanding of preferences!")
    
    assert bradley_terry_model() == True, "Bradley-Terry formula is correct!"
    print("✓ Test 3: Bradley-Terry model understood!")
    
    print("\n" + "="*60)
    print("🎉 All tests passed! Remove '# I AM NOT DONE'")

if __name__ == "__main__":
    run_all_tests()

