# Revert

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. Run `git log --oneline` — identify the bad commit (message contains "bad")
2. Look at the file: `cat app.py` — notice the bad line
3. Revert the bad commit: `git revert <hash>`
4. Git opens an editor for the revert message — save and close
5. Run `git log --oneline` — notice the new revert commit on top
6. Check the file: `cat app.py` — the bad change has been undone
7. **Key difference from reset**: `revert` is safe for shared branches because it doesn't rewrite history — it creates a new commit

## Useful Commands

```bash
git revert <hash>               # Create a commit that undoes <hash>
git revert --no-commit <hash>   # Revert without auto-committing
git revert HEAD                 # Revert the last commit
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git log --oneline
# Find the commit with "bad" in the message

# 3
git revert <bad-commit-hash>
# Or if it's the second-to-last: git revert HEAD~1

# 5
git log --oneline
# New revert commit at the top

# 6
cat app.py
# Bad line is gone
```

</details>
