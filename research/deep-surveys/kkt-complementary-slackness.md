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
