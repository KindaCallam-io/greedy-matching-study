"""An explicit partite incidence realization of the Tao–Yang–Zang graph.

Clauses use signed integers, with variable indices 1 through n. A sign of +1
selects the positive literal. See PROOF.md for the role of each part.
"""
from dataclasses import dataclass
from matching import Host


@dataclass(frozen=True)
class Instance:
    n: int
    clauses: tuple[tuple[int, ...], ...]
    names: tuple[tuple, ...]
    host: Host
    supplied: tuple[int, ...]

    @property
    def part_size(self):
        return 2 * self.n - 2

    @property
    def rank(self):
        return (self.n + len(self.clauses)) * (self.n - 2)

    def local_triple(self):
        c = self.clauses[0]
        return tuple(self.names.index(z) for z in (('M', 0), ('L', c[0]), ('L', c[1])))


def construct(n, clauses):
    """Unpadded layout. Use reduce_formula for the full promise reduction."""
    clauses = tuple(tuple(c) for c in clauses)
    if type(n) is not int or n < 4 or not clauses:
        raise ValueError("Require n >= 4 and at least one clause")
    if any(len(c) != 3 or any(type(x) is not int or not 1 <= abs(x) <= n for x in c)
           or len({abs(x) for x in c}) != 3 for c in clauses):
        raise ValueError("Use exactly three distinct variables in each clause")
    variables = range(1, n+1)
    m, b = len(clauses), n-2
    literals = {i: [('L', i), ('L', -i)] for i in variables}
    slots = []
    for j, c in enumerate(clauses):
        row = [[('M', j)]]
        for i in variables:
            if i not in c and -i not in c:
                row.append([('F', j, i), ('F', j, -i)])
        slots.append(row)
    names = tuple(z for pair in literals.values() for z in pair) + tuple(
        z for row in slots for slot in row for z in slot)
    incidence = {z: set() for z in names}
    count = 0

    def emit(blocks):
        nonlocal count
        if len(blocks) != n+b:
            raise ValueError("Wrong part size")
        seen = set()
        for block in blocks:
            for z in block:
                if z in seen:
                    raise ValueError("Label repeated within part")
                incidence[z].add(count)
                seen.add(z)
            count += 1
        if len(seen) != len(names):
            raise ValueError("Missing label in part")

    # One part for each (clause, shift). Line up arbitrary slots across two clauses.
    for h in range(m):
        for shift in range(b):
            cols = [[] for _ in range(b)]
            for j, row in enumerate(slots):
                for a, slot in enumerate(row):
                    cols[(a + (shift if h == j else 0)) % b].extend(slot)
            emit(list(literals.values()) + cols)

    # Separate one literal pair. The two special blocks consume one slot per row.
    for i in variables:
        for t in range(b):
            blocks = [literals[k] for k in variables if k != i]
            plus, minus = [('L', i)], [('L', -i)]
            leftovers = [[] for _ in range(b-1)]
            for j, c in enumerate(clauses):
                row = list(slots[j])
                if i in c or -i in c:
                    (plus if i in c else minus).extend(row.pop(t))
                else:
                    a = next(a for a, slot in enumerate(row) if ('F', j, i) in slot)
                    u, v = row.pop(a)
                    plus.append(u)
                    minus.append(v)
                for col, slot in zip(leftovers, row, strict=True):
                    col.extend(slot)
            emit(blocks + [plus, minus] + leftovers)

    host = Host(count, tuple(frozenset(incidence[z]) for z in names))
    # Falsify the first clause and choose positive literals elsewhere.
    true = {(-i if i in clauses[0] else i) for i in variables}
    chosen = tuple(k for k, z in enumerate(names)
                   if (z[0] == 'L' and z[1] in true) or z == ('M', 0) or
                   (z[0] == 'F' and z[1] == 0 and -z[2] in true))
    if not host.perfect(chosen):
        raise AssertionError("Constructed matching is not perfect")
    return Instance(n, clauses, names, host, chosen)


def reduce_formula(clauses):
    """Full reduction for the promises in Theorems 1 and 2, including padding.

    Nonzero signed integer variable names need not be consecutive. Only
    occurring variables count. Satisfiability is preserved, assignment counts
    need not be. The unpadded construct() is also used for small illustrations.
    """
    rows = tuple(tuple(clause) for clause in clauses)
    if any(len(c) != 3 or any(type(x) is not int or x == 0 for x in c)
           or len({abs(x) for x in c}) != 3 for c in rows):
        raise ValueError("Use three distinct variables as nonzero signed integers")
    ids = sorted({abs(x) for c in rows for x in c})
    renumber = {v: i for i, v in enumerate(ids, 1)}
    n = len(ids)
    normalized = tuple(tuple(renumber[abs(x)] * (1 if x > 0 else -1) for x in c)
                       for c in rows)
    padding = ((n+1, n+2, n+3), (n+4, n+5, n+6))
    return construct(n+6, normalized + padding)
