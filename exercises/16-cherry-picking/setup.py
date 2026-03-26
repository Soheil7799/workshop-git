#!/usr/bin/env python3
"""Setup for exercise: Cherry Picking"""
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
        f.write("print('My App')\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "Initial commit"])

    # Feature branch with 3 commits
    run(["git", "checkout", "-b", "feature"])

    with open(os.path.join(EXERCISE_DIR, "login.py"), "w") as f:
        f.write("def login():\n    pass\n")
    run(["git", "add", "login.py"])
    run(["git", "commit", "-m", "Add login"])

    with open(os.path.join(EXERCISE_DIR, "logout.py"), "w") as f:
        f.write("def logout():\n    pass\n")
    run(["git", "add", "logout.py"])
    run(["git", "commit", "-m", "Add logout"])

    with open(os.path.join(EXERCISE_DIR, "profile.py"), "w") as f:
        f.write("def profile():\n    pass\n")
    run(["git", "add", "profile.py"])
    run(["git", "commit", "-m", "Add profile"])

    # Back to master
    run(["git", "checkout", "master"])

    print("Exercise ready! Cherry-pick the commit you need from the feature branch.")

if __name__ == "__main__":
    setup()
