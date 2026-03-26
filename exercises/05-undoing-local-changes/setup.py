#!/usr/bin/env python3
"""Setup for exercise: Undoing Local Changes"""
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

    # Initial commit
    with open(os.path.join(EXERCISE_DIR, "file1.txt"), "w") as f:
        f.write("original content\n")
    with open(os.path.join(EXERCISE_DIR, "file2.txt"), "w") as f:
        f.write("important data\n")
    run(["git", "add", "."])
    run(["git", "commit", "-m", "Initial commit"])

    # Modify file1.txt (unstaged)
    with open(os.path.join(EXERCISE_DIR, "file1.txt"), "a") as f:
        f.write("unwanted change\n")

    # Modify file2.txt and stage it
    with open(os.path.join(EXERCISE_DIR, "file2.txt"), "a") as f:
        f.write("accidental edit\n")
    run(["git", "add", "file2.txt"])

    # Create untracked file
    with open(os.path.join(EXERCISE_DIR, "temp.txt"), "w") as f:
        f.write("temporary junk\n")

    print("Exercise ready! You have unstaged, staged, and untracked changes to undo.")

if __name__ == "__main__":
    setup()
