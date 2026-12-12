"""Independent exact-one tests on maximal cliques of the constructed H.

The solver has no knowledge of assignments, colours, or alternatives. Separators
speed up the exhaustive pair test. All maximal cliques come from the whole graph.
"""

from functools import lru_cache
from itertools import combinations, product
from collections import Counter, defaultdict
import networkx as nx
from gate import build


def bits(vs):
    return sum(1 << i for i in vs)


def exact_cover(rows, size):
    """Solve the exact-one equations with arbitrary positive/negative pins."""
    masks = sorted(map(bits, rows), key=int.bit_count, reverse=True)
    assert masks and all(masks)
    hits = [bits(j for j, m in enumerate(masks) if m >> i & 1) for i in range(size)]
    clashes = [0] * size
    for m in masks:
        for i in range(size):
            if m >> i & 1:
                clashes[i] |= m

    @lru_cache(maxsize=200000)
    def search(left, banned):
        if not left:
            return True
        # Larger equations first. Return immediately on an empty row.
        scan = left
        options = None
        while scan:
            m = masks[(scan & -scan).bit_length() - 1]
            remaining = m & ~banned
            if not remaining:
                return False
            if options is None or remaining.bit_count() < options.bit_count():
                options = remaining
                if options.bit_count() == 1:
                    break
            scan &= scan - 1
        while options:
            i = options.bit_length() - 1
            if search(left & ~hits[i], banned | clashes[i]):
                return True
            options ^= 1 << i
        return False

    def feasible(chosen, banned):
        left = (1 << len(masks)) - 1
        while chosen:
            if chosen & banned:
                return False
            i = (chosen & -chosen).bit_length() - 1
            left &= ~hits[i]
            banned |= clashes[i]
            chosen &= chosen - 1
        return search(left, banned)

    return feasible


def decompose(h, events, uv, copies):
    """Recover all equations directly. Assert copies share only controls."""
    home = {v: x for x, s in copies.items() for v in s}
    rows, systems = [], defaultdict(list)
    for c in nx.find_cliques(h):
        owners = {home[v] for v in c if v in home}
        if not owners:
            assert max(c) < len(events)
            rows.append(c)
            continue
        assert len(owners) == 1
        x = owners.pop()
        controls = (*uv, x)
        assert all(v in copies[x] or v in controls for v in c)
        local = tuple(
            sorted(
                (
                    controls.index(v)
                    if v in controls
                    else v - copies[x].start + len(controls)
                )
                for v in c
            )
        )
        systems[x].append(local)
    model = sorted(systems[0])
    assert all(
        sorted(systems[x]) == model and len(copies[x]) == len(copies[0]) for x in copies
    )
    return rows, model


def profiles(model, width, controls=3):
    # Each bit represents the feasibility of one control setting.
    solve = exact_cover(model, width + controls)
    end = 1 << controls

    def profile(pins):
        return bits(
            k for k in range(end) if solve((pins << controls) | k, k ^ (end - 1))
        )

    empty = profile(0)
    singles = [profile(1 << i) for i in range(width)]
    pairs = {
        (i, j): profile((1 << i) | (1 << j))
        for i, j in combinations(range(width), 2)
        if controls == 3
    }
    return empty, singles, pairs


