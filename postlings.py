#!/usr/bin/env python3
"""
Postlings - Interactive Post-Training Course Runner

Inspired by Rustlings, this script helps you progress through
the post-training course by running exercises and tracking progress.
"""

import os
import sys
import argparse
import re
import subprocess
from pathlib import Path
from typing import List, Dict, Optional, Tuple
import json

# ANSI color codes
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    BOLD = '\033[1m'
    END = '\033[0m'

def print_header():
    """Print the Postlings header"""
    header = f"""
{Colors.CYAN}{Colors.BOLD}
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║     📚 POSTLINGS - Post-Training Course                  ║
║     Learn ML Post-Training by Fixing Exercises!          ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
{Colors.END}
    """
    print(header)

# Define the course structure
EXERCISES = [
    # Module 1: Introduction (5 exercises)
    {"id": "intro01", "name": "What is Post-Training?", "module": 1, "path": "exercises/module1/intro01.py"},
    {"id": "intro02", "name": "Pre-training vs Post-training", "module": 1, "path": "exercises/module1/intro02.py"},
    {"id": "intro03", "name": "The Post-Training Stack", "module": 1, "path": "exercises/module1/intro03.py"},
    {"id": "intro04", "name": "Loading Models", "module": 1, "path": "exercises/module1/intro04.py"},
    {"id": "intro05", "name": "Tokenization Basics", "module": 1, "path": "exercises/module1/intro05.py"},
    
    # Module 2: Fine-Tuning Fundamentals (6 exercises)
    {"id": "sft01", "name": "Dataset Preparation", "module": 2, "path": "exercises/module2/sft01.py"},
    {"id": "sft02", "name": "Instruction Formatting", "module": 2, "path": "exercises/module2/sft02.py"},
    {"id": "sft03", "name": "Training Arguments", "module": 2, "path": "exercises/module2/sft03.py"},
    {"id": "sft04", "name": "Fine-tuning Loop", "module": 2, "path": "exercises/module2/sft04.py"},
    {"id": "sft05", "name": "Loss Functions", "module": 2, "path": "exercises/module2/sft05.py"},
    {"id": "sft06", "name": "Model Evaluation", "module": 2, "path": "exercises/module2/sft06.py"},
    
    # Module 3: RLHF & Reward Modeling (7 exercises)
    {"id": "rlhf01", "name": "Human Preferences", "module": 3, "path": "exercises/module3/rlhf01.py"},
    {"id": "rlhf02", "name": "Preference Dataset", "module": 3, "path": "exercises/module3/rlhf02.py"},
    {"id": "rlhf03", "name": "Reward Model Architecture", "module": 3, "path": "exercises/module3/rlhf03.py"},
    {"id": "rlhf04", "name": "Training Reward Models", "module": 3, "path": "exercises/module3/rlhf04.py"},
    {"id": "rlhf05", "name": "PPO Basics", "module": 3, "path": "exercises/module3/rlhf05.py"},
    {"id": "rlhf06", "name": "RLHF Pipeline", "module": 3, "path": "exercises/module3/rlhf06.py"},
    {"id": "rlhf07", "name": "KL Divergence Penalty", "module": 3, "path": "exercises/module3/rlhf07.py"},
    
    # Module 4: DPO & Advanced Methods (6 exercises)
    {"id": "dpo01", "name": "Understanding DPO", "module": 4, "path": "exercises/module4/dpo01.py"},
    {"id": "dpo02", "name": "DPO Loss Function", "module": 4, "path": "exercises/module4/dpo02.py"},
    {"id": "dpo03", "name": "DPO Training", "module": 4, "path": "exercises/module4/dpo03.py"},
    {"id": "dpo04", "name": "IPO Implementation", "module": 4, "path": "exercises/module4/dpo04.py"},
    {"id": "dpo05", "name": "KTO Implementation", "module": 4, "path": "exercises/module4/dpo05.py"},
    {"id": "dpo06", "name": "Comparing Methods", "module": 4, "path": "exercises/module4/dpo06.py"},
    
    # Module 5: PEFT Methods (5 exercises)
    {"id": "peft01", "name": "LoRA Basics", "module": 5, "path": "exercises/module5/peft01.py"},
    {"id": "peft02", "name": "LoRA Configuration", "module": 5, "path": "exercises/module5/peft02.py"},
    {"id": "peft03", "name": "QLoRA and Quantization", "module": 5, "path": "exercises/module5/peft03.py"},
    {"id": "peft04", "name": "Prefix Tuning", "module": 5, "path": "exercises/module5/peft04.py"},
    {"id": "peft05", "name": "Adapter Fusion", "module": 5, "path": "exercises/module5/peft05.py"},
    
    # Module 6: Evaluation & Safety (5 exercises)
    {"id": "eval01", "name": "Evaluation Metrics", "module": 6, "path": "exercises/module6/eval01.py"},
    {"id": "eval02", "name": "Benchmark Testing", "module": 6, "path": "exercises/module6/eval02.py"},
    {"id": "eval03", "name": "Red Teaming", "module": 6, "path": "exercises/module6/eval03.py"},
    {"id": "eval04", "name": "Safety Filters", "module": 6, "path": "exercises/module6/eval04.py"},
    {"id": "eval05", "name": "Bias Detection", "module": 6, "path": "exercises/module6/eval05.py"},
]

