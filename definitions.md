# Definitions and Notation

All graphs are finite, simple, and connected unless otherwise stated.
We write `[n] = {1, 2, ..., n}` and `log` for the natural logarithm.

## Graph-theoretic notation

- **`V(G), E(G)`**: vertex and edge sets of `G`. Write `|V(G)| = n` and
  `|E(G)| = m`.
- **`d_G(v)`**: degree of `v` in `G`. If all degrees equal `d` we say `G` is
  **`d`-regular**.
- **`δ(G), Δ(G)`**: minimum and maximum degree.
- **`d_G(u, v)`**: graph distance between `u` and `v` (number of edges in a
  shortest `u, v`-path).
- **`diam(G) = max_{u, v} d_G(u, v)`**: diameter.
- **`N_G(v) = {u : uv ∈ E(G)}`**: open neighborhood.
- **`B_G(v, k) = {u : d_G(u, v) ≤ k}`**: closed ball of radius `k`.
- **BFS tree from `s` in `G`**: any spanning tree obtained by a breadth-first
  search rooted at `s`; every leaf `v` lies at depth `d_G(s, v)`, so the tree
  has depth `≤ diam(G)`.

## Edge colorings

- **Edge coloring**: a map `c : E(G) → ℕ`. The number of colors is
  `|c(E(G))|`. Distinct edges may receive the same color (the coloring need
  not be proper).
- **Rainbow path** (relative to `c`): a path `P = e_1 e_2 ... e_ℓ` such that
  `c(e_i) ≠ c(e_j)` for all `i ≠ j`.
- **Rainbow coloring**: an edge coloring such that for every `u, v ∈ V(G)`
  there is a rainbow `u, v`-path.
- **Rainbow connection number**:
  `rc(G) := min { k ∈ ℕ : G has a rainbow coloring with k colors }`.

We always have `diam(G) ≤ rc(G) ≤ m`.

## Random regular graphs

Let `d ≥ 1` be fixed and let `n` be large enough that `dn` is even.

- **`G_{n, d}`** is the **uniform random `d`-regular graph** on vertex set `[n]`:
  a uniformly chosen element of the set of simple `d`-regular labeled graphs on `[n]`.
- **Configuration model `G^*_{n, d}`** (Bollobás 1980): for each `v ∈ [n]` take `d`
  half-edges (configuration points); pair the `dn` points uniformly at random into
  `dn/2` pairs; each pair becomes an edge. The resulting multigraph is
  `G^*_{n, d}`. The conditional distribution of `G^*_{n, d}` given simplicity
  is exactly `G_{n, d}`, and `Pr[G^*_{n, d} \text{ is simple}] \to e^{-(d^2-1)/4}`
  as `n \to \infty` (Bollobás 1980, Wormald 1999). Consequently, any property
  holding w.h.p. in `G^*_{n, d}` holds w.h.p. in `G_{n, d}`.
- **`G_{n, d_1} \oplus G_{n, d_2}`**: edge-disjoint union of two independent
  samples. Strictly, one samples sequentially in the configuration model and
  conditions on the union being simple (this is the standard convention; see
  Janson 1995, Robinson–Wormald 1994).

We use the following asymptotic conventions, all relative to `n \to \infty` with
`d ≥ 3` fixed:
- **w.h.p.** ("with high probability"): probability `\to 1`.
- `f(n) = o(g(n))`, `f \ll g`: `f(n)/g(n) \to 0`.
- `f(n) = O(g(n))`: there exists `C` with `|f(n)| ≤ C |g(n)|` for all large `n`.

## Contiguity

Two sequences of probability measures `(P_n)`, `(Q_n)` on the same space are
**contiguous**, written `P_n \approx Q_n`, if for every sequence of events
`A_n`, `P_n(A_n) \to 0 \iff Q_n(A_n) \to 0`. The key consequence: if a property
holds w.h.p. under `P_n`, it holds w.h.p. under `Q_n`.

The contiguity facts we use are:

(C1) **Sum decomposition** (Robinson–Wormald 1994, Janson 1995):
   For fixed `d_1, d_2 ≥ 1`, the laws of `G_{n, d_1+d_2}` and
   `G_{n, d_1} \oplus G_{n, d_2}` are contiguous (subject to `n(d_1+d_2)` even).

(C2) **Hamilton-cycle decomposition** (Janson 1995): For fixed `d ≥ 1`, the
   law of `G_{n, d+2}` is contiguous with that of `G_{n, d} \oplus H_n` where
   `H_n` is a uniformly random Hamilton cycle on `[n]`. (Used implicitly only.)

## Splitting notation

For an edge-disjoint pair `G_1, G_2` of connected spanning subgraphs of `G`
with `V(G_1) = V(G_2) = V(G)`, write:
- `E_1 = E(G_1)`, `E_2 = E(G_2)`, `E_{12} = E_1 \cap E_2` (intersection if not
  edge-disjoint).
- `T_i` = a fixed BFS spanning tree of `G_i` rooted at some `s_i ∈ V(G)`;
  `depth(T_i) ≤ diam(G_i)`.
- `\ell_i(v) = d_{G_i}(s_i, v)`: depth of `v` in `T_i`.

## Standing assumptions

Unless otherwise stated:
- `d ≥ 3` is a fixed integer.
- `n \to \infty` along values for which `nd` is even (or both `nd_1, nd_2` are even
  in split arguments).
- Statements "w.h.p." refer to probability `\to 1` as `n \to \infty`.
