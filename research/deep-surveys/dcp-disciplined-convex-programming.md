# Deep Survey: Disciplined Convex Programming (`dcp-disciplined-convex-programming`)

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch03_convex_functions.txt` (SHA-256: `9fcdc43f4f659f877bc61a1b2adc58e4b19f0293cf02ad688ae4219ac4eb860e`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/dcp-disciplined-convex-programming.json`
- **Fundamental Limit:** `information`

## 1. Core Mechanism & First-Principles Structure
In Chapter 3 (*Convex functions*, Section 3.2 *Operations that preserve convexity*, Slides 44–86) of Boyd & Vandenberghe's *Convex Optimization*, convexity is preserved under specific algebraic rules: nonnegative weighted sums, composition with affine functions, pointwise maximum/supremum, and scalar/vector composition rules ($h(g(x))$ is convex when $h$ is convex and nondecreasing and $g$ is convex, or $h$ is convex and nonincreasing and $g$ is concave).

Deciding whether an arbitrary symbolic expression is convex is intractable in general. Disciplined Convex Programming (DCP), referenced via CVXPY and `dcp.stanford.edu` in `raw-material/sources/lectures.html`, resolves this by building expressions from a library of certified convex/concave/affine atoms and propagating curvature and monotonicity through the syntax tree in linear time.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** DCP rules are **sufficient but not necessary**. A genuinely convex function written as `sqrt(x^2 + y^2)` is rejected because `sqrt` (concave, nondecreasing) composed with `x^2 + y^2` (convex) yields `unknown` curvature under the composition table; rewriting it as the certified `norm2([x, y])` atom restores a valid certificate.
- **Disproof / Collapse Condition:** If an algorithm could decide convexity of arbitrary composed formulas in polynomial time without compositional rules, or if a valid DCP expression ever produced a non-convex function, the DCP ruleset would be unnecessary or unsound.

## 3. Verification Plan (Zero-GPU Lab)
In `labs/lab05_dcp_disciplined_convex_programming.py`, we implement a deterministic syntax-tree curvature/monotonicity verifier showing `sqrt(square(x) + square(y))` is rejected (`unknown`) while `norm2(x, y)` is certified (`convex`), and sweep `c` in `square(x) + c * sqrt(x)` to map the exact crossover boundary where `c > 0` triggers DCP rejection even when the function remains convex on `x >= 1`.
