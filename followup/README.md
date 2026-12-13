# Strong clique coverage and localizability

**Callam Ingram · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Research draft v0.3.0-draft.1 · [AI contributions](../CONTRIBUTIONS.md) · No external peer review · Priority unverified**

[Hujdurović, Milanič and Ries, §7](https://arxiv.org/pdf/1808.08817#page=19) left the complexity of recognizing general partition graphs open for general graphs and weakly chordal graphs. Our draft proposes $\Theta_2^P$-completeness in general and coNP-completeness on weakly chordal graphs. It also gives NP-completeness for every fixed independence number at least three and a polynomial algorithm at most two.

* [Six decision problems](SIX.md) collects the classification, prior results and the DP argument for partition existence.
* [Initial arguments](RESULTS.md) proves the restricted cases and the rank upper bound. It also covers equistability, strong equistability and the triangle condition.
* [The main reduction](GATE.md) gives the matching lower bound for edge coverage, then a vertex variant. The strongest claim allows a universal vertex and at most one uncovered edge. Even in the negative case every vertex of the edge construction lies in a strong clique.
* [Triangle condition](TRIANGLE.md) gives a short proof addressing Conjecture 1 of Kloks, Lee, Liu and Müller, with a separate discussion of priority.
* [Interactive cases](coverage.html) is a self-contained offline page. Download it and open it locally to compare the four recorded experiments.

The [original matching pre-release](https://github.com/KindaCallam-io/greedy-matching-study/releases/tag/v0.1.0-draft.1) contains only the earlier three results. This edition extends the second one. See the [new exploratory applications](../extensions/README.md) for later arguments. All statements in the earlier draft about limits of its proof refer to that draft.

## Why the proposed bound is exact

$\Theta_2^P$ consists of polynomial-time computations allowed logarithmically many adaptive questions to an NP oracle. The rank calculation compresses potentially exponentially many constraints to a basis with at most one more row than vertices. A final NP query checks a proposed basis and the covering cliques together.

For the reverse direction, each possible rejecting computation produces a graph. Its marked edge is covered exactly when some answer in that computation is wrong. All other edges must always be covered. Only one path can have all the correct answers. Taking a disjoint union turns the question of acceptance into an edge coverage test. The expensive step in the proof is establishing coverage for every other edge, including edges involving the auxiliary vertices.

## Replay

We tested Python 3.12.1 with NetworkX 3.3. NetworkX is the only third-party Python package required. Run these from this directory with assertions enabled. The first command runs all six follow-up suites in a temporary copy. The second adds the proof replay using the [same tools as the original release](../verification/README.md#replay), including Lean 4.36.0.

```sh
python3 -B replay.py
python3 -B replay.py --lean
```

To examine a single suite run its script directly. To regenerate the Lean export in this directory run `sh check.sh`. The replay checks the [distribution manifest](../SHA256SUMS) before and after the run.

| Test | Recorded scope |
| --- | --- |
| [test_gate.py](test_gate.py) · [log](gate.log) | Four graph–formula pairs per variant. All 148,729,746 edges across the four edge instances and all 22,014 vertices across four separate vertex instances. All 32,906 oracle and acceptance patterns for full binary trees through depth three. |
| [test_base.py](test_base.py) · [log](base.log) | Explicit outcome sets and partition operations through nine variables. Full adjacency and maximal cliques checked on one four-variable and two seven-variable bases. The nine-variable case checks partitions without building the graph. |
| [test_six.py](test_six.py) · [log](six.log) | All 1,252 nonempty graph atlas inputs through seven vertices, 510 signed-clause graphs, a broken padding control and palette tests for 3–6 colours. |
| [verify.py](verify.py) · [log](tests.log) | Perfect graph equations, triangle and weight conditions, holes and antiholes, robust colourings, including negative controls. |
| [test_triangle.py](test_triangle.py) · [log](triangle.log) | Direct triangle-condition checks on 161,168 maximal independent sets of 266 padded graphs, including three unsatisfiable instances. |
| [extra.py](extra.py) · [log](extra.log) | A fractional test that accepts all 6,625 edges of a graph with no strong clique, plus existence, single-edge and composition checks. |

### What the large count means

[gate.py](gate.py) takes a simple undirected graph, a dense variable count of at least four, and a nonempty list of clauses with exactly three distinct variables each. It constructs the complement $H$ of the desired input. The test uses one edge or a six-vertex wheel for the graph and the eight signed clauses on one triple or the first seven of them on four variables. The eight clauses rule out every assignment. The fourth variable is unused. Both choices are deliberate small tests of the construction.

The test enumerates the actual maximal cliques of $H$ with NetworkX and enforces exactly one selection in each. It checks that each equation outside the base touches just one copy and its controls, then verifies all copies have identical systems up to relabeling. For every setting of those controls, a generic exact-cover search determines which individual or paired selections inside one copy are possible. With controls fixed, copies are independent, so this information suffices to test the base and all cross-copy prescriptions. Equivalent pairs are counted by multiplicity. The total counts graph edges examined by this grouping method, **not** independent solver launches. Adjacent pairs in $H$ serve as negative controls. Only the wheel with seven clauses leaves the marked edge uncovered. The vertex variant omits one control and also has precisely the predicted failure.

### Proof and review boundary

The [Lean log](lean.log) reports 738 declarations in this separate export. [Consequences.lean](Consequences.lean) treats the triangle obstruction under the earlier layout assumptions. [Colour.lean](Colour.lean) treats the fibre and layer constraints abstractly. [Gate.lean](Gate.lean) proves the marked prescription given the base partition assumptions and copy equations, the three-position choice lemma, and the final logical equivalence given uniqueness of the truthful transcript. The construction of the base partitions, the full auxiliary pair analysis, classifications of maximal cliques, reductions, bit complexity and complexity theorems are written proofs. The checks do not formalize the article end to end.

An independent GPT-6.3 Astra review of the arguments reported no counterexample and identified ambiguities about equal event supports and wheel size. It also supplied the all-edge fractional counterexample, a nonrobust colouring example and the missing-sign control. We have incorporated those findings. The original edge construction used at least seven variables. The present version uses $w=\min(6,n)$ for $n\ge4$. An unwanted three-coordinate piece can still be split and the last-test reordering works at the effective cap. This relaxation is unnecessary for hardness and enables smaller direct experiments. The bundled tests exercise it. Review of an argument does not certify subsequent edits or the code.

A second independent AI reviewer, Claude Fable, examined the earlier seven-variable-minimum version of the edge argument (§§1–6) and the initial seven sections of RESULTS. It reported no fatal issue. Its checks of the base lemmas were by hand. Its separate toy-base search exhausted pairs on the two smaller graphs and sampled pairs on the larger two. The exceptional negative pair was resolved by decomposition after a direct search did not finish. We clarified the mixed partition, pair types and simulated paths. This report does not cover the entire later branch, including the four-variable relaxation, vertex variant, six-problem synthesis or subsequent edits. Neither review establishes novelty or constitutes external peer review.

Priority is unverified. The literature links identify dependencies and specific published questions. In particular, partition existence follows by combining prior ingredients. [SIX, §1](SIX.md#1-general-graphs-and-localizability) discusses a table entry that appears inconsistent with its cited theorem. Corrections and earlier references are welcome.
