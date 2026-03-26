#!/usr/bin/env python3
"""Setup for exercise: Blame and Tagging"""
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

    # Commit 1 — Alice creates app.py
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("# My Application\n\ndef main():\n    print('hello')\n")
    run(["git", "add", "app.py"])
    commit_as("Alice", "alice@example.com", "Create app.py")

    # Commit 2 — Bob adds a function
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("# My Application\n\ndef greet(name):\n    return f'Hello, {name}'\n\ndef main():\n    print('hello')\n")
    run(["git", "add", "app.py"])
    commit_as("Bob", "bob@example.com", "Add greet function")

    # Commit 3 — Alice updates main
    with open(os.path.join(EXERCISE_DIR, "app.py"), "w") as f:
        f.write("# My Application\n\ndef greet(name):\n    return f'Hello, {name}'\n\ndef main():\n    print(greet('World'))\n\nif __name__ == '__main__':\n    main()\n")
    run(["git", "add", "app.py"])
    commit_as("Alice", "alice@example.com", "Update main to use greet")

    print("Exercise ready! A file with multiple authors to blame and tag.")

if __name__ == "__main__":
    setup()
