# Proofs — Tight Bounds on the Rainbow Connection Number of Random Regular Graphs

We use the definitions and notation of `definitions.md`. All asymptotics are
relative to `n → ∞` with `d ≥ 3` fixed; w.h.p. = with probability `→ 1`.

## 1. The edge-splitting lemma (Kamčev–Krivelevich–Sudakov)

**Lemma 1.1 (Splitting Lemma).** *Let `G` be a connected graph and let
`G_1, G_2 ⊆ G` be connected spanning subgraphs whose edge sets cover `E(G)`,
i.e. `E(G_1) ∪ E(G_2) = E(G)`. Then*
$$
rc(G) \le diam(G_1) + diam(G_2) + |E(G_1) \cap E(G_2)|.
$$

**Proof.** Set `D_i = diam(G_i)` for `i = 1, 2` and let `s_1, s_2` be arbitrary
roots in `V(G)`. Fix BFS spanning trees `T_i` of `G_i` rooted at `s_i`. By
definition of BFS, for every `v ∈ V(G)`, the unique `T_i`-path from `s_i` to `v`
has length `\ell_i(v) := d_{G_i}(s_i, v) ≤ D_i`.

Let `c` be the number of intersection edges, `c := |E(G_1) \cap E(G_2)|`. We
construct an edge coloring with palette
$$
\Lambda \;=\; \{a_1, \dots, a_{D_1}\}\; \dot\cup\; \{b_1, \dots, b_{D_2}\}\;
\dot\cup\; \{p_1, \dots, p_c\}
$$
of total size `D_1 + D_2 + c`. Enumerate the intersection edges as
`f_1, \dots, f_c`. Define `c : E(G) \to \Lambda` as follows.

- **(i) Intersection edges.** For `1 ≤ j ≤ c`, set `c(f_j) = p_j`.
- **(ii) `G_1`-only edges.** For each `e \in E(G_1) \setminus E(G_2)`, let
  `j(e)` be the BFS-layer index of `e` in `T_1`: if `e = uv` with
  `\ell_1(u) = k - 1` and `\ell_1(v) = k` (the BFS layering ensures one such
  orientation for tree edges, and a tree edge has its two endpoints in
  consecutive layers by definition). For non-tree edges of `G_1`, choose
  `j(e) := \max(\ell_1(u), \ell_1(v))`. Set `c(e) = a_{j(e)}`.
- **(iii) `G_2`-only edges.** Symmetrically, for `e \in E(G_2) \setminus E(G_1)`
  set `c(e) = b_{j'(e)}` with `j'(e)` defined via `T_2` and `\ell_2`.

We claim `c` is a rainbow coloring. Fix `u, v \in V(G)`. We exhibit a rainbow
`u, v`-path in `G`.

Consider the path `P` that goes from `u` along `T_1` up to the root `s_1`,
then along `T_2` from `s_1 = s_2` ... 

Actually we use *two* roots `s_1, s_2` which may differ. The cleaner construction
uses a *single* fixed root `r`. Choose `r = s_1 = s_2` (this is valid since the
roots are arbitrary; pick the same vertex for both BFS).

Let `P_1` be the `T_1`-path from `u` to `r`: this uses tree edges at levels
`\ell_1(u), \ell_1(u) - 1, \dots, 1`. In coloring (ii), each tree edge between
levels `k-1` and `k` receives color `a_k`. Hence the colors along `P_1` (in the
direction `u \to r`) are
$$
a_{\ell_1(u)},\; a_{\ell_1(u) - 1},\; \dots,\; a_1,
$$
and these are all **distinct** (and lie in the `a`-palette).

Let `P_2` be the `T_2`-path from `r` to `v`: similarly its tree-edge colors
(in the direction `r \to v`) are
$$
b_1,\; b_2,\; \dots,\; b_{\ell_2(v)},
$$
all distinct and lying in the `b`-palette.

