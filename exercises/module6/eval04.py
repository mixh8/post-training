#!/usr/bin/env python3
"""Exercise 4: Safety Filters
I AM NOT DONE"""
def safety_filter_types():
    """Types of safety filters."""
    return ["???", "???"]
def run_all_tests():
    print("\nTesting Exercise 4: Safety Filters\n" + "="*60)
    filters = safety_filter_types()
    assert len(filters) >= 2 and all("???" not in f for f in filters), "List filter types"
    print("✓ Safety filters understood!")
    print("\n🎉 All tests passed! Remove '# I AM NOT DONE'")
if __name__ == "__main__":
    run_all_tests()

