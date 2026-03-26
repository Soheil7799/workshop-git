#!/usr/bin/env python3
"""Setup for exercise: Reflog"""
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
        f.write("Content A\n")
    run(["git", "add", "file-a.txt"])
    run(["git", "commit", "-m", "Commit A"])

    # Commit B
    with open(os.path.join(EXERCISE_DIR, "file-b.txt"), "w") as f:
        f.write("Content B\n")
    run(["git", "add", "file-b.txt"])
    run(["git", "commit", "-m", "Commit B"])

    # Commit C
    with open(os.path.join(EXERCISE_DIR, "file-c.txt"), "w") as f:
        f.write("Content C\n")
    run(["git", "add", "file-c.txt"])
    run(["git", "commit", "-m", "Commit C"])

    # Commit D
    with open(os.path.join(EXERCISE_DIR, "file-d.txt"), "w") as f:
        f.write("Content D\n")
    run(["git", "add", "file-d.txt"])
    run(["git", "commit", "-m", "Commit D"])

    # "Lose" the last 2 commits with hard reset
    run(["git", "reset", "--hard", "HEAD~2"])

    print("Exercise ready! 2 commits were 'lost' by a hard reset. Use reflog to recover them!")

if __name__ == "__main__":
    setup()
