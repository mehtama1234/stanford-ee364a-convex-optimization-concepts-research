# Convex Functions, Epigraphs & Jensen's Inequality

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:convex-functions-jensen-inequality`
- **Kind:** `course_concept`
- **Source:** `raw-material/functions.txt`
- **SHA-256:** `b7e4541502822ff1a5f5e7ddfa19880ffe18beeb4606a3ac08c6c01548dcf43a`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Characterize functions by upward-curving bowl geometry (convex epigraph, nonnegative second derivative) so every tangent line sits globally below the function and f(E[X]) <= E[f(X)].
2. **Why it helps:** A global tangent lower bound turns local slope information into global bounds on the entire domain, and Jensen's inequality bounds averages of nonlinear costs from above or below.
3. **Why that matters (`information` limit):** Provides exact global information from a single local derivative, eliminating blind guesses about distant hills or valleys.
4. **Simple picture:** Resting a flat yardstick against the bottom of a smooth soup bowl touches at one point and stays below the entire bowl everywhere else.
5. **Disproof test:** If a downward-curving or wavy function kept every tangent line globally below its graph everywhere, convexity would not be required for global tangent lower bounds.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `bowl`, `slope`, `floor`, `line`, `local`
- **Question & purpose:** How can measuring the slope at just one spot tell you a hard floor for the entire cost curve everywhere?
- **Plain answer:** On a smooth bowl-shaped curve that always bends upward, a straight line matching the local slope at one point never rises above the curve anywhere else. That single tangent line acts as a guaranteed global floor. Likewise, the cost at the average input never exceeds the average of the separate costs.
- **Answer-changing condition:** If the curve bends downward anywhere, a local tangent line can cross above the curve farther away and ceases to be a global floor.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Walking inside a smooth valley with no hills, if the ground is flat right under your boots, you already know you are at the lowest point in the whole valley.
- **What the analogy does NOT preserve:** Real terrain has rocks and ridges, whereas mathematical convexity holds across all directions simultaneously in high-dimensional spaces.
- **Unfamiliar transfer puzzle:** A battery cost function rises quadratically with charging power. Why does charging at a steady average power always cost less than swinging between zero and double power?
- **Same mechanism:** Because quadratic cost is convex, Jensen's inequality guarantees f(average power) <= average of f(power), so steady charging strictly lowers total cost.

### Transfer Rubric

- **Strong:** Applies convexity and Jensen's inequality (f(E[x]) <= E[f(x)]) to prove steady average power beats oscillating power.
- **Partial:** Notes that high power peaks are expensive, without connecting it to upward curvature / Jensen's inequality.
- **Misconception:** Claims average power and oscillating power have identical cost because their average power is the same.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **First-Order Convexity Condition** | The local slope line at any point stays globally below the entire bowl-shaped curve. |
| **Jensen's Inequality** | The rule that a convex bowl's value at the average input is at most the average of its values. |

### Evidence Boundaries

- **Boundaries:** Boyd EE364A functions slides establish exact global lower bounds for convex functions; non-convex objectives lose global tangent guarantees.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/functions.txt (First-order and second-order conditions, epigraph, Jensen's inequality, operations preserving convexity)
