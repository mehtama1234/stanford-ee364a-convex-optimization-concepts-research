# Every Local Minimum Is Global When Both Objective and Feasible Set Are Convex

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch04_convex_problems.txt` (SHA-256: `319a592a039c334e3660fc81c1078fcbae6f002742079ad1b22a6a9696549fa6`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/convex-local-implies-global.json`
- **Fundamental Limit:** `boundary_constraint`
- **Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why does checking only a small neighborhood around a point guarantee that no better point exists anywhere else in a convex problem, whereas the same check fails as soon as a single dip or hole appears?**

## 1. Core Mechanism & First-Principles Structure
In Chapter 4 (*Convex optimization problems*, Sections 4.1–4.2) of Boyd & Vandenberghe's *Convex Optimization*, a standard problem minimizes $f_0(x)$ subject to inequality rules $f_i(x) \le 0$ and equality rules $h_i(x) = 0$. When $f_0$ and every $f_i$ are convex and every $h_i$ is affine, the allowed set of choices is convex, and every local minimum is a global minimum.

The proof works by connecting any two valid points with a straight line. Suppose $x$ is a local minimum, meaning no nearby valid point has a lower cost, yet some distant valid point $y$ has $f_0(y) < f_0(x)$. Because the allowed set is convex, every point $z(\theta) = (1-\theta)x + \theta y$ for $\theta \in (0, 1]$ stays inside the allowed set. Because $f_0$ is convex, the cost along that straight line cannot bow upward above the chord: $f_0(z(\theta)) \le (1-\theta)f_0(x) + \theta f_0(y) < f_0(x)$. Choosing $\theta > 0$ small enough places $z(\theta)$ inside the small neighborhood of $x$ with a strictly lower cost, which contradicts local optimality.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Both the cost function and the allowed set must be convex. Integer-only choices or non-convex inequality rules break the straight-line guarantee because the midpoint between two valid points may leave the allowed set or cross an upward bump.
- **Disproof / Collapse Condition:** Adding a single non-convex dip to $f_0$ or cutting a non-convex hole into the allowed region creates false local minima whose cost stays strictly above the true global minimum.

## 3. Verification (`labs/lab01_convex_local_implies_global.py`)
Running gradient descent from 4 distant starting points on a convex bowl converges to the exact same global minimum (`1.0`) with final spread `4.8e-07`. On a non-convex landscape, those 4 starts get trapped at different heights with a spread of `0.2991` above the best found minimum (`-0.4053`).
