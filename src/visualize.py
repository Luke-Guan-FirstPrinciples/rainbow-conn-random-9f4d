"""
Generate plots from experimental data.

Produces:
  figures/rc_vs_n_by_d.png:        rc upper bound vs n, one curve per d
  figures/gap_vs_n.png:             rc - diam vs n, per d
  figures/ratio_vs_n.png:           rc / diam vs n, per d (where rc known)
  figures/bounds_comparison.png:    Theoretical bounds vs empirical for d = 4
  figures/diameter_scaling.png:     log-log of diam vs n, comparing to log_{d-1}(n)
"""

from __future__ import annotations

import csv
import math
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

PROJECT = Path(__file__).resolve().parent.parent
RESULTS = PROJECT / "results"
FIGURES = PROJECT / "figures"
FIGURES.mkdir(exist_ok=True, parents=True)


def load_records(path: Path) -> list[dict]:
    records = []
    if not path.exists():
        return records
    with path.open() as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            for key in ("n", "d", "trial", "diam", "rc_lower"):
                if row.get(key):
                    row[key] = int(row[key])
            for key in ("rc_upper", "rc_exact"):
                v = row.get(key)
                row[key] = int(v) if (v and v not in ("None", "", "null")) else None
            for key in ("elapsed_s",):
                v = row.get(key)
                row[key] = float(v) if v else 0.0
            records.append(row)
    return records


def group_by_d_n(records: list[dict], value_key: str) -> dict[int, list[tuple[int, float]]]:
    """Return d -> list of (n, mean value)."""
    by_dn = defaultdict(list)
    for r in records:
        v = r.get(value_key)
        if v is None:
            continue
        by_dn[(r["d"], r["n"])].append(v)
    result = defaultdict(list)
    for (d, n), vals in by_dn.items():
        result[d].append((n, sum(vals) / len(vals)))
    for d in result:
        result[d].sort()
    return result


def plot_rc_vs_n(records: list[dict]):
    by_d = group_by_d_n(records, "rc_upper")
    fig, ax = plt.subplots(figsize=(8, 5.5))
    colors = plt.cm.viridis
    ds = sorted(by_d)
    for i, d in enumerate(ds):
        ns_vals = by_d[d]
        ns = [x[0] for x in ns_vals]
        vs = [x[1] for x in ns_vals]
        ax.plot(ns, vs, "o-", color=colors(i / max(1, len(ds) - 1)),
                label=f"d = {d}")
    ax.set_xlabel("n (number of vertices)")
    ax.set_ylabel("rc(G_{n,d}) upper bound")
    ax.set_title("Rainbow connection (empirical upper bound) vs n")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIGURES / "rc_vs_n_by_d.png", dpi=120)
    plt.close(fig)


def plot_gap(records: list[dict]):
    """Plot rc_upper - diam vs n."""
    fig, ax = plt.subplots(figsize=(8, 5.5))
    by_dn = defaultdict(list)
    for r in records:
        if r["rc_upper"] is None:
            continue
        by_dn[(r["d"], r["n"])].append(r["rc_upper"] - r["diam"])
    by_d_summary = defaultdict(list)
    for (d, n), gaps in by_dn.items():
        by_d_summary[d].append((n, sum(gaps) / len(gaps), max(gaps), min(gaps)))
    for d in sorted(by_d_summary):
        items = sorted(by_d_summary[d])
        ns = [x[0] for x in items]
        means = [x[1] for x in items]
        mx = [x[2] for x in items]
        ax.plot(ns, means, "o-", label=f"d={d} (mean)")
        ax.plot(ns, mx, "x--", alpha=0.5, label=f"d={d} (max)")
    ax.set_xlabel("n")
    ax.set_ylabel("rc_upper - diam(G)")
    ax.set_title("Additive gap rc - diam (empirical upper bound minus diameter)")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIGURES / "gap_vs_n.png", dpi=120)
    plt.close(fig)


