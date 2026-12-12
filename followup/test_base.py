"""Check the partition lemma using actual sets of outcomes as bit vectors."""

from itertools import combinations, product
from gate import labels, base
import networkx as nx


def assignments(domain):
    return map(frozenset, product(*((i, -i) for i in sorted(domain))))


def check(n, clauses, graph=False):
    domain = set(range(1, n + 1))
    fixed = [frozenset(-i for i in c) for c in clauses]
    outcomes = []
    for a in assignments(domain):
        bad = [j for j, f in enumerate(fixed) if f <= a]
        outcomes.extend((a, j) for j in bad or [None])
    universe = (1 << len(outcomes)) - 1
    sign = {
        u: sum(1 << i for i, (a, _) in enumerate(outcomes) if u in a)
        for u in domain | {-i for i in domain}
    }
    rows = {
        j: sum(1 << i for i, (_, r) in enumerate(outcomes) if j == r)
        for j in range(len(clauses))
    }
    values = {}
    if graph:
        h, vertices = base(n, clauses)
    else:
        vertices = labels(n, clauses)
    for j, p in vertices:
        s = universe if j is None else rows[j]
        for v in p:
            s &= sign[v]
        assert s
        values[j, frozenset(p)] = s
    assert len(values) == len(vertices)
    if graph:
        masks = list(values.values())
        for i, j in combinations(range(len(masks)), 2):
            assert h.has_edge(i, j) == bool(masks[i] & masks[j])
        expected = {
            frozenset(i for i, m in enumerate(masks) if m >> r & 1)
            for r in range(len(outcomes))
        }
        assert len(expected) == len(outcomes)
        assert set(map(frozenset, nx.find_cliques(h))) == expected
    assert (sum(rows.values()) == universe) == all(r is not None for _, r in outcomes)

    def partition(pieces, expected=universe):
        total = 0
        for y in pieces:
            assert not total & values[y]
            total |= values[y]
        assert total == expected

    def isolate(j, p, start=frozenset(), reverse=False):
        pieces = []
        t = start
        for v in sorted(p - start, key=abs, reverse=reverse):
            pieces.append((j, t | {-v}))
            t = t | {v}
        pieces.append((j, t))
        return pieces

    def outside(J):
        # Partition the complement of the selected full rows.
        variables = {abs(v) for j in J for v in clauses[j]}
        parts = [
            (None, p)
            for p in assignments(variables)
            if not any(fixed[j] <= p for j in J)
        ]
        for i, f in enumerate(fixed):
            if i not in J:
                for p in assignments(variables - set(map(abs, f))):
                    if any(fixed[j] <= p | f for j in J):
                        parts.append((i, p))
        partition(parts, universe ^ sum(rows[j] for j in J))
        return parts

    complements = {j: outside([j]) for j in rows}
    for j, k in combinations(rows, 2):
        outside([j, k])
    # Intersect each one-row complement with each possible splitting sign.
    for j in rows:
        for v in sign:
            cut = []
            for i, p in complements[j]:
                if values[i, p] & sign[v]:
                    t = p if i is not None and v in fixed[i] else p | {v}
                    cut.append((i, t))
            partition(cut, sign[v] & ~rows[j])
    # Each side of a conflict can be tested independently. A target's
    # half-partition combines with any opposite half on the same domain.
    halves = 0
    for j, p in values:
        whole = universe if j is None else rows[j]
        for v in p:
            parts = isolate(j, p, frozenset({v}))
            assert (j, p) in parts
            partition(parts, whole & sign[v])
            halves += 1
        parts = isolate(j, p) + complements.get(j, [])
        assert (j, p) in parts
        partition(parts)
        # Any unwanted plain outside this witness is already avoided.
        for x in parts:
            i, t = x
            if i is not None or x == (j, p):
                continue
            if len(t) < min(6, n):
                v = min(domain - set(map(abs, t)))
                alt = [y for y in parts if y != x] + [(None, t | {v}), (None, t | {-v})]
            else:
                assert j is None
                alt = isolate(j, p, reverse=True)
            assert (j, p) in alt and x not in alt
            partition(alt)
    # Any two forbidden plain labels miss both singleton labels of some variable.
    for v in domain:
        partition([(None, frozenset({v})), (None, frozenset({-v}))])
    print(
        "n",
        n,
        "clauses",
        len(clauses),
        "outcomes",
        len(outcomes),
        "labels",
        len(values),
        "duplicate supports",
        len(values) - len(set(values.values())),
        "half partitions",
        halves,
        "full adjacency and cliques",
        graph,
        flush=True,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check(4, [(1, 2, 3)], True)
    clauses = [(1, -2, 3), (4, -5, 6), (-1, 2, -6), (1, -2, 3)]
    check(7, clauses, True)
    check(7, list(product((1, -1), (2, -2), (3, -3))), True)
    check(9, clauses)
