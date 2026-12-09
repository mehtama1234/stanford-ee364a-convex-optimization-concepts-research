# stanford-ee364a-convex-optimization-concepts-research — Why a Modeling Tool Rejects a Convex Formula Until You Rewrite It in Approved Pieces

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

---

# Why a Modeling Tool Rejects a Convex Formula Until You Rewrite It in Approved Pieces

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** rules, pieces, check, sign, rewrite

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does a modeling tool reject a formula that is mathematically a bowl, yet accept the same bowl rewritten in approved pieces?

Checking whether a giant tangled formula is always a smooth bowl is impossible in general. Instead, the tool applies strict rules to small known pieces and tracks how their bend and sign combine at each step. If you rewrite the formula using approved pieces, the check succeeds. However, a genuine bowl written in an unapproved way still fails the check until rewritten.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Instead of trying to decide automatically whether an arbitrary symbolic formula is convex, Disciplined Convex Programming builds expressions from a library of known convex and concave atoms combined only by curvature-preserving composition rules.
2. **Why it helps:** Tracking curvature and monotonicity at every syntax-tree node lets a compiler verify convexity in linear time and automatically rewrite the problem into standard conic solver form without hand-derived algebra.
3. **Why that matters:** General black-box formulas hide whether a nested expression is secretly convex, whereas compositional rules carry a local certificate at every node.
4. **Simple picture:** Building a bridge only out of pre-certified steel beams joined with approved bolts so an inspector can sign off by checking each joint, instead of stress-testing a mystery sculpture.
5. **What would disprove it:** If an algorithm could decide convexity of arbitrary composed formulas in polynomial time without composition rules, or if a valid DCP expression ever produced a non-convex function, the ruleset would be unnecessary or unsound.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A strict type-checker rejecting clever untyped code that happens to work at runtime until you write explicit types the compiler can prove safe.
- **Where the analogy breaks:** A software type-checker only tracks data shapes, whereas DCP tracks both curvature (convex, concave, affine) and monotonicity (increasing, decreasing) to preserve bowl shape across nested functions.
- **Boundary / counterexample:** Covers convex composition rules from Boyd & Vandenberghe Ch. 3; DCP acceptance guarantees convexity, but DCP rejection does not prove non-convexity.
- **Transfer puzzle:** A student writes `sqrt(x^2 + y^2)` in an optimization tool and gets a curvature error because `sqrt` is concave while `x^2 + y^2` is convex, even though Euclidean length is convex. How do they fix it? *Why does the tool reject `sqrt(x^2 + y^2)` and what approved rewrite restores a valid certificate?*
  - *Strong answer:* Explains that `concave(convex)` yields unknown curvature under compositional rules and rewrites the expression using the certified `norm2` atom.
  - *Common misconception:* Assumes a DCP rejection proves the mathematical problem is non-convex.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Disciplined Convex Programming (DCP)** (A compositional ruleset combining known convex/concave atoms and monotonicity rules to certify convexity automatically.), **Curvature-preserving composition** (Rules such as convex nondecreasing applied to convex remains convex, while concave applied to convex has unknown curvature.)
- **Source:** `research/deep-surveys/dcp-disciplined-convex-programming.md` (SHA-256: `1773433464bc4b23…`)
- **What proof does not establish:** Covers convex composition rules from Boyd & Vandenberghe Ch. 3; DCP rejection only means the ruleset could not verify convexity.
