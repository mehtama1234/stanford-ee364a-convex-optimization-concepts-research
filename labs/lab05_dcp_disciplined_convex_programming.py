"""Zero-GPU Lab 05: Disciplined Convex Programming Curvature Rules (Information)."""
from __future__ import annotations


def _dcp_eval(expr: tuple) -> tuple[str, str]:
    """Return (curvature, monotonicity_or_sign) for a tiny DCP expression tree.

    Curvature in {'affine', 'convex', 'concave', 'unknown'}.
    """
    op = expr[0]
    if op == "var":
        return ("affine", "nonneg")  # variable on x > 0 domain
    if op == "square":
        c, sign = _dcp_eval(expr[1])
        if c == "affine":
            return ("convex", "nondecreasing_on_nonneg")
        if c == "convex" and sign == "nonneg":
            return ("convex", "nondecreasing")
        return ("unknown", "unknown")
    if op == "sqrt":
        c, _ = _dcp_eval(expr[1])
        if c in ("affine", "concave"):
            return ("concave", "nondecreasing")
        return ("unknown", "unknown")
    if op == "norm2":
        args = expr[1:]
        if all(_dcp_eval(a)[0] == "affine" for a in args):
            return ("convex", "nonneg")
        return ("unknown", "unknown")
    if op == "add":
        c1, _ = _dcp_eval(expr[1])
        c2, _ = _dcp_eval(expr[2])
        if c1 == "unknown" or c2 == "unknown":
            return ("unknown", "unknown")
        if c1 == "affine":
            return (c2, "mixed")
        if c2 == "affine":
            return (c1, "mixed")
        if c1 == c2:
            return (c1, "mixed")
        return ("unknown", "unknown")
    if op == "scale":
        alpha, sub = expr[1], expr[2]
        c, sign = _dcp_eval(sub)
        if alpha == 0.0:
            return ("affine", "zero")
        if alpha > 0.0:
            return (c, sign)
        if c == "convex":
            return ("concave", sign)
        if c == "concave":
            return ("convex", sign)
        return (c, sign)
    return ("unknown", "unknown")


def simulate() -> dict:
    x = ("var", "x")
    y = ("var", "y")

    # 1. Unrewritten Euclidean norm: sqrt(square(x) + square(y)) -> concave(convex) -> unknown
    unrewritten = ("sqrt", ("add", ("square", x), ("square", y)))
    unrewritten_curv, _ = _dcp_eval(unrewritten)

    # 2. Approved rewrite: norm2(x, y) -> convex
    rewritten = ("norm2", x, y)
    rewritten_curv, _ = _dcp_eval(rewritten)

    # 3. Parameter sweep / crossover failure-boundary check:
    # f_c(x) = x^2 + c * sqrt(x) on x >= 1.
    # For c <= 0: -sqrt(x) is convex, so DCP certifies 'convex'.
    # For c > 0: +sqrt(x) is concave, so DCP rejects ('unknown') at c > 0,
    # even though f_c''(x) = 2 - 0.25 * c * x^(-3/2) > 0 on x >= 1 for c < 8!
    sweep = []
    for c in [-2.0, -0.5, 0.0, 0.5, 2.0, 10.0]:
        tree = ("add", ("square", x), ("scale", c, ("sqrt", x)))
        curv, _ = _dcp_eval(tree)
        second_deriv_at_1 = 2.0 - 0.25 * c
        sweep.append({
            "c": c,
            "dcp_curvature": curv,
            "dcp_accepted": curv in ("convex", "affine"),
            "mathematically_convex_at_x1": second_deriv_at_1 > 0.0,
        })

    assert unrewritten_curv == "unknown"
    assert rewritten_curv == "convex"
    assert sweep[2]["dcp_accepted"] is True   # c = 0.0 accepted
    assert sweep[3]["dcp_accepted"] is False  # c = 0.5 rejected by DCP
    assert sweep[3]["mathematically_convex_at_x1"] is True  # yet mathematically convex!

    return {
        "lab_id": "lab05_dcp_disciplined_convex_programming",
        "topic": "Disciplined Convex Programming (DCP)",
        "fundamental_limit": "information",
        "metrics": {
            "unrewritten_sqrt_sum_squares": unrewritten_curv,
            "rewritten_norm2": rewritten_curv,
            "crossover_c_threshold": 0.0,
            "false_negative_at_c_0_5": True,
            "sweep_summary": [
                {"c": row["c"], "dcp": row["dcp_curvature"], "true_convex_x1": row["mathematically_convex_at_x1"]}
                for row in sweep
            ],
        },
        "takeaway": "DCP rejects sqrt(x^2 + y^2) as unknown curvature while certifying norm2(x, y), and the c-sweep pinpoints c > 0 as the exact sufficient-not-necessary boundary.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
