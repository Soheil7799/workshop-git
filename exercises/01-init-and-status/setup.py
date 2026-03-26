#!/usr/bin/env python3
"""Setup for exercise: Init and Status"""
import os
import shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
EXERCISE_DIR = os.path.join(SCRIPT_DIR, "exercise")

def setup():
    if os.path.exists(EXERCISE_DIR):
        shutil.rmtree(EXERCISE_DIR)
    os.makedirs(EXERCISE_DIR)

    with open(os.path.join(EXERCISE_DIR, "file1.txt"), "w") as f:
        f.write("hello\n")
    with open(os.path.join(EXERCISE_DIR, "file2.txt"), "w") as f:
        f.write("world\n")

    print("Exercise ready! No git repo yet — you will create one.")

if __name__ == "__main__":
    setup()
