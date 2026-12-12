"""Run two four-variable instances and optionally export all tokens to JSON."""
from collections import Counter
from itertools import product
from pathlib import Path
from reduction import construct
import argparse
import json


def example(sat):
    clauses = [list(c) for c in product((1,-1), (2,-2), (3,-3))]
    if sat:
        clauses[-1] = clauses[0].copy()
    return construct(4, clauses)


def run(out=None):
    for sat in (False, True):
        f = example(sat)
        h = f.host
        label = 'sat' if sat else 'unsat'
        solutions = sorted(h.maximal_matchings())
        sizes = dict(sorted(Counter(map(len, solutions)).items()))
        u = h.check_witness(f.local_triple())
        assert h.perfect(f.supplied)
        assert all(h.maximal(s) for s in solutions)
        print(label, 'rank', f.rank, 'tokens', h.order, 'supports', len(h.edges),
              'maximal counts by size', sizes, 'local witness tokens', len(u))
        if out is not None:
            data = dict(n=f.n, clauses=f.clauses, part_size=f.part_size, rank=f.rank,
                        token_count=h.order, names=f.names, edges=list(map(sorted,h.edges)),
                        supplied_perfect=f.supplied, blocking_triple=f.local_triple(),
                        maximal_matchings=solutions)
            out.mkdir(exist_ok=True, parents=True)
            (out / (label+'.json')).write_text(json.dumps(data, indent=1)+'\n')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--export', type=Path)
    run(p.parse_args().export)
