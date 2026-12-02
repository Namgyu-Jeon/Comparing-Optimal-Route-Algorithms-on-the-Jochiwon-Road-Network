# Simulator and Analysis

The web simulator and route-search implementation are in [cocojisoo/DCCS309](https://github.com/cocojisoo/DCCS309). The results use revision `8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd`.

## Implementation

- [Benchmark configuration](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/configs/study.json)
- [DFS enumeration](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/src/lib/study/dfs.ts)
- [Dijkstra and A*](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/src/lib/study/bestFirst.ts)
- [CCH](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/src/lib/study/cch.ts)
- [LPA*](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/src/lib/study/lpa.ts)
- [Traffic scenario construction and timer boundaries](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/src/lib/study/traffic.ts)
- [Many-request calculation model](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/src/components/study/ManyQueries.tsx)
- [Package scripts](https://github.com/cocojisoo/DCCS309/blob/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd/package.json)

## Running the Simulator

The application uses Node.js and npm. Follow the setup and execution commands in the [team README](https://github.com/cocojisoo/DCCS309/tree/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd).

## Rebuilding the Result Figures

The analysis uses Python 3 and matplotlib:

```sh
python scripts/build_results.py
```

This reads `results/raw/` and generates the result tables and figures. It uses the saved measurements rather than running the search benchmark again. See [measurement methodology](../docs/methodology.md) for timing definitions.
