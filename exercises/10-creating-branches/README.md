# Creating Branches

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

1. List all branches: `git branch`
2. Create a new branch called `feature/login` (don't switch to it yet): `git branch feature/login`
3. List branches again — which one is active (marked with `*`)?
4. Switch to the new branch: `git switch feature/login`
5. Create a file `login.py`, stage and commit it
6. Switch back to master — does `login.py` exist here?
7. View commits across all branches: `git log --oneline --all --graph`
8. Create and switch to a branch in one command: `git switch -c feature/signup`

## Useful Commands

```bash
git branch                      # List branches
git branch <name>               # Create a branch
git switch <name>               # Switch to a branch
git switch -c <name>            # Create and switch in one step
git branch -d <name>            # Delete a branch
git log --oneline --all --graph # View all branches visually
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 1
git branch

# 2
git branch feature/login

# 3
git branch
# * master — still on master

# 4
git switch feature/login

# 5
echo "def login(): pass" > login.py
git add login.py
git commit -m "Add login"

# 6
git switch master
ls
# login.py does NOT exist on master

# 7
git log --oneline --all --graph

# 8
git switch -c feature/signup
```

</details>
