#!/usr/bin/env python3
"""
Exercise 1: Dataset Preparation

I AM NOT DONE

Supervised Fine-Tuning (SFT) starts with preparing high-quality data.
In this exercise, you'll learn how to load, clean, and split datasets.

Key concepts:
- Loading datasets from HuggingFace
- Data cleaning and filtering
- Train/validation/test splits
- Data formatting

Your task: Complete the data preparation functions.
"""

from datasets import Dataset, DatasetDict
import pandas as pd


def create_simple_instruction_dataset():
    """
    Create a simple instruction-following dataset.
    
    Return a list of dictionaries, each with:
    {
        "instruction": "The task instruction",
        "input": "Optional input/context",
        "output": "Expected output/response"
    }
    
    Create at least 5 examples for tasks like:
    - Summarization
    - Question answering
    - Text transformation
    - Creative writing
    """
    # TODO: Create at least 5 instruction examples
    data = [
        {
            "instruction": "???",
            "input": "???",
            "output": "???"
        },
        # Add at least 4 more examples
    ]
    
    return data


def convert_to_hf_dataset(data_list):
    """
    Convert a list of dictionaries to a HuggingFace Dataset.
    
    Args:
        data_list: List of dictionaries
    
    Returns:
        Dataset object
    
    Hint: Use Dataset.from_dict() or Dataset.from_pandas()
    """
    # TODO: Convert to HuggingFace Dataset
    dataset = None  # Replace with actual conversion
    
    return dataset


def train_test_split_dataset(dataset, test_size=0.2):
    """
    Split a dataset into train and test sets.
    
    Args:
        dataset: HuggingFace Dataset
        test_size: Fraction for test set (0.0 to 1.0)
    
    Returns:
        DatasetDict with 'train' and 'test' splits
    
    Hint: Use dataset.train_test_split()
    """
    # TODO: Split the dataset
    split_dataset = None  # Replace with actual split
    
    return split_dataset


def clean_text(text):
    """
    Clean text data by:
    - Removing extra whitespace
    - Stripping leading/trailing spaces
    - Removing empty strings
    
    Args:
        text: String to clean
    
    Returns:
        str: Cleaned text
    """
    # TODO: Implement text cleaning
    if text is None:
        return ""
    
    cleaned = text  # Add cleaning steps
    
    return cleaned


def filter_dataset_by_length(dataset, max_length=512):
    """
    Filter out examples that are too long.
    
    Args:
        dataset: HuggingFace Dataset
        max_length: Maximum character length
    
    Returns:
        Filtered Dataset
    
    Hint: Use dataset.filter() with a lambda function
    """
    # TODO: Filter by length
    # Check if the combined length of instruction + input + output is under max_length
    
    filtered = dataset  # Replace with filtering logic
    
    return filtered


def dataset_statistics(dataset):
    """
    Compute statistics about a dataset.
    
    Args:
        dataset: HuggingFace Dataset
    
    Returns:
        dict with:
        {
            "num_examples": int,
            "avg_instruction_length": float,
            "avg_output_length": float,
            "columns": list of column names
        }
    """
    # TODO: Compute statistics
    stats = {
        "num_examples": 0,
        "avg_instruction_length": 0.0,
        "avg_output_length": 0.0,
        "columns": []
    }
    
    # Your code here
    
    return stats


# ============================================================
# Tests - Don't modify below this line!
# ============================================================

def test_create_simple_instruction_dataset():
    """Test dataset creation"""
    data = create_simple_instruction_dataset()
    
    assert isinstance(data, list), "Should return a list"
    assert len(data) >= 5, "Should have at least 5 examples"
    
    for i, example in enumerate(data):
        assert isinstance(example, dict), f"Example {i} should be a dictionary"
        assert "instruction" in example, f"Example {i} missing 'instruction'"
        assert "input" in example, f"Example {i} missing 'input'"
        assert "output" in example, f"Example {i} missing 'output'"
        
        assert "???" not in example["instruction"], f"Replace ??? in example {i}"
        assert len(example["instruction"]) > 5, f"Instruction too short in example {i}"
        assert len(example["output"]) > 5, f"Output too short in example {i}"
    
    print(f"✓ Test 1 passed: Created {len(data)} instruction examples!")


