# Three-Way Merge

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. View the graph: `git log --oneline --all --graph` — notice the branches diverged
2. You're on master. Merge the feature branch: `git merge feature`
3. What happened? Git created a **merge commit** (not fast-forward). Why?
4. View the graph again — notice the merge commit joining both branches
5. Check that both `feature.py` and `docs.txt` exist
6. View the merge commit: `git show HEAD` — notice it has two parents
7. Delete the merged branch: `git branch -d feature`

> A **three-way merge** happens when both branches have new commits. Git creates a new "merge commit" that combines both branches.

## Useful Commands

```bash
git merge <branch>              # Merge a branch
git log --oneline --all --graph # Visualize the merge
git show HEAD                   # See the merge commit details
git branch --merged             # List branches merged into current
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git log --oneline --all --graph

# 2
git merge feature

# 4
git log --oneline --all --graph

# 5
ls
# Both feature.py and docs.txt exist

# 6
git show HEAD

# 7
git branch -d feature
```

</details>
