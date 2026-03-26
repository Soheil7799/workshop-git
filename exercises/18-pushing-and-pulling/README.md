# Pushing and Pulling

## Setup

Run the workshop tool or:

```bash
python setup.py
```

This creates two clones simulating two developers:
- `exercise/john` — John's workspace
- `exercise/amy` — Amy's workspace

## Task

1. Navigate to `exercise/amy`
2. Run `git log --oneline` — Amy only has the initial commit
3. John has pushed new work! Pull it: `git pull`
4. Verify: `git log --oneline` — you should see John's commits
5. As Amy: create a new file, commit, and push:
   ```bash
   echo "Amy's feature" > amy-feature.txt
   git add amy-feature.txt
   git commit -m "Add Amy's feature"
   git push
   ```
6. Navigate to `exercise/john`
7. Pull Amy's changes: `git pull`
8. Verify both folders now have the same history: `git log --oneline`

## Useful Commands

```bash
git push                    # Push commits to remote
git pull                    # Fetch + merge from remote
git log --oneline           # View history
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
cd exercise/amy

# 3
git pull

# 4
git log --oneline

# 5
echo "Amy's feature" > amy-feature.txt
git add amy-feature.txt
git commit -m "Add Amy's feature"
git push

# 6
cd ../john

# 7
git pull

# 8
git log --oneline
```

</details>
