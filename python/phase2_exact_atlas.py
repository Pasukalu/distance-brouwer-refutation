"""Exact interval census of connected non-isomorphic NetworkX atlas graphs.

All spectral comparisons use rational isolating intervals, not floating-point
eigenvalues. The atlas supplies coverage; graph6 identifies its representatives.
Use --output PATH to export a deterministic JSON report of all violating ranks
and the corresponding rational prefix-sum and eigenvalue intervals.
"""

import argparse
from collections import Counter, defaultdict
import json
import math
from pathlib import Path

import networkx as nx
import numpy as np
import sympy as sp


EXPECTED = [
    (1, 0, 0, 0),
    (2, 0, 0, 0),
    (6, 2, 0, 0),
    (21, 6, 0, 0),
    (112, 19, 6, 6),
    (853, 61, 16, 16),
]
COUNT_FIELDS = (
    "connected",
    "DL",
    "DQ_question_1",
    "DQ_restatement_2026",
)


def root_intervals(A):
    poly = sp.Poly(sp.Matrix(A.tolist()).charpoly().as_expr())
    roots = [
        interval
        for interval, multiplicity in reversed(
            poly.intervals(eps=sp.Rational(1, 10**9))
        )
        for _ in range(multiplicity)
    ]
    if len(roots) != len(A):
        raise ValueError(f"expected {len(A)} real roots, isolated {len(roots)}")
    return roots


