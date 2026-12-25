# Eight Convex Mechanisms Replace Optimization Guesswork With Exact Certificates

- **Repository:** `stanford-ee364a-convex-optimization-concepts-research`
- **Grounding:** `research/deep-surveys/*.md` & `labs/lab01`–`labs/lab08` (`8/8 PASS`)
- **Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why do convex optimization methods deliver provable global answers, exact stopping gaps, and condition-number-free convergence—and what exact boundary breaks each guarantee?**

---

## Slide 1: Local Implies Global (`lab01`)
- **Thesis:** Convexity of both cost and allowed set guarantees every local minimum is global.
- **Mechanism:** Any straight line between two valid points stays valid, and convex cost cannot bow upward above the chord.
- **Evidence (`lab01`):** `4` distant starts converge to `1.0` (spread `4.8e-07`) on the convex bowl; non-convex starts trap at spread `0.2991`.
- **Limit & Disproof:** `boundary_constraint` — adding a single non-convex dip or hole creates false local minima.

---

## Slide 2: Separating Hyperplanes (`lab08`)
- **Thesis:** Two disjoint convex sets always admit a flat separating plane certificate.
- **Mechanism:** A linear inequality $a^T x \le b \le a^T y$ turns set disjointness into a finite checkable witness.
- **Evidence (`lab08`):** Unit disks separate strictly at `d = 3.0` (`margin = 0.5`), touch at `d = 2.0` (`margin = 0.0`), overlap at `d = 1.5` (`margin = -0.25`); disjoint non-convex C-shape has `0` linear separators.
- **Limit & Disproof:** `boundary_constraint` — non-convex wrapping shapes defeat all linear separators.

---

## Slide 3: Lagrange Duality & Slater's Condition (`lab02`)
- **Thesis:** Primal choices and dual prices bracket the unknown optimum inside a shrinking cost window.
- **Mechanism:** Any valid $x$ gives a ceiling $f_0(x) \ge p^\star$; any $\lambda \succeq 0$ gives a floor $g(\lambda, \nu) \le p^\star$.
- **Evidence (`lab02`):** Gap drops from `6.0` (`9.0 - 3.0`) to `0.00040002` (`4.0004 - 4.0`).
- **Limit & Disproof:** `information` — without convexity or a strictly interior Slater point, a positive gap $p^\star - d^\star > 0$ can persist.

---

## Slide 4: KKT Complementary Slackness (`lab03`)
- **Thesis:** Unused constraint slack forces its shadow price to zero at optimality.
- **Mechanism:** Strong duality forces $\lambda_i^\star f_i(x^\star) = 0$ for every constraint $i$.
- **Evidence (`lab03`):** Slack warehouse (`5.0`, price `0.0`) gives `0.0` cost change on `+1`; tight oven (`0.0`, price `2.0`) gives `-1.75` cost change.
- **Limit & Disproof:** `boundary_constraint` — claiming $\lambda_i > 0$ with $f_i(x) < 0$ violates optimality.

---

## Slide 5: Log-Barrier Interior-Point Methods (`lab04`)
- **Thesis:** Smooth logarithmic barriers guide Newton steps along the central path with an exact gap $m / t$.
- **Mechanism:** Replacing hard walls with $-\sum \log(-f_i(x))$ keeps iterates strictly interior while shrinking the certified gap geometrically.
- **Evidence (`lab04`):** `8` outer steps (`65` Newton iters) reach `final_x = 6.1e-05` matching certified gap `m / t = 6.1e-05`.
- **Limit & Disproof:** `boundary_constraint` — jumping $t$ in one giant leap pushes Newton across steep walls and stalls.

---

## Slide 6: Disciplined Convex Programming (`lab05`)
- **Thesis:** Syntax-tree composition rules verify convexity in linear time by trading completeness for speed.
- **Mechanism:** Certified convex, concave, and affine building blocks propagate curvature upward through monotonicity rules.
- **Evidence (`lab05`):** Rejects `sqrt(square(x) + square(y))` as `unknown`, certifies `norm2(x, y)` as `convex`; in `square(x) + c * sqrt(x)`, `c > 0` triggers false-negative rejection (`c = 0.5, 2.0`) before true non-convexity at `c = 10.0`.
- **Limit & Disproof:** `information` — DCP rules are sufficient, not necessary.

---

## Slide 7: L1 Regularization & Sparse Recovery (`lab06`)
- **Thesis:** Sharp corners and constant slope $\pm 1$ near zero let $\ell_1$ penalties recover sparse support exactly.
- **Mechanism:** Unlike $u^2$ (whose slope $2u \to 0$ fades near zero), $|u|$ pulls weak features all the way to exact zero.
- **Evidence (`lab06`):** With `16` measurements, `20` features, `3` true nonzeros, Ridge leaves `0` exact zeros while Lasso (`lam = 0.3`) yields `17` exact zeros and exact support match; collapses to `0` nonzeros above `lam_max = 3.7523`.
- **Limit & Disproof:** `sample_support` — fails if the true signal is dense or $\lambda > \lambda_{\max}$.

---

## Slide 8: Newton Curvature vs. Steepest Descent (`lab07`)
- **Thesis:** Inverse Hessian preconditioning removes valley-stretch zig-zagging across every condition number.
- **Mechanism:** Multiplying $-\nabla f(x)$ by $\nabla^2 f(x)^{-1}$ makes steps invariant to linear coordinate stretching.
- **Evidence (`lab07`):** Steepest descent grows from `3` steps (`kappa = 1`) to `411` (`kappa = 100`) and stalls at `500` (`kappa = 5000`); Newton finishes in `4` steps across all `kappa`.
- **Limit & Disproof:** `waiting_or_movement` — dense $O(n^3)$ Hessian solves lose to cheap $O(n)$ steps when dimension $n$ grows very large.
