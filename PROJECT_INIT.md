# Portfolio project definition

Initialized: 2026-12-02. The owner approved the portfolio brief and, separately, public repository creation, a feature-branch commit, push, and Draft PR. The initial content was merged through PR #1. The owner subsequently approved final revisions, shortening the repository name, a second main-branch merge, and a private Korean translation repository. Human manual acceptance is not asserted.

## Approved brief

Create an English-only personal technical-blog portfolio for Group C1's Jochiwon route-search project. Follow the structure and explanatory tone of the owner's earlier autonomous-driving network portfolio. Use the final presentation, linked video, live simulator, and team results. Attribute Namgyu Jeon's contribution to overall design and non-code work; do not claim individual application-code authorship.

The audience is a reader who wants to understand the problem, experimental choices, results, trade-offs, and the author's role. Success means that reader can follow the narrative and reach the relevant slides, video, simulator, source revision, and archived evidence.

## Architecture and source of truth

The root README is the narrative. `docs/methodology.md` defines the measurements; `docs/source-provenance.md` maps evidence; `results/raw/` preserves public upstream data; `scripts/build_results.py` rebuilds figures and tables. These documents are the project specification. Avoid creating another product specification with conflicting copies of the same decisions.

The repository is documentation and analysis, not a deployed application. It has no runtime service, database, credentials, or production dependency changes. The analysis script uses Python and an already available matplotlib installation. The validator uses only the Python standard library.

## Verification and boundaries

- Rebuild figures and tables from the archived results.
- Verify local links, source hashes, and published medians against raw measurements.
- Inspect figure output and all exported slide pages.
- Scan public files for private paths, credentials, unexpected media, and unrelated material.
- Owner review remains a human step; automated checks do not complete it.

No original team checkout, team branch, team main, existing source artifact, or video is changed. The rollback baseline is the untouched source material; the portfolio lives in its own destination.

## Git publication

Use the owner's `Namgyu-Jeon/ai-assisted-project-workflow-template` when creating the new repository. Map its project documents to the evidence and specification above rather than repeating the requirements interview. A feature branch holds portfolio changes. New repository creation, commit, push, Draft PR, and merge require their respective explicit owner approvals. The requested final visibility is public; existing repository visibility is not changed.

Do not apply the workflow template's software license to the team's slides, data, or application. Preserve the source and data attribution in `docs/source-provenance.md`.
