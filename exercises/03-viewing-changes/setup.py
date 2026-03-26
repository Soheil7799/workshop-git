#!/usr/bin/env python3
"""Setup for exercise: Viewing Changes"""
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

    # Initial commit with file1.txt
    with open(os.path.join(EXERCISE_DIR, "file1.txt"), "w") as f:
        f.write("hello\n")
    run(["git", "add", "file1.txt"])
    run(["git", "commit", "-m", "Initial commit"])

    # Modify file1.txt (unstaged)
    with open(os.path.join(EXERCISE_DIR, "file1.txt"), "a") as f:
        f.write("world\n")

    # Create and stage file2.txt
    with open(os.path.join(EXERCISE_DIR, "file2.txt"), "w") as f:
        f.write("new file content\n")
    run(["git", "add", "file2.txt"])

    print("Exercise ready! You have both staged and unstaged changes.")

if __name__ == "__main__":
    setup()
