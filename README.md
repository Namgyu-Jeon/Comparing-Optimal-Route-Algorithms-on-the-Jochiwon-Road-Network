# Comparing Route-Search Algorithms on the Jochiwon Road Network

## Final Presentation Video

[Watch the final presentation](https://drive.google.com/file/d/1xjkjP-UkecN_3OVRdx2L8jkakYuLYRuF/view?usp=sharing)

[Interactive simulator](https://dccs-309.vercel.app/study) · [Slides](docs/final-presentation.pdf) · [Team source code](https://github.com/cocojisoo/DCCS309)

---

## 1. Project Overview

Navigation systems need to find good routes quickly and respond when traffic changes. These requirements involve two different calculations: estimating how long a vehicle will take to travel a route, and finding that route efficiently.

This project compares **DFS-based exhaustive search, Dijkstra, A*, CCH, and LPA*** on the actual road network of Jochiwon, South Korea. The experiments examine how search time changes with the road network, the distance between the endpoints, and congestion or road closures.

The comparison covers three approaches to reducing computation. Dijkstra avoids enumerating complete routes, A* uses an estimate toward the destination, and CCH and LPA* reuse calculations in different ways. The simulator displays the search process alongside the final route, distance, estimated travel time, and computation time.

## 2. Problem Definition

The route-search problem is to find a path with the lowest total edge cost between a start and a destination. An intersection is a vertex, and a directed road segment is an edge.

Two measures are central to the experiments:

| Measure | Meaning | Unit |
| --- | --- | --- |
| Estimated travel time | Time required to drive the selected route under the modeled conditions | Seconds or minutes |
| Computation time | Time spent calculating the route | Milliseconds |

Distance remains useful because the fastest route can change after congestion. A longer detour may take less time than a short road with a high travel-time cost. The experiments compare route quality and calculation speed separately.

## 3. Road Network and Cost Model

The road graph uses OpenStreetMap road connections, lengths, and permitted directions around Jochiwon. The main experiments use networks with **80, 552, 1,573, 2,455, and 4,006 intersections**, corresponding to the 0.5, 1, 2, 3, and 5 km radius settings. Smaller graphs are also used to explain the algorithms.

In normal conditions, every road has a base speed of **30 km/h**. Travel time is calculated as distance divided by this speed, so the shortest-distance route is also the shortest-time route in this model.

Traffic experiments change the costs on the 2 km network:

- **Congestion:** selected roads take 3–6 times their normal travel time.
- **Closure:** selected roads become unavailable.
- **Combined condition:** congestion and closures occur together.

The model uses real road geometry and simplified traffic costs. Individual signal delays, pedestrian movements, slopes, and road-specific speed limits are outside the cost model.

Map data: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL.

## 4. Algorithms

### 4.1 DFS-Based Exhaustive Search

The baseline follows a route, backtracks, and tries another. It enumerates simple paths and retains the least costly completed route. If enumeration finishes, the best route has been found. As the network gains alternative routes, however, the number of paths can become too large to complete within the time budget.

This is an exhaustive use of DFS. Ordinary DFS for visiting reachable vertices does not enumerate every possible route.

### 4.2 Dijkstra

Dijkstra repeatedly selects the unconfirmed vertex with the lowest accumulated cost from the start. It updates neighboring costs and records the predecessor whenever it finds an improvement. Following those predecessor records from the destination reconstructs the route.

With nonnegative edge costs, a settled vertex has its minimum cost. This avoids enumerating complete alternatives, but the search has no estimate of the remaining cost to the destination.

### 4.3 A*

A* selects candidates using `f(v) = g(v) + h(v)`: the cost from the start plus an estimate of the remaining cost. A useful estimate lets it reach the destination with less exploration than Dijkstra.

For distance search, this project uses straight-line distance scaled by 0.999. For travel-time search, it converts that distance into time. A safe time estimate is straight-line distance divided by a maximum possible speed, provided the modeled road costs respect that speed bound. Congestion increases the costs, so the base-speed lower bound remains usable in these experiments.

### 4.4 CCH

CCH separates preparation from route requests:

1. Build a hierarchy of the road network and its shortcut connections.
2. Calculate shortcut costs for the current road weights.
3. Search the prepared hierarchy and expand the selected shortcuts into the original roads.

The hierarchy can serve different start and destination pairs. When road weights change, shortcut costs also need updating. CCH exchanges preparation, storage, and update work for cheaper route searches.

### 4.5 LPA*

LPA* keeps the calculated state from an earlier search. When an edge cost changes, it repairs the affected values and uses the remaining calculations again.

This is useful for repeated planning with the same start and destination. Its benefit depends on how much of the old search remains useful. If many values need repairing, a fresh A* search can cost less.

The small concept demonstrations show these mechanisms step by step: DFS makes 37 visits while completing six routes, Dijkstra makes eight visits, and A* seven. The prepared CCH search examines five distinct intersections. After the illustrated D–F cost change, LPA* takes four repair steps versus seven for a fresh A* search. These counts describe the teaching graph, with different work counted for search and repair.

[Algorithm demonstrations](https://dccs-309.vercel.app/algorithms) · [Algorithm papers](references/references.md)

## 5. Experiment Design

| Experiment | Conditions varied | Purpose |
| --- | --- | --- |
| Exhaustive search | Graph size | Find where DFS enumeration exceeds the time budget |
| Dijkstra versus A* | Graph size and route selection | Examine the effect of heuristic guidance |
| A* versus CCH | Long and short requests on the same map | Compare prepared search with fresh search |
| Traffic changes | Congestion, closure, and both | Compare recalculation and reuse |
| Travel-time detour | Original and replanned routes | Show why a longer route can be faster |
| 5–30 km extension | Graph size and route-growth conditions | Examine how workload choice changes the timing trend |

The main benchmark has two tracks. One keeps the route endpoints fixed while expanding the surrounding graph. The other selects routes for each graph size. This distinction matters because a larger map and a longer requested route can have different effects on search work.

## 6. Implementation and Measurement

| Component | Implementation |
| --- | --- |
| Web application | Next.js, React, TypeScript, Tailwind CSS |
| Visualization | Leaflet and custom simulation rendering |
| Main benchmark runtime | Node.js v24.16.0 on Windows x64 |
| Normal timing | One warm-up, then five measured runs per route |
| Summary | Median per route, then median across routes |
| DFS limit | Two seconds per run |
| Hosting | Vercel |

CCH search times in the normal comparison exclude topology preparation and initial weight customization. Traffic CCH times include the changed-weight update and route search. Traffic LPA* times include applying changes and repairing an existing normal-condition search; the first plan is prepared beforehand.

Visited intersections help explain the work, while elapsed time measures its cost. A visit can involve different operations in different methods. DFS revisits vertices through different paths, CCH processes a hierarchy, and LPA* may process a vertex again while repairing its state.

Animation playback is slowed for explanation and is independent of measured calculation time. The full timing definitions are in [measurement methodology](docs/methodology.md).

## 7. Repository Structure

```text
README.md                 Project, experiments, and analysis
docs/                     Slides, video guide, and measurement details
figures/                  Result graphs and road maps
results/
  raw/                    Measurements and road-network data
  result-summary.md       Complete result tables
scripts/                  Analysis and figure generation
simulation/README.md      Simulator source and execution guide
references/references.md  Papers and data sources
```

## 8. Experiment 1: The Limit of Exhaustive Search

### Objective

Compare exhaustive route enumeration with methods that use accumulated costs to avoid checking every complete route.

### Results

| Growing-route benchmark | DFS median | Outcome |
| --- | --- | --- |
| 10 intersections | 0.0408 ms | Completed |
| 80 intersections | 0.2496 ms | Completed |
| 1,573 intersections | Approximately 2,000 ms | All runs timed out |
| 4,006 intersections | Approximately 2,000 ms | All runs timed out |

Source: [normal benchmark summary](results/raw/normal-summary.csv), growing-route track.

### Analysis

DFS works on the small graphs, but the number of route combinations overwhelms the two-second budget on the larger networks. The timeout values show where the experiment stopped; they do not indicate the time required to finish enumeration. Any route found before that stop remains a candidate unless the search completes.

Dijkstra and A* avoid this route-by-route enumeration by comparing costs at vertices. This is the main reason they remain practical on these inputs.

## 9. Experiment 2: Dijkstra Versus A*

![Dijkstra and A* with fixed and varying endpoints](figures/scaling-comparison.png)

Source: [normal benchmark summary](results/raw/normal-summary.csv), fixed-endpoint and growing-route tracks.

### Results

| Growing-route benchmark | Dijkstra | A* |
| --- | --- | --- |
| 10 intersections | 0.1124 ms | 0.1216 ms |
| 80 intersections | 0.1043 ms | 0.1003 ms |
| 1,573 intersections | 3.0636 ms | 1.3801 ms |
| 4,006 intersections | 4.7094 ms | 1.6714 ms |

At 4,006 intersections, A* is about **2.82 times faster**. Its median number of distinct examined vertices is 688, compared with 3,222 for Dijkstra.

The simulator's selected Route 1 gives a more specific comparison:

| Selected route | Dijkstra | A* | Difference |
| --- | --- | --- | --- |
| 10-node graph | 0.0294 ms | 0.0280 ms | 0.0014 ms |
| 500 m graph | 0.0099 ms | 0.0085 ms | 0.0014 ms |
| 2 km graph | 0.7073 ms | 0.1036 ms | 0.6037 ms |

Sources: [10-node](results/raw/demo-n10.json), [500 m](results/raw/demo-r500.json), and [2 km](results/raw/demo-r2000.json) route records. The table uses unrounded records; the interface rounds displayed times.

### Analysis

The selected 2 km route is about seven times faster with A*. Across multiple routes on that graph, the aggregate ratio is about 2.22. The difference comes from which requests are included in the summary.

A* uses the remaining-distance estimate to avoid much of Dijkstra's exploration. On very small requests, that saved work can be smaller than the cost of calculating estimates and managing the search queue. The slightly faster Dijkstra result in the 10-node aggregate is consistent with this trade-off.

The two panels also show why graph growth and route growth should be separated. The right-hand track changes both; its time differences reflect their combined effect.

## 10. Experiment 3: A* Versus CCH

![A* and CCH on two requests in the same 5 km map](figures/cch-route-comparison.png)

Source: [5 km route records](results/raw/demo-r5000.json). CCH preparation is excluded from the plotted search times.

### Long and Short Requests

| Request | Straight-line distance | A* | CCH | Distinct vertices, A* / CCH |
| --- | --- | --- | --- | --- |
| Route 2 | 6.639 km | 0.8811 ms | 0.1123 ms | 2,400 / 183 |
| Route 3 | 0.174 km | 0.0128 ms | 0.0535 ms | 6 / 113 |

CCH is about **7.85 times faster** on Route 2. A* is about **4.18 times faster** on Route 3. Route 2's actual road distance is 9.936 km; the table's distance is the straight-line separation.

On the long request, the hierarchy reduces the search substantially. On the short request, A* reaches the destination after examining only six distinct vertices, while CCH still searches through its hierarchy. The same map therefore produces different rankings depending on the request.

### Preparation Cost

The separately recorded 5 km preparation costs are **83.8350 ms** for the topology and **4.4914 ms** for initial weight customization. Including those costs makes a single first request more expensive than A* in this example.

Repeated requests can share that preparation. If `P` is setup cost, `a` is A* time per request, and `q` is prepared CCH time, the simple comparison is:

```text
A* total  = K × a
CCH total = P + K × q
CCH becomes cheaper when K > P / (a − q), for a > q.
```

Using the Route 2 search times and the recorded setup gives approximately **115 requests**. This is a cost estimate assuming unchanged road weights and the same per-request times. It combines separate timing records and excludes concurrency and memory effects. The request batch itself was not executed.

[CCH preparation table](results/result-summary.md#3-cch-preparation-outside-normal-search-timers)

## 11. Experiment 4: Congestion and Road Closures

![Response times after road costs change](figures/traffic-comparison.png)

Source: [traffic summary](results/raw/traffic-index.json) and [raw measurements](results/raw/traffic-runs.csv). Values are medians across three route-level five-run medians.

### Aggregate Results

| Condition | A* | CCH update + search | LPA* repair |
| --- | --- | --- | --- |
| Congestion | 1.8115 ms | 1.8460 ms | 2.6633 ms |
| Closure | 1.2630 ms | 1.0593 ms | 1.0891 ms |
| Both | 1.2798 ms | 1.5635 ms | 3.4264 ms |

CCH has the lowest aggregate time for closure. A* is fastest in the congestion and combined conditions.

### Individual Routes

| Request and condition | A* | CCH | LPA* |
| --- | --- | --- | --- |
| Route 2, congestion | 2.3241 ms | 1.8460 ms | 1.5858 ms |
| Route 2, closure | 2.7619 ms | 0.9938 ms | 0.5749 ms |
| Route 2, both | 1.1786 ms | 1.4859 ms | 3.4264 ms |
| Route 3, closure | 1.2630 ms | 1.0593 ms | 1.5653 ms |

Sources: [Route 2](results/raw/traffic-route-2.json) and [Route 3](results/raw/traffic-route-3.json).

Under closure, LPA* is about **0.419 ms** faster than CCH on Route 2. On Route 3, CCH is about **0.506 ms** faster than LPA*. With congestion and closure together on Route 2, fresh A* is fastest at approximately **1.18 ms**.

### Analysis

LPA* benefits when enough of the previous search can be kept. Repairing a large affected area also takes time, so a new A* search can be cheaper. The number of changed roads alone is insufficient to predict the repair cost; their positions and the calculations they affect matter too.

CCH updates costs in a shared hierarchy. LPA* repairs the state of a particular earlier search. These different reuse strategies explain why their ranking changes between routes.

The site's multiple-request table estimates `K × A* search`, `one CCH update + K × search`, and `K × LPA* repair`. It illustrates how shared preparation could affect total cost. A batch measurement with one common traffic snapshot is still needed: the current traffic routes each have their own cost changes.

## 12. Experiment 5: A Longer but Faster Detour

![Original route and detour on the Jochiwon network](figures/jochiwon-detour.png)

Red roads have congestion costs; black lines show the selected route. Map data: © OpenStreetMap contributors, [ODbL](https://www.openstreetmap.org/copyright).

![Estimated travel time before and after congestion](figures/travel-time-detour.png)

Sources for both figures: [Route 2 traffic data](results/raw/traffic-route-2.json) and [road graph](results/raw/road-graph.json).

| Route choice | Distance | Estimated travel time |
| --- | --- | --- |
| Original route, normal conditions | 3.805 km | 7.61 min |
| Original route, after congestion | 3.805 km | 18.89 min |
| New route, after congestion | 4.490 km | 10.20 min |

The detour adds approximately **0.685 km** but saves approximately **8.70 minutes** compared with staying on the congested route. It still takes longer than the original journey in normal conditions.

A*, CCH, and LPA* return the same route cost in this scenario. Their difference is how long they take to calculate it. The travel-time saving comes from choosing a route for the changed costs.

## 13. Extending the Network from 5 to 30 km

The extension summary contains ten sizes and three route-selection conditions. Its graph has 4,291 intersections at 5 km and 64,680 at 30 km. This is a separate graph dataset from the main comparison, whose 5 km network has 4,006 intersections.

![Timing gaps for three route-growth conditions](figures/extension-workloads.png)

Source: [5–30 km extension summary](results/raw/scaling-5-to-30km.csv), using its `pairedMs` statistic for Dijkstra minus A* time.

| Condition | Route distance, 5 → 30 km maps | Time gap, 5 → 30 km maps |
| --- | --- | --- |
| Fixed endpoints | Approximately 6.53 km throughout | 0.213 → 0.301 ms |
| Growing route | 6.53 → 39.43 km | 0.215 → 6.073 ms |
| Selected intermediate workload | 6.53 → 14.56 km | 0.211 → 0.921 ms |

When the endpoints stay fixed, the timing gap levels off. When the requested route grows substantially, the gap increases much more. A larger network does not force a search to inspect every added road.

![Logarithmic fit for the selected intermediate workload](figures/extension-log-fit.png)

Source: the `logarithmic_workload` rows in the [extension summary](results/raw/scaling-5-to-30km.csv), with [fit coefficients](results/extension-fit.json).

Fitting `gap = a × ln(node count) + b` to the intermediate workload gives **R² ≈ 0.991**. This describes those ten points. It does not establish O(log n) search time: the other route-selection conditions have different trends, and route length changes alongside graph size.

The extension retains summary values only. Its `pairedMs` field cannot be reconstructed by subtracting the two displayed method summaries; the original paired repetitions and execution metadata are unavailable. The plots and fit can be rebuilt from the CSV, while the original benchmark execution requires additional records.

## 14. Findings and Trade-offs

| Method | Strength in this project | Cost or limitation |
| --- | --- | --- |
| Exhaustive DFS | Simple baseline that compares complete routes | Route combinations exceed the time budget as the graph grows |
| Dijkstra | Minimum-cost reference with nonnegative weights | Explores without a remaining-cost estimate |
| A* | Reduces exploration with a useful destination estimate | Heuristic overhead matters on small requests; fresh search repeats work after changes |
| CCH | Fast prepared searches, especially on the long request | Preparation, weight updates, and hierarchy searches have costs |
| LPA* | Reuses earlier calculations for related replanning | Repair can cost more than starting again |

Search time and examined vertices answer different questions. Vertex counts help explain exploration, but each method performs different work per visit. The 10-node aggregate and the traffic examples show why fewer visited vertices do not always imply less time.

A sub-millisecond saving has little visible effect on a single trip. Repeated across many requests, it can reduce total computation. For example, a 0.6 ms saving across 1,000 similar sequential calculations is approximately 0.6 seconds of accumulated work. Actual service throughput also depends on concurrency, update frequency, and other processing costs.

## 15. Limitations

- Speeds and traffic costs are simplified. The model does not include individual signals, turn penalties, pedestrian behavior, or live traffic predictions.
- Traffic experiments use three fixed start/destination pairs and one changed snapshot per scenario. Closure choices that disconnect the endpoints are excluded.
- Five repetitions provide a timing summary, but do not fully characterize sub-millisecond variation or performance across machines.
- The growing-route track changes both graph size and route choice. The extension uses a different graph snapshot and has summary-only records.
- The comparison does not measure national-scale service load, moving-start replanning, or memory use. CCH and LPA* are educational implementations rather than optimized industrial libraries.

## 16. Future Work

The next experiments should vary graph size and route distance independently. Expanding the graph with fixed endpoints, then changing endpoints within one graph, would make the two effects easier to measure.

A shared-traffic experiment should apply one update and execute many different requests against that same cost state. It should report initial preparation, update time, route-search time, total time, and memory use separately.

For LPA*, a sequence of controlled changes would show how repair behaves over time. Changes near the start, near the destination, on the previous route, and away from it should be tested separately against fresh A*.

More realistic cost models would add road-specific speeds, turn costs, and signal delays. Fast search and accurate travel-time estimation are separate requirements: improving the search engine alone cannot correct an inaccurate traffic model. Public engines such as [OSRM](https://github.com/Project-OSRM/osrm-backend/wiki/Running-OSRM), which offers CH and MLD workflows, provide useful implementation references for further development.

## 17. Project Materials and Contribution

| Material | Link |
| --- | --- |
| Real-road simulator | [Open the application](https://dccs-309.vercel.app/study) |
| Algorithm walkthroughs | [Concept demonstrations](https://dccs-309.vercel.app/algorithms) |
| Final video | [Watch](docs/video-link.md) |
| Final slides | [PDF](docs/final-presentation.pdf) |
| Initial proposal | [Midpoint report](docs/midpoint-report.pdf) |
| Implementation used for the results | [Team source](https://github.com/cocojisoo/DCCS309/tree/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd) |
| Complete result tables | [Results](results/result-summary.md) |
| Data and source details | [Sources](docs/source-provenance.md) |

**Team C1:** Namgyu Jeon, Jisu Yang, and Minju Gi. My contribution covered the overall project design, experiment planning, simulation requirements, result analysis, and presentation materials. Application coding was handled by the team.

## 18. Conclusion

The experiments show three ways to reduce route-search work: use cost information to avoid exhaustive enumeration, guide the search toward the destination, and reuse calculations across requests or traffic changes.

A* reduces exploration with a heuristic. CCH makes prepared route requests cheaper at the cost of setup and updates. LPA* can repair a previous search efficiently when much of that search remains useful. The long-route, short-route, and traffic cases show where these benefits appear and where their costs outweigh them.

Choosing a route-search method therefore requires specifying the graph, request distances, update pattern, and preparation costs. Those conditions explain the results more accurately than a single overall ranking.

[References](references/references.md)
