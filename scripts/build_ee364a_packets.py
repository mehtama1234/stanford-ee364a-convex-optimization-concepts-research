#!/usr/bin/env python3
"""Build, validate, render, audit, and index 6 source-pinned Why-Ladder + MML packets for Stanford EE364A."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "analysis" / "why-ladder"


def sha256_file(rel: str) -> str:
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


PACKETS = [
    {
        "slug": "convex-sets-separating-hyperplanes",
        "title": "Convex Sets & Separating Hyperplanes",
        "source": "raw-material/sets.txt",
        "why_ladder": {
            "what_changed": "Restrict feasible regions to convex sets (closed under line segments between any two points) so disjoint feasible and target regions can always be separated by a flat hyperplane.",
            "why_it_helps": "Line-segment closure rules out hidden pockets or caves in the feasible set, guaranteeing a linear separating certificate whenever a point lies outside a closed convex set.",
            "why_that_matters": "Turns feasibility and infeasibility checks into clean geometric boundary_constraint certificates instead of exhaustive non-convex search.",
            "fundamental_limit": "boundary_constraint",
            "simple_picture": "Two solid round boulders that do not touch can always have a flat cardboard sheet slid cleanly between them; two interlocking C-shaped hooks cannot.",
            "disproof_test": "If two disjoint non-convex interlocking sets could always be separated by a single flat plane, convexity would not be required for separation."
        },
        "mml": {
            "question_and_purpose": "Why can you always slide a flat wall between two non-overlapping convex shapes, and why does that fail when shapes have dents?",
            "everyday_words": ["shape", "wall", "line", "dent", "split"],
            "layer_1_plain_answer": "A convex shape has no inward dents: the straight line joining any two points inside it stays inside it. Because there are no pockets to wrap around another object, any two non-touching convex shapes can be split by one flat wall. Once a shape has a deep dent, another shape can nest inside the pocket where no flat wall fits.",
            "answer_changing_condition": "If two convex shapes touch or overlap at even one shared point, no strict gap remains for a separating wall.",
            "familiar_situation": "A straight wooden ruler can separate two apples resting on a table, but cannot separate a key sitting inside a C-shaped cup handle.",
            "what_analogy_does_not_preserve": "Physical apples live in three dimensions, whereas optimization feasible sets live in thousands of dimensions where the flat wall is a linear vector inequality.",
            "transfer": {
                "unfamiliar_puzzle": "A drone planner needs a fast yes/no certificate proving its safe flight zone does not intersect a no-fly zone. Why does modeling both zones as convex polygons allow a single linear check?",
                "same_mechanism_note": "Disjoint convex polygons always admit a separating hyperplane, giving a direct linear infeasibility/safety certificate without checking every boundary curve."
            },
            "rubric": {
                "strong": "Connects convexity (no dents/pockets) to the separating hyperplane theorem, showing one linear inequality certifies separation.",
                "partial": "Says convex polygons are simpler shapes, without naming separating hyperplanes or explaining why dents break linear separation.",
                "misconception": "Assumes any two non-overlapping shapes can be separated by a straight line if you rotate it carefully."
            },
            "precise_terms": [
                {"term": "Convex Set", "plain_meaning": "A shape with no inward dents so the straight line between any two points stays inside."},
                {"term": "Separating Hyperplane Theorem", "plain_meaning": "The guarantee that a flat linear wall splits any two non-overlapping convex shapes."}
            ],
            "evidence": {
                "source_spans": ["raw-material/sets.txt (Convex sets, cones, polyhedra, separating and supporting hyperplanes)"],
                "evidence_boundaries": "Boyd EE364A sets slides prove separation for disjoint convex sets; strict separation requires closedness and compactness/boundedness conditions.",
                "verification_script": "none"
            }
        }
    },
    {
        "slug": "convex-functions-jensen-inequality",
        "title": "Convex Functions, Epigraphs & Jensen's Inequality",
        "source": "raw-material/functions.txt",
        "why_ladder": {
            "what_changed": "Characterize functions by upward-curving bowl geometry (convex epigraph, nonnegative second derivative) so every tangent line sits globally below the function and f(E[X]) <= E[f(X)].",
            "why_it_helps": "A global tangent lower bound turns local slope information into global bounds on the entire domain, and Jensen's inequality bounds averages of nonlinear costs from above or below.",
            "why_that_matters": "Provides exact global information from a single local derivative, eliminating blind guesses about distant hills or valleys.",
            "fundamental_limit": "information",
            "simple_picture": "Resting a flat yardstick against the bottom of a smooth soup bowl touches at one point and stays below the entire bowl everywhere else.",
            "disproof_test": "If a downward-curving or wavy function kept every tangent line globally below its graph everywhere, convexity would not be required for global tangent lower bounds."
        },
        "mml": {
            "question_and_purpose": "How can measuring the slope at just one spot tell you a hard floor for the entire cost curve everywhere?",
            "everyday_words": ["bowl", "slope", "floor", "line", "local"],
            "layer_1_plain_answer": "On a smooth bowl-shaped curve that always bends upward, a straight line matching the local slope at one point never rises above the curve anywhere else. That single tangent line acts as a guaranteed global floor. Likewise, the cost at the average input never exceeds the average of the separate costs.",
            "answer_changing_condition": "If the curve bends downward anywhere, a local tangent line can cross above the curve farther away and ceases to be a global floor.",
            "familiar_situation": "Walking inside a smooth valley with no hills, if the ground is flat right under your boots, you already know you are at the lowest point in the whole valley.",
            "what_analogy_does_not_preserve": "Real terrain has rocks and ridges, whereas mathematical convexity holds across all directions simultaneously in high-dimensional spaces.",
            "transfer": {
                "unfamiliar_puzzle": "A battery cost function rises quadratically with charging power. Why does charging at a steady average power always cost less than swinging between zero and double power?",
                "same_mechanism_note": "Because quadratic cost is convex, Jensen's inequality guarantees f(average power) <= average of f(power), so steady charging strictly lowers total cost."
            },
            "rubric": {
                "strong": "Applies convexity and Jensen's inequality (f(E[x]) <= E[f(x)]) to prove steady average power beats oscillating power.",
                "partial": "Notes that high power peaks are expensive, without connecting it to upward curvature / Jensen's inequality.",
                "misconception": "Claims average power and oscillating power have identical cost because their average power is the same."
            },
            "precise_terms": [
                {"term": "First-Order Convexity Condition", "plain_meaning": "The local slope line at any point stays globally below the entire bowl-shaped curve."},
                {"term": "Jensen's Inequality", "plain_meaning": "The rule that a convex bowl's value at the average input is at most the average of its values."}
            ],
            "evidence": {
                "source_spans": ["raw-material/functions.txt (First-order and second-order conditions, epigraph, Jensen's inequality, operations preserving convexity)"],
                "evidence_boundaries": "Boyd EE364A functions slides establish exact global lower bounds for convex functions; non-convex objectives lose global tangent guarantees.",
                "verification_script": "none"
            }
        }
    },
    {
        "slug": "convex-local-equals-global-optimality",
        "title": "Convex Optimization Problems: Why Every Local Minimum Is Global",
        "source": "raw-material/problems.txt",
        "why_ladder": {
            "what_changed": "Formulate problems in standard convex form (convex objective, convex inequality constraints, affine equality constraints) rather than arbitrary nonlinear programs.",
            "why_it_helps": "Combining a convex objective with a convex feasible set ensures that if any better feasible point existed anywhere, moving partway along the straight segment toward it would strictly decrease the objective right next to the current point.",
            "why_that_matters": "Removes the boundary_constraint of local-minimum traps that stall non-convex search and force expensive multi-start heuristics.",
            "fundamental_limit": "boundary_constraint",
            "simple_picture": "Rolling a marble inside one smooth bowl always ends at the single lowest point, whereas rolling it over a mountain range traps it in whichever small hollow it hits first.",
            "disproof_test": "If a standard convex problem with convex objective and convex feasible set had a strict local minimum higher than another feasible point, the local-equals-global theorem would be refuted."
        },
        "mml": {
            "question_and_purpose": "Why can a convex solver stop with total confidence once it finds one local low point, while a deep neural network can get stuck forever?",
            "everyday_words": ["bowl", "trap", "path", "lowest", "stop"],
            "layer_1_plain_answer": "In a convex problem, the cost curves upward like one bowl and the allowed region has a straight path between any two valid spots. If a lower spot existed far away, stepping slightly along that straight path would go downhill right now. So once no nearby step goes downhill, you have found the single lowest point with no trap left.",
            "answer_changing_condition": "If even one equality constraint curves nonlinearly, the allowed region loses straight paths and false local traps reappear.",
            "familiar_situation": "Hiking down a single giant crater, once every direction around your feet slopes upward, you know for sure you reached the crater floor.",
            "what_analogy_does_not_preserve": "A crater has one unique bottom point, whereas a flat-bottomed convex bowl can have a whole connected set of tied optimal points.",
            "transfer": {
                "unfamiliar_puzzle": "A portfolio team replaces a curved variance equality constraint with a convex less-than-or-equal risk cap. Why does this single change eliminate random seed dependence in their solver?",
                "same_mechanism_note": "A curved equality constraint makes the feasible set non-convex (creating local traps), whereas an inequality cap on a convex function restores a convex feasible set where every local optimum is global."
            },
            "rubric": {
                "strong": "Explains that nonlinear equality constraints break convexity of the feasible set, while relaxing to a convex inequality restores convexity so local optimality guarantees global optimality.",
                "partial": "Notes that inequality constraints are easier for solvers, without explaining the straight-line feasible-set geometry.",
                "misconception": "Assumes running more random restarts fixes non-convexity with the same mathematical certainty as convex reformulation."
            },
            "precise_terms": [
                {"term": "Standard Convex Problem", "plain_meaning": "Minimizing an upward-curving bowl over a dent-free allowed region with only flat equality rules."},
                {"term": "Global Optimality Certificate", "plain_meaning": "The mathematical proof that no lower spot exists anywhere once local downhill steps vanish."}
            ],
            "evidence": {
                "source_spans": ["raw-material/problems.txt (Standard form convex optimization, local=global optimality proof, LP/QP/SOCP/SDP hierarchy)"],
                "evidence_boundaries": "Boyd EE364A problems slides prove local=global optimality for convex programs; reformulating a real problem into convex form is often the hardest modeling step.",
                "verification_script": "none"
            }
        }
    },
    {
        "slug": "lagrange-duality-slater-bounds",
        "title": "Lagrange Duality, Weak Bounds & Strong Duality (Slater's Condition)",
        "source": "raw-material/duality.txt",
        "why_ladder": {
            "what_changed": "Convert hard constraints into weighted price penalties (the Lagrangian) and maximize the resulting concave dual function g(lambda, nu) to obtain certified lower bounds d* <= p*.",
            "why_it_helps": "Even for non-convex problems, the dual problem is always concave and gives a rigorous stopping certificate (duality gap p - d <= epsilon); under convexity and Slater's strict-interior condition, the gap vanishes (d* = p*).",
            "why_that_matters": "Removes the information uncertainty of not knowing how close a current feasible solution is to the unknown true optimum.",
            "fundamental_limit": "information",
            "simple_picture": "Knowing your current route takes 42 minutes while a proven straight-line speed limit proves no route can beat 40 minutes tells you you are within 2 minutes of perfection.",
            "disproof_test": "If a dual feasible price vector produced a dual value strictly greater than a primal feasible objective (d > p), weak duality would be violated."
        },
        "mml": {
            "question_and_purpose": "How can an optimizer prove it is within 1% of the best possible answer without ever knowing the exact best answer in advance?",
            "everyday_words": ["price", "floor", "gap", "prove", "stop"],
            "layer_1_plain_answer": "Instead of enforcing hard rules strictly, you charge a price for breaking each rule and find the cheapest score under those prices. That priced score always creates a guaranteed floor below the true best answer. As the gap between your real plan and that floor shrinks to nearly zero, you can prove you are close enough to stop.",
            "answer_changing_condition": "In non-convex problems, a permanent gap can remain between the best floor and the true answer, so the floor alone cannot close to zero.",
            "familiar_situation": "A house buyer knows the cheapest listing is $300k and raw land plus lumber costs at least $295k, proving no hidden listing can beat $300k by more than $5k.",
            "what_analogy_does_not_preserve": "Lumber prices are fixed market numbers, whereas dual multipliers are optimized mathematically to push the lower floor as high as possible.",
            "transfer": {
                "unfamiliar_puzzle": "A cloud scheduler finds a feasible job assignment costing $10,200 and computes a Lagrange dual price vector with dual value $10,150. Why can the engineer stop searching immediately?",
                "same_mechanism_note": "By weak duality, no feasible schedule anywhere can cost less than $10,150; the duality gap proves the $10,200 schedule is within $50 (<0.5%) of global optimality."
            },
            "rubric": {
                "strong": "Invokes weak duality (d* <= p*) and computes the $50 duality gap certifying the current feasible schedule is within 0.5% of global optimum.",
                "partial": "Recognizes $10,150 is close to $10,200, without explaining why the dual value is a mathematical lower bound on all feasible schedules.",
                "misconception": "Assumes $10,150 is just a heuristic estimate that a better feasible schedule might still beat."
            },
            "precise_terms": [
                {"term": "Weak & Strong Duality (Slater's Condition)", "plain_meaning": "The priced floor always sits below the best answer, and meets it exactly for convex problems with a strict interior point."},
                {"term": "Duality Gap (p - d)", "plain_meaning": "The certified maximum distance between your current feasible plan and the unknown global optimum."}
            ],
            "evidence": {
                "source_spans": ["raw-material/duality.txt (Lagrangian, dual function concavity, weak duality d*<=p*, strong duality & Slater's condition, sensitivity/shadow prices)"],
                "evidence_boundaries": "Boyd EE364A duality slides prove weak duality for all problems and strong duality for convex problems satisfying Slater's condition; degenerate convex problems without interior points can fail strong duality.",
                "verification_script": "none"
            }
        }
    },
    {
        "slug": "kkt-conditions-complementary-slackness",
        "title": "KKT Optimality Conditions & Complementary Slackness",
        "source": "raw-material/duality.txt",
        "why_ladder": {
            "what_changed": "Characterize constrained optima through four joint KKT conditions: primal feasibility, dual feasibility, complementary slackness (lambda_i * f_i(x*) = 0), and zero Lagrangian gradient.",
            "why_it_helps": "Complementary slackness immediately forces the shadow price of every non-binding constraint to zero, isolating the exact active constraints that govern the optimum and enabling closed-form solutions like water-filling.",
            "why_that_matters": "Turns constrained search into an exact algebraic balance of forces across active boundary_constraint walls.",
            "fundamental_limit": "boundary_constraint",
            "simple_picture": "A marble resting inside a fenced yard feels pushback only from the fence posts it actually touches; distant fences it does not touch exert zero force on it.",
            "disproof_test": "If an optimal solution to a smooth convex problem with strong duality had a strictly positive shadow price on a slack constraint with leftover room, complementary slackness would be violated."
        },
        "mml": {
            "question_and_purpose": "At the best constrained solution, which rules actually carry a price and which rules have zero effect?",
            "everyday_words": ["wall", "touch", "price", "push", "slack"],
            "layer_1_plain_answer": "At the best solution, the downhill pull of your goal must be balanced exactly by the pushback from the constraint walls you touch. Any rule with leftover slack is not being touched, so its price must be zero. Only tight walls that touch the solution carry a positive price and shape the final answer.",
            "answer_changing_condition": "If a problem is non-convex, balancing local push and pull at a wall can still happen at a false local pocket instead of the true global optimum.",
            "familiar_situation": "When packing a suitcase under a 50-pound airline weight limit, if your bag weighs 41 pounds, paying to raise the weight limit to 55 pounds buys you zero extra value.",
            "what_analogy_does_not_preserve": "A suitcase has discrete items you pack one by one, whereas smooth KKT conditions describe continuous marginal sensitivity around tight constraints.",
            "transfer": {
                "unfamiliar_puzzle": "A factory optimizes production subject to machine-hour and warehouse-space limits; at the optimum, warehouse space is only 60% full. What must the shadow price of extra warehouse space be?",
                "same_mechanism_note": "Because warehouse space has positive slack (non-binding constraint), complementary slackness forces its dual shadow price to exactly zero."
            },
            "rubric": {
                "strong": "States the shadow price is exactly zero by complementary slackness because the warehouse constraint is non-binding (has slack).",
                "partial": "Says extra warehouse space is not very useful right now, without citing complementary slackness (lambda * slack = 0).",
                "misconception": "Assumes every constraint in an optimization problem carries a small positive marginal value."
            },
            "precise_terms": [
                {"term": "KKT Conditions", "plain_meaning": "The four rules balancing goal pull against active wall pushback at a constrained optimum."},
                {"term": "Complementary Slackness", "plain_meaning": "The rule that either a constraint wall is tight or its price is zero."}
            ],
            "evidence": {
                "source_spans": ["raw-material/duality.txt (KKT conditions, complementary slackness, water-filling example, perturbation & sensitivity analysis)"],
                "evidence_boundaries": "Boyd EE364A duality slides prove KKT conditions are both necessary and sufficient for smooth convex problems with strong duality; non-convex problems only have KKT as necessary conditions.",
                "verification_script": "none"
            }
        }
    },
    {
        "slug": "gradient-descent-vs-newtons-method",
        "title": "Unconstrained Optimization: Gradient Descent Zig-Zag vs. Newton's Method",
        "source": "raw-material/unconstrained.txt",
        "why_ladder": {
            "what_changed": "Replace first-order steepest gradient steps (-grad f) with second-order Newton steps (-Hessian^-1 * grad f) using local curvature scaling and backtracking line search.",
            "why_it_helps": "Gradient descent slows down linearly with the condition number kappa (zig-zagging across narrow elliptical valleys), whereas Newton's method rescales axes by local curvature to achieve affine-invariant quadratic convergence in a handful of iterations.",
            "why_that_matters": "Removes the waiting_or_movement iteration wall on ill-conditioned smooth bowls while trading off O(n^3) Hessian solve cost per step.",
            "fundamental_limit": "waiting_or_movement",
            "simple_picture": "Walking straight down a steep narrow canyon by only looking at the steepest slope bounces you back and forth between the walls; reading the canyon's curve aims you straight down the centerline.",
            "disproof_test": "If first-order gradient descent converged in the same number of iterations as Newton's method regardless of valley aspect ratio (condition number kappa = 10,000), curvature preconditioning would not matter."
        },
        "mml": {
            "question_and_purpose": "Why does following the steepest downhill slope zig-zag painfully slowly in narrow valleys, and how does measuring curvature fix it?",
            "everyday_words": ["slope", "narrow", "curve", "step", "cost"],
            "layer_1_plain_answer": "In a long narrow valley, the steepest slope points almost straight at the nearby wall instead of down the valley floor. Following only the slope makes you bounce side to side for thousands of tiny steps. Measuring how sharply the bowl curves lets you stretch the narrow axis and aim straight at the bottom in just a few steps, though computing full curvature carries a steep per-step cost.",
            "answer_changing_condition": "When a problem has millions of variables, inverting the full curvature table costs far too much memory and time, so cheap slope steps win overall.",
            "familiar_situation": "Changing units from meters to millimeters stretches a map unevenly; a method that ignores curvature gets confused by the stretched units, while a curvature-scaled step stays completely unaffected.",
            "what_analogy_does_not_preserve": "Map units are fixed before you walk, whereas non-quadratic bowls change their curvature shape as you move across the landscape.",
            "transfer": {
                "unfamiliar_puzzle": "A control solver optimizes 80 variables with feature scales differing by 1,000x; gradient descent takes 25,000 steps while Newton's method finishes in 7 steps. Why did Newton win so decisively here, and when would it lose?",
                "same_mechanism_note": "Scale mismatch creates an extreme condition number (10^6) that stalls gradient descent, while Newton's affine-invariant curvature scaling converges quadratically in 7 steps and 80x80 Hessian solves are tiny; Newton would lose at 1,000,000 variables where O(n^3) explodes."
            },
            "rubric": {
                "strong": "Connects the 1,000x scale mismatch to high condition number stalling gradient descent, explains Newton's affine-invariant curvature scaling, and identifies the high-n O(n^3) reversal.",
                "partial": "Says Newton uses second derivatives so it converges faster, without connecting to condition number/zig-zagging or naming the large-n compute limit.",
                "misconception": "Claims Newton's method is always faster than gradient descent regardless of problem dimension."
            },
            "precise_terms": [
                {"term": "Condition Number (kappa)", "plain_meaning": "How stretched and narrow the valley is from its steepest wall to its gentlest floor."},
                {"term": "Newton Step & Quadratic Convergence", "plain_meaning": "Dividing the slope by local curvature so accuracy doubles in digits every step near the bottom."}
            ],
            "evidence": {
                "source_spans": ["raw-material/unconstrained.txt (Gradient descent convergence & condition number, Newton step, Newton decrement lambda^2, affine invariance, quadratic convergence)"],
                "evidence_boundaries": "Boyd EE364A unconstrained slides prove affine-invariant quadratic convergence for strongly convex smooth functions with Lipschitz Hessian; large-scale ML uses diagonal/quasi-Newton approximations instead of exact O(n^3) Hessians.",
                "verification_script": "none"
            }
        }
    },
]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for spec in PACKETS:
        slug = spec["slug"]
        pkt = {
            "id": f"course_concept:{slug}",
            "title": spec["title"],
            "kind": "course_concept",
            "provenance": {
                "source": spec["source"],
                "sha256": sha256_file(spec["source"]),
                "inspection_scope": "selected_sections_read",
            },
            "review_status": "draft_awaiting_meaning_review",
            "claims_allowed": False,
            "why_ladder": spec["why_ladder"],
            "mml": spec["mml"],
        }
        (OUT_DIR / f"{slug}.json").write_text(json.dumps(pkt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    subprocess.run(["python3", "scripts/why_ladder.py", "validate-all", "analysis/why-ladder"], cwd=ROOT, check=True)
    for spec in PACKETS:
        slug = spec["slug"]
        subprocess.run(["python3", "scripts/why_ladder.py", "render", f"analysis/why-ladder/{slug}.json", "--out", f"analysis/why-ladder/{slug}.md"], cwd=ROOT, check=True)
    subprocess.run(["python3", "scripts/why_ladder.py", "audit", "analysis/why-ladder"], cwd=ROOT, check=True)
    subprocess.run(["python3", "scripts/why_ladder.py", "index", "analysis/why-ladder"], cwd=ROOT, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
