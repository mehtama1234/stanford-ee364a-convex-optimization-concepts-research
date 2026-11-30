# L1 Regularization: Why Sharp Corners Find Sparse Models

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:l1-regularization-and-sparse-recovery`
- **Kind:** `course_concept`
- **Source:** `raw-material/sources/ch06_approximation_and_fitting.txt`
- **SHA-256:** `32002c0d39b8fcd1c1e9f29f1930fcc7e124172836db0fd9da621b815663ed1e`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Replacing squared Euclidean (`l2`) penalties with absolute-value (`l1`) penalties keeps the optimization problem convex while introducing sharp coordinate-axis corners that drive irrelevant weights or small residuals to exact zero.
2. **Why it helps:** Unlike squared error—which shrinks tiny weights gently toward zero without reaching it and over-penalizes single outliers—the constant slope of `l1` near zero pulls weak variables all the way to zero and resists outlier distortion.
3. **Why that matters (`sample_support` limit):** When true signals are sparse and samples are limited (high-dimensional regression or sparse inverse covariance), `l1` regularization overcomes the sample_support limit by concentrating data on the few active features while remaining globally solvable via convex optimization.
4. **Simple picture:** Pressing a flat ruler against a diamond versus a circle: the ruler almost always touches a sharp corner of the diamond (where one coordinate is exactly zero), whereas it touches a smooth circle almost anywhere.
5. **Disproof test:** If `l2`-regularized regression produced the same number of exact zero coefficients as `l1` regression on sparse high-dimensional data, or if `l1` penalty optimization were non-convex, the sharp-corner sparsity explanation would fail.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `corner`, `zero`, `flat`, `tiny`, `clean`
- **Question & purpose:** Why does penalizing the plain size of weights turn useless features to exact zero, while penalizing squared weights leaves tiny leftovers everywhere?
- **Plain answer:** Squaring a tiny number makes it almost flat, so a squared penalty stops pushing once a weight gets small and leaves clutter everywhere. A plain size penalty keeps a steady pull all the way to zero, creating sharp corners where clean zero weights win.
- **Answer-changing condition:** If the true signal genuinely spreads evenly across every feature rather than living on a few key ones, forcing zeros throws away real information.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Charging a flat per-item fee for every extra suitcase (so you drop half-empty bags to zero) versus charging by squared weight (which encourages splitting gear into many tiny bags).
- **What the analogy does NOT preserve:** A discrete per-suitcase fee is non-convex (`l0` counting), whereas `l1` is its tightest convex envelope—yielding exact zeros via corner geometry while keeping global optimality tractable.
- **Unfamiliar transfer puzzle:** A genomics team has 500 gene markers and only 40 patient samples, knowing ~5 genes drive a drug response. They fit an `l2`-regularized model and get 500 nonzero weights that fail to isolate the 5 genes. What convex change fixes this?
- **Same mechanism:** Both hit sample_support: switching from `l2` to `l1` regularization preserves convexity while using sharp-corner geometry to zero out irrelevant genes.

### Transfer Rubric

- **Strong:** Recommends switching from `l2` to `l1` (Lasso) regularization, explains the non-vanishing slope / diamond corner geometry producing exact zeros while staying convex, and warns about correlated features.
- **Partial:** Recommends `l1` regularization for sparsity without explaining why `l2` leaves tiny nonzero weights or why `l1` stays convex.
- **Misconception:** Thinks thresholding small `l2` weights after training is equivalent to solving the `l1` convex problem.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **l1-Norm Penalty / Lasso** | Summing absolute values of weights or residuals to induce exact zeros via sharp-corner convex geometry. |
| **Huber vs. l1 vs. l2 Penalty** | Choosing penalty shape to trade off outlier resistance (`l1`/Huber) against smooth small-error averaging (`l2`). |

### Evidence Boundaries

- **Boundaries:** When many predictor features are strongly correlated, `l1` may arbitrarily pick one representative from a correlated group; `l1` also shrinks nonzero amplitudes (bias) unless refit on the selected support.
- **Verification script:** `none`
- **Source spans:**
  - ch06_approximation_and_fitting.txt (Slides 197-199): Penalty function shape, residual histograms showing `l1` produces many exact-zero residuals while `l2` spreads them out, and Huber penalty.
  - ch06_approximation_and_fitting.txt (Slides 202, 227-228): Least-norm vs. sparse `l1` solutions and fitting a sparse inverse covariance matrix.
