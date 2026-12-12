"""Challenges for the arguments in SIX.md. Run with assertions enabled."""

from itertools import combinations, product
from collections import Counter
from functools import lru_cache
import networkx as nx
from extra import strong_cliques
from verify import hole, complement
from test_gate import exact_cover


def atlas():
    stats = Counter()
    for g in nx.graph_atlas_g():
        if not g:
            continue
        n = len(g)
        sets = list(nx.find_cliques(nx.complement(g)))
        strong = list(strong_cliques(g))
        cliques = [
            c
            for mc in nx.find_cliques(g)
            for i in range(1, len(mc) + 1)
            for c in combinations(mc, i)
        ]

        def parts(family):
            @lru_cache(None)
            def rec(left):
                if not left:
                    return {0}
                i = min(left)
                return {
                    t + 1
                    for c in family
                    if i in c and left.issuperset(c)
                    for t in rec(left.difference(c))
                }

            return rec(frozenset(g))

        actual = bool(parts(strong))
        sizes = set(map(len, sets))
        assert actual == (len(sizes) == 1 and max(sizes) in parts(cliques))
        if max(sizes) <= 2:
            assert actual == (
                sizes == {1} or sizes == {2} and nx.is_bipartite(nx.complement(g))
            )
            stats["alpha<=2"] += 1
        cone = g.copy()
        cone.add_edges_from((i, n) for i in g)
        assert set(strong_cliques(cone)) == {c | {n} for c in strong}
        stats["graphs"] += 1
        stats["localizable"] += actual
    print("Partitions and universal vertex", dict(sorted(stats.items())))


def hmr(n, clauses, attach):
    g = nx.Graph()
    markers = [("m", j) for j in range(len(clauses))]
    g.add_nodes_from(markers)
    g.add_edges_from(combinations(markers, 2))
    for j, c in zip(markers, clauses):
        g.add_edges_from((j, x) for x in c)
    for x in range(1, n + 1):
        y = -x
        g.add_edge(x, y)
        if attach:
            a, b, c, d = [(x, j) for j in range(4)]
            g.add_edges_from(
                [(x, a), (x, b), (a, b), (y, c), (y, d), (c, d), (a, c), (a, d), (b, c)]
            )
    return g, frozenset(markers)


def signs():
    g, _ = hmr(6, [(1, 2, 3), (4, 5, 6)], True)
    bad = list(strong_cliques(g))
    assert len(bad) == 6 and all(any(-i in s for s in bad) for i in range(1, 7))
    print("Positive-only padding, unintended strong cliques", len(bad))
    cube = list(product((1, -1), (2, -2), (3, -3)))
    stats = Counter()
    for mask in range(1, 256):
        original = [c for j, c in enumerate(cube) if mask >> j & 1]
        clauses = original.copy()
        for i in range(1, 4):
            p = 2 * i + 2
            clauses.extend([(i, p, p + 1), (-i, -p, -p - 1)])
        sat = any(
            all(set(a).intersection(c) for c in clauses)
            for a in product(*[(i, -i) for i in range(1, 10)])
        )
        assert sat == (mask != 255)
        for attach in (False, True):
            g, c = hmr(9, clauses, attach)
            h = nx.convert_node_labels_to_integers(g)
            cl = [sum(1 << v for v in h[i]) | (1 << i) for i in h]
            assert not hole(cl) and not hole(complement(cl))
            found = set(strong_cliques(g))
            expect = set() if sat else {c}
            if not attach:
                expect |= {frozenset((i, -i)) for i in range(1, 10)}
            assert found == expect
            stats["graphs"] += 1
        stats["SAT" if sat else "UNSAT"] += 1
    print("Both signs supplied", dict(sorted(stats.items())))


def palette():
    # Three triangle-covered graphs, one for each relevant behaviour.
    tangled = nx.Graph()
    for t in [(0, 4, 5), (0, 3, 9), (1, 4, 8), (1, 2, 3), (2, 5, 6), (7, 8, 9)]:
        tangled.add_edges_from(combinations(t, 2))
    for h in (nx.complete_graph(3), tangled, nx.wheel_graph(6)):
        legal = [
            c
            for c in product(range(3), repeat=len(h))
            if all(c[i] != c[j] for i, j in h.edges)
        ]
        robust = all(
            any(c[i] == a and c[j] == b for c in legal)
            for i, j in combinations(h, 2)
            for a, b in product(range(3), repeat=2)
            if a != b or not h.has_edge(i, j)
        )
        for k in range(3, 7):
            # Preserve vertex IDs used to index the independent colouring.
            j = h.copy()
            j.add_nodes_from(range(len(h), len(h) + k - 3))
            j.add_edges_from(combinations(range(len(h), len(j)), 2))
            assert nx.utils.graphs_equal(h, j.subgraph(h))
            j.add_edges_from(product(h, range(len(h), len(j))))
            d = nx.cartesian_product(j, nx.complete_graph(k))
            rows = list(nx.find_cliques(d))
            assert {len(r) for r in rows} == {k}
            pos = {x: i for i, x in enumerate(d)}
            solve = exact_cover([[pos[v] for v in row] for row in rows], len(d))
            assert solve(0, 0) == bool(legal)
            assert all(solve(1 << i, 0) == bool(legal) for i in range(len(d)))
            ok = [solve((1 << pos[a]) | (1 << pos[b]), 0) for a, b in nx.non_edges(d)]
            assert all(ok) == robust
            if legal:
                c = legal[0] + tuple(range(3, k))
                blocks = [{(v, (c[v] + z) % k) for v in j} for z in range(k)]
                assert set.union(*blocks) == set(d) and sum(map(len, blocks)) == len(d)
                assert all(
                    len(block.intersection(row)) == 1
                    for block in blocks
                    for row in rows
                )
        print(
            "Palette 3..6, source order",
            len(h),
            "colourings",
            len(legal),
            "robust",
            robust,
        )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    atlas()
    signs()
    palette()
