# Bisect

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

## Task

A bug was introduced somewhere in the last 20 commits. You need to find which commit caused it.

1. Run `bash test.sh` — it fails! There's a bug.
2. Find the first commit hash: `git log --oneline`
3. Start bisecting: `git bisect start`
4. Mark the current commit as bad: `git bisect bad`
5. Mark the first commit as good: `git bisect good <first-commit-hash>`
6. Git checks out a middle commit. Run `bash test.sh` to test it
7. Tell git the result: `git bisect good` or `git bisect bad`
8. Repeat steps 6-7 until git finds the bad commit
9. End the session: `git bisect reset`
10. **Bonus**: Try automatic bisecting:
    ```bash
    git bisect start HEAD <first-commit-hash> --
    git bisect run bash test.sh
    ```

## Useful Commands

```bash
git bisect start                # Begin bisect session
git bisect bad                  # Mark current commit as bad
git bisect good <hash>          # Mark a commit as good
git bisect reset                # End bisect and go back to original state
git bisect run <script>         # Automatically bisect using a test script
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# Manual bisect
git log --oneline
git bisect start
git bisect bad
git bisect good <first-commit-hash>
# Test each commit git gives you:
bash test.sh
# If exit code 0: git bisect good
# If exit code 1: git bisect bad
# Repeat until found
git bisect reset

# Automatic bisect (one command!)
git bisect start HEAD <first-commit-hash> --
git bisect run bash test.sh
# Git finds the exact commit automatically
git bisect reset
```

</details>
