#!/usr/bin/env python3
"""Setup for exercise: Browsing History"""
import os
import subprocess
import shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
EXERCISE_DIR = os.path.join(SCRIPT_DIR, "exercise")

def run(cmd, **kwargs):
    subprocess.run(cmd, cwd=EXERCISE_DIR, capture_output=True, **kwargs)

def commit_as(name, email, message):
    run(["git", "commit", "-m", message],
        env={**os.environ, "GIT_AUTHOR_NAME": name, "GIT_AUTHOR_EMAIL": email,
             "GIT_COMMITTER_NAME": name, "GIT_COMMITTER_EMAIL": email})

def setup():
    if os.path.exists(EXERCISE_DIR):
        shutil.rmtree(EXERCISE_DIR)
    os.makedirs(EXERCISE_DIR)

    run(["git", "init"])
    run(["git", "config", "user.name", "Workshop Bot"])
    run(["git", "config", "user.email", "bot@workshop.local"])

    # Commit 1 — Alice
    with open(os.path.join(EXERCISE_DIR, "README.md"), "w") as f:
        f.write("# My App\n\nA simple application.\n")
    run(["git", "add", "README.md"])
    commit_as("Alice", "alice@example.com", "Initial project setup")

    # Commit 2 — Alice
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("def main():\n    print('Hello')\n\nif __name__ == '__main__':\n    main()\n")
    run(["git", "add", "app.py"])
    commit_as("Alice", "alice@example.com", "Add main feature entry point")

    # Commit 3 — Bob
    with open(os.path.join(EXERCISE_DIR, "utils.py"), "w") as f:
        f.write("def helper():\n    return 42\n")
    run(["git", "add", "utils.py"])
    commit_as("Bob", "bob@example.com", "Add utility helpers")

    # Commit 4 — Alice
    with open(os.path.join(EXERCISE_DIR, "config.py"), "w") as f:
        f.write("DEBUG = True\nVERSION = '1.0'\n")
    run(["git", "add", "config.py"])
    commit_as("Alice", "alice@example.com", "Add feature configuration")

    # Commit 5 — Bob
    with open(os.path.join(EXERCISE_DIR, "app.py"), "a") as f:
        f.write("\ndef greet(name):\n    return f'Hello, {name}!'\n")
    run(["git", "add", "app.py"])
    commit_as("Bob", "bob@example.com", "Add greeting function")

    print("Exercise ready! 5 commits by Alice and Bob to explore.")

if __name__ == "__main__":
    setup()
