#!/usr/bin/env python3
"""Setup for exercise: Revert"""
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

    # Commit 1 — good
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("def main():\n    print('Hello')\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "Add main function"])

    # Commit 2 — good
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("def main():\n    print('Hello')\n\ndef helper():\n    return 42\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "Add helper function"])

    # Commit 3 — bad!
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("def main():\n    print('Hello')\n\ndef helper():\n    return 42\n\ndef bad_function():\n    # This breaks everything!\n    raise Exception('BOOM')\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "Add bad function (this is the bad commit!)"])

    # Commit 4 — good
    with open(os.path.join(EXERCISE_DIR, "README.md"), "w") as f:
        f.write("# My App\n")
    run(["git", "add", "README.md"])
    run(["git", "commit", "-m", "Add README"])

    print("Exercise ready! One of the commits introduced a bad change. Revert it!")

if __name__ == "__main__":
    setup()
