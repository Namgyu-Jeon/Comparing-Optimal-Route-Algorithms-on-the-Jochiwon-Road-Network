# Measurement Methodology

## Input and Cost

The main results use [DCCS309 revision 8af1da9](https://github.com/cocojisoo/DCCS309/tree/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd). The normal objective is road distance; displayed travel time uses a common 30 km/h speed. Traffic experiments use travel time, with selected costs multiplied by 3–6 or closed roads made unavailable.

A* uses straight-line distance scaled by 0.999, converted into time for the travel-time objective. The estimate assumes that road costs respect the base-speed lower bound. A different speed or cost model requires checking that bound again.

## Repetitions and Summaries

Normal runs use one warm-up followed by five timed repetitions per route, with method order shuffled. The saved runtime is Node.js v24.16.0 on Windows x64; garbage collection is requested before each measured run. Traffic responses are also measured five times per route and condition.

The normal archive contains 5,625 raw rows; the traffic archive contains 135. Each summary takes a median per route and then a median across routes. For an even number of routes, the median averages the middle two values. Timeout times remain in the DFS time summary, while completed route costs require successful execution.

## Timer Boundaries

| Comparison | Included | Prepared before timing |
| --- | --- | --- |
| Normal A* | Fresh search | Graph |
| Normal CCH | Route search | Topology and initial weights |
| Traffic A* | Fresh search with changed weights | Input changes |
| Traffic CCH | Shortcut-weight update and route search | Normal-condition preparation |
| Traffic LPA* | Change application and search repair | First normal-condition plan |

CCH preparation times are in `study-meta.json`, under `log.cch`. Component medians need not sum to a median total. Interface rounding can also hide differences between raw values. Animation playback is independent of the timer.

## Traffic Generation

The traffic cases use three routes on `r2000`, with deterministic seeds. Congestion affects a span of the normal route and additional roads. Closure choices that disconnect the endpoints are rejected. Each route has its own changed-cost snapshot; repeated timing runs use that same snapshot.

The multiple-request display computes `K × A* search`, `one CCH update + K × search`, and `K × LPA* repair` from measured medians. It is a cost model. A measured shared-update workload would need one common changed metric and execution of the complete request batch.

## Work Counters

- `unique_visited`: distinct examined vertices.
- `visit_count`: processing visits, including repetitions where the method revisits state.
- `recomputed_arcs`: CCH hierarchy/shortcut cost updates, separate from physical intersection visits.

DFS revisits vertices through different path prefixes. CCH can process a vertex from both directions, and LPA* can process it again during repair. These counters explain different parts of the work and are not equivalent operation counts.

## Route Checks

The saved normal log records no length mismatches against Dijkstra within the 0.01 m tolerance. All 135 traffic rows have successful status. These are checks on the tested inputs; they do not replace a general correctness proof.

## Extension and Reproduction

The 5–30 km file has 30 summary rows and a different graph snapshot. Only the summary is retained, so the plots and fit can be rebuilt but the original paired repetitions and runtime cannot be reconstructed. See [data sources](source-provenance.md).

With Python 3 and matplotlib available, run `python scripts/build_results.py` to rebuild the tables and seven figures from `results/raw/`. This analysis uses saved timing values; it does not execute a new route-search benchmark.
