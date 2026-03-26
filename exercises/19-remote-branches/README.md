# Remote Branches

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise/local`

## Task

1. List remote branches: `git branch -r`
2. List all branches with tracking info: `git branch -vv`
3. You have a local `feature/dashboard` branch. Push it to the remote: `git push -u origin feature/dashboard`
4. List remote branches again — what changed?
5. Switch to master: `git switch master`
6. Verify the remote branch exists: `git branch -r`
7. Delete the remote branch: `git push -d origin feature/dashboard`
8. Verify it's gone: `git branch -r`

## Useful Commands

```bash
git branch -r                           # List remote branches
git branch -vv                          # Show tracking info
git push -u origin <branch>             # Push and set upstream tracking
git push -d origin <branch>             # Delete a remote branch
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git branch -r

# 2
git branch -vv

# 3
git push -u origin feature/dashboard

# 4
git branch -r
# Now shows origin/feature/dashboard

# 5
git switch master

# 6
git branch -r

# 7
git push -d origin feature/dashboard

# 8
git branch -r
# feature/dashboard is gone
```

</details>
