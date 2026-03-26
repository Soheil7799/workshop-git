# Detached HEAD

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. View the log: `git log --oneline` — note the commit hashes
2. Check out the second commit using `git checkout <hash>` (use the actual hash)
3. What does the warning message say? What is a "detached HEAD"?
4. Look at the files — which ones exist? Which are missing?
5. Run `git log --oneline` — what do you notice about the history?
6. Go back to master: `git checkout master`
7. Verify all your files and commits are back

## Useful Commands

```bash
git log --oneline               # See commits and their hashes
git checkout <hash>             # Check out a specific commit
git checkout master             # Go back to the master branch
```

> **Detached HEAD** means you're not on any branch — you're looking at a specific commit. Any new commits you make here will be "orphaned" unless you create a branch.

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git log --oneline
# Note the hash of the second commit

# 2
git checkout <second-commit-hash>
# Warning about detached HEAD

# 3
# "Detached HEAD" means HEAD points to a commit, not a branch

# 4
ls
# Only files from the first two commits exist

# 5
git log --oneline
# Only shows commits up to the one you checked out

# 6
git checkout master

# 7
git log --oneline
# All 4 commits are back
ls
# All files are back
```

</details>
