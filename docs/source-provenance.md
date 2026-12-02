# Data Sources

## Road-Network Experiments

Team C1: Namgyu Jeon, Jisu Yang, and Minju Gi.

The implementation and main measurements come from DCCS309 revision 8af1da9. The local filenames map to the source paths below. [File hashes](../results/source-manifest.json) identify the copies used by the analysis.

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

## Extension Summary Analysis

The [5–30 km CSV](../results/raw/scaling-5-to-30km.csv) is an extension summary stored separately from the main benchmark. It contains ten values under each of three conditions. The plots use `pairedMs`, and the logarithmic model uses the `logarithmic_workload` rows. The [fit coefficients](../results/extension-fit.json) describe a least-squares fit to those ten values. Network size and route distance are reported together in the article.

## Map Data

© OpenStreetMap contributors, [Open Database License](https://www.openstreetmap.org/copyright). The saved graph includes coordinates, road geometry, OSM timestamp, and source hash. The route figures are drawn from this graph and saved edge IDs.

## Project Documents

- [Final slides](final-presentation.pdf): the 24-slide team presentation.
- [Midpoint report](midpoint-report.pdf): the initial project proposal, preceding the final CCH/LPA* scope.
- [Final video](video-link.md).
