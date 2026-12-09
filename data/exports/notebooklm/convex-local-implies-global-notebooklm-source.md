# stanford-ee364a-convex-optimization-concepts-research — Why Every Local Minimum in a Convex Problem Is Guaranteed to Be Global

# Deep Survey: Convex Local Implies Global (`convex-local-implies-global`)

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch04_convex_problems.txt` (SHA-256: `319a592a039c334e3660fc81c1078fcbae6f002742079ad1b22a6a9696549fa6`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/convex-local-implies-global.json`
- **Fundamental Limit:** `boundary_constraint`

## 1. Core Mechanism & First-Principles Structure
In Chapter 4 (*Convex optimization problems*, Sections 4.1–4.2) of Boyd & Vandenberghe's *Convex Optimization*, a standard optimization problem minimizes $f_0(x)$ subject to $f_i(x) \le 0$ and $h_i(x) = 0$. When $f_0$ and all $f_i$ are convex and all $h_i$ are affine, the feasible set is convex and every locally optimal point is globally optimal.

Suppose $x$ is locally optimal but some feasible $y$ satisfies $f_0(y) < f_0(x)$. By convexity of the feasible set, every point $z(\theta) = (1-\theta)x + \theta y$ for $\theta \in (0, 1]$ is feasible. By convexity of $f_0$, $f_0(z(\theta)) \le (1-\theta)f_0(x) + \theta f_0(y) < f_0(x)$ for arbitrarily small $\theta > 0$, contradicting local optimality of $x$.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Requires convexity of both the objective and the feasible set; discrete integer constraints or non-convex inequality sets break the line-segment guarantee.
- **Disproof / Collapse Condition:** Adding a single non-convex bump to $f_0$ or a non-convex hole in the feasible region creates false local minima strictly above the global minimum.

## 3. Verification Plan (Zero-GPU Lab)
In `labs/lab01_convex_local_implies_global.py`, we run gradient descent from multiple distant starting points on a convex quadratic objective vs. a non-convex double-well objective, verifying zero spread across final minima in the convex case and trapped local minima in the non-convex case.

---

# Why Every Local Minimum in a Convex Problem Is Guaranteed to Be Global

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** bowl, line, downhill, trap, bottom

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can you be sure the bottom of the valley you found is the lowest point on the whole map?

On a hilly map, walking downhill can leave you stuck in a small trap while a deeper valley sits over the ridge. Inside a single smooth bowl, a straight line to any lower spot always stays inside the bowl and heads downhill. Therefore, once every nearby step goes uphill, you are at the true bottom. If the map has even one second dimple or a forbidden wall cutting across the bowl, stopping downhill no longer proves you found the lowest point.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Formulating both the feasible region and the objective function as convex sets and functions removes all non-global traps.
2. **Why it helps:** Any straight line between a current point and a strictly better point stays feasible and slopes strictly downhill, so a point with no downhill neighbor cannot have any better point anywhere.
3. **Why that matters:** Non-convex search can burn unbounded time checking exponentially many starting points without ever knowing if a better valley hides elsewhere.
4. **Simple picture:** Dropping a marble inside a single smooth cereal bowl: wherever it stops rolling is guaranteed to be the lowest point in the entire bowl.
5. **What would disprove it:** Add a single non-convex bump or an excluded hole in the feasible floor, and a marble can stop at a false local bottom far above the true lowest point.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Pouring water into a single curved basin: the water settles at the unique lowest drain regardless of where you pour it.
- **Where the analogy breaks:** A physical bowl is two-dimensional and easy to see, whereas real problems live in thousands of variables where proving bowl-shape requires algebra rather than sight.
- **Boundary / counterexample:** Covers convex optimization problems from Boyd & Vandenberghe Ch. 4; discrete integer constraints break convexity.
- **Transfer puzzle:** A power grid operator chooses generator outputs to minimize quadratic fuel cost subject to linear transmission limits. Why do two engineers starting from completely different initial schedules converge to the exact same minimum cost? *Why do both engineers reach the exact same minimum cost, and what change to the cost or constraints would break that guarantee?*
  - *Strong answer:* Shows that the objective is bowl-shaped and the linear limits keep every connecting line feasible, so any local optimum is globally optimal.
  - *Common misconception:* Thinks running more random restarts is always necessary even for convex problems.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Convex set & convex function** (A region containing every straight segment between its points, and a bowl-shaped surface lying below every chord.), **Global optimality certificate** (Proof that no feasible point anywhere can beat the current solution.)
- **Source:** `research/deep-surveys/convex-local-implies-global.md` (SHA-256: `d6cfd7235f393ad4…`)
- **What proof does not establish:** Covers convex optimization problems from Boyd & Vandenberghe Ch. 4; discrete integer constraints break convexity.
