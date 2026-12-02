# Verification record

## Automated package checks

- `git diff --cached --check`: whitespace check before commit.
- Local Markdown links and all 14 archived-file hashes are checked with validation tools kept outside the repository.
- All 150 normal and nine traffic aggregate medians are recalculated from the preserved raw measurements. The 30 extension rows and descriptive fit are checked separately.
- The added timing-range, request-cost, and traffic-work tables are checked against their stated inputs. English and Korean tables and figure links are compared.

## Visual inspection

The seven result figures and two new conceptual diagrams were inspected by the agent in both language editions. All 24 final-slide PDF pages and all three proposal PDF pages were rendered and inspected in the earlier material review. This is not human manual acceptance. Live simulator HTTP reachability was checked; a new end-to-end simulation benchmark and a cross-machine timing study were not performed.

## Human review

Owner content review remains separate from automated verification. No human manual-verification pass is asserted.

The separate extension archive has 30 summary rows. The plot fit is recomputed and checked from these summaries; original extended benchmark repetitions are not available.

Application and analysis source code are excluded from distribution. Check local links, saved measurement hashes, numeric tables, and staged changes before publishing.
