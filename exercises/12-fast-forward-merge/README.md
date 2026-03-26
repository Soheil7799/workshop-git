# Fast-Forward Merge

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. View the graph: `git log --oneline --all --graph`
2. Notice that master has not moved since the `feature` branch was created
3. Merge the feature branch: `git merge feature`
4. What kind of merge happened? (Hint: check the output — "Fast-forward")
5. View the graph again — what does it look like now?
6. Delete the merged branch: `git branch -d feature`

> A **fast-forward merge** happens when the current branch has no new commits since the branch point. Git simply moves the pointer forward — no merge commit is created.

## Useful Commands

```bash
git merge <branch>              # Merge a branch into current
git merge --no-ff <branch>      # Force a merge commit (no fast-forward)
git branch -d <branch>          # Delete a merged branch
git log --oneline --all --graph # Visualize branches
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git log --oneline --all --graph

# 3
git merge feature
# Output says "Fast-forward"

# 5
git log --oneline --all --graph
# Linear history — master caught up to feature

# 6
git branch -d feature
```

</details>