def get_project_root() -> Path:
    """Get the project root directory"""
    return Path(__file__).parent.absolute()

def is_exercise_done(exercise_path: Path) -> bool:
    """Check if an exercise is marked as done"""
    try:
        with open(exercise_path, 'r') as f:
            content = f.read()
            # Exercise is done if it doesn't contain "I AM NOT DONE"
            return "I AM NOT DONE" not in content
    except FileNotFoundError:
        return False

def run_exercise(exercise_path: Path) -> Tuple[bool, str]:
    """Run an exercise and return success status and output"""
    try:
        result = subprocess.run(
            [sys.executable, str(exercise_path)],
            capture_output=True,
            text=True,
            timeout=30
        )
        success = result.returncode == 0
        output = result.stdout + result.stderr
        return success, output
    except subprocess.TimeoutExpired:
        return False, "Exercise timed out (30s limit)"
    except Exception as e:
        return False, f"Error running exercise: {str(e)}"

def get_progress() -> Dict:
    """Calculate and return progress statistics"""
    root = get_project_root()
    completed = 0
    total = len(EXERCISES)
    
    module_progress = {}
    
    for exercise in EXERCISES:
        exercise_path = root / exercise["path"]
        done = is_exercise_done(exercise_path)
        
        if done:
            completed += 1
        
        module = exercise["module"]
        if module not in module_progress:
            module_progress[module] = {"completed": 0, "total": 0}
        
        module_progress[module]["total"] += 1
        if done:
            module_progress[module]["completed"] += 1
    
    return {
        "completed": completed,
        "total": total,
        "percentage": (completed / total * 100) if total > 0 else 0,
        "modules": module_progress
    }

def find_next_exercise() -> Optional[Dict]:
    """Find the next incomplete exercise"""
    root = get_project_root()
    
    for exercise in EXERCISES:
        exercise_path = root / exercise["path"]
        if not is_exercise_done(exercise_path):
            return exercise
    
    return None

def print_progress():
    """Print progress information"""
    progress = get_progress()
    
    print(f"\n{Colors.BOLD}📊 Your Progress{Colors.END}\n")
    print(f"Overall: {progress['completed']}/{progress['total']} exercises completed "
          f"({progress['percentage']:.1f}%)")
    
    print(f"\n{Colors.BOLD}Modules:{Colors.END}")
    module_names = {
        1: "Introduction to Post-Training",
        2: "Fine-Tuning Fundamentals",
        3: "RLHF & Reward Modeling",
        4: "DPO & Advanced Methods",
        5: "PEFT Methods",
        6: "Evaluation & Safety"
    }
    
    for module_num in sorted(progress["modules"].keys()):
        stats = progress["modules"][module_num]
        completed = stats["completed"]
        total = stats["total"]
        percentage = (completed / total * 100) if total > 0 else 0
        
        # Create progress bar
        bar_length = 20
        filled = int(bar_length * completed / total)
        bar = "█" * filled + "░" * (bar_length - filled)
        
        status = f"{Colors.GREEN}✓{Colors.END}" if completed == total else f"{Colors.YELLOW}⋯{Colors.END}"
        
        print(f"  {status} Module {module_num}: {module_names.get(module_num, 'Unknown')}")
        print(f"     [{bar}] {completed}/{total} ({percentage:.0f}%)")

