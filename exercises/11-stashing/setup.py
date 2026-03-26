#!/usr/bin/env python3
"""Setup for exercise: Stashing"""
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
        f.write("def main():\n    print('hello')\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "Initial commit"])

    # Simulate work in progress (uncommitted changes)
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("def main():\n    print('hello')\n\ndef new_feature():\n    # work in progress...\n    pass\n")

    print("Exercise ready! You have uncommitted work that needs to be stashed.")

if __name__ == "__main__":
    setup()
