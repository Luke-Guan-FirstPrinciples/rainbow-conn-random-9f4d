# Literature Review — Rainbow Connection of Random Regular Graphs

## 0. Preliminary note on the research specification

The research-topic specification supplies two arXiv identifiers
(`1005.1665`, `1101.5428`). These IDs correspond to papers on directly
estimating non-classicality (quantum optics) and the computing of digital
ecosystems, respectively — **both unrelated to rainbow connection**. They
appear to be placeholder errors. The actual literature on this problem is
catalogued below.

A more serious issue: **the stated hypothesis
`rc(G) = ⌈n/d⌉ + O(1)` is mathematically inconsistent with established
results.** Kamčev, Krivelevich and Sudakov (2015) proved
`rc(G(n,r)) ≤ c · log n / log r` w.h.p. for `r ≥ 5`. For fixed `d ≥ 3`,
`log n / log d = o(n/d)`, so `n/d` cannot be the leading order. The
trivial lower bound is `rc(G) ≥ diam(G) ~ log n / log(d-1)`. So the
true asymptotic is `rc(G(n,r)) = Θ(log n / log(r-1))`, not `Θ(n/d)`.

The bound `rc(G) ≤ 3n/(δ+1) + 3` (Chandran–Das–Rajendraprasad–Varma) is
the *worst-case* bound over all graphs of minimum degree `δ`, attained by
sparse "barbell"-like constructions. Random regular graphs have logarithmic
diameter — they are far from these extremal constructions.

The proof construction phase should re-examine the hypothesis. A
plausible intended hypothesis is one of:
- **(H-A) Constant-factor tightness.** `rc(G(n,d)) = (1+o(1)) · log n /
  log(d-1)` w.h.p. (i.e. matches `diam(G)` asymptotically). Open
  question: tighten the multiplicative constant `c` in Kamčev–
  Krivelevich–Sudakov to 1.
- **(H-B) Diameter equality.** `rc(G(n,d)) = diam(G(n,d)) + O(1)` w.h.p.
  (Heckel–Riordan-style, but in the regular setting). Open.
- **(H-C) A different model.** The given formula might refer to a
  different parameter or graph model (e.g. random `d`-out graphs, where
  `n/d` could conceivably appear).

The literature below is written for (H-A) and (H-B), since they are the
versions consistent with the existing bounds and would constitute genuine
research advances.

---

## 1. Research area overview

The **rainbow connection number** `rc(G)` of a connected graph `G`,
introduced by Chartrand, Johns, McKeon, and Zhang (2008), is the minimum
number of colors needed in an edge-coloring of `G` so that every pair of
vertices is connected by a path with no two edges sharing a color
("rainbow path").

For `G = G(n,r)` (the uniform random `r`-regular graph on `n` vertices,
`r` fixed, `n → ∞`), the diameter is known to be `(1+o(1)) log n /
log(r-1)` w.h.p., so `rc(G(n,r)) ≥ (1+o(1)) log n / log(r-1)` trivially.
The question of an asymptotically matching upper bound was raised by
Caro–Lev–Roditty–Tuza–Yuster (2008) and has been refined by several
groups.

---

## 2. Key definitions

**Definition 1 (Rainbow edge coloring).** An edge coloring
`c : E(G) → ℕ` is a *rainbow coloring* of `G` if for every `u, v ∈ V(G)`
there is a path from `u` to `v` whose edges all receive distinct colors.

**Definition 2 (Rainbow connection number).** The rainbow connection
number `rc(G)` is the smallest `k` such that there exists a rainbow
coloring of `G` with `k` colors.

**Definition 3 (Strong rainbow connection).** `src(G)` is the minimum
number of colors such that every pair is connected by a *rainbow
geodesic* (rainbow path of length exactly `d(u,v)`). One has
`diam(G) ≤ rc(G) ≤ src(G) ≤ |E(G)|`.

**Definition 4 (Rainbow `k`-connectivity).** `rc_k(G)` is the minimum
number of colors such that any two vertices are joined by at least `k`
internally disjoint rainbow paths.

**Definition 5 (Rainbow vertex-connection).** `rvc(G)` is the analogue
for vertex colorings (rainbow path = distinct *internal* vertex colors).
`rvc` and `rc` are incomparable in general (Krivelevich–Yuster 2010).

