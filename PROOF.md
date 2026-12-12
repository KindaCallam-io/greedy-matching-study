# Greedy perfect matchings in uniform partite hypergraphs

**Research draft · 12 December 2026 · Open for independent review**

## Abstract

Given an explicitly listed hypergraph, can any sequence of disjoint choices be extended to a perfect matching? We give a reduction proving coNP-completeness even for simple $r$-uniform, $r$-partite instances with a supplied perfect matching, where $r$ varies. Every individual edge can also be promised to belong to a perfect matching. We use the graph of Tao, Yang and Zang and represent its vertices by edges in a polynomial-size partite hypergraph. The same construction gives coNP-hardness of general partition graph recognition. A different reading of greedy matchability for mixed edge sizes leads to a DP-complete problem. An induced obstruction test explains why the corresponding hereditary question is easier.

## 1. Questions and conventions

A hypergraph consists of an explicit list of vertices (tokens) and a list of nonempty subsets (edges). Simple means no repeated edge. Vertices with identical incidence are allowed. A matching consists of pairwise disjoint edges. It is **maximal** if no edge can be added, **maximum** if it has largest cardinality, and **perfect** if it covers every vertex.

We distinguish three predicates.

* **P** asks whether every maximal matching is perfect. Equivalently, every matching extends to a perfect matching, since the host is finite.
* **Q** asks whether a perfect matching exists and every maximal matching has the same cardinality.
* **R** asks whether every vertex restriction has all maximal matchings of the same cardinality. Retain only edges wholly contained in the chosen vertex set. Do not truncate edges.

