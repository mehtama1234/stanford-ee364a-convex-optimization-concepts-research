# Why Every Local Minimum in a Convex Problem Is Guaranteed to Be Global — Clean Companion Writeup

> **Domain:** `stanford-ee364a-convex-optimization-concepts-research` · **Fundamental Limit:** `boundary_constraint` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** How can you be sure the bottom of the valley you found is the lowest point on the whole map?

On a hilly map, walking downhill can leave you stuck in a small trap while a deeper valley sits over the ridge. Inside a single smooth bowl, a straight line to any lower spot always stays inside the bowl and heads downhill. Therefore, once every nearby step goes uphill, you are at the true bottom. If the map has even one second dimple or a forbidden wall cutting across the bowl, stopping downhill no longer proves you found the lowest point.

## 2. 5-Rung Why-Ladder
1. **What changed:** Formulating both the feasible region and the objective function as convex sets and functions removes all non-global traps.
2. **Why it helps:** Any straight line between a current point and a strictly better point stays feasible and slopes strictly downhill, so a point with no downhill neighbor cannot have any better point anywhere.
3. **Why that matters:** Non-convex search can burn unbounded time checking exponentially many starting points without ever knowing if a better valley hides elsewhere.
4. **Simple picture:** Dropping a marble inside a single smooth cereal bowl: wherever it stops rolling is guaranteed to be the lowest point in the entire bowl.
5. **What would disprove it:** Add a single non-convex bump or an excluded hole in the feasible floor, and a marble can stop at a false local bottom far above the true lowest point.

## 3. Analogy & Where It Breaks
- **Familiar example:** Pouring water into a single curved basin: the water settles at the unique lowest drain regardless of where you pour it.
- **Where it breaks:** A physical bowl is two-dimensional and easy to see, whereas real problems live in thousands of variables where proving bowl-shape requires algebra rather than sight.

## 4. Active-Recall Transfer Check
- **Scenario:** A power grid operator chooses generator outputs to minimize quadratic fuel cost subject to linear transmission limits. Why do two engineers starting from completely different initial schedules converge to the exact same minimum cost?
- **Question:** *Why do both engineers reach the exact same minimum cost, and what change to the cost or constraints would break that guarantee?*
- **Strong answer:** Shows that the objective is bowl-shaped and the linear limits keep every connecting line feasible, so any local optimum is globally optimal.
- **Common misconception:** Thinks running more random restarts is always necessary even for convex problems.