**Definition 6 (Random `r`-regular graph `G(n,r)`).** Uniform on the set
of simple `r`-regular graphs on `[n]`. The standard tool is the
**configuration model** of Bollobás (1980): pair up `rn` configuration
points uniformly at random; condition on simplicity (positive
probability when `r = O(1)`). Any property occurring w.h.p. in the
configuration model occurs w.h.p. in `G(n,r)`.

**Definition 7 (`k`-th power of line graph).** For coloring methods, one
often works with `Γ = H^{k}` where `H` is the line graph of `G`. Two
edges `e, f` are adjacent in `Γ` iff they are within distance `k` (in
the line-graph metric, i.e. `k-1` intervening vertices). Maximum degree
of `Γ` in a `d`-regular graph is `≤ 2((d-1) + (d-1)² + … +
(d-1)^{k-1}) ≤ (d-1)^k` (Dudek–Frieze–Tsourakakis Eq. (2)).

---

## 3. Key papers

### Paper 1 — Dudek, Frieze, Tsourakakis (2014)
- **Title:** Rainbow Connection of Random Regular Graphs
- **arXiv:** 1311.2299
- **Main theorem (Theorem 1):** For fixed `r ≥ 4`, w.h.p.
  `rc(G(n,r)) = O(log n)`. (Best possible up to a multiplicative
  constant, since `diam(G(n,r)) = (1+o(1)) log_{r-1} n` w.h.p.)
- **Conjecture:** The same holds for `r = 3`. (Subsequently confirmed by
  Molloy 2017.)
- **Proof techniques:** Random palette + "two-step BFS" strategy with
  the configuration model. Key elements:
  1. **Distance-`k_r` proper coloring.** Set
     `k_r = log_{r-1}(K_1 log n)`. Use `q = ⌈K_1² r log n⌉` colors and
     greedily color edges so that any two edges within distance `k_r` get
     different colors. The maximum number of edges within distance `k_r`
     of any edge is `≤ (r-1)^{k_r} = K_1 log n`.
  2. **Tree-like BFS-balls.** For each `x ∈ V`, let `T_x` = subgraph
     induced by vertices within distance `k_r`. By the
     *density-of-small-sets lemma* (Lemma 5), w.h.p. `T_x` is a tree
     for all but `log^{O(1)} n` vertices, and contains ≤ 1 cycle for
     all `x`.
  3. **Pairing leaves between two BFS trees (Lemmas 2, 3, Cor. 4).**
     For rainbow `r`-ary trees `T_1, T_2` of `L` levels with
     `d = r-1 ≥ 3`, the number of leaf pairs `(u, v)` for which
     `P(u, T_1) ∪ P(v, T_2)` is rainbow is `≥ d^{2L}/4` (Lemma 2).
     Cor. 4 yields sets `S_i ⊆ L_i` of size `≥ d^L/10` and a bijection
     `f : S_1 → S_2` with `P(x, T_1) ∪ P(f(x), T_2)` rainbow.
     **The d ≥ 3 condition is essential**: for `d = 2`, the analogous
     bound is `O(2^L)` not `Ω(2^{2L})` (the `r = 3` obstruction).
  4. **Tree-growth phase.** Grow the BFS trees from `T_x, T_y` until
     they have `n^{1/20}` leaves, pruning so that every root-to-leaf
     path is rainbow (and paths in `T_y` are rainbow w.r.t. matched
     paths in `T_x`). Show via Chernoff/binomial domination that growth
     does not stall (loss to non-rainbow extensions or vertex overlap
     is small).
  5. **Connecting via random matching.** From `n^{1/21}` independent
     leaves in `T_x` and `T_y`, grow BFS trees of `n^{3/5}` leaves;
     show w.h.p. each pair is connected by an edge. The connecting
     path is rainbow with positive probability (key estimate
     `Pr[c(e) = x | rest] ≤ 2/q`, Eq. (13), which is what allows the
     conditional union bound).
- **Open problems posed:**
  - `r → ∞` regime (handled in part by Kim–Vu sandwiching).
  - Determine the hidden constant in `O(log n)`.
