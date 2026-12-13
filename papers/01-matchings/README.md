# Greedy perfect matchings in uniform partite hypergraphs

**Callam Ingram** · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Paper 01 · Research draft v0.3.0-draft.1 · December 2026

[PDF](paper.pdf) · [Series](../../README.md) · [Literature audit](../audit/README.md) · [AI contributions](../../CONTRIBUTIONS.md)

## Abstract

Given an explicitly listed hypergraph, can any sequence of disjoint choices be extended to a perfect matching? We give a reduction proving coNP-completeness even for simple $r$-uniform, $r$-partite instances with a supplied perfect matching, where $r$ varies. Every individual edge can also be promised to belong to a perfect matching. We use the graph of Tao, Yang and Zang and represent its vertices by edges in a polynomial-size partite hypergraph. The same construction gives coNP-hardness of general partition graph recognition. A different reading of greedy matchability for mixed edge sizes leads to a DP-complete problem. An induced obstruction test explains why the corresponding hereditary question is easier.

## 1. Questions and conventions

A hypergraph consists of an explicit list of vertices (tokens) and a list of nonempty subsets (edges). Here *simple* means no repeated edge. Containment between different edges is permitted, so we make no Sperner assumption in Theorem 3. Vertices with identical incidence are allowed. A matching consists of pairwise disjoint edges. It is **maximal** if no edge can be added, **maximum** if it has largest cardinality, and **perfect** if it covers every vertex.

We distinguish three predicates.

* **P** asks whether every maximal matching is perfect. Equivalently, every matching extends to a perfect matching, since the host is finite.
* **Q** asks whether a perfect matching exists and every maximal matching has the same cardinality.
* **R** asks whether every vertex restriction has all maximal matchings of the same cardinality. Retain only edges wholly contained in the chosen vertex set. Do not truncate edges.

