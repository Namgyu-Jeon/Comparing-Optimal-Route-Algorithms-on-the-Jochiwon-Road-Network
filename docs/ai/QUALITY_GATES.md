# Portfolio quality gates

## Focused checks

```sh
python scripts/build_results.py
python scripts/validate_portfolio.py
```

## Full checks

```sh
python scripts/validate_template.py
git diff --check
```

Inspect all changed figures and PDF pages. Do not record human manual acceptance unless the owner performed it. No production dependency or deployed application is introduced by this portfolio.

## Publication

```sh
git status --short
git diff --cached --name-status
git diff --cached --check
```

Review the full staged diff and approved file inventory. Preserve source hashes. Check private paths, credential patterns, excluded media, and unrelated files. Verify the remote feature branch matches local HEAD after an approved push; verify main still matches the recorded baseline. Never bypass the main-branch commit guard.
