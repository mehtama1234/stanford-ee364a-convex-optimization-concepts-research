# Why Active Constraints Carry Price While Slack Constraints Cost Zero

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:ee364a-kkt-complementary-slackness`
- **Kind:** `textbook_chapter`
- **Source:** `raw-material/sources/ch05_duality_kkt.txt`
- **SHA-256:** `ef5747c51c117a36f862eb599282729ae3d9aa170c7274f8c39442d0bbae24a8`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** The KKT optimality conditions pair stationarity of the penalized objective with complementary slackness: either a constraint is tight at the boundary or its multiplier is zero.
2. **Why it helps:** Complementary slackness immediately identifies which limits actually bind the solution and quantifies the exact marginal cost savings from relaxing each tight limit.
3. **Why that matters (`boundary_constraint` limit):** Resources with unused slack have zero marginal value at the optimum, preventing wasted spending on expanding non-bottleneck limits.
4. **Simple picture:** A marble resting against the left wall of a tilted box feels a push only from the left wall; the far right wall it never touches exerts zero force.
5. **Disproof test:** If a solver claims a constraint has a positive shadow price while the solution still has unused headroom away from that wall, the candidate violates optimality.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `wall`, `room`, `push`, `price`, `zero`
- **Question & purpose:** When a project has ten limits, how do you know which limits are actually holding you back?
- **Plain answer:** At the best feasible point, any limit with extra room left over does not hold you back, so its shadow price is zero. Only a wall you are pressed tightly against can exert a push to balance your downhill pull. Paying to move a wall you are not touching cannot improve the answer.
- **Answer-changing condition:** If you move a tight wall far enough that you hit a different limit first, the old wall gains room and a new bottleneck takes over.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Expanding a highway lane before a narrow bridge does not speed up traffic because only the bridge bottleneck is tight.
- **What the analogy does NOT preserve:** Traffic has nonlinear congestion waves, whereas in convex optimization the exact rate of improvement per unit of wall movement equals the dual multiplier.
- **Unfamiliar transfer puzzle:** A factory optimization shows 80% warehouse use (slack) and 100% oven use (tight). Management is offered a cheap warehouse expansion. Should they buy it?
- **Same mechanism:** A slack constraint has zero marginal value at the optimum; only tightening or relaxing active constraints changes optimal profit.

### Transfer Rubric

- **Strong:** Declines the warehouse expansion because slack constraints have zero shadow price, and directs budget to expanding oven capacity.
- **Partial:** Notes the oven is full without linking slackness to zero marginal value.
- **Misconception:** Assumes expanding any cheap resource always improves the optimal objective.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Complementary slackness** | The rule that for every inequality limit, either unused slack is zero or its shadow price is zero. |
| **KKT conditions** | The four algebraic checks (primal/dual feasibility, complementary slackness, zero combined slope) that certify optimality for convex problems. |

### Evidence Boundaries

- **Boundaries:** Necessary and sufficient for differentiable convex problems with strong duality; only necessary for non-convex smooth problems.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/ch05_duality_kkt.txt: Section 5.5 Optimality conditions and KKT
