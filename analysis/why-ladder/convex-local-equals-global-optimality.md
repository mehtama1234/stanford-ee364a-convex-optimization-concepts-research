# Convex Optimization Problems: Why Every Local Minimum Is Global

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:convex-local-equals-global-optimality`
- **Kind:** `course_concept`
- **Source:** `raw-material/problems.txt`
- **SHA-256:** `47d9692db6e6944fe99a21ac2e9ca131c72dd075895449594fbb004fbef47947`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Formulate problems in standard convex form (convex objective, convex inequality constraints, affine equality constraints) rather than arbitrary nonlinear programs.
2. **Why it helps:** Combining a convex objective with a convex feasible set ensures that if any better feasible point existed anywhere, moving partway along the straight segment toward it would strictly decrease the objective right next to the current point.
3. **Why that matters (`boundary_constraint` limit):** Removes the boundary_constraint of local-minimum traps that stall non-convex search and force expensive multi-start heuristics.
4. **Simple picture:** Rolling a marble inside one smooth bowl always ends at the single lowest point, whereas rolling it over a mountain range traps it in whichever small hollow it hits first.
5. **Disproof test:** If a standard convex problem with convex objective and convex feasible set had a strict local minimum higher than another feasible point, the local-equals-global theorem would be refuted.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `bowl`, `trap`, `path`, `lowest`, `stop`
- **Question & purpose:** Why can a convex solver stop with total confidence once it finds one local low point, while a deep neural network can get stuck forever?
- **Plain answer:** In a convex problem, the cost curves upward like one bowl and the allowed region has a straight path between any two valid spots. If a lower spot existed far away, stepping slightly along that straight path would go downhill right now. So once no nearby step goes downhill, you have found the single lowest point with no trap left.
- **Answer-changing condition:** If even one equality constraint curves nonlinearly, the allowed region loses straight paths and false local traps reappear.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Hiking down a single giant crater, once every direction around your feet slopes upward, you know for sure you reached the crater floor.
- **What the analogy does NOT preserve:** A crater has one unique bottom point, whereas a flat-bottomed convex bowl can have a whole connected set of tied optimal points.
- **Unfamiliar transfer puzzle:** A portfolio team replaces a curved variance equality constraint with a convex less-than-or-equal risk cap. Why does this single change eliminate random seed dependence in their solver?
- **Same mechanism:** A curved equality constraint makes the feasible set non-convex (creating local traps), whereas an inequality cap on a convex function restores a convex feasible set where every local optimum is global.

### Transfer Rubric

- **Strong:** Explains that nonlinear equality constraints break convexity of the feasible set, while relaxing to a convex inequality restores convexity so local optimality guarantees global optimality.
- **Partial:** Notes that inequality constraints are easier for solvers, without explaining the straight-line feasible-set geometry.
- **Misconception:** Assumes running more random restarts fixes non-convexity with the same mathematical certainty as convex reformulation.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Standard Convex Problem** | Minimizing an upward-curving bowl over a dent-free allowed region with only flat equality rules. |
| **Global Optimality Certificate** | The mathematical proof that no lower spot exists anywhere once local downhill steps vanish. |

### Evidence Boundaries

- **Boundaries:** Boyd EE364A problems slides prove local=global optimality for convex programs; reformulating a real problem into convex form is often the hardest modeling step.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/problems.txt (Standard form convex optimization, local=global optimality proof, LP/QP/SOCP/SDP hierarchy)
