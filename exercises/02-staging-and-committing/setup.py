#!/usr/bin/env python3
"""Setup for exercise: Staging and Committing"""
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

    with open(os.path.join(EXERCISE_DIR, "file1.txt"), "w") as f:
        f.write("hello\n")
    with open(os.path.join(EXERCISE_DIR, "file2.txt"), "w") as f:
        f.write("world\n")

    print("Exercise ready! Two untracked files waiting to be staged.")

if __name__ == "__main__":
    setup()
