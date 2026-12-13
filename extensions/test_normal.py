"""Check the normal graph construction independently by cross-cover search."""
import sys
from functools import lru_cache
from itertools import combinations, product
import networkx as nx


def gadget(h):
    g = nx.Graph()
    g.add_edge("r", "q")
    for i in h:
        p, a, b, c = ((i, k) for k in "pabc")
        nx.add_cycle(g, [p, a, b, c, "r"])
        g.add_edges_from(combinations([p, (i, 0), (i, 1), (i, 2)], 2))
    for u, v in h.edges:
        g.add_edges_from(((u, k), (v, k)) for k in range(3))
    return g


def explicit_cover(g, colour):
    # Construct both families and check every incidence directly.
    vs = range(len(colour))
    cs = [{"r", "q"}]
    for i in vs:
        cs += [{(i, z) for z in ("p", 0, 1, 2)}, {(i, "a"), (i, "b")},
               {(i, "b"), (i, "c")}]
    ss = [{"q"} | {(i, z) for i in vs for z in "pb"}]
    for d in range(3):
        ss.append({"r"} | {(i, z) for i in vs for z in ("b", (colour[i]+d) % 3)})
    ss.append({"q"} | {(i, z) for i in vs for z in ("a", "c", colour[i])})
    assert set.union(*ss) == set(g) == set.union(*cs)
    assert all(g.has_edge(u, v) for c in cs for u, v in combinations(c, 2))
    assert not any(g.has_edge(u, v) for s in ss for u, v in combinations(s, 2))
    assert all(len(c & s) == 1 for c in cs for s in ss)


def local_test():
    cycle = nx.cycle_graph(5)
    edges = [{i, (i+1) % 5} for i in range(5)]
    stable = list(map(set, nx.find_cliques(nx.complement(cycle))))
    good = []
    for mask in range(32):
        cs = [e for i, e in enumerate(edges) if mask >> i & 1]
        if not {1, 2, 3} <= set().union(*cs):
            continue
        if set().union(*(s for s in stable if all(s & e for e in cs))) == set(cycle):
            good.append(mask)
    assert good == [6]  # only edges ab and bc
    print("Five-cycle selections tested 32, admissible masks", good)


def normal(graph):
    """Generic decision via maximal cliques, with no access to gadget labels.

    Enumerate covering cliques, pruning as soon as some vertex cannot be
    in a stable set hitting all cliques chosen so far. Every such witness
    can be chosen independently. Extending cliques preserves the condition.
    """
    g = nx.convert_node_labels_to_integers(graph)
    vertices = (1 << len(g)) - 1
    cl = [sum(1 << i for i in c) for c in nx.find_cliques(g)]
    opts = [[c for c in cl if c >> v & 1] for v in g]
    closed = [sum(1 << i for i in g[v]) | (1 << v) for v in g]

    @lru_cache(None)
    def hit(available, needed):
        if not needed:
            return True
        c = min(needed, key=lambda k: (k & available).bit_count())
        choices = c & available
        while choices:
            bit = choices & -choices
            choices -= bit
            if hit(available & ~closed[bit.bit_length()-1],
                   tuple(k for k in needed if not k & bit)):
                return True
        return False

    def cover(left, cs):
        for i in g:
            if not hit(vertices & ~closed[i], tuple(c for c in cs if not (c >> i & 1))):
                return False
        if not left:
            return True
        i = min((v for v in g if left >> v & 1), key=lambda v: len(opts[v]))
        return any(cover(left & ~c, cs + (c,)) for c in opts[i])

    answer = cover(vertices, ())
    hit.cache_clear()
    return answer


def colouring(h):
    return next((f for f in product(range(3), repeat=len(h))
                 if all(f[u] != f[v] for u, v in h.edges)), None)


def main():
    limit = 7 if "--full" in sys.argv else 5
    local_test()
    assert not normal(nx.cycle_graph(5))
    assert normal(nx.path_graph(4))
    checked = accepted = direct = no = 0
    for h in nx.graph_atlas_g():
        g = gadget(h)
        assert len(g) == 7*len(h)+2 and g.number_of_edges() == 11*len(h)+1+3*h.number_of_edges()
        f = colouring(h)
        checked += 1
        if f is not None:
            explicit_cover(g, f)
            accepted += 1
        if len(h) <= limit:
            assert normal(g) == (f is not None)
            direct += 1
            no += f is None
    wheel = nx.wheel_graph(6)
    assert colouring(wheel) is None and not normal(gadget(wheel))
    print("Atlas inputs", checked, "verified positive covers", accepted)
    print("Direct cross-cover comparisons", direct, "including negative inputs", no)
    print("Additional six-vertex wheel control rejected")


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--full"]):
        raise SystemExit("Enable assertions and use only the optional --full flag.")
    main()