[Caro, Sebő and Tarsi (1996), §§2.2–2.3 and p. 155](https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/jalg96cst.pdf) ask about recognizing greedily matchable hypergraphs without a rank bound. Their definitions of greedy and matchable yield Q if read together literally. The perfect-coverage reasoning in §2.3 motivates P. [Beckenbach (2019), Chapter 4, p. 92 and §4.2.3](https://doi.org/10.17169/refubium-2157) uses the extension interpretation and records the unbounded case as open. We make no inference about author intent.

[Their Theorem 2.4, p. 144](https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/jalg96cst.pdf#page=8) already gives coNP-completeness for greedy clique factorization when the clique size is input. As they point out, listing all such cliques of a graph may take exponential space. Our reduction outputs the hyperedges explicitly in polynomial time.

On a uniform host the two predicates P and Q coincide. A perfect matching is maximal, and the number of vertices covered equals the common edge size times the matching size. With no edges the only maximal matching is empty, so both predicates hold exactly when there are no vertices. For mixed sizes, the edges $\{a\}$ and $\{a,b\}$ on two vertices satisfy Q and fail P. Conversely, $\{a\},\{b\},\{a,b\}$ on the same vertices satisfy P and fail Q. The vertex set matters, including isolated vertices. Complexity refers to deterministic polynomial-time many-one reductions.

## 2. Main theorem

**Theorem 1.** P is coNP-complete. Hardness holds on simple $r$-uniform, $r$-partite hypergraphs with $r$ part of the input. A partition and a perfect matching can be supplied. Furthermore every edge of the constructed instance extends individually to a perfect matching. On these uniform instances the conclusion also applies to Q.

**Membership.** A certificate against P lists a disjoint family, leaves a vertex uncovered, and meets every input edge. All three tests take polynomial time. If a partition and perfect matching are supplied as required fields, their validity can also be checked in polynomial time. Malformed encodings may be rejected. The statement about extendibility of each individual edge restricts both yes and no outputs of the reduction. It requires no separate recognition procedure for that promise. In fact, on a P instance every singleton matching extends automatically.

**Source.** Use unsatisfiability of a CNF formula with exactly three distinct variables per clause. Even a [restricted satisfiability variant is NP-complete](https://arxiv.org/abs/1912.08032). Discard unused variable names and relabel occurring variables consecutively. **Always append** two positive clauses on disjoint triples of fresh variables in the hardness map. Each can be satisfied independently, so this preserves satisfiability and unsatisfiability. It ensures that every variable is absent from some clause and that there are two clauses with disjoint variable sets. Write $m,n$ for the counts *after* padding. Then $6\le n\le 3m$. The bound counts occurring variables even when their original IDs were large binary integers. Repeated clauses are distinct rows.

The layout and matching classification below also work without padding when $n\ge4$ and $m\ge1$. The demonstration uses this smaller domain. The function `reduce_formula` in [reduction.py](../../reduction.py) performs the complete hardness map. The lower-level `construct` alone need not deliver the individual-edge promise.

Set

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

A **part** consists of $N$ distinct tokens. Each token is specified by the block of labels incident with it. Within one part the blocks partition the labels. The support of each label therefore has exactly one token in every part. Tokens with the same block in different parts remain distinct. For example all zero-shift clause parts have identical block patterns. We impose no restriction on incidence twins.

**Clause parts.** For every row $h$ and shift $d\in\{0,\ldots,b-1\}$ create a part. Its first $n$ blocks are the variable pairs. Its other $b$ blocks are columns. Send slot $a$ of row $h$ to column $(a+d)\bmod b$ and every other row's slot $a$ to column $a$. Send the whole slot together. Varying the shift aligns any prescribed pair of slots from different rows.

**Variable parts.** For every variable $i$ and index $t\in\{0,\ldots,b-1\}$ create another part. Keep the $n-1$ other variable pairs. Start two special blocks with $L(i,+)$ and $L(i,-)$ respectively.

* Where $i$ occurs, give the whole slot $t$ to the block with its occurring sign.
* Where $i$ is absent, give its positive filler to the positive block and its negative filler to the negative block.

This removes one slot per row. Line up the remaining $b-1$ slots of each row in order, forming $b-1$ more whole-slot columns. The part has $(n-1)+2+(b-1)=N$ tokens.

**Lemma 2.** The resulting hypergraph is simple, $r$-uniform and $r$-partite with precisely the conflict graph in §2.1.

**Proof.** The $mb+nb$ parts are partitions by construction. Every block is a clique. In particular, a special block contains a single literal and only row labels adjacent to it, with at most one slot from each row. Thus there are no extra conflicts. The variable pairs meet in every clause part. Each unsplit filler pair meets there too. Different rows meet by shift alignment. The variable parts realize all required literal-to-row adjacencies as $t$ varies. In particular, a literal occurring in a row meets every slot once in its own variable parts. Each literal of a variable absent from that row meets exactly its same-sign filler there.

Distinct literals either belong to different variable pairs or separate in their own variable part. Clause parts separate literals from all row labels. Two labels in different rows separate under some shift since $b\ge2$. Within a row, different slots are separate in every clause part and two fillers of one slot separate in their own variable part. All supports are therefore distinct. $\square$

There are $rN$ vertices, $2n+m(2n-5)$ edges and exactly $r[2n+m(2n-5)]$ incidences. The incidence count is $O((n+m)^4)$ with $O(\log(n+m))$ bits per output index. The slot scans, construction of the blocks and listing of incidences all take polynomial time. We never enumerate the maximal cliques of the source graph.

**Formal correspondence.** Name slot zero by `none` and every other slot by the absent variable whose fillers it contains. Write $z_t(j)$ for the name of the original slot at index $t$ in row $j$, before removing any slot. In the variable part $(i,t)$ use this same function $z_t$ to name **both** special blocks, including on rows where $i$ is absent. The incidence relation ignores that coordinate on an absent row, but the formal assumption `Layout.choose` still quantifies over it. As $t$ varies, each compatible slot is attained. The shifted columns realize the two-row alignment property. Remaining columns are valid selections of one original slot per row. [Shift.lean](../../verification/Shift.lean) proves the resulting layout conditions and shows why a fixed marker convention would fail. Repeated occurrences count separately in the part sizes even when they have identical incidence.

### 2.3. Correctness

By Lemma 2, maximal matchings correspond exactly to the sets of Lemma 1. A matching of $N$ edges occupies all $N$ tokens of each part. A matching of $n$ edges leaves $b$ tokens of each part uncovered. Thus P holds exactly for unsatisfiable formulas. For a supplied perfect matching, falsify the first clause and use its row. This requires no satisfiability oracle.

Every marker is in such a matching using its own row. Every filler can also be included by choosing the appropriate sign of a variable absent from that row. Each literal can be included by choosing a clause missing its variable and falsifying that clause. The two new disjoint clauses guarantee this last condition. For comparison, without padding, on four variables and the sole clause $(1,2,3)$ all perfect matchings falsify that clause. No positive literal of the first three variables lies in a perfect matching. This is why the preprocessing is part of the reduction. This proves Theorem 1. $\square$

**Gap consequence.** For every fixed $0<\epsilon<1$, approximating the minimum cardinality of a maximal matching to factor $2-\epsilon$ on this class is NP-hard. In a yes instance of SAT the minimum is $n$, while in a no instance it is $2n-2$. Pad with independent fresh clauses so $n>2/\epsilon$. A feasible solution with the claimed guarantee has size strictly below $2n-2$ in the first case only. This claim allows the rank to grow. It makes no claim of a best possible approximation threshold.

## 3. General partition graphs

A clique is strong if it meets every maximal independent set. [Hujdurović, Milanič and Ries (2019), *Detecting strong cliques*, Table 1 and concluding discussion](https://arxiv.org/pdf/1808.08817#page=19) record the complexity of Strong Clique Edge Cover, also called general partitionability, as open. The question asks whether every edge lies in a strong clique. It differs from testing all maximal cliques, and from verifying a supplied vertex partition.

This also explains a representation problem implicit in Theorem 1. Take the intersection graph of the supplied nonempty hyperedges, assigning each graph vertex its corresponding hyperedge on the declared ground set. By the [general partition definition](https://arxiv.org/pdf/1505.05683#page=3), this supplied representation is valid exactly when P holds. Indeed maximal independent sets are maximal matchings, and partitioning the ground set means covering it, including any isolated tokens. If the graph is also supplied, equality with the intersection graph is polynomial to check. Theorem 1 thus gives coNP-completeness for verifying a supplied representation. Theorem 2 asks whether a graph admits **any** such representation.

**Theorem 2.** Recognition of general partition graphs is coNP-hard.

**Proof.** Take the same conflict graph with two variable-disjoint clauses $j,k$. For the marker argument it suffices that the two clauses share no signed literal. For an unsatisfiable formula, every maximal independent set corresponds to a perfect matching. Hence the labels at every token form a strong clique. Every graph edge lies in at least one such block.

For a satisfying assignment, its literal labels form a maximal independent set. The two markers $M_j,M_k$ are adjacent. No literal is adjacent to both, so every clique through this graph edge misses the assignment. No such clique is strong. $\square$

Thus the same polynomial map reduces the restricted 3-UNSAT language to the graph recognition problem. The universal claim in the negative direction concerns **all** cliques through the marker edge, including cliques not represented by tokens. A strong clique in a finite graph is maximal, since a vertex adjacent to every member could otherwise be extended to a maximal independent set missing the clique.

This is a short consequence of the earlier graph construction. In fact the positive direction also follows directly from assertion (12) in Tao, Yang and Zang. This argument alone proves hardness. The [structural and rank arguments](../../followup/RESULTS.md) and [separate lower bound](../../followup/GATE.md) address weak chordality and the proposed exact complexity.

## 4. Mixed edge sizes

**Theorem 3.** For simple hypergraphs of unrestricted rank, Q is DP-complete. Here DP consists of intersections of an NP language with a coNP language.

**Proof.** Existence of a perfect matching is in NP. Unequal maximal cardinalities can be certified by two maximal matchings, so equality belongs to coNP.

Use Exact Cover by 3-Sets (X3C, Garey and Johnson, *Computers and Intractability*, 1979, problem SP2) paired with the three-distinct-variable 3-UNSAT language of §2. This product is DP-complete by the same argument as SAT–UNSAT in [Papadimitriou and Yannakakis (1984)](https://doi.org/10.1016/0022-0000%2884%2990068-0). For completeness, given any intersection of an NP and a coNP language, reduce the same input to X3C for the first membership and to 3-UNSAT for the second.

For the X3C instance let the ground set have $3q$ elements and the explicit list have $h$ triples. Retain all ground elements, including isolates. For each triple $T_i$ add a private vertex $p_i$ and the two edges $\{p_i\}$ and $\{p_i\}\cup T_i$. Every maximal matching contains exactly one edge per private vertex since an unused private vertex always permits its singleton. Thus all maximal sizes agree. Conversely, any pairwise disjoint selection of triples gives a maximal matching by using its private extensions and taking the singleton at every remaining index. It covers the ground elements if and only if the selected triples form an exact cover. Even repeated triples create distinct private edges. This component has $3q+h$ vertices and $2h$ edges.

Take the disjoint union with the uniform construction for the second instance. On disjoint unions, maximal matchings are precisely unions of maximal matchings of the components, and perfect coverage holds componentwise. The uniform component always has a perfect matching. The private-vertex component always has equal maximal sizes. In particular $h+N$ always occurs in the union and $h+n$ occurs precisely for a satisfiable formula. The two sizes are distinct since $n\ge4$. No other size occurs. Thus Q is true exactly when both source answers are yes. $\square$

Theorem 3 concerns the literal conjunction Q. Any fixed-rank algorithm for the perfection-of-every-maximal-matching interpretation must be applied with care to Q. The X3C component alone proves NP-hardness of Q at rank at most four. Thus a polynomial algorithm for Q at that rank would imply P = NP in complexity-class notation. The proof of DP-hardness here uses unbounded rank.

## 5. Where the local algorithm applies

Write $k$ for the largest edge size. The induced test R has a polynomial algorithm on explicit supports. For each edge $E$ and pair of disjoint edges $A,B$, check whether some edge is contained in $(A\cup B)\setminus E$. Failure gives a maximal singleton versus a disjoint pair on $E\cup A\cup B$. The blocker meets each of the other edges, so the union has at most $3k-2$ vertices.

For completeness, use the size classes underlying [Caro, Sebő and Tarsi, Theorem 2.8](https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/jalg96cst.pdf#page=10). Choose a failing vertex restriction of smallest order. For any edge $E$ in it, deleting its vertices leaves a proper restriction with equal maximal sizes. Appending $E$ to its maximal matchings gives precisely the maximal matchings through $E$, so their size $s(E)$ is well-defined. Disjoint edges have equal size labels since their pair extends to a maximal matching.

Choose an edge $E$ with a smaller size label $s$ and two edges $A,B$ from a larger maximal matching of size $t>s$. These choices exist since a failing restriction has no empty maximal matching. If a surviving $D$ lay in $(A\cup B)\setminus E$, the pair $D,E$ would force $s(D)=s\ge2$. Then $t\ge3$ and the third edge of the larger matching would avoid $D$, forcing $s(D)=t$, a contradiction. No such edge of the original host can escape this argument, since its vertices would belong to the restriction. This derives the local algorithm from the earlier structure argument.

**Every instance of this reduction fails R.** Take the first marker as $E$ and the first two occurring literal labels of its clause as $A,B$. Each shares exactly one token with the marker, in its own variable part at index zero. The literal edges are disjoint. In a clause part, $A\cup B$ uses only two variable-pair tokens, so a surviving label could only be one of these variables' literals. Their opposite signs separate from both chosen labels in the corresponding variable part. Neither chosen label survives deletion of $E$. The witness has exactly $3r-2$ vertices. This does not assert minimality for these particular instances.

The local test therefore rejects both satisfiable and unsatisfiable examples. It does not decide P on a fixed host. The complexity reduction uses a separate global argument. All hardness statements concern explicitly listed support systems. No restriction to supports generated by one particular Wolfram rule is asserted.

## 6. Audit boundary

The Lean sources prove the logical equivalences for the abstract token layout, its realization from valid exhaustive slot tables with cyclic shifts, and selected lemmas of the mixed-size argument. The finite enumeration of slots, counts, polynomial-time bounds, complexity classifications, approximation consequence and induced test use the mathematical proofs in this document. See [verification notes](../../verification/README.md) for the exact scope. The literature search and checks do not establish priority or peer review.

## Evidence and attribution

The [matching demonstration](../../index.html) compares two examples with the same local obstruction. The [test guide](../../verification/README.md) separates executable checks from the written complexity arguments. Paper 02 strengthens the graph hardness result.

Callam Ingram directed this project. AI systems contributed substantially to the mathematical arguments, text, code and internal reviews. These are proposed results without external peer review or established publication priority. References appear alongside the arguments that use them.
