# References

## Project evidence

1. Group C1, DCCS309 team repository, archived revision 8af1da9. Source for implementation behavior, configurations, and archived measurements.
2. Group C1, [Final presentation slides](../docs/final-presentation.pdf) and [video](https://drive.google.com/file/d/1xjkjP-UkecN_3OVRdx2L8jkakYuLYRuF/view?usp=sharing). Presentation context; timing examples must be read with the portfolio's measurement boundaries.
3. Group C1, [Midpoint proposal](../docs/midpoint-report.pdf). Historical project plan; final scope changed afterward.
4. OpenStreetMap contributors, [Copyright and license](https://www.openstreetmap.org/copyright). Road data and ODbL attribution.

## Algorithm research

5. E. W. Dijkstra, [A Note on Two Problems in Connexion with Graphs](https://ir.cwi.nl/pub/9256/9256D.pdf), Numerische Mathematik, 1959. Source for the shortest-path method.
6. Peter E. Hart, Nils J. Nilsson, and Bertram Raphael, [A Formal Basis for the Heuristic Determination of Minimum Cost Paths](https://ai.stanford.edu/~nilsson/OnlinePubs-Nils/PublishedPapers/astar.pdf), 1968. Source for A* and heuristic minimum-cost search.
7. Julian Dibbelt, Ben Strasser, and Dorothea Wagner, [Customizable Contraction Hierarchies](https://arxiv.org/abs/1402.0402), 2014, revised 2015. Preparation, weight customization, and prepared shortest-path search.
8. Sven Koenig, Maxim Likhachev, and David Furcy, [Lifelong Planning A*](https://idm-lab.org/bib/abstracts/papers/aij04.pdf), Artificial Intelligence, 2004. Incremental search and reuse of a previous search state for related planning problems.

## Engineering context

9. Project OSRM, [Running OSRM](https://github.com/Project-OSRM/osrm-backend/wiki/Running-OSRM). Official documentation of CH and MLD workflows. Used as an example of public routing-engine design, not as proof that a particular commercial navigation provider uses CCH.
10. Group C1 project archive, [5–30 km extension summary](../results/raw/scaling-5-to-30km.csv). Separate summary-only archive; provenance and reproducibility limits are described in [source provenance](../docs/source-provenance.md).

## Supporting concepts

11. UC Berkeley CS188, [Informed Search, Note 3](https://inst.eecs.berkeley.edu/~cs188/archive/fa23/assets/notes/cs188-fa23-note03.pdf), Fall 2023. Admissibility, consistency, and the conditions for A* graph-search optimality.
12. Cornell CS2110, [Shortest Paths](https://www.cs.cornell.edu/courses/cs2110/2026sp/lectures/lec23/), Spring 2026. Priority-queue costs and the distinction between shortest-path correctness and runtime analysis.
