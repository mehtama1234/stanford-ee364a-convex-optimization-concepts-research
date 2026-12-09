# stanford-ee364a-convex-optimization-concepts-research — Why Dual Prices Certify How Close You Are to the True Optimum

# Deep Survey: Lagrange Duality & Slater's Condition (`lagrange-duality-and-slater`)

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch05_duality_kkt.txt` (SHA-256: `ef5747c51c117a36f862eb599282729ae3d9aa170c7274f8c39442d0bbae24a8`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/lagrange-duality-and-slater.json`
- **Fundamental Limit:** `information`

## 1. Core Mechanism & First-Principles Structure
In Chapter 5 (*Duality*, Sections 5.1–5.3), Boyd & Vandenberghe form the Lagrangian $L(x, \lambda, \nu) = f_0(x) + \sum_{i=1}^m \lambda_i f_i(x) + \sum_{i=1}^p \nu_i h_i(x)$ and the Lagrange dual function $g(\lambda, \nu) = \inf_{x \in \mathcal{D}} L(x, \lambda, \nu)$.

For any $\lambda \succeq 0$ and any $\nu$, weak duality guarantees $g(\lambda, \nu) \le p^\star$. Thus any feasible primal point $x$ gives an upper bound $f_0(x) \ge p^\star$, and any dual feasible $(\lambda, \nu)$ gives a lower bound $g(\lambda, \nu) \le p^\star$. Their difference $f_0(x) - g(\lambda, \nu)$ is an exact optimality-gap certificate. Under convexity and Slater's condition (existence of a strictly interior feasible point), strong duality $d^\star = p^\star$ holds.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Strong duality can fail on non-convex problems or degenerate convex problems lacking a strictly feasible interior point.
- **Disproof / Collapse Condition:** Without Slater's condition or convexity, a strictly positive duality gap $p^\star - d^\star > 0$ can persist even at exact primal and dual optima.

## 3. Verification Plan (Zero-GPU Lab)
In `labs/lab02_lagrange_duality_and_slater.py`, we solve a constrained quadratic program with closed-form dual evaluation, tracking the primal upper bound, dual lower bound, and certified duality gap $f_0(x) - g(\lambda)$ down to machine precision.

---

# Why Dual Prices Certify How Close You Are to the True Optimum

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** floor, ceiling, price, gap, proof

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can a solver prove it is within 0.1% of the best possible answer without knowing the answer in advance?

Every valid plan you build gives a ceiling on the lowest possible cost. Turning hard limits into a non-negative price for breaking them builds a guaranteed floor below the true best cost. The gap between your ceiling and floor bounds your worst possible error, and when the gap hits zero you hold an exact proof. If the problem is not bowl-shaped or has no breathing room inside its limits, a permanent gap can remain between the best floor and the true answer.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Lagrange duality relaxes hard constraints into non-negative prices and maximizes the resulting lower bound over all valid prices.
2. **Why it helps:** Any feasible dual price vector produces a guaranteed lower bound on the true minimum cost, and under Slater's interior-point condition the best lower bound equals the exact minimum.
3. **Why that matters:** Without a lower-bound certificate, an iterative solver cannot know whether stopping early leaves 0.01% or 50% cost on the table.
4. **Simple picture:** A buyer and a seller quoting prices until the seller's floor matches the buyer's ceiling—once both numbers meet, neither side needs to search further.
5. **What would disprove it:** On a non-convex problem or a degenerate convex problem lacking a strictly feasible interior point, the dual ceiling can stay strictly below the true primal minimum.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Weighing a parcel on two scales—one always reads slightly high and one always reads slightly low—so when both needles read 4.0 kg you know the exact weight.
- **Where the analogy breaks:** Scales measure passively, whereas the dual floor is actively pushed upward by tuning constraint prices to make the lower bound as tight as possible.
- **Boundary / counterexample:** Covers weak and strong duality from Boyd & Vandenberghe Ch. 5; non-convex problems generally exhibit a non-zero duality gap.
- **Transfer puzzle:** A cloud router solves a bandwidth allocation problem and stops after 50 iterations. How can it report to an operator that its current routing plan is guaranteed within $2 of optimal? *How can the router prove its cost is within $2 of optimal without knowing the exact optimum?*
  - *Strong answer:* Computes both the feasible primal cost and a feasible dual lower bound, showing their difference is at most $2.
  - *Common misconception:* Confuses small step sizes with being close to the true optimum.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Duality gap** (The difference between a feasible primal solution's cost and a feasible dual lower bound.), **Slater's condition** (Existence of a strictly interior feasible point, which guarantees zero duality gap for convex problems.)
- **Source:** `research/deep-surveys/lagrange-duality-and-slater.md` (SHA-256: `0fe470caf1a79835…`)
- **What proof does not establish:** Covers weak and strong duality from Boyd & Vandenberghe Ch. 5; non-convex problems generally exhibit a non-zero duality gap.
