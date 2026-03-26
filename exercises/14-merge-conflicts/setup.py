#!/usr/bin/env python3
"""Setup for exercise: Merge Conflicts"""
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
    with open(os.path.join(EXERCISE_DIR, "greeting.txt"), "w") as f:
        f.write("hello\n")
    run(["git", "add", "greeting.txt"])
    run(["git", "commit", "-m", "Add greeting"])

    # Feature branch changes the line
    run(["git", "checkout", "-b", "feature"])
    with open(os.path.join(EXERCISE_DIR, "greeting.txt"), "w") as f:
        f.write("hello world\n")
    run(["git", "add", "greeting.txt"])
    run(["git", "commit", "-m", "Change greeting to hello world"])

    # Master changes the same line differently
    run(["git", "checkout", "master"])
    with open(os.path.join(EXERCISE_DIR, "greeting.txt"), "w") as f:
        f.write("hello everyone\n")
    run(["git", "add", "greeting.txt"])
    run(["git", "commit", "-m", "Change greeting to hello everyone"])

    print("Exercise ready! Both branches changed the same line — conflict guaranteed.")

if __name__ == "__main__":
    setup()
