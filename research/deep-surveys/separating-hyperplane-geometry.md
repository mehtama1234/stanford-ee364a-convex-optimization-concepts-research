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
