#!/usr/bin/env python3
"""Setup for exercise: Reset"""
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

    # Commit A
    with open(os.path.join(EXERCISE_DIR, "file-a.txt"), "w") as f:
        f.write("Content from commit A\n")
    run(["git", "add", "file-a.txt"])
    run(["git", "commit", "-m", "Commit A: add file-a"])

    # Commit B
    with open(os.path.join(EXERCISE_DIR, "file-b.txt"), "w") as f:
        f.write("Content from commit B\n")
    run(["git", "add", "file-b.txt"])
    run(["git", "commit", "-m", "Commit B: add file-b"])

    # Commit C
    with open(os.path.join(EXERCISE_DIR, "file-c.txt"), "w") as f:
        f.write("Content from commit C\n")
    run(["git", "add", "file-c.txt"])
    run(["git", "commit", "-m", "Commit C: add file-c"])

    print("Exercise ready! 3 commits (A, B, C) to practice reset on.")

if __name__ == "__main__":
    setup()
