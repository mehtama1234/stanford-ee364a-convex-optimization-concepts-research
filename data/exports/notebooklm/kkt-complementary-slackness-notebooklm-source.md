# stanford-ee364a-convex-optimization-concepts-research — Why Active Constraints Carry Price While Slack Constraints Cost Zero

# Deep Survey: KKT & Complementary Slackness (`kkt-complementary-slackness`)

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch05_duality_kkt.txt` (SHA-256: `ef5747c51c117a36f862eb599282729ae3d9aa170c7274f8c39442d0bbae24a8`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/kkt-complementary-slackness.json`
- **Fundamental Limit:** `boundary_constraint`

## 1. Core Mechanism & First-Principles Structure
In Chapter 5 (Section 5.5, *Optimality conditions* and KKT), when strong duality holds for differentiable functions, any primal-dual optimal pair $(x^\star, \lambda^\star, \nu^\star)$ satisfies the four Karush-Kuhn-Tucker (KKT) conditions: primal feasibility, dual feasibility ($\lambda^\star \succeq 0$), stationarity ($\nabla_x L(x^\star, \lambda^\star, \nu^\star) = 0$), and complementary slackness:
$$\lambda_i^\star f_i(x^\star) = 0, \quad i = 1, \dots, m.$$

Complementary slackness means that if an inequality constraint has unused slack ($f_i(x^\star) < 0$), its dual price $\lambda_i^\star$ must be $0$. Conversely, only active constraints ($f_i(x^\star) = 0$) can carry a positive shadow price $\lambda_i^\star > 0$ indicating how much relaxing that wall lowers the optimal cost.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Necessary and sufficient for differentiable convex problems with strong duality; only necessary (not sufficient) for non-convex smooth problems.
- **Disproof / Collapse Condition:** If a candidate point claims $\lambda_i > 0$ while $f_i(x) < 0$, it violates complementary slackness and cannot be optimal.

## 3. Verification Plan (Zero-GPU Lab)
In `labs/lab03_kkt_complementary_slackness.py`, we solve a two-constraint resource allocation problem where one constraint is active and one has slack, verifying $\lambda_{\text{slack}} = 0$ (zero marginal value for relaxing the slack constraint) and $\lambda_{\text{active}} > 0$ matching sensitivity $\partial p^\star / \partial u$.

---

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
