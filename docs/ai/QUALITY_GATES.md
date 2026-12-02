# Documentation Checks

- Check local Markdown links and figure references.
- Verify saved measurement hashes and numeric result tables using local maintenance tools.
- Confirm no application or analysis source files and no team-implementation links are distributed.
- Inspect staged files and run `git diff --cached --check`.
- Keep the main-branch commit guard enabled. Use a feature branch and an approved PR merge.

Maintenance tools are kept outside the distributed repository. Human content acceptance is a separate check.
