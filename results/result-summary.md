# Result summary

These are archived measurements from the team repository, not new benchmark runs. Computation times below are in milliseconds; vehicle travel times have their own units. The tables and figures use the measurements in `results/raw/`.

## 1. Growing-route benchmark

The time is the median of each route's five-run median. Route endpoints vary with size; these rows cannot isolate the effect of node count. DFS timeout values remain in the time summary.

| Size | Nodes | Method | Time (ms) | Unique nodes | Timeout fraction |
| --- | --- | --- | --- | --- | --- |
| n10 | 10 | DFS enumeration | 0.0408 | 8.5 | 0 |
| n10 | 10 | Dijkstra | 0.1124 | 6 | 0 |
| n10 | 10 | A* | 0.1216 | 4.5 | 0 |
| n10 | 10 | CCH | 0.0229 | 4.5 | 0 |
| n10 | 10 | LPA* | 0.2248 | 4.5 | 0 |
| r500 | 80 | DFS enumeration | 0.2496 | 79 | 0 |
| r500 | 80 | Dijkstra | 0.1043 | 50 | 0 |
| r500 | 80 | A* | 0.1003 | 29.5 | 0 |
| r500 | 80 | CCH | 0.0194 | 13 | 0 |
| r500 | 80 | LPA* | 0.2102 | 29.5 | 0 |
| r1000 | 552 | DFS enumeration | 2000.0399 | 298.5 | 1 |
| r1000 | 552 | Dijkstra | 0.7493 | 353.5 | 0 |
| r1000 | 552 | A* | 0.3437 | 125.5 | 0 |
| r1000 | 552 | CCH | 0.0877 | 49.5 | 0 |
| r1000 | 552 | LPA* | 0.6334 | 125.5 | 0 |
| r2000 | 1573 | DFS enumeration | 2000.0504 | 930 | 1 |
| r2000 | 1573 | Dijkstra | 3.0636 | 1247 | 0 |
| r2000 | 1573 | A* | 1.3801 | 386 | 0 |
| r2000 | 1573 | CCH | 0.3983 | 114.5 | 0 |
| r2000 | 1573 | LPA* | 2.5736 | 386 | 0 |
| r3000 | 2455 | DFS enumeration | 2000.0544 | 1114 | 1 |
| r3000 | 2455 | Dijkstra | 3.1723 | 1812.5 | 0 |
| r3000 | 2455 | A* | 1.0824 | 283.5 | 0 |
| r3000 | 2455 | CCH | 0.391 | 130 | 0 |
| r3000 | 2455 | LPA* | 2.0923 | 283.5 | 0 |
| r5000 | 4006 | DFS enumeration | 2000.0628 | 1663 | 1 |
| r5000 | 4006 | Dijkstra | 4.7094 | 3222 | 0 |
| r5000 | 4006 | A* | 1.6714 | 688 | 0 |
| r5000 | 4006 | CCH | 0.562 | 167 | 0 |
| r5000 | 4006 | LPA* | 3.7354 | 688 | 0 |

## 2. Presentation demonstration: the same 5 km map

These values belong to the saved animation traces, not the aggregate benchmark table. CCH values include only the prepared route search.

| Route | Straight-line separation (m) | A* (ms) | CCH search (ms) | A* unique nodes | CCH unique nodes |
| --- | --- | --- | --- | --- | --- |
| 1 | 4404.55 | 0.2462 | 0.1176 | 674 | 196 |
| 2 | 6638.73 | 0.8811 | 0.1123 | 2400 | 183 |
| 3 | 174.12 | 0.0128 | 0.0535 | 6 | 113 |

## 3. CCH preparation, outside normal search timers

| Size | Nodes | Topology preparation (ms) | Initial weight customization (ms) | Shortcut count |
| --- | --- | --- | --- | --- |
| n10 | 10 | 0.7623 | 0.1767 | 4 |
| n15 | 15 | 0.2315 | 0.0393 | 9 |
| n20 | 20 | 0.1337 | 0.0430 | 13 |
| n25 | 25 | 0.1710 | 0.0401 | 20 |
| n30 | 30 | 0.2201 | 0.0321 | 18 |
| n40 | 40 | 0.2854 | 0.0456 | 44 |
| n50 | 50 | 0.4219 | 0.1153 | 66 |
| n75 | 73 | 1.1152 | 0.0401 | 121 |
| n100 | 96 | 1.0196 | 0.0527 | 204 |
| n200 | 192 | 2.4673 | 0.2521 | 556 |
| r500 | 80 | 0.6502 | 0.0352 | 109 |
| r1000 | 552 | 13.2650 | 0.3930 | 1816 |
| r2000 | 1573 | 31.2025 | 2.4697 | 8952 |
| r3000 | 2455 | 45.6499 | 2.5218 | 14437 |
| r5000 | 4006 | 83.8350 | 4.4914 | 25483 |

## 4. Changed traffic: summary across three routes

Each route has five measured responses. The table takes a median across the three route medians. CCH includes the weight update and route search; LPA* includes repairing its existing plan. Both exclude their initial preparation. Component medians need not add to the median total.

