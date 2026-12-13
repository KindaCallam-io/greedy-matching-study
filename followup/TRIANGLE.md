# The triangle condition on weakly chordal graphs

**Callam Ingram · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Research draft v0.3.0-draft.1 · [AI contributions](../CONTRIBUTIONS.md) · No external peer review · Priority unverified**

[Kloks, Lee, Liu and Müller, §5, Conjecture 1](https://doi.org/10.1007/978-3-540-39890-5_24) proposed in 2003 that testing the triangle condition is coNP-complete. The [full text, §5](https://www.researchgate.net/publication/220752588_On_the_Recognition_of_General_Partition_Graphs) states this conjecture immediately before the references. The triangle condition asks whether for **each** maximal independent set $S$ and each edge $ab$ with both ends outside $S$, some vertex of $S$ is adjacent to both $a$ and $b$.

**Proposed theorem.** Recognition of graphs satisfying the triangle condition is coNP-complete, even among weakly chordal graphs. In the reduction every positive instance is CIS, meaning that each maximal clique intersects every maximal independent set. In every negative instance the violation occurs at one explicitly designated edge. There may be other violations.

The construction and the positive direction below come from [Tao, Yang and Zang, steps (5)–(8) and assertions (10)–(12)](https://arxiv.org/pdf/2608.11289#page=3). We spell out the argument to check that it still works after adding disjoint clauses. The observation for the triangle condition is that those clauses give an edge whose two ends have no common neighbor in a satisfying assignment. The weak chordality argument is in [the structural lemma](RESULTS.md#1-a-weakly-chordal-reduction).

## Proof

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

Thus every maximal clique hits $S$. Extend any edge outside $S$ to a maximal clique. Its intersection with $S$ supplies the common neighbor, proving the triangle condition. The [structural lemma](RESULTS.md#1-a-weakly-chordal-reduction) applies to all rows, including the two fresh ones. This completes the proof.

## Reproducible check

Run `python3 -B test_triangle.py` with NetworkX installed. The [script](test_triangle.py) builds the graphs using the earlier referee code and independently enumerates maximal independent sets as maximal cliques of the complement. For a set containing a row vertex, it checks every outside edge for a common neighbor in the set. For a set made up of literals it checks the designated edge directly. A truth table gives the expected number of such failures.

The [recorded run](triangle.log) includes every subset of the eight signed clauses on a single triple, a second unsatisfiable formula using two different triples, a repeated clause and eight single-clause deletions. The empty core deliberately retains three unused variables. Of the 266 padded graphs, 263 came from satisfiable formulas and three from unsatisfiable ones. Of 161,168 maximal independent sets, 110,208 passed on every outside edge and 50,960 failed at the designated edge. This finite check tests the construction. The proof above supplies the general argument.

## Scope and prior work

**Unresolved overlap.** Dhivya R., Nandini A Ayyasamy and Shalu M A have a [November 2026 supplementary record](https://doi.org/10.13140/RG.2.2.11310.75846) concerning the fixed edge triangle condition. We could verify only the metadata. Check the underlying theorem before claiming priority for either the fixed-edge or all-edges result. See the [literature audit](../papers/audit/README.md).

This argument also shows why one construction gives several hardness results. On weakly chordal inputs it separates CIS graphs from graphs failing the triangle condition. Any property that holds on all CIS graphs and implies the triangle condition on these inputs inherits **coNP-hardness**. Membership requires a separate argument. For example, [RESULTS, §5](RESULTS.md#5-three-recognition-consequences) gives the negative certificates for equistability and strong equistability.

* [Boros, Gurvich and Milanič, concluding discussion, p. 24](https://arxiv.org/pdf/1505.05683#page=24) record the triangle conjecture and the recognition questions as of that paper. A historical open question alone cannot establish present priority.
* [Milanič, Orlin and Rudolf](https://doi.org/10.1007/s10479-010-0720-3) prove coNP-completeness of verifying a given cost function. Recognition here asks whether a suitable function exists. [Recognizing k-equistable graphs in FPT time](https://arxiv.org/abs/1503.01098) concerns bounded integer weights.
* [The recognition of triangle graphs](https://doi.org/10.1016/j.tcs.2012.02.042) studies a geometric intersection class. The condition here refers to maximal independent sets.
* [Tao, Yang and Zang](https://arxiv.org/abs/2608.11289) prove the general CIS classification. Our deduction uses their construction. We do not claim their graph or their general theorem as original.

A targeted follow-up on 12 December 2026 searched web and arXiv results, Crossref titles and zbMATH Open for variants of *equistability*, *strongly equistable*, *recognizing equistable graphs*, *triangle condition problem*, *general partition graphs* and *triangle graphs*. The search identified no earlier equivalent classification for these three recognition questions in the material inspected. It was limited to selected texts, abstracts and titles. OpenAlex returned rate limits and two zbMATH requests returned HTTP 404. Neither was counted as a negative result. The existence of earlier or concurrent work remains possible.
