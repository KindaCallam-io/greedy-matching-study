"""Independent small-instance tests. No third-party libraries."""
from itertools import combinations, product
from collections import Counter
from random import Random

from matching import Host, disjoint_union, exact_cover_side
from reduction import construct


def maximal_from_tokens(host):
    """Enumerate disjoint subfamilies via token masks and filter maximality at each node.

    Uses neither a conflict graph nor the constructor's classification.
    """
    masks = [sum(1 << v for v in edge) for edge in host.edges]
    def search(first, used, matching):
        if all(m & used for m in masks):
            yield matching
            return
        for k in range(first, len(masks)):
            if not used & masks[k]:
                yield from search(k+1, used | masks[k], matching+(k,))
    yield from search(0, 0, ())


def source_adjacency(c, u, v):
    """Graph (5)–(8) from Tao, Yang and Zang, computed without any token data."""
    if u[0] == 'L' and v[0] == 'L':
        return u[1] == -v[1]
    if v[0] == 'L':
        return source_adjacency(c, v, u)
    if u[0] == 'L':
        return u[1] in c[v[1]] or (v[0] == 'F' and v[2] == u[1])
    return u[1] != v[1] or (u[0] == v[0] == 'F' and u[2] == -v[2])


def expected(f):
    index = {name:i for i,name in enumerate(f.names)}
    for bits in product((1,-1), repeat=f.n):
        selected = {i*s for i,s in enumerate(bits,1)}
        literals = [index['L',x] for x in selected]
        false_rows = [j for j,c in enumerate(f.clauses) if selected.isdisjoint(c)]
        if not false_rows:
            yield tuple(sorted(literals))
        for j in false_rows:
            unused = {x for x in selected if abs(x) not in set(map(abs,f.clauses[j]))}
            extra = [index['M',j]] + [index['F',j,-x] for x in unused]
            yield tuple(sorted(literals+extra))


def strong_edge_test(names, clauses, maximal):
    """Return true if every graph edge is in some strong clique.

    For each edge, try to extend it by adjacent vertices until all maximal
    independent sets have been met. This checks the graph condition directly.
    """
    adj = [set() for _ in names]
    for i,j in combinations(range(len(names)),2):
        if source_adjacency(clauses,names[i],names[j]):
            adj[i].add(j)
            adj[j].add(i)
    def extension(candidates, todo):
        if not todo:
            return True
        choices = min((s & candidates for s in todo), key=len)
        return any(extension(candidates & adj[v], [s for s in todo if v not in s])
                   for v in choices)
    sets = list(map(set, maximal))
    return all(extension(adj[i] & adj[j], [s for s in sets if i not in s and j not in s])
               for i in range(len(names)) for j in adj[i] if i < j)


