# Resources Catalog — Rainbow Connection of Random Regular Graphs

## Summary

This document catalogues all resources gathered for the research project on
tight bounds for the rainbow connection number of random regular graphs.

**Critical caveat:** The research-topic specification supplies arXiv IDs
(`1005.1665`, `1101.5428`) that point to unrelated topics (quantum optics,
digital ecosystems). The IDs are placeholder errors. Additionally, the
stated hypothesis `rc(G) = ⌈n/d⌉ + O(1)` is inconsistent with established
results (Kamčev–Krivelevich–Sudakov 2015 prove `rc(G(n,r)) = O(log n /
log r)`). See `literature_review.md` §0 for a detailed discussion and
suggested alternative formulations the proof phase should consider.

## Papers

Total papers downloaded: 9 (1 paper, Molloy 2017, could not be located on
arXiv; available in Electron. J. Combin.).

| # | Title | Authors | Year | File | Key Results |
|---|-------|---------|------|------|-------------|
| 1 | Rainbow Connection of Random Regular Graphs | Dudek, Frieze, Tsourakakis | 2014 | papers/dudek_frieze_tsourakakis_2013_rainbow_random_regular.pdf | `rc(G(n,r)) = O(log n)` whp for fixed `r ≥ 4` |
| 2 | Some Remarks on Rainbow Connectivity | Kamčev, Krivelevich, Sudakov | 2015 | papers/kamcev_krivelevich_sudakov_2015_rainbow_remarks.pdf | `rc(G(n,r)) ≤ c log n / log r` whp for `r ≥ 5`; edge-splitting lemma |
| 3 | Rainbow Connection of Sparse Random Graphs | Frieze, Tsourakakis | 2012 | papers/frieze_tsourakakis_2012_rainbow_sparse_random.pdf | `rc(G(n,p)) ~ max{Z_1, diam}` at connectivity threshold; first sub-`log²` bound for random regular |
| 4 | On the Threshold for Rainbow Connection Number `r` in Random Graphs | Heckel, Riordan | 2013 | papers/heckel_2013_threshold_rainbow_connection.pdf | Conjectured sharp threshold `p* = (r^{r-2}/(r-2)! · log n)^{1/r}/n^{1-1/r}`; upper bound proved |
| 5 | The Hitting Time of Rainbow Connection Number Two | Heckel, Riordan | 2012 | papers/heckel_riordan_2012_hitting_time_rainbow.pdf | `rc = 2` and `diam = 2` coincide whp in `G(n,p)` process |
| 6 | Rainbow connections of graphs — A survey | Li, Sun | 2011 | papers/li_sun_2017_rainbow_survey.pdf | Comprehensive overview of rc variants and bounds |
| 7 | Hardness and Algorithms for Rainbow Connection | Chakraborty, Fischer, Matsliah, Yuster | 2008/2011 | papers/chen_lih_li_2008_hardness_rainbow.pdf | Deciding `rc ≤ 2` is NP-complete |
| 8 | A Rainbow Connectivity Threshold for Random Graph Families | Bradshaw, Mohar | 2021 | papers/anastos_frieze_2021_rainbow_connectivity_threshold.pdf | Rainbow connectivity threshold for multi-layer random graphs |
| 9 | On Rainbow Thresholds | Han, Yuan | 2023 | papers/dudek_english_frieze_2023_rainbow_thresholds.pdf | Frankston–Kahn–Narayanan–Park threshold result in rainbow setting |

See `papers/README.md` for detailed descriptions and `papers/pages/` for
3-page chunked PDFs used in deep-reading.

## Prior Results Catalog

Key theorems available for our proofs (see `literature_review.md` §4 for
full table):

| Result | Source | Statement (summary) | Used For |
|--------|--------|---------------------|----------|
| Diameter of `G(n,r)` | Bollobás textbook | `diam = (1+o(1)) log_{r-1} n` whp | Lower bound; matching upper bound |
| `rc ≥ diam` | Chartrand–Johns–McKeon–Zhang 2008 | Trivial | Lower bound |
| `rc(G) ≤ 3n/(δ+1) + 3` | Chandran–Das–Rajendraprasad–Varma 2012 | Worst-case δ-regular | Reality-check for hypothesis statement |
| `rc(G(n,r)) = O(log n)` for `r ≥ 4` | Dudek–Frieze–Tsourakakis 2014 | Random palette + tree growth | Baseline; framework |
| `rc(G(n,r)) ≤ c log n / log r` for `r ≥ 5` | Kamčev–Krivelevich–Sudakov 2015 | Edge-splitting lemma | State-of-the-art; target to tighten |
| `rc(G(n,3)) = O(log n)` | Molloy 2017 | Resolves `r = 3` case | Completeness |
| Edge-splitting lemma | Kamčev et al. 2015 Lemma 2.1 | `rc(G) ≤ diam(G_1) + diam(G_2) + |E_1 ∩ E_2|` | Likely key technique for tight bound |
| Configuration model | Bollobás 1980 | Random pairing of `rn` half-edges → uniform regular graph | Standard tool |
| Contiguity `G(n,r+2) ≈ G(n,r) ⊕ H_n` | Robinson–Wormald, Janson | Transfer whp results | Splitting lemma applications |
| Cycle + random matching diameter | Bollobás–Chung 1988 | `diam = (1+o(1)) log_2 n` whp | Auxiliary diameter bound |
| Density of small sets in `G(n,r)` | Standard / DFT Lemma 5 | No small set has too many edges; few short cycles | Tree-like BFS balls |
| `rc(G(n,p)) ~ max{Z_1, diam}` | Frieze–Tsourakakis 2012 | Tight bound for connectivity-threshold `G(n,p)` | Model for tight bound results |
| First-moment threshold heuristic | Heckel–Riordan 2013 | Expected rainbow `r`-paths per pair `≈ (1-1/r) log n` at `p*` | Lower-bound side template |

