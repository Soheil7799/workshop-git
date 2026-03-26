#!/usr/bin/env python3
"""Setup for exercise: Bisect"""
import os
import subprocess
import shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
EXERCISE_DIR = os.path.join(SCRIPT_DIR, "exercise")

def run(cmd):
    subprocess.run(cmd, cwd=EXERCISE_DIR, capture_output=True)

def setup():
    if os.path.exists(EXERCISE_DIR):
        shutil.rmtree(EXERCISE_DIR)
    os.makedirs(EXERCISE_DIR)

    run(["git", "init"])
    run(["git", "config", "user.name", "Workshop Bot"])
    run(["git", "config", "user.email", "bot@workshop.local"])

    # Create test script
    test_script = os.path.join(EXERCISE_DIR, "test.sh")
    with open(test_script, "w") as f:
        f.write('#!/bin/bash\nif grep -q "BUG" program.txt 2>/dev/null; then\n  echo "FAIL: Bug detected!"\n  exit 1\nelse\n  echo "PASS: All good."\n  exit 0\nfi\n')
    os.chmod(test_script, 0o755)

    # Create program.txt with initial content
    with open(os.path.join(EXERCISE_DIR, "program.txt"), "w") as f:
        f.write("line 1: setup\n")
    run(["git", "add", "."])
    run(["git", "commit", "-m", "Commit 1: initial setup"])

    # Create 19 more commits; commit 12 introduces the bug
    for i in range(2, 21):
        with open(os.path.join(EXERCISE_DIR, "program.txt"), "a") as f:
            if i == 12:
                f.write(f"line {i}: BUG_INTRODUCED_HERE\n")
            else:
                f.write(f"line {i}: feature {i}\n")
        run(["git", "add", "program.txt"])
        run(["git", "commit", "-m", f"Commit {i}: add feature {i}"])

    print("Exercise ready! A bug is hiding in one of 20 commits. Use bisect to find it.")

if __name__ == "__main__":
    setup()
