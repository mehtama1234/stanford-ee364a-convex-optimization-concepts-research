# Sharp Corners and Constant Slope Near Zero Let L1 Penalties Recover Sparse Support Exactly

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch06_approximation_and_fitting.txt` (SHA-256: `32002c0d39b8fcd1c1e9f29f1930fcc7e124172836db0fd9da621b815663ed1e`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/l1-regularization-and-sparse-recovery.json`
- **Fundamental Limit:** `sample_support`
- **Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why does penalizing the sum of absolute weights drive small weights to exact zero, whereas penalizing squared weights leaves almost every coordinate slightly nonzero?**

## 1. Core Mechanism & First-Principles Structure
In Chapter 6 (*Approximation and fitting*, Sections 6.1–6.3, Slides 197–228) of Boyd & Vandenberghe's *Convex Optimization*, replacing squared Euclidean ($\ell_2$) penalties with absolute-value ($\ell_1$) penalties keeps the problem convex while changing the constraint ball from a smooth sphere to a diamond with sharp corners on the coordinate axes.

The slope of $u^2$ is $2u$, which shrinks toward zero as $u$ gets small, so $\ell_2$ regularization stops pulling weak coordinates once they are tiny. By contrast, $|u|$ keeps a constant slope of $\pm 1$ all the way down to $u = 0$. Any feature whose correlation with the residual falls below the penalty threshold $\lambda$ is snapped to exact zero. When measurements are fewer than candidate features ($m < n$), $\ell_1$ regularization isolates the few active features while remaining globally solvable.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** The true signal must be sparse relative to the ambient dimension. When two features are strongly correlated, $\ell_1$ can pick one arbitrarily, and $\ell_1$ shrinks active amplitudes unless a debiasing refit is run afterward.
- **Disproof / Collapse Condition:** If $\ell_2$ regression produced exact zero weights at the same rate as $\ell_1$ on sparse underdetermined data, or if $\lambda > \lambda_{\max} = \|A^T y\|_\infty$ failed to collapse every weight to zero, the sharp-corner subdifferential mechanism would fail.

## 3. Verification (`labs/lab06_l1_regularization_and_sparse_recovery.py`)
On an underdetermined sparse system (`measurements_m = 16`, `features_n = 20`, `true_nonzeros = 3`), Ridge ($\ell_2$) leaves `0` exact zeros, whereas Lasso ($\ell_1$) at `lam = 0.3` produces `17` exact zeros and recovers the exact 3-feature support (`support_exact_match = True`). Sweeping `lam` maps the full crossover: `9` nonzeros at `lam = 0.01`, exact 3-feature recovery across `lam = 0.1, 0.3, 0.8`, under-selection (`1` nonzero) at `lam = 2.0`, and total zero-collapse (`0` nonzeros) above `lam_max_collapse_threshold = 3.7523` (tested at `lam = 4.2523`).
