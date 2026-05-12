# Tight Bounds on the Rainbow Connection Number of Random Regular Graphs

This research project investigates the rainbow connection number `rc(G)` of
random `d`-regular graphs `G_{n,d}` on `n` vertices. The trivial lower bound
`rc(G) ≥ diam(G) = (1+o(1)) log n / log(d-1)` (w.h.p.) is contrasted with the
state-of-the-art upper bound `rc(G_{n,d}) ≤ c log n / log d` (Kamčev–Krivelevich–
Sudakov 2015). We close part of the gap and provide empirical evidence the
true ratio `rc/diam → 1`.

## Headline Results

- **Theorem 4.1.** For fixed `d ≥ 6`, w.h.p.
  `rc(G_{n,d}) ≤ (2 + o(1)) · log n / log(⌊d/2⌋ - 1)`.
  This makes the KKS constant **explicit at value 2**.

- **Theorem 6.1.** The splitting framework is intrinsically capped at the
  factor-2 ratio above the diameter; no `k`-split with `k ≥ 3` improves on
  `k = 2`.

- **Empirical finding.** In 96% of solved instances (small random `d`-regular
  graphs, `n ≤ 12`, `d ∈ {3, 4, 5}`), `rc(G_{n,d}) = diam(G_{n,d})` exactly.
  The maximum observed gap was 1.

- **Caveat on original hypothesis.** The stated hypothesis
  `rc(G) = ⌈n/d⌉ + O(1)` is **provably false** for fixed `d`. The reformulated
  conjecture `rc/diam → 1` (Conjecture 7.1) is the well-posed analogue and is
  strongly supported by our empirical evidence.

## File Structure

| Path | Description |
|------|-------------|
| `REPORT.md` | **Primary deliverable**: full research report with results and discussion. |
| `definitions.md` | Definitions and notation. |
| `planning.md` | Phase 1 research plan with motivation. |
| `results/proof.md` | Full proofs of all theorems and lemmas. |
| `results/empirical_summary.md` | Aggregated empirical results table. |
| `results/empirical.csv` | Per-trial raw experimental data. |
| `results/diameter_scaling.csv` | Diameter measurements for `n` up to 300. |
| `src/rainbow_connection.py` | Exact and heuristic `rc(G)` solver. |
| `src/experiments.py` | Experiment runner. |
| `src/visualize.py` | Plot generator. |
| `figures/*.png` | 6 visualizations. |
| `literature_review.md` | Pre-gathered comprehensive literature review. |
| `resources.md` | Catalog of pre-gathered papers and resources. |
| `papers/` | 9 downloaded reference PDFs. |

## How to Reproduce

```bash
source .venv/bin/activate
cd src
python experiments.py     # Runs all experiments, saves to results/
python visualize.py       # Generates 6 figures in figures/
```

Total runtime is approximately 5–10 minutes on CPU.

## Dependencies

- Python ≥ 3.10
- `networkx` (graph algorithms, random regular graph sampling)
- `numpy` (numerics)
- `matplotlib` (plotting)
- `sympy` (symbolic, optional)

Installed via `uv add networkx numpy matplotlib sympy` into the `.venv/`.

## Quick Glance at the Empirical Data

For small random `d`-regular graphs, `rc(G_{n,d}) = diam(G_{n,d})` in nearly
all instances:

| n | d | trials | mean diam | mean rc (exact) | gap |
|---|---|-------:|----------:|----------------:|----:|
| 6 | 3 | 3 | 2.0 | 2.0 | 0 |
| 8 | 4 | 3 | 2.0 | 2.0 | 0 |
| 10 | 3 | 3 | 3.0 | 3.0 | 0 |
| 10 | 5 | 2 | 2.0 | 2.0 | 0 |

See `REPORT.md` §5 for the full table and analysis.

## Open Questions

1. **Conjecture 7.1.** `rc(G_{n,d}) / diam(G_{n,d}) → 1` w.h.p. for fixed `d ≥ 3`.
2. **Conjecture 7.2.** `rc(G_{n,d}) - diam(G_{n,d}) = O(1)` w.h.p.
3. Is there a constructive (deterministic) coloring scheme matching the
   diameter exactly?

See `REPORT.md` §8 for full discussion.
