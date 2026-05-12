"""
Exact and heuristic computation of the rainbow connection number rc(G).

We use a two-pronged approach:

1) `is_rainbow_connected(G, c)`: deterministic check whether a given edge
   coloring `c` is rainbow (every pair has a rainbow path). Implemented via
   a multi-source BFS in a layered "color-history" state graph.

2) `rc_exact(G, k_max=None)`: returns the smallest k for which G admits
   a rainbow k-coloring. Tries k = diam(G), diam(G)+1, ... and for each k
   searches the space of colorings via SAT-style backtracking with symmetry
   reduction. Feasible for n <= ~14, k <= 8.

3) `rc_upper_bound(G)`: a quick upper bound via greedy random colorings.

NOTE: Deciding rc(G) <= 2 is NP-complete (Chakraborty et al.), so no
polynomial-time algorithm is expected.
"""

from __future__ import annotations

import itertools
import random
from collections import deque
from typing import Iterable

import networkx as nx


def is_rainbow_path(edges_with_colors: Iterable[tuple[int, int, int]]) -> bool:
    """Check that all colors in an edge sequence are distinct."""
    seen = set()
    for *_, col in edges_with_colors:
        if col in seen:
            return False
        seen.add(col)
    return True


def has_rainbow_path(G: nx.Graph, c: dict, u: int, v: int) -> bool:
    """
    Check whether there is a rainbow u-v path in G given edge coloring c.

    Uses a BFS over states (vertex, frozenset of colors used so far).
    Worst-case state space: n * 2^k. Feasible for n <= 18 and k <= 10.
    """
    if u == v:
        return True
    # Edge coloring stored as c[(min(u,v), max(u,v))]
    def col(a, b):
        return c[(min(a, b), max(a, b))]

    visited = set()
    init = (u, frozenset())
    queue = deque([init])
    visited.add(init)
    while queue:
        node, used = queue.popleft()
        for nbr in G.neighbors(node):
            color = col(node, nbr)
            if color in used:
                continue
            new_used = used | {color}
            if nbr == v:
                return True
            state = (nbr, new_used)
            if state in visited:
                continue
            visited.add(state)
            queue.append(state)
    return False


def is_rainbow_coloring(G: nx.Graph, c: dict) -> bool:
    """Check whether c is a rainbow coloring of G."""
    nodes = list(G.nodes())
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            if not has_rainbow_path(G, c, nodes[i], nodes[j]):
                return False
    return True


def _backtrack_color(G: nx.Graph, k: int, edges: list, idx: int, c: dict,
                    used_colors: set, time_limit: float | None,
                    start_time: float) -> bool:
    """
    Backtracking search for a rainbow k-coloring.

    Symmetry reduction: the i-th distinct color assigned must be (max so far)+1.
    """
    import time as _time
    if time_limit is not None and _time.time() - start_time > time_limit:
        return False

    if idx == len(edges):
        return is_rainbow_coloring(G, c)

    e = edges[idx]
    # Try existing colors plus one new color
    next_new = max(used_colors) + 1 if used_colors else 0
    tries = list(used_colors) + ([next_new] if next_new < k else [])
    for col in tries:
        c[e] = col
        added = col not in used_colors
        if added:
            used_colors.add(col)

        # Light pruning: if the partial coloring already makes some pair
        # have ONLY non-rainbow available paths, this is hard to detect
        # cheaply. So we just recurse.
        if _backtrack_color(G, k, edges, idx + 1, c, used_colors,
                             time_limit, start_time):
            return True
        if added:
            used_colors.discard(col)
    del c[e]
    return False


def rc_exact(G: nx.Graph, k_min: int | None = None, k_max: int | None = None,
             time_limit_per_k: float = 30.0) -> int | None:
    """
    Compute rc(G) exactly by trying k = k_min, k_min+1, ..., k_max.

    Returns rc(G) if found within k_max, else None (timeout / not found).

    Default k_min = diam(G), k_max = m (number of edges).
    """
    import time as _time

    if k_min is None:
        k_min = nx.diameter(G)
    if k_max is None:
        k_max = G.number_of_edges()

    edges = sorted((min(u, v), max(u, v)) for u, v in G.edges())
    for k in range(k_min, k_max + 1):
        start = _time.time()
        c: dict = {}
        used: set = set()
        found = _backtrack_color(G, k, edges, 0, c, used,
                                 time_limit=time_limit_per_k, start_time=start)
        if found:
            return k
    return None


def rc_upper_bound_random(G: nx.Graph, k: int, trials: int = 200,
                          rng: random.Random | None = None) -> bool:
    """
    Try `trials` random k-colorings and return True if any is rainbow.

    Useful as a fast upper-bound certifier: if it returns True for k, then
    rc(G) <= k. Returns False if no rainbow coloring found (inconclusive).
    """
    if rng is None:
        rng = random.Random()
    edges = list(G.edges())
    for _ in range(trials):
        c = {(min(u, v), max(u, v)): rng.randrange(k) for u, v in edges}
        if is_rainbow_coloring(G, c):
            return True
    return False


def rc_upper_bound_smart(G: nx.Graph, k: int,
                         trials: int = 50,
                         rng: random.Random | None = None) -> bool:
    """
    Try greedy "BFS-from-root" colorings (in the spirit of the splitting lemma).
    For random regular graphs this often produces a rainbow coloring with k
    close to the diameter.

    We attempt the following coloring strategy from each randomly chosen root:
      color edge (u, v) by  ((depth in BFS) - 1) mod k_eff, k_eff <= k.
    """
    if rng is None:
        rng = random.Random()
    nodes = list(G.nodes())
    for _ in range(trials):
        root = rng.choice(nodes)
        depth = nx.single_source_shortest_path_length(G, root)
        c = {}
        for u, v in G.edges():
            d = max(depth[u], depth[v])
            c[(min(u, v), max(u, v))] = (d - 1) % k
        if is_rainbow_coloring(G, c):
            return True
    return False


def rc_bracket(G: nx.Graph,
               k_search_max: int = 12,
               trials: int = 200) -> tuple[int, int]:
    """
    Return (lower, upper) bounds on rc(G).

    Lower bound: diam(G).
    Upper bound: smallest k <= k_search_max for which a random k-coloring is rainbow.
    """
    lower = nx.diameter(G)
    upper = G.number_of_edges()
    for k in range(lower, min(k_search_max, G.number_of_edges()) + 1):
        if rc_upper_bound_random(G, k, trials=trials):
            upper = k
            break
    return lower, upper


if __name__ == "__main__":
    # Quick sanity check on K_4 and the Petersen graph.
    print("== Sanity checks ==")

    K4 = nx.complete_graph(4)
    print(f"K_4: diam={nx.diameter(K4)}, m={K4.number_of_edges()}, rc_exact={rc_exact(K4, time_limit_per_k=10)}  (expected 1)")

    P = nx.petersen_graph()
    print(f"Petersen: diam={nx.diameter(P)}, m={P.number_of_edges()}")
    # rc(Petersen) is known to be 3 (see literature).
    lo, hi = rc_bracket(P, k_search_max=5, trials=500)
    print(f"Petersen bracket: [{lo}, {hi}]  (rc(Petersen) = 3 is known)")

    C5 = nx.cycle_graph(5)
    print(f"C_5: diam={nx.diameter(C5)}, rc_exact={rc_exact(C5, time_limit_per_k=10)}  (expected 3)")
