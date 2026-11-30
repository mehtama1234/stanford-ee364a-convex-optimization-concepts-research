# Lagrange Duality, Weak Bounds & Strong Duality (Slater's Condition)

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:lagrange-duality-slater-bounds`
- **Kind:** `course_concept`
- **Source:** `raw-material/duality.txt`
- **SHA-256:** `fd5cf1a524ebc3ceb0a8f4bdd54c13bfa9e2fe4c7f0dfa0221abd009bccdcef4`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Convert hard constraints into weighted price penalties (the Lagrangian) and maximize the resulting concave dual function g(lambda, nu) to obtain certified lower bounds d* <= p*.
2. **Why it helps:** Even for non-convex problems, the dual problem is always concave and gives a rigorous stopping certificate (duality gap p - d <= epsilon); under convexity and Slater's strict-interior condition, the gap vanishes (d* = p*).
3. **Why that matters (`information` limit):** Removes the information uncertainty of not knowing how close a current feasible solution is to the unknown true optimum.
4. **Simple picture:** Knowing your current route takes 42 minutes while a proven straight-line speed limit proves no route can beat 40 minutes tells you you are within 2 minutes of perfection.
5. **Disproof test:** If a dual feasible price vector produced a dual value strictly greater than a primal feasible objective (d > p), weak duality would be violated.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `price`, `floor`, `gap`, `prove`, `stop`
- **Question & purpose:** How can an optimizer prove it is within 1% of the best possible answer without ever knowing the exact best answer in advance?
- **Plain answer:** Instead of enforcing hard rules strictly, you charge a price for breaking each rule and find the cheapest score under those prices. That priced score always creates a guaranteed floor below the true best answer. As the gap between your real plan and that floor shrinks to nearly zero, you can prove you are close enough to stop.
- **Answer-changing condition:** In non-convex problems, a permanent gap can remain between the best floor and the true answer, so the floor alone cannot close to zero.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A house buyer knows the cheapest listing is $300k and raw land plus lumber costs at least $295k, proving no hidden listing can beat $300k by more than $5k.
- **What the analogy does NOT preserve:** Lumber prices are fixed market numbers, whereas dual multipliers are optimized mathematically to push the lower floor as high as possible.
- **Unfamiliar transfer puzzle:** A cloud scheduler finds a feasible job assignment costing $10,200 and computes a Lagrange dual price vector with dual value $10,150. Why can the engineer stop searching immediately?
- **Same mechanism:** By weak duality, no feasible schedule anywhere can cost less than $10,150; the duality gap proves the $10,200 schedule is within $50 (<0.5%) of global optimality.

### Transfer Rubric

- **Strong:** Invokes weak duality (d* <= p*) and computes the $50 duality gap certifying the current feasible schedule is within 0.5% of global optimum.
- **Partial:** Recognizes $10,150 is close to $10,200, without explaining why the dual value is a mathematical lower bound on all feasible schedules.
- **Misconception:** Assumes $10,150 is just a heuristic estimate that a better feasible schedule might still beat.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Weak & Strong Duality (Slater's Condition)** | The priced floor always sits below the best answer, and meets it exactly for convex problems with a strict interior point. |
| **Duality Gap (p - d)** | The certified maximum distance between your current feasible plan and the unknown global optimum. |

### Evidence Boundaries

- **Boundaries:** Boyd EE364A duality slides prove weak duality for all problems and strong duality for convex problems satisfying Slater's condition; degenerate convex problems without interior points can fail strong duality.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/duality.txt (Lagrangian, dual function concavity, weak duality d*<=p*, strong duality & Slater's condition, sensitivity/shadow prices)
