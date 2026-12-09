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
