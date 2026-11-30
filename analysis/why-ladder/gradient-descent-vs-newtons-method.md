# Unconstrained Optimization: Gradient Descent Zig-Zag vs. Newton's Method

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:gradient-descent-vs-newtons-method`
- **Kind:** `course_concept`
- **Source:** `raw-material/unconstrained.txt`
- **SHA-256:** `ac03a985e2c9c91dd6a860e99f23a56c3e6f3d006906b4462933cba40033521e`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Replace first-order steepest gradient steps (-grad f) with second-order Newton steps (-Hessian^-1 * grad f) using local curvature scaling and backtracking line search.
2. **Why it helps:** Gradient descent slows down linearly with the condition number kappa (zig-zagging across narrow elliptical valleys), whereas Newton's method rescales axes by local curvature to achieve affine-invariant quadratic convergence in a handful of iterations.
3. **Why that matters (`waiting_or_movement` limit):** Removes the waiting_or_movement iteration wall on ill-conditioned smooth bowls while trading off O(n^3) Hessian solve cost per step.
4. **Simple picture:** Walking straight down a steep narrow canyon by only looking at the steepest slope bounces you back and forth between the walls; reading the canyon's curve aims you straight down the centerline.
5. **Disproof test:** If first-order gradient descent converged in the same number of iterations as Newton's method regardless of valley aspect ratio (condition number kappa = 10,000), curvature preconditioning would not matter.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `slope`, `narrow`, `curve`, `step`, `cost`
- **Question & purpose:** Why does following the steepest downhill slope zig-zag painfully slowly in narrow valleys, and how does measuring curvature fix it?
- **Plain answer:** In a long narrow valley, the steepest slope points almost straight at the nearby wall instead of down the valley floor. Following only the slope makes you bounce side to side for thousands of tiny steps. Measuring how sharply the bowl curves lets you stretch the narrow axis and aim straight at the bottom in just a few steps, though computing full curvature carries a steep per-step cost.
- **Answer-changing condition:** When a problem has millions of variables, inverting the full curvature table costs far too much memory and time, so cheap slope steps win overall.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Changing units from meters to millimeters stretches a map unevenly; a method that ignores curvature gets confused by the stretched units, while a curvature-scaled step stays completely unaffected.
- **What the analogy does NOT preserve:** Map units are fixed before you walk, whereas non-quadratic bowls change their curvature shape as you move across the landscape.
- **Unfamiliar transfer puzzle:** A control solver optimizes 80 variables with feature scales differing by 1,000x; gradient descent takes 25,000 steps while Newton's method finishes in 7 steps. Why did Newton win so decisively here, and when would it lose?
- **Same mechanism:** Scale mismatch creates an extreme condition number (10^6) that stalls gradient descent, while Newton's affine-invariant curvature scaling converges quadratically in 7 steps and 80x80 Hessian solves are tiny; Newton would lose at 1,000,000 variables where O(n^3) explodes.

### Transfer Rubric

- **Strong:** Connects the 1,000x scale mismatch to high condition number stalling gradient descent, explains Newton's affine-invariant curvature scaling, and identifies the high-n O(n^3) reversal.
- **Partial:** Says Newton uses second derivatives so it converges faster, without connecting to condition number/zig-zagging or naming the large-n compute limit.
- **Misconception:** Claims Newton's method is always faster than gradient descent regardless of problem dimension.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Condition Number (kappa)** | How stretched and narrow the valley is from its steepest wall to its gentlest floor. |
| **Newton Step & Quadratic Convergence** | Dividing the slope by local curvature so accuracy doubles in digits every step near the bottom. |

### Evidence Boundaries

- **Boundaries:** Boyd EE364A unconstrained slides prove affine-invariant quadratic convergence for strongly convex smooth functions with Lipschitz Hessian; large-scale ML uses diagonal/quasi-Newton approximations instead of exact O(n^3) Hessians.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/unconstrained.txt (Gradient descent convergence & condition number, Newton step, Newton decrement lambda^2, affine invariance, quadratic convergence)
