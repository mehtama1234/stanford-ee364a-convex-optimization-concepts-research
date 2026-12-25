# Inverse Hessian Preconditioning Eliminates Steepness-Driven Zig-Zagging Regardless of Valley Stretch

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch09_unconstrained_newton.txt` (SHA-256: `8f45edef3684428ce612eaae9330708e0f20d550b39e9afde63d451e7b62b71b`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/newton-curvature-vs-steepest-descent.json`
- **Fundamental Limit:** `waiting_or_movement`
- **Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why does steepest descent stall in narrow stretched valleys as the condition number rises, while Newton's method finishes in the same small number of steps?**

## 1. Core Mechanism & First-Principles Structure
In Chapter 9 (*Unconstrained minimization*, Sections 9.3–9.5) of Boyd & Vandenberghe's *Convex Optimization*, steepest descent moves along $-\nabla f(x)$, whose progress depends on the condition number $\kappa = M/m$ of the sublevel sets. In an elongated narrow valley ($\kappa \gg 1$), the steepest downhill direction points nearly perpendicular to the valley floor, forcing wall-to-wall zig-zagging whose step count grows linearly with $\kappa$.

Newton's method multiplies the gradient by the inverse local curvature matrix (Hessian), $\Delta x_{\mathrm{nt}} = -\nabla^2 f(x)^{-1} \nabla f(x)$, jumping directly to the minimum of the local quadratic bowl (eq. 9.4). Because the Newton step is invariant under linear coordinate rescaling, stretching units along any axis does not change its path, yielding quadratic convergence near the minimum in a fixed handful of steps regardless of $\kappa$.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Requires $f$ to be twice differentiable and strongly convex (or regularized to keep the Hessian positive definite), and each step requires solving an $n \times n$ linear system costing $O(n^3)$ in dense problems.
- **Disproof / Collapse Condition:** When variable dimension $n$ grows very large, forming and inverting the full Hessian takes longer than running many cheap $O(n)$ first-order steps, creating a dimension crossover where first-order or limited-memory methods finish sooner.

## 3. Verification (`labs/lab07_newton_curvature_vs_steepest_descent.py`)
Sweeping the condition number $\kappa \in \{1, 10, 100, 5000\}$ on a 2D strongly convex function shows exact-line-search gradient descent climbing from `3` steps at `kappa = 1` to `32` steps at `kappa = 10`, `411` steps at `kappa = 100`, and stalling at the `500`-step budget (`gd_stalled_at_kappa_5000 = True`). Damped Newton's method converges in `4` steps at every tested condition number (`newton_max_steps_across_all_kappa = 4`).