| Scenario | Method | Response (ms) | CCH update (ms) | CCH search (ms) | Unique nodes |
| --- | --- | --- | --- | --- | --- |
| congestion | A* | 1.8115 | - | - | 593 |
| congestion | CCH | 1.8460 | 1.5272 | 0.2709 | 110 |
| congestion | LPA* | 2.6633 | - | - | 499 |
| closure | A* | 1.2630 | - | - | 447 |
| closure | CCH | 1.0593 | 0.7738 | 0.2836 | 110 |
| closure | LPA* | 1.0891 | - | - | 120 |
| both | A* | 1.2798 | - | - | 593 |
| both | CCH | 1.5635 | 1.2647 | 0.2944 | 110 |
| both | LPA* | 3.4264 | - | - | 500 |

## 5. Route 2: a longer route can save travel time

Saved congestion demonstration, separate from the aggregate summary.

| Choice | Length (km) | Estimated travel (minutes) |
| --- | --- | --- |
| Original route, normal conditions | 3.805 | 7.609 |
| Original route, after congestion | 3.805 | 18.895 |
| New route, after congestion | 4.490 | 10.197 |

## 6. Selected-route comparisons

| Graph | Route | DFS (ms) | Dijkstra (ms) | A* (ms) |
| --- | --- | --- | --- | --- |
| n10 | 1 | 0.0684 | 0.0294 | 0.0280 |
| r500 | 1 | 0.4690 | 0.0099 | 0.0085 |
| r2000 | 1 | 2000.1075 | 0.7073 | 0.1036 |

The r2000 DFS value is a timeout, not completed execution. These saved route traces differ from the aggregate benchmark.

| Traffic condition | Route | A* (ms) | CCH (ms) | LPA* (ms) |
| --- | --- | --- | --- | --- |
| congestion | 2 | 2.3241 | 1.8460 | 1.5858 |
| closure | 2 | 2.7619 | 0.9938 | 0.5749 |
| both | 2 | 1.1786 | 1.4859 | 3.4264 |
| congestion | 3 | 1.8115 | 1.5655 | 2.6637 |
| closure | 3 | 1.2630 | 1.0593 | 1.5653 |
| both | 3 | 1.5646 | 1.5635 | 3.2408 |

## 7. Archived 5–30 km extension

This is a separate summary archive, not part of the pinned main benchmark. Its 5 km graph contains 4,291 nodes rather than 4,006. The pairedMs column is the archived paired gap statistic, not the subtraction of the two displayed algorithm summary times. Individual paired runs, graph-generation code, and runtime metadata are unavailable in this archive.

| Condition | Radius (km) | Nodes | Route distance (km) | Recorded time difference (ms) |
| --- | --- | --- | --- | --- |
| fixed | 5 | 4291 | 6.5282919 | 0.21255 |
| fixed | 6 | 4957 | 6.5282919 | 0.24105 |
| fixed | 7.5 | 6480 | 6.5282919 | 0.2878 |
| fixed | 9 | 7409 | 6.5282919 | 0.29795 |
| fixed | 11 | 10020 | 6.5282919 | 0.2911 |
| fixed | 14 | 15926 | 6.5282919 | 0.30115 |
| fixed | 17 | 22988 | 6.5282919 | 0.2962 |
| fixed | 20 | 34034 | 6.5282919 | 0.3016 |
| fixed | 25 | 48276 | 6.5282919 | 0.30685 |
| fixed | 30 | 64680 | 6.5282919 | 0.3009 |
| growing | 5 | 4291 | 6.5282919 | 0.21475 |
| growing | 6 | 4957 | 8.4602279 | 0.26275 |
| growing | 7.5 | 6480 | 9.5621424 | 0.3759 |
| growing | 9 | 7409 | 12.085595 | 0.38195 |
| growing | 11 | 10020 | 14.406312 | 0.6194 |
| growing | 14 | 15926 | 17.915075 | 1.1577 |
| growing | 17 | 22988 | 22.968283 | 1.426 |
| growing | 20 | 34034 | 24.512945 | 2.19425 |
| growing | 25 | 48276 | 32.789429 | 3.65005 |
| growing | 30 | 64680 | 39.427095 | 6.073 |
| logarithmic_workload | 5 | 4291 | 6.5282919 | 0.21085 |
| logarithmic_workload | 6 | 4957 | 7.2030115 | 0.28615 |
| logarithmic_workload | 7.5 | 6480 | 8.237258 | 0.34785 |
| logarithmic_workload | 9 | 7409 | 8.7063474 | 0.3886 |
| logarithmic_workload | 11 | 10020 | 9.4581004 | 0.41965 |
| logarithmic_workload | 14 | 15926 | 10.97145 | 0.51075 |
| logarithmic_workload | 17 | 22988 | 12.131717 | 0.6277 |
| logarithmic_workload | 20 | 34034 | 12.423483 | 0.72935 |
| logarithmic_workload | 25 | 48276 | 13.891818 | 0.8178 |
| logarithmic_workload | 30 | 64680 | 14.563527 | 0.9211 |

## 8. What was checked

- 5,625 normal raw rows and 135 traffic raw rows are archived.
- The archived normal run log lists zero distance mismatches against Dijkstra. This is a recorded check, not a new independent proof.
- All 135 archived traffic response rows report success.
- The extension fit is descriptive, not a complexity proof. No industry-wide speedup is inferred.

See [methodology](../docs/methodology.md) for the measurement boundaries.
