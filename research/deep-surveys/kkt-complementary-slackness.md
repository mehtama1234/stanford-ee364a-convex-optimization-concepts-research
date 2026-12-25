# Unused Constraint Slack Forces Its Shadow Price to Zero at Any Optimal Point

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch05_duality_kkt.txt` (SHA-256: `ef5747c51c117a36f862eb599282729ae3d9aa170c7274f8c39442d0bbae24a8`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/kkt-complementary-slackness.json`
- **Fundamental Limit:** `boundary_constraint`
- **Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why does expanding a resource limit with unused room leave the minimum cost completely unchanged, while expanding a tight limit immediately lowers cost?**

## 1. Core Mechanism & First-Principles Structure
In Chapter 5 (Section 5.5, *Optimality conditions* and KKT) of Boyd & Vandenberghe's *Convex Optimization*, when strong duality holds for smooth functions, any optimal primal-dual pair $(x^\star, \lambda^\star, \nu^\star)$ must satisfy four Karush-Kuhn-Tucker (KKT) rules: primal validity, dual nonnegativity ($\lambda^\star \succeq 0$), zero gradient of the Lagrangian ($\nabla_x L(x^\star, \lambda^\star, \nu^\star) = 0$), and complementary slackness:
$$\lambda_i^\star f_i(x^\star) = 0, \quad i = 1, \dots, m.$$

Because strong duality forces the sum $\sum_{i=1}^m \lambda_i^\star f_i(x^\star)$ to equal zero and every single term $\lambda_i^\star f_i(x^\star)$ is nonpositive, each individual product must vanish. If an inequality rule has unused room ($f_i(x^\star) < 0$), its shadow price $\lambda_i^\star$ must be $0$. Only tight rules that sit right on the wall ($f_i(x^\star) = 0$) can carry a positive shadow price $\lambda_i^\star > 0$, which equals the rate at which relaxing that wall lowers the optimal cost.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** The four KKT rules are both necessary and sufficient for smooth convex problems under strong duality. For smooth non-convex problems, they are only necessary and can hold at saddle points or false local minima.
- **Disproof / Collapse Condition:** Any candidate point claiming a positive shadow price $\lambda_i > 0$ on a constraint with unused room ($f_i(x) < 0$) violates complementary slackness and cannot be optimal.

## 3. Verification (`labs/lab03_kkt_complementary_slackness.py`)
In a two-constraint allocation problem with base cost `4.0`, the warehouse limit has slack `5.0` and shadow price `0.0`, while the oven limit has slack `0.0` and shadow price `2.0`. Relaxing the slack warehouse limit by `+1` changes cost by `0.0`, whereas relaxing the tight oven limit by `+1` lowers cost by `1.75` (`cost_change_if_oven_plus1: -1.75`).
