# Rebasing

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. View the graph: `git log --oneline --all --graph` — branches have diverged
2. You're on the `feature` branch. Rebase onto master: `git rebase master`
3. View the graph again — what changed? The feature commits are now on top of master
4. Notice the history is now linear (no fork)
5. Switch to master: `git switch master`
6. Merge feature (it will be a fast-forward now): `git merge feature`
7. View the final graph — clean linear history!
8. Delete the feature branch: `git branch -d feature`

> **Rebase** replays your commits on top of another branch — creating a cleaner, linear history. **Never rebase commits that have been pushed and shared with others.**

## Useful Commands

```bash
git rebase <branch>             # Rebase current branch onto <branch>
git rebase --abort              # Cancel a rebase in progress
git log --oneline --all --graph # Visualize the result
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git log --oneline --all --graph

# 2
git rebase master

# 3
git log --oneline --all --graph
# Feature commits are now after master's commits

# 5
git switch master

# 6
git merge feature
# Fast-forward!

# 7
git log --oneline --all --graph

# 8
git branch -d feature
```

</details>