## Computational Tools

The proof construction phase will benefit from numerical experiments,
especially given the inconsistency of the stated hypothesis with known
bounds. Available tools:

| Tool | Purpose | Installation | Notes |
|------|---------|--------------|-------|
| NetworkX | Random `r`-regular graphs (configuration model), BFS, diameter | `uv add networkx` | `nx.random_regular_graph(d, n)`; `nx.diameter(G)` |
| NumPy / SciPy | Bookkeeping, random sampling, statistics | `uv add numpy scipy` | For Monte Carlo over many `G(n,r)` samples |
| Matplotlib | Visualize `rc` vs `diam` as `n` grows | `uv add matplotlib` | Empirical scaling plots |
| SymPy | Symbolic verification of bounds | `uv add sympy` | Mostly for closed-form simplification |
| SageMath | `rainbow_connection_number()` exists in Sage Graph Theory | External install | Heavy dependency — use online interface if needed |
| Brute-force `rc` solver | Exact `rc(G)` for small `n` | Custom implementation | Try all `k`-colorings, check rainbow connectivity. Feasible to `n ≈ 12`, `k ≤ 6` |
| ILP solver | Slightly larger `n` via integer programming | `pulp` or `gurobipy` | Variables: `x_{e,c}` for edge-color assignment; constraints encode existence of rainbow `u-v` path for each pair |

No external repository was cloned because the problem is purely
theoretical and no user-specified code references were provided.

## Environment

A fresh virtual environment is set up at `.venv/` (Python 3.12). Installed
packages so far: `pypdf`, `requests`, `arxiv`, `httpx`. To activate:

```bash
source .venv/bin/activate
```

To add more packages:

```bash
uv pip install <package>
```

## Resource Gathering Notes

### Search strategy

1. **Paper-finder (Semantic Scholar API)** — single targeted query
   "rainbow connection number random regular graphs" in diligent mode.
   Returned 184 ranked papers; top 5 covered the entire core area.
2. **arXiv API direct queries** — used to locate canonical arXiv IDs for
   each top paper (paper-finder gave Semantic Scholar URLs, not arXiv).
3. **Manual cross-checking** — verified each downloaded PDF actually
   matched the intended paper (caught three incorrect arXiv IDs returned
   by keyword search: `0707.1681`, `1404.6311`, `1411.7202` were all
   unrelated papers; the correct ones were located via more specific
   queries).

### Selection criteria

- Quality over quantity: 9 papers covering the foundational, state-of-
  the-art, threshold, hardness, and survey aspects.
- Prioritized:
  - Papers explicitly about `rc(G(n,r))` (Dudek et al., Kamčev et al.,
    Frieze–Tsourakakis, Molloy).
  - Threshold/hitting-time results that demonstrate "tight bounds"
    methodology (Heckel–Riordan).
  - Foundational worst-case bounds (Chandran et al., Krivelevich–Yuster,
    Caro et al. — cited via survey since not all on arXiv).
  - Surveys for context (Li–Sun 2011).

### Challenges encountered

- arXiv API rate-limiting (HTTP 429) during keyword search.
- Several keyword-search "hits" returned wrong papers under correct-
  looking IDs.
- Caro–Lev–Roditty–Tuza–Yuster (2008) and Krivelevich–Yuster (2010) are
  not on arXiv; for now we rely on the survey's citations and the
  comprehensive references in Dudek–Frieze–Tsourakakis.
- Molloy 2017 PDF retrieval failed — would need to download from
  Electron. J. Combin. site directly.

### What was *not* gathered

- The Wormald (1999) random-regular-graph survey — heavily cited but not
  on arXiv. Janson–Łuczak–Ruciński's textbook covers the same material.
- The Bollobás textbook on random graphs (cited for diameter results).
- Frieze–Molloy (2007) on Lovász-Local-Lemma edge-splitting — cited in
  Kamčev et al. proof, available but not separately needed.

If the proof construction phase needs these, they should be retrievable
via institutional access or the cited papers' bibliographies.

## Recommendations for Proof Construction

See `literature_review.md` §8 for detailed recommendations. In brief:

1. **First, clarify the hypothesis.** The stated form `rc = ⌈n/d⌉ + O(1)`
   is inconsistent with known theorems. The proof phase should treat the
   hypothesis as referring to one of:
   - (H-A) `rc(G(n,d)) = (1+o(1)) log n / log(d-1)` whp (tight constant).
   - (H-B) `rc(G(n,d)) = diam(G(n,d)) + O(1)` whp.
2. **Proof strategy: asymmetric edge-splitting.** Extend Kamčev–
   Krivelevich–Sudakov's approach using contiguity to get one
   high-diameter `G_1` carrying most of the rainbow paths, plus a thin
   `G_2` (e.g., Hamilton cycle) to fix the remaining pairs.
3. **Key prerequisites:** Diameter constant for `G(n,r)` (Bollobás);
   configuration-model contiguity (Robinson–Wormald); edge-splitting
   lemma (Kamčev et al. Lemma 2.1).
4. **Numerical experiments:** Use NetworkX to sample `G(n,r)` for
   `n = 10…30`, `r = 3, 4, 5, 6`; compute exact `rc` via brute force or
   ILP; plot `rc - diam` vs `n` to check whether `rc = diam + O(1)` is
   even plausible empirically.
5. **Potential obstacles:** Binary-tree obstruction at `r = 3`; loss of
   factor 2 in edge-splitting; second-moment dependence between rainbow
   paths through shared configuration-model edges.
