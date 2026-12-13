"""Exact finite certificates for the two complement examples. No LP solver."""
from itertools import combinations, product
from pathlib import Path
from collections import Counter
import json
import sys
import networkx as nx


def attach(base):
    """Use old IDs first. One tip per old edge, in sorted order."""
    graph = nx.Graph(base)
    for tip, pair in enumerate(sorted(tuple(sorted(e)) for e in base.edges), len(base)):
        graph.add_edges_from((tip, u) for u in pair)
    return graph


def check_layout(g, old, stars):
    tips = set(g) - set(old)
    triangles = {frozenset({v, *g[v]}) for v in tips}
    assert all(len(t) == 3 and g.has_edge(*list(t - tips)) for t in triangles)
    assert len(triangles) == old.number_of_edges()
    assert {frozenset(s) for s in nx.find_cliques(g)} == stars | triangles
    assert {frozenset(pair) for t in triangles for pair in combinations(t, 2)} == {
        frozenset(pair) for pair in g.edges
    }


def line_with_blocks(f, copies):
    edges = sorted(tuple(sorted(e)) for e in f.edges)
    stars = {frozenset(i*copies + j for i, e in enumerate(edges) if u in e
                       for j in range(copies)) for u in f}
    h = nx.Graph()
    h.add_nodes_from(range(len(edges)*copies))
    for s in stars:
        h.add_edges_from(combinations(sorted(s), 2))
    assert len(stars) == len(f)
    assert {frozenset(s) for s in nx.find_cliques(h)} == stars
    return h, stars


def small():
    f = nx.Graph()
    f.add_edges_from((3*i+j, 3*((i+1) % 5)+k)
                     for i, j, k in product(range(5), range(3), range(3)))
    assert not any(nx.triangles(f).values()) and len(f.edges) == 45
    assert all(d == 6 for _, d in f.degree)
    assert len(nx.max_weight_matching(f, maxcardinality=True)) == 7
    # Colour the last vertex zero to quotient by exchanging the two sides.
    masks = [(1 << i) + (1 << j) for i, j in f.edges]
    cuts = Counter()
    for b in range(1 << 14):
        cuts[min(b.bit_count(), 15-b.bit_count()),
             sum((b & m).bit_count() == 1 for m in masks)] += 1
    crossing = min(c for (a, c) in cuts if a >= 2)
    missed = 45 - max(c for a, c in cuts)
    assert (crossing, missed) == (10, 9)
    old, stars = line_with_blocks(f, 1)
    h = attach(old)
    check_layout(h, old, stars)
    assert len(h) == 270 and h.number_of_edges() == 675
    # Weight units of one sixth for maximal independent sets in complement.
    assert all(sum(1 if v < 45 else 4 for v in s) == 6 for s in nx.find_cliques(h))
    # Uniform weights alone fail to distinguish the stars.
    assert frozenset(range(1, 7)) not in stars
    data = {"order": len(h), "edges": sorted([min(e), max(e)] for e in h.edges)}
    path = Path(__file__).with_name("graph270.json")
    if sys.argv[1:] == ["--export"]:
        path.write_text(json.dumps(data, separators=(",", ":")) + chr(10))
    assert json.loads(path.read_text()) == data
    print("H order", len(h), "edges", h.number_of_edges(), "stars", len(stars),
          "tips", len(h)-len(old), "bipartitions", sum(cuts.values()),
          "minimum nontrivial cut", crossing, "minimum uncut", missed)


def second():
    # Milanič and Trotignon, Figure 2. Coordinates use the original numbering.
    cycle = [(i, i % 9 + 1) for i in range(1, 10)]
    chords = [(1, 6), (2, 5), (3, 7), (4, 9), (5, 8)]
    f = nx.Graph(cycle + chords)
    assert not any(nx.triangles(f).values())
    # Twice the base weights. Each direction adds 1 to one chord,
    # alternating -1,+1,...,-1 along its odd path in the nine-cycle.
    directions = []
    for j, (a, b) in enumerate(chords):
        if (b-a) % 2 == 0:
            a, b = b, a
        d = [0] * 14
        d[9+j] = 1
        for i in range((b-a) % 9):
            d[(a-1+i) % 9] = -1 if i % 2 == 0 else 1
        directions.append(d)
    stars = {frozenset(i for i, e in enumerate(cycle + chords) if v in e) for v in f}
    assert all(sum(d[i] for i in s) == 0 for s in stars for d in directions)
    # Five independent directions exhaust the kernel because the odd
    # cycle alone gives full row rank. Small positive chord values work.
    assert all(10 + sum(d[i] for d in directions) > 0 for i in range(9))
    # The vector (1/2 on the cycle, 0 on chords) solves every star
    # equation. A set annihilating the kernel has the same value there
    # as at every positive solution. Store twice that value as an integer.
    twice_base = [1] * 9 + [0] * 5
    assert all(sum(twice_base[i] for i in s) == 2 for s in stars)
    # Exact positive witness from the second internal referee. Its order
    # is the cycle 12,...,91 followed by the five chords above.
    weight = [566687,333123,579667,237321,605114,374363,538427,
              404198,412790,20523,100190,87210,183012,57375]
    scale = 10**6
    assert len(weight) == 14 and min(weight) > 0
    fixed = {}
    unit = set()
    for mask in range(1, 1 << 14):
        s = frozenset(i for i in range(14) if mask >> i & 1)
        value = sum(weight[i] for i in s)
        if value == scale:
            unit.add(s)
        if all(sum(d[i] for i in s) == 0 for d in directions):
            fixed[s] = sum(twice_base[i] for i in s)
            assert 2 * value == scale * fixed[s]
    forced_unit = {s for s, twice in fixed.items() if twice == 2}
    assert unit == forced_unit == stars
    pair = frozenset([8, 11])
    assert fixed.get(pair) == 1
    # The alternating sum of the nine incidence rows equals twice the
    # indicator of the distinguished pair. The signs sum to one.
    signs = [1,-1,1,-1,1,-1,1,-1,1]
    assert sum(signs) == 1
    for i, (u, v) in enumerate(cycle + chords):
        assert signs[u-1] + signs[v-1] == 2 * int(i in pair)
    old, groups = line_with_blocks(f, 5)
    h = attach(old)
    check_layout(h, old, groups)
    assert len(h) == 960
    print("G14 seed subsets", (1 << 14)-1, "constant subsets", len(fixed),
          "forced unit sets", len(forced_unit), "positive witness unit sets", len(unit),
          "pair in half-units", fixed[pair], "lifted order", len(h))


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--export"]):
        raise SystemExit("Run with assertions enabled and optional --export.")
    small()
    second()
