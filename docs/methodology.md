# Measurement methodology

## Scope

This portfolio analyzes archived team results at `8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd` in `cocojisoo/DCCS309`. Rebuilding a chart does not rerun the route-search benchmark. The final presentation traces are archived separately from the raw benchmark rows.

## Costs

The normal search objective is road distance. Displayed travel time divides distance by a common 30 km/h speed. Traffic search uses travel time, increasing selected normal road costs by factors between 3 and 6 or setting closed roads to unavailable. No recorded traffic multiplier makes a road faster than the base-speed model.

The A* distance estimate uses straight-line distance with a 0.999 scale. For the traffic-time objective it is converted using the base speed. This remains a lower-bound design only while the edge costs respect that base lower bound. A different cost model requires checking the heuristic again.

## Repeated measurements

Normal configuration: one warm-up and five timed repetitions per origin/destination pair, with shuffled method order. The archived runtime is Node.js v24.16.0 on Windows x64, with garbage collection requested before each measured run. Traffic responses are also measured five times per route and scenario.

The published summaries use route-level medians and then a median across routes. These are not five-run means. For an even number of route values, the standard median averages the middle pair. The archive has 5,625 normal rows and 135 traffic rows; repetitions are included in those counts.

DFS time summaries retain timeout measurements. Route-distance values require successful completion; a best-so-far DFS route at timeout is not a certified optimum.

## Timer boundaries

- Normal CCH search excludes topology preparation and initial customization. Their measurements are recorded in `study-meta.json` under `log.cch`.
- Traffic CCH starts with normal-condition preparation already completed. Its response includes changed shortcut-cost updates and a route search.
- Traffic LPA* starts with a completed normal-condition search. Its response includes applying edge-cost changes and repairing the search state.
- Traffic A* performs a fresh search on the changed weights.
- Animation speed is a display setting and is not part of the calculation timer.

Component medians need not sum exactly to a median total. In the UI, rounded values can also appear identical even when unrounded values differ.

## Traffic construction

Traffic tests use the `r2000` graph and three chosen routes. Changes are generated with deterministic seeds. Congestion affects part of the normal route and additional roads. Closure generation rejects disconnections between the selected endpoints. Each route has its own changed-cost snapshot.

Repeating a response five times measures runtime variation for that snapshot. It does not represent five successive traffic changes, moving vehicles, or five concurrent users.

## Counting work

`unique_visited` counts distinct examined vertices. `visit_count` may include repeated processing, depending on the method. Exhaustive DFS revisits a vertex through different simple-path prefixes. CCH can process a vertex from both search directions. LPA* maintains consistency and can reprocess state. Neither count is a uniform instruction count across methods.

CCH `recomputed_arcs` describes shortcut/hierarchy metric updates, not thousands of newly visited physical intersections. A lower search-vertex count can coexist with greater update time.

## Correctness evidence

The archived normal log lists no route-length mismatches against the Dijkstra reference. The source uses a 0.01 m tolerance for that comparison. This is useful evidence for the sampled inputs, not a formal proof or an independent audit of every possible graph. All 135 archived traffic rows report success. Success alone does not prove an optimality claim.

## Scaling and repeated-request claims

The fixed-endpoint and growing-route tracks must be interpreted separately. Growing-route results change endpoints as well as graph size. The graph-size plot does not establish logarithmic complexity.

The website's many-request display computes `K × A* time`, `CCH update time + K × CCH search time`, and `K × LPA* repair time` from measured medians. Those numbers are projections. A shared-update benchmark would need the same changed weights for all requests and actual executions of the request batch. Concurrency, scheduling, caching, and memory are not tested by the formula.

## Rebuilding this portfolio

Run `python scripts/build_results.py` from this repository with Python 3 and matplotlib available. It reads only `results/raw/`, writes the summary, hash manifest, and seven figures, and never produces new simulation timing values. Python is used for portfolio analysis; the team's simulator and benchmark use TypeScript/Node.js.

See [provenance](source-provenance.md) for exact upstream paths.

## Exploratory extension

The separate 5–30 km summary archive contains 30 workload/size rows and uses a different graph snapshot. Its archived paired-gap field can be plotted and fitted, but individual paired runs and the original execution environment are not retained. The logarithmic fit is descriptive, and the other two workloads show why its shape is not an algorithmic complexity result. See [source provenance](source-provenance.md) for the archive boundary.
