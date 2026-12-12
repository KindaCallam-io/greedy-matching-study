"""Independent adversarial checks, adapted from the Astra review of f9d981f.

Run from the repository root with python3 -B adversarial.py [--full].
Tests use incidence masks, independent dominating sets, and direct truth tables.
Only the construction being tested is shared with the primary suite.
"""

from itertools import product, combinations, combinations_with_replacement
from collections import Counter
from random import Random
from reduction import construct, reduce_formula
from matching import Host, exact_cover_side, disjoint_union
import argparse


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m -= b


# Enumerate independent dominating sets by branching on the first undominated
# vertex's closed neighborhood. Partition by first chosen dominator.
def maximal(closed):
    def visit(left, undom, taken):
        if not undom:
            yield taken
            return
        options = closed[(undom & -undom).bit_length() - 1] & left
        while options:
            b = options & -options
            i = b.bit_length() - 1
            mask = ~closed[i]
            yield from visit(left & mask, undom & mask, taken | b)
            left ^= b
            options ^= b

    a = (1 << len(closed)) - 1
    yield from visit(a, a, 0)


def matches(h):
    # Construct closed neighborhoods by incidence duality, return
    # matching masks, token coverage counts and incidence cliques.
    tokens = [0] * h.order
    for v, e in enumerate(h.edges):
        for t in e:
            tokens[t] |= 1 << v
    closed = [0] * len(h.edges)
    for k in tokens:
        for v in bits(k):
            closed[v] |= k
    out = {}
    for M in maximal(closed):
        assert M not in out
        used = set()
        for v in bits(M):
            assert not (used & h.edges[v])
            used.update(h.edges[v])
        assert all(e & used for e in h.edges)
        out[M] = len(used)
    return out, tokens, closed


def strong(closed, maximal_sets):
    # Enumerate every maximal clique via the complement. A proper
    # subclique misses an independent set extended from an extra vertex.
    U = (1 << len(closed)) - 1
    inv = [(U ^ nbr) | (1 << v) for v, nbr in enumerate(closed)]
    covered = [1 << v for v in range(len(closed))]
    num = 0
    for C in maximal(inv):
        num += 1
        if all(C & M for M in maximal_sets):
            for v in bits(C):
                covered[v] |= C
    return covered == closed, num


def sat_count(n, F):
    return sum(
        all(any(x in row for x in T) for row in F)
        for T in product(*[(i, -i) for i in range(1, n + 1)])
    )


# Rebuild graph using joins of cliques and a matching between literal and
# filler pairs, independently of blocks. Also calculate valid slot-index maps.
def source(n, F):
    alphabet = set(range(1, n + 1))
    V = [("L", a * s) for a in sorted(alphabet) for s in (1, -1)]
    rows = []
    slots = []
    for j, r in enumerate(F):
        absent = sorted(alphabet - set(map(abs, r)))
        slots.append([None] + absent)
        row = [("M", j)] + [("F", j, i * s) for i in absent for s in (1, -1)]
        rows.append(row)
        V.extend(row)
    v = {x: i for i, x in enumerate(V)}
    G = [1 << i for i in range(len(v))]

    def join(A, B):
        for x in A:
            for y in B:
                G[v[x]] |= 1 << v[y]
                G[v[y]] |= 1 << v[x]

    for a in alphabet:
        join([("L", a)], [("L", -a)])
    for A, B in combinations(rows, 2):
        join(A, B)
    for j, r in enumerate(F):
        join([("L", x) for x in r], rows[j])
        for x in slots[j][1:]:
            join([("F", j, x)], [("F", j, -x)])
            for y in (x, -x):
                join([("L", y)], [("F", j, y)])
    return V, G, slots


