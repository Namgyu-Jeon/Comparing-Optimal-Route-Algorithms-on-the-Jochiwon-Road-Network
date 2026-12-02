# Portfolio maintenance

1. Preserve the archived evidence. Use a new source revision and update provenance deliberately if results change.
2. Edit the narrative with the owner's contribution and timer boundaries intact.
3. Inspect changed figures and exported PDF pages. Human owner review remains separate from automated checks.
4. Review the full staged diff and run `git diff --cached --check` before an approved commit.

Use a feature branch. Commit, push, Draft PR, merge, and release have separate authority. Do not write to the team repository or force-push. The active project definition is [PROJECT_INIT.md](../PROJECT_INIT.md).

Application and analysis source code are excluded from distribution. Check local links, saved measurement hashes, numeric tables, and staged changes before publishing.