def test_convert_to_hf_dataset():
    """Test conversion to HuggingFace Dataset"""
    data = create_simple_instruction_dataset()
    dataset = convert_to_hf_dataset(data)
    
    assert dataset is not None, "Dataset should not be None"
    assert isinstance(dataset, Dataset), "Should be a HuggingFace Dataset"
    assert len(dataset) >= 5, "Dataset should have all examples"
    assert "instruction" in dataset.column_names, "Should have 'instruction' column"
    assert "output" in dataset.column_names, "Should have 'output' column"
    
    print(f"✓ Test 2 passed: Converted to HuggingFace Dataset with {len(dataset)} examples!")
    return dataset


def test_train_test_split_dataset(dataset):
    """Test train/test split"""
    split_data = train_test_split_dataset(dataset, test_size=0.2)
    
    assert split_data is not None, "Split dataset should not be None"
    assert isinstance(split_data, (DatasetDict, dict)), "Should be a DatasetDict or dict"
    assert "train" in split_data, "Should have 'train' split"
    assert "test" in split_data, "Should have 'test' split"
    
    total = len(split_data["train"]) + len(split_data["test"])
    assert total == len(dataset), "Split should preserve all examples"
    
    # Test split should be roughly 20%
    test_ratio = len(split_data["test"]) / total
    assert 0.15 <= test_ratio <= 0.25, f"Test split should be ~20%, got {test_ratio:.1%}"
    
    print(f"✓ Test 3 passed: Split into train ({len(split_data['train'])}) "
          f"and test ({len(split_data['test'])})!")


def test_clean_text():
    """Test text cleaning"""
    # Test cases
    tests = [
        ("  hello  world  ", "hello world"),
        ("multiple    spaces", "multiple spaces"),
        ("\n\ntext\n\n", "text"),
        (None, ""),
    ]
    
    for input_text, expected_contains in tests:
        cleaned = clean_text(input_text)
        assert isinstance(cleaned, str), "Should return a string"
        
        if input_text is not None:
            # Should remove extra spaces
            assert "  " not in cleaned, f"Should remove double spaces: {cleaned}"
            # Should strip
            assert cleaned == cleaned.strip(), f"Should strip whitespace: {cleaned}"
    
    print("✓ Test 4 passed: Text cleaning works!")


def test_filter_dataset_by_length(dataset):
    """Test length filtering"""
    # Create a dataset with one very long example
    long_example = {
        "instruction": "x" * 1000,
        "input": "",
        "output": "y" * 1000
    }
    
    data = dataset.to_dict()
    for key in data:
        if isinstance(data[key], list):
            data[key].append(long_example[key])
    
    long_dataset = Dataset.from_dict(data)
    
    # Filter with max_length=500
    filtered = filter_dataset_by_length(long_dataset, max_length=500)
    
    assert isinstance(filtered, Dataset), "Should return a Dataset"
    assert len(filtered) < len(long_dataset), "Should filter out long examples"
    
    print(f"✓ Test 5 passed: Filtered {len(long_dataset)} → {len(filtered)} examples!")


def test_dataset_statistics(dataset):
    """Test statistics computation"""
    stats = dataset_statistics(dataset)
    
    assert "num_examples" in stats, "Should include num_examples"
    assert "avg_instruction_length" in stats, "Should include avg_instruction_length"
    assert "avg_output_length" in stats, "Should include avg_output_length"
    assert "columns" in stats, "Should include columns"
    
    assert stats["num_examples"] == len(dataset), "Example count should match"
    assert stats["num_examples"] > 0, "Should have examples"
    assert stats["avg_instruction_length"] > 0, "Average instruction length should be positive"
    assert stats["avg_output_length"] > 0, "Average output length should be positive"
    assert len(stats["columns"]) >= 3, "Should have at least 3 columns"
    
    print(f"✓ Test 6 passed: Dataset statistics computed!")
    print(f"  Examples: {stats['num_examples']}")
    print(f"  Avg instruction length: {stats['avg_instruction_length']:.1f} chars")
    print(f"  Avg output length: {stats['avg_output_length']:.1f} chars")


def run_all_tests():
    """Run all tests for this exercise"""
    print("\n" + "="*60)
    print("Testing Exercise 1: Dataset Preparation")
    print("="*60 + "\n")
    
    try:
        test_create_simple_instruction_dataset()
        dataset = test_convert_to_hf_dataset()
        test_train_test_split_dataset(dataset)
        test_clean_text()
        test_filter_dataset_by_length(dataset)
        test_dataset_statistics(dataset)
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You can prepare datasets!")
        print("Remove '# I AM NOT DONE' from the top to mark as complete.")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}\n")
        print("💡 Hint: Check the HuggingFace datasets documentation!")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        import traceback
        traceback.print_exc()
        exit(1)


if __name__ == "__main__":
    run_all_tests()

