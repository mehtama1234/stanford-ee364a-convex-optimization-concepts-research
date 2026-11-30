# Why-Ladder & MML First-Principles Briefs

- **Total briefs:** 8
- **Review status:** `draft_awaiting_meaning_review` (8)
- **Fundamental limits:** `boundary_constraint` (4), `information` (2), `sample_support` (1), `waiting_or_movement` (1)

> Draft briefs remain `draft_awaiting_meaning_review` (`claims_allowed: false`) until a human runs `python3 scripts/why_ladder.py review <packet.json> --decision accept`.

## Flagship (8)

| Topic | Brief | Fundamental Limit | Source | Status |
|---|---|---|---|---|
| Why Every Local Minimum in a Convex Problem Is Guaranteed to Be Global | [convex-local-implies-global.md](convex-local-implies-global.md) | `boundary_constraint` | `raw-material/sources/ch04_convex_problems.txt` | `draft_awaiting_meaning_review` |
| Disciplined Convex Programming (DCP): Verifying Curvature by Rules | [dcp-disciplined-convex-programming.md](dcp-disciplined-convex-programming.md) | `information` | `raw-material/sources/ch03_convex_functions.txt` | `draft_awaiting_meaning_review` |
| Why Active Constraints Carry Price While Slack Constraints Cost Zero | [kkt-complementary-slackness.md](kkt-complementary-slackness.md) | `boundary_constraint` | `raw-material/sources/ch05_duality_kkt.txt` | `draft_awaiting_meaning_review` |
| L1 Regularization: Why Sharp Corners Find Sparse Models | [l1-regularization-and-sparse-recovery.md](l1-regularization-and-sparse-recovery.md) | `sample_support` | `raw-material/sources/ch06_approximation_and_fitting.txt` | `draft_awaiting_meaning_review` |
| Why Dual Prices Certify How Close You Are to the True Optimum | [lagrange-duality-and-slater.md](lagrange-duality-and-slater.md) | `information` | `raw-material/sources/ch05_duality_kkt.txt` | `draft_awaiting_meaning_review` |
| Why Smooth Barrier Walls Let Newton's Method Solve Hard-Constrained Problems | [log-barrier-interior-point.md](log-barrier-interior-point.md) | `boundary_constraint` | `raw-material/sources/ch11_interior_point.txt` | `draft_awaiting_meaning_review` |
| Why Curvature-Aware Newton Steps Stop Zig-Zagging in Narrow Valleys | [newton-curvature-vs-steepest-descent.md](newton-curvature-vs-steepest-descent.md) | `waiting_or_movement` | `raw-material/sources/ch09_unconstrained_newton.txt` | `draft_awaiting_meaning_review` |
| Why Disjoint Convex Shapes Can Always Be Split by a Flat Wall | [separating-hyperplane-geometry.md](separating-hyperplane-geometry.md) | `boundary_constraint` | `raw-material/sources/ch01_02_convex_sets.txt` | `draft_awaiting_meaning_review` |
