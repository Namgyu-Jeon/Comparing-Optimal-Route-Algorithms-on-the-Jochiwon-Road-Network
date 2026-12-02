# Verification record

## Automated package checks

- `python scripts/build_results.py`: rebuilds five figures and tables from archived data; checks normal and traffic row counts, the archived mismatch log, and traffic statuses. It does not run the simulator.
- `python scripts/validate_portfolio.py`: checks local Markdown links, nine archive hashes, five repetitions per normal route/method group, 150 published timing medians against the raw records, private-path patterns, and unexpected files.
- `python scripts/validate_template.py`: inherited instruction, encoding, link, and artifact checks. Approved PNG figures are the project-specific artifact exception.
- `git diff --cached --check`: whitespace check before commit.

## Visual inspection

The five generated figures, all 24 final-slide PDF pages, and all three proposal PDF pages were rendered and inspected by the agent. This is not human manual acceptance. Live simulator HTTP reachability was checked; a new end-to-end simulation benchmark and a cross-machine timing study were not performed.

## Human review

Pending owner review of the English narrative and publication branch. No human manual-verification pass is asserted.
