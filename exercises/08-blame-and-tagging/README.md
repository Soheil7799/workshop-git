# Blame and Tagging

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. Run `git blame app.py` — who wrote each line?
2. Find which commit changed line 3
3. Use `git show <hash>` to see the full commit that changed that line
4. Create a tag called `v1.0` on the current commit: `git tag v1.0`
5. View all tags: `git tag`
6. View the log — notice the tag: `git log --oneline`
7. Delete the tag: `git tag -d v1.0`
8. Create a tag `v0.1` on the first commit: `git tag v0.1 <first-commit-hash>`

## Useful Commands

```bash
git blame <file>            # Show who changed each line
git tag <name>              # Tag the current commit
git tag <name> <hash>       # Tag a specific commit
git tag                     # List all tags
git tag -d <name>           # Delete a tag
git log --oneline           # Shows tags next to commits
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git blame app.py
# Shows author and commit hash for each line

# 2
# Look at the hash next to line 3 in the blame output

# 3
git show <hash-from-line-3>

# 4
git tag v1.0

# 5
git tag

# 6
git log --oneline
# Shows (tag: v1.0) next to HEAD

# 7
git tag -d v1.0

# 8
git log --oneline
# Find the first commit hash
git tag v0.1 <first-commit-hash>
```

</details>
