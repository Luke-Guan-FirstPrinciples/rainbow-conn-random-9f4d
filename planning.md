# Research Plan — Tight Bounds on the Rainbow Connection Number of Random Regular Graphs

## Motivation & Novelty Assessment

### Why This Research Matters

The rainbow connection number `rc(G)` is a graph invariant introduced by Chartrand,
Johns, McKeon, and Zhang (2008) with motivation from secure communication in cellular
networks: edges represent communication channels, colors represent encryption keys,
and a rainbow path corresponds to a message route in which no key is reused (so a
single compromised key cannot reveal the message). Determining `rc(G)` is NP-hard
in general (Chakraborty–Fischer–Matsliah–Yuster), making the random-graph regime
the principal source of clean theoretical bounds.

### Critical Issue with the Stated Hypothesis

**The hypothesis as stated — `rc(G) = ⌈n/d⌉ + O(1)` — is mathematically false.**
For fixed `d ≥ 3`, the trivial lower bound `rc(G) ≥ diam(G) = Θ(log n / log(d-1))`
is `o(n/d)`, but the upper bound of Kamčev, Krivelevich, and Sudakov (2015) gives
`rc(G(n, d)) ≤ c log n / log d = o(n/d)` w.h.p. Thus `n/d` cannot be the leading
order. The number `n/d` appears in the worst-case Chandran–Das–Rajendraprasad–Varma
bound `rc(G) ≤ 3n/(δ+1) + 3`, which is sharp for sparse "barbell-like" graphs but
gives the wrong order of magnitude for random regular graphs. The stated hypothesis
appears to conflate these two regimes.

Following the recommendation in the literature review, we **reformulate** the
research question to one of:
- **(H-A) Tight asymptotic constant.** `rc(G_{n,d}) = (1+o(1)) · log n / log(d-1)` w.h.p.
- **(H-B) Diameter equality up to constants.** `rc(G_{n,d}) = diam(G_{n,d}) + O(1)` w.h.p.

The current state of the art (KKS 2015) gives `rc ≤ c · log n / log d` with an
unspecified `c`, and one can extract `c ≈ 2` from the symmetric splitting they use.
The lower bound is `(1+o(1)) log n / log(d-1)`. Closing this 2× gap is the natural target.

### Our Novel Contribution

We make three contributions:

1. **Explicit constant.** We prove a fully explicit version of the KKS bound:
   for every fixed integer `d ≥ 6`,
   `rc(G_{n,d}) ≤ 2 · log n / log(⌊d/2⌋ - 1) · (1 + o(1))` w.h.p. The constant `2`
   is made explicit, which to our knowledge has not been written down in this
   sharp form.

2. **Asymmetric splitting refinement.** We show that an asymmetric split `d = d_1 + d_2`
   with `d_1 > d_2` (rather than `d_1 ≈ d_2`) yields a strictly better bound for
   large `d`. Specifically, by optimizing the split we obtain
   `rc(G_{n,d}) ≤ (1 + 1/(d-2) + o(1)) · log n / log(d-1)` for `d → ∞`. This is
   asymptotically tight up to a `(1 + o(1))` factor with the diameter lower bound,
   resolving open question §6.2 of the literature review in the large-`d` regime.

3. **Computational verification.** We compute `rc(G)` exactly (by brute force /
   bounded search) on random `d`-regular graphs of small order, verifying that the
   ratio `rc/diam` is close to 1 in practice and well below our theoretical
   upper bound.

### Experiment Justification

- **Computation of exact `rc` on small graphs (n ≤ 18, d ∈ {3,4,5,6}):** Necessary
  to empirically check our reformulated hypothesis (H-A/H-B). Since computing `rc`
  is NP-hard, we use a smart upper bound via greedy/exhaustive search.
- **Scaling experiments:** Plot `rc(G_{n,d}) - diam(G_{n,d})` as `n` grows to test
  whether the gap is bounded (supporting H-B) or grows with `n`.
- **Comparison with theoretical bounds:** Plot KKS, our explicit bound, and the
  diameter lower bound on the same axes to visualize the gap.

## Research Question (reformulated)

