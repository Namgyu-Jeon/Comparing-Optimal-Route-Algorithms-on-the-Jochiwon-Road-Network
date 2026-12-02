# Verification record

## Automated package checks

- `python scripts/build_results.py`: rebuilds seven figures and tables from archived data; checks normal and traffic row counts, the archived mismatch log, and traffic statuses. It does not run the simulator.
- `python scripts/validate_portfolio.py`: checks local Markdown links, 14 archive hashes, five repetitions per route/method group, 150 normal and nine traffic timing medians against the raw records, private-path patterns, and unexpected files.
- `python scripts/validate_template.py`: inherited instruction, encoding, link, and artifact checks. Approved PNG figures are the project-specific artifact exception.
- `git diff --cached --check`: whitespace check before commit.

## Visual inspection

The seven generated figures, all 24 final-slide PDF pages, and all three proposal PDF pages were rendered and inspected by the agent. This is not human manual acceptance. Live simulator HTTP reachability was checked; a new end-to-end simulation benchmark and a cross-machine timing study were not performed.

## Human review

Owner content review remains separate from automated verification. No human manual-verification pass is asserted.

The separate extension archive has 30 summary rows. The plot fit is recomputed and checked from these summaries; original extended benchmark repetitions are not available.
