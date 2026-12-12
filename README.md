# Can every maximal matching be perfect?

**Research draft for independent review · 12 December 2026**

Consider a collection of tasks. Each task consumes a fixed set of tokens and each token can be used once. One schedule uses every token. Can another schedule get stuck while some tokens remain?

The draft gives a **coNP-completeness proof** for deciding whether every maximal matching is perfect in an explicitly listed hypergraph. Even when each edge takes one token per part and a perfect matching is supplied, recognition remains hard as the number of parts grows.

[Read the proof](PROOF.md) · [Check the verification scope](verification/README.md) · [See the source trail](LITERATURE.md) · [Open the interactive comparison offline](index.html)

## Where it comes from

The question goes back to [Caro, Sebő and Tarsi (1996), p. 155](https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/jalg96cst.pdf#page=19). The proof adapts the conflict graph in [Tao, Yang and Zang (2026)](https://arxiv.org/abs/2608.11289). The key step here is a polynomial-size representation by equal-sized parts. The construction also gives a coNP-hardness result for recognizing general partition graphs. It leaves the exact complexity of that graph problem unresolved.

This work began with a local test for competing matches in token rewriting. The test looks for a restriction of the host on at most $3k-2$ tokens when the largest edge has size $k$. The global question asks about the host exactly as supplied. The pair of examples below demonstrates the difference.

## Try it locally

Python 3.10 or later is sufficient. There are no Python package dependencies.

```sh
python3 -B demo.py
python3 -B verify.py
```

To inspect the token lists and all maximal matchings, open the two files under [examples](examples/). To regenerate them use `python3 -B demo.py --export examples`. The interactive comparison runs by opening the downloaded `index.html` in a browser. It needs no server or external scripts.

| Example | Size-4 maximal matchings | Size-6 maximal matchings | Every maximal matching perfect? |
| --- | ---: | ---: | --- |
| [All eight clauses](examples/unsat.json) | 0 | 16 | Yes |
| [One clause repeated in place of another](examples/sat.json) | 2 | 16 | No |

Each host has 144 tokens, 24 parts and 32 edges. A perfect matching has size six. Each host also contains the same local obstruction on 70 tokens, with identical token IDs. That obstruction alone cannot decide the full-host question.

## Files and limitations

* `matching.py` implements the induced test, maximal matching enumeration and the exact-cover component. The maximal matching enumerator takes exponential time in the worst case.
* `reduction.py` constructs the partite hypergraph and a perfect matching from a formula.
* `verify.py` compares the incidence representation with the source graph, enumerates small instances independently and checks the separate local test.
* [verification](verification/) contains Lean sources, an independent kernel replay configuration and the test records.

These are proposed results, with AI-assisted research and implementation. There has been no external peer review. Priority is unverified. A useful review would check the equal-part construction, identify earlier equivalent results, and examine the two definitions of greedy matchability. The computational claims here concern explicit hypergraphs. They do not establish a complexity classification for the dynamics of an individual Wolfram model.
