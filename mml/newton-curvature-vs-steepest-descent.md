# Why Curvature-Aware Newton Steps Stop Zig-Zagging in Narrow Valleys

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** canyon, slope, bounce, curve, step

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does always stepping in the steepest downhill direction crawl so slowly inside a narrow canyon?

Inside a steep narrow canyon, the steepest slope points across the walls rather than down the floor. Taking plain downhill steps makes you bounce back and forth across the walls while creeping forward. Measuring how sharply the ground curves in each direction lets you aim one clean step straight down the floor. However, with millions of variables, building the curve table costs too much per step.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Newton's method preconditions the steepest-descent direction by the inverse local curvature matrix instead of stepping directly along the raw negative slope.
2. **Why it helps:** Rescaling each axis by its local curvature turns an elongated canyon into a round bowl, eliminating wall-to-wall zig-zagging and achieving quadratic convergence near the bottom.
3. **Why that matters:** First-order descent slows down linearly with the condition number of the valley, whereas Newton's method is affine-invariant and finishes in a handful of steps regardless of axis scaling.
4. **Simple picture:** Walking straight down the floor of a steep narrow ravine instead of bouncing back and forth from the left cliff wall to the right cliff wall.
5. **What would disprove it:** When the number of variables reaches millions, forming and inverting the full curvature matrix costs cubic work per step and becomes slower than cheap first-order steps.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Correcting a shopping cart with one stiff wheel by steering slightly sideways instead of jerking the handle hard left and right.
- **Where the analogy breaks:** A shopping cart has two wheels, whereas Newton's method computes a coupled curvature correction across every pair of coordinates simultaneously.
- **Boundary / counterexample:** Covers smooth strongly convex unconstrained minimization from Boyd & Vandenberghe Ch. 9; dense Hessian inversion scales cubically with dimension.
- **Transfer puzzle:** A calibration script fits two numbers—one measured in millimeters and one in kilometers—and takes 10,000 plain slope steps to converge. Why does a curvature-scaled method finish in 6 steps? *Why does unit mismatch stall plain slope steps, and when would full curvature scaling itself become too slow?*
  - *Strong answer:* Explains that mismatched units create high condition-number zig-zagging for plain slope steps, whereas curvature-scaled steps are unit-invariant, and notes the cubic cost crossover at very high dimension.
  - *Common misconception:* Thinks shrinking the step size fixes canyon zig-zagging quickly.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Newton step** (The move to the exact bottom of the local quadratic bowl approximating the objective.), **Condition number** (The ratio between the steepest and flattest curvature directions of a valley.)
- **Source:** `research/deep-surveys/newton-curvature-vs-steepest-descent.md` (SHA-256: `3c569722c02071aa…`)
- **What proof does not establish:** Covers smooth strongly convex unconstrained minimization from Boyd & Vandenberghe Ch. 9; large-scale problems require first-order or quasi-Newton approximations.
