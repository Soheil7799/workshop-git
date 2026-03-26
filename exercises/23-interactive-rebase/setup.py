#!/usr/bin/env python3
"""Setup for exercise: Interactive Rebase"""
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

    # Commit 1 — WIP
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("# My App\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "WIP"])

    # Commit 2 — fix typo
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("# My Application\n")
    run(["git", "add", "app.py"])
    run(["git", "commit", "-m", "fix typo"])

    # Commit 3 — Add login feature
    with open(os.path.join(EXERCISE_DIR, "login.py"), "w") as f:
        f.write("def login(user, password):\n    return True\n")
    run(["git", "add", "login.py"])
    run(["git", "commit", "-m", "Add login feature"])

    # Commit 4 — oops forgot file
    with open(os.path.join(EXERCISE_DIR, "login_config.py"), "w") as f:
        f.write("MAX_ATTEMPTS = 3\nTIMEOUT = 300\n")
    run(["git", "add", "login_config.py"])
    run(["git", "commit", "-m", "oops forgot file"])

    # Commit 5 — Add login tests
    with open(os.path.join(EXERCISE_DIR, "test_login.py"), "w") as f:
        f.write("def test_login():\n    assert login('admin', 'pass') == True\n")
    run(["git", "add", "test_login.py"])
    run(["git", "commit", "-m", "Add login tests"])

    print("Exercise ready! 5 messy commits to clean up with interactive rebase.")

if __name__ == "__main__":
    setup()