- **Relevance:** This is the central reference. Any improvement to
  `(1+o(1)) log n / log(r-1)` would have to refine *both* the
  tree-coloring lemma (Lemma 2) and the random-matching step.

### Paper 2 — Kamčev, Krivelevich, Sudakov (2015)
- **Title:** Some Remarks on Rainbow Connectivity
- **arXiv:** 1501.00821
- **Main theorem (Theorem 1.2):** There exists an absolute constant `c`
  such that for `r ≥ 5`, `rc(G(n,r)) ≤ c log n / log r` w.h.p.
- **Vertex analogue (Theorem 1.4):** `rvc(G(n,r)) ≤ c log n / log r`
  w.h.p. for `r ≥ 28`.
- **Proof technique — the "splitting lemma" (Lemma 2.1):**
  > If `G` has two connected spanning subgraphs `G_1, G_2` with
  > `|E(G_1) ∩ E(G_2)| ≤ c`, then `rc(G) ≤ diam(G_1) + diam(G_2) + c`.

  Coloring strategy: color the `c` common edges with private colors;
  on `G_i` color all edges between BFS-distance class `j-1` and `j` from
  a chosen root with one color `a_j` (resp. `b_j`). Each `G_i`
  contributes its diameter to the palette.
- **Application to `G(n,r)`:** Use contiguity of random-regular models:
  `G(n, r₁+r₂) ≈ G(n,r₁) ⊕ G(n,r₂)` and `G(n,r+2) ≈ G(n,r) ⊕ H_n`
  (Hamilton cycle). For `r ≥ 6`, sample `G_1 ∈ G(n,r_1)`, `G_2 ∈
  G(n,r_2)` with `r_i ≈ r/2`. Each has diameter
  `(1+o(1)) log n / log(r_i - 1) ≤ c log n / (2 log r)`. The splitting
  lemma gives the result.
- **For `r = 5`:** Use `G(n,5) ≈ G(n,1) ⊕ H_n ⊕ H_n` plus a
  cycle-+-matching diameter lemma (Theorem 2.3) showing that the union
  of a cycle and a random matching of size `⌊n/4⌋` has diameter
  `O(log n)` w.h.p.
- **For `r = 3, 4`:** The contiguity trick requires two non-empty
  regular subgraphs of degree `≥ 1` (`r-1`-regular has odd-`rn`
  issues). The authors note their approach does not cover `r = 3, 4`
  directly. The Dudek–Frieze–Tsourakakis bound `O(log n)` still applies
  for `r ≥ 4`, and Molloy (2017) handles `r = 3`.
- **Relevance:** This is the **current state of the art** for
  random-regular rainbow connection — matching the diameter lower bound
  up to a constant. The conjectured hypothesis would tighten the
  constant `c` (presumably to 1, matching the diameter exactly up to
  `o(log n)` or `O(1)`).

### Paper 3 — Frieze, Tsourakakis (2012)
- **Title:** Rainbow Connection of Sparse Random Graphs
- **arXiv:** 1201.4603
- **Main theorem 1:** For `G(n,p)` with `p = (log n + ω)/n`, `ω → ∞`,
  `ω = o(log n)`: `rc(G) ~ max{Z_1, L}` w.h.p. where `L = log n /
  log log n` and `Z_1` is the number of degree-1 vertices.
- **Main theorem 2:** `rc(G(n,r)) = O(log^4 n)` for `r = 3` and
  `O(log^{2θ_r} n)` for `r ≥ 4`, where `θ_r = log(r-1)/log(r-2)`.
- **Proof techniques:**
  - Markov Chain Monte Carlo for the random regular graph coloring
    (an unusual ingredient for this area).
  - Distinguishing "large" (degree `≥ log n / 100`) and "small"
    vertices in `G(n,p)`.
- **Relevance:** Historical baseline. Their bound for random regular
  was superseded by Dudek–Frieze–Tsourakakis. The
  `rc(G(n,p)) ~ max{Z_1, diam}` result is the **prototype for tight
  rainbow connection bounds** and is the model the conjectured hypothesis
  may be aspiring to.

### Paper 4 — Molloy (2017)
- **Title:** A Note on the Rainbow Connection of Random Regular Graphs
- **Source:** Electronic Journal of Combinatorics (PDF not retrieved
  in our session — arXiv ID could not be located).
