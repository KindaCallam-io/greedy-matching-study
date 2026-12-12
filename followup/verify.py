"""Adversarial finite checks for RESULTS.md. Requires NetworkX for graph atlas."""

from collections import Counter
from fractions import Fraction
from itertools import product, combinations, combinations_with_replacement
from pathlib import Path
from random import Random
import sys
import networkx as nx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from adversarial import source, bits, maximal
from reduction import reduce_formula


def complement(cl):
    u = (1 << len(cl)) - 1
    return [(u ^ x) | (1 << i) for i, x in enumerate(cl)]


def hole(cl):
    """Find a long induced cycle via the least vertex and its two cycle neighbors."""
    n = len(cl)
    for i in range(n):
        later = ((1 << n) - 1) ^ ((1 << (i + 1)) - 1)
        for x, y in combinations(bits(cl[i] & later), 2):
            if cl[x] >> y & 1:
                continue
            free = later & ~cl[i] & ~(cl[x] & cl[y])
            paths = [(x,)]
            for path in paths:
                z = path[-1]
                if cl[z] >> y & 1:
                    return (i,) + path + (y,)
                for u in bits(free & cl[z]):
                    free ^= 1 << u
                    paths.append(path + (u,))


def induced_cycle(cl, vertices):
    """Independent definition using connectivity and all induced degrees."""
    if any((cl[i] & vertices).bit_count() != 3 for i in bits(vertices)):
        return False
    reached = vertices & -vertices
    while True:
        new = reached
        for i in bits(reached):
            new |= cl[i] & vertices
        if new == reached:
            return new == vertices
        reached = new


def equation_vertices(n, stable):
    """Exact vertices of {x>=0, x(S)=1}. Enumerate supplementary active zeros."""
    eqs = [[Fraction(s >> i & 1) for i in range(n)] + [Fraction(1)] for s in stable]

    def reduce(rows):
        basis = {}
        for row in rows:
            a = list(row)
            for j, b in basis.items():
                if a[j]:
                    a = [v - a[j] * z for v, z in zip(a, b)]
            j = next((i for i in range(n) if a[i]), None)
            if j is None:
                if a[n]:
                    return None
            else:
                basis[j] = [v / a[j] for v in a]
        return basis

    r = reduce(eqs)
    if r is None:
        return set()
    vertices = set()
    for zeros in combinations(range(n), n - len(r)):
        units = [[Fraction(i == j) for i in range(n + 1)] for j in zeros]
        active = reduce(list(r.values()) + units)
        if active is None or len(active) < n:
            continue
        x = [Fraction(0)] * n
        for j, row in reversed(list(active.items())):
            x[j] = row[n] - sum(v * z for v, z in zip(row, x))
        if min(x) >= 0:
            assert all(sum(x[i] for i in bits(s)) == 1 for s in stable)
            vertices.add(tuple(x))
    return vertices


