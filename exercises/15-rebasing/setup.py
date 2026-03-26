#!/usr/bin/env python3
"""Setup for exercise: Rebasing"""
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

    # Initial commits on master
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("print('v1')\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "Initial commit"])

    with open(os.path.join(EXERCISE_DIR, "README.md"), "w") as f:
        f.write("# App\n")
    run(["git", "add", "README.md"])
    run(["git", "commit", "-m", "Add README"])

    # Feature branch with 2 commits
    run(["git", "checkout", "-b", "feature"])

    with open(os.path.join(EXERCISE_DIR, "feature.py"), "w") as f:
        f.write("def login():\n    pass\n")
    run(["git", "add", "feature.py"])
    run(["git", "commit", "-m", "Add login"])

    with open(os.path.join(EXERCISE_DIR, "feature.py"), "a") as f:
        f.write("\ndef logout():\n    pass\n")
    run(["git", "add", "feature.py"])
    run(["git", "commit", "-m", "Add logout"])

    # Add a commit on master to make branches diverge
    run(["git", "checkout", "master"])
    with open(os.path.join(EXERCISE_DIR, "config.py"), "w") as f:
        f.write("DEBUG = True\n")
    run(["git", "add", "config.py"])
    run(["git", "commit", "-m", "Add config"])

    # Switch to feature so student starts there
    run(["git", "checkout", "feature"])

    print("Exercise ready! Feature branch has diverged from master — time to rebase.")

if __name__ == "__main__":
    setup()
