# Why Dual Prices Certify How Close You Are to the True Optimum

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:ee364a-lagrange-duality-slater`
- **Kind:** `textbook_chapter`
- **Source:** `raw-material/sources/ch05_duality_kkt.txt`
- **SHA-256:** `ef5747c51c117a36f862eb599282729ae3d9aa170c7274f8c39442d0bbae24a8`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Lagrange duality relaxes hard constraints into non-negative prices and maximizes the resulting lower bound over all valid prices.
2. **Why it helps:** Any feasible dual price vector produces a guaranteed lower bound on the true minimum cost, and under Slater's interior-point condition the best lower bound equals the exact minimum.
3. **Why that matters (`information` limit):** Without a lower-bound certificate, an iterative solver cannot know whether stopping early leaves 0.01% or 50% cost on the table.
4. **Simple picture:** A buyer and a seller quoting prices until the seller's floor matches the buyer's ceiling—once both numbers meet, neither side needs to search further.
5. **Disproof test:** On a non-convex problem or a degenerate convex problem lacking a strictly feasible interior point, the dual ceiling can stay strictly below the true primal minimum.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `floor`, `ceiling`, `price`, `gap`, `proof`
- **Question & purpose:** How can a solver prove it is within 0.1% of the best possible answer without knowing the answer in advance?
- **Plain answer:** Every valid plan you build gives a ceiling on the lowest possible cost. Turning hard limits into a non-negative price for breaking them builds a guaranteed floor below the true best cost. The gap between your ceiling and floor bounds your worst possible error, and when the gap hits zero you hold an exact proof.
- **Answer-changing condition:** If the problem is not bowl-shaped or has no breathing room inside its limits, a permanent gap can remain between the best floor and the true answer.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Weighing a parcel on two scales—one always reads slightly high and one always reads slightly low—so when both needles read 4.0 kg you know the exact weight.
- **What the analogy does NOT preserve:** Scales measure passively, whereas the dual floor is actively pushed upward by tuning constraint prices to make the lower bound as tight as possible.
- **Unfamiliar transfer puzzle:** A cloud router solves a bandwidth allocation problem and stops after 50 iterations. How can it report to an operator that its current routing plan is guaranteed within $2 of optimal?
- **Same mechanism:** Evaluating both the feasible routing cost and a valid dual price lower bound produces an exact optimality gap certificate.

### Transfer Rubric

- **Strong:** Computes both the feasible primal cost and a feasible dual lower bound, showing their difference is at most $2.
- **Partial:** Checks that the last iteration changed cost by less than $2, which does not guarantee closeness to the global optimum.
- **Misconception:** Confuses small step sizes with being close to the true optimum.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Duality gap** | The difference between a feasible primal solution's cost and a feasible dual lower bound. |
| **Slater's condition** | Existence of a strictly interior feasible point, which guarantees zero duality gap for convex problems. |

### Evidence Boundaries

- **Boundaries:** Covers weak and strong duality from Boyd & Vandenberghe Ch. 5; non-convex problems generally exhibit a non-zero duality gap.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/ch05_duality_kkt.txt: Section 5.1–5.3 Lagrange dual function and Slater's condition
