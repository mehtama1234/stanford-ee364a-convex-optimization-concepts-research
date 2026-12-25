# Convex Geometry Turns Global Optimality, Gap Certificates, and Fast Curvature Steps Into Exact Guarantees

- **Course:** Stanford EE364A — Convex Optimization (Boyd & Vandenberghe)
- **Grounding:** Deep-survey notes (`research/deep-surveys/*.md`) and deterministic verification experiments (`labs/lab01`–`labs/lab08`, `data/exports/lab-verification-results.json`)
- **Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why can a solver guarantee global optimality, measure its exact distance from the unknown best answer, and converge in four steps on stretched valleys—while all three guarantees collapse the moment convexity or strict interiority breaks?**

---

## 1. Executive Synthesis: Eight Mechanisms Across Four Fundamental Limits

Across Chapters 2 through 11 of Boyd & Vandenberghe's *Convex Optimization* (Stanford EE364A), eight core mechanisms explain why convex optimization replaces guesswork with finite certificates. Each mechanism removes or tightens one of four fundamental limits—`boundary_constraint`, `information`, `sample_support`, or `waiting_or_movement`—and each has a sharp disproof condition verified in deterministic Python labs.

| # | Mechanism | Primary Source Pin | Fundamental Limit | Key Verified Lab Finding (`labs/run_all_labs.py`) |
|---|---|---|---|---|
| 1 | Local implies global (`lab01`) | `raw-material/sources/ch04_convex_problems.txt` (`319a592a`) | `boundary_constraint` | 4 distant starts reach `1.0` (spread `4.8e-07`) on convex bowl vs. trapped spread `0.2991` on non-convex |
| 2 | Lagrange duality & Slater (`lab02`) | `raw-material/sources/ch05_duality_kkt.txt` (`ef5747c5`) | `information` | Primal ceiling `9.0` and dual floor `3.0` (gap `6.0`) close to `4.0004` vs. `4.0` (gap `0.00040002`) |
| 3 | KKT complementary slackness (`lab03`) | `raw-material/sources/ch05_duality_kkt.txt` (`ef5747c5`) | `boundary_constraint` | Slack warehouse (`5.0`, price `0.0`) gives `0.0` cost change on `+1`; tight oven (`0.0`, price `2.0`) gives `-1.75` |
| 4 | Log-barrier interior-point (`lab04`) | `raw-material/sources/ch11_interior_point.txt` (`a00ef294`) | `boundary_constraint` | 8 outer steps (65 Newton iters) reach `final_x = 6.1e-05` with exact certified gap `m/t = 6.1e-05` |
| 5 | Disciplined Convex Programming (`lab05`) | `raw-material/sources/ch03_convex_functions.txt` (`9fcdc43f`) | `information` | Rejects `sqrt(x^2 + y^2)` as `unknown`, certifies `norm2(x, y)` as `convex`; `c > 0` marks false-negative boundary |
| 6 | L1 sparse recovery (`lab06`) | `raw-material/sources/ch06_approximation_and_fitting.txt` (`32002c0d`) | `sample_support` | From `16` measurements and `20` features (`3` true), Lasso yields `17` exact zeros (`support_exact_match = True`); Ridge yields `0` |
| 7 | Newton curvature vs. steepest descent (`lab07`) | `raw-material/sources/ch09_unconstrained_newton.txt` (`8f45edef`) | `waiting_or_movement` | Steepest descent jumps from `3` steps (`kappa = 1`) to `411` (`kappa = 100`) and stalls at `500` (`kappa = 5000`); Newton takes `4` steps at every `kappa` |
| 8 | Separating hyperplane geometry (`lab08`) | `raw-material/sources/ch01_02_convex_sets.txt` (`c7bf0ccf`) | `boundary_constraint` | Disjoint unit disks separate strictly for `d > 2.0`, touch at `d = 2.0`, overlap for `d < 2.0`; disjoint non-convex C-shape has `0` linear separators |

---

## 2. Geometry & Global Guarantees (`boundary_constraint`)

### 2.1 Convex Local Implies Global
When both the cost function $f_0$ and the allowed set of choices are convex, any straight line connecting two valid points stays inside the allowed set, and the cost along that line never bows upward above the chord. If a distant valid point $y$ had strictly lower cost than a local minimum $x$, moving a tiny step along the line toward $y$ would immediately yield a lower-cost valid point inside $x$'s neighborhood, which is impossible. Disproof occurs when a non-convex dip or hole is added: `lab01` shows 4 distant starts converging to `1.0` (spread `4.8e-07`) on the convex bowl while trapping at spread `0.2991` on the non-convex landscape.

