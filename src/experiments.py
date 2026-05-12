"""
Empirical experiments on random regular graphs.

For each (n, d) with d in {3,4,5,6,7,8} and n in a range, we:
- Sample multiple random d-regular graphs.
- Compute diam(G).
- Compute an upper bound on rc(G) via random + BFS-greedy strategies.
- For small n (<= 14), compute rc(G) exactly (with a time budget).
- Record (diam, rc_lower, rc_upper) per graph.

Output saved to results/empirical.csv and results/empirical_summary.md.
"""

from __future__ import annotations

import csv
import json
import math
import random
import time
from pathlib import Path

import networkx as nx

from rainbow_connection import rc_exact, rc_bracket, is_rainbow_coloring, rc_upper_bound_random


RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"
RESULTS_DIR.mkdir(exist_ok=True, parents=True)
FIGURES_DIR = Path(__file__).resolve().parent.parent / "figures"
FIGURES_DIR.mkdir(exist_ok=True, parents=True)


def make_random_regular(n: int, d: int, seed: int) -> nx.Graph:
    """Generate a random d-regular graph, retrying on disconnect."""
    rng = random.Random(seed)
    for attempt in range(50):
        s = rng.randint(0, 2**30)
        try:
            G = nx.random_regular_graph(d, n, seed=s)
        except Exception:
            continue
        if nx.is_connected(G):
            return G
    raise RuntimeError(f"Could not generate connected G({n}, {d})")


def run_experiment(n_values: list[int], d_values: list[int], trials: int,
                   exact_max_n: int = 12, exact_time_budget: float = 20.0,
                   bracket_k_max_factor: float = 3.0) -> list[dict]:
    """
    Run experiments, returning per-trial results.

    For n <= exact_max_n we attempt to compute rc(G) exactly.
    For all (n, d) we always bracket rc(G) via diam(G) (lower) and a random
    upper bound search.
    """
    records = []
    for d in d_values:
        for n in n_values:
            if n * d % 2 == 1:
                continue  # not realizable
            if n <= d:
                continue  # only complete graph; trivial
            for trial in range(trials):
                seed = 1000 * d + 10 * n + trial
                start = time.time()
                G = make_random_regular(n, d, seed=seed)
                diam = nx.diameter(G)

                # Quick brackets first
                k_search_max = max(diam + 4, int(bracket_k_max_factor * diam) + 1)
                k_search_max = min(k_search_max, G.number_of_edges())
                _, rc_upper = rc_bracket(G, k_search_max=k_search_max, trials=600)

                # Exact for small graphs
                rc_exact_val = None
                if n <= exact_max_n:
                    rc_exact_val = rc_exact(G, k_min=diam, k_max=rc_upper,
                                             time_limit_per_k=exact_time_budget)
                elapsed = time.time() - start

                record = {
                    "n": n,
                    "d": d,
                    "trial": trial,
                    "diam": diam,
                    "rc_lower": diam,
                    "rc_upper": rc_upper,
                    "rc_exact": rc_exact_val,
                    "elapsed_s": round(elapsed, 3),
                }
                records.append(record)
                print(f"  n={n:3d} d={d} trial={trial}: diam={diam}, rc∈[{diam},{rc_upper}], rc_exact={rc_exact_val}, t={elapsed:.2f}s")
    return records


def save_records(records: list[dict], csv_path: Path):
    if not records:
        return
    keys = list(records[0].keys())
    with csv_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=keys)
        writer.writeheader()
        writer.writerows(records)


