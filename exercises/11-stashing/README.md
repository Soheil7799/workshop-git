# Stashing

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. Check `git status` — you have uncommitted changes
2. Stash them: `git stash push -m "work in progress"`
3. Check `git status` — it's clean now
4. List your stashes: `git stash list`
5. Create a branch `hotfix`, switch to it, create a file, commit it, switch back to master
6. Apply your stashed changes: `git stash apply`
7. Check that your changes are back: `git status`
8. Drop the stash: `git stash drop`
9. Verify the stash list is empty: `git stash list`

## Useful Commands

```bash
git stash push -m "message"     # Stash changes with a description
git stash list                  # List all stashes
git stash apply                 # Apply the latest stash (keep it)
git stash apply stash@{1}      # Apply a specific stash
git stash drop                  # Remove the latest stash
git stash pop                   # Apply + drop in one step
git stash clear                 # Remove all stashes
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git status

# 2
git stash push -m "work in progress"

# 3
git status
# Clean

# 4
git stash list

# 5
git switch -c hotfix
echo "fix" > hotfix.txt
git add hotfix.txt
git commit -m "Apply hotfix"
git switch master

# 6
git stash apply

# 7
git status

# 8
git stash drop

# 9
git stash list
# Empty
```

</details>
