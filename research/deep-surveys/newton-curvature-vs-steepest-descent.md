# Deep Survey: Newton Curvature vs. Steepest Descent (`newton-curvature-vs-steepest-descent`)

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch09_unconstrained_newton.txt` (SHA-256: `8f45edef3684428ce612eaae9330708e0f20d550b39e9afde63d451e7b62b71b`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/newton-curvature-vs-steepest-descent.json`
- **Fundamental Limit:** `waiting_or_movement`

## 1. Core Mechanism & First-Principles Structure
In Chapter 9 (*Unconstrained minimization*, Sections 9.3–9.5) of Boyd & Vandenberghe's *Convex Optimization*, steepest descent steps along $-\nabla f(x)$, which is sensitive to the condition number $\kappa = M/m$ of the sublevel sets. In an elongated narrow valley ($\kappa \gg 1$), the negative gradient points nearly perpendicular to the valley floor, causing slow wall-to-wall zig-zagging whose iteration count grows linearly with $\kappa$.

Newton's method preconditions the gradient by the inverse local Hessian, $\Delta x_{\mathrm{nt}} = -\nabla^2 f(x)^{-1} \nabla f(x)$, jumping directly to the minimum of the local quadratic approximation (eq. 9.4). Because the Newton step is affine-invariant, rescaling coordinates or stretching units does not alter its trajectory, yielding quadratic convergence near the optimum in a handful of steps regardless of $\kappa$.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Requires $f$ to be twice differentiable and strongly convex (or positive-definite regularized Hessian), and each step requires solving an $n \times n$ linear system costing $O(n^3)$ in dense problems.
- **Disproof / Collapse Condition:** When variable dimension $n$ grows into the millions, forming and inverting the full Hessian exceeds the runtime of many cheap $O(n)$ first-order steps, creating a dimension crossover where first-order or quasi-Newton methods win.

## 3. Verification Plan (Zero-GPU Lab)
In `labs/lab07_newton_curvature_vs_steepest_descent.py`, we run exact-line-search gradient descent and damped Newton's method on a 2D strongly convex objective while sweeping the condition number $\kappa \in \{1, 10, 100, 1000\}$, demonstrating linear blow-up (and budget failure at $\kappa = 1000$) for gradient descent versus affine-invariant constant-step convergence for Newton's method.
