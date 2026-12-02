# Source provenance and attribution

## Team project

Team: Group C1 — Namgyu Jeon, Jisu Yang, and Minju Gi.

Public source repository: [cocojisoo/DCCS309](https://github.com/cocojisoo/DCCS309).

Archived revision: [`8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd`](https://github.com/cocojisoo/DCCS309/tree/8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd), read on 2026-12-02. The original repository and its branches were not changed to produce this portfolio.

## Archived public data

All paths in the right column refer to that exact upstream revision. [source-manifest.json](../results/source-manifest.json) records SHA-256 hashes of the local copies.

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

The generated charts and tables analyze these archived records. They are not screenshots of a newly executed benchmark. The road map is redrawn from the archived graph and route IDs, with unchanged route choices.

## Separate extension archive

`results/raw/scaling-5-to-30km.csv` preserves the project archive named `jochiwon-5-to-30-km-scaling.csv`. It contains 30 summary rows: ten graph sizes for each of `fixed`, `growing`, and `logarithmic_workload`. It is not a file from the pinned team benchmark. Its 5 km graph contains 4,291 intersections rather than 4,006.

The supplied logarithmic-fit image corresponds to the `logarithmic_workload` rows and their `pairedMs` field. The English figure is redrawn from those numeric rows; a least-squares fit against the natural logarithm of node count reproduces R² approximately 0.991. The comparison figure shows all three archived workloads to preserve the effect of route selection.

The archive does not retain individual paired repetitions, its complete graph-generation procedure, or original runtime metadata. The paired-gap aggregation therefore cannot be independently reconstructed, and the two displayed method summaries must not be subtracted as though that were the stored `pairedMs` statistic. Only the chart and fit can be rebuilt from the retained summary. This is exploratory evidence, not proof of logarithmic algorithm complexity or an independently reproduced extended benchmark.

## Road data

Map data: © OpenStreetMap contributors, under the [Open Database License](https://www.openstreetmap.org/copyright). The graph snapshot is OSM-derived data; its data-license obligations remain applicable. The archived metadata records the OSM timestamp and source hash. The analysis map uses coordinates and road geometry without downloading third-party tiles.

## Presentation materials

`docs/final-presentation.pdf` is a PDF export of the final 24-slide team deck. The slide content was not rewritten for this portfolio. `docs/midpoint-report.pdf` is the original early proposal and is included as a historical artifact, not a final methodology specification. The final video is linked using the URL supplied by the owner; no video file is bundled.

## Authorship and reuse

The portfolio narrative describes Namgyu Jeon's design and non-code contribution. Application code remains in the team repository and is linked at the archived revision. This repository does not apply a new permissive software license to the team's code, slides, or other third-party material. Paper texts are linked, not redistributed.

The overall documentation structure follows [Namgyu Jeon's earlier portfolio](https://github.com/Namgyu-Jeon/Latency-Critical-Network-Technologies-for-Autonomous-Driving). No results from that different project are reused as C1 evidence.
