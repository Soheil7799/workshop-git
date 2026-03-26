# Reset

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

You have 3 commits (A, B, C). You'll explore the three types of reset.

### Soft Reset
1. Run `git log --oneline` — you have 3 commits
2. Run `git reset --soft HEAD~1` — removes the last commit, keeps changes **staged**
3. Check `git status` — changes are in the staging area
4. Check `git log --oneline` — the last commit is gone
5. Re-commit: `git commit -m "Commit C (re-done)"`

### Mixed Reset (default)
6. Run `git reset HEAD~1` — removes the commit, **unstages** changes
7. Check `git status` — changes are in the working directory (unstaged)
8. Re-stage and recommit: `git add .` then `git commit -m "Commit C (re-done again)"`

### Hard Reset
9. Run `git reset --hard HEAD~1` — removes commit **AND discards all changes**
10. Check `git status` — working directory is clean, changes are **gone**!
11. **Warning**: `--hard` is destructive! The changes are lost (unless you use reflog).

## Useful Commands

```bash
git reset --soft HEAD~1     # Undo commit, keep changes staged
git reset HEAD~1            # Undo commit, unstage changes (default --mixed)
git reset --hard HEAD~1     # Undo commit, discard all changes
git log --oneline           # Check current commits
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git log --oneline

# 2 — Soft reset
git reset --soft HEAD~1
git status          # Changes staged
git log --oneline   # 2 commits
git commit -m "Commit C (re-done)"

# 6 — Mixed reset
git reset HEAD~1
git status          # Changes unstaged
git add .
git commit -m "Commit C (re-done again)"

# 9 — Hard reset
git reset --hard HEAD~1
git status          # Clean
git log --oneline   # 2 commits, C is gone for good
```

</details>
