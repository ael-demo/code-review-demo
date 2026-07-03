# code-review-demo

A tiny inventory/cart module used to demonstrate Claude Code's `/code-review`
bundled skill in a classroom setting, seeded with issues that map directly
to specific steps in Anthropic's own prompt for this command:
https://github.com/anthropics/claude-code/blob/main/plugins/code-review/commands/code-review.md

See `INSTRUCTOR_NOTES.md` (outside this repo, in the zip) for
the full narration script and issue-to-mechanic mapping.

## Setup (before class)

1. Push this repo to GitHub:
   ```
   git remote add origin <your-empty-github-repo-url>
   git branch -M main
   git push -u origin main
   ```
2. Make sure `gh` is installed and authenticated:
   ```
   gh auth status
   ```
   This prompt's steps call `gh pr view`, `gh pr diff`, and `gh pr comment`
   directly, and check whether the PR is a draft — so you need a real,
   non-draft, open PR on GitHub, not just a local branch, for it to run
   exactly as written.

## Running the demo

1. Create a feature branch and add the seeded file:
   ```
   git checkout -b feature/bulk-discount
   ```
   Copy `discount_seed.py` (in the zip, alongside this folder) into
   `src/discounts/discount.py`. **Strip the top "INSTRUCTOR NOTE"
   docstring block first** — it spoils the exercise if students see it.
   ```
   git add src/discounts/discount.py
   git commit -m "Add bulk discount calculation"
   git push -u origin feature/bulk-discount
   ```
2. Open a real PR:
   ```
   gh pr create --title "Add bulk discount calculation" --body "Adds tiered discount logic for cart totals."
   ```
3. In Claude Code, run:
   ```
   /code-review
   ```
   or, targeting the PR explicitly:
   ```
   /code-review <PR-number>
   ```
4. Walk through the output against `INSTRUCTOR_NOTES.md` —
   issues A–F should be reported; G and H should NOT appear, and that
   absence is the point.
5. Optional: re-run with `--comment` to show it posting inline PR
   comments on GitHub directly (requires `gh` auth with PR write access).

## Repo contents

- `CLAUDE.md` — root-level conventions (naming, error handling, mutable
  defaults, docstrings).
- `src/inventory.py` — clean baseline module, nothing to flag.
- `src/discounts/CLAUDE.md` — a SECOND, scoped CLAUDE.md that only applies
  to files inside `src/discounts/` — used to demonstrate directory-aware
  rule discovery.
- `tests/test_inventory.py` — passing tests for the baseline module.
