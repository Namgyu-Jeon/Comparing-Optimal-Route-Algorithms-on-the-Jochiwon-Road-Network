# Portfolio maintenance

1. Preserve the archived evidence. Use a new source revision and update provenance deliberately if results change.
2. Edit the narrative with the owner's contribution and timer boundaries intact.
3. Run `python scripts/build_results.py` when changing generated figures or result tables. Python 3 and matplotlib must already be available; do not install dependencies silently.
4. Run `python scripts/validate_portfolio.py` and `python scripts/validate_template.py`.
5. Inspect changed figures and exported PDF pages. Human owner review remains separate from automated checks.
6. Review the full staged diff and run `git diff --cached --check` before an approved commit.

Use a feature branch. Commit, push, Draft PR, merge, and release have separate authority. Do not write to the team repository or force-push. The active project definition is [PROJECT_INIT.md](../PROJECT_INIT.md).
