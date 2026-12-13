# The six strong clique problems

**Callam Ingram · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Research draft v0.3.0-draft.1 · [AI contributions](../CONTRIBUTIONS.md) · No external peer review · Priority unverified**

We use the six decision problems of [Hujdurović, Milanič and Ries (HMR), §1.1](https://arxiv.org/pdf/1808.08817#page=2). A clique is strong if it meets every maximal independent set. In a cover, different cliques can overlap. In a partition they are pairwise disjoint and cover the vertices. The two verification questions take an extra input. The other four take just the graph.

## Proposed classification

All graphs are finite, nonempty, simple and explicitly given. Each entry other than P means **complete** under polynomial many-one reductions. In the perfect or weakly chordal column the statement holds separately on each of the two graph classes. The last column is for any fixed integer $k\ge 3$.

| Question | General | Perfect or weakly chordal | $\alpha\le 2$ | $\alpha=k$ |
| --- | --- | --- | --- | --- |
| Is the supplied clique strong? | coNP | coNP | P | P |
| Does any strong clique exist? | $\Theta_2^P$ | coNP | P | NP |
| Does every vertex lie in a strong clique? | $\Theta_2^P$ | coNP | P | NP |
| Does every edge lie in a strong clique? | $\Theta_2^P$ | coNP | P | NP |
| Is every block of a supplied clique partition strong? | coNP | coNP | P | P |
| Does a partition into strong cliques exist? | DP | coNP | P | NP |

This is a synthesis. Several entries were already known. In particular see [HMR, Table 1 and §3](https://arxiv.org/pdf/1808.08817#page=4) for the two verification questions and [HMR, Theorems 5.9–5.10](https://arxiv.org/pdf/1808.08817#page=13) for restricted partition existence. Their [conclusion](https://arxiv.org/pdf/1808.08817#page=19) explicitly asks about edge coverage in general and on weakly chordal graphs, and suggests studying bounded independence number. No priority claim is made for any table entry.

## 1. General graphs and localizability

[RESULTS, §§4 and 7](RESULTS.md#4-the-unrestricted-problem) give the rank upper bound and matching lower bound for existence. [GATE, §§1–8](GATE.md) gives the proposed lower bounds for both covers, including the promise of at most one failure, and the vertex upper bound. The two verification questions belong to coNP because a maximal independent set missing the specified clique or some block witnesses failure. For their hardness see §2 below.

**Proposition.** Partition existence, also called localizability, is DP-complete.

For membership use the characterization of [Hujdurović, Milanič and Ries, Proposition 2.1](https://arxiv.org/pdf/1609.06961#page=5). Here is the argument in certificate form. Intersect the following conditions.

* **NP.** There is a partition into $t$ cliques and an independent set of size $t$, for some $t$.
* **coNP.** All maximal independent sets have the same size. A violation has two explicit witnesses.

The partition bounds the largest independent set by $t$, so if both conditions hold, every maximal independent set meets each block exactly once. Conversely a strong partition forces precisely these sizes, since every maximal independent set hits each block exactly once.

For hardness, partition existence is conjunctive on disjoint union. Each clique lies in one component and the maximal independent sets are the unions of componentwise maximal independent sets. For an arbitrary intersection of an NP and a coNP language reduce the same input to the ordinary colouring construction of §3 and to the UNSAT conflict graph of [RESULTS, §1](RESULTS.md#1-a-weakly-chordal-reduction), respectively. The first component is localizable exactly for positive NP instances. On UNSAT any one token part in the second gives a partition into strong cliques. On SAT there are maximal independent sets of sizes $n$ and $2n-2$, so a strong partition is impossible. Taking their disjoint union gives the reduction. Equivalently, one can combine the previously known restricted hardness results.

**A bibliographic caution.** Both [HMR's preprint table](https://arxiv.org/pdf/1808.08817#page=4) and [journal table](https://sonar.ch/documents/307860/files/strongcliquesrero.pdf?download=#page=3) list coNP-completeness for partition existence in the all-graphs column, citing [24]. The cited [Theorem 1.1](https://arxiv.org/pdf/1609.06961#page=2) gives coNP-completeness for weakly chordal and perfect graphs, and NP-completeness for other restrictions. HMR's [discussion after Theorem 3.4](https://arxiv.org/pdf/1808.08817#page=9) explicitly leaves general membership in NP or coNP unclear. We could not substantiate the unrestricted entry from that citation. Unrestricted coNP membership would imply NP = coNP by the restricted NP-hardness alone. The argument here proves no separation of complexity classes.

## 2. Perfect graphs and weakly chordal graphs

For existence use the [perfect graph linear system](RESULTS.md#2-a-small-negative-certificate-on-perfect-graphs) omitting the two endpoint equations. For vertex coverage the negative certificate names one vertex and adds its coordinate equation $x_v=1$. For edge coverage use both equations as written. For extension of a specified clique impose one such equation per required vertex. On perfect graphs the convex decomposition proves each equivalence. An infeasible sublist of at most $n+1$ maximal independent set equations suffices, so all four tests belong to coNP. Edge coverage hardness is proved in [RESULTS, §1](RESULTS.md#1-a-weakly-chordal-reduction). Localizability on perfect graphs coincides with equal maximal independent set sizes, by perfection of the complement and §1. The same padded conflict graph proves coNP-hardness. A supplied partition can be taken from any one token part in that reduction.

**Other lower bounds.** We use the UNSAT-to-yes direction of [HMR, Theorems 3.3–3.4, proof pp. 7–9](https://arxiv.org/pdf/1808.08817#page=7). The heading for existence and vertex coverage says NP-hard. For the reductions here it matters that the constructed instance is positive exactly on unsatisfiable formulas. We spell out the details to avoid a padding pitfall.

Start with a nonempty formula with exactly three distinct variables per clause and remove unused variable IDs. For each original variable $x_i$ introduce two private variables $p_i,q_i$ and append the two clauses

$$(x_i\lor p_i\lor q_i),\qquad (\neg x_i\lor\neg p_i\lor\neg q_i).$$

Setting $p_i$ true and $q_i$ false works for either value of $x_i$. Now each signed literal occurs, no clause has opposite signs, and each variable is absent from some clause. The two fresh positive clauses of the matching proof alone do not guarantee both signs.

Make the clauses a clique $C$, put an edge between each pair of opposite literals, and connect each clause to its three literal vertices. This graph is weakly chordal. A long induced cycle has at most two clause vertices, consecutive if two, and the remaining path cannot lie in a matching. In the complement at most three literals fit on a long induced cycle, since four induce minimum degree at least two and an all-literal long cycle has chords. The clauses are independent, five-cycles are self-complementary, and length six would require three alternating independent literals, impossible.

The clique $C$ is strong precisely on UNSAT, since a stable set outside $C$ dominating it supplies a consistent choice of literals satisfying all clauses. Such a set exists precisely when a maximal independent set misses $C$. Each opposite pair is strong, because one clause vertex cannot dominate both ends and distinct clauses are adjacent. A mixed maximal clique contains a literal and all clauses containing it. Its opposite and a clause missing its variable form an independent dominating set outside that clique. Thus the only possible strong clique through a clause is $C$. This proves the verification and vertex coverage lower bounds.

For existence use the following version of HMR's Figure 1. For each opposite pair $x,y$ add four vertices $a,b,c,d$. Add triangles $xab$ and $ycd$, and the three edges $ac,ad,bc$. There are no other new edges. The clause-clique and mixed-clique arguments still apply. The other maximal cliques for this pair and independent sets outside dominating them are given below. The symbols $C_x,C_y$ denote clauses containing the indicated sign.

| Clique | Independent set |
| --- | --- |
| $xy$ | $b,d$ |
| $xab$ | $C_x,c$ |
| $ycd$ | $C_y,a$ |
| $abc$ | $x,d$ |
| $acd$ | $y,b$ |

The six-vertex graph on $x,y,a,b,c,d$ is weakly chordal. Its complement is the path $a,y,b,d,x,c$ with consecutive edges only. A path has neither long holes nor long antiholes. Gluing along the clique $xy$ preserves weak chordality. Indeed a hole meeting both exclusive sides would have to cross the separator twice with nonconsecutive separator vertices, giving a chord. In an antihole of length at least six meeting both exclusive sides, each vertex on either exclusive side has at most two nonneighbors, so each side has at most two vertices. Since the separator has size two, only a six-antihole with two on each side remains. The cross nonedges would form a four-cycle in the complementary induced six-cycle, impossible. Length five was handled as a hole. This proves the claimed lower bound for existence. It also proves hardness for extension through a specified edge by adding two universal vertices as in [RESULTS, §7](RESULTS.md#7-an-exact-classification-for-two-related-problems). Universal vertices cannot enter a long hole or antihole.

## 3. Independence number

Fix $k\ge3$. There are at most $\sum_{i=1}^k\binom ni$ candidate nonempty stable sets on inputs with $\alpha\le k$. Enumerating and checking maximality puts both verification problems in P and the four existence or coverage problems in NP. For coverage one guesses a clique separately for each vertex or edge. The class and any requirement that all maximal stable sets have size exactly $k$ are also polynomial to check.

**Ordinary colouring.** Start from ordinary three-colourability. Replace any input containing $K_4$ by $K_1$ joined to $C_5$. Delete isolates, replace the empty result by $K_3$, and add a fresh tip adjacent just to the ends of each edge outside all triangles. These steps preserve the answer. Every maximal clique of the resulting $H$ has size three. Put $J=H\vee K_{k-3}$, where $\vee$ is complete join and $k=3$ leaves $H$ unchanged. The maximal cliques of $J$ have size $k$, and it is $k$-colourable exactly when $H$ is three-colourable.

Output $G=\overline{J\square K_k}$ using the Cartesian product. As in [RESULTS, §3](RESULTS.md#3-a-different-obstruction-at-independence-number-three), the maximal cliques of the product are the fibres and the copies of maximal cliques within a colour layer. All have size $k$. Strong cliques in $G$ correspond exactly to proper $k$-colourings of $J$. The fibres force one colour per vertex and the other equations require all colours on each $k$-clique.

One colouring and its cyclic shifts by $1,\ldots,k-1$ partition the choices into strong cliques. Thus the same reduction works for existence, vertex coverage and partition existence. Also mark any edge of $J$ with distinct prescribed colours at its two ends. The corresponding choices are adjacent in $G$. A palette permutation meets that prescription whenever a colouring exists, proving NP-hardness for extension even through one specified edge. These equivalences use the constructed family only.

**Robust colouring for edge coverage.** Start from [Jackson's robust three-colouring problem](https://arxiv.org/pdf/1512.03127#page=21) on graphs with each edge in exactly one triangle. Delete isolates as before. They impose no constraints in any proper prescription. Use $K_3$ for an empty remainder. No triangle tips are needed. Form $J,G$ as above. Robustness means every proper prescription on at most two vertices extends.

For the forward direction assign distinct colours to the auxiliary clique respecting any prescribed colours there, avoiding all colours prescribed on $H$. This is possible because those colours are disjoint from the prescribed auxiliary colours and there are at most two prescribed on $H$. Exactly three colours remain for $H$, including every prescribed one. Robustness completes the colouring. Conversely prescribe up to two vertices of $H$ using colours from a fixed triple. A proper pair corresponds to an edge of $G$, and smaller prescriptions can first be augmented to such a pair. From a resulting colouring of $J$, biject the three colours remaining on $H$ to the fixed triple while fixing the prescribed colours. This establishes robustness of $H$. Hence edge coverage is NP-complete for every fixed $k\ge3$, even with all maximal independent sets of size $k$.

**At most two.** The singleton and pair equations of [RESULTS, §3](RESULTS.md#3-a-different-obstruction-at-independence-number-three) handle existence, extension and both cover problems by fixing the required coordinates as appropriate. For partition existence a complete graph works. Otherwise all maximal stable sets must be pairs. Then a partition into two cliques exists precisely if the complement is bipartite, and both blocks are automatically strong. This completes the table.
