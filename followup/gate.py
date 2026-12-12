"""Reduction to the complement of Strong Clique Edge Cover's input graph.

Each node of the base names a partial assignment or a clause refinement.
The constructor uses no SAT oracle, outcome enumeration or colouring oracle.
Call nx.complement(h) to materialize the (often much denser) EC input.
"""

from itertools import combinations, product
import networkx as nx


def assignments(domain, start=0):
    for width in range(start, min(len(domain), 6) + 1):
        for vs in combinations(domain, width):
            yield from product(*[(i, -i) for i in vs])


def labels(n, clauses):
    """Variables 1..n, n >= 4. Partial assignments are tuples of signed IDs."""
    if type(n) is not int or n < 4 or not clauses:
        raise ValueError("Use at least four variables and one clause")
    domain = list(range(1, n + 1))
    vertices = [(None, p) for p in assignments(domain, 1)]
    for j, c in enumerate(clauses):
        if (
            len(c) != 3
            or any(type(v) is not int or not 1 <= abs(v) <= n for v in c)
            or len(set(map(abs, c))) != 3
        ):
            raise ValueError("Clause must have three distinct variables")
        free = [v for v in domain if v not in set(map(abs, c))]
        vertices.extend((j, p) for p in assignments(free))
    return vertices


def base(n, clauses):
    vertices = labels(n, clauses)
    h = nx.Graph()
    h.add_nodes_from(range(len(vertices)))
    fixed = [
        set(p) | (set() if j is None else {-v for v in clauses[j]}) for j, p in vertices
    ]
    opposite = [{-v for v in s} for s in fixed]
    for i, (j, p) in enumerate(vertices):
        for k in range(i):
            if j is not None and vertices[k][0] not in (None, j):
                continue
            if fixed[i].isdisjoint(opposite[k]):
                h.add_edge(k, i)
    return h, vertices


def colours(a):
    a = nx.convert_node_labels_to_integers(a)
    if not a:
        a = nx.empty_graph(1)
    # Only enumerate up to order 4, even in an arbitrary source graph.
    if any(len(c) == 4 for c in nx.enumerate_all_cliques(a)):
        a = nx.wheel_graph(6)
    t = a.copy()
    for u, v in a.edges:
        if not set(a[u]).intersection(a[v]):
            tip = len(t)
            t.add_edges_from([(tip, u), (tip, v)])
    return nx.convert_node_labels_to_integers(
        nx.cartesian_product(t, nx.complete_graph(3))
    )


def build(a, n, clauses, *, vertex=False):
    """Return H, base descriptions, global controls, and copy ranges."""
    h, events = base(n, clauses)
    controls = (len(h),) if vertex else (len(h), len(h) + 1)
    h.add_nodes_from(controls)
    d = colours(a)
    triangles = sorted(
        tuple(sorted(c)) for c in nx.enumerate_all_cliques(d) if len(c) == 3
    )
    copies = {}
    for x, (j, _) in enumerate(events):
        if j is not None:
            continue
        first = len(h)
        h.add_nodes_from(range(first, first + len(d)))
        h.add_edges_from((first + i, first + k) for i, k in d.edges)
        for t in triangles:
            start = len(h)
            width = len(controls) + 1
            alts = list(range(start, start + width))
            h.add_edges_from(combinations([first + i for i in t] + alts, 2))
            for alt, g in zip(alts, (*controls, x)):
                z = alt + width
                h.add_edges_from([(alt, g), (g, z), (z, alt)])
        copies[x] = range(first, len(h))
    return h, events, controls, copies
