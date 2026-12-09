"""Zero-GPU Lab 04: Log-Barrier Interior-Point Method (Boundary Constraint)."""
from __future__ import annotations

import math


def simulate() -> dict:
    # Minimize f0(x) = 0.5 * (x + 1)^2 subject to x >= 0 (i.e. -x <= 0, m = 1 inequality)
    # Exact constrained optimum: x* = 0, p* = 0.5
    # Barrier objective: phi_t(x) = t * 0.5 * (x + 1)^2 - log(x)
    # Exact central path: t*(x + 1) - 1/x = 0 => t*x^2 + t*x - 1 = 0
    x = 1.0  # strictly feasible interior start
    t = 1.0
    mu = 4.0
    m = 1.0
    outer_steps = 0
    newton_iters = 0

    for _ in range(8):
        outer_steps += 1
        for _ in range(12):
            grad = t * (x + 1.0) - 1.0 / x
            hess = t + 1.0 / (x * x)
            step = -grad / hess
            if abs(grad) < 1e-10:
                break
            # Backtracking line search to stay strictly feasible (x > 0)
            alpha = 1.0
            while x + alpha * step <= 0.0:
                alpha *= 0.5
            cur_val = t * 0.5 * (x + 1.0) ** 2 - math.log(x)
            while t * 0.5 * (x + alpha * step + 1.0) ** 2 - math.log(x + alpha * step) > cur_val + 0.1 * alpha * grad * step:
                alpha *= 0.5
            x += alpha * step
            newton_iters += 1
        t *= mu

    final_t = t / mu
    certified_gap = m / final_t
    true_suboptimality = 0.5 * (x + 1.0) ** 2 - 0.5

    assert true_suboptimality <= certified_gap + 1e-9

    return {
        "lab_id": "lab04_log_barrier_interior_point",
        "topic": "Log-Barrier Interior-Point Method",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "outer_steps": outer_steps,
            "total_newton_iters": newton_iters,
            "final_x": round(x, 6),
            "certified_gap_m_over_t": round(certified_gap, 6),
            "true_suboptimality": round(true_suboptimality, 6),
        },
        "takeaway": "Following the smooth central path with a shrinking log barrier reaches the boundary optimum with exact certified gap m/t.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
