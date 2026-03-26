# Init and Status

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. Look at the files in the directory. What do you see?
2. Initialize a git repository with `git init`
3. Run `git status` — what does it show?
4. Run `git status -s` — what's the difference?
5. What does the `??` symbol mean in the short status?

## Useful Commands

```bash
git init                # Initialize a new git repository
git status              # Show working tree status
git status -s           # Short status format
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
ls

# 2
git init

# 3
git status
# Shows two untracked files

# 4
git status -s
# Shows ?? before each file — shorter output

# 5
# ?? means the file is untracked (not known to git)
```

</details>
