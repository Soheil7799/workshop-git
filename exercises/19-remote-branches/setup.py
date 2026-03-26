#!/usr/bin/env python3
"""Setup for exercise: Remote Branches"""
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

    # Create bare remote
    subprocess.run(["git", "init", "--bare", remote_dir], capture_output=True)

    # Clone
    subprocess.run(["git", "clone", remote_dir, local_dir], capture_output=True)
    run(["git", "config", "user.name", "Workshop Bot"], cwd=local_dir)
    run(["git", "config", "user.email", "bot@workshop.local"], cwd=local_dir)

    # Initial commit and push
    with open(os.path.join(local_dir, "app.py"), "w") as f:
        f.write("print('hello')\n")
    run(["git", "add", "app.py"], cwd=local_dir)
    run(["git", "commit", "-m", "Initial commit"], cwd=local_dir)
    run(["git", "push", "origin", "master"], cwd=local_dir)

    # Create feature branch with commits (not pushed yet)
    run(["git", "checkout", "-b", "feature/dashboard"], cwd=local_dir)
    with open(os.path.join(local_dir, "dashboard.py"), "w") as f:
        f.write("def render_dashboard():\n    return 'Dashboard'\n")
    run(["git", "add", "dashboard.py"], cwd=local_dir)
    run(["git", "commit", "-m", "Add dashboard"], cwd=local_dir)

    with open(os.path.join(local_dir, "dashboard.py"), "a") as f:
        f.write("\ndef get_stats():\n    return {'users': 42}\n")
    run(["git", "add", "dashboard.py"], cwd=local_dir)
    run(["git", "commit", "-m", "Add dashboard stats"], cwd=local_dir)

    print("Exercise ready! A local branch waiting to be pushed to the remote.")

if __name__ == "__main__":
    setup()
