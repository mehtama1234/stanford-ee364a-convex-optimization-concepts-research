# Why Disjoint Convex Shapes Can Always Be Split by a Flat Wall

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:ee364a-separating-hyperplane`
- **Kind:** `textbook_chapter`
- **Source:** `raw-material/sources/ch01_02_convex_sets.txt`
- **SHA-256:** `c7bf0ccfc7fb09b38fe745c9654a7b0ac011c85ef7c40920e8290cf36917a19b`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** The separating hyperplane theorem proves that any two non-overlapping convex sets admit a linear function that is smaller on one set than on the other.
2. **Why it helps:** Finding a flat dividing wall turns geometric separation and infeasibility into a single linear inequality certificate.
3. **Why that matters (`boundary_constraint` limit):** This geometric separation is the foundation of duality, support vector classifiers, and proving that no feasible solution exists.
4. **Simple picture:** Two non-overlapping convex islands on a flat lake can always have a straight rope stretched across the water between them without touching either shore.
5. **Disproof test:** Curve one island into a C-shape surrounding the other, and no straight rope can separate them without crossing land.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `shape`, `fence`, `touch`, `straight`, `wrap`
- **Question & purpose:** When can you separate two groups of points with a single straight fence?
- **Plain answer:** If two solid shapes never touch and neither shape bends inward to wrap around the other, you can always place a straight fence between them. Every point of the first shape stays on one side and every point of the second stays on the other. That straight fence also serves as proof that the two shapes never overlap.
- **Answer-changing condition:** If one shape curls around the other like a horseshoe, no straight fence can keep them on opposite sides.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Sliding a stiff sheet of cardboard cleanly between two apples sitting on a table without bruising either one.
- **What the analogy does NOT preserve:** Physical apples have a visible gap, whereas in math two open convex sets can touch at a boundary point and still allow a separating plane.
- **Unfamiliar transfer puzzle:** A scheduler tries to prove that a set of linear resource budgets cannot all be met simultaneously. How can a single vector of shadow prices prove impossibility?
- **Same mechanism:** A separating plane between the reachable set and the target set produces a linear certificate of infeasibility.

### Transfer Rubric

- **Strong:** Constructs a linear combination (separating plane) that is strictly positive on every reachable schedule yet negative on the required target, proving no overlap exists.
- **Partial:** Tests several schedules and concludes none worked without giving a certificate.
- **Misconception:** Assumes any two non-overlapping regions can be separated by a straight line regardless of shape.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Separating hyperplane** | A flat linear boundary putting one convex set on each side. |
| **Supporting hyperplane** | A flat wall touching a convex boundary point while keeping the entire set on one side. |

### Evidence Boundaries

- **Boundaries:** Covers finite-dimensional Euclidean convex sets from Boyd & Vandenberghe Ch. 2.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/ch01_02_convex_sets.txt: Chapter 2 Convex sets and separating hyperplanes
