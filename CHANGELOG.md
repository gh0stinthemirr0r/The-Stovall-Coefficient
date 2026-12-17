# Changelog

## 3.1 — 2026-12-17

- Added the origin story, a 12-month worked example, and a reproducible Thursday game night scenario.
- Added instructions for using the Python calculator with custom aggregate inputs and linked the research notes and citation metadata.
- Clarified that SC counts distinct adults other than the reference person, with at least one feasible opportunity to meet.
- The calculator rejects invalid age bounds, blank cell IDs, and nonfinite population totals. It now divides before scaling the rate to avoid overflow.
- `Result.per_10000_eligible` now returns `None` for an empty eligible pool. A nonempty pool with no opportunities still has a rate of zero.

## 3.0 — 2026-10-12

Split original manuscript into a research repository with separate methodology, measurement, data provenance, estimation, validation, inclusion, ethics, reproducibility, hypotheses, roadmap, glossary, FAQ and synthetic demonstration. Added dependency-free Python calculation engine and tests. No empirical San Diego dating-pool estimate is claimed.

## 2.0 — 2026-10-12

Expanded the original framework to include all adult gender identities and orientations, bilateral age preferences, disjoint population counting and uncertainty disclosures.