- **Main theorem:** `rc(G(n,3)) = O(log n)` w.h.p., completing the
  remaining case from Dudek–Frieze–Tsourakakis.
- **Relevance:** Closes the case `r = 3`. The proof technique handles
  the binary-tree obstruction (where Lemma 2 of DFT fails).

### Paper 5 — Caro, Lev, Roditty, Tuza, Yuster (2008)
- **Title:** On Rainbow Connection
- **Source:** Electron. J. Combin. 15 (not on arXiv).
- **Key results:**
  - `rc(G) ≤ (log δ / δ) · n · (1 + f(δ))` with `f(δ) → 0`.
  - Simpler bound: `rc(G) ≤ n · 4 log n + 3 / δ`.
  - `p = √(log n / n)` is the sharp (semi-sharp) threshold for `rc ≤ 2`
    in `G(n,p)`.
- **Relevance:** Foundational minimum-degree upper bound. The
  refinement chain `(log δ/δ)·n →(K–Y) 20n/δ →(CDRV) 3n/(δ+1) + 3` is
  the worst-case story for `δ`-regular graphs (random or not).

### Paper 6 — Krivelevich, Yuster (2010)
- **Title:** The Rainbow Connection of a Graph is (at most) Reciprocal
  to its Minimum Degree
- **Source:** J. Graph Theory (not on arXiv).
- **Main theorem:** `rc(G) ≤ 20 n / δ(G)` for connected `G`.
- **Relevance:** Cited as the prior best minimum-degree bound,
  superseded by Chandran et al.

### Paper 7 — Chandran, Das, Rajendraprasad, Varma (2012)
- **Title:** Rainbow Connection Number and Connected Dominating Sets
- **Source:** J. Graph Theory 71.
- **Main theorem:** `rc(G) ≤ 3n / (δ+1) + 3`, essentially optimal for
  *worst-case* `δ`-regular graphs.
- **Relevance:** This bound is what the original hypothesis seems to be
  confusing with random regular bounds. For random regular, the
  diameter is `Θ(log n)`, so `3n / (δ+1)` is a vastly weaker bound than
  the truth.

### Paper 8 — Heckel, Riordan (2013)
- **Title:** On the Threshold for Rainbow Connection Number `r` in
  Random Graphs
- **arXiv:** 1307.7747
- **Main theorem:** For fixed `r ≥ 3`, `p* = (C log n)^{1/r}/n^{1-1/r}`
  with `C = r^{r-2}/(r-2)!` is an *upper bound* for the sharp threshold
  for `{G : rc(G) ≤ r}`. Conjectured to be tight.
- **Heuristic lower bound (first-moment):** color `G(n,p)` randomly
  with `r` colors; expected `rainbow `r`-paths between `v, w`` is
  `≈ (r!/r^r) · n^{r-1} · p^r = (1 - 1/r) log n` at `p = p*`. Below
  threshold, expected number of uncovered pairs is positive.
- **Relevance:** Demonstrates *tight* rainbow connection bounds are
  achievable for `G(n,p)`. Methodology (random coloring + Poisson
  paradigm) is the right inspiration for "+O(1)"-style results.

### Paper 9 — Heckel, Riordan (2012)
- **Title:** The Hitting Time of Rainbow Connection Number Two
- **arXiv:** 1209.2981
- **Main theorem:** In the random-graph process, with probability 1,
  the hitting time for `rc = 2` equals the hitting time for `diam = 2`.
- **Relevance:** Quintessential "tight bound" result —
  `rc = diam`-up-to-constants are exactly the kind of refinement the
  research aim (in spirit) should target.

### Paper 10 — Li, Sun (2011/2017 survey)
- **arXiv:** 1101.5747
- A comprehensive overview of all variants: rc, src, rc_k, k-rainbow
  index, rvc, computational complexity.
- Useful for definitions, notation, and locating tangential results.

### Paper 11 — Chakraborty, Fischer, Matsliah, Yuster (2008/2011)
- **arXiv:** 0809.2493
- Deciding `rc(G) ≤ 2` is NP-complete; computing `rc(G)` is NP-hard.
- **Relevance:** Justifies why probabilistic bounds (rather than exact
  computation) are the only feasible approach for random graphs.