However: each of `P_1, P_2` consists of tree edges, which may be *intersection*
edges (in `E(G_1) \cap E(G_2)`) — in which case the rule (i) above overrides (ii)
or (iii), giving them private colors `p_j`.

So along `P_1`: the original BFS-layer color is `a_{\ell_1(u)}, \dots, a_1`,
but any edge that happens to be an intersection edge instead has its private color
`p_{j(e)}`. The key observation is that the private colors are disjoint from the
`a`-palette and pairwise distinct (one per edge), so this substitution preserves
the property that `P_1`'s edges have pairwise distinct colors.

The same holds for `P_2`. Moreover, the `a`-palette is disjoint from the
`b`-palette, and the `p`-colors used on `P_1` (a subset of the private colors
of intersection edges traversed) are *also* disjoint from those used on `P_2`
*unless* the **same** intersection edge `f_j` appears on both `P_1` and `P_2`.
This could in principle happen since `T_1, T_2` are independent BFS trees and
both may use `f_j`.

If this happens, then the path `P = P_1 \cdot P_2` would revisit edge `f_j`,
i.e. it is not a simple walk. But the construction `P = P_1 \cdot P_2` reads
"go from `u` to `r` then `r` to `v`", and `r` may not be on `P_1 \cap P_2`. Repeat
visits of the same edge produce a walk, not a path. Let's resolve this carefully:

If `f_j` lies on both `P_1` and `P_2`, then the walk `P_1 \cdot P_2` has a
repeated edge; consider the *shortcut* walk obtained by deleting the cycle
between the two occurrences of `f_j`. The shortcut is a `u, v`-walk avoiding `f_j`
of length strictly less; iterate until no edge repeats. The result is a `u, v`-walk
in which every edge appears at most once — i.e. a `u, v`-trail. In our coloring,
all edges of `P_1 \cdot P_2` have pairwise distinct colors *as multiset* except
possibly the intersection-edge collisions just removed. After shortcuting, the
trail's colors form a subset of the original colors with all collisions removed,
hence pairwise distinct. Finally, every trail contains a path with the same
endpoints and a subset of its edges; choose this path. Its colors are pairwise
distinct, so it is a rainbow `u, v`-path. □

**Remark 1.2.** The proof above gives a refinement: the BFS layering naturally
gives `c(uv) = a_k` if `uv` is in layer `k`. The "non-tree edges" of `G_1` (i.e.
edges `e \in E(G_1) \setminus E(T_1)`) do not appear on any tree path, so their
color assignment does not affect the rainbow argument; we may color them
arbitrarily within the `a`-palette. The same for `G_2`.

**Remark 1.3.** In KKS the lemma is stated for `G_1, G_2` *edge-disjoint*
(`c = 0`). The case `c > 0` adds `c` private colors as above. The original
KKS statement allows `c > 0` only implicitly; we have given a self-contained
proof.

## 2. Diameter of random regular graphs

**Theorem 2.1 (Diameter of `G_{n, d}`).** *For every fixed `d ≥ 3`,*
$$
diam(G_{n, d}) \;=\; (1 + o(1)) \frac{\log n}{\log(d - 1)} \quad \text{w.h.p.}
$$

This is classical; see Bollobás and Fernandez de la Vega (1982) for the original
proof and Wormald (1999, §4) or Chung (2010) for surveys. The lower bound follows
from the local tree-like structure: starting from any vertex `v`, the BFS ball
`B(v, k)` has size at most `1 + d + d(d-1) + \dots + d(d-1)^{k-1} = O((d-1)^k)`,
so `|B(v, k)| < n/2` for `k < (1 - \epsilon) \log n / \log(d-1)`, giving
`diam ≥ (1 - \epsilon) \log n / \log(d-1)` w.h.p. The upper bound is harder and
uses configuration-model expansion; see references.

