#!/usr/bin/env python3
"""Exercise 2: LoRA Configuration
I AM NOT DONE"""
from peft import LoraConfig
def create_lora_config():
    """Create LoRA configuration."""
    # TODO: Return LoraConfig(r=8, lora_alpha=16, target_modules=["q_proj", "v_proj"])
    return None
def run_all_tests():
    print("\nTesting Exercise 2: LoRA Configuration\n" + "="*60)
    config = create_lora_config()
    assert config is not None, "Create LoRA config"
    assert isinstance(config, LoraConfig), "Should be LoraConfig"
    print("✓ LoRA configuration created!")
    print("\n🎉 All tests passed! Remove '# I AM NOT DONE'")
if __name__ == "__main__":
    run_all_tests()

