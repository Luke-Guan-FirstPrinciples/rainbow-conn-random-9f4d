# Empirical Summary: rc(G) for Random Regular Graphs

Each row aggregates `trials` independent samples of `G_{n,d}`.
`gap_upper` = rc_upper - diam (from random search).
`gap_exact` = rc_exact - diam (from exhaustive search; only for small n).

| n | d | trials | diam_mean | rc_upper_mean | rc_exact_mean | rc_exact_count | gap_upper_mean | gap_upper_max | gap_exact_mean | gap_exact_max |
|---|---|--------|-----------|----------------|----------------|-----------------|------------------|------------------|-------------------|-------------------|
| 6 | 3 | 3 | 2.0 | 2.0 | 2.0 | 3 | 0.0 | 0 | 0.0 | 0 |
| 6 | 4 | 3 | 2.0 | 2.0 | 2.0 | 3 | 0.0 | 0 | 0.0 | 0 |
| 6 | 5 | 3 | 1.0 | 1.0 | 1.0 | 3 | 0.0 | 0 | 0.0 | 0 |
| 8 | 3 | 3 | 2.667 | 3.0 | 3.0 | 3 | 0.333 | 1 | 0.333 | 1 |
| 8 | 4 | 3 | 2.0 | 2.0 | 2.0 | 3 | 0.0 | 0 | 0.0 | 0 |
| 8 | 5 | 3 | 2.0 | 2.0 | 2.0 | 3 | 0.0 | 0 | 0.0 | 0 |
| 10 | 3 | 3 | 3.0 | 3.333 | 3.0 | 3 | 0.333 | 1 | 0.0 | 0 |
| 10 | 4 | 3 | 2.667 | 3.0 | None | 0 | 0.333 | 1 | None | None |
| 10 | 5 | 3 | 2.0 | 2.0 | 2.0 | 2 | 0.0 | 0 | 0.0 | 0 |
| 12 | 3 | 2 | 3.5 | 5.0 | None | 0 | 1.5 | 2 | None | None |
| 12 | 4 | 2 | 3.0 | 3.0 | None | 0 | 0.0 | 0 | None | None |
| 12 | 5 | 2 | 2.5 | 3.0 | None | 0 | 0.5 | 1 | None | None |
| 12 | 6 | 2 | 2.0 | 2.0 | None | 0 | 0.0 | 0 | None | None |
| 14 | 3 | 2 | 4.0 | 5.5 | None | 0 | 1.5 | 2 | None | None |
| 14 | 4 | 2 | 3.0 | 4.0 | None | 0 | 1.0 | 1 | None | None |
| 14 | 5 | 2 | 3.0 | 3.0 | None | 0 | 0.0 | 0 | None | None |
| 14 | 6 | 2 | 2.0 | 3.0 | None | 0 | 1.0 | 1 | None | None |
| 16 | 3 | 2 | 4.5 | 6.5 | None | 0 | 2.0 | 2 | None | None |
| 16 | 4 | 2 | 3.0 | 4.0 | None | 0 | 1.0 | 1 | None | None |
| 16 | 5 | 2 | 3.0 | 3.0 | None | 0 | 0.0 | 0 | None | None |
| 16 | 6 | 2 | 3.0 | 3.0 | None | 0 | 0.0 | 0 | None | None |
| 20 | 3 | 2 | 4.5 | 7.5 | None | 0 | 3.0 | 3 | None | None |
| 20 | 4 | 2 | 4.0 | 5.0 | None | 0 | 1.0 | 1 | None | None |
| 20 | 5 | 2 | 3.0 | 4.0 | None | 0 | 1.0 | 1 | None | None |
| 20 | 6 | 2 | 3.0 | 3.0 | None | 0 | 0.0 | 0 | None | None |