---

## 4. Known results — building blocks for a proof

| # | Result | Source | Statement |
|---|--------|--------|-----------|
| T1 | Diameter of `G(n,r)` | Bollobás | `diam(G(n,r)) = (1+o(1)) log_{r-1} n` w.h.p. |
| T2 | `rc ≥ diam` | Chartrand et al. 2008 | Trivial |
| T3 | Min-degree upper bound | Chandran et al. 2012 | `rc(G) ≤ 3n/(δ+1) + 3` |
| T4 | First `O(log n)` for random regular | Dudek–Frieze–Tsourakakis 2014 | `r ≥ 4`: `rc(G(n,r)) = O(log n)` w.h.p. |
| T5 | Tight in `r` constant | Kamčev–Krivelevich–Sudakov 2015 | `r ≥ 5`: `rc(G(n,r)) ≤ c · log n / log r` w.h.p. |
| T6 | `r = 3` case | Molloy 2017 | `rc(G(n,3)) = O(log n)` w.h.p. |
| T7 | Configuration-model contiguity | Wormald survey | `G(n, r₁+r₂) ≈ G(n,r₁) ⊕ G(n,r₂)`; `G(n,r+2) ≈ G(n,r) ⊕ H_n` |
| T8 | Edge-splitting lemma | Kamčev et al. 2015, Lemma 2.1 | `rc(G) ≤ diam(G_1) + diam(G_2) + |E_1 ∩ E_2|` |
| T9 | Frieze–Molloy edge-expander splitting | Frieze–Molloy 2007 | An `r`-regular graph of edge expansion Φ admits a 2-split into expanders, conditions stated in [3, Thm 2.2] |
| T10 | Diameter of cycle + random matching | Bollobás–Chung 1988 | Hamilton cycle + random perfect matching has diameter `(1+o(1)) log_2 n` w.h.p. |
| T11 | Density of small sets | Standard / DFT Lemma 5 | In `G(n,r)`, no `s ≤ (1/10) log_{r-1} n` vertex set spans `> s` edges; only `log^{O(1)} n` vertices have a short cycle through their BFS-`k_r` ball |
| T12 | Rainbow `r` threshold for `G(n,p)` | Heckel–Riordan 2013 | `p* = (r^{r-2}/(r-2)! · log n)^{1/r}/n^{1-1/r}` |
| T13 | Hitting-time equality | Heckel–Riordan 2012 | `rc = 2 = diam = 2` w.h.p. in the random-graph process |
| T14 | NP-hardness | Chakraborty et al. | Computing `rc(G)` is NP-hard; even `rc(G) ≤ 2` is NP-complete |
| T15 | Frieze–Tsourakakis sparse bound | Frieze–Tsourakakis 2012, Thm 1 | At connectivity threshold, `rc(G(n,p)) ~ max{Z_1, diam(G)}` |

---

## 5. Proof techniques catalog

### 5.1 Random coloring + tree growth (Dudek–Frieze–Tsourakakis)
- **Idea:** Build a proper coloring of `H^{k_r}` (the `k_r`-th power of
  the line graph) with `Θ(log n)` colors. For any pair `x, y`, grow BFS
  trees, prune to rainbow root-to-leaf paths, match leaves between the
  trees, find a connecting random edge.
- **Strengths:** Works for any fixed `r ≥ 4`; gives `O(log n)`.
- **Weaknesses:** Constants are large (`K_1², K_2 = K_1/10`); doesn't
  yield a tight constant or matching to `diam`.
- **Likely applicability for tight bound:** Sharpening the tree-coloring
  lemma (Lemma 2 / Corollary 4) is one route, but the binary-tree
  obstruction at `r = 3` indicates a fundamental loss in this method.

### 5.2 Edge-splitting (Kamčev–Krivelevich–Sudakov)
- **Idea:** Find `G_1, G_2 ⊆ G` connected spanning, nearly edge-disjoint,
  with small diameters; use disjoint palettes; the diameter of `G` is
  bounded by the sum of palette sizes.
