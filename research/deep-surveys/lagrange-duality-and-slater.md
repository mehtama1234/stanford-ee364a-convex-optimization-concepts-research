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
