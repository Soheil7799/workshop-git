# Viewing Changes

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. Run `git status` — what do you see?
2. Run `git diff` — what does it show? (unstaged changes)
3. Run `git diff --staged` — what does it show? (staged changes)
4. Stage the changes to file1.txt
5. Run `git diff` again — what changed?
6. Run `git diff --staged` — what do you see now?
7. Create a commit with all the staged changes

## Useful Commands

```bash
git diff                # Show unstaged changes
git diff --staged       # Show staged changes (same as --cached)
git add <file>          # Stage changes
git status              # Overview of staged/unstaged/untracked
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git status
# file1.txt is modified (unstaged), file2.txt is staged (new file)

# 2
git diff
# Shows changes to file1.txt (added line)

# 3
git diff --staged
# Shows file2.txt being added

# 4
git add file1.txt

# 5
git diff
# Empty — no unstaged changes left

# 6
git diff --staged
# Shows both file1.txt changes and file2.txt addition

# 7
git commit -m "Update file1 and add file2"
```

</details>
