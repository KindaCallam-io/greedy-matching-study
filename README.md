# Greedy Matchings and Strong Cliques

**Callam Ingram** · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Five research drafts · v0.3.0-draft.1 · December 2026

[Start with the interactive tour](explore.html) · [Browse the five papers](#five-papers) · [Check the literature](papers/audit/README.md) · [Reproduce the checks](#reproduce-the-checks) · [AI contributions](CONTRIBUTIONS.md)

**Can a valid move prevent a perfect solution?** In the graph below a move uses three arrows of the form $x \to y$, $x \to z$, $y \to w$, with four distinct vertices. Each arrow can be used once. Two choices from the very same start have different endings.

![On the left, ab, ac and bd block every further move. On the right, ab, ac and cg leave bd, bf and dh available for a second move.](guide/six.svg)

The left choice is **maximal** because nothing else fits. The right choice is **maximum** because no collection can contain more than two moves. It is also **perfect** because it uses every arrow. This distinction led from rewriting experiments to questions about matching, graph recognition and complementary graphs.

> **Research status** · These are proposed proofs. AI systems contributed substantially to the mathematics, writing, code and internal review under Callam Ingram's direction. External peer review and publication priority remain outstanding. The [audit](papers/audit/README.md) distinguishes established results, corollaries and unresolved overlap.

## Five papers

**New standalone note · 15 December 2026**

[Recognizing normal graphs is NP-complete (three-page PDF)](papers/04-covers/normal-graphs.pdf) · [LaTeX source](papers/04-covers/normal-graphs.tex)

This companion to Paper 04 gives a self-contained proof using a five-cycle. It also shows that the problem remains NP-complete when the independent-set family may have at most four members.

| Start with a question | Read the argument | Inspect the evidence |
|---|---|---|
| **01** Can every greedy choice be completed? | [Perfect hypergraph matching](papers/01-matchings/README.md) · [PDF](papers/01-matchings/paper.pdf) | [Two example inputs](examples/) · [Verification](verification/README.md) |
| **02** Does every edge lie in a clique meeting every maximal independent set? | [Strong cliques and general partition](papers/02-cliques/README.md) · [PDF](papers/02-cliques/paper.pdf) | [Six-problem table](followup/SIX.md) · [Coverage construction](followup/GATE.md) |
| **03** Can weights identify all maximal independent sets? | [Triangle condition and equistability](papers/03-equistability/README.md) · [PDF](papers/03-equistability/paper.pdf) | [Test cases](followup/test_triangle.py) · [Fixed-edge lead](papers/audit/README.md#why-the-distinctions-matter) |
| **04** Can two covers meet across every pair of sets? | [Normal graphs and related covers](papers/04-covers/README.md) · [PDF](papers/04-covers/paper.pdf) | [Lean equivalence](extensions/Normality.lean) · [1,253-input census](extensions/normal-full.log) |
| **05** Which properties survive reversing adjacency? | [Equistability and complements](papers/05-complements/README.md) · [PDF](papers/05-complements/paper.pdf) | [270-vertex example](extensions/graph270.json) · [Exact arithmetic](extensions/test_complement.py) |

**First visit?** Try the six arrows and the five-cycle puzzle in the [offline tour](explore.html). GitHub previews HTML as source. Download this branch with **Code → Download ZIP**, extract it and open `explore.html` in a browser. It works without a server or internet connection. All five manuscripts can also be read directly on GitHub.

**Reviewing a claim?** The [19-entry map](extensions/README.md) follows Figure 1 of [Boros, Gurvich and Milanič](https://arxiv.org/pdf/1505.05683#page=24). It counts decision problems, including the published CIS theorem. It combines overlapping consequences of a few constructions. Paper 05 answers separate structural questions. See the [source and proof guide](papers/README.md) for shared arguments, terminology and checks.

## How the ideas connect

1. **Local versus global.** A small obstruction settles a question about all restrictions. It cannot alone decide whether a greedy run on the entire input can stop early. The examples below share the same obstruction but disagree on the global answer.
2. **From matchings to cliques.** Make each hyperedge a vertex. Join two vertices when their hyperedges intersect. Matchings become independent sets, and the hyperedges using any fixed token form a clique. A strong clique meets every maximal independent set. This translates coverage into a graph question.
3. **Changing the quantifiers.** Requiring a clique to meet every maximal independent set differs from choosing two families that meet across all pairs. Paper 04 shows how the latter can encode a colouring.
4. **Testing the reverse implication.** A graph can have the required weights without the required cliques. Paper 05 constructs explicit examples even when the complement must pass a weight test too.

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

Suggested citation — [Ingram, Callam](https://orcid.org/0009-0007-1492-0907) (2026). *Greedy Matchings and Strong Cliques*. AI-assisted research draft, v0.3.0-draft.1. [Repository](https://github.com/KindaCallam-io/greedy-matching-study). Include the commit if citing a development snapshot.

[Prior work](LITERATURE.md) · [Adversarial review](REVIEW.md) · [AI contributions](CONTRIBUTIONS.md). Counterexamples and earlier references are welcome.
