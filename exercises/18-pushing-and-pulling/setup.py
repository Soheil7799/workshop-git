#!/usr/bin/env python3
"""Setup for exercise: Pushing and Pulling"""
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
    john_dir = os.path.join(EXERCISE_DIR, "john")
    amy_dir = os.path.join(EXERCISE_DIR, "amy")

    # Create bare remote
    subprocess.run(["git", "init", "--bare", remote_dir], capture_output=True)

    # Clone for John
    subprocess.run(["git", "clone", remote_dir, john_dir], capture_output=True)
    run(["git", "config", "user.name", "John"], cwd=john_dir)
    run(["git", "config", "user.email", "john@example.com"], cwd=john_dir)

    # John makes initial commit and pushes
    with open(os.path.join(john_dir, "project.txt"), "w") as f:
        f.write("Project started\n")
    run(["git", "add", "project.txt"], cwd=john_dir)
    run(["git", "commit", "-m", "Start project"], cwd=john_dir)
    run(["git", "push", "origin", "master"], cwd=john_dir)

    # Clone for Amy
    subprocess.run(["git", "clone", remote_dir, amy_dir], capture_output=True)
    run(["git", "config", "user.name", "Amy"], cwd=amy_dir)
    run(["git", "config", "user.email", "amy@example.com"], cwd=amy_dir)

    # John makes more commits and pushes (Amy is now behind)
    with open(os.path.join(john_dir, "john-feature.txt"), "w") as f:
        f.write("John's awesome feature\n")
    run(["git", "add", "john-feature.txt"], cwd=john_dir)
    run(["git", "commit", "-m", "Add John's feature"], cwd=john_dir)
    run(["git", "push"], cwd=john_dir)

    print("Exercise ready! Two developers (John and Amy) sharing a remote repo.")

if __name__ == "__main__":
    setup()
