# stanford-ee364a-convex-optimization-concepts-research — Why Sharp Corners in Absolute-Size Penalties Turn Useless Weights to Exact Zero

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

---

# Why Sharp Corners in Absolute-Size Penalties Turn Useless Weights to Exact Zero

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** corner, zero, flat, tiny, clean

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does penalizing the plain size of weights turn useless features to exact zero, while penalizing squared weights leaves tiny leftovers everywhere?

Squaring a tiny number makes the slope almost flat, so a squared penalty stops pushing once a weight gets small and leaves clutter everywhere. A plain size penalty keeps a steady pull all the way to zero, creating a sharp corner where clean zero weights win. However, if the true signal spreads across every feature, forcing zeros throws away real clues.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Replacing squared Euclidean penalties with absolute-value penalties keeps the optimization problem convex while introducing sharp coordinate-axis corners that drive irrelevant weights to exact zero.
2. **Why it helps:** Unlike squared error—whose slope vanishes near zero—the constant unit slope of the absolute-value penalty pulls weak variables all the way to zero and resists single-outlier distortion.
3. **Why that matters:** When true signals are sparse and measurements are limited, absolute-value penalties concentrate data on the few active features while remaining globally solvable.
4. **Simple picture:** Pressing a flat ruler against a diamond versus a circle: the ruler almost always touches a sharp corner of the diamond where one coordinate is zero, whereas it touches a smooth circle almost anywhere.
5. **What would disprove it:** If squared-weight regression produced the same rate of exact zero weights as absolute-weight regression on sparse underdetermined data, or if the absolute-value penalty were non-convex, the corner-geometry explanation would fail.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Charging a flat per-bag fee for every extra suitcase (so you drop half-empty bags to zero) versus charging by squared weight (which encourages splitting gear into many tiny bags).
- **Where the analogy breaks:** A discrete per-suitcase fee is non-convex counting, whereas the absolute-value sum is its tightest convex envelope—yielding exact zeros via corner geometry while keeping global optimality tractable.
- **Boundary / counterexample:** Covers sparse convex fitting from Boyd & Vandenberghe Ch. 6; highly correlated features can cause arbitrary selection within a correlated group, and nonzero weights experience shrinkage bias.
- **Transfer puzzle:** A genomics team has 500 gene markers and only 40 patient samples, knowing about 5 genes drive a drug response. They fit a squared-penalty model and get 500 nonzero weights that fail to isolate the 5 genes. *What convex change fixes this, and what happens if the penalty weight is raised too high?*
  - *Strong answer:* Recommends switching to an absolute-value (l1) penalty, explains the non-vanishing slope and diamond-corner geometry producing exact zeros while staying convex, and warns that too large a penalty collapses all weights to zero.
  - *Common misconception:* Thinks rounding small l2 weights after training is equivalent to solving the l1 convex problem.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **l1-norm penalty (Lasso)** (Summing absolute values of weights to induce exact zeros via sharp-corner convex geometry.), **Soft-thresholding** (Pulling every weight toward zero by a constant step and snapping small ones to exact zero.)
- **Source:** `research/deep-surveys/l1-regularization-and-sparse-recovery.md` (SHA-256: `5160eb485fa0ae05…`)
- **What proof does not establish:** Covers sparse convex fitting from Boyd & Vandenberghe Ch. 6; correlated predictors may split or swap selection and amplitudes are biased toward zero.
