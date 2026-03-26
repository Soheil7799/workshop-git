# Amend

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. Run `git log --oneline` — notice the typo in the last commit ("Add nwe feature")
2. There's also a `forgotten.txt` that should have been in that commit
3. Stage the forgotten file: `git add forgotten.txt`
4. Amend the commit with a fixed message: `git commit --amend -m "Add new feature"`
5. Check `git log --oneline` — the message is fixed
6. Check `git show HEAD --stat` — `forgotten.txt` is now in the commit
7. **Warning**: Never amend commits that have been pushed to a shared repository!

## Useful Commands

```bash
git commit --amend                  # Amend the last commit (opens editor)
git commit --amend -m "message"     # Amend with new message
git commit --amend --no-edit        # Amend without changing message
git show HEAD --stat                # See files in the last commit
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git log --oneline

# 3
git add forgotten.txt

# 4
git commit --amend -m "Add new feature"

# 5
git log --oneline
# Message now says "Add new feature"

# 6
git show HEAD --stat
# forgotten.txt is now included
```

</details>