### 2.2 Separating Hyperplanes
A hyperplane $\{x \mid a^T x = b\}$ splits $\mathbb{R}^n$ into two halfspaces. For any two nonempty disjoint convex sets, a linear certificate $(a, b)$ exists with $a^T x \le b$ on one set and $a^T x \ge b$ on the other. This linear separation theorem underlies duality and infeasibility proofs. In `lab08`, two unit disks separate strictly at center distance `d = 3.0` (`margin = 0.5`) and `d = 2.2` (`margin = 0.1`), touch with zero margin at `d = 2.0`, and overlap (`margin = -0.25`) at `d = 1.5`. By contrast, a disjoint non-convex C-shape wrapping the origin at minimum distance `2.0` admits no linear separator (`nonconvex_c_shape_separable = False`).

### 2.3 KKT Complementary Slackness and Shadow Prices
At any smooth convex optimum under strong duality, complementary slackness requires $\lambda_i^\star f_i(x^\star) = 0$ for every inequality constraint. Any constraint with unused slack ($f_i(x^\star) < 0$) must have zero shadow price ($\lambda_i^\star = 0$); only tight boundary constraints ($f_i(x^\star) = 0$) can carry $\lambda_i^\star > 0$. In `lab03` (base cost `4.0`), the warehouse limit has slack `5.0` and shadow price `0.0` (relaxing it by `+1` yields `0.0` cost change), while the tight oven limit has slack `0.0` and shadow price `2.0` (relaxing it by `+1` lowers cost by `1.75`).

### 2.4 Log-Barrier Interior-Point Path Following
Hard inequality walls break Newton's local quadratic model. Replacing them with the smooth barrier $\phi(x) = -\sum_{i=1}^m \log(-f_i(x))$ and minimizing $t f_0(x) + \phi(x)$ keeps every iterate strictly inside the allowed set along the central path, with a dual-feasible certificate giving an exact duality gap of $m / t$. Raising $t$ moderately per outer step preserves quadratic convergence; jumping $t$ in one giant leap causes stalling. In `lab04`, `8` outer steps and `65` Newton iterations reach `final_x = 6.1e-05` with certified gap `m / t = 6.1e-05` matching true suboptimality.

---

## 3. Information, Verification, and Sample Support (`information`, `sample_support`)

### 3.1 Lagrange Duality and Slater's Condition
Relaxing constraints with nonnegative prices $\lambda \succeq 0$ and equality prices $\nu$ yields the dual lower bound $g(\lambda, \nu) \le p^\star$. Any valid primal choice gives an upper bound $f_0(x) \ge p^\star$, so $f_0(x) - g(\lambda, \nu)$ certifies proximity to the unknown optimum. Under convexity and Slater's strictly interior point condition, strong duality closes the gap to zero. In `lab02`, the gap starts at `6.0` (`9.0 - 3.0`) and closes to `0.00040002` (`4.0004 - 4.0`).

### 3.2 Disciplined Convex Programming (DCP)
Checking convexity of arbitrary symbolic formulas is intractable. DCP trades completeness for linear-time verification by composing expressions from certified convex, concave, and affine building blocks using signed monotonicity rules. Because the rules are sufficient rather than necessary, `lab05` shows `sqrt(square(x) + square(y))` rejected as `unknown` while `norm2(x, y)` is certified `convex`, and pinpoints `c > 0` in `square(x) + c * sqrt(x)` as the exact false-negative boundary (`c = 0.5` and `c = 2.0` are rejected despite true convexity on `x >= 1`, before true convexity fails at `c = 10.0`).

### 3.3 L1 Regularization and Sparse Recovery
Replacing $\ell_2$ ($u^2$) with $\ell_1$ ($|u|$) keeps the problem convex while replacing a smooth spherical ball with sharp coordinate-axis corners. Because $|u|$ keeps a constant slope $\pm 1$ all the way to $u = 0$ (unlike $2u \to 0$), weak coordinates snap to exact zero. In `lab06` (`16` measurements, `20` features, `3` true nonzeros), Ridge leaves `0` exact zeros while Lasso at `lam = 0.3` yields `17` exact zeros and recovers the exact 3-feature support, collapsing to `0` nonzeros above `lam_max_collapse_threshold = 3.7523`.

---

## 4. Curvature and Step Complexity (`waiting_or_movement`)

### 4.1 Newton Curvature vs. Steepest Descent
Steepest descent steps along $-\nabla f(x)$, which points nearly across narrow stretched valleys ($\kappa \gg 1$) rather than along the valley floor, causing wall-to-wall zig-zagging whose iteration count grows linearly with $\kappa$. Newton's method preconditions by $-\nabla^2 f(x)^{-1}$, making its step invariant to linear coordinate stretching. In `lab07`, steepest descent climbs from `3` steps (`kappa = 1`) to `32` (`kappa = 10`), `411` (`kappa = 100`), and stalls at the `500`-step budget (`kappa = 5000`), whereas Newton finishes in `4` steps at every tested condition number. The boundary is dimension $n$: dense curvature-matrix inversion costs $O(n^3)$ per step, creating a crossover at massive $n$ where cheap $O(n)$ first-order steps win.