def audit(n, F, enumerate_G=False, instance=None):
    f = construct(n, F) if instance is None else instance
    assert f.n == n and f.clauses == tuple(F)
    h = f.host
    b = n - 2
    N = n + b
    r = (len(F) + n) * b
    m = len(F)
    V, G, Z = source(n, F)
    assert tuple(V) == f.names
    assert h.order == r * N and len(h.edges) == len(set(h.edges)) == 2 * n + m * (
        2 * n - 5
    )
    assert all(len(e) == r and {x // N for x in e} == set(range(r)) for e in h.edges)
    mm, blocks, cl = matches(h)
    assert G == cl and all(blocks)
    T = 1 << len(V)
    assert all(sum(blocks[k : k + N]) == T - 1 for k in range(0, len(blocks), N))
    # The preceding transversal check ensures these powers of two are disjoint.
    assert mm[sum(1 << i for i in f.supplied)] == h.order
    E, A, B = f.local_triple()
    union = h.edges[A] | h.edges[B] | h.edges[E]
    assert len(union) == 3 * r - 2 and not h.edges[A] & h.edges[B]
    assert {i for i, e in enumerate(h.edges) if e <= union} == {E, A, B}
    sol = sat_count(n, F)
    dist = Counter((M.bit_count(), sz == h.order) for M, sz in mm.items())
    assert dist == Counter({(n, False): sol, (N, True): m * (1 << (n - 3))}), dist
    unsat = not sol
    ok = all(sz == h.order for sz in mm.values())
    assert ok == unsat
    if unsat:
        assert all(all(M & K for M in mm) for K in set(blocks))
    pm = 0
    for M, sz in mm.items():
        if sz == h.order:
            pm |= M
    if not set.intersection(*(set(map(abs, row)) for row in F)):
        assert pm == T - 1
        counter["all edges promise"] += 1
    if enumerate_G:
        # independently recompute MIS from the source graph
        ms = list(maximal(G))
        ans, q = strong(G, ms)
        if q > 1000000:
            print(
                "Full clique census",
                "UNSAT" if unsat else "SAT",
                len(ms),
                "maximal independent sets",
                q,
                "maximal cliques, all edges covered:",
                ans,
                flush=True,
            )
        counter["maximal cliques visited"] += q
        counter["graph tests"] += 1
        assert ans == unsat
    # Verify special labels z_t(j)=slot t in every row, including irrelevant ones.
    for i in range(1, n + 1):
        for s, offset in [(i, 0), (-i, 1)]:
            for t in range(b):
                z = [row[t] for row in Z]
                block = blocks[N * (m * b + (i - 1) * b + t) + n - 1 + offset]
                want = {("L", s)}
                for j, row in enumerate(F):
                    if s in row:
                        if z[j] is None:
                            want.add(("M", j))
                        else:
                            want.update([("F", j, z[j]), ("F", j, -z[j])])
                    if i not in row and -i not in row:
                        want.add(("F", j, s))
                assert {V[v] for v in bits(block)} == want
    counter["instances"] += 1
    counter["unsat"] += unsat
    counter["matchings"] += len(mm)
    return {V[v] for v in bits((T - 1) ^ pm)}


def x3c(N, rows):
    assert N % 3 == 0
    h = exact_cover_side(N, rows)
    mm, _, _ = matches(h)
    assert len(set(h.edges)) == 2 * len(rows)
    assert all(M.bit_count() == len(rows) for M in mm)
    cov = any(
        set().union(*sub) == set(range(N))
        for sub in combinations(map(set, rows), N // 3)
    )
    assert any(val == h.order for val in mm.values()) == cov
    counter["X3C"] += 1
    return h, cov


counter = Counter()


def baseline():
    assert audit(4, [(1, 2, 3)], True) == {("L", 1), ("L", 2), ("L", 3)}
    pool = [
        tuple(i * s for i, s in zip(q, sign))
        for q in combinations(range(1, 5), 3)
        for sign in product((1, -1), repeat=3)
    ]
    for c in combinations_with_replacement(pool, 3):
        audit(4, c, True)

    cube = tuple(product((1, -1), (2, -2), (3, -3)))
    for mask in range(256):
        F = tuple(cube[i] for i in bits(mask)) + ((1, 2, 3), (4, 5, 6))
        audit(6, F, mask.bit_count() <= 2)

    rng = Random(911)
    for n in [5, 6, 7, 8, 9]:
        for j in range(15):
            F = [
                tuple(i * rng.choice((1, -1)) for i in rng.sample(range(1, n + 1), 3))
                for _ in range(1 + j % 6)
            ]
            if j % 5 == 4:
                F += cube
            if n >= 6:
                F += [(1, 2, 3), (4, 5, 6)]
            audit(n, F, j == 0)
    # fully fresh padding
    for F in (cube, cube[:-1]):
        audit(9, F + ((4, -5, 6), (-7, 9, 8)))
    # repeated literals across rows, negated disjoint signed clauses on same triple
    for F in ((cube[0], cube[-1]), cube, cube[:-1] + cube[:1]):
        audit(4, F, True)

    small = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (1, 3, 7),
        (2, 4, 8),
        (0, 5, 6),
        (2, 3, 7),
        (0, 3, 6),
        (1, 4, 7),
    ]
    for k in range(7):
        for ts in combinations_with_replacement(small, k):
            x3c(9, ts)
    for N, rows in [
        (0, []),
        (3, []),
        (6, [(0, 1, 2)]),
        (3, [(2, 0, 1)] * 2),
        (9, small),
    ]:
        x, c = x3c(N, rows)
        for F in [cube, cube[:-1]]:
            y = construct(4, F).host
            h = disjoint_union(x, y)
            mm, _, _ = matches(h)
            assert (
                any(v == h.order for v in mm.values())
                and len({M.bit_count() for M in mm}) == 1
            ) == (c and not sat_count(4, F))
            counter["product"] += 1


def padding():
    # Exercise the actual end-to-end map with sparse signed identifiers.
    cube = tuple(product((1, -1), (2, -2), (3, -3)))
    ids = (0, 5, 9001, 10**100)
    for mask in range(256):
        clauses = tuple(cube[i] for i in bits(mask))
        sparse = tuple(
            tuple(ids[abs(x)] * (1 if x > 0 else -1) for x in row) for row in clauses
        )
        f = reduce_formula(sparse)
        n = 9 if mask else 6
        padded = clauses + (tuple(range(n - 5, n - 2)), tuple(range(n - 2, n + 1)))
        assert not audit(n, padded, instance=f)
        # Every satisfying assignment of the normalized input has 7*7
        # extensions. The empty source has no occurring variables.
        assert sat_count(n, padded) == 49 * sat_count(n - 6, clauses)
        counter["full reductions"] += 1


def controls():
    f = construct(4, [(1, 2, 3)])
    for call in (
        lambda: exact_cover_side(3, [(0, 1, 1.5)]),
        lambda: f.host.check_witness((-3, -11, -9)),
        lambda: f.host.perfect([True]),
        lambda: reduce_formula([(1, -1, 3)]),
        lambda: reduce_formula([(0, 2, 3)]),
        lambda: construct(4, [(1, 2, 3.5)]),
        lambda: Host(2, (frozenset([0, 1]),) * 2),
    ):
        try:
            call()
        except ValueError:
            counter["malformed inputs rejected"] += 1
        else:
            raise AssertionError("Malformed input accepted")
    # Q can hold while P fails, or P can hold while Q fails.
    for edges, want in (
        ([{0}, {0, 1}], (False, True)),
        ([{0}, {1}, {0, 1}], (True, False)),
    ):
        mm, _, _ = matches(Host(2, tuple(map(frozenset, edges))))
        assert (
            all(u == 2 for u in mm.values()),
            any(u == 2 for u in mm.values()) and len({m.bit_count() for m in mm}) == 1,
        ) == want
    # Without the private singletons, overlapping triples can give sizes 1 and 2.
    x = exact_cover_side(6, [(0, 1, 2), (3, 4, 5), (0, 1, 3)])
    assert {m.bit_count() for m in matches(Host(x.order, x.edges[1::2]))[0]} == {1, 2}
    # Testing the clique consisting just of an edge would reject the triangle.
    assert strong([7, 7, 7], [1, 2, 4]) == (True, 1)
    # Every edge lies in a maximal clique of a four-vertex path, but
    # its middle edge misses the independent set of endpoints.
    assert strong([3, 7, 14, 12], list(maximal([3, 7, 14, 12]))) == (False, 3)


def full():
    cube = tuple(product((1, -1), (2, -2), (3, -3)))
    for rows in (cube, cube[:-1] + cube[:1]):
        audit(6, rows + ((1, 2, 3), (4, 5, 6)), True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--full", action="store_true", help="also census two million maximal cliques"
    )
    opts = parser.parse_args()
    controls()
    baseline()
    print("Referee suite", dict(sorted(counter.items())), flush=True)
    counter.clear()
    padding()
    print("Fresh padding", dict(sorted(counter.items())), flush=True)
    if opts.full:
        counter.clear()
        full()
        print("Clique census", dict(sorted(counter.items())), flush=True)
    print("Adversarial checks passed.")
