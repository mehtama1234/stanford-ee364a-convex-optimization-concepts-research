# Smooth Logarithmic Barriers Follow an Interior Path With an Exact Gap Certificate

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch11_interior_point.txt` (SHA-256: `a00ef294cd70f2d6b315781bd5bd1c46c2f965a98ba8cd2e2c693c7379c148bb`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/log-barrier-interior-point.json`
- **Fundamental Limit:** `boundary_constraint`
- **Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why does replacing hard inequality walls with a smooth logarithmic penalty let Newton's method approach the boundary steadily instead of slamming into a wall?**

## 1. Core Mechanism & First-Principles Structure
In Chapter 11 (*Interior-point methods*, Sections 11.2–11.3) of Boyd & Vandenberghe's *Convex Optimization*, problems with $m$ smooth inequality constraints $f_i(x) \le 0$ are solved by replacing infinitely steep hard walls with the smooth logarithmic barrier $\phi(x) = -\sum_{i=1}^m \log(-f_i(x))$ and minimizing $t f_0(x) + \phi(x)$ for a rising weight $t > 0$.

For each fixed $t > 0$, the barrier rises toward $+\infty$ as any $f_i(x)$ approaches $0$ from below, so the unique minimizer $x^\star(t)$ stays strictly inside the allowed region along a smooth curve called the central path. Setting the gradient of $t f_0(x) + \phi(x)$ to zero produces a valid dual price $\lambda_i^\star(t) = -1 / (t f_i(x^\star(t))) > 0$ whose exact duality gap is $m / t$. Multiplying $t$ by a moderate factor $\mu > 1$ at each outer step shrinks the gap geometrically while keeping the next target inside Newton's local quadratic convergence region.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Requires a strictly interior starting point ($f_i(x_0) < 0$ for every constraint) and twice-differentiable convex functions.
- **Disproof / Collapse Condition:** Raising $t$ in one giant jump (for example, $t = 1 \to 10^9$) pushes Newton's local quadratic model across steep barrier walls, causing step failure or stalling.

## 3. Verification (`labs/lab04_log_barrier_interior_point.py`)
A path-following log-barrier Newton solver runs `8` outer steps and `65` total Newton iterations, reaching `final_x = 6.1e-05` with certified gap `m / t = 6.1e-05` matching true suboptimality `6.1e-05`.
