"""Zero-GPU Lab 08: Separating Hyperplane Geometry (Boundary Constraint)."""
from __future__ import annotations

import math


def _check_disk_separation(d: float, radius: float = 1.0) -> dict:
    # Disk A centered at (0, 0), Disk B centered at (d, 0), each of radius 1.0
    # Candidate separating normal a = (1, 0), threshold b = d / 2
    max_a = radius
    min_b = d - radius
    margin = (min_b - max_a) / 2.0
    return {
        "center_distance": d,
        "strictly_separable": min_b > max_a,
        "touching_only": abs(min_b - max_a) < 1e-12,
        "margin": round(margin, 4),
    }


def _best_linear_separation_nonconvex() -> dict:
    # Disjoint non-convex C-shape around origin (radius 2.0, angles 30..330 deg) vs origin (0, 0)
    c_points = [
        (2.0 * math.cos(math.radians(deg)), 2.0 * math.sin(math.radians(deg)))
        for deg in range(30, 331, 15)
    ]
    # Test 360 candidate unit normal angles; origin is at 0, so a^T x_origin = 0.
    # For separation, all C-points must have a^T p > 0 or all a^T p < 0.
    found_separator = False
    for deg in range(360):
        th = math.radians(deg)
        ax, ay = math.cos(th), math.sin(th)
        dots = [ax * px + ay * py for px, py in c_points]
        if min(dots) > 0.0 or max(dots) < 0.0:
            found_separator = True
            break
    return {
        "min_distance_to_origin": 2.0,
        "linearly_separable": found_separator,
    }


def simulate() -> dict:
    # Parameter sweep / crossover failure-boundary check across disk center distance d
    sweep = [_check_disk_separation(d) for d in [3.0, 2.2, 2.0, 1.5]]
    nonconvex_case = _best_linear_separation_nonconvex()

    assert sweep[0]["strictly_separable"] is True
    assert sweep[2]["touching_only"] is True
    assert sweep[3]["strictly_separable"] is False
    assert sweep[3]["margin"] < 0.0
    assert nonconvex_case["linearly_separable"] is False

    return {
        "lab_id": "lab08_separating_hyperplane_geometry",
        "topic": "Separating Hyperplane Geometry",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "strict_margin_at_d_3_0": sweep[0]["margin"],
            "crossover_touch_distance": 2.0,
            "overlap_margin_at_d_1_5": sweep[3]["margin"],
            "nonconvex_c_shape_min_dist": nonconvex_case["min_distance_to_origin"],
            "nonconvex_c_shape_separable": nonconvex_case["linearly_separable"],
            "sweep_summary": sweep,
        },
        "takeaway": "Disjoint unit disks admit a strict separating hyperplane for d > 2.0, touch at d = 2.0, and overlap for d < 2.0, whereas a disjoint non-convex C-shape wrapping the origin has zero linear separators.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
