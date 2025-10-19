#!/usr/bin/env python3
"""
Exercise 3: Reward Model Architecture
I AM NOT DONE
"""

import torch
import torch.nn as nn

class RewardModelHead(nn.Module):
    """Reward model outputs a scalar score."""
    def __init__(self, hidden_size):
        super().__init__()
        # TODO: Create a linear layer: hidden_size -> 1
        self.reward_head = None
    
    def forward(self, hidden_states):
        # TODO: Return scalar reward
        return None

def reward_model_output_shape():
    """What shape should reward model output be?"""
    return "???"  # e.g., "(batch_size, 1)"

def why_scalar_reward():
    """Why does reward model output scalar?"""
    return ["???", "???"]

# Tests
def run_all_tests():
    print("\nTesting Exercise 3: Reward Model Architecture\n" + "="*60)
    
    shape = reward_model_output_shape()
    assert "(batch_size, 1)" in shape or "scalar" in shape.lower(), "Should output scalar per example"
    print("✓ Test 1: Output shape correct!")
    
    reasons = why_scalar_reward()
    assert len(reasons) >= 2 and all("???" not in r for r in reasons), "Explain scalar output"
    print("✓ Test 2: Understanding of scalar rewards!")
    
    print("\n🎉 All tests passed! Remove '# I AM NOT DONE'")

if __name__ == "__main__":
    run_all_tests()

