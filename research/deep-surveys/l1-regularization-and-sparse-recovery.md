# Deep Survey: L1 Regularization and Sparse Recovery (`l1-regularization-and-sparse-recovery`)

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch06_approximation_and_fitting.txt` (SHA-256: `32002c0d39b8fcd1c1e9f29f1930fcc7e124172836db0fd9da621b815663ed1e`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/l1-regularization-and-sparse-recovery.json`
- **Fundamental Limit:** `sample_support`

## 1. Core Mechanism & First-Principles Structure
In Chapter 6 (*Approximation and fitting*, Sections 6.1–6.3, Slides 197–228) of Boyd & Vandenberghe's *Convex Optimization*, replacing squared Euclidean ($\ell_2$) penalties with absolute-value ($\ell_1$) penalties keeps the problem convex while changing the geometry of the constraint ball from a smooth sphere to a sharp-cornered cross-polytope (diamond).

Because the $\ell_1$ penalty $|u|$ has a constant nonzero slope $\pm 1$ all the way down to $u = 0$ (unlike $u^2$, whose derivative $2u \to 0$ vanishes near zero), small weights or residuals are pulled all the way to exact zero. In underdetermined or limited-sample regimes ($m < n$), $\ell_1$ regularization concentrates statistical support onto the few active features while remaining globally solvable.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Requires the true signal to be sparse relative to the ambient dimension; when features are strongly correlated, $\ell_1$ may pick one representative arbitrarily, and $\ell_1$ shrinks nonzero amplitudes (bias) unless debiasing/refitting is performed.
- **Disproof / Collapse Condition:** If $\ell_2$-regularized regression produced exact zero coordinates at the same rate as $\ell_1$ on sparse high-dimensional data, or if $\lambda > \lambda_{\max} = \|A^T y\|_\infty$ did not collapse all weights to zero, the sharp-corner subdifferential mechanism would fail.

## 3. Verification Plan (Zero-GPU Lab)
In `labs/lab06_l1_regularization_and_sparse_recovery.py`, we compare deterministic Lasso ($\ell_1$) vs. Ridge ($\ell_2$) on an underdetermined sparse linear system ($m = 16, n = 20, k = 3$), verifying exact zeros under $\ell_1$ vs. dense weights under $\ell_2$, and sweep $\lambda$ across the crossover from under-regularized dense fits to exact support recovery to full zero-collapse above $\lambda_{\max}$.
