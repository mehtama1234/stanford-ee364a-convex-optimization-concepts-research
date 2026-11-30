# Disciplined Convex Programming (DCP): Verifying Curvature by Rules

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:dcp-disciplined-convex-programming`
- **Kind:** `course_concept`
- **Source:** `raw-material/sources/ch03_convex_functions.txt`
- **SHA-256:** `9fcdc43f4f659f877bc61a1b2adc58e4b19f0293cf02ad688ae4219ac4eb860e`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of trying to decide automatically whether an arbitrary symbolic formula is convex (which is undecidable in general), Disciplined Convex Programming builds expressions from a library of known convex/concave atoms combined only by curvature-preserving composition rules.
2. **Why it helps:** Tracking curvature and monotonicity at every syntax-tree node lets a compiler verify convexity in linear time and automatically rewrite the problem into standard conic solver form without hand-derived algebra.
3. **Why that matters (`information` limit):** It resolves the information limit of recognizing hidden convexity: general black-box expressions hide whether a formula is secretly convex, whereas compositional rules carry a local certificate at every step.
4. **Simple picture:** Building a bridge only out of pre-certified steel beams joined with approved bolts so an inspector can sign off by checking each joint, instead of stress-testing a mystery sculpture.
5. **Disproof test:** If an algorithm could decide convexity of arbitrary composed formulas in polynomial time without composition rules, or if a valid DCP expression ever produced a non-convex function, the DCP ruleset would be unnecessary or unsound.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `rules`, `pieces`, `check`, `sign`, `rewrite`
- **Question & purpose:** Why does a modeling tool reject a formula that is mathematically a bowl, yet accept the same bowl rewritten in approved pieces?
- **Plain answer:** Checking whether a giant tangled formula is always a bowl is impossible in general. Instead, the tool checks small known pieces and tracks how their bend and sign combine under strict rules. Rewriting the formula out of approved pieces gives the tool the proof it needs to pass the check.
- **Answer-changing condition:** DCP rules are sufficient but not necessary: a genuinely convex formula can fail the check until you rewrite it using convex-preserving building blocks.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A strict type-checker rejecting clever untyped code that happens to work at runtime until you write explicit types the compiler can prove safe.
- **What the analogy does NOT preserve:** A software type-checker only checks data shapes, whereas DCP tracks both curvature (convex, concave, affine) and monotonicity (increasing, decreasing) to preserve bowl shape across nested functions.
- **Unfamiliar transfer puzzle:** A student writes `sqrt(x^2 + y^2)` in CVXPY and gets a DCP error because `sqrt` is concave applied to a convex sum of squares, even though Euclidean norm is convex. How do they fix it?
- **Same mechanism:** Both hit the information limit of compositional verification: `concave(convex)` has unknown curvature under DCP rules, so the user replaces it with the certified `norm2([x, y])` atom.

### Transfer Rubric

- **Strong:** Explains why `sqrt(x^2 + y^2)` violates DCP (`concave(convex)` is unknown curvature) even though it is convex, and rewrites it using the certified `norm2` atom.
- **Partial:** Says to use `norm2` instead of `sqrt(x^2 + y^2)` without explaining the curvature-composition rule.
- **Misconception:** Assumes a DCP rejection proves the mathematical problem is non-convex.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Disciplined Convex Programming (DCP)** | A compositional ruleset combining known convex/concave atoms and monotonicity rules to certify convexity automatically. |
| **Curvature-Preserving Composition** | Rules such as convex + nondecreasing applied to convex remains convex, while concave applied to convex has unknown curvature. |

### Evidence Boundaries

- **Boundaries:** DCP guarantees convexity when accepted, but rejecting an expression only means the rules could not prove convexity—not that the function is non-convex.
- **Verification script:** `none`
- **Source spans:**
  - ch03_convex_functions.txt (Slides 44-86): Operations that preserve convexity (nonnegative weighted sums, affine composition, pointwise max, scalar/vector composition rules).
  - raw-material/sources/lectures.html: Links directly to CVXPY and the Stanford DCP tool (dcp.stanford.edu).
