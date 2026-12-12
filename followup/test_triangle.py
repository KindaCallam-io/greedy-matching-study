"""Check the triangle condition directly on the padded graphs in TRIANGLE.md.

Use NetworkX to enumerate maximal independent sets via the complement.
The graph builder is shared with adversarial.py. No CIS or strong clique
test is used as a proxy for the triangle condition.
"""

from collections import Counter
from itertools import product
from pathlib import Path
import sys

import networkx as nx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from adversarial import bits, source


def check(n, core, counts):
    rows = core + [(n - 5, n - 4, n - 3), (n - 2, n - 1, n)]
    solutions = sum(
        all(any(v in assignment for v in clause) for clause in rows)
        for assignment in product(*[(i, -i) for i in range(1, n + 1)])
    )
    labels, closed, _ = source(n, rows)
    universe = (1 << len(labels)) - 1
    complement = nx.Graph()
    complement.add_nodes_from(range(len(labels)))
    complement.add_edges_from(
        (i, j) for i, m in enumerate(closed) for j in bits(universe ^ m) if i < j
    )
    a, b = (labels.index(("M", len(rows) - k)) for k in (2, 1))
    assert not complement.has_edge(a, b)

    failures = passes = 0
    for stable in nx.find_cliques(complement):
        mask = sum(1 << s for s in stable)
        if all(labels[s][0] == "L" for s in stable):
            assert len(stable) == n
            assert not (closed[a] & closed[b] & mask)
            failures += 1
            continue

        # Every outside neighbor of i must share a neighbor in the set
        # with i. The closed masks also include i, which is dominated.
        assert len(stable) == 2 * n - 2
        for i in bits(universe ^ mask):
            covered = 0
            for s in bits(closed[i] & mask):
                covered |= closed[s]
            assert not (closed[i] & ~mask & ~covered)
        passes += 1

    assert passes == len(rows) * 2 ** (n - 3)
    assert failures == solutions
    counts.update(
        graphs=1,
        sat=int(bool(solutions)),
        unsat=int(not solutions),
        sets=failures + passes,
        marker_failures=failures,
        all_edges_pass=passes,
    )


def main():
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    counts = Counter()
    cube = list(product((1, -1), (2, -2), (3, -3)))
    for mask in range(256):
        # Keep the first three variables even for the empty core.
        check(9, [c for k, c in enumerate(cube) if mask >> k & 1], counts)

    # A second unsatisfiable core has no fully signed triple. Depending
    # on variable 1, one half forbids all settings of (2,3) or (2,4).
    split = [(a, b, c if a > 0 else (4 if c > 0 else -4)) for a, b, c in cube]
    check(10, split, counts)
    check(10, split + [split[-1]], counts)
    for k in range(8):
        check(10, split[:k] + split[k + 1 :], counts)
    print("Direct triangle checks", dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
