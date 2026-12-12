"""Exact checks of the all-edges fractional obstruction and existence reductions."""

from fractions import Fraction
from itertools import combinations, product
from collections import Counter
import networkx as nx


def obstruction():
    f = nx.Graph()
    f.add_edges_from(
        ((i, j), ((i + 1) % 5, k)) for i, j, k in product(range(5), repeat=3)
    )
    d = nx.line_graph(f)
    g = nx.complement(d)
    stars = list(nx.find_cliques(d))
    assert len(stars) == len(f) == 25 and all(len(s) == 10 for s in stars)
    assert all(len(set.intersection(*map(set, s))) == 1 for s in stars)
    assert len(nx.max_weight_matching(f, maxcardinality=True)) == 12

    def layer(edge):
        (i, _), (j, _) = edge
        return i if (i + 1) % 5 == j else j

    for e, h in g.edges:
        q = [0] * 5
        q[layer(e)] += 1
        q[layer(h)] += 1
        fixed = set(e + h)
        s = [5 - q[i - 1] - q[i] for i in range(5)]
        z = [(Fraction(5, 2) - q[i]) / (s[i] * s[(i + 1) % 5]) for i in range(5)]
        w = {
            a: (1 if a in (e, h) else 0 if fixed.intersection(a) else z[layer(a)])
            for a in g
        }
        assert w[e] == w[h] == 1 and min(w.values()) >= 0
        assert all(sum(w[a] for a in star) == 1 for star in stars)
    print(
        "Fractional counterexample",
        len(g),
        "vertices,",
        g.number_of_edges(),
        "edges passed, no perfect matching",
    )


def strong_cliques(g):
    """A disjoint independent dominating set invalidates a maximal clique."""

    def dominated(remaining, free):
        if not remaining:
            return True
        choices = min((free.intersection(g[x]) for x in remaining), key=len)
        return any(
            dominated(remaining.difference(g[y]), free.difference(g[y]) - {y})
            for y in choices
        )

    vertices = set(g)
    for clique in nx.find_cliques(g):
        if not dominated(set(clique), vertices.difference(clique)):
            yield frozenset(clique)


def unsat(rows, n):
    g = nx.Graph()
    marks = [("m", i) for i in range(len(rows))]
    g.add_edges_from(combinations(marks, 2))
    for mark, c in zip(marks, rows):
        g.add_edges_from((mark, x) for x in c)
    for i in range(1, n + 1):
        g.add_edge(i, -i)
        for x in (i, -i):
            nx.add_cycle(g, [x] + [(x, j) for j in range(4)])
    return g, frozenset(marks)


def test_unsat():
    cube = list(product((1, -1), (2, -2), (3, -3)))
    ans = Counter()
    for mask in range(256):
        rows = [c for i, c in enumerate(cube) if mask >> i & 1] + [(1, 2, 3), (4, 5, 6)]
        g, marks = unsat(rows, 6)
        sat = any(
            all(set(a).intersection(row) for row in rows)
            for a in product(*[(i, -i) for i in range(1, 7)])
        )
        assert set(strong_cliques(g)) == (set() if sat else {marks})
        ans["sat" if sat else "unsat"] += 1
    print("Five-cycle construction", dict(sorted(ans.items())))


def test_colour():
    count = Counter()
    for h in nx.graph_atlas_g():
        if not h or len(h) > 6:
            continue
        actual = any(
            all(x[u] != x[v] for u, v in h.edges)
            for x in product(range(3), repeat=len(h))
        )
        if max(map(len, nx.find_cliques(h))) > 3:
            out = nx.cycle_graph(5)
        else:
            t = h.copy()
            for i, j in h.edges:
                if not set(h[i]).intersection(h[j]):
                    v = len(t)
                    t.add_edges_from([(v, i), (v, j)])
            out = nx.complement(nx.cartesian_product(t, nx.complete_graph(3)))
        exists = next(strong_cliques(out), None) is not None
        assert exists == actual
        count[actual] += 1
    print("Ordinary colouring reduction", dict(sorted(count.items())))


def test_operations():
    graphs = [g for g in nx.graph_atlas_g() if 0 < len(g) <= 5] + [nx.cycle_graph(7)]

    def direct(g):
        mis = list(nx.find_cliques(nx.complement(g)))
        return any(all(set(c).intersection(s) for s in mis) for c in nx.find_cliques(g))

    ans = [direct(g) for g in graphs]
    for g, ok in zip(graphs, ans):
        assert ok == bool(list(strong_cliques(g)))
        target = nx.full_join(g, nx.complete_graph(2), rename=("g", "t"))
        assert any({"t0", "t1"} <= c for c in strong_cliques(target)) == ok
    for (g, a), (h, b) in product(zip(graphs, ans), repeat=2):
        assert direct(nx.disjoint_union(g, h)) == (a or b)
        assert direct(nx.full_join(g, h, rename=("g", "h"))) == (a and b)
    print(
        "Single-edge reductions",
        len(graphs),
        "ordered pairs per Boolean operation",
        len(graphs) ** 2,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    obstruction()
    test_unsat()
    test_colour()
    test_operations()
