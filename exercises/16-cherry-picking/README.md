# Cherry Picking

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. View the log of all branches: `git log --oneline --all`
2. You're on master. You want **only** the "Add logout" commit from the feature branch
3. Find the hash of the "Add logout" commit
4. Cherry-pick it: `git cherry-pick <hash>`
5. Check `git log --oneline` — the commit is now on master
6. Check that only `logout.py` was brought over (not `login.py` or `profile.py`)
7. View the graph: `git log --oneline --all --graph`

> **Cherry-pick** copies a specific commit from one branch to another — without merging the entire branch.

## Useful Commands

```bash
git cherry-pick <hash>          # Apply a specific commit to current branch
git log --oneline --all         # See commits across all branches
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git log --oneline --all

# 3
# Find the hash of "Add logout" in the log

# 4
git cherry-pick <hash>

# 5
git log --oneline

# 6
ls
# logout.py exists, login.py and profile.py do not

# 7
git log --oneline --all --graph
```

</details>
