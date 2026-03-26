#!/usr/bin/env python3
"""Setup for exercise: Ignoring Files"""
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
    with open(os.path.join(EXERCISE_DIR, "README.md"), "w") as f:
        f.write("# My Project\n")
    run(["git", "add", "README.md"])
    run(["git", "commit", "-m", "Initial commit"])

    # Create various files
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("print('Hello World')\n")
    with open(os.path.join(EXERCISE_DIR, "config.py"), "w") as f:
        f.write("DEBUG = True\n")
    with open(os.path.join(EXERCISE_DIR, "debug.log"), "w") as f:
        f.write("2024-01-01 DEBUG: starting app\n")
    with open(os.path.join(EXERCISE_DIR, "error.log"), "w") as f:
        f.write("2024-01-01 ERROR: something broke\n")
    with open(os.path.join(EXERCISE_DIR, ".env"), "w") as f:
        f.write("SECRET_KEY=supersecret123\nDB_PASSWORD=hunter2\n")

    pycache = os.path.join(EXERCISE_DIR, "__pycache__")
    os.makedirs(pycache)
    with open(os.path.join(pycache, "app.cpython-311.pyc"), "w") as f:
        f.write("bytecode\n")

    print("Exercise ready! Lots of files that shouldn't be tracked.")

if __name__ == "__main__":
    setup()
