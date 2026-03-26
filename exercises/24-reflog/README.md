# Reflog

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

Someone did a `git reset --hard` and "lost" 2 commits. Your job is to recover them.

1. Run `git log --oneline` — you only see 2 commits. But there were 4!
2. Run `git reflog` — this shows **all** movements of HEAD, including the "lost" ones
3. Find the hash of the commit before the reset (should say something like "commit: Commit D")
4. Recover the lost commits: `git reset --hard <hash>`
5. Run `git log --oneline` — all 4 commits are back!

> **Lesson**: `reflog` is your safety net. Even after a hard reset, commits aren't truly gone — until git garbage-collects them (usually after 30 days).

## Useful Commands

```bash
git reflog                  # Show all HEAD movements
git reflog show <branch>    # Show movements of a specific branch
git reset --hard <hash>     # Move HEAD to a specific commit
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git log --oneline
# Only 2 commits

# 2
git reflog
# Shows all movements, including the lost commits

# 3
# Look for "Commit D" in the reflog — note its hash

# 4
git reset --hard <hash-of-commit-D>

# 5
git log --oneline
# All 4 commits restored!
```

</details>
