#!/usr/bin/env python3
"""Exercise 4: Training Reward Models
I AM NOT DONE"""
import torch
def ranking_loss(r_chosen, r_rejected):
    """Compute ranking loss: -log(sigmoid(r_chosen - r_rejected))"""
    return -torch.log(torch.sigmoid(r_chosen - r_rejected)).mean()
def test_ranking_loss():
    r_c = torch.tensor([1.0, 2.0])
    r_r = torch.tensor([0.0, 1.0])
    loss = ranking_loss(r_c, r_r)
    assert loss.item() > 0, "Loss should be positive"
    print("✓ Ranking loss works!")
def run_all_tests():
    print("\nTesting Exercise 4: Training Reward Models\n" + "="*60)
    test_ranking_loss()
    print("\n🎉 All tests passed! Remove '# I AM NOT DONE'")
if __name__ == "__main__":
    run_all_tests()

