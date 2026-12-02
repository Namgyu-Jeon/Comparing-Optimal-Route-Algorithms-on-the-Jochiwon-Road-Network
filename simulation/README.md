# Simulation source and reproduction

The simulator is a team deliverable. Its implementation is maintained in [cocojisoo/DCCS309](https://github.com/cocojisoo/DCCS309), rather than duplicated here. This personal portfolio documents experiment design and interpretation; it is not a claim of individual application-code authorship.

## Pinned implementation

All links below refer to `8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd`:

- [Benchmark configuration](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/configs/study.json)
- [DFS enumeration](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/src/lib/study/dfs.ts)
- [Dijkstra and A*](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/src/lib/study/bestFirst.ts)
- [CCH](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/src/lib/study/cch.ts)
- [LPA*](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/src/lib/study/lpa.ts)
- [Traffic scenario construction and timer boundaries](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/src/lib/study/traffic.ts)
- [Many-request calculation model](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/src/components/study/ManyQueries.tsx)
- [Package scripts](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/package.json)

## Inspecting or running the application

Use a separate clone if running the original application. Check out the pinned revision on a new branch, inspect its package scripts and lockfile, and follow its README. Node.js and npm are required. The portfolio does not modify the team checkout or update its dependencies.

Running a benchmark on another machine can produce different calculation times. Rebuilding this portfolio's charts uses the archived measurements instead:

```sh
python scripts/build_results.py
```

Run this from the portfolio root with matplotlib available. See [measurement methodology](../docs/methodology.md) before interpreting the results.
