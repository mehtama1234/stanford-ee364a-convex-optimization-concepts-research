# Why Smooth Barrier Walls Let Newton's Method Solve Hard-Constrained Problems

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** wall, cushion, shrink, path, corner

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can a smooth downhill solver respect hard walls without crashing into sharp corners?

Hard walls create sharp corners where smooth downhill steps stall. Instead, line every wall with a gentle push-back cushion that grows infinite right at the edge. Find the smooth center, then shrink the cushion step by step along a smooth path until you settle right into the exact winning corner. If you shrink the cushion all at once in a single jump, the surface becomes too sharp and smooth steps overshoot.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Interior-point methods replace hard inequality walls with a smooth logarithmic barrier penalty weighted by 1/t and follow the central path as t increases.
2. **Why it helps:** Each fixed-t subproblem is smooth and unconstrained inside the feasible interior, allowing fast Newton steps while guaranteeing a duality gap of exactly m/t.
3. **Why that matters:** Hard inequality corners break smooth curvature methods, whereas a shrinking smooth barrier reaches the true boundary optimum in O(sqrt(m)) outer steps.
4. **Simple picture:** Guiding a ship into a narrow dock using soft rubber bumpers that gradually deflate as you pull closer, instead of slamming straight into the concrete pier.
5. **What would disprove it:** If you jump t from 1 to 10^9 in one giant leap instead of stepping smoothly along the central path, Newton's local bowl approximation breaks down and stalls.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Parking a car by centering it in the lane first, then tightening closer to the curb as you slow down.
- **Where the analogy breaks:** Parking uses visual feedback, whereas the logarithmic barrier gives an exact closed-form guarantee that the remaining optimality gap equals the number of walls divided by the sharpness weight.
- **Boundary / counterexample:** Covers barrier interior-point methods for convex problems with strictly feasible interior points from Boyd & Vandenberghe Ch. 11.
- **Transfer puzzle:** A portfolio optimizer must keep 500 asset weights non-negative while minimizing risk. Why does adding a shrinking log push-back term solve it reliably in ~30 Newton steps? *Why does shrinking a log push-back term solve the 500-asset portfolio reliably, and what happens if t jumps too fast?*
  - *Strong answer:* Explains that the shrinking log barrier converts hard corners into smooth interior subproblems with an exact m/t gap guarantee.
  - *Common misconception:* Thinks the barrier permanently biases the final answer away from zero weights.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Logarithmic barrier** (A smooth penalty equal to -sum log(-f_i(x)) that repels iterates from inequality boundaries.), **Central path** (The smooth curve of barrier-optimal interior points converging to the exact constrained optimum as t grows.)
- **Source:** `research/deep-surveys/log-barrier-interior-point.md` (SHA-256: `9535386d82e1b7a6…`)
- **What proof does not establish:** Covers barrier interior-point methods for convex problems with strictly feasible interior points from Boyd & Vandenberghe Ch. 11.
