# Ignoring Files

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. Run `git status` — notice all the untracked files
2. Create a `.gitignore` file that ignores:
   - All `.log` files
   - The `.env` file
   - The `__pycache__/` directory
3. Run `git status` again — which files are no longer shown?
4. Stage and commit `.gitignore` along with `app.py` and `config.py`
5. Try `git add debug.log` — what happens?
6. What would you do if you wanted to track a specific `.log` file despite the rule?

## Useful Commands

```bash
# .gitignore patterns:
*.log               # Ignore all .log files
.env                # Ignore .env file
__pycache__/        # Ignore a directory
!important.log      # Exception: DO track this file
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git status

# 2 — Create .gitignore with this content:
# *.log
# .env
# __pycache__/

# 3
git status
# Only app.py, config.py, and .gitignore shown

# 4
git add .gitignore app.py config.py
git commit -m "Add app, config, and gitignore"

# 5
git add debug.log
# Error: file is ignored. Use -f to force.

# 6
# Add an exception in .gitignore:
# !specific-file.log
```

</details>
