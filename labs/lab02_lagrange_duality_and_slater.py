"""Zero-GPU Lab 02: Lagrange Duality & Slater's Condition (Information)."""
from __future__ import annotations


def simulate() -> dict:
    # Primal: minimize 0.5*(x1^2 + x2^2) subject to x1 + x2 >= 4 (i.e. 4 - x1 - x2 <= 0)
    # Dual: maximize g(lam) = -lam^2 + 4*lam for lam >= 0; optimal lam* = 2, d* = 4.0, x* = (2, 2), p* = 4.0
    # Track feasible primal x(t) = (2 + 1/(t+1), 2 + 1/(t+1)) and dual lam(t) = 2 - 1/(t+1)
    gaps = []
    primal_vals = []
    dual_vals = []
    for k in [1, 2, 5, 10, 50, 100]:
        delta = 1.0 / (k * k)
        x1 = 2.0 + delta
        x2 = 2.0 + delta
        p_val = 0.5 * (x1 * x1 + x2 * x2)
        lam = max(0.0, 2.0 - delta)
        d_val = -lam * lam + 4.0 * lam
        primal_vals.append(p_val)
        dual_vals.append(d_val)
        gaps.append(p_val - d_val)

    final_gap = gaps[-1]
    assert all(g >= 0.0 for g in gaps)
    assert final_gap < 1e-3

    return {
        "lab_id": "lab02_lagrange_duality_and_slater",
        "topic": "Lagrange Duality & Slater's Condition",
        "fundamental_limit": "information",
        "metrics": {
            "initial_primal_upper": round(primal_vals[0], 4),
            "initial_dual_lower": round(dual_vals[0], 4),
            "initial_duality_gap": round(gaps[0], 4),
            "final_primal_upper": round(primal_vals[-1], 6),
            "final_dual_lower": round(dual_vals[-1], 6),
            "final_duality_gap": round(final_gap, 8),
        },
        "takeaway": "Primal feasibility provides an upper ceiling and dual prices provide a lower floor; under Slater's condition their gap closes to zero.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
