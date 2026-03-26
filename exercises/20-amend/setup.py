#!/usr/bin/env python3
"""Setup for exercise: Amend"""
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

    # Good first commit
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("print('hello')\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "Initial commit"])

    # Second commit with typo in message and missing file
    with open(os.path.join(EXERCISE_DIR, "feature.py"), "w") as f:
        f.write("def new_feature():\n    return 'amazing'\n")
    run(["git", "add", "feature.py"])
    run(["git", "commit", "-m", "Add nwe feature"])  # Intentional typo

    # File that should have been in the last commit
    with open(os.path.join(EXERCISE_DIR, "forgotten.txt"), "w") as f:
        f.write("This file was supposed to be in the last commit!\n")

    print("Exercise ready! The last commit has a typo and a missing file.")

if __name__ == "__main__":
    setup()
