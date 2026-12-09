"""Zero-GPU Lab 03: KKT & Complementary Slackness (Boundary Constraint)."""
from __future__ import annotations


def simulate() -> dict:
    # Minimize 0.5 * ((x1 - 5)^2 + (x2 - 5)^2)
    # subject to:
    #   c1 (oven): x1 + x2 <= 6   -> active at (3, 3), slack = 0, lambda1 = 2.0
    #   c2 (warehouse): x1 <= 8   -> slack at (3, 3) = 5.0, lambda2 = 0.0
    def solve_qp(oven_cap: float, warehouse_cap: float) -> tuple[float, float, float]:
        # Unconstrained minimum is (5, 5). If oven_cap < 10, oven binds: x1 = x2 = oven_cap/2 (as long as x1 <= warehouse_cap)
        x1 = min(warehouse_cap, oven_cap / 2.0)
        x2 = min(5.0, oven_cap - x1)
        cost = 0.5 * ((x1 - 5.0) ** 2 + (x2 - 5.0) ** 2)
        return cost, oven_cap - (x1 + x2), warehouse_cap - x1

    base_cost, oven_slack, wh_slack = solve_qp(6.0, 8.0)
    cost_plus_wh, _, _ = solve_qp(6.0, 9.0)
    cost_plus_oven, _, _ = solve_qp(7.0, 8.0)

    # KKT multipliers at (3, 3): grad f0 = (-2, -2); grad c1 = (1, 1); grad c2 = (1, 0)
    # Stationarity: (-2, -2) + lam1*(1, 1) + lam2*(1, 0) = (0, 0) => lam1 = 2.0, lam2 = 0.0
    lam_oven = 2.0
    lam_wh = 0.0

    assert abs(lam_oven * oven_slack) < 1e-12
    assert abs(lam_wh * wh_slack) < 1e-12
    assert abs(cost_plus_wh - base_cost) < 1e-12
    assert cost_plus_oven < base_cost

    return {
        "lab_id": "lab03_kkt_complementary_slackness",
        "topic": "KKT & Complementary Slackness",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "base_cost": round(base_cost, 4),
            "oven_slack": round(oven_slack, 4),
            "oven_shadow_price": lam_oven,
            "warehouse_slack": round(wh_slack, 4),
            "warehouse_shadow_price": lam_wh,
            "cost_change_if_warehouse_plus1": round(cost_plus_wh - base_cost, 6),
            "cost_change_if_oven_plus1": round(cost_plus_oven - base_cost, 4),
        },
        "takeaway": "Relaxing the slack warehouse constraint yields zero cost reduction (lambda=0), while relaxing the active oven constraint lowers cost.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
