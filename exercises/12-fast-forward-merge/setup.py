#!/usr/bin/env python3
"""Setup for exercise: Fast-Forward Merge"""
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

    # Initial commit on master
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("print('hello')\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "Initial commit"])

    # Create feature branch and add commits
    run(["git", "checkout", "-b", "feature"])

    with open(os.path.join(EXERCISE_DIR, "feature.py"), "w") as f:
        f.write("def login():\n    pass\n")
    run(["git", "add", "feature.py"])
    run(["git", "commit", "-m", "Add login feature"])

    with open(os.path.join(EXERCISE_DIR, "feature.py"), "a") as f:
        f.write("\ndef logout():\n    pass\n")
    run(["git", "add", "feature.py"])
    run(["git", "commit", "-m", "Add logout feature"])

    # Switch back to master (which is behind)
    run(["git", "checkout", "master"])

    print("Exercise ready! Master is behind the feature branch — perfect for fast-forward.")

if __name__ == "__main__":
    setup()
