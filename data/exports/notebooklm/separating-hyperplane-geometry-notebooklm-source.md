# stanford-ee364a-convex-optimization-concepts-research — Why Disjoint Convex Shapes Can Always Be Split by a Flat Wall

# Deep Survey: Separating Hyperplane Geometry (`separating-hyperplane-geometry`)

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch01_02_convex_sets.txt` (SHA-256: `c7bf0ccfc7fb09b38fe745c9654a7b0ac011c85ef7c40920e8290cf36917a19b`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/separating-hyperplane-geometry.json`
- **Fundamental Limit:** `boundary_constraint`

## 1. Core Mechanism & First-Principles Structure
In Chapter 2 (*Convex sets*, Section 2.5 *Separating and supporting hyperplanes*) of Boyd & Vandenberghe's *Convex Optimization*, a hyperplane $\{x \mid a^T x = b\}$ with normal vector $a \neq 0$ partitions $\mathbb{R}^n$ into two halfspaces. The separating hyperplane theorem guarantees that if $C$ and $D$ are two nonempty disjoint convex sets, there exist $a \neq 0$ and $b$ such that $a^T x \le b$ for all $x \in C$ and $a^T x \ge b$ for all $x \in D$.

This geometric fact turns set disjointness into a single linear inequality certificate $(a, b)$, forming the foundation for Lagrange duality, no-arbitrage pricing, support vector classification, and certificates of infeasibility.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Convexity of both sets is essential; furthermore, open disjoint convex sets or closed sets touching at a boundary point may admit only a non-strict separating/supporting hyperplane ($a^T x \le b \le a^T y$ with zero margin).
- **Disproof / Collapse Condition:** If one set is non-convex (for example, a C-shaped arc wrapping around a point or another disk), the two sets can remain completely disjoint while admitting zero linear separating hyperplanes.

## 3. Verification Plan (Zero-GPU Lab)
In `labs/lab08_separating_hyperplane_geometry.py`, we compute the minimum-distance separating hyperplane between two convex disks as center separation $d$ sweeps across the crossover $d \in \{3.0, 2.2, 2.0, 1.5\}$ (strict separation $\to$ boundary touch $\to$ overlap), and contrast against a disjoint non-convex C-shape wrapping a point where no linear separator exists.

---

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