def matrices(g):
    # BFS distances are integers; no floating-point conversion is needed.
    nodelist = list(g)
    dd = dict(nx.all_pairs_shortest_path_length(g))
    d = np.array([[dd[u][v] for v in nodelist] for u in nodelist], dtype=int)
    return d, np.diag(d.sum(1)), int(d.sum() // 2), int(d.max())


def graph6(g):
    return nx.to_graph6_bytes(g, header=False).decode("ascii").rstrip("\n")


def prefix_intervals(roots, trace):
    """Intersect the direct prefix enclosure with that from the trace."""
    lower = [sp.S(0)]
    upper = [sp.S(0)]
    for lo, hi in roots:
        lower.append(lower[-1] + lo)
        upper.append(upper[-1] + hi)

    for rank in range(1, len(roots) + 1):
        tail_lo = lower[-1] - lower[rank]
        tail_hi = upper[-1] - upper[rank]
        yield rank, max(lower[rank], trace - tail_hi), min(upper[rank], trace - tail_lo)


def violates(lo, hi, bound, context):
    if lo > hi:
        raise ValueError(f"inconsistent enclosure for {context}: [{lo}, {hi}]")
    if lo > bound:
        return True
    if hi <= bound:
        return False
    raise ValueError(f"unresolved {context}: [{lo}, {hi}] overlaps bound {bound}")


def classify():
    rows = defaultdict(Counter)
    violations = []
    checked_ranks = Counter()
    seen = set()
    for g in nx.graph_atlas_g():
        n = len(g)
        if n < 2 or not nx.is_connected(g):
            continue

        code = graph6(g)
        if code in seen:
            raise ValueError(f"duplicate graph6 code: {code}")
        seen.add(code)
        d, T, W, D = matrices(g)
        threshold_edges = [int((d >= s).sum() // 2) for s in range(2, D + 1)]
        if math.comb(n, 2) + sum(threshold_edges) != W:
            raise ValueError(f"{code}: threshold edge counts do not sum to W")
        path = max(dict(g.degree()).values()) <= 2 and g.number_of_edges() == n - 1
        rows[n]["connected"] += 1
        for matrix, A in (("DL", T - d), ("DQ", T + d)):
            roots = root_intervals(A)
            graph_scopes = set()
            ranks = []
            for rank, lo, hi in prefix_intervals(roots, 2 * W):
                context = f"{code}, {matrix}, rank {rank}"
                corrected = W + D * math.comb(rank + 1, 2)
                if violates(lo, hi, corrected, f"{context}, alternative bound"):
                    raise ValueError(
                        f"violated alternative bound for {context}: {lo} > {corrected}"
                    )
                checked_ranks[f"{matrix}_alternative"] += 1

                # Complete-graph top sum at the base layer, plus the minimum
                # of the trace and complete-graph bounds at each later layer.
                top = n * min(rank, n - 1) if matrix == "DL" else n + (n - 2) * rank
                layer_bound = top + sum(min(2 * edges, top) for edges in threshold_edges)
                coarse = W + top - math.comb(n, 2) + (D - 1) * (top // 2)
                if layer_bound > coarse or violates(lo, hi, layer_bound, f"{context}, unconditional bound"):
                    raise ValueError(f"unconditional layer bound failed for {context}")
                checked_ranks[f"{matrix}_unconditional"] += 1

                if matrix == "DL":
                    scopes = ["DL"]
                elif path:
                    continue
                elif rank == 1:
                    scopes = ["DQ_restatement_2026"]
                else:
                    scopes = ["DQ_question_1", "DQ_restatement_2026"]
                checked_ranks.update(scopes)

                bound = W + math.comb(rank + 2, 3)
                if violates(lo, hi, bound, f"{context}, studied bound"):
                    graph_scopes.update(scopes)
                    ranks.append(
                        {
                            "rank": rank,
                            "scopes": scopes,
                            "bound": bound,
                            "sum_interval": [str(lo), str(hi)],
                        }
                    )
            rows[n].update(graph_scopes)
            if ranks:
                violations.append(
                    {
                        "order": n,
                        "graph6": code,
                        "matrix": matrix,
                        "diameter": D,
                        "wiener_index": W,
                        "eigenvalue_intervals": [[str(lo), str(hi)] for lo, hi in roots],
                        "violating_ranks": ranks,
                    }
                )

    expected_orders = set(range(2, 8))
    if set(rows) != expected_orders:
        raise ValueError(f"unexpected connected atlas orders: {sorted(rows)}")
    actual = [tuple(rows[n][field] for field in COUNT_FIELDS) for n in sorted(rows)]
    if actual != EXPECTED:
        raise ValueError(f"unexpected census counts: {actual}; expected {EXPECTED}")
    summary = [
        {"order": n, **{field: rows[n][field] for field in COUNT_FIELDS}}
        for n in sorted(rows)
    ]

    comb_examples = []
    for h in (6, 8):
        g = nx.path_graph(h)
        g.add_edges_from((i, h + i) for i in range(h))
        d, T, W, D = matrices(g)
        roots = root_intervals(T - d)
        rank, lo, hi = list(prefix_intervals(roots, 2 * W))[h]
        bound = W + math.comb(rank + 2, 3)
        if not violates(lo, hi, bound, f"comb P{h}, DL, rank {rank}"):
            raise ValueError(f"comb on P{h} no longer refutes the studied bound")
        comb_examples.append(
            {
                "spine_size": h,
                "graph6": graph6(g),
                "order": len(g),
                "diameter": D,
                "wiener_index": W,
                "rank": rank,
                "bound": bound,
                "sum_interval": [str(lo), str(hi)],
            }
        )

    return {
        "schema_version": 1,
        "graph_source": "NetworkX graph_atlas_g, connected orders 2 through 7",
        "scopes": {
            "DL": "distance Laplacian, connected, 1 <= r <= n",
            "DQ_question_1": "signless distance Laplacian, non-path, 2 <= k <= n",
            "DQ_restatement_2026": "signless distance Laplacian, non-path, 1 <= k <= n",
            "alternative": "both matrices, connected, 1 <= r <= n",
            "unconditional": "both matrices, connected, 1 <= r <= n",
        },
        "studied_bound": "W + binomial(rank + 2, 3)",
        "alternative_bound": "W + diameter * binomial(rank + 1, 2)",
        "unconditional_bound": "t + sum(min(2*m_s,t) for s=2..diameter); t is the complete-graph top sum",
        "interval_format": "closed [lower, upper]; integers or numerator/denominator strings",
        "summary": summary,
        "checked_ranks": dict(sorted(checked_ranks.items())),
        "unresolved_comparisons": 0,
        "violations": sorted(
            violations, key=lambda x: (x["order"], x["graph6"], x["matrix"])
        ),
        "comb_examples": comb_examples,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write a JSON report here")
    args = parser.parse_args()

    report = classify()
    for row in report["summary"]:
        print(row)
    print(f"Certified rank counts: {report['checked_ranks']}")
    for example in report["comb_examples"]:
        print(
            f"comb {example['spine_size']} rank {example['rank']}: "
            f"{example['sum_interval']} > {example['bound']}"
        )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
