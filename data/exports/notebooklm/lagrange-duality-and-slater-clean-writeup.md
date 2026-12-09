# Why Dual Prices Certify How Close You Are to the True Optimum — Clean Companion Writeup

> **Domain:** `stanford-ee364a-convex-optimization-concepts-research` · **Fundamental Limit:** `information` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** How can a solver prove it is within 0.1% of the best possible answer without knowing the answer in advance?

Every valid plan you build gives a ceiling on the lowest possible cost. Turning hard limits into a non-negative price for breaking them builds a guaranteed floor below the true best cost. The gap between your ceiling and floor bounds your worst possible error, and when the gap hits zero you hold an exact proof. If the problem is not bowl-shaped or has no breathing room inside its limits, a permanent gap can remain between the best floor and the true answer.

## 2. 5-Rung Why-Ladder
1. **What changed:** Lagrange duality relaxes hard constraints into non-negative prices and maximizes the resulting lower bound over all valid prices.
2. **Why it helps:** Any feasible dual price vector produces a guaranteed lower bound on the true minimum cost, and under Slater's interior-point condition the best lower bound equals the exact minimum.
3. **Why that matters:** Without a lower-bound certificate, an iterative solver cannot know whether stopping early leaves 0.01% or 50% cost on the table.
4. **Simple picture:** A buyer and a seller quoting prices until the seller's floor matches the buyer's ceiling—once both numbers meet, neither side needs to search further.
5. **What would disprove it:** On a non-convex problem or a degenerate convex problem lacking a strictly feasible interior point, the dual ceiling can stay strictly below the true primal minimum.

## 3. Analogy & Where It Breaks
- **Familiar example:** Weighing a parcel on two scales—one always reads slightly high and one always reads slightly low—so when both needles read 4.0 kg you know the exact weight.
- **Where it breaks:** Scales measure passively, whereas the dual floor is actively pushed upward by tuning constraint prices to make the lower bound as tight as possible.

## 4. Active-Recall Transfer Check
- **Scenario:** A cloud router solves a bandwidth allocation problem and stops after 50 iterations. How can it report to an operator that its current routing plan is guaranteed within $2 of optimal?
- **Question:** *How can the router prove its cost is within $2 of optimal without knowing the exact optimum?*
- **Strong answer:** Computes both the feasible primal cost and a feasible dual lower bound, showing their difference is at most $2.
- **Common misconception:** Confuses small step sizes with being close to the true optimum.
