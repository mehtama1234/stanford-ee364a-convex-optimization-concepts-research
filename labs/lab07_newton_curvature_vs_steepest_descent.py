"""Zero-GPU Lab 07: Newton Curvature vs. Steepest Descent (Waiting or Movement)."""
from __future__ import annotations


def _f(x: float, y: float, kappa: float) -> float:
    return 0.5 * (x * x + kappa * y * y) + 0.05 * (x ** 4 + y ** 4)


def _grad(x: float, y: float, kappa: float) -> tuple[float, float]:
    return (x + 0.2 * (x ** 3), kappa * y + 0.2 * (y ** 3))


def _hess(x: float, y: float, kappa: float) -> tuple[float, float]:
    # Diagonal Hessian for separable strongly convex objective
    return (1.0 + 0.6 * x * x, kappa + 0.6 * y * y)


def _run_gd(kappa: float, max_steps: int = 500, tol: float = 1e-8) -> tuple[int, float]:
    x, y = 2.0, 2.0
    for step in range(1, max_steps + 1):
        gx, gy = _grad(x, y, kappa)
        val = _f(x, y, kappa)
        if val < tol:
            return step - 1, val
        # Backtracking line search
        t = 1.0
        g2 = gx * gx + gy * gy
        while _f(x - t * gx, y - t * gy, kappa) > val - 0.25 * t * g2:
            t *= 0.5
        x -= t * gx
        y -= t * gy
    return max_steps, _f(x, y, kappa)


def _run_newton(kappa: float, max_steps: int = 50, tol: float = 1e-8) -> tuple[int, float]:
    x, y = 2.0, 2.0
    for step in range(1, max_steps + 1):
        val = _f(x, y, kappa)
        if val < tol:
            return step - 1, val
        gx, gy = _grad(x, y, kappa)
        hxx, hyy = _hess(x, y, kappa)
        dx, dy = -gx / hxx, -gy / hyy
        lam2 = -(gx * dx + gy * dy)
        t = 1.0
        while _f(x + t * dx, y + t * dy, kappa) > val - 0.25 * t * lam2:
            t *= 0.5
        x += t * dx
        y += t * dy
    return max_steps, _f(x, y, kappa)


def simulate() -> dict:
    # Parameter sweep / crossover failure-boundary check across condition number kappa
    sweep = []
    for kappa in [1.0, 10.0, 100.0, 5000.0]:
        gd_steps, gd_val = _run_gd(kappa, max_steps=500)
        nt_steps, nt_val = _run_newton(kappa, max_steps=50)
        sweep.append({
            "kappa": kappa,
            "gd_steps": gd_steps,
            "gd_converged_in_500": gd_val < 1e-8,
            "newton_steps": nt_steps,
            "newton_converged": nt_val < 1e-8,
        })

    assert sweep[0]["gd_steps"] <= 15
    assert sweep[3]["gd_converged_in_500"] is False  # GD stalls at kappa=5000
    assert all(row["newton_converged"] and row["newton_steps"] <= 8 for row in sweep)

    return {
        "lab_id": "lab07_newton_curvature_vs_steepest_descent",
        "topic": "Newton Curvature vs. Steepest Descent",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "gd_steps_kappa_1": sweep[0]["gd_steps"],
            "gd_steps_kappa_100": sweep[2]["gd_steps"],
            "gd_stalled_at_kappa_5000": not sweep[3]["gd_converged_in_500"],
            "newton_max_steps_across_all_kappa": max(r["newton_steps"] for r in sweep),
            "sweep_summary": sweep,
        },
        "takeaway": "Steepest descent stalls past the 500-step budget at condition number 5000, while curvature-preconditioned Newton finishes in <= 8 steps across every condition number.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
