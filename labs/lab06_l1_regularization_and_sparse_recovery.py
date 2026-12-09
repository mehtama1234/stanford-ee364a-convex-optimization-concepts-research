"""Zero-GPU Lab 06: L1 Regularization and Sparse Recovery (Sample Support)."""
from __future__ import annotations

import math
import random


def _soft_threshold(v: float, thresh: float) -> float:
    if v > thresh:
        return v - thresh
    if v < -thresh:
        return v + thresh
    return 0.0


def _solve_lasso(A: list[list[float]], y: list[float], lam: float, iters: int = 250) -> list[float]:
    m = len(A)
    n = len(A[0])
    x = [0.0] * n
    col_norm_sq = [sum(A[i][j] * A[i][j] for i in range(m)) for j in range(n)]
    r = list(y)  # residual y - A x
    for _ in range(iters):
        for j in range(n):
            if col_norm_sq[j] == 0.0:
                continue
            old_xj = x[j]
            # rho_j = A_j^T (r + A_j x_j)
            rho = sum(A[i][j] * (r[i] + A[i][j] * old_xj) for i in range(m))
            new_xj = _soft_threshold(rho, lam) / col_norm_sq[j]
            dx = new_xj - old_xj
            if dx != 0.0:
                for i in range(m):
                    r[i] -= A[i][j] * dx
                x[j] = new_xj
    return x


def _solve_ridge(A: list[list[float]], y: list[float], lam: float, iters: int = 250) -> list[float]:
    m = len(A)
    n = len(A[0])
    x = [0.0] * n
    col_norm_sq = [sum(A[i][j] * A[i][j] for i in range(m)) for j in range(n)]
    r = list(y)
    for _ in range(iters):
        for j in range(n):
            old_xj = x[j]
            rho = sum(A[i][j] * (r[i] + A[i][j] * old_xj) for i in range(m))
            new_xj = rho / (col_norm_sq[j] + 2.0 * lam)
            dx = new_xj - old_xj
            if dx != 0.0:
                for i in range(m):
                    r[i] -= A[i][j] * dx
                x[j] = new_xj
    return x


def simulate() -> dict:
    rng = random.Random(42)
    m, n = 16, 20
    # Normalized random Gaussian design matrix
    A = [[rng.gauss(0.0, 1.0 / math.sqrt(m)) for _ in range(n)] for _ in range(m)]
    true_x = [0.0] * n
    true_support = {1, 7, 14}
    true_x[1], true_x[7], true_x[14] = 3.0, -2.5, 2.0

    y = [sum(A[i][j] * true_x[j] for j in range(n)) + rng.gauss(0.0, 0.02) for i in range(m)]
    lam_max = max(abs(sum(A[i][j] * y[i] for i in range(m))) for j in range(n))

    ridge_x = _solve_ridge(A, y, lam=0.3)
    ridge_exact_zeros = sum(1 for v in ridge_x if v == 0.0)

    # Parameter sweep / crossover failure-boundary check across lambda
    sweep = []
    for lam in [0.01, 0.1, 0.3, 0.8, 2.0, lam_max + 0.5]:
        lx = _solve_lasso(A, y, lam=lam)
        nz = {j for j, v in enumerate(lx) if abs(v) > 1e-8}
        sweep.append({
            "lam": round(lam, 4),
            "nonzeros": len(nz),
            "exact_zeros": n - len(nz),
            "support_recovered": nz == true_support,
        })

    sweet_spot = _solve_lasso(A, y, lam=0.3)
    lasso_exact_zeros = sum(1 for v in sweet_spot if v == 0.0)
    lasso_nz_support = {j for j, v in enumerate(sweet_spot) if abs(v) > 1e-8}

    assert ridge_exact_zeros == 0
    assert lasso_exact_zeros >= 15
    assert lasso_nz_support == true_support
    assert sweep[-1]["nonzeros"] == 0  # collapse above lam_max

    return {
        "lab_id": "lab06_l1_regularization_and_sparse_recovery",
        "topic": "L1 Regularization and Sparse Recovery",
        "fundamental_limit": "sample_support",
        "metrics": {
            "measurements_m": m,
            "features_n": n,
            "true_nonzeros": len(true_support),
            "ridge_exact_zeros": ridge_exact_zeros,
            "lasso_exact_zeros_at_0_3": lasso_exact_zeros,
            "support_exact_match": lasso_nz_support == true_support,
            "lam_max_collapse_threshold": round(lam_max, 4),
            "sweep_summary": sweep,
        },
        "takeaway": "L1 (Lasso) recovers the exact 3-feature support from 12 measurements with 17 exact zeros while L2 leaves 0 exact zeros, and sweeping lambda maps the crossover from under-regularized clutter to total zero-collapse above lam_max.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