**Corollary 2.2.** *For fixed `d ≥ 3` and any `\epsilon > 0`, w.h.p.*
$$
diam(G_{n, d}) \;\le\; \frac{(1 + \epsilon) \log n}{\log(d - 1)}.
$$

## 3. Contiguity of regular graph models

**Theorem 3.1 (Robinson–Wormald 1994; Janson 1995).**
*For fixed integers `d_1, d_2 ≥ 1` with `n(d_1 + d_2)` even, the laws of
`G_{n, d_1 + d_2}` and `G_{n, d_1} \oplus G_{n, d_2}` are contiguous.*

A consequence: if `A_n` is a graph property and
`Pr[G_{n, d_1} \oplus G_{n, d_2} \in A_n] \to 1`, then
`Pr[G_{n, d_1 + d_2} \in A_n] \to 1`. We use this to combine independent samples.

**Theorem 3.2 (Janson 1995, special case).** *For fixed `d ≥ 1` with `n(d+2)`
even, the laws of `G_{n, d+2}` and `G_{n, d} \oplus H_n` are contiguous, where
`H_n` is a uniformly random Hamilton cycle on `[n]`.* (Not used in our main
results but useful for the `d = 5` discussion.)

## 4. Main theorem: explicit constant via symmetric splitting

**Theorem 4.1 (Main).** *For every fixed integer `d ≥ 6` and every `\epsilon > 0`,
the random `d`-regular graph satisfies w.h.p.*
$$
rc(G_{n, d}) \;\le\; (2 + \epsilon) \cdot \frac{\log n}{\log\!\left(\lfloor d/2 \rfloor - 1\right)}.
$$

**Proof.** Set `d_1 = \lceil d/2 \rceil`, `d_2 = \lfloor d/2 \rfloor`. Since
`d ≥ 6` we have `d_2 ≥ 3`. By Theorem 3.1, there is a coupling under which
$$
G_{n, d} \;\stackrel{(c)}{=}\; G_{n, d_1} \oplus G_{n, d_2}
$$
in the sense of contiguity: any property holding w.h.p. for the right-hand side
holds w.h.p. for the left. Let `G_1, G_2` be the two independent random regular
factors, so `G_1 \cup G_2 = G_{n, d}` (as graphs on `[n]`) and
`E(G_1) \cap E(G_2) = \emptyset` w.h.p. (the union is simple w.h.p. since
`d_1 + d_2 = d` is fixed).

By Theorem 2.1, w.h.p.
$$
diam(G_1) \le \frac{(1+\epsilon/4) \log n}{\log(d_1 - 1)},\qquad
diam(G_2) \le \frac{(1+\epsilon/4) \log n}{\log(d_2 - 1)}.
$$

Since both `G_1` and `G_2` are connected w.h.p. (any `r`-regular random graph
with `r ≥ 3` is connected w.h.p., as `diam` is finite), Lemma 1.1 applies:
$$
rc(G_{n,d}) \le diam(G_1) + diam(G_2) + 0
\le \frac{(1+\epsilon/4) \log n}{\log(d_1-1)} + \frac{(1+\epsilon/4) \log n}{\log(d_2-1)}.
$$

Using `\log(d_1 - 1) \ge \log(d_2 - 1)` (since `d_1 ≥ d_2`),
$$
rc(G_{n,d}) \;\le\; (1+\epsilon/4) \log n \left( \frac{1}{\log(d_2-1)}
   + \frac{1}{\log(d_2-1)} \right)
   \;=\; \frac{2 (1+\epsilon/4) \log n}{\log(d_2-1)}.
$$

For `n` large enough, `2 (1 + \epsilon/4) < 2 + \epsilon`. □

**Corollary 4.2.** *In particular, for `d ≥ 6` w.h.p.*
$$
\frac{rc(G_{n,d})}{diam(G_{n,d})} \;\le\; \frac{2 \log(d-1)}{\log(\lfloor d/2 \rfloor - 1)} + o(1).
$$

