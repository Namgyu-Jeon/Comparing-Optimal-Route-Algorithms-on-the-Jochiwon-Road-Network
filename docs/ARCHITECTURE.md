# Portfolio architecture

Public team evidence at a pinned revision feeds the local archive in `results/raw/`. The analysis script reads that archive and generates seven figures, a result summary, and a hash manifest. The README links those outputs, team materials, primary references, and the live simulator.

The simulator is external to this repository. No web service, database, API key, or deployment is introduced. [Source provenance](source-provenance.md) is the mapping between local evidence and the team source. [Measurement methodology](methodology.md) defines which result sets may be compared.
