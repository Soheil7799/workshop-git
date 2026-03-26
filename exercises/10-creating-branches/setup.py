#!/usr/bin/env python3
"""Setup for exercise: Creating Branches"""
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

    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("print('Hello World')\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "Initial commit"])

    with open(os.path.join(EXERCISE_DIR, "README.md"), "w") as f:
        f.write("# My App\n")
    run(["git", "add", "README.md"])
    run(["git", "commit", "-m", "Add README"])

    print("Exercise ready! 2 commits on master, ready for branching.")

if __name__ == "__main__":
    setup()
