# Greedy Matchings and Strong Cliques

**Callam Ingram** · Research draft **v0.2.0-draft.1** · Prepared 12 December 2026

**Can a sequence of valid choices get stuck even when a perfect solution exists?** Two hypergraphs here have the same small obstruction. In one, all 16 maximal matchings are perfect. In the other, two extra matchings stop early and leave 48 of 144 tokens unused. This distinction leads to recognition problems about matchings, strong cliques and graph complements.

[Read the manuscript](output/pdf/greedy-matchings-and-strong-cliques.pdf) · [Authorship and AI use](CONTRIBUTIONS.md) · [Citation](CITATION.cff) · [Release notes](RELEASE.md)

> **Research status.** Callam Ingram directed the project. AI systems developed substantial parts of the mathematical arguments, wrote the code and text, and reviewed earlier drafts. There has been no external peer review. Priority is unverified. The proofs below are proposals open to correction.

## Start with a question

| Question | Proposed answer | Where to check |
| --- | --- | --- |
| Is every maximal matching perfect? | coNP-complete for explicitly listed uniform partite hypergraphs of variable rank, even with a supplied perfect matching and individual edge extendibility | [Theorem 1](PROOF.md#2-main-theorem) |
| Is there a perfect matching and do all maximal matchings have equal size? | DP-complete for unrestricted rank with mixed edge sizes | [Theorem 3](PROOF.md#4-mixed-edge-sizes) |
| Does every edge belong to a clique meeting every maximal independent set? | $\Theta_2^P$-complete in general, coNP-complete on weakly chordal graphs | [Upper bound](followup/RESULTS.md#4-the-unrestricted-problem) · [Lower bound](followup/GATE.md) · [Six problems](followup/SIX.md) |
| Is testing the triangle condition coNP-complete? | Yes, even on weakly chordal graphs | [Short proof](followup/TRIANGLE.md) · [2003 conjecture](https://doi.org/10.1007/978-3-540-39890-5_24) |

The first two questions agree on uniform inputs. DP here means the class of intersections of an NP and a coNP language. The original [graph hardness proof](PROOF.md#3-general-partition-graphs) gives the lower bound of coNP-hardness. The follow-up uses a different construction for the proposed exact general bound.

## New exploratory applications

These additions have **not** received the two earlier AI reviews.

* [Normal graphs](extensions/NORMAL.md). A five-cycle forces a colouring choice in a pair of intersecting covers. The proposed reduction gives NP-completeness even on connected graphs of diameter at most four and clique number four.
* [Equistability and complements](extensions/COMPLEMENT.md). A [270-vertex example](extensions/graph270.json) proposes a negative answer to the restricted form of Orlin's conjecture in [Boros, Gurvich and Milanič, §9](https://arxiv.org/pdf/1505.05683#page=24).
* [Recognition map](extensions/README.md). This traces the 19 entries reported open in that paper to earlier results, the proposed proofs and their corollaries. Several entries use the same argument. The count includes prior work.

## Try the two offline demonstrations

Download this version and extract it. Open [index.html](index.html) to step through the two matching examples, or [followup/coverage.html](followup/coverage.html) to see which graph leaves one edge uncovered. Each file works offline. The second page switches between recorded computations.

| Matching example | Four-edge stops | Six-edge stops |
| --- | ---: | ---: |
| [All eight clauses](examples/unsat.json) | 0 | 16 |
| [One repeated clause replacing a different clause](examples/sat.json) | 2 | 16 |

Both unpadded examples have 24 parts and 32 edges. Switch to the same 70-token restriction to compare the three surviving edges.

## Reproduce the checks

From the extracted directory, the first two commands use only the Python standard library with Python 3.10 or newer. The graph suites also need NetworkX. The tested versions were Python 3.12.1 and NetworkX 3.3. Use an environment with NetworkX installed for the last two commands.

```sh
python3 -B demo.py
python3 -B verification/reproduce.py
python3 -B followup/replay.py
python3 -B extensions/replay.py
```

For the two larger censuses, the interactive replay and the Lean checks, run the following commands with the [formal replay tools](verification/README.md#replay), Node and NetworkX available.

```sh
python3 -B verification/reproduce.py --full --node --lean
python3 -B followup/replay.py --lean
python3 -B extensions/replay.py --full --lean
```

The [manifest](SHA256SUMS) covers the distribution except itself. See the [matching checks](verification/README.md), [graph tests](followup/README.md#replay) and [new tests](extensions/README.md#verification-and-search-limits) for the exact scope. Lean checks selected lemmas. Finite enumerations test examples. The complete reductions and complexity bounds are written proofs.

## Background and citation

This project started with graph rewriting. The [local test](PROOF.md#5-where-the-local-algorithm-applies) follows from the structure argument of [Caro, Sebő and Tarsi](https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/jalg96cst.pdf). The matching proof adapts [Tao, Yang and Zang's graph](https://arxiv.org/abs/2608.11289). The global classifications concern explicit combinatorial inputs. They do not determine the dynamics of a particular Wolfram rule.

Suggested citation — Ingram, Callam (2026). *Greedy Matchings and Strong Cliques*. AI-assisted research draft, v0.2.0-draft.1. [Repository](https://github.com/KindaCallam-io/greedy-matching-study). Include the commit if citing a development snapshot.

[Prior work](LITERATURE.md) · [Adversarial review](REVIEW.md) · [AI contributions](CONTRIBUTIONS.md). Counterexamples and earlier references are welcome.