def check(n, clauses, stats, graph=False):
    f = construct(n, clauses)
    h = f.host
    assert h.order == f.rank*(2*n-2)
    assert len(h.edges) == 2*n + len(clauses)*(2*n-5)
    for edge in h.edges:
        assert len(edge) == f.rank
        assert {x//f.part_size for x in edge} == set(range(f.rank))
    for i,j in combinations(range(len(h.edges)),2):
        assert bool(h.edges[i] & h.edges[j]) == source_adjacency(clauses,f.names[i],f.names[j])
    assert len(h.check_witness(f.local_triple())) == 3*f.rank-2
    if n <= 5:
        h.check_witness(h.witness())
    a = sorted(expected(f))
    b = sorted(h.maximal_matchings())
    assert a == b and len(a) == len(set(a))
    if n <= 5 and len(clauses) <= 8:
        assert a == sorted(maximal_from_tokens(h))
        stats['independent token traversals'] += 1
    assert f.supplied in a and h.perfect(f.supplied)
    counts = Counter(map(len,a))
    assert set(counts) <= {n, 2*n-2}
    assert counts[2*n-2] == len(clauses)*2**(n-3)
    assert all(h.perfect(s) == (len(s) == 2*n-2) for s in a)
    if graph:
        assert set(map(abs, clauses[-1])).isdisjoint(set(map(abs,clauses[-2])))
        assert strong_edge_test(f.names, clauses, b) == (counts[n] == 0)
        stats['strong edge checks'] += 1
        assert set().union(*(set(s) for s in b if len(s) == 2*n-2)) == set(range(len(h.edges)))
    stats['formulas'] += 1
    stats['satisfiable' if counts[n] else 'unsatisfiable'] += 1
    stats['maximal matchings'] += len(a)


def formulas():
    stats = Counter()
    cubes = tuple(product((1,-1), (2,-2), (3,-3)))
    for k in range(1,9):
        for cs in combinations(cubes,k):
            check(4,cs,stats)
    # All three-variable clause choices on four variables, up to two clauses.
    pool = [tuple(a*s for a,s in zip(t,v)) for t in combinations(range(1,5),3)
            for v in product((-1,1),repeat=3)]
    for k in (1,2):
        for cs in combinations(pool,k):
            check(4,cs,stats)
    check(4,cubes[:-1]+cubes[:1],stats)
    rng = Random(319962026)
    for n in range(5,9):
        for t in range(25):
            cs = [tuple(i*rng.choice((-1,1)) for i in rng.sample(range(1,n+1),3))
                  for _ in range(1+t%8)]
            if t % 7 == 0:
                cs += list(cubes)
            check(n,cs,stats)
    for k in (0,1,3,5,7,8):
        cs = cubes[:k] + ((1,2,3),(4,5,6))
        check(6,cs,stats,graph=True)
    for i in range(12):
        cs = [tuple(j*rng.choice((1,-1)) for j in rng.sample(range(1,7),3)) for _ in range(i%6)]
        check(6,cs+[(1,2,3),(4,5,6)],stats,graph=True)
    print('Reduction checks', dict(sorted(stats.items())), flush=True)


def hereditary():
    # Each subfamily on four vertices occurs as a row. Reuse its independently
    # enumerated full-host answer for all 16 vertex restrictions.
    e = [frozenset(i for i in range(4) if s >> i & 1) for s in range(1,16)]
    def host(mask):
        return Host(4,tuple(t for i,t in enumerate(e) if mask >> i & 1))
    masks = range(1<<15)
    bad = [len(set(map(len,maximal_from_tokens(host(mask))))) > 1 for mask in masks]
    restrictions = [sum(1 << i for i in range(15) if ((i+1) & u) == i+1) for u in range(16)]
    failures = 0
    for mask in masks:
        h = host(mask)
        witness = h.witness()
        assert (witness is not None) == any(bad[mask & u] for u in restrictions)
        if witness is not None:
            h.check_witness(witness)
            failures += 1
    print('Four-token families',len(masks),'hereditary failures',failures,flush=True)


def dp_tests():
    triples = list(combinations(range(6),3))
    cases = 0
    for k in range(5):
        for ts in combinations(triples,k):
            h = exact_cover_side(6,ts)
            sols = list(maximal_from_tokens(h))
            assert set(map(len,sols)) == {k}
            assert any(h.perfect(s) for s in sols) == any(
                set(a).isdisjoint(b) for a,b in combinations(ts,2))
            cases += 1
    cube = tuple(product((1,-1),(2,-2),(3,-3)))
    for positive,negative in product((False,True), repeat=2):
        x = exact_cover_side(6, [(0,1,2),(3,4,5)] if positive else [(0,1,2),(2,4,5)])
        h = disjoint_union(x, construct(4,cube if negative else cube[:-1]).host)
        sols = list(h.maximal_matchings())
        assert (any(h.perfect(s) for s in sols) and len(set(map(len,sols)))==1) == (positive and negative)
    print('Exact cover tests',cases,'DP truth table checks',4,flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O so the assertions are active")
    formulas()
    dp_tests()
    hereditary()
    print('All checks passed.')
