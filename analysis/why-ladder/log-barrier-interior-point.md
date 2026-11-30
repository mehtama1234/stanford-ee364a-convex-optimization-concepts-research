# Why Smooth Barrier Walls Let Newton's Method Solve Hard-Constrained Problems

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:ee364a-log-barrier-interior-point`
- **Kind:** `textbook_chapter`
- **Source:** `raw-material/sources/ch11_interior_point.txt`
- **SHA-256:** `a00ef294cd70f2d6b315781bd5bd1c46c2f965a98ba8cd2e2c693c7379c148bb`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Interior-point methods replace hard inequality walls with a smooth logarithmic barrier penalty weighted by 1/t and follow the central path as t increases.
2. **Why it helps:** Each fixed-t subproblem is smooth and unconstrained inside the feasible interior, allowing fast Newton steps while guaranteeing a duality gap of exactly m/t.
3. **Why that matters (`boundary_constraint` limit):** Hard inequality corners break smooth curvature methods, whereas a shrinking smooth barrier reaches the true boundary optimum in O(sqrt(m)) outer steps.
4. **Simple picture:** Guiding a ship into a narrow dock using soft rubber bumpers that gradually deflate as you pull closer, instead of slamming straight into the concrete pier.
5. **Disproof test:** If you jump t from 1 to 10^9 in one giant leap instead of stepping smoothly along the central path, Newton's local bowl approximation breaks down and stalls.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `wall`, `cushion`, `shrink`, `path`, `corner`
- **Question & purpose:** How can a smooth downhill solver respect hard walls without crashing into sharp corners?
- **Plain answer:** Hard walls create sharp corners where smooth downhill steps stall. Instead, line every wall with a gentle push-back cushion that grows infinite right at the edge. Find the smooth center, then shrink the cushion step by step along a smooth path until you settle right into the exact winning corner.
- **Answer-changing condition:** If you shrink the cushion all at once in a single jump, the surface becomes too sharp and smooth steps overshoot.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Parking a car by centering it in the lane first, then tightening closer to the curb as you slow down.
- **What the analogy does NOT preserve:** Parking uses visual feedback, whereas the logarithmic barrier gives an exact closed-form guarantee that the remaining optimality gap equals the number of walls divided by the sharpness weight.
- **Unfamiliar transfer puzzle:** A portfolio optimizer must keep 500 asset weights non-negative while minimizing risk. Why does adding a shrinking log push-back term solve it reliably in ~30 Newton steps?
- **Same mechanism:** The smooth log barrier keeps every iterate strictly inside the feasible interior while driving the gap m/t exponentially toward zero.

### Transfer Rubric

- **Strong:** Explains that the shrinking log barrier converts hard corners into smooth interior subproblems with an exact m/t gap guarantee.
- **Partial:** Says the barrier keeps weights positive without explaining why shrinking it along a path converges to the true boundary optimum.
- **Misconception:** Thinks the barrier permanently biases the final answer away from zero weights.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Logarithmic barrier** | A smooth penalty equal to -sum log(-f_i(x)) that repels iterates from inequality boundaries. |
| **Central path** | The smooth curve of barrier-optimal interior points converging to the exact constrained optimum as t grows. |

### Evidence Boundaries

- **Boundaries:** Covers barrier interior-point methods for convex problems with strictly feasible interior points from Boyd & Vandenberghe Ch. 11.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/ch11_interior_point.txt: Section 11.2–11.3 Logarithmic barrier and central path
