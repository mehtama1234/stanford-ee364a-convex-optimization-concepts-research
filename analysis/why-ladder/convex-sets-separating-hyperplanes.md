# Convex Sets & Separating Hyperplanes

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:convex-sets-separating-hyperplanes`
- **Kind:** `course_concept`
- **Source:** `raw-material/sets.txt`
- **SHA-256:** `301908a3c0223cea4e7900a3bc3743ac60bcda26ccea5101e77566d4a22357cb`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Restrict feasible regions to convex sets (closed under line segments between any two points) so disjoint feasible and target regions can always be separated by a flat hyperplane.
2. **Why it helps:** Line-segment closure rules out hidden pockets or caves in the feasible set, guaranteeing a linear separating certificate whenever a point lies outside a closed convex set.
3. **Why that matters (`boundary_constraint` limit):** Turns feasibility and infeasibility checks into clean geometric boundary_constraint certificates instead of exhaustive non-convex search.
4. **Simple picture:** Two solid round boulders that do not touch can always have a flat cardboard sheet slid cleanly between them; two interlocking C-shaped hooks cannot.
5. **Disproof test:** If two disjoint non-convex interlocking sets could always be separated by a single flat plane, convexity would not be required for separation.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `shape`, `wall`, `line`, `dent`, `split`
- **Question & purpose:** Why can you always slide a flat wall between two non-overlapping convex shapes, and why does that fail when shapes have dents?
- **Plain answer:** A convex shape has no inward dents: the straight line joining any two points inside it stays inside it. Because there are no pockets to wrap around another object, any two non-touching convex shapes can be split by one flat wall. Once a shape has a deep dent, another shape can nest inside the pocket where no flat wall fits.
- **Answer-changing condition:** If two convex shapes touch or overlap at even one shared point, no strict gap remains for a separating wall.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A straight wooden ruler can separate two apples resting on a table, but cannot separate a key sitting inside a C-shaped cup handle.
- **What the analogy does NOT preserve:** Physical apples live in three dimensions, whereas optimization feasible sets live in thousands of dimensions where the flat wall is a linear vector inequality.
- **Unfamiliar transfer puzzle:** A drone planner needs a fast yes/no certificate proving its safe flight zone does not intersect a no-fly zone. Why does modeling both zones as convex polygons allow a single linear check?
- **Same mechanism:** Disjoint convex polygons always admit a separating hyperplane, giving a direct linear infeasibility/safety certificate without checking every boundary curve.

### Transfer Rubric

- **Strong:** Connects convexity (no dents/pockets) to the separating hyperplane theorem, showing one linear inequality certifies separation.
- **Partial:** Says convex polygons are simpler shapes, without naming separating hyperplanes or explaining why dents break linear separation.
- **Misconception:** Assumes any two non-overlapping shapes can be separated by a straight line if you rotate it carefully.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Convex Set** | A shape with no inward dents so the straight line between any two points stays inside. |
| **Separating Hyperplane Theorem** | The guarantee that a flat linear wall splits any two non-overlapping convex shapes. |

### Evidence Boundaries

- **Boundaries:** Boyd EE364A sets slides prove separation for disjoint convex sets; strict separation requires closedness and compactness/boundedness conditions.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sets.txt (Convex sets, cones, polyhedra, separating and supporting hyperplanes)
