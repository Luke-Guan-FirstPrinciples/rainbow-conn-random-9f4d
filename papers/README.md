# Downloaded Papers

Papers gathered for "Tight Bounds on the Rainbow Connection Number of Random
Regular Graphs". All are on arXiv (open access).

The two arXiv IDs given in the original research-topic specification
(`1005.1665`, `1101.5428`) point to papers on quantum optics and digital
ecosystems respectively — they are unrelated to rainbow connection and
appear to be placeholder mistakes. The papers below are the actual
state-of-the-art literature for the problem.

## Core papers (deep-read)

1. **Dudek, Frieze, Tsourakakis (2014)** — `dudek_frieze_tsourakakis_2013_rainbow_random_regular.pdf`
   - arXiv: 1311.2299
   - Proves `rc(G(n,r)) = O(log n)` w.h.p. for fixed `r ≥ 4` — the central
     paper. Diameter is `~ log_{r-1} n` so the bound is tight up to a
     constant. Conjectures the same for `r = 3`.

2. **Frieze, Tsourakakis (2012)** — `frieze_tsourakakis_2012_rainbow_sparse_random.pdf`
   - arXiv: 1201.4603
   - Earlier random-regular bound `rc(G(n,r)) = O(log^{2θ_r} n)` (θ_r =
     log(r-1)/log(r-2)); also gives the asymptotically tight result
     `rc(G(n,p)) ~ max{Z_1, diam(G)}` at the connectivity threshold.

3. **Kamčev, Krivelevich, Sudakov (2015)** — `kamcev_krivelevich_sudakov_2015_rainbow_remarks.pdf`
   - arXiv: 1501.00821
   - Key improvement: simple edge-splitting lemma proves
     `rc(G(n,r)) ≤ c·log n / log r` w.h.p. for `r ≥ 5`. This matches the
     diameter lower bound `(1+o(1)) log n / log(r-1)` up to a multiplicative
     constant — currently the tightest known result.

4. **Molloy (2017)** — *not on arXiv under the IDs we tried*. Title:
   "A Note on the Rainbow Connection of Random Regular Graphs" — proves
   `rc(G(n,3)) = O(log n)`, completing the case `r = 3` left open by [1].
   Cited in the literature review; PDF retrieval failed (arXiv IDs found by
   keyword search were unrelated papers).

5. **Li, Sun (2011)** — `li_sun_2017_rainbow_survey.pdf`
   - arXiv: 1101.5747
   - Comprehensive survey; defines variants (strong rainbow connection,
     rainbow k-connectivity, k-rainbow index, rainbow vertex-connection).
     The 2017 update by Li & Sun is published in a journal; this v2 (Feb
     2011) is the closest open-access version.

## Supporting / context papers

6. **Heckel, Riordan (2013)** — `heckel_2013_threshold_rainbow_connection.pdf`
   - arXiv: 1307.7747
   - Sharp threshold for `rc(G(n,p)) ≤ r` in Erdős–Rényi graphs;
     `p* = (C log n)^{1/r}/n^{1-1/r}` with `C = r^{r-2}/(r-2)!`. Useful for
     understanding what "tight" means in the random-graph rainbow-connection
     setting.

7. **Heckel, Riordan (2012)** — `heckel_riordan_2012_hitting_time_rainbow.pdf`
   - arXiv: 1209.2981
   - Hitting-time result: `rc = 2` and `diam = 2` coincide w.h.p. in `G(n,p)`.

8. **Chakraborty, Fischer, Matsliah, Yuster (2008)** — `chen_lih_li_2008_hardness_rainbow.pdf`
   - arXiv: 0809.2493
   - Computing `rc(G)` is NP-hard. Filename label is misleading (it's
     Chakraborty et al., not Chen-Lih-Li); kept as-is to avoid breaking
     references.

9. **Bradshaw, Mohar (2021)** — `anastos_frieze_2021_rainbow_connectivity_threshold.pdf`
   - arXiv: 2107.05670
   - Rainbow connectivity threshold for families of random graphs (multi-
     graph rainbow setting). Filename label is wrong; kept as-is.

10. **Han, Yuan (2023)** — `dudek_english_frieze_2023_rainbow_thresholds.pdf`
    - arXiv: 2310.03974
    - Recent threshold result for rainbow structures in random graphs.
      Filename label is wrong; kept as-is.

## Manifest

`pages/` contains 3-page chunks of the core papers (1, 2, 3, 5, 6) used for
deep-reading. Each paper has a `*_manifest.txt` listing page ranges.
