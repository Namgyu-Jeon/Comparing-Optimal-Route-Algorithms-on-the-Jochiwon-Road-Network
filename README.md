# Comparing Route-Search Algorithms on the Jochiwon Road Network

## Final Presentation Video

[Watch the final presentation](https://drive.google.com/file/d/1xjkjP-UkecN_3OVRdx2L8jkakYuLYRuF/view?usp=sharing)

[Interactive simulator](https://dccs-309.vercel.app/study) · [Slides](docs/final-presentation.pdf)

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

### Route Optimality and Search Efficiency

For a path P, the objective is to minimize `C(P) = Σ c(e)`. The normal experiment uses `c(e) = length(e)`. The traffic experiment uses `c(e) = length(e) / speed(e) × congestion factor`, with distance and speed converted to compatible units. A closure makes an edge unavailable.

If every speed is the same, multiplying distance by a common positive conversion factor leaves the best route unchanged. Once different congestion factors are applied, that equivalence disappears. Route distance is then an outcome to report alongside travel time, rather than the objective to minimize.

This also explains why several algorithms can return the same distance and travel time but have different computation times. They solve the same weighted problem using different amounts of work. Equal minimum costs are the relevant comparison even if tied routes use different road sequences. The normal run log checks length agreement with Dijkstra within 0.01 m; it records no mismatches on the tested inputs.

## 3. Road Network and Cost Model

The road graph uses OpenStreetMap road connections, lengths, and permitted directions around Jochiwon. The main experiments use networks with **80, 552, 1,573, 2,455, and 4,006 intersections**, corresponding to the 0.5, 1, 2, 3, and 5 km radius settings. Smaller graphs are also used to explain the algorithms.

In normal conditions, every road has a base speed of **30 km/h**. Travel time is calculated as distance divided by this speed, so the shortest-distance route is also the shortest-time route in this model.

Traffic experiments change the costs on the 2 km network:

- **Congestion:** selected roads take 3–6 times their normal travel time.
- **Closure:** selected roads become unavailable.
- **Combined condition:** congestion and closures occur together.

The model uses real road geometry and simplified traffic costs. Individual signal delays, pedestrian movements, slopes, and road-specific speed limits are outside the cost model.

Map data: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL.

![Road costs, route quality, and calculation time](figures/routing-cost-model.png)

The diagram shows the project model: road costs determine the route objective, while the algorithm determines the computation needed to solve it.

## 4. Algorithms

### 4.1 DFS-Based Exhaustive Search

The baseline follows a route, backtracks, and tries another. It enumerates simple paths and retains the least costly completed route. If enumeration finishes, the best route has been found. As the network gains alternative routes, however, the number of paths can become too large to complete within the time budget.

This is an exhaustive use of DFS. Ordinary DFS for visiting reachable vertices does not enumerate every possible route.

### 4.2 Dijkstra

Dijkstra repeatedly selects the unconfirmed vertex with the lowest accumulated cost from the start. It updates neighboring costs and records the predecessor whenever it finds an improvement. Following those predecessor records from the destination reconstructs the route.

With nonnegative edge costs, a settled vertex has its minimum cost. This avoids enumerating complete alternatives, but the search has no estimate of the remaining cost to the destination.

The optimal-substructure property explains why a shortest path contains shortest subpaths. Dijkstra additionally needs nonnegative edge costs for its greedy settlement rule: an unsettled continuation cannot later make the cheapest extracted cost smaller. Negative edges would break that argument. The search expands through outgoing roads of the selected vertex; it does not update every intersection inside a geometric radius. [Dijkstra, 1959](https://ir.cwi.nl/pub/9256/9256D.pdf).

With an adjacency list and a binary heap, the standard bound is `O((|V| + |E|) log |V|)`, where V and E are vertices and edges. A timing curve from selected requests is a different object from this worst-case bound. [Cornell CS2110](https://www.cs.cornell.edu/courses/cs2110/2026sp/lectures/lec23/).

### 4.3 A*

A* selects candidates using `f(v) = g(v) + h(v)`: the cost from the start plus an estimate of the remaining cost. A useful estimate lets it reach the destination with less exploration than Dijkstra.

For distance search, this project uses straight-line distance scaled by 0.999. For travel-time search, it converts that distance into time. A safe time estimate is straight-line distance divided by a maximum possible speed, provided the modeled road costs respect that speed bound. Congestion increases the costs, so the base-speed lower bound remains usable in these experiments.

Two properties make the heuristic precise:

- **Admissibility:** `0 ≤ h(v) ≤ h*(v)`, where h* is the true minimum remaining cost.
- **Consistency:** `h(u) ≤ c(u,v) + h(v)` for each edge, with `h(goal) = 0`.

Consistency is important for a graph search that settles vertices without reopening them. Geometric lower bounds rely on road lengths and speed limits satisfying these inequalities. [UC Berkeley CS188, Note 3](https://inst.eecs.berkeley.edu/~cs188/archive/fa23/assets/notes/cs188-fa23-note03.pdf).

For a simple time-cost illustration, suppose the destination is 6 km away in a straight line and a 9 km road route permits 90 km/h. That route takes 6 minutes. A hint calculated as `6 km / 30 km/h = 12 minutes` overestimates it, whereas `6 km / 90 km/h = 4 minutes` is a valid lower bound. The maximum modeled speed matters; the average speed is not a safe substitute. This example illustrates the cost model, not a measured Jochiwon trip.

### 4.4 CCH

CCH separates preparation from route requests:

1. Build a hierarchy of the road network and its shortcut connections.
2. Calculate shortcut costs for the current road weights.
3. Search the prepared hierarchy and expand the selected shortcuts into the original roads.

The hierarchy can serve different start and destination pairs. When road weights change, shortcut costs also need updating. CCH exchanges preparation, storage, and update work for cheaper route searches.

A shortcut represents an existing sequence of roads, rather than a new physical road. For example, if u–v and v–w cost 4 and 6, a connection through v costs 10; customization compares such candidates with other available connections. The hierarchy lets a search bypass intermediate vertices, then reconstruct the road sequence. Its higher levels mean later contraction ranks, not necessarily highways or faster roads. This separates weight-independent structure from changing costs. [Dibbelt, Strasser, and Wagner](https://arxiv.org/abs/1402.0402).

Our implementation orders vertices by recursive geographic splits, postpones boundary vertices, and updates dependent shortcut costs after a change. This is an educational implementation of the three-stage design; its timings should not be treated as performance figures for an optimized CCH library.

### 4.5 LPA*

LPA* keeps the calculated state from an earlier search. When an edge cost changes, it repairs the affected values and uses the remaining calculations again.

This is useful for repeated planning with the same start and destination. Its benefit depends on how much of the old search remains useful. If many values need repairing, a fresh A* search can cost less.

LPA* retains two values for a vertex: `g(v)`, its stored cost, and `rhs(v)`, the best cost obtained by looking one incoming edge back:

`rhs(start) = 0`; otherwise `rhs(v) = min[g(u) + c(u,v)]` over predecessors u.

A mismatch between g and rhs marks state that needs repair. A cost increase can invalidate an old value and propagate to successors; the affected region can extend well beyond the changed road. This is why remembering only the final route would be insufficient. The local-consistency mechanism is described in [Koenig, Likhachev, and Furcy](https://idm-lab.org/bib/abstracts/papers/aij04.pdf).

As an illustration, suppose `g(v) = 10`, previously obtained from `g(u) = 4` and an edge costing 6. If that edge rises to 12 and no alternative is cheaper, `rhs(v)` becomes 16 while the old g remains 10. That disagreement triggers repair, including any successor costs that depend on v. It does not require discarding every unaffected value. These numbers illustrate the update rule, rather than a recorded road scenario.

The small concept demonstrations show these mechanisms step by step: DFS makes 37 visits while completing six routes, Dijkstra makes eight visits, and A* seven. The prepared CCH search examines five distinct intersections. After the illustrated D–F cost change, LPA* takes four repair steps versus seven for a fresh A* search. These counts describe the teaching graph, with different work counted for search and repair.

[Algorithm demonstrations](https://dccs-309.vercel.app/algorithms) · [Algorithm papers](references/references.md)

### What Is Reused

![Preparation and reuse in A*, CCH, and LPA*](figures/reuse-strategies.png)

The diagram separates shared network preparation from a single planner's search state. CCH still runs a search for each request; LPA* can be instantiated for many users, but each planner retains its own state. A traffic change can be represented as a new weight on the same road, including an unavailable weight for closure, while adding road connections may require new topology preparation.

## 5. Experiment Design

| Experiment | Conditions varied | Purpose |
| --- | --- | --- |
| Exhaustive search | Graph size | Find where DFS enumeration exceeds the time budget |
| Dijkstra versus A* | Graph size and route selection | Examine the effect of heuristic guidance |
| A* versus CCH | Long and short requests on the same map | Compare prepared search with fresh search |
| Traffic changes | Congestion, closure, and both | Compare recalculation and reuse |
| Travel-time detour | Original and replanned routes | Show why a longer route can be faster |
| Extension-summary analysis | Network size and route-growth conditions | Model the timing gap and compare workload trends |

The main benchmark has two tracks. One keeps the route endpoints fixed while expanding the surrounding graph. The other selects routes for each graph size. This distinction matters because a larger map and a longer requested route can have different effects on search work.

## 6. Implementation and Measurement

| Component | Implementation |
| --- | --- |
| Web application | Next.js, React, TypeScript, Tailwind CSS |
| Visualization | Leaflet and custom simulation rendering |
| Main benchmark runtime | Windows x64, Node.js v24.16.0 |
| Normal timing | 1 warm-up, then 5 measured runs per route |
| Summary | Median per route, then median across routes |
| DFS limit | 2 seconds per run |
| Hosting | Vercel |

CCH search times in the normal comparison exclude topology preparation and initial weight customization. Traffic CCH times include the changed-weight update and route search. Traffic LPA* times include applying changes and repairing an existing normal-condition search; the first plan is prepared beforehand.

Visited intersections help explain the work, while elapsed time measures its cost. A visit can involve different operations in different methods. DFS revisits vertices through different paths, CCH processes a hierarchy, and LPA* may process a vertex again while repairing its state.

Animation playback is slowed for explanation and is independent of measured calculation time. The full timing definitions are in [measurement methodology](docs/methodology.md).

### Repeated Measurement and Small Differences

For the first selected route in the 10-node growing-route track, the five measured runs give:

| Method | Minimum | Median | Maximum |
| --- | --- | --- | --- |
| Dijkstra | 0.0810 ms | 0.1339 ms | 0.1544 ms |
| A* | 0.0822 ms | 0.1191 ms | 0.1474 ms |

Source: [raw normal runs](results/raw/normal-runs.csv), `T2-n10-1`. These are benchmark repetitions, separate from the animation timings. The ranges overlap, so this sample alone does not establish a stable ranking; no significance test is claimed. In the 10-node aggregate Dijkstra is faster, illustrating that a route-level result and an aggregate answer different comparisons.

The median of route medians gives each route one contribution. It is not generally equal to pooling every timing sample, and it is not the arithmetic mean. Five repeats reduce the influence of a single outlier but do not establish a production latency distribution.

## 7. Repository Structure

```text
README.md                 Project, experiments, and analysis
docs/                     Slides, video guide, and measurement details
figures/                  Result graphs and road maps
results/
  raw/                    Measurements and road-network data
  result-summary.md       Complete result tables
docs/simulator-guide.md   Simulator guide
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

### Cold Start and Traffic-Update Costs

With `P = 88.3264 ms`, `a = 0.8811 ms`, and `q = 0.1123 ms`, the model gives:

| Requests K | A* total | CCH setup + searches |
| --- | --- | --- |
| 1 | 0.8811 ms | 88.4387 ms |
| 100 | 88.1100 ms | 99.5564 ms |
| 115 | 101.3265 ms | 101.2409 ms |
| 1,000 | 881.1000 ms | 200.6264 ms |

These are calculated totals, not batch measurements. At 115 requests the modeled advantage is only 0.0856 ms, so the exact crossing should not be treated as a stable service threshold.

For multiple traffic states, the broader CCH model is `P + Σ(update cost + searches in that state)`. A* sums its fresh-search costs. Frequent updates add repeated customization cost; high request counts help only when each state serves enough requests at favorable search times. Memory and concurrency would also need measurement.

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

### Search Visits and Repair Work

The combined Route 2 case makes the difference between work counters concrete:

| Method | Distinct vertices | Processing visits | Response time |
| --- | --- | --- | --- |
| A* | 1,372 | 1,372 | 1.1786 ms |
| CCH | 110 | 146 | 1.4859 ms |
| LPA* | 1,025 | 1,715 | 3.4264 ms |

CCH's search examines few intersections, but its response also updates **7,056 hierarchy arcs**. That count is not a number of physical intersections or additional roads. The recorded component medians are 1.2435 ms for the update and 0.2505 ms for the route search. Component medians do not have to sum to the response median.

LPA* processes some vertices more than once: 1,715 processing visits cover 1,025 distinct vertices. The result shows repair overhead alongside fewer unique vertices than A*. It does not identify a universal percentage of changed roads at which LPA* becomes slower. That boundary depends on the affected search state and the implementation cost of repairing it. Source: [Route 2, combined condition](results/raw/traffic-route-2.json).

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

### Separate Network Growth from Route Growth

The extension analysis uses an archived CSV with ten network sizes under three route-selection conditions. It spans 4,291 intersections at 5 km and 64,680 at 30 km. This is a separate dataset from the main benchmark, whose 5 km graph contains 4,006 intersections. The values in this section are an analysis of the extension summary, rather than a new benchmark execution.

![Timing gaps under three route-selection conditions](figures/extension-workloads.png)

Source: [extension summary CSV](results/raw/scaling-5-to-30km.csv). The comparison uses the CSV's `pairedMs` column as its timing-gap statistic; the displayed A* and Dijkstra summary columns are separate statistics.

| Condition | Route distance, 5 → 30 km maps | Time gap, 5 → 30 km maps |
| --- | --- | --- |
| Fixed endpoints | Approximately 6.53 km throughout | 0.213 → 0.301 ms |
| Growing route | 6.53 → 39.43 km | 0.215 → 6.073 ms |
| Selected intermediate workload | 6.53 → 14.56 km | 0.211 → 0.921 ms |

With fixed endpoints, adding surrounding roads produces a relatively small change in the timing gap. When the requested route also grows, the gap widens substantially. Network size and route length therefore need to be considered together: added vertices do not automatically become part of the search.

### A Logarithmic Model of the Timing Gap

![Logarithmic fit to the selected intermediate workload](figures/extension-log-fit.png)

The intermediate workload contains ten points. Fitting `gap(N) = a × ln(N) + b`, where N is the intersection count and the gap is in milliseconds, gives:

| Fit quantity | Value |
| --- | --- |
| a | 0.244273 |
| b | −1.813850 |
| R² | 0.990986 |

Source: the CSV's `logarithmic_workload` rows and [fit coefficients](results/extension-fit.json).

For these points, the gap increases from approximately **0.211 ms to 0.921 ms**, following a logarithmic trend with **R² ≈ 0.991**. R² describes how closely the fitted curve follows the variation in these ten values; it is not a percentage measure of route accuracy.

The logarithm captures an increasing gap whose rate of increase gradually decreases. Under this fitted model, doubling the node count adds `a × ln(2) ≈ 0.169 ms` to the predicted gap. This is a property of the fitted curve over the analyzed workload.

The quantity modeled here is the **difference between the algorithms' calculation times under a selected route-growth condition**. It is distinct from the worst-case runtime of either algorithm. The fixed-endpoint and growing-route comparisons show why the route-selection condition belongs alongside the curve when interpreting scaling.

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
- The growing-route track changes both graph size and route choice, so its results do not isolate the effect of graph size alone.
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
| Simulator guide | [Experiment conditions](docs/simulator-guide.md) |
| Simulation design | [Design choices](docs/design-decisions.md) |
| Final video | [Watch](docs/video-link.md) |
| Final slides | [PDF](docs/final-presentation.pdf) |
| Initial proposal | [Midpoint report](docs/midpoint-report.pdf) |
| Complete result tables | [Results](results/result-summary.md) |
| Data and source details | [Sources](docs/source-provenance.md) |

**Team C1:** Namgyu Jeon, Jisu Yang, and Minju Gi. My contribution covered the overall project design, experiment planning, simulation requirements, result analysis, and presentation materials. Application coding was handled by the team.

## 18. Conclusion

The experiments show three ways to reduce route-search work: use cost information to avoid exhaustive enumeration, guide the search toward the destination, and reuse calculations across requests or traffic changes.

A* reduces exploration with a heuristic. CCH makes prepared route requests cheaper at the cost of setup and updates. LPA* can repair a previous search efficiently when much of that search remains useful. The long-route, short-route, and traffic cases show where these benefits appear and where their costs outweigh them.

Choosing a route-search method therefore requires specifying the graph, request distances, update pattern, and preparation costs. Those conditions explain the results more accurately than a single overall ranking.

[References](references/references.md)