- **Strengths:** Simple, immediately gives `c · log n / log r`.
- **Weaknesses:** Loses a factor of 2 (because each `G_i` has diameter
  roughly `log n / log(r/2)`, summing to `~ 2 log n / log r`, compared
  to the lower bound `log n / log(r-1)`). Doesn't give tight constants.
- **Likely applicability for tight bound:** Could be tightened by
  asymmetric splitting (one large `G_1`, one small `G_2` providing only
  a few "extra" edges to fix the few pairs whose `G_1` rainbow path
  fails). This may be the right paradigm to attempt
  `rc ≤ diam + O(1)`.

### 5.3 Random coloring + first/second moment (Heckel–Riordan)
- **Idea:** For a fixed palette of `r` colors, color uniformly at
  random; count the expected number of pairs `(u, v)` lacking a rainbow
  path. Use Poisson-paradigm concentration.
- **Strengths:** Yields *tight thresholds* in the dense `G(n,p)` regime.
- **Weaknesses:** For sparse random regular graphs the random palette
  size is `Θ(log n)` and the calculations are harder; the second moment
  involves intricate inclusion-exclusion over path systems.
- **Likely applicability for tight bound:** This is the route for
  `(1+o(1)) log n / log(r-1)` style results. The challenge is
  controlling the dependence between paths through the same
  configuration-model edges.

### 5.4 Configuration model + Chernoff (workhorse)
- **Idea:** All random-regular results above ultimately rest on (i) the
  configuration model of Bollobás, (ii) Chernoff bounds for binomially-
  dominated growth processes, (iii) careful pairing exposures so the
  remaining edges are conditionally uniform.
- **References:** Wormald survey [17 in DFT]; Janson–Łuczak–Ruciński
  textbook.

### 5.5 Contiguity of regular models
- `G(n, r₁+r₂) ≈ G(n,r₁) ⊕ G(n,r₂)` (Robinson–Wormald, Janson).
- `G(n,r+2) ≈ G(n,r) ⊕ H_n` (random Hamilton cycle decomposition).
- Allows transferring w.h.p. statements between models.

### 5.6 Sandwiching (Kim–Vu) for the `r = r(n) → ∞` regime
- `G(n, p)` can be sandwiched between `G(n, r_1)` and `G(n, r_2)` with
  `p · n ≈ r_1 ≈ r_2`; used to extend results from `G(n,p)` to dense
  random regular graphs.

---

## 6. Related open problems

1. **The hidden constant in DFT.** Dudek–Frieze–Tsourakakis: "Determining
   the hidden constant seems challenging." This is exactly the
   constant `c` in Kamčev–Krivelevich–Sudakov.
2. **Tight constant: `rc(G(n,r)) / diam(G(n,r)) → ?`** Is the ratio
   `→ 1`? `→ 2`? Some other limit? The Kamčev–Krivelevich–Sudakov split
   gives a ratio of `≈ 2` (each half-diameter sums); a tighter splitting
   or non-splitting argument is needed.
3. **`rc(G(n,r)) - diam(G(n,r))` bounded?** This is the spirit of
   `rc = diam + O(1)` analogous to Heckel–Riordan's hitting-time result.
4. **Range `r = r(n) → ∞`.** Already noted in DFT as future work; the
   Kim–Vu sandwiching helps but no clean statement exists.
5. **Conjecture 1 of Heckel–Riordan.** Lower-bound side of the `rc ≤ r`
   threshold for `G(n,p)`.
6. **Sharp constant for `rc(G) ≤ 3n/(δ+1)`.** Worst-case minimum-degree
   regime, separate from the random-regular question.

---

## 7. Gaps and opportunities

- **Gap 1: No matching `diam` lower bound improvement.** Every paper
  uses `rc ≥ diam` and never something stronger. A tighter `rc ≥
  diam + f(r)` for some `f` would be a novel contribution and might
  rule out the conjectured `+O(1)` form.
- **Gap 2: Edge-splitting wastes a factor of 2.** The Kamčev et al.
  bound is `c log n / log r` but the lower bound is `log n / log(r-1)`.
  For large `r`, `log r ≈ log(r-1)` and the constant `c` is the source
  of the gap. Likely value of `c`: from their proof, `c ≈ 2`. Closing
  this 2× gap (or reducing it to `1 + o(1)`) is the natural target.
