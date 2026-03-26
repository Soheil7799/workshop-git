#!/usr/bin/env python3
"""Setup for exercise: Cloning and Fetching"""
import os
import subprocess
import shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
EXERCISE_DIR = os.path.join(SCRIPT_DIR, "exercise")

def run(cmd, cwd):
    subprocess.run(cmd, cwd=cwd, capture_output=True)

def setup():
    if os.path.exists(EXERCISE_DIR):
        shutil.rmtree(EXERCISE_DIR)
    os.makedirs(EXERCISE_DIR)

    remote_dir = os.path.join(EXERCISE_DIR, "remote")
    local_dir = os.path.join(EXERCISE_DIR, "local")
    upstream_dir = os.path.join(EXERCISE_DIR, "_upstream_work")

    # Create bare remote
    subprocess.run(["git", "init", "--bare", remote_dir], capture_output=True)

    # Clone to local
    subprocess.run(["git", "clone", remote_dir, local_dir], capture_output=True)
    run(["git", "config", "user.name", "Workshop Bot"], cwd=local_dir)
    run(["git", "config", "user.email", "bot@workshop.local"], cwd=local_dir)

    # Make initial commits and push
    with open(os.path.join(local_dir, "app.py"), "w") as f:
        f.write("print('hello')\n")
    run(["git", "add", "app.py"], cwd=local_dir)
    run(["git", "commit", "-m", "Initial commit"], cwd=local_dir)
    run(["git", "push", "origin", "master"], cwd=local_dir)

    # Simulate someone else pushing new commits
    subprocess.run(["git", "clone", remote_dir, upstream_dir], capture_output=True)
    run(["git", "config", "user.name", "Colleague"], cwd=upstream_dir)
    run(["git", "config", "user.email", "colleague@example.com"], cwd=upstream_dir)

    with open(os.path.join(upstream_dir, "utils.py"), "w") as f:
        f.write("def helper():\n    return 42\n")
    run(["git", "add", "utils.py"], cwd=upstream_dir)
    run(["git", "commit", "-m", "Add utility module"], cwd=upstream_dir)

    with open(os.path.join(upstream_dir, "README.md"), "w") as f:
        f.write("# My Project\n\nA collaborative project.\n")
    run(["git", "add", "README.md"], cwd=upstream_dir)
    run(["git", "commit", "-m", "Add project README"], cwd=upstream_dir)
    run(["git", "push", "origin", "master"], cwd=upstream_dir)

    # Clean up the helper clone
    shutil.rmtree(upstream_dir)

    print("Exercise ready! Your local clone is behind — new commits are on the remote.")

if __name__ == "__main__":
    setup()
