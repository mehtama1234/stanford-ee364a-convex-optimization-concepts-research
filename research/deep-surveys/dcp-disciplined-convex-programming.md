# Syntax-Tree Composition Rules Certify Convexity in Linear Time by Trading Completeness for Speed

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch03_convex_functions.txt` (SHA-256: `9fcdc43f4f659f877bc61a1b2adc58e4b19f0293cf02ad688ae4219ac4eb860e`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/dcp-disciplined-convex-programming.json`
- **Fundamental Limit:** `information`
- **Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why does a disciplined convex parser reject `sqrt(x^2 + y^2)` even though it equals the convex Euclidean norm `norm2(x, y)`?**

## 1. Core Mechanism & First-Principles Structure
In Chapter 3 (*Convex functions*, Section 3.2 *Operations that preserve convexity*, Slides 44–86) of Boyd & Vandenberghe's *Convex Optimization*, convexity survives only specific algebraic combinations: nonnegative weighted sums, composition with affine functions, pointwise maximum or supremum, and signed composition rules ($h(g(x))$ is convex when $h$ is convex and nondecreasing and $g$ is convex, or $h$ is convex and nonincreasing and $g$ is concave).

Deciding whether an arbitrary symbolic formula is convex across its whole domain is intractable in general. Disciplined Convex Programming (DCP), referenced via CVXPY and `dcp.stanford.edu` in `raw-material/sources/lectures.html`, resolves this by building formulas from a fixed library of certified convex, concave, and affine building blocks and propagating curvature and monotonicity upward through the syntax tree in linear time.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** DCP rules are **sufficient but not necessary**. Written as `sqrt(x^2 + y^2)`, the parser sees `sqrt` (concave, nondecreasing) wrapped around `x^2 + y^2` (convex), which yields `unknown` curvature under the composition table; rewriting it as the certified `norm2([x, y])` building block restores a valid certificate.
- **Disproof / Collapse Condition:** If an algorithm could decide convexity of arbitrary composed formulas in polynomial time without compositional rules, or if any DCP-certified formula ever produced a non-convex function, the DCP ruleset would be unnecessary or unsound.

## 3. Verification (`labs/lab05_dcp_disciplined_convex_programming.py`)
A deterministic syntax-tree verifier rejects `sqrt(square(x) + square(y))` as `unknown` while certifying `norm2(x, y)` as `convex`. Sweeping `c` in `square(x) + c * sqrt(x)` pinpoints `c > 0` as the exact crossover threshold (`crossover_c_threshold = 0.0`): at `c = 0.5` and `c = 2.0`, DCP returns `unknown` even though the function remains truly convex on `x >= 1` (`false_negative_at_c_0_5 = True`), before true convexity finally breaks by `c = 10.0`.
