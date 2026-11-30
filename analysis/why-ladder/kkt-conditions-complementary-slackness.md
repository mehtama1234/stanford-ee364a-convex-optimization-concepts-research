# KKT Optimality Conditions & Complementary Slackness

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:kkt-conditions-complementary-slackness`
- **Kind:** `course_concept`
- **Source:** `raw-material/duality.txt`
- **SHA-256:** `fd5cf1a524ebc3ceb0a8f4bdd54c13bfa9e2fe4c7f0dfa0221abd009bccdcef4`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Characterize constrained optima through four joint KKT conditions: primal feasibility, dual feasibility, complementary slackness (lambda_i * f_i(x*) = 0), and zero Lagrangian gradient.
2. **Why it helps:** Complementary slackness immediately forces the shadow price of every non-binding constraint to zero, isolating the exact active constraints that govern the optimum and enabling closed-form solutions like water-filling.
3. **Why that matters (`boundary_constraint` limit):** Turns constrained search into an exact algebraic balance of forces across active boundary_constraint walls.
4. **Simple picture:** A marble resting inside a fenced yard feels pushback only from the fence posts it actually touches; distant fences it does not touch exert zero force on it.
5. **Disproof test:** If an optimal solution to a smooth convex problem with strong duality had a strictly positive shadow price on a slack constraint with leftover room, complementary slackness would be violated.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `wall`, `touch`, `price`, `push`, `slack`
- **Question & purpose:** At the best constrained solution, which rules actually carry a price and which rules have zero effect?
- **Plain answer:** At the best solution, the downhill pull of your goal must be balanced exactly by the pushback from the constraint walls you touch. Any rule with leftover slack is not being touched, so its price must be zero. Only tight walls that touch the solution carry a positive price and shape the final answer.
- **Answer-changing condition:** If a problem is non-convex, balancing local push and pull at a wall can still happen at a false local pocket instead of the true global optimum.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** When packing a suitcase under a 50-pound airline weight limit, if your bag weighs 41 pounds, paying to raise the weight limit to 55 pounds buys you zero extra value.
- **What the analogy does NOT preserve:** A suitcase has discrete items you pack one by one, whereas smooth KKT conditions describe continuous marginal sensitivity around tight constraints.
- **Unfamiliar transfer puzzle:** A factory optimizes production subject to machine-hour and warehouse-space limits; at the optimum, warehouse space is only 60% full. What must the shadow price of extra warehouse space be?
- **Same mechanism:** Because warehouse space has positive slack (non-binding constraint), complementary slackness forces its dual shadow price to exactly zero.

### Transfer Rubric

- **Strong:** States the shadow price is exactly zero by complementary slackness because the warehouse constraint is non-binding (has slack).
- **Partial:** Says extra warehouse space is not very useful right now, without citing complementary slackness (lambda * slack = 0).
- **Misconception:** Assumes every constraint in an optimization problem carries a small positive marginal value.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **KKT Conditions** | The four rules balancing goal pull against active wall pushback at a constrained optimum. |
| **Complementary Slackness** | The rule that either a constraint wall is tight or its price is zero. |

### Evidence Boundaries

- **Boundaries:** Boyd EE364A duality slides prove KKT conditions are both necessary and sufficient for smooth convex problems with strong duality; non-convex problems only have KKT as necessary conditions.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/duality.txt (KKT conditions, complementary slackness, water-filling example, perturbation & sensitivity analysis)
