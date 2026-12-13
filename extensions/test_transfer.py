"""Direct tests for the additional graph recognition reductions."""
from itertools import combinations, product
from pathlib import Path
from collections import Counter
import sys
import networkx as nx

from test_complement import attach
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "followup"))
from test_gate import exact_cover


def stable_transversal_pairs(h):
    solve = exact_cover(list(nx.find_cliques(h)), len(h))
    return {frozenset(p) for p in nx.non_edges(h)
            if not solve(sum(1 << v for v in p), 0)}


def gp_checks():
    stats = Counter()
    sun = nx.Graph()
    for i in range(3):
        sun.add_edges_from(combinations([i, (i+1) % 3, i+3], 2))
    assert not stable_transversal_pairs(nx.complement(sun))
    assert stable_transversal_pairs(sun)
    for g in nx.graph_atlas_g():
        if not 1 <= len(g) <= 4:
            continue
        h = nx.complement(g)
        # Work in the complement. Expand each vertex to five true twins.
        large = nx.lexicographic_product(h, nx.complete_graph(5))
        j = attach(nx.convert_node_labels_to_integers(large))
        old = stable_transversal_pairs(h)
        new = stable_transversal_pairs(j)
        assert bool(new) == bool(old)
        if not old:
            assert not new
        for p in old:
            u, v = p
            assert frozenset([5*u, 5*v]) in new
        assert all(len(j[t]) == 2 for t in range(5*len(h), len(j)))
        joined = nx.disjoint_union(g, sun)
        assert bool(stable_transversal_pairs(nx.complement(joined))) == bool(old)
        assert stable_transversal_pairs(joined)
        stats["inputs"] += 1
        stats["GP inputs"] += not old
        stats["lifted pairs"] += len(j)*(len(j)-1)//2 - len(j.edges)
    print("General partition transfer", dict(sorted(stats.items())))


def weak_triangle(g):
    nonedges = {frozenset(p) for p in nx.non_edges(g)}
    passing = []
    for s in nx.find_cliques(nx.complement(g)):
        a = set(s)
        if all(u in a or v in a or any(t in g[u] and t in g[v] for t in s)
               for u, v in g.edges):
            nonedges.difference_update(map(frozenset, combinations(s, 2)))
            passing.append(frozenset(s))
    return not nonedges, set(passing)


def robust_checks():
    examples = [h for h in nx.graph_atlas_g() if len(h) >= 2
                and all(len(set(h[u]) & set(h[v])) == 1 for u, v in h.edges)]
    t = nx.Graph()
    for tri in [(0, 4, 5), (0, 3, 9), (1, 4, 8), (1, 2, 3), (2, 5, 6), (7, 8, 9)]:
        t.add_edges_from(combinations(tri, 2))
    # A triangle-free cubic graph's line graph has unique triangles.
    examples.extend([t, nx.convert_node_labels_to_integers(nx.line_graph(nx.petersen_graph()))])
    totals = Counter()
    for h in examples:
        assert all(len(set(h[u]) & set(h[v])) == 1 for u, v in h.edges)
        # Construct colourings by backtracking separately from the product graph.
        def search(col):
            if len(col) == len(h):
                yield frozenset(enumerate(col))
                return
            for k in range(3):
                if all(i >= len(col) or col[i] != k for i in h[len(col)]):
                    yield from search(col+[k])
        legal = set(search([]))
        robust = all(any({(u, a), (v, b)} <= x for x in legal)
                     for u, v in combinations(h, 2) for a, b in product(range(3), repeat=2)
                     if a != b or not h.has_edge(u, v))
        d = nx.cartesian_product(h, nx.complete_graph(3))
        assert all(len(set(d[u]) & set(d[v])) == 1 for u, v in d.edges)
        if len(h) <= 10:
            result, good = weak_triangle(d)
            assert good == legal and result == robust
            if robust:
                # All triangles and the good sets certify weak CIS.
                assert all(s.intersection(c) for s in good for c in nx.find_cliques(d))
                assert weak_triangle(nx.complement(d))[0]
            totals["direct"] += 1
        if len(h) <= 4 or h is t:
            if h is t:
                assert len(legal) == 12 and not robust
                totals["negative union"] += 1
            both = nx.disjoint_union(d, nx.complement(d))
            assert weak_triangle(both)[0] == robust
            assert weak_triangle(nx.complement(both))[0] == robust
            totals["union"] += 1
        assert (not stable_transversal_pairs(nx.convert_node_labels_to_integers(d))) == robust
        totals["robust" if robust else "nonrobust" if legal else "uncolourable"] += 1
    print("Weak triangle transfer", dict(sorted(totals.items())))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    gp_checks()
    robust_checks()
