# Deep Survey: Convex Local Implies Global (`convex-local-implies-global`)

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch04_convex_problems.txt` (SHA-256: `319a592a039c334e3660fc81c1078fcbae6f002742079ad1b22a6a9696549fa6`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/convex-local-implies-global.json`
- **Fundamental Limit:** `boundary_constraint`

## 1. Core Mechanism & First-Principles Structure
In Chapter 4 (*Convex optimization problems*, Sections 4.1–4.2) of Boyd & Vandenberghe's *Convex Optimization*, a standard optimization problem minimizes $f_0(x)$ subject to $f_i(x) \le 0$ and $h_i(x) = 0$. When $f_0$ and all $f_i$ are convex and all $h_i$ are affine, the feasible set is convex and every locally optimal point is globally optimal.

Suppose $x$ is locally optimal but some feasible $y$ satisfies $f_0(y) < f_0(x)$. By convexity of the feasible set, every point $z(\theta) = (1-\theta)x + \theta y$ for $\theta \in (0, 1]$ is feasible. By convexity of $f_0$, $f_0(z(\theta)) \le (1-\theta)f_0(x) + \theta f_0(y) < f_0(x)$ for arbitrarily small $\theta > 0$, contradicting local optimality of $x$.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Requires convexity of both the objective and the feasible set; discrete integer constraints or non-convex inequality sets break the line-segment guarantee.
- **Disproof / Collapse Condition:** Adding a single non-convex bump to $f_0$ or a non-convex hole in the feasible region creates false local minima strictly above the global minimum.

## 3. Verification Plan (Zero-GPU Lab)
In `labs/lab01_convex_local_implies_global.py`, we run gradient descent from multiple distant starting points on a convex quadratic objective vs. a non-convex double-well objective, verifying zero spread across final minima in the convex case and trapped local minima in the non-convex case.