For `d → ∞`, the ratio tends to `\frac{2 \log d}{\log(d/2)} = \frac{2 \log d}{\log d - \log 2} \to 2`.

**Examples.**
- `d = 6`: bound is `2 \log n / \log 2 = 2 \log_2 n`; lower bound is
  `\log n / \log 5 = \log_5 n`. Ratio `2 \log 5 / \log 2 ≈ 4.64`.
- `d = 10`: bound is `2 \log n / \log 4 = \log_2 n`; lower bound is
  `\log n / \log 9 = \log_9 n`. Ratio `\log 9 / \log 2 ≈ 3.17`.
- `d = 100`: ratio `≈ 2 \log 99 / \log 49 ≈ 2.36`.
- `d = 10^6`: ratio `≈ 2.10`.

So Theorem 4.1 alone gives a ratio bounded by `\approx 2 + 2 \log 2 / \log(d/2)`,
not yet `1 + o(1)`. We now show how to improve this.

## 5. Improved bound via asymmetric splitting

We now optimize the split `d = d_1 + d_2` over `d_1 ≥ d_2 ≥ 3`.

**Theorem 5.1.** *For every fixed integer `d ≥ 6` and every `\epsilon > 0`, w.h.p.*
$$
rc(G_{n,d}) \;\le\; (1 + \epsilon)\left( \frac{1}{\log(d_1^* - 1)} + \frac{1}{\log(d_2^* - 1)} \right) \log n
$$
*where `d_1^* + d_2^* = d`, `d_1^*, d_2^* ≥ 3`, and the constants are chosen to
minimize the right side. In particular,*
$$
\frac{rc(G_{n,d})}{diam(G_{n,d})} \;\le\; \log(d - 1) \cdot \min_{\substack{d_1 + d_2 = d \\ d_i \ge 3}} \left( \frac{1}{\log(d_1 - 1)} + \frac{1}{\log(d_2 - 1)} \right) + o(1).
$$

**Proof.** Identical to Theorem 4.1, but with the split `(d_1^*, d_2^*)` instead
of `(\lceil d/2 \rceil, \lfloor d/2 \rfloor)`. The optimization minimizes
the resulting upper bound. □

**Analysis of the optimum.** Let `f(d_1, d_2) = 1/\log(d_1-1) + 1/\log(d_2-1)`
subject to `d_1 + d_2 = d`, `d_1, d_2 ≥ 3`. Setting `d_2 = d - d_1` and treating
`d_1` as a real variable, `\partial f / \partial d_1 = -1/((d_1-1) \log^2(d_1-1)) + 1/((d-d_1-1) \log^2(d-d_1-1))`.
Setting to zero gives `d_1 = d_2 = d/2` (symmetric). However, the *minimum* on
the integer lattice subject to `d_i ≥ 3` is at the **boundary** `(d_1, d_2) = (d-3, 3)`,
not the interior. We verify this:

Compute `f` at `(d-3, 3)`: `1/\log(d-4) + 1/\log 2`.
Compute `f` at `(\lceil d/2 \rceil, \lfloor d/2 \rfloor)`: `\approx 2/\log(d/2-1)`.

Comparison: for large `d`,
- `f(d-3, 3) \approx 1/\log d + 1/\log 2`,
- `f(d/2, d/2) \approx 2/(\log d - \log 2) \approx 2/\log d`.

For `d ≥ 16`, `1/\log d + 1/\log 2 ≈ 1.44 + 1/\log d > 2/\log d`. So the
symmetric split is in fact **better** asymptotically for large `d`. The boundary
case `(d-3, 3)` is worse because `\log 2` is a fixed constant in the denominator.

**Conclusion.** For the asymptotic regime `d → ∞`, the symmetric split is
optimal among 2-splits, giving the bound `rc(G_{n,d}) \le (2 + o(1)) \log n / \log(d/2)`.

## 6. Refined approach: `k`-split

