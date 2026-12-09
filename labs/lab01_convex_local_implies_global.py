"""Zero-GPU Lab 01: Convex Local Implies Global (Boundary Constraint)."""
from __future__ import annotations

import math


def _gd_convex(x0: float, lr: float = 0.1, steps: int = 80) -> tuple[float, float]:
    # f(x) = 0.5 * (x - 2.5)^2 + 1.0 (strictly convex)
    x = x0
    for _ in range(steps):
        x -= lr * (x - 2.5)
    return x, 0.5 * (x - 2.5) ** 2 + 1.0


def _gd_nonconvex(x0: float, lr: float = 0.02, steps: int = 200) -> tuple[float, float]:
    # f(x) = 0.25 * x^4 - 0.5 * x^2 + 0.15 * x (two local minima: deeper at x~-1.07, shallower at x~+0.92)
    x = x0
    for _ in range(steps):
        grad = x ** 3 - x + 0.15
        x -= lr * grad
    return x, 0.25 * (x ** 4) - 0.5 * (x ** 2) + 0.15 * x


def simulate() -> dict:
    starts = [-2.0, -0.5, 0.5, 2.0]
    convex_vals = [_gd_convex(s)[1] for s in starts]
    nonconvex_vals = [_gd_nonconvex(s)[1] for s in starts]

    convex_spread = max(convex_vals) - min(convex_vals)
    nonconvex_spread = max(nonconvex_vals) - min(nonconvex_vals)

    assert convex_spread < 1e-6
    assert nonconvex_spread > 0.2

    return {
        "lab_id": "lab01_convex_local_implies_global",
        "topic": "Convex Local Implies Global",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "starts_tested": len(starts),
            "convex_global_min": round(min(convex_vals), 6),
            "convex_final_spread": round(convex_spread, 8),
            "nonconvex_best_min": round(min(nonconvex_vals), 4),
            "nonconvex_trapped_spread": round(nonconvex_spread, 4),
        },
        "takeaway": "All 4 distant starting points converge to the exact same global minimum on the convex bowl, whereas the non-convex landscape traps starts at different heights.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
