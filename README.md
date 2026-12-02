# Comparing Optimal-Route Algorithms on the Jochiwon Road Network

**A personal project portfolio by Namgyu Jeon · Algorithms, Group C1**

[Open the simulator](https://dccs-309.vercel.app/study) · [Watch the final presentation](https://drive.google.com/file/d/1xjkjP-UkecN_3OVRdx2L8jkakYuLYRuF/view?usp=sharing) · [Presentation slides](docs/final-presentation.pdf) · [Team source code](https://github.com/cocojisoo/DCCS309)

I designed this project around a question that sounds simple: **what makes one route-search algorithm better than another?** Finding a short route is one part of the answer. The time needed to calculate it, the preparation needed beforehand, and the work required when traffic changes matter too.

Our team compared DFS-based exhaustive enumeration, Dijkstra, A*, Customizable Contraction Hierarchies (CCH), and Lifelong Planning A* (LPA*) on an OpenStreetMap-derived road network around Jochiwon, South Korea. Some of the most useful results were the exceptions: a prepared CCH search could be much faster than A*, yet lose on a short route in the same map. Reusing a previous search with LPA* could help after a closure, yet cost more than starting again in another scenario.

My responsibility covered the overall project design and the non-code work: defining the problem, shaping the experiments and simulation requirements, interpreting results, preparing the presentation, and responding to questions. The application implementation was team work outside my personal coding contribution. This repository documents the design and what I learned from the evidence.

## Contents

1. [Project overview](#1-project-overview)
2. [Problem definition](#2-problem-definition)
3. [Why two different times matter](#3-why-two-different-times-matter)
4. [The five algorithms](#4-the-five-algorithms)
5. [Simulation design](#5-simulation-design)
6. [Environment and measurement boundaries](#6-environment-and-measurement-boundaries)
7. [Repository structure](#7-repository-structure)
8. [Experiment 1: exhaustive search reaches its limit](#8-experiment-1-exhaustive-search-reaches-its-limit)
9. [Experiment 2: Dijkstra and A* as the graph grows](#9-experiment-2-dijkstra-and-a-as-the-graph-grows)
10. [Experiment 3: CCH on long and short requests](#10-experiment-3-cch-on-long-and-short-requests)
11. [Experiment 4: responding to changed traffic](#11-experiment-4-responding-to-changed-traffic)
12. [Experiment 5: a longer route with a shorter travel time](#12-experiment-5-a-longer-route-with-a-shorter-travel-time)
13. [Key findings and trade-offs](#13-key-findings-and-trade-offs)
14. [Questions that changed my interpretation](#14-questions-that-changed-my-interpretation)
15. [Limitations](#15-limitations)
16. [What I would test next](#16-what-i-would-test-next)
17. [Project materials and my contribution](#17-project-materials-and-my-contribution)
18. [Conclusion and references](#18-conclusion-and-references)

## 1. Project Overview

A route planner represents intersections as vertices and directed road segments as edges. An edge has a cost: distance in a distance-based experiment, or estimated travel time in a traffic experiment. The planner must find a route with the lowest total cost.

I wanted the comparison to explain *why* the algorithms behave differently. A faster animation alone cannot explain that. The simulator therefore shows the roads examined, the route returned, and numerical measurements alongside the animation. Separate classroom examples explain the algorithm mechanics before the real-road experiments.

The project developed from a comparison of three search methods into a study of three different ways to reduce work:

- **Avoid unnecessary exploration:** A* uses a lower-bound estimate toward the destination.
- **Prepare information that different requests can reuse:** CCH builds a hierarchy and shortcut costs.
- **Preserve work from an earlier, related request:** LPA* repairs a previous search after edge costs change.

These are different design choices. They do not produce a single ranking that applies to every request.

## 2. Problem Definition

The main questions were:

1. Can each method return the minimum-cost route under the model used in the experiment?
2. How much calculation is needed as the graph and the route request change?
3. When does preparation or reuse save enough work to justify its cost?
4. After congestion or a closure, how does the selected route change?

The static experiments minimize road distance. Every road uses the same base speed of **30 km/h**, so minimizing distance also minimizes estimated travel time in those experiments. The traffic experiments change travel-time costs; the fastest route can then be longer in distance.

“Optimal” always means optimal for the graph and costs supplied to the algorithm. It does not mean the route is guaranteed to be the fastest on an actual drive through Jochiwon.

## 3. Why Two Different Times Matter

**Computation time** is the time the computer spends finding a route. It is measured in milliseconds here. **Vehicle travel time** is the estimated time required to drive the selected route. It is measured in seconds or minutes.

A 1 ms improvement in calculation does not save a driver one minute on the road. A traffic-aware detour can save travel time even when finding it takes slightly longer. The project keeps these quantities separate so a faster calculation is not mistaken for a better driving route.

Animation playback has a third, separate duration. The steps are slowed down for explanation; playback duration is not an algorithm benchmark.

## 4. The Five Algorithms

| Method | How I explain it | What it saves | What it still costs |
| --- | --- | --- | --- |
| DFS-based enumeration | Follow one possible route, backtrack, and try other simple routes. Keep the best completed route. | Little preparation is needed. | The number of possible routes can become enormous. |
| Dijkstra | Repeatedly settle the intersection with the smallest known cost from the start. | Avoids enumerating complete routes. | Has no estimate telling it which direction leads toward the goal. |
| A* | Combine the known cost so far with a lower-bound estimate of the remaining cost. | Can avoid exploring areas unlikely to improve the answer. | Computes estimates and still performs a fresh search for each independent request in this implementation. |
| CCH | Prepare a hierarchy, compute shortcut costs, and search through that prepared structure. | Can make later route requests cheaper. | Preparation, weight updates, storage, and shortcut unpacking have costs. |
| LPA* | Keep the previous search state and repair the parts affected by changed costs. | Can avoid repeating unchanged work for a related planning problem. | Maintaining and repairing that state can exceed the cost of a fresh A* search. |

An important distinction: the DFS experiment **enumerates simple paths** to look for a shortest one. Ordinary DFS used only to visit reachable vertices does not enumerate every possible path and has a different performance interpretation.

For A*, the hint must match the cost being optimized. A straight-line distance is appropriate as a distance lower bound. For travel time, it must be converted into a safe time lower bound, such as distance divided by an upper bound on speed. Our traffic model only increases costs or closes roads relative to its base-speed model. A real network with varying speeds needs a corresponding lower-bound design.

CCH's shortcuts are stored summaries of paths, not new physical roads. LPA*'s memory is the state of an earlier search, not a cache of every possible driver's route. The [CCH paper](https://arxiv.org/abs/1402.0402) and [LPA* paper](https://idm-lab.org/bib/abstracts/papers/aij04.pdf) provide the underlying methods; our application is an educational implementation.

## 5. Simulation Design

| Experiment | What changes | What the comparison can explain |
| --- | --- | --- |
| Small graph to real road network | Available intersections and roads | Why exhaustive route enumeration becomes impractical |
| Fixed-endpoint growth | More surrounding graph, with the same endpoints | Sensitivity to the available graph while preserving the request |
| Growing-route track | Graph size and selected endpoints | Behavior on a collection of larger-map requests, with route differences acknowledged |
| Long and short routes in one map | Start and destination | Whether CCH helps every route request |
| Congestion, closure, both | Travel-time edge costs or road availability | Cost of a fresh search versus updating prepared or remembered state |

The configured graph ladder includes small intersection targets and radial cuts at 0.5, 1, 2, 3, and 5 km. After graph construction, the recorded radial sizes are **80, 552, 1,573, 2,455, and 4,006 intersections**. A radius label is not the length of the requested route. It is also not interchangeable with the graph's vertex count.

Traffic experiments use the 2 km graph and three selected routes. Congestion multiplies selected road costs by factors between 3 and 6. Closure scenarios remove selected roads from use. The implementation rejects closure choices that would disconnect the selected start and destination; consequently, these scenarios do not evaluate unreachable destinations.

## 6. Environment and Measurement Boundaries

| Part | Project implementation |
| --- | --- |
| Web application | Next.js, React, TypeScript, Tailwind CSS |
| Road visualization | Leaflet and custom simulation rendering |
| Road network source | OpenStreetMap-derived directed driving graph |
| Recorded normal benchmark runtime | Node.js v24.16.0, Windows x64 |
| Normal timing protocol | One warm-up, then five measured runs per route |
| DFS time budget | Two seconds per run |
| Published summary | Per-route medians, then a median across routes |
| Hosting | Vercel |

The normal raw archive contains **5,625 rows** and the traffic archive contains **135 rows**. These counts include repetitions; they are not counts of independent maps or users. The normal run log records no route-length mismatches against the Dijkstra reference for the checks performed.

The timer boundary matters as much as the displayed number:

| Comparison | Timed work | Work already completed before timing |
| --- | --- | --- |
| Normal A* | Fresh route search | Graph construction |
| Normal CCH | Prepared route search | Topology preparation and initial weight customization |
| Traffic A* | Fresh search on changed costs | Changed graph/cost inputs |
| Traffic CCH | Shortcut-cost update plus route search | Topology preparation and normal-cost customization |
| Traffic LPA* | Apply changes and repair the previous search | Initial normal-condition plan |

This repository preserves the team results at commit [`8af1da9`](https://github.com/cocojisoo/DCCS309/tree/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd). The live application can change later. Saved animation traces and benchmark summaries are separate result sets; I label them separately below. [Full methodology](docs/methodology.md) · [Source provenance](docs/source-provenance.md)

## 7. Repository Structure

```text
README.md                       Project narrative and experiment interpretation
docs/
  final-presentation.pdf        Final team slides, exported without content changes
  midpoint-report.pdf           Original project proposal; historical context
  methodology.md                Costs, timers, repetitions, and limitations
  design-decisions.md           My design choices and lessons
  video-link.md                 Final video and chapter guide
  simulation-video-links.md     Simulator and demonstration guide
  source-provenance.md          Archived sources and attribution
figures/                        Charts and a road map derived from archived data
results/
  raw/                          Public upstream measurement and graph snapshots
  result-summary.md             Rebuilt tables
  source-manifest.json          File hashes and upstream commit
scripts/build_results.py        Rebuild the figures and tables
simulation/README.md            Team implementation and reproduction entry points
references/references.md        Papers, project sources, and data credits
```

## 8. Experiment 1: Exhaustive Search Reaches Its Limit

### Objective

Show why trying complete alternatives is a poor way to scale shortest-route search, even though the idea is easy to understand on a tiny graph.

### Results

In the growing-route summary, DFS enumeration has a recorded median of **0.0408 ms** on the 10-node graph and **0.2496 ms** on the 80-node graph. On the 1,573-node and 4,006-node graphs, every recorded run in that track reaches the two-second time budget.

A timeout is not a completed route-search result. Its visit count describes work done before stopping, and a route found along the way is not certified as the best one unless enumeration finishes. The reported roughly 2,000 ms values reflect the stopping budget; they do not measure how long exhaustive completion would take.

### What I learned

The useful contrast is how the search is organized. Dijkstra and A* compare accumulated costs without having to enumerate every complete route. Calling all DFS applications “slow” would miss the point: this particular task and this exhaustive use of DFS create the difficulty.

[Raw normal results](results/raw/normal-runs.csv) · [Summary tables](results/result-summary.md)

## 9. Experiment 2: Dijkstra and A* as the Graph Grows

### Objective

Examine whether directing exploration toward the destination reduces work, while separating graph growth from changes in the route request.

![Dijkstra and A* growth comparison with fixed and varying route endpoints](figures/scaling-comparison.png)

### Results

The following values are from the growing-route aggregate benchmark, not the individual presentation animation:

| Graph | Dijkstra (ms) | A* (ms) |
| --- | --- | --- |
| 10 intersections | 0.1124 | 0.1216 |
| 80 intersections | 0.1043 | 0.1003 |
| 1,573 intersections | 3.0636 | 1.3801 |
| 4,006 intersections | 4.7094 | 1.6714 |

At 4,006 intersections, A* is about **2.82 times faster** in this aggregate. Its median unique-vertex count is 688, compared with 3,222 for Dijkstra. However, on the 10-node aggregate Dijkstra is slightly faster. Fewer examined vertices do not guarantee lower elapsed time because heuristic calculations, queue operations, runtime behavior, and measurement variation also matter.

### Interpretation

The fixed-endpoint panel and varying-endpoint panel answer different questions. In the second, both graph size and the route request change. It would be too strong to attribute the whole time difference to input size alone.

These measurements also do **not** establish logarithmic running time or a logarithmically growing time gap. A plot's appearance, a logarithmic axis, and an algorithm's complexity are different claims. I keep the measured points on ordinary axes and avoid fitting a curve to a desired conclusion.

## 10. Experiment 3: CCH on Long and Short Requests

### Objective

Use the same 4,006-intersection map to ask whether a prepared hierarchy benefits every request equally.

![A* and CCH search times for two routes in the same map](figures/cch-route-comparison.png)

### Results from the Saved Presentation Traces

| Request | Straight-line separation | A* search | CCH prepared search | A* / CCH unique vertices |
| --- | --- | --- | --- | --- |
| Route 2 | 6.639 km | 0.8811 ms | 0.1123 ms | 2,400 / 183 |
| Route 3 | 0.174 km | 0.0128 ms | 0.0535 ms | 6 / 113 |

On Route 2, CCH's prepared search is approximately **7.85 times faster**. On Route 3, A* is approximately **4.18 times faster**. Route 2's actual returned road distance is 9.936 km; 6.639 km describes its straight-line separation.

### Why the Ranking Changes

For the short request, A* finds the answer after examining only six unique vertices. CCH still has to search its hierarchy; preparation does not guarantee that this particular search uses fewer vertices. On the longer request, the prepared structure avoids much more work.

The CCH topology preparation recorded for this graph takes **83.8350 ms**, with **4.4914 ms** for initial customization. Neither belongs to the 0.1123 ms search value. A single cold request therefore does not recover the setup cost in this example.

If the same prepared metric serves repeated requests, a simple cost model is:

```text
A* total      = K × a
CCH total     = P + K × q
break-even K  > P / (a − q), provided a > q
```

Here, `P` is preparation plus initial customization, `a` is fresh A* time, and `q` is prepared CCH search time. Substituting the Route 2 trace and the recorded setup gives a threshold of approximately **115 requests**. This is an illustrative calculation combining separately recorded values, **not a measured 115-user workload**. It assumes identical per-request costs, unchanged weights, and no concurrency or memory effects. If `q` is greater than or equal to `a`, repeated requests of that kind do not pay back setup through this model.

[Saved demonstration data](results/raw/demo-r5000.json) · [Preparation table](results/result-summary.md#3-cch-preparation-outside-normal-search-timers)

## 11. Experiment 4: Responding to Changed Traffic

### Objective

Compare three responses to the same changed cost snapshot: search again with A*, update CCH shortcut costs and search, or repair an existing LPA* search.

![Changed-traffic response time for A*, CCH and LPA*](figures/traffic-comparison.png)

### Aggregate Results Across Three Routes

| Changed condition | A* | CCH update + search | LPA* repair |
| --- | --- | --- | --- |
| Congestion | 1.8115 ms | 1.8460 ms | 2.6633 ms |
| Closure | 1.2630 ms | 1.0593 ms | 1.0891 ms |
| Congestion + closure | 1.2798 ms | 1.5635 ms | 3.4264 ms |

The aggregate does not support the statement that CCH or LPA* is always faster after a traffic change. CCH has the lowest aggregate time in the closure scenario; A* has the lowest in the other two.

The saved Route 2 demonstration tells a more specific story. Under closure, LPA* takes **0.5749 ms**, CCH **0.9938 ms**, and A* **2.7619 ms**. Under congestion and closure together, A* takes **1.1786 ms**, CCH **1.4859 ms**, and LPA* **3.4264 ms**. Those are saved demonstration values, not the three-route aggregate.

### Interpretation

LPA* saves work only when enough of its old search remains useful. Updating inconsistent search state also takes work. The number of changed roads alone cannot predict a winner: where those changes occur and how far their effects propagate matter.

CCH reuses information about the network and its shortcut costs. LPA* reuses state from one related planning problem. Both reuse work, but they reuse different things.

The website also contains a table for 1, 10, 100, and 1,000 route requests. Its numbers are **calculated projections from measured medians**: CCH is modeled as one customization plus `K` searches. They are not a load test with that many users. In addition, the three traffic routes have route-specific changed-cost snapshots, so sharing one customization across all three is not directly validated by these runs. A proper shared-update experiment would apply one identical changed metric to all requests.

## 12. Experiment 5: A Longer Route with a Shorter Travel Time

### Objective

Explain the difference between the shortest-distance route and the fastest route under congestion, using a case that can be followed visually.

![Original and replanned routes on the Jochiwon road network](figures/jochiwon-detour.png)

Map data: © OpenStreetMap contributors, available under the [ODbL](https://www.openstreetmap.org/copyright). The map is drawn from the archived team graph; red roads have increased costs in this scenario.

![Estimated vehicle travel time before and after congestion](figures/travel-time-detour.png)

| Route 2 choice | Road distance | Estimated vehicle travel time |
| --- | --- | --- |
| Original route, normal costs | 3.805 km | 7.61 min |
| Keep that route after congestion | 3.805 km | 18.89 min |
| Replan after congestion | 4.490 km | 10.20 min |

The detour adds approximately **0.685 km** but saves approximately **8.70 minutes** compared with staying on the original route under the changed costs. It remains slower than the original trip under normal conditions.

This is a travel-cost result, not a claim that one search method produces a shorter driving time than another. In the saved scenario, A*, CCH, and LPA* return the same route cost. Their calculation times differ.

## 13. Key Findings and Trade-offs

| Finding | What the evidence supports | What I would not conclude |
| --- | --- | --- |
| Exhaustive enumeration times out on larger graphs | It is unsuitable for completing this shortest-route workload within the chosen budget. | DFS is unsuitable for every graph task. |
| A* often examines fewer vertices than Dijkstra | A useful destination estimate can reduce exploration. | A* must be faster for every same-map request. |
| CCH can make a prepared route search much faster | Hierarchy preparation can reduce later search work. | The prepared-search time includes cold setup, or the same speedup holds for every route. |
| LPA* can repair a route efficiently | Related planning problems can benefit from retained search state. | Every small change, or every closure, makes LPA* faster. |
| A detour saves modeled travel time | The minimum-distance and minimum-time objectives can diverge. | The synthetic delay factors predict real Jochiwon traffic. |

What matters is the workload: graph structure, route distance, change location, number of future requests, and which costs are included. “Best algorithm” is incomplete without these conditions.

## 14. Questions That Changed My Interpretation

Preparing the presentation and answering questions made me revisit how results should be explained.

**Did the CCH speedup include preparation?** No. The normal demonstration uses a prepared search. The preparation numbers exist separately; omitting them from the discussion would overstate the result.

**Was the 100-request example actually executed?** The many-request table calculates an estimate from measured component times. It demonstrates a cost model, not a real service benchmark. I now make that distinction explicit.

**Did a larger map alone cause A* to improve relative to Dijkstra?** The growing-route experiment also changes the requested endpoints. The fixed-endpoint experiment is necessary to discuss graph growth more carefully.

**Does a graph that looks logarithmic establish logarithmic complexity?** No. The recorded samples do not establish such a claim. A defensible scaling study would require additional sizes, controlled workloads, uncertainty estimates, and a justified analysis.

**Do fewer visited intersections guarantee less time?** No. Each method performs different work per visit. CCH's shortcut updates and LPA*'s consistency maintenance are examples of work that a vertex count alone does not capture.

These questions made the project more useful to me. Explaining a result requires stating what was measured, what was left outside the timer, and which conclusion the experiment can actually support.

## 15. Limitations

- The largest radial benchmark has 4,006 intersections. We did not measure a national-scale routing service.
- The graph uses real road geometry, but speeds and traffic changes are simplified. Real speed limits, signals, turn penalties, incident predictions, and driver behavior are not modeled as a complete traffic system.
- The traffic comparison covers three routes and one normal-to-changed snapshot per scenario, with repeated measurements. It is not a continuous stream of changing traffic events.
- Graph size and route characteristics vary together in the growing-route track.
- Five measurements per route do not fully characterize sub-millisecond runtime variation. No confidence intervals or cross-machine study are reported here.
- Preparation and memory costs are not part of every timing comparison. We did not establish a general break-even request count.
- Dijkstra agreement checks are useful regression evidence, not exhaustive independent verification of all algorithm cases.
- The saved demonstration timings and aggregate benchmark timings come from different measurement paths. They should not be mixed into a single empirical ranking.
- The team's educational implementations should not be treated as performance benchmarks of optimized industrial CCH or LPA* libraries.

## 16. What I Would Test Next

First, I would preserve the same endpoints while expanding the graph, then separately vary route distance within a fixed graph. That would make the two effects easier to distinguish.

Second, I would apply one shared traffic update and issue many different route requests against exactly the same changed metric. I would measure cold setup, update time, search time, total time, and memory separately. That would replace the many-request projection with an actual workload experiment.

Third, I would give LPA* a sequence of controlled changes, varying their number and location. Changes near the start, near the destination, on the previous route, and away from it should be tested separately. Fresh A* would remain the baseline after every event.

Finally, I would add repeated benchmark sessions and larger networks before discussing scaling. More realistic routing costs should also be distinguished from search acceleration: a fast engine cannot compensate for inaccurate traffic estimates.

The broader engineering direction is to combine good cost models with efficient routing. For example, the public [OSRM documentation](https://github.com/Project-OSRM/osrm-backend/wiki/Running-OSRM) describes separate CH and MLD workflows. That is a concrete example of routing systems offering different preparation strategies. It does not establish which algorithm every commercial navigation application uses.

## 17. Project Materials and My Contribution

| Material | Link |
| --- | --- |
| Interactive simulator | [Live project](https://dccs-309.vercel.app/study) |
| Algorithm explanations | [Concept demonstrations](https://dccs-309.vercel.app/algorithms) |
| Final presentation video | [Google Drive video](https://drive.google.com/file/d/1xjkjP-UkecN_3OVRdx2L8jkakYuLYRuF/view?usp=sharing) |
| Video chapters | [Chapter guide](docs/video-link.md) |
| Final slides | [PDF](docs/final-presentation.pdf) |
| Initial project proposal | [Midpoint report](docs/midpoint-report.pdf) |
| Team implementation at the archived revision | [Pinned source](https://github.com/cocojisoo/DCCS309/tree/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd) |
| Derived tables and raw results | [Results](results/result-summary.md) |
| Experiment and communication design | [Design decisions](docs/design-decisions.md) |

I led the project design and non-code work. This included deciding what the audience should learn, translating that goal into experiments, specifying readable simulation states, organizing the presentation, and examining the questions that followed. I do not claim the application code as my individual implementation. The simulator and its recorded results are team deliverables.

The linked midpoint report is an early proposal. The final project expanded beyond its original scope, particularly through the CCH and LPA* comparisons. Its planned methods should not be read as a description of every final implementation detail.

## 18. Conclusion and References

I started by asking which algorithm could find a route fastest. The project taught me to ask a more precise question: **fastest for which request, after which preparation, and under which changes?**

A* reduces exploration using a destination estimate. CCH moves work into reusable network preparation. LPA* preserves useful work from a related search. Each approach can save time, and each introduces its own costs. The strongest result of this project is the ability to explain those differences without turning a favorable example into a universal rule.

Primary references and source locations are collected in [references/references.md](references/references.md). Road data credit belongs to [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). The narrative structure follows my earlier [autonomous-driving network portfolio](https://github.com/Namgyu-Jeon/Latency-Critical-Network-Technologies-for-Autonomous-Driving).