def plot_ratio(records: list[dict]):
    """Plot rc/diam vs n where rc is exact OR an upper bound."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))
    # Left: ratio with rc_upper
    by_dn = defaultdict(list)
    for r in records:
        if r["rc_upper"] is None or r["diam"] == 0:
            continue
        by_dn[(r["d"], r["n"])].append(r["rc_upper"] / r["diam"])
    by_d = defaultdict(list)
    for (d, n), vs in by_dn.items():
        by_d[d].append((n, sum(vs) / len(vs)))
    for d in sorted(by_d):
        items = sorted(by_d[d])
        ns = [x[0] for x in items]
        rs = [x[1] for x in items]
        axes[0].plot(ns, rs, "o-", label=f"d={d}")
    axes[0].axhline(1.0, color="k", linestyle="--", alpha=0.5, label="1 (diam)")
    axes[0].axhline(2.0, color="r", linestyle="--", alpha=0.5, label="2 (KKS)")
    axes[0].set_xlabel("n")
    axes[0].set_ylabel("rc / diam (upper-bound based)")
    axes[0].set_title("Empirical rc(upper bound) / diam(G_{n,d})")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.3)

    # Right: ratio with rc_exact
    by_dn = defaultdict(list)
    for r in records:
        if r["rc_exact"] is None or r["diam"] == 0:
            continue
        by_dn[(r["d"], r["n"])].append(r["rc_exact"] / r["diam"])
    by_d = defaultdict(list)
    for (d, n), vs in by_dn.items():
        by_d[d].append((n, sum(vs) / len(vs)))
    for d in sorted(by_d):
        items = sorted(by_d[d])
        ns = [x[0] for x in items]
        rs = [x[1] for x in items]
        axes[1].plot(ns, rs, "o-", label=f"d={d}")
    axes[1].axhline(1.0, color="k", linestyle="--", alpha=0.5, label="1 (diam)")
    axes[1].axhline(2.0, color="r", linestyle="--", alpha=0.5, label="2 (KKS)")
    axes[1].set_xlabel("n")
    axes[1].set_ylabel("rc(exact) / diam")
    axes[1].set_title("Exact rc/diam (small graphs)")
    axes[1].legend(fontsize=8)
    axes[1].grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIGURES / "ratio_vs_n.png", dpi=120)
    plt.close(fig)


def plot_bounds_comparison(records: list[dict], diam_records: list[dict]):
    """For each d, plot diameter (empirical), KKS-style 2*log_{d/2-1}(n) bound,
    rc_upper (empirical), and rc_exact (where available)."""
    fig, ax = plt.subplots(figsize=(9, 6))
    # Combine large-scale diameter records
    all_recs = records + diam_records
    by_dn = defaultdict(list)
    for r in all_recs:
        by_dn[(r["d"], r["n"])].append(r["diam"])
    # Choose d in {4, 6, 8}
    target_ds = [4, 6, 8]
    colors = ["tab:blue", "tab:orange", "tab:green"]
    for d, color in zip(target_ds, colors):
        items = sorted([(n, sum(vs)/len(vs)) for (dd, n), vs in by_dn.items() if dd == d])
        if not items:
            continue
        ns = [x[0] for x in items]
        diams = [x[1] for x in items]
        ax.plot(ns, diams, "o-", color=color, label=f"d={d} diam(G) empirical")
        # Lower bound: log_{d-1}(n)
        lb = [math.log(n) / math.log(d - 1) for n in ns]
        ax.plot(ns, lb, ":", color=color, alpha=0.5,
                label=f"d={d} log(n)/log(d-1)")
        # KKS-style upper bound from Thm 4.1: 2 log(n) / log(floor(d/2)-1)
        if d // 2 - 1 >= 2:
            ub = [2 * math.log(n) / math.log(d // 2 - 1) for n in ns]
            ax.plot(ns, ub, "--", color=color, alpha=0.7,
                    label=f"d={d} Thm 4.1: 2log(n)/log(⌊d/2⌋-1)")
    ax.set_xlabel("n")
    ax.set_ylabel("colors / distance")
    ax.set_title("Empirical diameter vs theoretical bounds")
    ax.legend(fontsize=8, loc="upper left")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIGURES / "bounds_comparison.png", dpi=120)
    plt.close(fig)


def plot_diameter_scaling(records: list[dict], diam_records: list[dict]):
    """log(diam) vs log(n), comparing to log_{d-1}(n)."""
    fig, ax = plt.subplots(figsize=(8, 5.5))
    all_recs = records + diam_records
    by_d = defaultdict(list)
    for r in all_recs:
        by_d[r["d"]].append((r["n"], r["diam"]))
    for d in sorted(by_d):
        pts = sorted(by_d[d])
        # Average by n
        by_n = defaultdict(list)
        for n, dm in pts:
            by_n[n].append(dm)
        ns = sorted(by_n)
        diams = [sum(by_n[n]) / len(by_n[n]) for n in ns]
        ax.plot(ns, diams, "o-", label=f"d={d} mean diam")
        # Theoretical log_{d-1}(n)
        if d >= 3:
            theo = [math.log(n) / math.log(d - 1) for n in ns]
            ax.plot(ns, theo, ":", alpha=0.5, label=f"d={d}: log(n)/log(d-1)")
    ax.set_xscale("log")
    ax.set_xlabel("n (log scale)")
    ax.set_ylabel("diam(G_{n,d})")
    ax.set_title("Diameter scaling: empirical vs log_{d-1}(n)")
    ax.legend(fontsize=7, ncol=2)
    ax.grid(alpha=0.3, which="both")
    fig.tight_layout()
    fig.savefig(FIGURES / "diameter_scaling.png", dpi=120)
    plt.close(fig)


def plot_theoretical_constants():
    """Plot the constant C(d) = 2 log(d-1)/log(⌊d/2⌋-1) for d=6..50.

    This is the bound ratio rc/diam given by Thm 4.1.
    """
    ds = list(range(6, 51))
    fig, ax = plt.subplots(figsize=(8, 5.5))
    cs = [2 * math.log(d - 1) / math.log(d // 2 - 1) for d in ds]
    ax.plot(ds, cs, "o-", label="2log(d-1)/log(⌊d/2⌋-1) [Thm 4.1]")
    ax.axhline(2.0, color="k", linestyle="--", alpha=0.5, label="limit = 2")
    ax.axhline(1.0, color="g", linestyle="--", alpha=0.5, label="conjectured limit = 1")
    ax.set_xlabel("d")
    ax.set_ylabel("upper bound on rc/diam ratio")
    ax.set_title("Theoretical bound on rc/diam from Theorem 4.1, vs lower bound 1")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIGURES / "theoretical_constant_vs_d.png", dpi=120)
    plt.close(fig)


def main():
    records = load_records(RESULTS / "empirical.csv")
    diam_records = load_records(RESULTS / "diameter_scaling.csv")
    print(f"Loaded {len(records)} records, {len(diam_records)} diameter-only records")

    plot_rc_vs_n(records)
    plot_gap(records)
    plot_ratio(records)
    plot_bounds_comparison(records, diam_records)
    plot_diameter_scaling(records, diam_records)
    plot_theoretical_constants()
    print(f"Saved 6 figures to {FIGURES}")


if __name__ == "__main__":
    main()