def check_graph(g, stats):
    n = len(g)
    cl = [(1 << i) | sum(1 << j for j in g[i]) for i in range(n)]
    co = complement(cl)
    mc = {sum(1 << i for i in c) for c in nx.find_cliques(g)}
    ms = {sum(1 << i for i in s) for s in nx.find_cliques(nx.complement(g))}
    assert mc == set(maximal(co)) and ms == set(maximal(cl))
    strongs = [c for c in mc if all(c & s for s in ms)]
    cycles = []
    for q in (cl, co):
        brute = [s for s in range(1 << n) if s.bit_count() >= 5 and induced_cycle(q, s)]
        found = hole(q)
        assert bool(found) == bool(brute)
        if found:
            assert sum(1 << i for i in found) in brute
        cycles.extend(brute)
    perfect = all(s.bit_count() % 2 == 0 for s in cycles)
    stats["graphs"] += 1
    stats["perfect"] += perfect
    stats["weakly chordal"] += not cycles
    vtx = equation_vertices(n, ms)
    for i, j in g.edges():
        actual = any(c >> i & c >> j & 1 for c in strongs)
        fractional = any(x[i] == x[j] == 1 for x in vtx)
        assert not actual or fractional
        if perfect:
            assert actual == fractional
            stats["perfect edges"] += 1
        elif actual != fractional:
            stats["false fractional positives outside class"] += 1
    ec = all(any(c >> i & c >> j & 1 for c in strongs) for i, j in g.edges())
    triangle = all(
        any(cl[i] >> a & cl[j] >> a & 1 for a in bits(s))
        for s in ms
        for i, j in g.edges()
        if not (s >> i & 1 or s >> j & 1)
    )
    # If positive feasible, averaging all vertices gives a positive point.
    # A subset weight is constant exactly when it is constant at the vertices.
    positive = all(any(x[i] > 0 for x in vtx) for i in range(n))
    eq = seq = positive
    if positive:
        for s in range(1, 1 << n):
            if s in ms:
                continue
            vals = {sum(x[i] for i in bits(s)) for x in vtx}
            if len(vals) == 1:
                const = next(iter(vals))
                eq &= const != 1
                seq &= const > 1
    assert ec <= seq <= eq <= triangle
    stats["EC"] += ec


def colour_case(g, stats):
    """Brute-force all robust precolourings and independently use graph cliques."""
    n = len(g)
    triples = [
        set(t)
        for t in combinations(g, 3)
        if all(g.has_edge(i, j) for i, j in combinations(t, 2))
    ]
    if not all(sum({i, j} <= t for t in triples) == 1 for i, j in g.edges()):
        return
    colours = list(product(range(3), repeat=n))
    legal = [c for c in colours if all(c[i] != c[j] for i, j in g.edges())]
    assignments = {(i, c[i], j, c[j]) for c in legal for i, j in combinations(g, 2)}
    robust = all(
        (i, a, j, b) in assignments
        for i, j in combinations(g, 2)
        for a, b in product(range(3), repeat=2)
        if a != b or not g.has_edge(i, j)
    )
    d = nx.cartesian_product(g, nx.complete_graph(3))
    stable_sets = list(map(set, nx.find_cliques(d)))
    assert {len(s) for s in stable_sets} == {3}
    strong_choices = {
        frozenset(c)
        for c in nx.find_cliques(nx.complement(d))
        if all(set(c) & s for s in stable_sets)
    }
    assert strong_choices == {frozenset(enumerate(c)) for c in legal}
    ec = all(any(i in c and j in c for c in strong_choices) for i, j in nx.non_edges(d))
    assert robust == ec
    stats["colour tests"] += 1
    stats["robust"] += robust
    stats["proper but nonrobust"] += bool(legal) and not robust
    stats["uncolourable"] += not legal


def layout(n, formula):
    names, cl, _ = source(n, formula)
    for graph in (cl, complement(cl)):
        h = hole(graph)
        if h:
            raise AssertionError((formula, [names[i] for i in h]))
    return len(cl)


# Exact transversals against all layer and fibre constraints for larger cases.
def enumerate_transversals(d):
    rows = [set(c) for c in nx.find_cliques(d)]
    assert {len(r) for r in rows} == {3}

    def visit(missing, free, chosen):
        if not missing:
            yield frozenset(chosen)
            return
        choices = min((r & free for r in missing), key=len)
        for x in choices:
            yield from visit(
                [r for r in missing if x not in r], free - set(d[x]) - {x}, chosen + [x]
            )

    return set(visit(rows, set(d), []))


