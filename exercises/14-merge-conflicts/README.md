# Merge Conflicts

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. View the graph: `git log --oneline --all --graph`
2. You're on master. Try to merge: `git merge feature`
3. Git reports a conflict! Open `greeting.txt` — look at the conflict markers
4. The file contains:
   ```
   <<<<<<< HEAD
   hello everyone
   =======
   hello world
   >>>>>>> feature
   ```
5. Edit the file to resolve the conflict — pick one version or combine them
6. Remove **all** conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`)
7. Stage the resolved file: `git add greeting.txt`
8. Complete the merge: `git commit`
9. Verify with `git log --oneline --all --graph`

## Useful Commands

```bash
git merge <branch>          # Start a merge
git status                  # Shows which files have conflicts
git add <file>              # Mark a file as resolved
git commit                  # Complete the merge
git merge --abort           # Cancel the merge and go back
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git log --oneline --all --graph

# 2
git merge feature
# CONFLICT in greeting.txt

# 5-6 — Edit greeting.txt, for example:
# hello everyone and the world

# 7
git add greeting.txt

# 8
git commit
# Accept the default merge message

# 9
git log --oneline --all --graph
```

</details>