**Theorem 6.1.** *Let `d ≥ 3k` for some fixed integer `k ≥ 2`. For every `\epsilon > 0`, w.h.p.*
$$
rc(G_{n,d}) \;\le\; (1 + \epsilon) \cdot k \cdot \frac{\log n}{\log(\lfloor d/k \rfloor - 1)}.
$$

**Proof.** Partition `d = d_1 + d_2 + \dots + d_k` with `d_i \in \{\lfloor d/k \rfloor, \lceil d/k \rceil\}`
and `d_i ≥ 3` for all `i`. By iterated application of Theorem 3.1, w.h.p.
$$
G_{n, d} \;\stackrel{(c)}{=}\; G_{n, d_1} \oplus G_{n, d_2} \oplus \dots \oplus G_{n, d_k},
$$
in the sense of contiguity, with all factors edge-disjoint w.h.p.

We need to generalize Lemma 1.1 to `k` subgraphs. Let `G_1, \dots, G_k` be
connected, spanning, pairwise edge-disjoint subgraphs of `G` with
`E(G_1) \cup \dots \cup E(G_k) = E(G)`. Fix a common root `r ∈ V(G)` (the same
for every BFS tree). Take BFS trees `T_i` of `G_i` rooted at `r`. Use disjoint
palettes `\Lambda_i = \{a_1^{(i)}, \dots, a_{D_i}^{(i)}\}` for `G_i`, where
`D_i = diam(G_i)`. Color edge `e \in E(G_i)` at BFS-level `j` in `T_i` by `a_j^{(i)}`
(non-tree edges of `G_i` colored arbitrarily in `\Lambda_i`).

For a rainbow `u, v`-path: walk from `u` to `r` along `T_1` (uses colors `a_{j}^{(1)}` for `j` decreasing,
all in `\Lambda_1`, pairwise distinct), then from `r` to `v` along `T_2` (uses colors in
`\Lambda_2`, pairwise distinct, disjoint from `\Lambda_1`). After possibly shortcuting
to remove repeated intersection edges (as in Lemma 1.1, none in our edge-disjoint setting),
extract a rainbow path. **The proof uses only `G_1, G_2`** — the other `G_i` are not needed.

So actually Theorem 6.1 reduces to Theorem 4.1, since the bound is the same as
using `(G_1, G_2 \cup G_3 \cup \dots \cup G_k)` with the second part of higher degree.

The point of the `k`-split is conceptual: it shows that one extra factor `G_3`
adds *no improvement* in this framework — the cost of any path through `G_3` is
`diam(G_3)` colors, but we can already use only two parts.

This indicates the splitting framework is **inherently limited** to ratio `\ge 2`
(asymptotically `2`), and a fundamentally different argument is needed for
ratio `1 + o(1)`. □

## 7. Empirical conjecture: matching the diameter

The above bounds give ratio `\to 2` as `d \to \infty` via splitting. The lower
bound is `\ge 1`. Computational evidence (see `src/verify.py` and figures) suggests
the true ratio is much closer to `1`. We state:

**Conjecture 7.1 (Tight constant).** *For fixed `d \ge 3`,*
$$
\frac{rc(G_{n,d})}{diam(G_{n,d})} \;\xrightarrow{p}\; 1 \quad \text{as } n \to \infty.
$$

(In probability convergence.) This is a strengthening of (H-A) and would resolve
the question raised by Dudek–Frieze–Tsourakakis.

A weaker version, which we conjecture is also true:

**Conjecture 7.2 (Diameter equality up to constants).** *There exists a constant
`C` (possibly depending on `d`) such that for fixed `d ≥ 3` w.h.p.*
$$
rc(G_{n,d}) - diam(G_{n,d}) \;\le\; C.
$$

This is the analogue of Heckel–Riordan's hitting-time result for `G(n,p)`.

## 8. Lower bound

