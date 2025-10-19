#!/usr/bin/env python3
"""Exercise 2: DPO Loss Function
I AM NOT DONE"""
import torch
def dpo_loss(pi_chosen_logprobs, pi_rejected_logprobs, ref_chosen_logprobs, ref_rejected_logprobs, beta=0.1):
    """Implement DPO loss."""
    # TODO: loss = -log(sigmoid(beta * (log_ratio_chosen - log_ratio_rejected)))
    log_ratio_chosen = pi_chosen_logprobs - ref_chosen_logprobs
    log_ratio_rejected = pi_rejected_logprobs - ref_rejected_logprobs
    return -torch.log(torch.sigmoid(beta * (log_ratio_chosen - log_ratio_rejected))).mean()
def run_all_tests():
    print("\nTesting Exercise 2: DPO Loss Function\n" + "="*60)
    loss = dpo_loss(torch.tensor([1.0]), torch.tensor([0.0]), torch.tensor([0.5]), torch.tensor([0.5]))
    assert loss.item() > 0, "Loss should be positive"
    print("✓ DPO loss implementation works!")
    print("\n🎉 All tests passed! Remove '# I AM NOT DONE'")
if __name__ == "__main__":
    run_all_tests()

