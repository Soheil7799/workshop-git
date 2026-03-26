#!/usr/bin/env python3
"""Setup for exercise: Three-Way Merge"""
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
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("print('hello')\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "Initial commit"])

    # Feature branch adds feature.py
    run(["git", "checkout", "-b", "feature"])
    with open(os.path.join(EXERCISE_DIR, "feature.py"), "w") as f:
        f.write("def new_feature():\n    return 'amazing'\n")
    run(["git", "add", "feature.py"])
    run(["git", "commit", "-m", "Add new feature"])

    # Master adds docs.txt (different file — no conflict)
    run(["git", "checkout", "master"])
    with open(os.path.join(EXERCISE_DIR, "docs.txt"), "w") as f:
        f.write("Documentation for the project.\n")
    run(["git", "add", "docs.txt"])
    run(["git", "commit", "-m", "Add documentation"])

    print("Exercise ready! Both branches have diverged — a three-way merge is needed.")

if __name__ == "__main__":
    setup()