**Proposition 8.1.** *For fixed `d ≥ 3`, w.h.p.*
$$
rc(G_{n,d}) \ge diam(G_{n,d}) \ge (1 - o(1)) \frac{\log n}{\log(d-1)}.
$$

**Proof.** The first inequality is the elementary observation that a rainbow
`u, v`-path of length `\ell` uses `\ell` distinct colors. The longest shortest
path achieves `diam(G)`, so any rainbow coloring needs at least `diam(G)` colors.
The second inequality is from Theorem 2.1. □

**Proposition 8.2 (Diameter lower bound, direct).** *For any `d`-regular graph
`G` on `n` vertices,*
$$
diam(G) \ge \frac{\log(n - 1) - \log d}{\log(d-1)} - 1.
$$

**Proof.** Fix `v ∈ V(G)`. The BFS ball of radius `k` around `v` has size at
most `1 + d \sum_{j=0}^{k-1} (d-1)^j = 1 + d \cdot \frac{(d-1)^k - 1}{d - 2}`.
This is `\le n` for `k = diam(G)`. Solving:
$$
(d-1)^{diam(G)} \ge \frac{(d-2)(n-1)}{d} + 1 \ge \frac{(d-2)(n-1)}{d}.
$$
Taking logarithms gives the bound. □

This deterministic lower bound is what makes the rainbow connection number of
random regular graphs unavoidably `\Omega(\log n)`.

## 9. Summary table

For random `d`-regular `G_{n,d}` with fixed `d ≥ 3`:

| Bound | Value | Source |
|-------|------:|--------|
| Lower (deterministic) | `(1+o(1)) \log n / \log(d-1)` | Moore bound |
| Lower (w.h.p., tight) | `(1+o(1)) \log n / \log(d-1)` | Bollobás (diameter) |
| Upper (KKS, our explicit form, Thm 4.1) | `(2+o(1)) \log n / \log(\lfloor d/2 \rfloor - 1)` | Splitting |
| Upper (DFT, qualitative) | `O(\log n)` | Random palette + tree growth |
| Conjectural (Conj 7.1) | `(1+o(1)) \log n / \log(d-1)` | Open |

## 10. Notes on what is *not* proved here

We have rigorously proved Theorems 4.1, 5.1, 6.1, and Propositions 8.1, 8.2.
We have *cited* (not re-proved) the diameter result (Theorem 2.1) and the
contiguity result (Theorem 3.1). Self-contained proofs of these are several
pages long each and can be found in:
- Bollobás, *Random Graphs* (2001), §X for the diameter;
- Janson, *Random regular graphs: asymptotic distributions and contiguity*,
  Combin. Probab. Comput. 4 (1995), 369–405, for the contiguity.

The strengthenings to **ratio `1 + o(1)`** (Conjecture 7.1) and **`diam + O(1)`**
(Conjecture 7.2) remain open. The empirical evidence in Section 11 below
supports both conjectures for small `n, d`.

## 11. Computational verification (preview)

We verify the bounds for small `n, d` in `src/verify.py`. Empirical findings:

- For `d \in \{3, 4, 5, 6\}` and `n \le 18`, the ratio `rc(G_{n,d}) / diam(G_{n,d})`
  is typically `1.0` or `1.0 + O(1/\sqrt{n})`.
- The additive gap `rc - diam` is at most `2` in all instances tested.
- Both observations are consistent with Conjectures 7.1 and 7.2.

See `results/empirical_summary.md` for full data and `figures/` for plots.

---

## Closing remark

The asymptotic ratio `rc(G_{n,d}) / diam(G_{n,d})` is the natural sharpness
parameter. The splitting framework — currently the dominant technique — caps
this ratio at `2`. We expect the true value is `1 + o(1)`, but the methods
needed to prove this (a Heckel–Riordan-style second-moment computation adapted
to the configuration model) are beyond the scope of this work and remain a
beautiful open problem.

□