def large_colour_test(f):
    assert nx.is_regular(f) and all(d == 3 for _, d in f.degree())
    assert not any(nx.triangles(f).values())
    line = nx.line_graph(f)
    names = list(line)
    h = nx.convert_node_labels_to_integers(line)
    order = sorted(h, key=lambda u: -h.degree(u))

    def assignments(a):
        if len(a) == len(h):
            yield frozenset(a.items())
            return
        v = order[len(a)]
        for c in {0, 1, 2} - {a[u] for u in h[v] if u in a}:
            yield from assignments({**a, v: c})

    legal = set(assignments({}))
    d = nx.cartesian_product(h, nx.complete_graph(3))
    solutions = enumerate_transversals(d)
    assert legal == solutions
    missing = [
        (a, b)
        for a, b in nx.non_edges(d)
        if not any(a in s and b in s for s in solutions)
    ]
    return names, legal, missing


def large_controls():
    # A 3-edge-colourable cubic bipartite graph with a two-edge cut.
    a = nx.complete_bipartite_graph(3, 3)
    f = nx.disjoint_union(a, a)
    f.remove_edges_from([(0, 3), (6, 9)])
    f.add_edges_from([(0, 9), (6, 3)])
    names, legal, miss = large_colour_test(f)
    indices = [
        next(i for i, e in enumerate(names) if set(e) == edge)
        for edge in ({0, 9}, {6, 3})
    ]
    assert legal and miss
    assert all(dict(s)[indices[0]] == dict(s)[indices[1]] for s in legal)
    assert any({a, b} == {(indices[0], 0), (indices[1], 1)} for a, b in miss)
    print(
        "Two-edge cut", len(legal), "proper colourings,", len(miss), "uncovered edges"
    )
    _, legal, miss = large_colour_test(nx.petersen_graph())
    assert not legal and miss
    print(
        "Petersen line graph",
        len(legal),
        "proper colourings,",
        len(miss),
        "uncovered edges",
    )
    _, legal, miss = large_colour_test(a)
    assert legal and not miss
    print(
        "K3,3 line graph",
        len(legal),
        "proper colourings,",
        len(miss),
        "uncovered edges",
    )


def run():
    stats = Counter()
    for graph in nx.graph_atlas_g():
        if not graph:
            continue
        check_graph(graph, stats)
        if len(graph) >= 2:
            colour_case(graph, stats)
    large_controls()
    # Negative control for the perfect-graph hypothesis. The join of K2 and C5.
    bad = nx.full_join(nx.complete_graph(2), nx.cycle_graph(5), rename=("a", "b"))
    bad = nx.convert_node_labels_to_integers(bad)
    sets = [sum(1 << i for i in s) for s in nx.find_cliques(nx.complement(bad))]
    assert (1, 1) + 5 * (Fraction(1, 2),) in equation_vertices(7, sets)
    assert not any(
        all(sum(1 << i for i in c) & s for s in sets) for c in nx.find_cliques(bad)
    )
    print("Atlas", dict(sorted(stats.items())), flush=True)
    clauses = [
        tuple(i * s for i, s in zip(t, v))
        for t in combinations(range(1, 5), 3)
        for v in product((-1, 1), repeat=3)
    ]
    count = 0
    for k in (1, 2, 3):
        for rows in combinations_with_replacement(clauses, k):
            layout(4, rows)
            count += 1
    # Independent incidence: all subsets of the signed clauses on one triple.
    cube = tuple(product((1, -1), (2, -2), (3, -3)))
    for subset in range(256):
        f = reduce_formula([cube[i] for i in bits(subset)])
        h = f.host
        cl = [sum(1 << i for i, e in enumerate(h.edges) if e & d) for d in h.edges]
        assert cl == source(f.n, f.clauses)[1]
        assert hole(cl) is None and hole(complement(cl)) is None
    rng = Random(481937)
    for _ in range(100):
        n = rng.randrange(5, 12)
        formula = [
            tuple(rng.choice((-i, i)) for i in rng.sample(range(1, n + 1), 3))
            for j in range(rng.randrange(1, 13))
        ]
        layout(n, formula)
    print(
        "Layouts",
        count,
        "four-variable multisets, 256 padded subsets and 100 seeded trials",
    )
    print("Passed all checks, including C5 join K2 and the line graph of Petersen.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    run()