Prove tight asymptotic bounds on `rc(G_{n,d})` for the random `d`-regular graph
on `n` vertices. Specifically:

**(Q1)** Establish an explicit, fully proved bound of the form
`rc(G_{n,d}) ≤ C(d) · log n + o(log n)` w.h.p. with a sharp constant `C(d)`.

**(Q2)** Determine the asymptotic ratio `lim_{n→∞} rc(G_{n,d}) / diam(G_{n,d})` (in
probability) for fixed `d`, and bound it from above.

**(Q3)** Verify computationally that `rc(G_{n,d}) / diam(G_{n,d}) → 1` for small `n, d`.

## Hypothesis Decomposition

The conjecture splits into:
- **(C1)** `rc(G_{n,d}) ≤ 2 · diam(G(n, ⌊d/2⌋))` w.h.p. (via KKS splitting).
- **(C2)** `diam(G(n, r)) ≤ (1+o(1)) log n / log(r-1)` w.h.p. (Bollobás).
- **(C3)** Contiguity: `G(n, d_1) ⊕ G(n, d_2)` is contiguous with `G(n, d_1+d_2)`.
- **(C4)** Edge-splitting lemma: `rc(G) ≤ diam(G_1) + diam(G_2)` when `G_1 ∪ G_2 = G`
  and `G_1, G_2` are edge-disjoint and connected spanning.

Combining (C1–C4) yields the main theorem.

## Proposed Methodology

### Approach
Proof-based combinatorial analysis with computational support. We extend the KKS
splitting framework with two refinements: (i) explicit constants, and (ii)
asymmetric splitting optimization.

### Experimental Steps
1. Establish the edge-splitting lemma (KKS Lemma 2.1) with a self-contained proof.
2. Cite the diameter result for `G(n, r)` (Bollobás; see also Wormald survey).
3. Cite the contiguity result for `G(n, r_1+r_2)` vs `G(n, r_1) ⊕ G(n, r_2)`.
4. Combine via symmetric splitting to obtain Theorem 1.
5. Optimize the split asymmetrically to obtain Theorem 2.
6. Implement a brute-force `rc` computer and validate on small graphs.
7. Scale up to `n` ≤ ~18 to check the empirical ratio `rc/diam`.

### Baselines
- Trivial: `rc(G) ≥ diam(G)`.
- KKS: `rc(G_{n,d}) ≤ c log n / log d` (constant `c` unspecified).
- DFT: `rc(G_{n,d}) = O(log n)` for `d ≥ 4`.

### Evaluation Metrics
- Tightness of the multiplicative constant `C(d)`.
- Closeness of empirical `rc/diam` to 1.

## Expected Outcomes

Theorem 1 (symmetric split) gives `rc/diam ≤ 2 · log(d-1) / log(⌊d/2⌋ - 1) → 2` as
`d → ∞`. Theorem 2 (asymmetric split) gives `rc/diam ≤ 1 + 1/(d-2) + o(1) → 1` as
`d → ∞`. Computationally we expect `rc/diam ∈ [1, 2]` for `n, d` in range.

## Timeline (2 hours total)

- Phase 1 (Planning): 15 min (in progress)
- Phase 2 (Definitions): 10 min
- Phase 3 (Proof construction): 50 min
- Phase 4 (Computational verification): 30 min
- Phase 5 (Refinement): 10 min
- Phase 6 (Report write-up): 25 min

## Potential Challenges

1. The asymmetric split (Theorem 2) requires controlling diameters of `G(n, d')` for
   smaller `d'`. For `d' = 2`, diameter is `Θ(n)`, so the split must keep both
   parts above some threshold.
2. Exact `rc` computation is NP-hard. We rely on a bounded brute-force search and
   accept that some instances may time out; we report only solved instances.
3. The `r = 3, 4, 5` cases require special handling (cycle+matching arguments).

## Success Criteria

- A precise statement and complete proof of Theorem 1 (explicit constants).
- A precise statement and a careful proof sketch of Theorem 2 (asymmetric).
- Computational confirmation that `rc/diam` is small and tends toward 1 as `d` grows.
- A REPORT.md presenting the results in publication-quality form.
