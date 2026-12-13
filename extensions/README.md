# Additional applications to graph recognition

**Callam Ingram · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Research draft v0.3.0-draft.1 · [AI contributions](../CONTRIBUTIONS.md)**

Two AI reviewers examined the applications in snapshot 774bdfd. See the [entry-by-entry audit](../papers/audit/README.md) for prior work and open attribution questions. The complexity results use polynomial many-one reductions. All graphs are finite, simple, explicitly represented and nonempty.

## Two short starting points

* [Normal graphs](NORMAL.md). A five-cycle forces every normal cover to make a colour choice. This gives a proposed NP-completeness proof.
* [Equistability and complementation](COMPLEMENT.md). A [270-vertex graph](graph270.json) gives a proposed negative answer to a question about equistability on both sides of complementation. This is a structural question, separate from recognition complexity.

## A map of the historical questions

[Boros, Gurvich and Milanič (BGM), Figure 1 and §9](https://arxiv.org/pdf/1505.05683#page=24) reported 19 recognition problems as open at the time of writing. Here is our accounting of those entries, **including previously known answers**. Rows group related problems. For a property $P$, “both” tests $P(G)$ and $P(\overline G)$, while “either” tests their inclusive disjunction. A single test applies only to $G$.

| Property | Tests counted | Proposed classification | Basis |
| --- | ---: | --- | --- |
| CIS | 1 | coNP-complete | [Tao, Yang and Zang](https://arxiv.org/abs/2608.11289), prior result |
| Quasi CIS | 1 | coNP-complete | §1 below |
| Triangle condition, equistability, strong equistability | 9 | coNP-complete | [Single](../followup/TRIANGLE.md) and [membership](../followup/RESULTS.md#5-three-recognition-consequences). Both and either in §1 |
| General partition (semi-weakly CIS) | 3 | $\Theta_2^P$-complete | Single, both and either, §2 |
| Weakly CIS | 1 | NP-complete | §3 |
| Weakly triangle | 3 | NP-complete | Single, both and either, §3 |
| Normal | 1 | NP-complete | [Separate proof](NORMAL.md) |

The table records dependencies, not a count of original discoveries. Several entries are immediate consequences of the same reduction. All three general partition classifications rely on the [unrestricted lower bound](../followup/GATE.md) and the [rank upper bound](../followup/RESULTS.md#4-the-unrestricted-problem). The other rows do not require that bound. No assertion is made that any question remained open until this draft.

## 1. Two complementary tests and quasi CIS

Use the [padded formula graph](../followup/TRIANGLE.md) $G$. For UNSAT it is CIS, meaning that every maximal clique hits every maximal independent set. For SAT it fails the triangle condition. The implications from CIS through general partition, strong equistability and equistability to the triangle condition are given in [BGM, §§2–4](https://arxiv.org/pdf/1505.05683#page=3).

Map the formula to $G+\overline G$, where $+$ is disjoint union. Its complement is the complete join $\overline G\vee G$. CIS is self-complementary and preserved by disjoint union since each maximal clique lives in one component and every maximal stable set is the union of one from each component. Hence both outputs are CIS in the positive case. In the negative case the same violating edge and stable set in the $G$ part work in both graphs. In the union extend the stable set by a maximal one from the other part, which sees neither endpoint. In the join the original set is already maximal. This proves all six hardness transfers for both and either. Weak chordality is preserved by complementation, disjoint union and join, since a hole or antihole of length at least five is connected and so is its complement. For membership use [the negative certificates](../followup/RESULTS.md#5-three-recognition-consequences) on a failing side for “both” or on each side for “either”.

A graph is quasi CIS if at most one pair of a maximal clique and maximal stable set is disjoint [BGM, §5](https://arxiv.org/pdf/1505.05683#page=7). Two different such pairs certify failure. Use $G$ itself. In the SAT case each satisfying assignment gives a maximal stable set missing any fixed maximal clique through the two fresh markers. There are at least $7^2$ extensions of a satisfying assignment because the fresh triples are disjoint. The UNSAT case is CIS. This proves the assertion even on weakly chordal inputs.

## 2. General partition on both or either side

Write GP for general partition recognition, equivalent to asking whether every edge lies in a strong clique. Use the proposed [rank upper bound](../followup/RESULTS.md#4-the-unrestricted-problem) twice, still within logarithmically many NP queries. For hardness we reduce GP itself, relying on [the proposed lower bound](../followup/GATE.md). Both transformations below work independently of the complexity classification.

**Either.** Map $G$ to its disjoint union with the 3-sun, a triangle with one new tip on each edge. The sun is GP because its tip triangles are strong. Its complement is the net, a triangle with three private leaves. The stable set of leaves misses every clique through an edge of the central triangle, so the net fails GP. Both disjoint union and join are conjunctive for GP [BGM, Proposition 4.4](https://arxiv.org/pdf/1505.05683#page=5). For the converse directions, a strong clique lives in a component for a union and restricts to a strong clique on each side for a join, by the form of their maximal stable sets. Thus only the original side can pass, precisely on GP inputs.

**Both.** Form $J$ from $\overline G$ by replacing each vertex by five mutually adjacent copies and then attaching a separate tip to each resulting edge, as in [the second separation](COMPLEMENT.md#5-a-second-separation). This has quadratic order and can be written out in polynomial time. The tip triangles make $J$ GP. Its maximal cliques are the expanded old maximal cliques and the tip triangles.

A strong clique of $\overline J$ is a stable set meeting every maximal clique in $J$. Its old members project to a strong clique of $G$, with at most one copy per vertex. Conversely from any strong clique of $G$, take one copy per member and add exactly the tips of edges with neither end selected. This is stable in $J$ and meets every required clique. If $\overline J$ is GP, applying projection to two old copies of the ends of each edge of $G$ proves GP for $G$.

Suppose $G$ is GP. Prescribe two nonadjacent vertices of $J$. The prescribed old vertices project to a clique of size at most two in $G$. Extend that clique to a strong clique using GP, using a singleton for an isolate or any strong clique if nothing is prescribed. Keep the prescribed old copies. Each prescribed tip forbids its two old neighbors and none of them was prescribed. In each other group at most four of five copies are forbidden. Select available copies and complete by the tip rule. This meets the prescription, so $\overline J$ is GP. The construction gives hardness on complements of edge-simplicial graphs. In the sense of [BGM, p. 4](https://arxiv.org/pdf/1505.05683#page=4), each edge of $J$ belongs to a clique that is the closed neighborhood of a vertex, here the corresponding tip. Multiple maximal cliques through an edge are allowed. Four copies would fail even for a one-vertex input. The tips on disjoint edges of the old four-clique would forbid all its vertices.

## 3. Weakly triangle and weakly CIS

Call a maximal stable set good if each edge outside it has a common neighbor in the set. A graph is **weakly triangle** if good sets cover all nonedges, meaning both endpoints of every nonedge occur together in some good set. It is **weakly CIS** if there are families of maximal cliques covering the edges and maximal stable sets covering the nonedges with every selected clique meeting every selected stable set. These definitions are from [BGM, Definitions 3.1 and 4.2](https://arxiv.org/pdf/1505.05683#page=4). The tests are in NP by retaining one witness per required pair on each side. Weakly CIS is self-complementary and implies weakly triangle on both sides. Indeed a selected clique through an outside edge supplies a common neighbor in every selected stable set.

Use [Jackson, Theorem 5.1](https://arxiv.org/pdf/1512.03127#page=21). Deciding whether every proper prescription of at most two vertex colours extends to a proper three-colouring is NP-complete even when each edge belongs to exactly one triangle. We may add isolated vertices so the input $X$ has at least two vertices. Put $D=X\square K_3$. Its vertices are $(i,k)$, a vertex and a colour, joined for different colours at the same vertex or the same colour at adjacent vertices. All edges lie in exactly one triangle. All maximal cliques are triangles, either the three choices at one vertex or a triangle of $X$ in one layer. No third vertex can mix these two types of adjacency.

In $D$ a good stable set hits every triangle, since if it missed one then an edge of that triangle would have its unique common neighbor outside the set. Conversely a stable set hitting every triangle is maximal and good. It chooses one colour at every vertex and the assignment is proper. Every proper colouring gives such a set because each input triangle uses all three colours. Consequently the nonedges of $D$ are exactly the compatible two-vertex prescriptions, and good sets cover them precisely for robust colourability. Smaller prescriptions can be augmented to a compatible pair.

The same sets and all triangles witness weakly CIS whenever the nonedge test passes. This proves NP-hardness for weakly triangle, weakly CIS and weakly triangle on both sides. For “either” use $D+\overline D$. On a yes input both parts are weakly triangle, and every vertex in each part occurs in some nonedge because $D$ has neither isolates nor universal vertices. Their good sets therefore cover the vertices too. Taking unions of good sets gives good sets covering both internal and cross nonedges. On a no input a nonedge of $D$ with no good witness still fails in the union and in the complementary join. In the union any witness restricts to a good set of $D$, and in the join a stable set containing that pair is confined to $D$.

## Verification and search limits

Run `python3 -B extensions/replay.py` from the root with NetworkX installed. Add `--full` for the complete direct normality census and `--lean` to type-check the cover equivalence and local cycle lemma using the follow-up toolchain. These tests have their own [scope and review status](../CONTRIBUTIONS.md).

[Tests](test_transfer.py) and [recorded output](transfer.log) cover all nonempty atlas graphs through four vertices for the GP transformations, including direct checks of the lifted pairs. Of the 18 GP inputs, one is negative. The colouring tests include six edgeless inputs, twelve robust inputs with edges, one colourable nonrobust graph and one uncolourable graph. The union and complementary join now include the ten-vertex nonrobust case as a negative control. They compare colourings and good sets on small products and use exact-one constraints on all tested products. These computations do not certify polynomial-time reductions. See also [the normal graph tests](test_normal.py) and [the complement tests](test_complement.py).

The literature review used selected web and arXiv searches for weakly CIS, weakly triangle, semi-weakly CIS, (2,2)-CIS, quasi CIS, normal covers in the sense of Körner, equistability under complementation and restricted forms of Orlin's conjecture. Names have collisions, including clique-normal hypergraphs and unrelated robust-colouring objectives. The review did not establish priority. Please report earlier proofs, independently check the coverage quantifiers, and distinguish recognition questions from the structural implications in BGM §9.
