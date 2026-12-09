# Why Disjoint Convex Shapes Can Always Be Split by a Flat Wall

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** shape, fence, touch, straight, wrap

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** When can you separate two groups of points with a single straight fence?

If two solid shapes never touch and neither bends inward to wrap around the other, you can always place a straight fence between them. Every point of the first shape stays on one side and every point of the second stays on the other. That straight fence also proves they never overlap. If one shape curls around the other, no straight fence can split them.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** The separating hyperplane theorem proves that any two nonempty disjoint convex sets admit a linear function that stays on one side of a threshold for one set and on the opposite side for the other.
2. **Why it helps:** Finding a flat dividing wall turns geometric separation and infeasibility into a single linear inequality certificate.
3. **Why that matters:** This geometric separation underlies Lagrange duality, support vector classifiers, and proving that no feasible solution exists.
4. **Simple picture:** Two non-overlapping convex islands on a flat lake can always have a straight rope stretched across the water between them without touching either shore.
5. **What would disprove it:** Curve one island into a C-shape surrounding the other, and no straight rope can separate them without crossing land.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Sliding a stiff sheet of cardboard cleanly between two apples sitting on a table without bruising either one.
- **Where the analogy breaks:** Physical apples have a visible gap, whereas in math two open convex sets can touch at a boundary point and still allow a separating plane.
- **Boundary / counterexample:** Covers finite-dimensional Euclidean convex sets from Boyd & Vandenberghe Ch. 2; non-convex sets or overlapping sets have no linear separator.
- **Transfer puzzle:** A scheduler tries to prove that a set of linear resource budgets cannot all be met simultaneously. How can a single vector of shadow prices prove impossibility? *How does a separating plane between the reachable set and the target set prove impossibility, and what geometric property makes it always exist when they are disjoint?*
  - *Strong answer:* Constructs a linear combination (separating plane) that is strictly positive on every reachable schedule yet negative on the target, and cites convexity of the reachable set.
  - *Common misconception:* Assumes any two non-overlapping regions can be separated by a straight line regardless of shape.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Separating hyperplane** (A flat linear boundary putting one convex set on each side.), **Supporting hyperplane** (A flat wall touching a convex boundary point while keeping the entire set on one side.)
- **Source:** `research/deep-surveys/separating-hyperplane-geometry.md` (SHA-256: `419af185b7425c9d…`)
- **What proof does not establish:** Covers finite-dimensional Euclidean convex sets from Boyd & Vandenberghe Ch. 2; touching boundary sets only guarantee non-strict separation.
