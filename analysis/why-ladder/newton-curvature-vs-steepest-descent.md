# Why Curvature-Aware Newton Steps Stop Zig-Zagging in Narrow Valleys

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:ee364a-newton-vs-gradient`
- **Kind:** `textbook_chapter`
- **Source:** `raw-material/sources/ch09_unconstrained_newton.txt`
- **SHA-256:** `8f45edef3684428ce612eaae9330708e0f20d550b39e9afde63d451e7b62b71b`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Newton's method preconditions the steepest-descent direction by the inverse local curvature matrix (Hessian) instead of stepping directly along the raw negative slope.
2. **Why it helps:** Rescaling each axis by its local curvature turns an elongated canyon into a round bowl, eliminating slow wall-to-wall zig-zagging and achieving quadratic convergence near the bottom.
3. **Why that matters (`waiting_or_movement` limit):** First-order descent slows down linearly with the condition number of the valley, whereas Newton's method is affine-invariant and finishes in a handful of steps regardless of axis scaling.
4. **Simple picture:** Walking straight down the floor of a steep narrow ravine instead of bouncing back and forth from the left cliff wall to the right cliff wall.
5. **Disproof test:** When the number of variables reaches millions, forming and inverting the full curvature matrix costs cubic work per step and becomes slower than cheap first-order steps.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `canyon`, `slope`, `bounce`, `curve`, `step`
- **Question & purpose:** Why does always stepping in the steepest downhill direction crawl so slowly inside a narrow canyon?
- **Plain answer:** Inside a steep narrow canyon, the steepest slope points across the walls rather than down the canyon floor. Taking plain downhill steps makes you bounce back and forth across the walls while creeping forward. Measuring how sharply the ground curves in each direction lets you aim one clean step straight down the floor.
- **Answer-changing condition:** If there are millions of variables, measuring and inverting the full curve table costs too much per step, so simpler steps win.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Correcting a shopping cart with one stiff wheel by steering slightly sideways instead of jerking the handle hard left and right.
- **What the analogy does NOT preserve:** A shopping cart has two wheels, whereas Newton's method computes a coupled curvature correction across every pair of coordinates simultaneously.
- **Unfamiliar transfer puzzle:** A calibration script fits two numbers—one measured in millimeters and one in kilometers—and takes 10,000 plain steps to converge. Why does a curvature-scaled method finish in 6 steps?
- **Same mechanism:** Mismatched units create an elongated canyon; curvature rescaling is invariant to coordinate stretching.

### Transfer Rubric

- **Strong:** Explains that mismatched units create high condition-number zig-zagging for plain slope steps, whereas curvature-scaled steps are unit-invariant.
- **Partial:** Recommends rescaling the units without connecting it to local curvature.
- **Misconception:** Thinks shrinking the step size fixes canyon zig-zagging quickly.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Newton step** | The move to the exact bottom of the local quadratic bowl approximating the objective. |
| **Condition number** | The ratio between the steepest and flattest curvature directions of a valley. |

### Evidence Boundaries

- **Boundaries:** Covers smooth strongly convex unconstrained minimization from Boyd & Vandenberghe Ch. 9.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/ch09_unconstrained_newton.txt: Section 9.3–9.5 Gradient descent vs Newton's method