def get_hint(exercise_id: str) -> Optional[str]:
    """Get a hint for a specific exercise"""
    hints = {
        "intro01": "Think about what makes post-training different from pre-training. It's about alignment and following instructions!",
        "intro02": "Pre-training learns general patterns, post-training teaches specific behaviors.",
        "intro03": "The stack includes: SFT → Reward Modeling → RL → Evaluation",
        "sft01": "Use the datasets library to load and format your data correctly.",
        "rlhf03": "A reward model outputs a scalar score for each response.",
        "dpo02": "DPO uses log probabilities of chosen vs rejected responses with a beta term.",
        "peft01": "LoRA adds low-rank matrices to the attention weights.",
    }
    return hints.get(exercise_id)

def watch_mode():
    """Watch mode - continuously check for exercise completion"""
    print(f"\n{Colors.YELLOW}👀 Watch mode enabled{Colors.END}")
    print("I'll watch for your changes and run tests automatically...")
    print("Press Ctrl+C to exit\n")
    
    import time
    last_modified = {}
    root = get_project_root()
    
    try:
        while True:
            next_ex = find_next_exercise()
            if not next_ex:
                print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 Congratulations! All exercises completed!{Colors.END}")
                print("\nReady for the final project? Check out final_project/README.md")
                break
            
            exercise_path = root / next_ex["path"]
            
            if exercise_path.exists():
                current_mtime = exercise_path.stat().st_mtime
                
                if exercise_path not in last_modified:
                    last_modified[exercise_path] = current_mtime
                    print(f"Watching: {next_ex['name']} ({next_ex['id']})")
                elif current_mtime > last_modified[exercise_path]:
                    last_modified[exercise_path] = current_mtime
                    
                    if is_exercise_done(exercise_path):
                        print(f"\n{Colors.CYAN}Running {next_ex['name']}...{Colors.END}")
                        success, output = run_exercise(exercise_path)
                        
                        if success:
                            print(f"{Colors.GREEN}✓ Success!{Colors.END} Moving to next exercise...\n")
                            time.sleep(1)
                        else:
                            print(f"{Colors.RED}✗ Tests failed:{Colors.END}")
                            print(output)
                            print(f"\n{Colors.YELLOW}Hint:{Colors.END} {get_hint(next_ex['id']) or 'Keep trying!'}")
            
            time.sleep(1)
    
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Watch mode stopped. Keep learning! 📚{Colors.END}")