def audit(a, n, clauses, expected, name):
    h, events, (u, v), copies = build(a, n, clauses)
    rows, model = decompose(h, events, (u, v), copies)
    w = len(copies[0])
    unrestricted, single, double = profiles(model, w)
    solve = exact_cover(rows, len(events))
    plain = bits(copies)

    @lru_cache(maxsize=250000)
    def joint(must, must_not):
        return solve(must, must_not)

    def extend(base_pins, conditions):
        for t in range(4):
            if any(i in base_pins and not t >> j & 1 for j, i in enumerate((u, v))):
                continue
            must = bits(i for i in base_pins if i < u)
            banned = 0
            if not unrestricted >> t & 1:
                must |= plain
            if not unrestricted >> (t + 4) & 1:
                banned |= plain
            for x, profile in conditions:
                if not profile >> t & 1:
                    must |= 1 << x
                if not profile >> (t + 4) & 1:
                    banned |= 1 << x
            if not (must & banned) and joint(must, banned):
                return True
        return False

    # Count all unordered pairs, with adjacent pairs as negative controls.
    total, missing = 0, []

    def check(i, j, ok, count=1):
        nonlocal total
        total += count
        if h.has_edge(i, j):
            assert not ok
        elif not ok:
            missing.append((i, j, count))

    for i, j in combinations(range(v + 1), 2):
        check(i, j, extend((i, j), ()))
    groups = Counter(single)
    for x, s in copies.items():
        for (i, j), p in double.items():
            check(s[i], s[j], extend((), ((x, p),)))
        for i in range(v + 1):
            results = {p: extend((i,), ((x, p),)) for p in groups}
            for j, p in enumerate(single):
                check(i, s[j], results[p])
    # No clique crosses two distinct copies, checked by decompose. Therefore
    # every pair across them is a nonedge. Group equal feasibility profiles.
    for x, y in combinations(copies, 2):
        for p, q in product(groups, repeat=2):
            check(
                copies[x][single.index(p)],
                copies[y][single.index(q)],
                extend((), ((x, p), (y, q))),
                groups[p] * groups[q],
            )
    assert total == len(h) * (len(h) - 1) // 2
    assert missing == ([] if expected else [(u, v, 1)]), missing[:10]
    print(
        name,
        "vertices",
        len(h),
        "maximal cliques",
        len(rows) + len(model) * len(copies),
        "nonedges",
        total - h.number_of_edges(),
        "uncovered",
        len(missing),
        flush=True,
    )
    return total - h.number_of_edges()


def vertex_audit(a, n, clauses, expected, name):
    h, events, uv, copies = build(a, n, clauses, vertex=True)
    rows, model = decompose(h, events, uv, copies)
    unrestricted, single, _ = profiles(model, len(copies[0]), 2)
    solver = exact_cover(rows, len(events))

    def extend(node=None, x=None, p=None):
        for t in range(2):
            if node == uv[0] and not t:
                continue
            pos = 1 << node if node is not None and node != uv[0] else 0
            neg = 0
            for j in copies:
                mask = p if x == j else unrestricted
                if not (mask >> t & 1):
                    pos |= 1 << j
                if not (mask >> (t + 2) & 1):
                    neg |= 1 << j
            if solver(pos, neg):
                return True
        return False

    missing = [v for v in range(uv[0] + 1) if not extend(v)]
    for x, block in copies.items():
        valid = {p: extend(x=x, p=p) for p in set(single)}
        missing.extend(v for v, p in zip(block, single) if not valid[p])
    assert missing == ([] if expected else list(uv)), missing[:10]
    print(
        "Vertex variant",
        name,
        "vertices",
        len(h),
        "uncovered",
        len(missing),
        flush=True,
    )
    return len(h)


def oracle_trees():
    # Heap numbering, internal nodes first, then leaves.
    counts = []
    for depth in range(4):
        leaves = 1 << depth
        for answers in range(1 << (leaves - 1)):
            i = 1
            while i < leaves:
                i = 2 * i + ((answers >> (i - 1)) & 1)
            correct = i - leaves
            wrong = []
            for path in range(leaves):
                i = 1
                wrong_no = False
                yes_all = True
                for j in reversed(range(depth)):
                    yes = bool((path >> j) & 1)
                    oracle = bool((answers >> (i - 1)) & 1)
                    wrong_no |= not yes and oracle
                    yes_all &= not yes or oracle
                    i = 2 * i + int(yes)
                wrong.append(wrong_no or not yes_all)
            for accepted in range(1 << leaves):
                bad = [
                    x for x in range(leaves) if not (accepted >> x & 1) and not wrong[x]
                ]
                assert bad == ([] if accepted >> correct & 1 else [correct])
        counts.append(1 << (2 * leaves - 1))
    print("Full answer trees through depth 3", sum(counts))


def truth_table():
    cube = list(product((1, -1), (2, -2), (3, -3)))
    total = nodes = 0
    for a, ok in ((nx.path_graph(2), True), (nx.wheel_graph(6), False)):
        for b, sat in ((cube, False), (cube[:-1], True)):
            total += audit(a, 4, b, ok or not sat, f"3-colourable={ok} SAT={sat}")
            nodes += vertex_audit(
                a, 4, b, ok or not sat, f"3-colourable={ok} SAT={sat}"
            )
    print("Complete four-case test, nonedges", total, "vertex variant vertices", nodes)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    oracle_trees()
    truth_table()
