#!/usr/bin/env python3
"""Zero-GPU deterministic verification lab for Stanford EE364A Convex Optimization."""
from __future__ import annotations

import json
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results" / "summary.json"


def exp_convex_vs_nonconvex() -> dict:
    # Convex f(x) = (x - 2)^2 vs Non-convex g(x) = 0.1*(x-2)^2 + sin(3*x)
    def gd(grad_fn, x0, lr=0.05, steps=200):
        x = x0
        for _ in range(steps):
            x -= lr * grad_fn(x)
        return x

    starts = [-3.0, -1.0, 0.5, 2.5, 4.5]
    c_ends = [round(gd(lambda x: 2 * (x - 2.0), s), 3) for s in starts]
    nc_ends = [round(gd(lambda x: 0.2 * (x - 2.0) + 3 * math.cos(3 * x), s, lr=0.02, steps=400), 2) for s in starts]
    c_unique = len(set(round(v, 2) for v in c_ends))
    nc_unique = len(set(round(v, 1) for v in nc_ends))
    return {
        "id": "convex_vs_nonconvex",
        "title": "Experiment 1: Distinct Stopping Points From 5 Initializations",
        "limit": "boundary_constraint",
        "finding": f"From 5 spread starting points, the convex bowl converges to {c_unique} unique global minimum (x=2.0), while the non-convex ripple traps descent in {nc_unique} distinct local minima.",
        "chart_title": "Distinct Stopping Valleys Found Across 5 Starts (1 = unique global)",
        "bars": [
            {"label": "Convex bowl (x-2)^2", "value": c_unique, "display": f"{c_unique} unique minimum", "highlight": True},
            {"label": "Non-convex ripple", "value": nc_unique, "display": f"{nc_unique} trapped valleys", "highlight": False},
        ],
    }


def exp_duality_gap_kkt() -> dict:
    # Minimize 0.5*(x-3)^2 subject to x <= 1 (tight) and x >= -5 (slack)
    # Primal optimum x* = 1, p* = 2.0. Dual: g(lam1, lam2) = -0.5*(lam1-lam2)^2 + 3*(lam1-lam2) - lam1 - 5*lam2...
    # Exact dual for min 0.5(x-3)^2 s.t. x - 1 <= 0: L = 0.5(x-3)^2 + lam*(x-1) => x = 3 - lam => g(lam) = -0.5*lam^2 + 2*lam
    p_star = 0.5 * (1.0 - 3.0) ** 2
    g_sub = -0.5 * (0.5 ** 2) + 2.0 * 0.5  # lam = 0.5
    g_opt = -0.5 * (2.0 ** 2) + 2.0 * 2.0  # lam* = 2.0
    gap_sub = p_star - g_sub
    gap_opt = p_star - g_opt
    return {
        "id": "duality_gap_kkt",
        "title": "Experiment 2: Dual Lower Bound Closes Duality Gap to Zero at KKT Point",
        "limit": "information",
        "finding": f"Primal optimum is p*={p_star:.2f}. A suboptimal price (lambda=0.5) certifies gap={gap_sub:.3f}, while the KKT price (lambda*=2.0) hits g*={g_opt:.2f} with gap={gap_opt:.4f}.",
        "chart_title": "Primal Ceiling vs Dual Floor (gap = 0 proves exact optimality)",
        "bars": [
            {"label": "Primal optimal cost p*", "value": p_star, "display": f"p* = {p_star:.2f}", "highlight": True},
            {"label": "Dual floor at KKT lambda*=2", "value": g_opt, "display": f"g* = {g_opt:.2f} (gap 0.00)", "highlight": True},
            {"label": "Dual floor at lambda=0.5", "value": g_sub, "display": f"g = {g_sub:.2f} (gap {gap_sub:.2f})", "highlight": False},
        ],
    }


def exp_log_barrier_path() -> dict:
    # Minimize x subject to x >= 0 via log barrier: min t*x - log(x) => x*(t) = 1/t, exact duality gap = 1/t
    ts = [1, 10, 100, 1000]
    bars = []
    for t in ts:
        gap = 1.0 / t
        bars.append({
            "label": f"Barrier weight t = {t}",
            "value": gap,
            "display": f"x*(t) = gap = {gap:.4f}",
            "highlight": t == 1000,
        })
    return {
        "id": "log_barrier_path",
        "title": "Experiment 3: Log-Barrier Central Path Shrinks Gap Exactly as 1/t",
        "limit": "boundary_constraint",
        "finding": "Increasing the barrier weight t by 10x shrinks the smooth interior solution's distance to the hard boundary x=0 by exactly 10x (gap = m/t).",
        "chart_title": "Optimality Gap m/t Along the Central Path (lower is better)",
        "bars": bars,
    }


def main() -> int:
    results = {"experiments": [exp_convex_vs_nonconvex(), exp_duality_gap_kkt(), exp_log_barrier_path()]}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(results['experiments'])} EE364A lab results -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