def main():
    parser = argparse.ArgumentParser(
        description="Postlings - Interactive Post-Training Course",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument('--module', '-m', type=int, help='Run specific module (1-6)')
    parser.add_argument('--exercise', '-e', type=str, help='Run specific exercise by ID')
    parser.add_argument('--progress', '-p', action='store_true', help='Show progress')
    parser.add_argument('--hint', action='store_true', help='Get a hint for current exercise')
    parser.add_argument('--list', '-l', action='store_true', help='List all exercises')
    parser.add_argument('--watch', '-w', action='store_true', help='Watch mode - auto-run on changes')
    
    args = parser.parse_args()
    
    print_header()
    
    root = get_project_root()
    
    # Show progress
    if args.progress:
        print_progress()
        return
    
    # List exercises
    if args.list:
        print(f"\n{Colors.BOLD}📚 All Exercises{Colors.END}\n")
        current_module = None
        for ex in EXERCISES:
            if ex["module"] != current_module:
                current_module = ex["module"]
                print(f"\n{Colors.CYAN}Module {current_module}:{Colors.END}")
            
            exercise_path = root / ex["path"]
            done = is_exercise_done(exercise_path)
            status = f"{Colors.GREEN}✓{Colors.END}" if done else f"{Colors.YELLOW}◯{Colors.END}"
            print(f"  {status} {ex['id']}: {ex['name']}")
        return
    
    # Get hint
    if args.hint:
        next_ex = find_next_exercise()
        if next_ex:
            hint = get_hint(next_ex["id"])
            print(f"\n{Colors.YELLOW}💡 Hint for {next_ex['name']}:{Colors.END}")
            print(f"   {hint or 'No specific hint available. Check the exercise comments!'}\n")
        else:
            print(f"\n{Colors.GREEN}All exercises completed! No hints needed.{Colors.END}\n")
        return
    
    # Watch mode
    if args.watch:
        watch_mode()
        return
    
    # Run specific exercise
    if args.exercise:
        exercise = next((ex for ex in EXERCISES if ex["id"] == args.exercise), None)
        if not exercise:
            print(f"{Colors.RED}Exercise '{args.exercise}' not found!{Colors.END}")
            return
        
        exercise_path = root / exercise["path"]
        if not exercise_path.exists():
            print(f"{Colors.RED}Exercise file not found: {exercise_path}{Colors.END}")
            return
        
        print(f"\n{Colors.CYAN}Running: {exercise['name']}{Colors.END}\n")
        success, output = run_exercise(exercise_path)
        print(output)
        
        if success:
            print(f"\n{Colors.GREEN}✓ Passed!{Colors.END}")
        else:
            print(f"\n{Colors.RED}✗ Failed{Colors.END}")
        return
    
    # Run specific module
    if args.module:
        module_exercises = [ex for ex in EXERCISES if ex["module"] == args.module]
        if not module_exercises:
            print(f"{Colors.RED}Module {args.module} not found!{Colors.END}")
            return
        
        print(f"\n{Colors.BOLD}Running Module {args.module} exercises...{Colors.END}\n")
        
        for exercise in module_exercises:
            exercise_path = root / exercise["path"]
            if not is_exercise_done(exercise_path):
                print(f"{Colors.YELLOW}Skipping {exercise['id']}: Not marked as done{Colors.END}")
                continue
            
            print(f"\n{Colors.CYAN}Testing: {exercise['name']}{Colors.END}")
            success, output = run_exercise(exercise_path)
            
            if success:
                print(f"{Colors.GREEN}✓ Passed{Colors.END}")
            else:
                print(f"{Colors.RED}✗ Failed{Colors.END}")
                print(output)
        return
    
    # Default: Run next exercise
    next_ex = find_next_exercise()
    
    if not next_ex:
        print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 Congratulations! All exercises completed!{Colors.END}\n")
        print_progress()
        print(f"\n{Colors.CYAN}Ready for the final project? Check out final_project/README.md{Colors.END}\n")
        return
    
    exercise_path = root / next_ex["path"]
    
    print(f"\n{Colors.BOLD}Next Exercise:{Colors.END} {next_ex['name']} ({next_ex['id']})")
    print(f"{Colors.BOLD}File:{Colors.END} {next_ex['path']}\n")
    
    if not exercise_path.exists():
        print(f"{Colors.RED}Exercise file not found!{Colors.END}")
        print(f"Expected at: {exercise_path}")
        return
    
    print(f"{Colors.YELLOW}📝 Open the file above, fix the code, and remove '# I AM NOT DONE'{Colors.END}")
    print(f"{Colors.YELLOW}   Then run 'python postlings.py' again!{Colors.END}\n")
    print(f"{Colors.CYAN}Tip: Use 'python postlings.py --watch' for automatic testing!{Colors.END}\n")
    
    # Show hint
    hint = get_hint(next_ex["id"])
    if hint:
        print(f"{Colors.YELLOW}💡 Hint:{Colors.END} {hint}\n")

if __name__ == "__main__":
    main()

