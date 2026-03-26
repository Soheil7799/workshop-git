# Browsing History

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. View the full commit log: `git log`
2. View a compact log: `git log --oneline`
3. Show the details of the last commit: `git show HEAD`
4. Show the second-to-last commit: `git show HEAD~1`
5. View which files changed in each commit: `git log --stat`
6. View the actual code changes: `git log --patch`
7. Show only commits by "Alice": `git log --author="Alice"`
8. Show commits that mention "feature" in the message: `git log --grep="feature"`
9. Compare the current state with 3 commits ago: `git diff HEAD~3 HEAD`

## Useful Commands

```bash
git log                         # Full log
git log --oneline               # One line per commit
git log --stat                  # Show changed files
git log --patch                 # Show actual diffs
git log --author="Name"         # Filter by author
git log --grep="text"           # Filter by commit message
git show <commit>               # Show a specific commit
git diff <commit1> <commit2>    # Compare two commits
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git log

# 2
git log --oneline

# 3
git show HEAD

# 4
git show HEAD~1

# 5
git log --stat

# 6
git log --patch

# 7
git log --author="Alice"

# 8
git log --grep="feature"

# 9
git diff HEAD~3 HEAD
```

</details>
