#!/usr/bin/env python3
"""Setup for exercise: Detached HEAD"""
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

    # Commit 1
    with open(os.path.join(EXERCISE_DIR, "readme.txt"), "w") as f:
        f.write("Project started\n")
    run(["git", "add", "readme.txt"])
    run(["git", "commit", "-m", "Add readme"])

    # Commit 2
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("print('version 1')\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "Add app"])

    # Commit 3
    with open(os.path.join(EXERCISE_DIR, "utils.py"), "w") as f:
        f.write("def helper(): pass\n")
    run(["git", "add", "utils.py"])
    run(["git", "commit", "-m", "Add utils"])

    # Commit 4
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("print('version 2')\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "Update app to v2"])

    print("Exercise ready! 4 commits to explore in detached HEAD mode.")

if __name__ == "__main__":
    setup()
