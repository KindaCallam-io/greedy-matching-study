"""Finite support systems. Every edge and token has an integer identity."""
from dataclasses import dataclass
from itertools import combinations


@dataclass(frozen=True)
class Host:
    order: int
    edges: tuple[frozenset[int], ...]

    def __post_init__(self):
        if (type(self.order) is not int or self.order < 0 or
                any(not e or any(type(v) is not int or not 0 <= v < self.order for v in e)
                    for e in self.edges)):
            raise ValueError("Expected nonempty supports in range(order)")
        if len(set(self.edges)) != len(self.edges):
            raise ValueError("Expected a simple hypergraph")

    def used(self, matching):
        out = set()
        for i in matching:
            if type(i) is not int or not 0 <= i < len(self.edges) or not out.isdisjoint(self.edges[i]):
                raise ValueError("Invalid matching")
            out.update(self.edges[i])
        return frozenset(out)

    def maximal(self, matching):
        used = self.used(matching)
        return all(used & edge for edge in self.edges)

    def perfect(self, matching):
        return len(self.used(matching)) == self.order

    def witness(self):
        """Return E,A,B for a failed induced test, or None. Polynomial by direct scan."""
        for a, b in combinations(range(len(self.edges)), 2):
            x, y = self.edges[a], self.edges[b]
            if x & y:
                continue
            union = x | y
            for i, e in enumerate(self.edges):
                if not (e & x and e & y):
                    continue
                if not any(d <= union - e for d in self.edges):
                    return i, a, b
        return None

    def check_witness(self, triple):
        i, a, b = triple
        if any(type(t) is not int or not 0 <= t < len(self.edges) for t in (i, a, b)):
            raise ValueError("Invalid edge index")
        e, x, y = (self.edges[t] for t in (i, a, b))
        u = x | y | e
        if x & y or not all(d & e for d in self.edges if d <= u):
            raise ValueError("Not a blocking singleton against a disjoint pair")
        if len(u) > 3 * max(map(len, self.edges)) - 2:
            raise ValueError("Rank bound failed")
        return u

    def maximal_matchings(self):
        """Exact Bron–Kerbosch on the disjointness graph. Exponential, small tests only."""
        neighbors = [{j for j, y in enumerate(self.edges) if x.isdisjoint(y)}
                     for x in self.edges]

        def visit(chosen, available, seen):
            if not available and not seen:
                yield tuple(sorted(chosen))
                return
            pivot = max(available | seen, key=lambda v: len(available & neighbors[v]))
            for v in sorted(available - neighbors[pivot]):
                yield from visit(chosen + (v,), available & neighbors[v], seen & neighbors[v])
                available.remove(v)
                seen.add(v)
        yield from visit((), set(range(len(self.edges))), set())


def exact_cover_side(size, triples):
    """One private token per triple. Retain isolated ground elements."""
    if type(size) is not int or size < 0:
        raise ValueError("Invalid ground-set size")
    edges = []
    for i, triple in enumerate(triples):
        t = frozenset(triple)
        if len(t) != 3 or any(type(x) is not int or not 0 <= x < size for x in t):
            raise ValueError("Expected a 3-subset of range(size)")
        private = frozenset([size + i])
        edges.extend((private, private | t))
    return Host(size + len(edges)//2, tuple(edges))


def disjoint_union(first, second):
    return Host(first.order + second.order, first.edges + tuple(
        frozenset(v + first.order for v in e) for e in second.edges))
