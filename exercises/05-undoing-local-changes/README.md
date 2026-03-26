# Undoing Local Changes

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. Run `git status` — understand the three types of changes present:
   - file1.txt is modified (unstaged)
   - file2.txt is modified (staged)
   - temp.txt is untracked
2. Discard the unstaged changes to file1.txt: `git restore file1.txt`
3. Verify file1.txt is back to its committed state with `cat file1.txt`
4. Unstage file2.txt: `git restore --staged file2.txt`
5. Now discard those working directory changes too: `git restore file2.txt`
6. Remove the untracked file: `git clean -fd`
7. Verify everything is clean: `git status`

## Useful Commands

```bash
git restore <file>              # Discard unstaged changes
git restore --staged <file>     # Unstage a file (keep changes in working dir)
git clean -fd                   # Remove untracked files and directories
git clean -n                    # Dry run — show what would be removed
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git status

# 2
git restore file1.txt

# 3
cat file1.txt
# Shows original content only

# 4
git restore --staged file2.txt

# 5
git restore file2.txt

# 6
git clean -fd

# 7
git status
# Nothing to commit, working tree clean
```

</details>