[Caro, Sebő and Tarsi (1996), §§2.2–2.3 and p. 155](https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/jalg96cst.pdf) ask about recognizing greedily matchable hypergraphs without a rank bound. Their definitions of greedy and matchable yield Q if read together literally. The perfect-coverage reasoning in §2.3 motivates P. [Beckenbach (2019), Chapter 4, p. 92 and §4.2.3](https://doi.org/10.17169/refubium-2157) uses the extension interpretation and records the unbounded case as open. We make no inference about author intent.

On a uniform host the two predicates P and Q coincide since each chosen edge contributes the same number of covered vertices. For mixed sizes, the edges $\{a\}$ and $\{a,b\}$ on two vertices satisfy Q and fail P. The vertex set matters, including isolated vertices. Complexity refers to deterministic polynomial-time many-one reductions.

## 2. Main theorem

**Theorem 1.** P is coNP-complete. Hardness holds on simple $r$-uniform, $r$-partite hypergraphs with $r$ part of the input. A partition and a perfect matching can be supplied. Furthermore every edge of the constructed instance extends individually to a perfect matching. On these uniform instances the conclusion also applies to Q.

**Membership.** A certificate against P lists a disjoint family, leaves a vertex uncovered, and meets every input edge. All three tests take polynomial time. If a partition and perfect matching are supplied as required fields, their validity can also be checked in polynomial time.

**Source.** Use unsatisfiability of a CNF formula with exactly three distinct variables per clause. Even a [restricted satisfiability variant is NP-complete](https://arxiv.org/abs/1912.08032). We require $m\ge1$ clauses and $n\ge4$ variables. We may append two clauses on disjoint triples of fresh variables since their truth can be arranged independently. This gives two clauses with disjoint variable sets and ensures each variable is absent from some clause. Relabel variables consecutively. Repeated clauses cause no issue. Write

$$b=n-2,\qquad N=n+b=2n-2,\qquad r=(m+n)b.$$

### 2.1. The conflict graph comes from earlier work

Use the graph construction of [Tao, Yang and Zang, *How Difficult Is It to Recognize CIS Graphs?*, steps (5)–(8) and assertions (10)–(12)](https://arxiv.org/pdf/2608.11289#page=3). We give the short argument needed here. The sign $s$ is positive or negative. A literal label $L(i,s)$ represents choosing the corresponding literal as true.

* Each variable has two adjacent literal labels. Labels of different variables are nonadjacent.
* A clause row $j$ has $b$ slots. Slot 0 contains one marker $M_j$. For each absent variable $i$, another slot contains the adjacent pair $F(j,i,+),F(j,i,-)$. Choose their slot order by increasing variable index. Distinct slots in the same row are anticomplete. Labels in different rows are all adjacent.
* If the literal $(i,s)$ occurs in clause $j$, its label is adjacent to the entire row. If the opposite literal occurs, it is adjacent to none of the row. For an absent variable, the only neighbor in that row is $F(j,i,s)$.

Hereafter graph vertices are **labels**. Each label becomes one hyperedge. Graph adjacency will mean those two hyperedges intersect.

**Lemma 1.** Every maximal independent set contains exactly one literal per variable and falls into one of two classes.

1. A satisfying assignment by itself, of size $n$.
2. An assignment and a choice of one clause $j$ it falsifies, of size $N$. Add the marker and the filler of opposite sign to the chosen literal in each absent-variable slot of row $j$.

**Proof.** With no row label, each variable must contribute a literal by maximality. The marker for any false clause could then be added, so the assignment satisfies the formula. Conversely, true literals of a satisfying assignment exclude every row and all unchosen literals.

With a row label, only one row $j$ is possible. For a variable present in that clause, its satisfying literal is forbidden and its opposite must be chosen. For an absent variable at most one of its two fillers is chosen. If neither literal were chosen, at least one could be added, as only the corresponding filler can obstruct it. Thus one literal is present and its opposite filler is forced. The marker is also forced. These sets are independent and maximal, proving both directions. $\square$

In particular, writing $S$ for the number of satisfying assignments, the respective counts are $S$ and $m2^{n-3}$. Distinguishing the false row counts each large set once.

### 2.2. A polynomial uniform partite realization

A **part** consists of $N$ distinct tokens. Each token is specified by the block of labels incident with it. Within one part the blocks partition the labels. The support of each label therefore has exactly one token in every part. Tokens with the same block in different parts remain distinct.

**Clause parts.** For every row $h$ and shift $d\in\{0,\ldots,b-1\}$ create a part. Its first $n$ blocks are the variable pairs. Its other $b$ blocks are columns. Send slot $a$ of row $h$ to column $(a+d)\bmod b$ and every other row's slot $a$ to column $a$. Send the whole slot together. Varying the shift aligns any prescribed pair of slots from different rows.

**Variable parts.** For every variable $i$ and index $t\in\{0,\ldots,b-1\}$ create another part. Keep the $n-1$ other variable pairs. Start two special blocks with $L(i,+)$ and $L(i,-)$ respectively.

* Where $i$ occurs, give the whole slot $t$ to the block with its occurring sign.
* Where $i$ is absent, give its positive filler to the positive block and its negative filler to the negative block.

This removes one slot per row. Line up the remaining $b-1$ slots of each row in order, forming $b-1$ more whole-slot columns. The part has $(n-1)+2+(b-1)=N$ tokens.

**Lemma 2.** The resulting hypergraph is simple, $r$-uniform and $r$-partite with precisely the conflict graph in §2.1.

**Proof.** The $mb+nb$ parts are partitions by construction. Every block is a clique. In particular, a special block contains a single literal and only row labels adjacent to it, with at most one slot from each row. Thus there are no extra conflicts. The variable pairs meet in every clause part. Each unsplit filler pair meets there too. Different rows meet by shift alignment. The variable parts realize all required literal-to-row adjacencies as $t$ varies.

Distinct literals either belong to different variable pairs or separate in their own variable part. Clause parts separate literals from all row labels. Two labels in different rows separate under some shift since $b\ge2$. Within a row, different slots are separate in every clause part and two fillers of one slot separate in their own variable part. All supports are therefore distinct. $\square$

There are $rN$ vertices, $2n+m(2n-5)$ edges and exactly $r[2n+m(2n-5)]$ incidences. Producing the lists is polynomial in the formula length. We never enumerate the maximal cliques of the source graph.

### 2.3. Correctness

By Lemma 2, maximal matchings correspond exactly to the sets of Lemma 1. A matching of $N$ edges occupies all $N$ tokens of each part. A matching of $n$ edges leaves $b$ tokens of each part uncovered. Thus P holds exactly for unsatisfiable formulas. For a supplied perfect matching, falsify the first clause and use its row. This requires no satisfiability oracle.

Every marker is in such a matching using its own row. Every filler can also be included by choosing the appropriate sign of a variable absent from that row. Each literal can be included by choosing a clause missing its variable and falsifying that clause. The two new disjoint clauses guarantee this last condition. This proves Theorem 1. $\square$

**Gap consequence.** For every fixed $0<\epsilon<1$, approximating the minimum cardinality of a maximal matching to factor $2-\epsilon$ on this class is NP-hard. In a yes instance of SAT the minimum is $n$, while in a no instance it is $2n-2$. Pad with independent fresh clauses so $n>2/\epsilon$. A feasible solution with the claimed guarantee has size strictly below $2n-2$ in the first case only. This claim allows the rank to grow. It makes no claim of a best possible approximation threshold.

## 3. General partition graphs

A clique is strong if it meets every maximal independent set. [Hujdurović, Milanič and Ries (2019), *Detecting strong cliques*, Table 1 and concluding discussion](https://arxiv.org/pdf/1808.08817#page=19) record the complexity of Strong Clique Edge Cover, also called general partitionability, as open. The question asks whether every edge lies in a strong clique. It differs from testing all maximal cliques, and from verifying a supplied vertex partition.

**Theorem 2.** Recognition of general partition graphs is coNP-hard.

**Proof.** Take the same conflict graph with two disjoint clauses $j,k$. For an unsatisfiable formula, every maximal independent set corresponds to a perfect matching. Hence the labels at every token form a strong clique. Every graph edge lies in at least one such block.

For a satisfying assignment, its literal labels form a maximal independent set. The two markers $M_j,M_k$ are adjacent. No literal is adjacent to both, so every clique through this graph edge misses the assignment. No such clique is strong. $\square$

This is a short consequence of the earlier graph construction. In fact the positive direction also follows directly from assertion (12) in Tao, Yang and Zang. The argument proves hardness only. It gives neither a matching upper complexity bound nor a result for weakly chordal graphs.

## 4. Mixed edge sizes

**Theorem 3.** For simple hypergraphs of unrestricted rank, Q is DP-complete. Here DP consists of intersections of an NP language with a coNP language.

**Proof.** Existence of a perfect matching is in NP. Unequal maximal cardinalities can be certified by two maximal matchings, so equality belongs to coNP.

Use [Exact Cover by 3-Sets (X3C)](https://courses.cs.vt.edu/cs5114/spring2010/npcomplete.pdf) paired with 3-UNSAT. This product is DP-complete by the [standard product construction](https://link.springer.com/article/10.1007/s41965-022-00095-5). For completeness, given any intersection of an NP and a coNP language, reduce the same input to X3C for the first membership and to 3-UNSAT for the second.

For the X3C instance retain all ground elements. For each triple $T_i$ add a private vertex $p_i$ and the two edges $\{p_i\}$ and $\{p_i\}\cup T_i$. Every maximal matching contains exactly one edge per private vertex since an unused private vertex always permits its singleton. Thus all maximal sizes agree. Perfect coverage is equivalent to an exact cover by the selected triples.

Take the disjoint union with the uniform construction for the second instance. On disjoint unions, maximal matchings are precisely unions of maximal matchings of the components, and perfect coverage holds componentwise. The uniform component always has a perfect matching. The private-vertex component always has equal maximal sizes. Thus Q is true exactly when both source answers are yes. $\square$

Theorem 3 concerns the literal conjunction Q. Any fixed-rank algorithm for the perfection-of-every-maximal-matching interpretation must be applied with care to Q. Even rank four already allows the X3C construction.

## 5. Where the local algorithm applies

Write $k$ for the largest edge size. The induced test R has a polynomial algorithm on explicit supports. For each edge $E$ and pair of disjoint edges $A,B$, check whether some edge is contained in $(A\cup B)\setminus E$. Failure gives a maximal singleton versus a disjoint pair on $E\cup A\cup B$. The blocker meets each of the other edges, so the union has at most $3k-2$ vertices.

For the converse, choose a smallest failing restriction. Deleting all vertices of any edge leaves equal maximal sizes. By [Caro, Sebő and Tarsi, Theorem 2.8](https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/jalg96cst.pdf#page=10), there are nonempty edge families with matching numbers $s<t$ in a partition where edges from different families always meet. Take $E$ from the smaller family and $A,B$ from a size-$t$ matching in the larger. Any surviving $D$ in the indicated difference would lie in the family of $E$, hence $s\ge2$. Then $t\ge3$ and a third edge of the larger matching would avoid $D$, a contradiction. This gives the local algorithm as a corollary of the earlier structure theorem.

**Every instance of this reduction fails R.** Take the first marker as $E$ and the first two occurring literal labels of its clause as $A,B$. Each shares exactly one token with the marker, in its own variable part at index zero. The literal edges are disjoint. In a clause part, $A\cup B$ uses only two variable-pair tokens, so a surviving label could only be one of these variables' literals. Their opposite signs separate from both chosen labels in the corresponding variable part. Neither chosen label survives deletion of $E$. The witness has exactly $3r-2$ vertices. This does not assert minimality for these particular instances.

The local test therefore rejects both satisfiable and unsatisfiable examples. It does not decide P on a fixed host. The complexity reduction uses a separate global argument. All hardness statements concern explicitly listed support systems. No restriction to supports generated by one particular Wolfram rule is asserted.

## 6. Audit boundary

The Lean sources prove the logical equivalences for the abstract token layout. The counting, polynomial construction of a layout, complexity reductions, approximation consequence and induced test are mathematical arguments in this document. See [verification notes](verification/README.md) for the exact scope. The literature search and checks do not establish priority or peer review.
