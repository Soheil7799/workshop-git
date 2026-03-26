# Staging and Committing

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. Check the status — what state are the files in?
2. Stage `file1.txt` using `git add file1.txt`
3. Check the status again — what changed?
4. Create a commit with message "Add file1"
5. Stage and commit `file2.txt`
6. Run `git log` — what do you see?

## Useful Commands

```bash
git add <file>              # Stage a file
git add .                   # Stage everything
git commit -m "message"     # Create a commit
git log                     # View commit history
git status                  # Check current state
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git status
# Both files are untracked

# 2
git add file1.txt

# 3
git status
# file1.txt is staged (green), file2.txt is still untracked

# 4
git commit -m "Add file1"

# 5
git add file2.txt
git commit -m "Add file2"

# 6
git log
# Shows two commits
```

</details>
