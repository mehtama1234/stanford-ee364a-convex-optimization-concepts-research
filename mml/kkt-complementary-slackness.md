# Why Active Constraints Carry Price While Slack Constraints Cost Zero

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** wall, room, push, price, zero

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** When a project has ten limits, how do you know which limits are actually holding you back?

At the best feasible point, any limit with extra room left over does not hold you back, so its shadow price is zero. Only a wall you are pressed tightly against can exert a push to balance your downhill pull. Paying to move a wall you are not touching cannot improve the answer. If you move a tight wall far enough that you hit a different limit first, the old wall gains room and a new bottleneck takes over.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** The KKT optimality conditions pair stationarity of the penalized objective with complementary slackness: either a constraint is tight at the boundary or its multiplier is zero.
2. **Why it helps:** Complementary slackness immediately identifies which limits actually bind the solution and quantifies the exact marginal cost savings from relaxing each tight limit.
3. **Why that matters:** Resources with unused slack have zero marginal value at the optimum, preventing wasted spending on expanding non-bottleneck limits.
4. **Simple picture:** A marble resting against the left wall of a tilted box feels a push only from the left wall; the far right wall it never touches exerts zero force.
5. **What would disprove it:** If a solver claims a constraint has a positive shadow price while the solution still has unused headroom away from that wall, the candidate violates optimality.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Expanding a highway lane before a narrow bridge does not speed up traffic because only the bridge bottleneck is tight.
- **Where the analogy breaks:** Traffic has nonlinear congestion waves, whereas in convex optimization the exact rate of improvement per unit of wall movement equals the dual multiplier.
- **Boundary / counterexample:** Necessary and sufficient for differentiable convex problems with strong duality; only necessary for non-convex smooth problems.
- **Transfer puzzle:** A factory optimization shows 80% warehouse use (slack) and 100% oven use (tight). Management is offered a cheap warehouse expansion. Should they buy it? *Should management buy the cheap warehouse expansion, and which constraint actually governs marginal profit?*
  - *Strong answer:* Declines the warehouse expansion because slack constraints have zero shadow price, and directs budget to expanding oven capacity.
  - *Common misconception:* Assumes expanding any cheap resource always improves the optimal objective.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Complementary slackness** (The rule that for every inequality limit, either unused slack is zero or its shadow price is zero.), **KKT conditions** (The four algebraic checks (primal/dual feasibility, complementary slackness, zero combined slope) that certify optimality for convex problems.)
- **Source:** `research/deep-surveys/kkt-complementary-slackness.md` (SHA-256: `c130821de8757fa0…`)
- **What proof does not establish:** Necessary and sufficient for differentiable convex problems with strong duality; only necessary for non-convex smooth problems.
