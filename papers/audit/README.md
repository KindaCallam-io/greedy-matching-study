# Have the 18 classifications appeared elsewhere?

**Callam Ingram · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Research draft · Literature screen through 12 December 2026**

[Research guide](../../README.md) · [Search ledger](queries.tsv) · [Proof map](../../extensions/README.md) · [Contributions](../../CONTRIBUTIONS.md)

[Boros, Gurvich and Milanič (BGM), Figure 1 and §9](https://arxiv.org/pdf/1505.05683#page=24) record the historical questions. The numbers below are our reading order. Entry 1 is already settled by [Tao, Yang and Zang (TYZ)](https://arxiv.org/abs/2608.11289). We searched for the other 18, including equivalent formulations. We did not confirm an earlier explicit theorem giving any of those exact general classifications. That observation cannot establish priority.

## How to read the evidence

A match needs the same input and quantifiers and the same complexity conclusion, possibly via an established equivalence. We separately flag immediate deductions, restricted classes, close reductions and records without a retrievable theorem. “Both” requires the property of a graph and its complement. “Either” includes the possibility that both pass. All completeness statements in the draft use polynomial many-one reductions.

| Entry | Recognition test | Proposed class | Closest prior result or unresolved overlap |
|---|---|---|---|
| 1 | CIS | coNP-complete | **Prior theorem** [TYZ](https://arxiv.org/pdf/2608.11289#page=3). Excluded from the 18. |
| 2 | Quasi CIS | coNP-complete | **Immediate corollary** of TYZ by two copies. See below. |
| 3 | Triangle condition | coNP-complete | **Priority unresolved**. Conjecture 1 and the 2026 fixed-edge record below. |
| 4 | Triangle, both | coNP-complete | The two-sided test needs a failure on one side. The construction in III forces failure on both. Check any earlier separating reduction. |
| 5 | Triangle, either | coNP-complete | The same transfer forces failure on both sides, essential here. No explicit classification located. |
| 6 | Equistable | coNP-complete | Supplied costs and bounded integer weights are separate problems. See III for the existence certificate argument. |
| 7 | Equistable, both | coNP-complete | BGM's structural question about both sides supplies no recognition algorithm. III uses the same separation as 4. |
| 8 | Equistable, either | coNP-complete | Uses the two-sided failure in 5, plus a negative certificate per side. |
| 9 | Strongly equistable | coNP-complete | The weight may depend on a forbidden subset and target. Earlier separations do not classify recognition. |
| 10 | Strongly equistable, both | coNP-complete | Same hardness transfer as 4, with a different constancy test from 7. |
| 11 | Strongly equistable, either | coNP-complete | Same hardness transfer as 5. A fixed-edge result alone would not prove this. |
| 12 | General partition | Θ₂ᴾ-complete | Also Strong Clique Edge Cover and semi-weakly CIS. [HMR §7](https://arxiv.org/pdf/1808.08817#page=19) asks this question. Restricted algorithms and coNP-hardness alone do not give the exact bound. |
| 13 | General partition, both | Θ₂ᴾ-complete | BGM gives closure tools. II adds a five-copy reduction from 12. |
| 14 | General partition, either | Θ₂ᴾ-complete | Short consequence of 12 via the 3-sun and its complement, using BGM. |
| 15 | Weakly CIS | NP-complete | [Jackson, Theorem 5.1](https://arxiv.org/pdf/1512.03127#page=21) proves robust colouring hardness. IV translates it to cross-intersecting edge and nonedge covers. |
| 16 | Weakly triangle | NP-complete | Every nonedge needs a good stable set. A requirement on all maximal stable sets is different. IV uses the same product as 15. |
| 17 | Weakly triangle, both | NP-complete | BGM Proposition 4.9 supplies the positive implication from weakly CIS. IV uses 15–16 together. |
| 18 | Weakly triangle, either | NP-complete | Requires the additional union and join argument in IV. |
| 19 | Normal in Körner's sense | NP-complete | Normal cover size, sparse subclasses and the disproved forbidden-subgraph conjecture differ from recognition. IV uses a five-cycle reduction. |

## Why the distinctions matter

**Quasi CIS.** Given a nonempty graph, take its disjoint union with a second copy. A CIS graph stays CIS. A disjoint maximal clique and maximal stable set in the original give two bad pairs in the union. Use the union of the two copies of the stable set and either copy of the clique. A pair of distinct bad pairs certifies rejection. Thus TYZ already yields the general classification with a short argument, even if no paper spells it out. Almost CIS requires exactly one bad pair and is covered separately in [BGM §5](https://arxiv.org/pdf/1505.05683#page=7).

**Triangle condition.** [Kloks, Lee, Liu and Müller, §5](https://www.researchgate.net/publication/220752588_On_the_Recognition_of_General_Partition_Graphs) state the conjecture. [Dhivya R., Nandini A Ayyasamy and Shalu M A](https://doi.org/10.13140/RG.2.2.11310.75846) registered supplementary material on 26 November 2026 mentioning the fixed edge triangle condition, open packing and total domination. [DataCite](https://api.datacite.org/dois/10.13140/rg.2.2.11310.75846) and [OpenAlex](https://api.openalex.org/works/https://doi.org/10.13140/rg.2.2.11310.75846) supplied metadata. No usable theorem text was accessible. A graph can pass at a specified edge yet fail elsewhere. Before claiming priority check whether their positive instances satisfy the condition at **every** edge, whether they are CIS, and whether their graphs are weakly chordal. Those details determine possible overlap with III and its consequences. [Geometric triangle graphs](https://doi.org/10.1016/j.tcs.2012.02.042) use an unrelated definition. [1-triangle graphs](https://doi.org/10.17377/daio.2017.24.532) require uniqueness of the common neighbor.

**Weights and complementation.** [Milanič, Orlin and Rudolf](https://doi.org/10.1007/s10479-010-0720-3) verify a supplied cost structure. [Bounded-weight recognition](https://arxiv.org/abs/1503.01098) restricts the range. [Milanič and Trotignon](https://arxiv.org/abs/1407.1670) give structural counterexamples. [He, 10 December 2026, Theorems 1–3](https://doi.org/10.5281/zenodo.25067310) treats substitution and the weak CIS implication in BGM §9, second bullet. That last result answers a neighboring question. Our two-sided example in V concerns the third bullet. No implication of originality for the examples follows from this recognition search.

**Covers.** [BGM §4](https://arxiv.org/pdf/1505.05683#page=5) distinguishes all strong cliques covering edges, selected maximal cliques and stable sets covering edges and nonedges, and selected families covering vertices. In particular, [Gajser and Mohar](https://arxiv.org/abs/1601.01129) study cover sizes and [Disproving the normal graph conjecture](https://doi.org/10.1016/j.jctb.2020.04.001) concerns a structural sufficient condition. Neither gives the general recognition classification in IV. The NP reduction from [Jackson](https://arxiv.org/abs/1512.03127) requires edges in exactly one triangle. Its premise and the normality reduction are independent.

## Search record and limitations

The [machine-readable ledger](queries.tsv) contains 79 requests in three batches, including 70 responses with 1,450 rows before deduplication. This is a retrieval count. It includes duplicates, unrelated results and citation lists. Three zbMATH requests and six Zenodo list requests failed. Direct retrieval of He's Zenodo paper succeeded. OpenAlex returned 15 citing records for [BGM](https://openalex.org/W2119925787), 20 for [Kloks et al.](https://openalex.org/W1497440123) and six for [Detecting strong cliques](https://openalex.org/W2888394449). Citation indexes are incomplete. The ledger includes an incidental homonymous co-authorship network citation query.

We also used web and arXiv searches, a separate Crossref title lookup for the fixed-edge lead, and selected full texts. Terms included stable graphs, almost/quasi CIS, (2,2)-CIS, exact blockers, strong clique edge cover, general partitionability, weak CIS, independent neighborhood sets, triangle condition, 1-triangle, Russian triangular-graph terminology, normal covers, graph entropy and complement, intersection and union variants. Broad queries were capped. Screening used titles, abstracts and theorem text where available. We did not conduct an exhaustive subscription database or unpublished manuscript search. Failed queries and missing full texts provide no evidence of absence.

For corrections, identify the entry, graph class, decision predicate, theorem number and earliest verifiable version. The most useful outstanding evidence is the full fixed-edge theorem. No authors were contacted.
