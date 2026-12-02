# Data Sources

## Road-Network Experiments

Team C1: Namgyu Jeon, Jisu Yang, and Minju Gi.

The implementation and main measurements come from [DCCS309 revision 8af1da9](https://github.com/cocojisoo/DCCS309/tree/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd). The local filenames map to the source paths below. [File hashes](../results/source-manifest.json) identify the copies used by the analysis.

| Local file under results/raw/ | Original upstream path |
| --- | --- |
| normal-runs.csv | results/raw_runs.csv |
| normal-summary.csv | results/summary.csv |
| traffic-runs.csv | results/traffic_runs.csv |
| study-meta.json | results/study_meta.json |
| study-config.json | configs/study.json |
| traffic-index.json | public/study/traffic/index.json |
| traffic-route-2.json | public/study/traffic/T2-r2000-2.json |
| demo-r5000.json | public/study/traces/r5000.json |
| road-graph.json | public/graph/study.json |
| demo-n10.json | public/study/traces/n10.json |
| demo-r500.json | public/study/traces/r500.json |
| demo-r2000.json | public/study/traces/r2000.json |
| traffic-route-3.json | public/study/traffic/T2-r2000-3.json |

## 5–30 km Extension

`results/raw/scaling-5-to-30km.csv` is the separate project summary originally named `jochiwon-5-to-30-km-scaling.csv`. It has ten sizes for each of `fixed`, `growing`, and `logarithmic_workload`, for 30 rows total. Its 5 km graph has 4,291 intersections, compared with 4,006 in the main benchmark.

The figures use the `pairedMs` field. The logarithmic fit uses the ten `logarithmic_workload` rows and produces R² approximately 0.991. The original paired repetitions, graph-generation procedure, and execution metadata are unavailable, so the field's aggregation cannot be reconstructed from the method summary columns. The CSV supports rebuilding the plots and fit, rather than rerunning the original benchmark.

## Map Data

© OpenStreetMap contributors, [Open Database License](https://www.openstreetmap.org/copyright). The saved graph includes coordinates, road geometry, OSM timestamp, and source hash. The route figures are drawn from this graph and saved edge IDs.

## Project Documents

- [Final slides](final-presentation.pdf): the 24-slide team presentation.
- [Midpoint report](midpoint-report.pdf): the initial project proposal, preceding the final CCH/LPA* scope.
- [Final video](video-link.md).
