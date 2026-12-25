# Dual Prices Turn Any Valid Choice and Any Price Vector Into a Provable Cost Window

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch05_duality_kkt.txt` (SHA-256: `ef5747c51c117a36f862eb599282729ae3d9aa170c7274f8c39442d0bbae24a8`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/lagrange-duality-and-slater.json`
- **Fundamental Limit:** `information`
- **Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why can an optimization solver prove how close its current answer is to the true global minimum without knowing the true global minimum in advance?**

## 1. Core Mechanism & First-Principles Structure
In Chapter 5 (*Duality*, Sections 5.1–5.3) of Boyd & Vandenberghe's *Convex Optimization*, hard constraints are folded into the cost using nonnegative prices $\lambda \succeq 0$ for inequalities and unconstrained prices $\nu$ for equalities, forming the Lagrangian $L(x, \lambda, \nu) = f_0(x) + \sum_{i=1}^m \lambda_i f_i(x) + \sum_{i=1}^p \nu_i h_i(x)$. Minimizing $L$ over all $x$ in the domain yields the dual function $g(\lambda, \nu) = \inf_{x \in \mathcal{D}} L(x, \lambda, \nu)$.

For every valid choice $x$ ($f_i(x) \le 0$ and $h_i(x) = 0$) and any nonnegative price $\lambda \succeq 0$, the penalty terms $\lambda_i f_i(x)$ are nonpositive, so $g(\lambda, \nu) \le L(x, \lambda, \nu) \le f_0(x)$. Taking the best valid choice gives weak duality: $g(\lambda, \nu) \le p^\star$. Any valid choice $x$ provides a ceiling $f_0(x) \ge p^\star$, and any price vector $(\lambda, \nu)$ provides a floor $g(\lambda, \nu) \le p^\star$. Their difference $f_0(x) - g(\lambda, \nu)$ measures the exact worst-case distance to the unknown optimum. Under convexity and Slater's condition (at least one point strictly inside all inequality walls), strong duality holds and the gap closes to zero ($d^\star = p^\star$).

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Strong duality can fail on non-convex problems or on edge-case convex problems that have no strictly interior point.
- **Disproof / Collapse Condition:** When convexity or Slater's condition fails, a strictly positive gap $p^\star - d^\star > 0$ can remain even when both the primal problem and the dual problem are solved exactly.

## 3. Verification (`labs/lab02_lagrange_duality_and_slater.py`)
Solving a constrained quadratic problem with closed-form dual evaluation starts with a primal ceiling of `9.0`, a dual floor of `3.0`, and an initial gap of `6.0`. At convergence, the primal ceiling reaches `4.0004` and the dual floor reaches `4.0`, shrinking the certified gap to `0.00040002`.
