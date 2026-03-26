# Cloning and Fetching

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise/local`

## Task

This exercise uses a local fake remote (no GitHub needed). The setup created:
- `exercise/remote` — a bare repository (simulates a server)
- `exercise/local` — your clone
- Someone has already pushed new commits to the remote that you don't have yet

1. Navigate to `exercise/local`
2. Run `git remote` and `git remote -v` — what do you see?
3. Run `git log --oneline` — note the current state
4. Someone has pushed new commits! Fetch them: `git fetch origin`
5. Run `git log --oneline --all` — you can see `origin/master` ahead
6. Compare: `git log master..origin/master` — what commits are you missing?
7. Merge the fetched changes: `git merge origin/master`
8. Verify you're up to date: `git log --oneline`

## Useful Commands

```bash
git clone <url>                 # Clone a repository
git remote -v                   # Show remotes and their URLs
git fetch origin                # Download new commits (don't merge)
git log master..origin/master   # Show commits on remote not in local
git merge origin/master         # Merge fetched changes
git pull                        # Fetch + merge in one step
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 2
git remote
# origin
git remote -v
# Shows path to ../remote

# 3
git log --oneline

# 4
git fetch origin

# 5
git log --oneline --all

# 6
git log master..origin/master

# 7
git merge origin/master

# 8
git log --oneline
```

</details>
