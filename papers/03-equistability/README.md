# Recognizing the triangle condition and equistability

**Callam Ingram** · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Paper 03 · Research draft v0.3.0-draft.1 · December 2026

[PDF](paper.pdf) · [Series](../../README.md) · [Literature audit](../audit/README.md) · [AI contributions](../../CONTRIBUTIONS.md)

## Abstract

A padded version of a known CIS reduction separates graphs whose maximal cliques meet every maximal independent set from graphs failing the triangle condition at a designated edge. We propose coNP-completeness for the triangle condition and two weight-existence tests on weakly chordal graphs. We derive complementary variants and a quasi CIS corollary. The fixed-edge literature requires further comparison.

[Kloks, Lee, Liu and Müller, §5, Conjecture 1](https://doi.org/10.1007/978-3-540-39890-5_24) proposed in 2003 that testing the triangle condition is coNP-complete. The [full text, §5](https://www.researchgate.net/publication/220752588_On_the_Recognition_of_General_Partition_Graphs) states this conjecture immediately before the references. The triangle condition asks whether for **each** maximal independent set $S$ and each edge $ab$ with both ends outside $S$, some vertex of $S$ is adjacent to both $a$ and $b$.

**Proposed theorem.** Recognition of graphs satisfying the triangle condition is coNP-complete, even among weakly chordal graphs. In the reduction every positive instance is CIS, meaning that each maximal clique intersects every maximal independent set. In every negative instance the violation occurs at one explicitly designated edge. There may be other violations.

The construction and the positive direction below come from [Tao, Yang and Zang, steps (5)–(8) and assertions (10)–(12)](https://arxiv.org/pdf/2608.11289#page=3). We spell out the argument to check that it still works after adding disjoint clauses. The observation for the triangle condition is that those clauses give an edge whose two ends have no common neighbor in a satisfying assignment. The weak chordality argument is in [the structural lemma](../../followup/RESULTS.md#1-a-weakly-chordal-reduction).

## A padded formula construction

A negative certificate exhibits $S$ and $ab$. Check that $S$ is independent and dominates every outside vertex. Verify that $a$ and $b$ are adjacent, both are outside $S$, and they have no common neighbor in $S$. This is polynomial. If the graph class is part of the language, a chordless cycle of length at least five in the graph or its complement also certifies failure of weak chordality.

Reduce from UNSAT for formulas with three distinct variables per clause. The [corresponding SAT problem is NP-complete](https://arxiv.org/abs/1912.08032). Use just the occurring variables. Append two clauses on disjoint fresh triples, with all signs positive. This preserves satisfiability. Call their indices $j_1,j_2$. For $n$ variables and $m$ clauses after padding build the following graph.

* Make one opposite pair of adjacent literals per variable. Put no edges between different literal pairs.
* For clause $j$, make a row with a singleton marker $M_j$ and one adjacent pair of signed fillers for each absent variable. Call each such singleton or pair a slot. There are no edges between different slots of one row. Join distinct rows completely.
* A literal in the clause sees the whole row. Its opposite sees none of the row. A literal on an absent variable sees only its same-sign filler there.

The order is $2n+m(2n-5)$ and all edges can be listed in polynomial time.

**Satisfiable case.** Select the true literals. This independent set is maximal, since it excludes each opposite literal and meets the neighborhood of every row vertex via a true clause literal. The markers $M_{j_1},M_{j_2}$ are adjacent and neither is selected. A common literal neighbor would have to occur in both fresh clauses. There is none.

**Unsatisfiable case.** Fix a maximal independent set $S$. If it used only literals, it would choose one per variable. The marker of any false clause could then be added. This contradicts unsatisfiability and maximality. Hence $S$ uses a row $j$, and all its row vertices lie in that one row.

For a variable in clause $j$, the clause sign sees the whole row. Its opposite must be selected. For an absent variable at most one filler of the pair is selected, so at least one of its two literals can be chosen if both are missing. Thus $S$ chooses exactly one literal of every variable. It contains the marker and exactly the filler opposite to each chosen absent-variable literal, by maximality. It hits every slot of row $j$.

Now consider a maximal clique $K$.

1. If $K$ contains two literals they are opposites, so one lies in $S$.
2. If $K$ contains no literal, it contains a full slot of row $j$. Otherwise one could add a vertex of that row, since all other rows are completely joined to it and a partial slot can be completed. Thus $K$ meets $S$.
3. Suppose $K$ contains exactly one literal $\ell$ and $\ell\notin S$. The opposite literal lies in $S$, so it cannot occur in clause $j$. If $\ell$ occurs there, maximality again forces a full slot in row $j$. Otherwise its variable is absent there. The unique neighbor of $\ell$ in row $j$ is its same-sign filler. This filler belongs to $S$ and must be in $K$ because it can coexist with $\ell$ and every vertex of every other row.

Thus every maximal clique hits $S$. Extend any edge outside $S$ to a maximal clique. Its intersection with $S$ supplies the common neighbor, proving the triangle condition. The [structural lemma](../../followup/RESULTS.md#1-a-weakly-chordal-reduction) applies to all rows, including the two fresh ones. This completes the proof.

## Excluding long holes and antiholes

**Structural lemma.** The graph in [§2.1 of the matching draft](../../PROOF.md#21-the-conflict-graph-comes-from-earlier-work), adapted from [Tao, Yang and Zang (5)–(8)](https://arxiv.org/pdf/2608.11289#page=3), is weakly chordal. The argument uses only the following properties.

* Literal vertices induce disjoint pairs. Each row consists of slots, each a singleton marker or a pair of adjacent fillers. Within a row there are no edges between slots. Different rows are completely joined.
* Into a fixed row a literal sees all, none, or just its one signed filler. For opposite literals the alternatives are all and none, or the two single fillers of one slot.

Thus the row subgraph has no induced path on four vertices. Indeed, a path using different rows would have the endpoints of every nonedge in one row. In a four-vertex path the nonedges connect all four vertices, but a single row is a union of cliques. This also rules out an induced four-vertex path in the complement of the row subgraph, since that path is self-complementary.

**No induced cycle of length at least five in the graph.** Suppose there is such a cycle. It has at least two literal vertices, since removing a sole literal leaves an induced path on at least four row vertices. A cycle made entirely of literals is impossible. Two consecutive literals would be opposites. Their other cycle neighbors are row vertices, nonadjacent to each other and hence in one row. They see the two different signs, each missing the other. This requires the two fillers of a single slot, which are adjacent. Consequently literals are separated by nonempty runs of row vertices.

There are at least two runs. Vertices in different runs are nonadjacent, so all row vertices lie in one row. Each literal sees its two distinct row neighbors and must therefore see the entire row. Inducedness forces exactly two row vertices. Separated literals then give a cycle of length at most four, a contradiction.

**No induced cycle of length at least five in the complement.** A five-cycle is self-complementary, so let the length be at least six. Literal vertices induce a complete multipartite graph with parts of size two. Four of them would induce minimum degree at least two, impossible on a proper subset of a chordless cycle. A cycle entirely of literals also has too many chords. Three literals must induce a path of length two and hence occur consecutively. There must be at least two literals by the same four-vertex path argument above.

If all literals are consecutive, the remaining run has at least three vertices in one row. An end literal of the literal run sees exactly one of these vertices. But in the complement a literal sees none, all, or all but one vertex of a row. Thus the only possibility is two separated literals. They are opposite signs. Each of the two row runs must have an attachment to both signs and each sign sees exactly one vertex per run. No run can have length at least three. In a run of length two the two attachments would have to be the opposite fillers of one slot, nonadjacent in the complement. This too is impossible. Both runs would have length one. This completes the lemma.

## Weight certificates

A graph is general partition if every edge lies in a clique meeting all maximal stable sets. A CIS graph has this property since each edge extends to a maximal clique.

By [Boros, Gurvich and Milanič, Theorems 2.1, 2.2 and 3.2](https://arxiv.org/pdf/1505.05683#page=3), general partition graphs are strongly equistable, strongly equistable graphs are equistable, and equistable graphs satisfy the triangle condition. The positive and negative instances above therefore separate all three intermediate decision problems. Each is coNP-hard on weakly chordal graphs. A maximal stable set and an offending edge directly certify failure of the triangle condition.

For the two weight problems let $W$ consist of **strictly positive** real weights $w$ solving $w(S)=1$ for all maximal stable sets. Equistability asks that one such weighting avoid $w(T)=1$ simultaneously for all other nonempty vertex subsets $T$. Strong equistability asks that for each such $T$ and each real $\gamma\le1$, some such weighting avoid $w(T)=\gamma$. With a nonempty vertex set, $W$ empty precludes both properties. Indeed if there are no other nonempty subsets the graph is a singleton and $W$ is nonempty.

If $W$ is nonempty, equistability fails exactly when one such $T$ has weight identically one on $W$. A finite union of proper affine hyperplanes cannot cover the nonempty relatively open region $W$ in its affine solution space. Strong equistability fails exactly when some such $T$ has constant weight at most one on $W$, by its quantifiers.

For a negative certificate guess at most $n+1$ augmented rows from actual maximal stable sets. Use rational linear programming to test strict positivity by imposing $w_i\ge t$, $0\le t\le1$ and maximizing $t$, treating infeasibility or optimum zero as failure. If no positive solution exists even for this sublist, accept. Otherwise guess a nonempty $T$ that is not a maximal stable set and test whether its linear form is constant on the affine solutions of the guessed equations, and whether the constant equals one or is at most one as applicable. Gaussian elimination suffices. Positivity is relatively open, so constancy on the positive solutions is equivalent to constancy on the affine space. Any obstruction on a sublist survives all remaining equations, and taking a basis of the full augmented rows ensures completeness. No real constant needs to be guessed. Both recognition problems are therefore in coNP even on general graphs.

The same recognition statements hold with a nonnegative convention. An equistable vector cannot have a zero coordinate, since deleting that vertex from a maximal stable set containing it would preserve the sum. For strong equistability each coordinate can be made positive by the singleton test at $\gamma=0$, or is forced to one if its singleton is maximal. Average those witnesses to obtain a positive vector. A small perturbation of any avoiding witness towards that average preserves the required inequality and gives positivity.

The weight arguments concern existence of a suitable weighting. [Milanič and collaborators' earlier cost verification result](https://doi.org/10.1007/s10479-010-0720-3) concerns a given weighting.

## Two complementary tests and quasi CIS

Use the [padded formula graph](../../followup/TRIANGLE.md) $G$. For UNSAT it is CIS, meaning that every maximal clique hits every maximal independent set. For SAT it fails the triangle condition. The implications from CIS through general partition, strong equistability and equistability to the triangle condition are given in [BGM, §§2–4](https://arxiv.org/pdf/1505.05683#page=3).

Write $+$ for disjoint union and $\vee$ for complete join. Map the formula to $G+\overline G$, where $+$ is disjoint union. Its complement is the complete join $\overline G\vee G$. CIS is self-complementary and preserved by disjoint union since each maximal clique lives in one component and every maximal stable set is the union of one from each component. Hence both outputs are CIS in the positive case. In the negative case the same violating edge and stable set in the $G$ part work in both graphs. In the union extend the stable set by a maximal one from the other part, which sees neither endpoint. In the join the original set is already maximal. This proves all six hardness transfers for both and either. Weak chordality is preserved by complementation, disjoint union and join, since a hole or antihole of length at least five is connected and so is its complement. For membership use [the negative certificates](../../followup/RESULTS.md#5-three-recognition-consequences) on a failing side for “both” or on each side for “either”.

A graph is quasi CIS if at most one pair of a maximal clique and maximal stable set is disjoint [BGM, §5](https://arxiv.org/pdf/1505.05683#page=7). Two different such pairs certify failure. Use $G$ itself. In the SAT case each satisfying assignment gives a maximal stable set missing any fixed maximal clique through the two fresh markers. There are at least $7^2$ extensions of a satisfying assignment because the fresh triples are disjoint. The UNSAT case is CIS. This proves the assertion even on weakly chordal inputs.

## Reproducible check

Run `python3 -B test_triangle.py` with NetworkX installed. The [script](../../followup/test_triangle.py) builds the graphs using the earlier referee code and independently enumerates maximal independent sets as maximal cliques of the complement. For a set containing a row vertex, it checks every outside edge for a common neighbor in the set. For a set made up of literals it checks the designated edge directly. A truth table gives the expected number of such failures.

The [recorded run](../../followup/triangle.log) includes every subset of the eight signed clauses on a single triple, a second unsatisfiable formula using two different triples, a repeated clause and eight single-clause deletions. The empty core deliberately retains three unused variables. Of the 266 padded graphs, 263 came from satisfiable formulas and three from unsatisfiable ones. Of 161,168 maximal independent sets, 110,208 passed on every outside edge and 50,960 failed at the designated edge. This finite check tests the construction. The proof above supplies the general argument.

## Scope and prior work

**Unresolved overlap.** Dhivya R., Nandini A Ayyasamy and Shalu M A have a [November 2026 supplementary record](https://doi.org/10.13140/RG.2.2.11310.75846) concerning the fixed edge triangle condition. We could verify only the metadata. Check the underlying theorem before claiming priority for either the fixed-edge or all-edges result. See the [literature audit](../../papers/audit/README.md).

This argument also shows why one construction gives several hardness results. On weakly chordal inputs it separates CIS graphs from graphs failing the triangle condition. Any property that holds on all CIS graphs and implies the triangle condition on these inputs inherits **coNP-hardness**. Membership requires a separate argument. For example, [RESULTS, §5](../../followup/RESULTS.md#5-three-recognition-consequences) gives the negative certificates for equistability and strong equistability.

* [Boros, Gurvich and Milanič, concluding discussion, p. 24](https://arxiv.org/pdf/1505.05683#page=24) record the triangle conjecture and the recognition questions as of that paper. A historical open question alone cannot establish present priority.
* [Milanič, Orlin and Rudolf](https://doi.org/10.1007/s10479-010-0720-3) prove coNP-completeness of verifying a given cost function. Recognition here asks whether a suitable function exists. [Recognizing k-equistable graphs in FPT time](https://arxiv.org/abs/1503.01098) concerns bounded integer weights.
* [The recognition of triangle graphs](https://doi.org/10.1016/j.tcs.2012.02.042) studies a geometric intersection class. The condition here refers to maximal independent sets.
* [Tao, Yang and Zang](https://arxiv.org/abs/2608.11289) prove the general CIS classification. Our deduction uses their construction. We do not claim their graph or their general theorem as original.

## Evidence and attribution

See entries 2–11 of the audit. The general quasi CIS conclusion already follows from the published CIS theorem by taking two disjoint copies. The padded proof additionally handles weak chordality.

Callam Ingram directed this project. AI systems contributed substantially to the mathematical arguments, text, code and internal reviews. These are proposed results without external peer review or established publication priority. References appear alongside the arguments that use them.
