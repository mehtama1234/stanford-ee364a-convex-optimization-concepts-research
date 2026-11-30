# Stanford EE364A: Convex Optimization I (Stephen Boyd)

Source-pinned first-principles research lab for **Stanford EE364A: Convex Optimization I** (Boyd & Vandenberghe).

- Official course site: https://web.stanford.edu/class/ee364a/
- Official textbook site: https://web.stanford.edu/~boyd/cvxbook/
- Working standard: [`AGENTS.md`](AGENTS.md) (Research-Signals provenance + 5-Rung Why-Ladder + MML 3-Layer contract).

## Quick Verification

```bash
python3 scripts/why_ladder.py validate-all analysis/why-ladder
python3 experiments/run_all.py
python3 scripts/build_site.py
python3 scripts/verify_site.py
```
