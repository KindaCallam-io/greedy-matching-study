# Sources and questions for reviewers

Literature check on 12 December 2026. No equivalent uniform partite hardness statement or earlier general partition recognition hardness proof was identified in the material checked. Discovery of a directly relevant earlier result would change the attribution. The evidence does not establish first publication.

## The closest results

* Y. Caro, A. Sebő and M. Tarsi, [Recognizing Greedy Structures](https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/jalg96cst.pdf), Journal of Algorithms 20 (1996), 137–156. Theorem 2.2 already establishes hardness for equality of maximal matching sizes on general 3-uniform hypergraphs. It does not supply the perfect matching promise required here. The distinction between their definitions on p. 142 and the argument for Theorem 2.3 on p. 143 motivates our separation of P and Q. Theorem 2.4 on p. 144 gives coNP-completeness of greedy clique factorization and decomposition for input clique size. The authors explain why the succinct encoding by a graph leaves explicit hyperedge lists unresolved. Theorem 2.8 gives the critical structure used in the induced algorithm. Page 155 explicitly asks the unbounded question.
* K. McAvaney, J. Robertson and D. DeTemple, [A characterization and hereditary properties for partition graphs](https://doi.org/10.1016/0012-365X%2893%2990512-R), Discrete Mathematics 113 (1993), 131–142. See also [Boros, Gurvich and Milanič, p. 3 and Proposition 4.2](https://arxiv.org/pdf/1505.05683#page=3). Theorem 1 verifies a given general partition representation on a specified ground set. Theorem 2 concerns existence from the graph alone. Search terms also include *semi-weakly CIS*.
* I. L. Beckenbach, [Matchings and Flows in Hypergraphs](https://doi.org/10.17169/refubium-2157), Freie Universität Berlin (2019), [Chapter 4, p. 92](https://refubium.fu-berlin.de/bitstream/handle/fub188/24385/dissertation_beckenbach.pdf?isAllowed=y&sequence=3#page=108) and §4.2.3. The extension question is recorded as open for variable rank. The degree-bounded and fixed-rank cases are addressed separately. Relevant indexed pages were available for the search. The repository did not provide a complete local copy during this check.
* R. Tao, M. Yang and W. Zang, [How Difficult Is It to Recognize CIS Graphs?](https://arxiv.org/abs/2608.11289), arXiv v1 (11 August 2026), [journal DOI](https://doi.org/10.1016/j.dam.2026.12.011). This is the source of the graph used here. The two types of maximal independent sets come from their construction. Their CIS recognition theorem itself is already established in that work. Our proof uses the posted version, specifically steps (5)–(8) and assertions (10)–(12). Crossref lists the journal issue as March 2027. We cite the 2026 preprint. The final journal text was unavailable for comparison.
* A. Hujdurović, M. Milanič and B. Ries, [Detecting strong cliques](https://arxiv.org/pdf/1808.08817#page=19), Discrete Mathematics 342 (2019), 2738–2750, [DOI](https://doi.org/10.1016/j.disc.2019.06.010). The paper distinguishes six questions. The result here concerns Strong Clique Edge Cover. Strong Clique Partition, where a partition is supplied for verification, already has a coNP-completeness result there.
* A. Hujdurović, M. Milanič and B. Ries, [Graphs vertex-partitionable into strong cliques](https://arxiv.org/abs/1609.06961), Discrete Mathematics 341 (2018), 1392–1405. Existence of a partition into strong cliques is a separate problem.

## Recognition audit

The [entry-by-entry audit](papers/audit/README.md) updates the earlier searches and records unresolved overlap, known results and restrictions. The earlier search logs below and in the verification directory describe individual passes only.

## Sources for the graph applications

* [Boros, Gurvich and Milanič, §§2–4, Figure 1 and §9](https://arxiv.org/pdf/1505.05683) give the terminology, recognition list and both-sides question. Section 7.12 separately discusses whether the inclusion in both-sides equistability is strict and whether at least one side has to be general partition.
* [Milanič and Trotignon, §4](https://arxiv.org/pdf/1407.1670#page=9) refuted the unrestricted conjectures. The second example uses their Figure 2 seed. The question in this appendix imposes an extra condition on the complement.
* [Jackson, Theorem 5.1](https://arxiv.org/pdf/1512.03127#page=21) gives robust three-colourability hardness with every edge in exactly one triangle.
* [Minimal normal graph covers](https://arxiv.org/abs/1601.01129) concerns normality in the sense of Körner. We invite references to earlier recognition results under this definition.

## What remains worth checking

1. Has a journal revision, thesis, technical report or post-August 2026 preprint already made either deduction from the CIS construction?
2. Is there a different prior reduction for perfect coverage under the terms random matchability, matching extendability, greedy exact cover or line graphs of hypergraphs? The draft does not assume the graph's entire set of maximal cliques can be enumerated efficiently.
3. Does the [proposed upper bound](followup/RESULTS.md#4-the-unrestricted-problem) match every step of the [new lower bound](followup/GATE.md)? Given a graph edge, verifying that a particular clique is strong already has a universal quantifier. We do not infer coNP membership just from the reduction.
4. Can the construction be restricted further without contradicting known tractability results? The rank grows in our instances. The [structural lemma](followup/RESULTS.md#1-a-weakly-chordal-reduction) now addresses weak chordality.

## Search coverage

Follow-up searches for verification of a “general partition representation” and its maximal stable set condition identified no earlier equivalent classification. These follow-up queries are separate from the original log. The [search log](verification/search.json) contains 70 web and six arXiv literature queries, including repeated formulations and no-hit queries. These included variants of the original questions, exact problem names, minimum maximal matching, and the authors and title of the CIS paper. OpenAlex returned citation lists for the main papers before its unauthenticated daily quota was exhausted. Supplemental searches used zbMATH Open and Semantic Scholar. Some DOIs were missing from Semantic Scholar, which did return two citing records for the CIS arXiv identifier. Search results, citation indexes and abstracts are incomplete. Only selected full texts or sections were read. Bibliographic lookup failures are retained in [the index log](verification/indexes.json).
