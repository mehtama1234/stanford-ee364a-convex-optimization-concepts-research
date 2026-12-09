# Deep Survey: Log-Barrier Interior-Point Methods (`log-barrier-interior-point`)

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch11_interior_point.txt` (SHA-256: `a00ef294cd70f2d6b315781bd5bd1c46c2f965a98ba8cd2e2c693c7379c148bb`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/log-barrier-interior-point.json`
- **Fundamental Limit:** `boundary_constraint`

## 1. Core Mechanism & First-Principles Structure
In Chapter 11 (*Interior-point methods*, Sections 11.2–11.3), Boyd & Vandenberghe solve convex problems with $m$ smooth inequality constraints $f_i(x) \le 0$ by replacing hard indicator walls with the smooth logarithmic barrier $\phi(x) = -\sum_{i=1}^m \log(-f_i(x))$ and minimizing $t f_0(x) + \phi(x)$ via Newton's method.

For each barrier weight $t > 0$, the minimizer $x^\star(t)$ lies strictly in the interior ($f_i(x^\star(t)) < 0$) and forms the central path. Crucially, the barrier optimality condition yields an explicit dual feasible point whose duality gap is exactly $m/t$. Increasing $t$ by a factor $\mu > 1$ at each outer step shrinks the gap geometrically while keeping Newton's method inside its quadratic convergence basin.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Requires a strictly feasible starting point ($f_i(x_0) < 0$ for all $i$) and twice-differentiable convex functions.
- **Disproof / Collapse Condition:** Jumping $t$ in one giant leap (e.g., $t = 1 \to 10^9$) forces Newton's local quadratic model across steep barrier walls, causing step failure or stalling.

## 3. Verification Plan (Zero-GPU Lab)
In `labs/lab04_log_barrier_interior_point.py`, we run a path-following log-barrier Newton solver on a box-constrained quadratic program, verifying that at every outer step $t$ the primal-dual gap matches $m/t$ and converges smoothly to the boundary optimum.
