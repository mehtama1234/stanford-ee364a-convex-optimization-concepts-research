# Why Every Local Minimum in a Convex Problem Is Guaranteed to Be Global

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:ee364a-convex-local-global`
- **Kind:** `textbook_chapter`
- **Source:** `raw-material/sources/ch04_convex_problems.txt`
- **SHA-256:** `319a592a039c334e3660fc81c1078fcbae6f002742079ad1b22a6a9696549fa6`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Formulating both the feasible region and the objective function as convex sets and functions removes all non-global traps.
2. **Why it helps:** Any straight line between a current point and a strictly better point stays feasible and slopes strictly downhill, so a point with no downhill neighbor cannot have any better point anywhere.
3. **Why that matters (`boundary_constraint` limit):** Non-convex search can burn unbounded time checking exponentially many starting points without ever knowing if a better valley hides elsewhere.
4. **Simple picture:** Dropping a marble inside a single smooth cereal bowl: wherever it stops rolling is guaranteed to be the lowest point in the entire bowl.
5. **Disproof test:** Add a single non-convex bump or an excluded hole in the feasible floor, and a marble can stop at a false local bottom far above the true lowest point.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `bowl`, `line`, `downhill`, `trap`, `bottom`
- **Question & purpose:** How can you be sure the bottom of the valley you found is the lowest point on the whole map?
- **Plain answer:** On a hilly map, walking downhill can leave you stuck in a small trap while a deeper valley sits over the ridge. Inside a single smooth bowl, a straight line to any lower spot always stays inside the bowl and heads downhill. Therefore, once every nearby step goes uphill, you are at the true bottom.
- **Answer-changing condition:** If the map has even one second dimple or a forbidden wall cutting across the bowl, stopping downhill no longer proves you found the lowest point.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Pouring water into a single curved basin: the water settles at the unique lowest drain regardless of where you pour it.
- **What the analogy does NOT preserve:** A physical bowl is two-dimensional and easy to see, whereas real problems live in thousands of variables where proving bowl-shape requires algebra rather than sight.
- **Unfamiliar transfer puzzle:** A power grid operator chooses generator outputs to minimize quadratic fuel cost subject to linear transmission limits. Why do two engineers starting from completely different initial schedules converge to the exact same minimum cost?
- **Same mechanism:** Quadratic cost over linear limits forms a convex bowl with no false local traps.

### Transfer Rubric

- **Strong:** Shows that the objective is bowl-shaped and the linear limits keep every connecting line feasible, so any local optimum is globally optimal.
- **Partial:** Says the solver is reliable without citing convexity of both cost and feasible region.
- **Misconception:** Thinks running more random restarts is always necessary even for convex problems.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Convex set & convex function** | A region containing every straight segment between its points, and a bowl-shaped surface lying below every chord. |
| **Global optimality certificate** | Proof that no feasible point anywhere can beat the current solution. |

### Evidence Boundaries

- **Boundaries:** Covers convex optimization problems from Boyd & Vandenberghe Ch. 4; discrete integer constraints break convexity.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/ch04_convex_problems.txt: Section 4.2 Convex optimization problems