def summarize_records(records: list[dict]) -> dict:
    """Aggregate by (n, d): mean diam, mean rc bracket, gap statistics."""
    from collections import defaultdict
    by_nd: dict[tuple[int, int], list[dict]] = defaultdict(list)
    for r in records:
        by_nd[(r["n"], r["d"])].append(r)

    summary = []
    for (n, d), rs in sorted(by_nd.items()):
        diams = [r["diam"] for r in rs]
        uppers = [r["rc_upper"] for r in rs]
        exacts = [r["rc_exact"] for r in rs if r["rc_exact"] is not None]
        gaps_upper = [r["rc_upper"] - r["diam"] for r in rs]
        gaps_exact = [r["rc_exact"] - r["diam"] for r in rs if r["rc_exact"] is not None]
        summary.append({
            "n": n,
            "d": d,
            "trials": len(rs),
            "diam_mean": round(sum(diams) / len(diams), 3),
            "rc_upper_mean": round(sum(uppers) / len(uppers), 3),
            "rc_exact_mean": (round(sum(exacts) / len(exacts), 3)
                              if exacts else None),
            "rc_exact_count": len(exacts),
            "gap_upper_mean": round(sum(gaps_upper) / len(gaps_upper), 3),
            "gap_upper_max": max(gaps_upper),
            "gap_exact_mean": (round(sum(gaps_exact) / len(gaps_exact), 3)
                               if gaps_exact else None),
            "gap_exact_max": max(gaps_exact) if gaps_exact else None,
        })
    return summary


def write_summary_md(summary: list[dict], path: Path):
    lines = ["# Empirical Summary: rc(G) for Random Regular Graphs", ""]
    lines.append("Each row aggregates `trials` independent samples of `G_{n,d}`.")
    lines.append("`gap_upper` = rc_upper - diam (from random search).")
    lines.append("`gap_exact` = rc_exact - diam (from exhaustive search; only for small n).")
    lines.append("")
    lines.append("| n | d | trials | diam_mean | rc_upper_mean | rc_exact_mean | rc_exact_count | gap_upper_mean | gap_upper_max | gap_exact_mean | gap_exact_max |")
    lines.append("|---|---|--------|-----------|----------------|----------------|-----------------|------------------|------------------|-------------------|-------------------|")
    for s in summary:
        lines.append(f"| {s['n']} | {s['d']} | {s['trials']} | {s['diam_mean']} | {s['rc_upper_mean']} | {s['rc_exact_mean']} | {s['rc_exact_count']} | {s['gap_upper_mean']} | {s['gap_upper_max']} | {s['gap_exact_mean']} | {s['gap_exact_max']} |")
    path.write_text("\n".join(lines))


def main():
    import sys
    sys.stdout.reconfigure(line_buffering=True)

    print("=" * 70)
    print("Experiment 1: Small graphs with EXACT rc computation")
    print("=" * 70)
    # Small graphs, exact rc feasible (n*d must be even)
    small_records = run_experiment(
        n_values=[6, 8, 10],
        d_values=[3, 4, 5],
        trials=3,
        exact_max_n=10,
        exact_time_budget=5.0,
        bracket_k_max_factor=2.0,
    )

    print()
    print("=" * 70)
    print("Experiment 2: Medium graphs with UPPER BOUND only")
    print("=" * 70)
    medium_records = run_experiment(
        n_values=[12, 14, 16, 20],
        d_values=[3, 4, 5, 6],
        trials=2,
        exact_max_n=0,
        exact_time_budget=5.0,
        bracket_k_max_factor=2.5,
    )

    print()
    print("=" * 70)
    print("Experiment 3: Larger graphs - scaling diameter only")
    print("=" * 70)
    large_records = []
    for d in [3, 4, 5, 6, 8, 10]:
        for n in [30, 50, 80, 120, 200, 300]:
            if n * d % 2:
                continue
            for trial in range(3):
                seed = 100000 + 1000 * d + 10 * n + trial
                G = make_random_regular(n, d, seed=seed)
                diam = nx.diameter(G)
                large_records.append({
                    "n": n, "d": d, "trial": trial,
                    "diam": diam,
                    "rc_lower": diam,
                    "rc_upper": None,
                    "rc_exact": None,
                    "elapsed_s": 0.0,
                })
                print(f"  n={n} d={d} trial={trial}: diam={diam}")

    all_records = small_records + medium_records + large_records
    save_records(all_records, RESULTS_DIR / "empirical.csv")

    # Build summaries (small + medium only — large has no rc info)
    summary = summarize_records(small_records + medium_records)
    write_summary_md(summary, RESULTS_DIR / "empirical_summary.md")

    # Also save diameter-only data separately
    save_records(large_records, RESULTS_DIR / "diameter_scaling.csv")

    print()
    print(f"Saved {len(all_records)} records to results/empirical.csv")
    print(f"Saved summary to results/empirical_summary.md")


if __name__ == "__main__":
    main()
