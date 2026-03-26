# Interactive Rebase

## Setup

Run the workshop tool or:

```bash
python setup.py
```

Then: `cd exercise`

> **Note**: This exercise requires a text editor. If needed, set one with:
> `git config core.editor "nano"` or `git config core.editor "code --wait"` for VS Code

## Task

1. Run `git log --oneline` — notice the messy history:
   - "WIP"
   - "fix typo"
   - "Add login feature"
   - "oops forgot file"
   - "Add login tests"
2. Start an interactive rebase: `git rebase -i HEAD~5`
3. An editor opens showing commits (oldest first). Available actions:
   - `pick` — keep as is
   - `reword` — change the commit message
   - `squash` — combine with the previous commit
   - `drop` — remove entirely
4. Try this cleanup plan:
   - **squash** "fix typo" into "WIP", then **reword** "WIP" to "Initial project setup"
   - **squash** "oops forgot file" into "Add login feature"
   - **pick** "Add login tests" as is
5. Save and close. Git walks through each action.
6. Check `git log --oneline` — clean history!

## Useful Commands

```bash
git rebase -i HEAD~5            # Interactively rebase last 5 commits
git rebase --abort              # Cancel if something goes wrong
git rebase --continue           # Continue after resolving conflicts
```

<details>
<summary><strong>Solutions</strong></summary>

```bash
# 2
git rebase -i HEAD~5

# In the editor, change:
# pick abc1234 WIP
# pick abc1235 fix typo
# pick abc1236 Add login feature
# pick abc1237 oops forgot file
# pick abc1238 Add login tests
#
# To:
# reword abc1234 WIP
# squash abc1235 fix typo
# pick abc1236 Add login feature
# squash abc1237 oops forgot file
# pick abc1238 Add login tests

# Save and close. Git will prompt for new messages.
# For the first group: type "Initial project setup"
# For the second group: keep "Add login feature"

# 6
git log --oneline
# Clean: 3 commits instead of 5
```

</details>
