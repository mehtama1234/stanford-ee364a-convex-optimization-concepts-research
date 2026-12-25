# Convexity Turns Disjoint Set Geometry Into a Single Flat Separating Wall Certificate

- **Domain:** `stanford-ee364a-convex-optimization-concepts-research`
- **Primary Source:** `raw-material/sources/ch01_02_convex_sets.txt` (SHA-256: `c7bf0ccfc7fb09b38fe745c9654a7b0ac011c85ef7c40920e8290cf36917a19b`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/separating-hyperplane-geometry.json`
- **Fundamental Limit:** `boundary_constraint`
- **Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why can a single flat plane always divide two disjoint convex shapes, yet fail completely when one shape wraps around the other?**

## 1. Core Mechanism & First-Principles Structure
In Chapter 2 (*Convex sets*, Section 2.5 *Separating and supporting hyperplanes*) of Boyd & Vandenberghe's *Convex Optimization*, a hyperplane $\{x \mid a^T x = b\}$ with normal vector $a \neq 0$ splits $\mathbb{R}^n$ into two halfspaces. The separating hyperplane theorem guarantees that if $C$ and $D$ are two nonempty disjoint convex sets, there exist $a \neq 0$ and $b$ such that $a^T x \le b$ for every $x \in C$ and $a^T x \ge b$ for every $x \in D$.

This geometric fact turns set disjointness into a finite linear certificate $(a, b)$. Because checking a linear inequality at any point is direct, a separating hyperplane provides the foundation for Lagrange duality, no-arbitrage pricing, linear classification, and infeasibility proofs.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Convexity of both sets is required. Even for convex sets, open disjoint sets or closed sets touching at a boundary point may admit only a non-strict supporting plane ($a^T x \le b \le a^T y$ with zero margin).
- **Disproof / Collapse Condition:** If one set is non-convex—such as a C-shaped arc wrapping around a point or another disk—the two sets remain completely disjoint while admitting zero linear separating planes.

## 3. Verification (`labs/lab08_separating_hyperplane_geometry.py`)
Computing the minimum-distance separator between two unit disks across center distance $d \in \{3.0, 2.2, 2.0, 1.5\}$ yields strict separation for $d > 2.0$ (`margin = 0.5` at `d = 3.0`, `margin = 0.1` at `d = 2.2`), boundary touch with zero margin at `d = 2.0`, and overlap (`margin = -0.25`) at `d = 1.5`. For a disjoint non-convex C-shape wrapping the origin at minimum distance `2.0`, `nonconvex_c_shape_separable` is `False`.