- **Gap 3: Constructive vs. probabilistic colorings.** All current
  upper-bound proofs give *random* colorings. Could a deterministic
  construction exploit the local-tree-like structure of `G(n,r)` to
  match `diam` exactly?
- **Gap 4: `r → ∞`.** Bounds depend on `r` in non-uniform ways across
  papers. A unified statement parameterized by `r = r(n)` is missing.

---

## 8. Recommendations for proof strategy

Given the inconsistency of the literal hypothesis, the proof
construction phase should:

**Step 1 — Clarify the conjecture.** Establish whether the intended
result is:
- (H-A) `rc(G(n,d)) = (1+o(1)) log n / log(d-1)` w.h.p., or
- (H-B) `rc(G(n,d)) = diam(G(n,d)) + O(1)` w.h.p.,
- (other).

The conjecture as written (`⌈n/d⌉ + O(1)`) is provably false: even the
DFT 2014 bound `O(log n)` contradicts it for fixed `d`.

**Step 2 — Most promising route for (H-A).**
1. Start from Kamčev–Krivelevich–Sudakov's splitting lemma.
2. Use asymmetric splitting: `G_1` is the "main" expander providing all
   rainbow paths; `G_2` is a thin auxiliary subgraph (e.g., a Hamilton
   cycle).
3. Use the cycle-+-matching diameter bound (Bollobás–Chung) to control
   `diam(G_2)`.
4. Constants come from matching `diam(G_1) → log n / log(r_1 - 1)` and
   keeping `diam(G_2)` to `o(log n / log r)`.

**Step 3 — Most promising route for (H-B).**
1. Build on the DFT framework but use the *exact* diameter rather than
   `O(log n)`.
2. Use Poisson-paradigm second-moment arguments à la Heckel–Riordan to
   show that the expected number of pairs needing more than `diam + C`
   colors is `o(1)` for some constant `C`.

**Step 4 — Key lemmas to (re-)establish.**
- Diameter of `G(n,r)` with sharp `(1+o(1))` constant. [Available in
  Bollobás textbook and Wormald survey.]
- Distance-`k` proper coloring of line-graph powers (DFT Eq. (2), Lemma
  for greedy random palette).
- Configuration-model conditional uniformity of remaining pairings.
- Contiguity statements (Robinson–Wormald).
- Cycle-+-matching diameter (Bollobás–Chung 1988, Proposition 2.4 of
  Kamčev et al.).

**Step 5 — Potential obstacles.**
- The `r = 3` binary-tree obstruction (Figure 1 of DFT) — Alon's
  probabilistic argument gets `Ω(2^L)` not `Ω(2^{2L})` pairs.
- For tight constants, control over conditional dependence between
  rainbow paths (the second-moment computation).
- Edge expansion vs. vertex expansion mismatch in the
  contiguity-based splitting.

**Step 6 — Computational support (if useful).**
- Generate `G(n,r)` for small `n` (configuration model) via NetworkX;
  compute exact `rc(G)` via integer programming or brute force
  (NP-hard but feasible up to `n ≈ 30`).
- Compare empirical `rc(G(n,r))` with `diam(G(n,r))` to check the
  `O(1)`-gap conjecture before attempting a proof.
- Sage has `rainbow_connection_number` in some versions.

---

## 9. Notation conventions

- `[n] = {1, 2, …, n}`.
- `G = G(n, r)`: uniform random simple `r`-regular graph on `[n]`.
- `G(n, p)`: Erdős–Rényi binomial random graph.
- `rc(G)`: edge rainbow connection number.
- `rvc(G)`: vertex rainbow connection number.
- `src(G)`: strong rainbow connection number.
- `diam(G)`: diameter (number of edges in a longest shortest path).
- `δ(G), Δ(G)`: min, max degree.
- `Z_1 = Z_1(G)`: number of degree-1 vertices.
- w.h.p. (`whp`): with probability `→ 1` as `n → ∞`.
- `B ⊕ B'`: edge-disjoint union of independent random graphs.
- `≈`: contiguous in the random-graph sense.
- `log` without base: natural log (DFT convention) — note Kamčev et al.
  also use this; check each paper.

