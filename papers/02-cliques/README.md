# Strong cliques and general partition recognition

**Callam Ingram** · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Paper 02 · Research draft v0.3.0-draft.1 · December 2026

[PDF](paper.pdf) · [Series](../../README.md) · [Literature audit](../audit/README.md) · [AI contributions](../../CONTRIBUTIONS.md)

## Abstract

When can every edge be extended to a clique that meets every maximal independent set? We propose a classification by the number of NP oracle queries needed. A rank argument gives membership in $\Theta_2^P$. A construction with at most one uncovered edge gives the matching lower bound. We compare six related questions and the effects of complementation.

## Part A. Bounds and graph restrictions

This section extends [the earlier matching draft](../../PROOF.md). None of these claims has external peer review or established publication priority. All graphs are finite, simple and undirected. We take them nonempty to avoid vacuous weight conventions. A stable set is an independent set. Maximal always means maximal by inclusion.

## Proposed results

A **strong clique** hits every maximal stable set. Write **EC** for the decision problem asking whether every edge is contained in a strong clique, equivalently recognition of general partition graphs. [Hujdurović, Milanič and Ries, Table 1 and §7](https://arxiv.org/pdf/1808.08817#page=19) specifically leave EC open for weakly chordal graphs and general graphs.

| Inputs | Proposed classification |
| --- | --- |
| Weakly chordal graphs | EC is coNP-complete |
| Perfect graphs | EC is coNP-complete |
| Graphs with independence number exactly three, even when all maximal stable sets have size three | EC is NP-complete |
| General graphs | EC belongs to $\Theta_2^P$ by §4. The [companion proof](../../followup/GATE.md) proposes completeness |

There is a further consequence for recognizing graphs satisfying the triangle condition, equistable graphs and strongly equistable graphs. All three problems are coNP-complete even on weakly chordal graphs. These statements concern recognition from an explicit graph. In particular no weight vector is supplied. All hardness claims use polynomial many-one reductions.

## 1. A weakly chordal reduction

**Structural lemma.** The graph in [§2.1 of the matching draft](../../PROOF.md#21-the-conflict-graph-comes-from-earlier-work), adapted from [Tao, Yang and Zang (5)–(8)](https://arxiv.org/pdf/2608.11289#page=3), is weakly chordal. The argument uses only the following properties.

* Literal vertices induce disjoint pairs. Each row consists of slots, each a singleton marker or a pair of adjacent fillers. Within a row there are no edges between slots. Different rows are completely joined.
* Into a fixed row a literal sees all, none, or just its one signed filler. For opposite literals the alternatives are all and none, or the two single fillers of one slot.

Thus the row subgraph has no induced path on four vertices. Indeed, a path using different rows would have the endpoints of every nonedge in one row. In a four-vertex path the nonedges connect all four vertices, but a single row is a union of cliques. This also rules out an induced four-vertex path in the complement of the row subgraph, since that path is self-complementary.

**No induced cycle of length at least five in the graph.** Suppose there is such a cycle. It has at least two literal vertices, since removing a sole literal leaves an induced path on at least four row vertices. A cycle made entirely of literals is impossible. Two consecutive literals would be opposites. Their other cycle neighbors are row vertices, nonadjacent to each other and hence in one row. They see the two different signs, each missing the other. This requires the two fillers of a single slot, which are adjacent. Consequently literals are separated by nonempty runs of row vertices.

There are at least two runs. Vertices in different runs are nonadjacent, so all row vertices lie in one row. Each literal sees its two distinct row neighbors and must therefore see the entire row. Inducedness forces exactly two row vertices. Separated literals then give a cycle of length at most four, a contradiction.

**No induced cycle of length at least five in the complement.** A five-cycle is self-complementary, so let the length be at least six. Literal vertices induce a complete multipartite graph with parts of size two. Four of them would induce minimum degree at least two, impossible on a proper subset of a chordless cycle. A cycle entirely of literals also has too many chords. Three literals must induce a path of length two and hence occur consecutively. There must be at least two literals by the same four-vertex path argument above.

If all literals are consecutive, the remaining run has at least three vertices in one row. An end literal of the literal run sees exactly one of these vertices. But in the complement a literal sees none, all, or all but one vertex of a row. Thus the only possibility is two separated literals. They are opposite signs. Each of the two row runs must have an attachment to both signs and each sign sees exactly one vertex per run. No run can have length at least three. In a run of length two the two attachments would have to be the opposite fillers of one slot, nonadjacent in the complement. This too is impossible. Both runs would have length one. This completes the lemma.

### The graph used for hardness

The triangle condition requires a common neighbor in each maximal independent set for every edge outside it. A negative certificate exhibits $S$ and $ab$. Check that $S$ is independent and dominates every outside vertex. Verify that $a$ and $b$ are adjacent, both are outside $S$, and they have no common neighbor in $S$. This is polynomial. If the graph class is part of the language, a chordless cycle of length at least five in the graph or its complement also certifies failure of weak chordality.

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

**Hardness.** Use the padded formula in [§2](../../PROOF.md#2-main-theorem) of the matching draft. This is a reduction from UNSAT for clauses with three distinct variables. For an unsatisfiable formula, the preceding argument shows that every maximal clique is strong. Every edge extends to such a clique. For a satisfiable formula, take the maximal stable set of true literals and the edge of the two fresh clause markers. Neither marker belongs to this set, and no member is adjacent to both. This refutes even the **triangle condition**, which asks for such a common neighbor for every edge disjoint from a maximal stable set. In particular, no strong clique covers this edge. We have coNP-hardness on weakly chordal graphs, hence also on perfect graphs.

## 2. A small negative certificate on perfect graphs

Let $\mathcal M$ be the maximal stable sets of $G$ and write $x(S)=\sum_{v\in S} x_v$. For an edge $uv$, consider

$$x\ge0,\qquad x(S)=1\quad(S\in\mathcal M),\qquad x_u=x_v=1. \tag{1}$$

**Lemma.** On a perfect graph (1) is feasible exactly when some strong clique contains $u,v$.

The forward implication is the substantive one. Every stable set extends to a maximal one, so $x(S)\le1$ for **all** stable sets. Apply the [Fulkerson–Chvátal polytope characterization](https://www.mat.univie.ac.at/~slc/opapers/sc10groetschel.pdf#page=1) to the perfect complement. It says that $x$ is a convex combination of indicators of cliques in $G$. Each indicator meets any stable set in at most one coordinate. For every maximal stable set the average is one, so every indicator of positive coefficient hits that set. Both endpoint coordinates also average one. Thus each positive-coefficient clique is strong and contains both endpoints. Conversely, a strong clique through the edge supplies its indicator.

**Membership.** If EC fails, provide an edge and at most $n+1$ maximal stable sets. Check maximality and independence directly, then check (1) for these rows alone by polynomial-time rational linear programming. Accept the negative certificate exactly if infeasible. For completeness, a basis of the augmented rows $(\mathbf1_S,1)$ spans all the equations, so such a list exists. The verifier need not check spanning, since infeasibility on any sublist suffices. No exponential enumeration is performed by the verifier. This proves coNP membership on perfect inputs. Weakly chordal graphs are perfect. If the class restriction is included in the language, nonmembership in the class also has certificates, namely long holes or antiholes for weak chordality and odd ones for perfection by the strong perfect graph theorem.

Together §§1–2 give the first two classifications. The examples in §6 demonstrate that (1) fails outside perfect graphs.

## 3. A different obstruction at independence number three

Use [Jackson, Theorem 5.1](https://arxiv.org/pdf/1512.03127#page=21). It is NP-complete, on graphs $H$ with each edge in exactly one triangle, to decide if **every proper precolouring of at most two vertices extends to a proper 3-colouring**. We need the robust problem itself, with no stronger promise on the negative cases. In the [local compatibility definition](https://arxiv.org/pdf/1512.03127#page=10), the two unary projections of colour disequality are both the full palette. Consequently a valid prescription must only respect the edges on its prescribed vertices. For fewer than two vertices the robust answer is always yes, so we can replace these inputs by two isolated vertices.

Form $D=H\mathbin{\square}K_3$ with vertices $(v,i)$ for $i\in\{1,2,3\}$, adjacent when the first coordinates agree and the colours differ, or the colours agree and the first coordinates are adjacent. Output $G=\overline D$. Here $D$ records conflicting choices. Its complement $G$ records compatible choices on distinct vertices. This encoding is closely related to [Jackson, §6](https://arxiv.org/pdf/1512.03127#page=28).

**Lemma.** Every maximal stable set of $G$ has three vertices. Its strong cliques correspond exactly to proper 3-colourings of $H$.

Every clique of $D$ lies in a vertex fibre or in one colour layer. In fact, the common neighbors of ends of an edge in one of those sets must be in that same set. Each fibre is a triangle. In a layer, maximal cliques of size at least two are triangles, since each edge lies in exactly one triangle, ruling out a four-clique. An isolated layer vertex still lies in a fibre. Thus the maximal cliques of $D$ are precisely the fibres and the monochromatic copies of triangles of $H$.

A strong clique of $G$ is a stable set of $D$ meeting every such triangle. The fibres force exactly one colour per vertex and the layer edges force propriety. Conversely a proper colouring hits every fibre and every layer triangle, since any triangle uses all three colours.

An edge of $G$ is exactly a compatible prescription of colours on two distinct vertices of $H$. Thus EC is equivalent to every proper two-vertex prescription extending. Any single-vertex prescription can be augmented properly on one further vertex, and a proper pair always exists. This also handles the empty prescription. For membership, list a clique for each edge and check all maximal stable sets, enumerable in polynomial time when the independence number is at most three. Checking the input restriction itself takes polynomial time by testing all four-sets and all smaller candidates for maximality. This proves NP-completeness. The cases with independence number at most two have only polynomially many maximal stable sets of size one or two, yielding Boolean equations of the forms $x_i=1$ and $x_i+x_j=1$. Any two nonadjacent vertices extend to a maximal stable set, so the equations force the selected vertices to form a clique. For each target edge force its two variables to one and propagate the parity constraints. Hence the threshold is sharp.

## 4. The unrestricted problem

EC holds on a disjoint union exactly when it holds on each component. A clique through an edge stays in its component, and the maximal stable sets are all unions of one maximal stable set per component. Combining §3 for an NP language and §1 for a coNP language on the same source input yields **DP-hardness**, where DP consists of intersections of an NP language and a coNP language.

For the upper bound, compute the rank $d$ of the augmented rows from §2. The predicate that rank is at least $k$ is in NP by guessing $k$ maximal stable sets and checking independence of their augmented vectors over the rationals. Binary search between 0 and $n+1$ needs $O(\log n)$ queries. One last NP query guesses $d$ linearly independent augmented rows and, for each graph edge, a clique through it hitting all guessed sets. Any clique hits a stable set at most once, so every such hit gives an exact equation. Since the guessed rows span, the equations hold for every maximal stable set. Conversely, a true cover passes on any basis. Exact rank computations on these binary matrices have polynomial bit complexity. This proves membership in $\Theta_2^P=P^{NP[O(\log n)]}$.

Combining this upper bound with [the rejecting-path construction](../../followup/GATE.md#6-from-the-disjunction-to-the-exact-bound) gives the proposed $\Theta_2^P$-completeness result.

## 5. Recognition consequences

The separation in §1 also yields hardness for three related recognition tests. [Paper 03](../03-equistability/README.md) gives their upper bounds and complementary variants.

## 6. Why the unrestricted linear test fails

**One edge.** Join $K_2$ completely to $C_5$. For the edge on the two universal vertices, give the endpoints value one and the other five vertices value $1/2$. This satisfies (1). A strong clique would require a zero-one vector summing to one on each nonedge pair of the cycle. That would two-colour a five-cycle.

**All edges.** The following stronger obstruction was contributed by the independent GPT-6.3 Astra review. Replace each vertex of a five-cycle by five independent vertices, joining consecutive groups completely, obtaining $F$. Let $G$ be the complement of its line graph. The maximal stable sets of $G$ are the 25 full stars of $F$, since a pairwise intersecting edge family of size at least two in a triangle-free graph lies in a star, and all degrees are ten. A strong clique in $G$ would be a perfect matching of the odd-order graph $F$. There is none.

Nevertheless (1) is feasible for **every** edge of $G$. Its endpoints are two disjoint edges of $F$. Give each value one and every other edge incident with either of them value zero. With subscripts modulo five let $q_i$ be the number of prescribed edges between groups $i$ and $i+1$. Then $s_i=5-q_{i-1}-q_i$ vertices of group $i$ remain untouched. On each remaining edge between groups $i$ and $i+1$ put weight

$$\frac{5/2-q_i}{s_i s_{i+1}}.$$

These are positive since $q_i\le2$ and $s_i\ge3$. At any untouched vertex the sum of contributions from the two adjacent groups is $(5-q_{i-1}-q_i)/s_i=1$. Each star equation holds. This graph has 125 vertices and 6,625 edges. It invalidates the proposed unrestricted test even if one solves (1) separately for every edge.

## 7. An exact classification for two related problems

**Proposed theorem.** On unrestricted graphs, deciding whether there is a strong clique is $\Theta_2^P$-complete. So is deciding whether **one specified edge** lies in a strong clique. The latter is also a special case of Strong Clique Extension. EC requires a covering family for all edges. [Its separate proof](../../followup/GATE.md) uses a different construction.

**Upper bound.** In the last NP query of §4, guess one clique, requiring any specified vertices to belong to it. The basis argument is unchanged. It also works for an arbitrary specified clique.

**NP-hardness of existence.** Reduce from ordinary 3-colourability. For a nonempty source graph $H$ containing a four-clique return the fixed negative instance $C_5$. Otherwise add one new degree-two vertex for each edge not already in a triangle, adjacent just to its endpoints. A proper three-colouring extends to every new vertex, and restriction gives the reverse implication. The new graph has no four-clique and every edge is in a triangle. This is sufficient for the maximal-clique classification of §3, since uniqueness of the triangle was used there only to exclude a four-clique. Thus its three-colour construction has a strong clique precisely for a three-colourable source. An empty input can be mapped to a fixed yes instance.

**coNP-hardness of existence.** This direction also follows from the UNSAT orientation in [Hujdurović, Milanič and Ries, Theorem 3.4](https://arxiv.org/pdf/1808.08817#page=8). For clarity, here is a variant using five-cycles on unrestricted graphs. Start with a padded formula as in §1. Make the clause vertices a clique $C$, the literals a disjoint matching of opposite pairs, and join each clause to its three literals. For each literal attach a fresh induced five-cycle sharing only that literal with the graph so far. Each attachment adds four private vertices and five edges, with no other adjacencies.

A clique is missed by some maximal stable set precisely when a stable set outside the clique dominates it. One can extend any such set greedily. Only maximal cliques can be strong. Every new cycle edge is missed by a stable set dominating its ends within that five-cycle. An opposite literal pair is dominated by taking one private cycle neighbor of each. A maximal mixed clique contains one literal and some clauses containing it. Take its private cycle neighbor and a clause missing the variable, guaranteed by padding. These are independent outside the clique and dominate it. No two literals of the same pair occur together in a clause. Finally $C$ is maximal because every variable misses some clause. A stable set outside $C$ can dominate $C$ precisely by a consistent selection of literals meeting all clauses. This is equivalent to satisfiability. Thus a strong clique exists precisely on UNSAT inputs.

**Combining the two directions.** For nonempty graphs, strong clique existence acts as OR on disjoint union and AND on complete join. In a union the clique lies in one summand and maximal stable sets combine across all summands. In a join the maximal stable sets are exactly those of individual summands, and cliques combine across them.

Take any deterministic polynomial-time machine using at most $O(\log n)$ adaptive queries to a fixed NP language. Unroll its binary answer tree. It has polynomially many nodes, since the query bound holds on all simulated branches, treating attempts to exceed the time or query bounds as rejecting leaves. A limit of $c\log_2(n+2)$ queries yields at most $(n+2)^c$ leaves. For each accepting path take the conjunction of the assertions that its simulated yes answers are correct and its simulated no answers are correct. Each is an NP or coNP test on the query string determined by the path. Use the corresponding many-one reduction above for each test and combine them by complete join. Combine all accepting paths by disjoint union. Use $K_1$ for the empty conjunction and $C_5$ for the empty disjunction. The output has polynomial size, and an accepting path with all answers correct exists exactly when the machine accepts. This proves $\Theta_2^P$-hardness of strong clique existence without requiring a promise on the source answers.

**One specified edge.** Completely join the input to a fresh $K_2$ and mark its edge. A strong clique must contain both new universal vertices, since each forms a maximal stable singleton. Its restriction to the original nonempty graph must hit every old maximal stable set. Conversely adjoining the universal pair to any old strong clique works. This proves the specified-edge claim even for two universal endpoints, and completeness for Strong Clique Extension.

**Why EC needs a separate construction.** EC acts as AND on disjoint union. Replacing the last disjunction in this proof by disjoint union for EC would reverse its required behavior. This composition by itself only classifies existence and extension. [GATE.md](../../followup/GATE.md) uses rejecting transcripts and a different disjunction.

## Part B. The lower bound for edge and vertex coverage

**Claim.** General Partition Graph Recognition, also called Strong Clique Edge Cover (EC), is $\Theta_2^P$-complete under polynomial many-one reductions. This argument aims to close the gap in [the first note, §4](../../followup/RESULTS.md#4-the-unrestricted-problem). The upper bound there uses the rank of augmented maximal stable set equations. Here we give a proposed lower bound.

## 1. Working in the complement

For a graph $H$ call a stable set meeting every maximal clique a transversal. Such a set meets each maximal clique exactly once. In the graph $\overline H$, the strong cliques are precisely these transversals. Thus we need **every nonadjacent pair of distinct vertices in $H$ to extend to a transversal**.

We construct $H$ from two independent inputs, a graph $A$ and a CNF formula $B$ with exactly three distinct variables in each clause. The intended answer for $\overline H$ is

$$A\text{ is 3-colourable}\quad\lor\quad B\text{ is unsatisfiable}.$$

Use at least one clause and at least four explicitly named variables, adding a clause on fresh variables and unused variables as necessary. This preserves satisfiability. Discard unused IDs before padding, number the variables densely and add only enough unused variables to meet this minimum. The lower bound does not rely on the counts of satisfying assignments.

## 2. A graph of partial assignments

For each assignment $a$, take as outcomes all $(a,j)$ where $j$ is a clause it falsifies. If it falsifies none take just $(a,\bot)$. This exponential description is used for the proof only. Every assignment has an outcome.

Use two kinds of vertices, each describing a nonempty event on these outcomes.

* A **plain** vertex $P_p$ for each partial assignment $p$ on one through $w=\min(6,n)$ variables. Its outcomes have assignment extending $p$.
* A **row** vertex $R_{j,p}$ for each clause $j$ and each partial assignment on zero through $w$ variables outside that clause. Its outcomes have second coordinate $j$ and assignment extending $p$. In particular $R_{j,\varnothing}$ is the full row. Row $j$ also fixes its three clause variables to their falsifying values.

**Labels matter.** A partition is a selection of vertex labels whose events partition the outcomes. Containment and avoidance refer to labels. With the sole clause $(x_1\lor x_2\lor x_3)$, the full row and the plain assignment fixing all three signs false have identical events. They are distinct adjacent vertices. Only the plain label controls a copy in §4.

Join two distinct vertices in $H_B$ if their events intersect. Adjacency can be checked without deciding SAT. Two different row indices are incompatible. Otherwise the combined partial assignments, including any row's falsifying values, must agree on overlaps. This test is sufficient because a consistent union extends to an assignment, and a specified row is then falsified. With only plain vertices any extending assignment gives at least one outcome.

**Maximal cliques.** The vertices true at any one outcome form a maximal clique. Its singleton plain restrictions force the assignment. Its full row, when present, forces the row index. For a satisfying assignment no row can be added. Conversely any pairwise compatible family unites to a consistent assignment with at most one specified row and extends to such a clique. Therefore a transversal is exactly a partition of the outcome space by available events. A partition using no plain vertex exists exactly when $B$ is unsatisfiable. All full rows then suffice. A satisfying assignment supplies an outcome with no row at all.

**Partition lemma.** Every nonadjacent pair of vertices of $H_B$ occurs in a partition. We also need two avoidance statements.

For two incompatible plain partial assignments split first on a variable where they disagree. Within each side test the remaining variables of its desired assignment in order. Use one event for the first mismatch at each step and one for complete agreement. The pieces are nonempty plain events on at most six variables. This constructs a partition containing both designated vertices. Within one full row the same argument, using row events, handles two incompatible row refinements. A single desired refinement can always be made by this first-mismatch procedure, including the empty refinement.

To include the full rows of a nonempty set $J$ of at most two indices, take those rows and let $U$ be the union of their clause variables. For every assignment on $U$ satisfying all clauses in $J$ take its plain event. No such event can touch the selected rows. For each other row $h$, partition its outcomes by the variables of $U$ outside clause $h$, retaining the row pieces precisely when some clause in $J$ is false. These truth values are determined since row $h$ already fixes its own three variables. The retained pieces and the plain events cover the complement of the chosen rows exactly once. The bound $|U|\le6$ makes all pieces available. Now refine each selected row independently to include its requested label. This proves the assertion for two different rows and also allows the preceding within-row construction.

**One plain label and one row label.** Given disjoint $P_p$ and $R_{j,q}$, split on a variable $i$ where $p$ conflicts with a sign required by $R_{j,q}$. Such a variable exists by the compatibility test. On the side agreeing with $p$, use first mismatch on its remaining coordinates. These plain pieces cover **all** outcomes on that side, including any with row index $j$.

On the opposite side, restrict the one-full-row construction for $J=\{j\}$ to that side. The designated row is handled in one of two ways.

* If $i$ occurs in clause $j$, falsifying the clause already fixes $i$ to the required sign. The full row lies on this side. Refine it by first mismatch on $q$.
* Otherwise $q$ itself prescribes $i$. Start with row $j$ restricted to that sign and test only the remaining coordinates of $q$. The other half of row $j$ was already covered by the plain pieces.

Each new piece of row $j$ uses at most as many free coordinates as $q$. For pieces outside row $j$, intersection with the chosen side either removes the piece, leaves it unchanged or adds one coordinate to at most three. Thus all retained pieces have width at most $w=\min(6,n)$, including the case $n=4$.

**Avoidance.** Any two specified plain vertices can be avoided together by partitioning on a single variable whose two singleton events are neither of them. Here three variables would suffice, because at most two coordinates have a forbidden singleton label. Also, given any vertex $y$ and any different plain vertex $x$, there is a partition containing $y$ and avoiding $x$. If $y$ is a row vertex, use the single-row construction above and split the unwanted plain event, if present, on a fresh coordinate. Its domain before the split has size at most three, so the fourth variable guarantees a fresh coordinate and $w\ge4$ permits the split. If $y$ is plain, isolate its assignment by first mismatch. Any unwanted piece on fewer than $w$ variables can likewise be split. In the only remaining case $y$ uses $w$ variables and $x$ is the full-length mismatch at the last coordinate. Reorder the $w$ tests to put a different coordinate last. The new full-length mismatch differs from $x$, and all shorter pieces have smaller domains. A partition through a single vertex is implicit in these constructions.

Every vertex belongs to a clique of size at least four because every outcome supplies all the singleton restrictions of its assignment. This will ensure no original maximal clique disappears when the next vertices are attached.

## 3. A graph encoding colour choices

We use the ordinary three-colouring construction of [§7](../../followup/RESULTS.md#7-an-exact-classification-for-two-related-problems). Produce a nonempty graph $D$ with all maximal cliques triangles such that $D$ has a transversal exactly when $A$ is three-colourable. If $A$ has a four-clique, first replace it by a fixed four-clique-free non-three-colourable graph, for instance $K_1$ completely joined to $C_5$ on six vertices in total. An empty graph can be replaced by a singleton. Add a fresh triangle tip on each edge not already in a triangle. Then take the Cartesian product with $K_3$. Its maximal cliques are the colour fibres and single-colour copies of triangles. A transversal chooses exactly one colour per vertex, respects edges, and hits each triangle in every colour. Conversely every proper colouring does so. All these triangles can be listed explicitly. The six-vertex replacement has no four-clique and its universal vertex would force the odd rim to use only two colours.

## 4. Conditional constraints

Add two new mutually nonadjacent vertices $u,v$, each nonadjacent to the whole base $H_B$. For **each plain vertex** $x$ make a separate copy $D_x$ of $D$. These copies start with no external edges. For each maximal triangle $T$ of $D_x$ do the following.

1. For each $g\in\{u,v,x\}$ create **one** alternative $d_{T,g}$. Make the three alternatives and the three vertices in $T$ a six-clique.
2. For each alternative $d=d_{T,g}$ add the edge $dg$ and a fresh vertex $z_d$ adjacent exactly to $d$ and $g$. There are no further edges.

**Maximal cliques.** They are precisely the original maximal cliques of $H_B$, the six-cliques and the triangles $\{d,g,z_d\}$. Indeed each $z_d$ has exactly those two adjacent neighbors. An alternative sees only its six-clique and its own control $g$ and $z_d$. Neither external neighbor sees any other member of that six-clique. The three controls are distinct. Every old triangle of $D_x$ is now contained in a six-clique. A control's new neighbors outside the base form disjoint edges $d z_d$, with no adjacencies back into other base vertices. Each old base clique of size at least two remains unextended by new vertices, and all base vertices belong to such cliques.

**Consequences.** Any transversal restricts to a partition of the base outcomes. If $u,v,x$ are all selected, then no alternative is available in $D_x$. The selected original vertices of $D_x$ must hit all its triangles and thus give a three-colouring. If some control is unselected, a triangle with no selected original vertex can instead use its alternative for that control. In each small triangle the private $z_d$ is selected exactly when neither $d$ nor $g$ was chosen. The exact-one equations on all listed maximal cliques suffice for stability since every edge lies in a maximal clique.

## 5. Checking every possible prescribed pair

**The pair $u,v$.** If a transversal contains both and $B$ is satisfiable, a satisfying outcome forces some selected plain $x$. Hence $A$ is three-colourable. Conversely if $A$ is three-colourable choose any partition in the base and use a colouring transversal in each copy. If $B$ is unsatisfiable choose the full rows and hence no plain vertices. Use no original vertices of the copies and take the $x$-alternative for every triangle of $D_x$. Complete the private vertices by the preceding rule. Either case gives a transversal containing $u,v$.

**Every other nonadjacent pair.** Select each global control $u,v$ exactly when prescribed. At most one is now on. A copy prescription can be an original vertex of $D_x$, an alternative or a private vertex in that copy. The following table specifies all constraints on the base partition. In every row the two prescribed vertices must be nonadjacent in $H$.

| Pair types | Include in the base partition | Avoid in the base partition |
| --- | --- | --- |
| Two base labels | Both labels | Nothing |
| Global control and base label | The base label | Nothing |
| Global control and a vertex of copy $D_x$ | No requirement | $x$ |
| Base label $y$ and a vertex of copy $D_x$, with $y\ne x$ | $y$ | $x$ |
| Base label $x$ and a vertex of its own copy $D_x$ | $x$ | Nothing |
| Two vertices in the same copy $D_x$ | No requirement | $x$ |
| Two vertices in different copies $D_x,D_y$ | No requirement | $x,y$ |

The partition and avoidance lemmas supply every listed choice. If $x$ itself is prescribed with a vertex of $D_x$, nonadjacency rules out both an alternative controlled by $x$ and its private neighbor. The same exclusion holds for a prescribed global control. Unprescribed global controls stay off, so they cannot obstruct a prescribed alternative or private vertex.

In each copy select exactly the prescribed original vertices. They are independent. If a six-clique already has a prescribed member, use that one member. For a prescribed alternative its control cannot be selected, by the avoidance rule or pairwise nonadjacency. The same is true of the control of each prescribed $z_d$. In each still unhit six-clique avoid alternatives whose control is selected or whose private vertex was prescribed. The following count guarantees an available alternative.

* In a copy with no prescription, at most one of $u,v$ was selected, so at most two controls were selected.
* In a copy with a prescription, every selected control there is itself prescribed, including $x$ by construction. Each selected control blocks one alternative in that six-clique. Each prescribed private vertex blocks at most one. Altogether the pair blocks at most two.

Pick one available alternative in each unhit six-clique, then complete all private vertices as above. No prescribed private vertex is lost, since it conflicts with both its own alternative and control, and the other prescribed vertex was nonadjacent to it. This establishes every required equation and proves the construction.

The base has $O((m+1)n^6)$ vertices for $m$ rows on $n$ variables, each of bounded description length up to index bits. With $p$ plain labels and $t$ maximal triangles of $D$, the order is exactly $|V(H_B)|+2+p(|V(D)|+6t)$. Each copy and its explicit triangle list have polynomial size. Checking base edges uses only partial assignments. The reduction never builds the exponential outcome list. It writes the complement graph explicitly in quadratic time in the order of the graph, using an adjacency matrix.

## 6. From the disjunction to the exact bound

Take a deterministic polynomial-time machine with at most $c\log_2(n+2)$ adaptive NP queries. Simulate both possible replies at every query, recording the actual string asked on that simulated path, even when earlier replies were incorrect. Stop any branch that would exceed the time or query bound and mark it rejecting. The real run is unaffected. With at most $(n+2)^c$ leaves, the tree takes polynomial time to build without querying the oracle. For each **rejecting** path $\pi$ construct the following two inputs from its concrete simulated query strings.

* $A_\pi$ is three-colourable if and only if **some** query answered no on the path actually has a yes answer. That is an NP test, so ordinary three-colourability suffices.
* $B_\pi$ is satisfiable if and only if **all** queries answered yes on the path really have yes answers. This too is an NP test, so use SAT with three distinct variables per clause. Both reductions handle the empty lists with their usual false and true conventions.

The graph produced for that path passes EC exactly when the path has **at least one wrong answer**. Indeed either a simulated no is wrong, or it is false that all simulated yes answers are correct. Take the disjoint union of the output graphs $\overline H$ for all rejecting paths. For no rejecting paths use a fixed yes graph. EC is conjunctive on disjoint union. A conjunction of polynomially many positive NP checks has a polynomial-length certificate by concatenation. The unique path with all answers correct is the machine's real path, so the union passes exactly when the machine accepts. This is one polynomial-time many-one reduction and proves the proposed hardness.

## 7. A single possible failure, even on connected graphs

**Corollary.** The hardness holds with a universal vertex, every vertex in a strong clique, and at most one edge outside all strong cliques.

In every output $\overline H$ of §5 the only possible uncovered edge is $uv$. Every vertex other than $u,v$ lies in a strong clique, since an incident edge is covered or the vertex is isolated and forms a strong singleton. Each of $u,v$ has an edge to any base vertex, so is covered as well. At most one rejecting transcript can be correct. Hence at most one component graph of the disjoint union can have its exceptional edge uncovered. This argument also covers machines that make no queries. For an empty collection of rejecting transcripts start with $K_1$.

Now add one universal vertex $a$. The maximal independent sets are the old ones and the new singleton. Consequently strong cliques are exactly the old strong cliques enlarged by $a$. This preserves every original edge's status and covers each new edge, as every old vertex is in a strong clique. The graph is connected and has diameter at most two. The extra conditions are promises on the outputs. We do not assume an efficient test for those promises.

## 8. Strong Clique Vertex Cover

**Corollary.** Asking whether every vertex is in some strong clique is also $\Theta_2^P$-complete. The hardness outputs have at most one uncovered vertex and can have a universal vertex.

For the upper bound use [the rank algorithm](../../followup/RESULTS.md#4-the-unrestricted-problem), with one clique through each vertex. For the lower bound repeat §§1–4 with just **one** global control $u$. For each maximal triangle of $D_x$ use two alternatives controlled by $u,x$, respectively. This gives five-cliques in place of the six-cliques. The small triangles and the rule for completing their private vertices stay the same. The maximal-clique proof still applies, since each alternative has its own control within its five-clique and no control sees a second member of it.

A transversal containing $u$ exists precisely when $A$ is three-colourable or $B$ is unsatisfiable. Indeed, with $u$ chosen, both controls of a selected plain label are on, so that copy requires a colouring. A satisfying assignment forces selection of some plain label. Conversely, use a colouring in every copy, or select just the full rows in the base and use the plain alternatives everywhere.

Every other single vertex can be prescribed with $u$ off. For a base vertex choose a partition through it. For a prescription in a copy choose a base partition avoiding its plain control. In that copy both controls are off. Select just the prescribed original if there is one, or respect the prescribed alternative if there is one. Any unhit five-clique still has an alternative since a prescribed private vertex blocks at most one. In all untouched copies the $u$-alternative is available. Complete the private vertices. This proves the one-vertex assertion, including the case of a private prescription.

Disjoint union is conjunctive for vertex coverage, by the same characterization of componentwise maximal stable sets. Apply §6 with the vertex construction. At most one vertex remains uncovered in the union. The union contains a strong clique, since the graphs have covered base vertices and the empty union convention uses $K_1$. Adding a universal vertex thus preserves every old vertex's status and covers the new one.

## 9. Verification boundary

[gate.py](../../followup/gate.py) constructs $H$ for both variants. [test_gate.py](../../followup/test_gate.py) computes maximal cliques of the entire graph and solves the resulting exact-one constraints. It tests all unordered pairs for the edge version and all vertices for the vertex version, including the auxiliary vertices. Identical copies are checked for equality of their equations before reusing computations. The answers for pairs across copies are grouped by exact feasibility under each control assignment. The [test log](../../followup/gate.log) gives four small input pairs and a separate finite test of the transcript logic. See [the replay guide](../../followup/README.md) for details. The complexity bounds and the general construction require the mathematical arguments above.

## Part C. Six decision problems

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

[RESULTS, §§4 and 7](../../followup/RESULTS.md#4-the-unrestricted-problem) give the rank upper bound and matching lower bound for existence. [GATE, §§1–8](../../followup/GATE.md) gives the proposed lower bounds for both covers, including the promise of at most one failure, and the vertex upper bound. The two verification questions belong to coNP because a maximal independent set missing the specified clique or some block witnesses failure. For their hardness see §2 below.

**Proposition.** Partition existence, also called localizability, is DP-complete.

For membership use the characterization of [Hujdurović, Milanič and Ries, Proposition 2.1](https://arxiv.org/pdf/1609.06961#page=5). Here is the argument in certificate form. Intersect the following conditions.

* **NP.** There is a partition into $t$ cliques and an independent set of size $t$, for some $t$.
* **coNP.** All maximal independent sets have the same size. A violation has two explicit witnesses.

The partition bounds the largest independent set by $t$, so if both conditions hold, every maximal independent set meets each block exactly once. Conversely a strong partition forces precisely these sizes, since every maximal independent set hits each block exactly once.

For hardness, partition existence is conjunctive on disjoint union. Each clique lies in one component and the maximal independent sets are the unions of componentwise maximal independent sets. For an arbitrary intersection of an NP and a coNP language reduce the same input to the ordinary colouring construction of §3 and to the UNSAT conflict graph of [RESULTS, §1](../../followup/RESULTS.md#1-a-weakly-chordal-reduction), respectively. The first component is localizable exactly for positive NP instances. On UNSAT any one token part in the second gives a partition into strong cliques. On SAT there are maximal independent sets of sizes $n$ and $2n-2$, so a strong partition is impossible. Taking their disjoint union gives the reduction. Equivalently, one can combine the previously known restricted hardness results.

**A bibliographic caution.** Both [HMR's preprint table](https://arxiv.org/pdf/1808.08817#page=4) and [journal table](https://sonar.ch/documents/307860/files/strongcliquesrero.pdf?download=#page=3) list coNP-completeness for partition existence in the all-graphs column, citing [24]. The cited [Theorem 1.1](https://arxiv.org/pdf/1609.06961#page=2) gives coNP-completeness for weakly chordal and perfect graphs, and NP-completeness for other restrictions. HMR's [discussion after Theorem 3.4](https://arxiv.org/pdf/1808.08817#page=9) explicitly leaves general membership in NP or coNP unclear. We could not substantiate the unrestricted entry from that citation. Unrestricted coNP membership would imply NP = coNP by the restricted NP-hardness alone. The argument here proves no separation of complexity classes.

## 2. Perfect graphs and weakly chordal graphs

For existence use the [perfect graph linear system](../../followup/RESULTS.md#2-a-small-negative-certificate-on-perfect-graphs) omitting the two endpoint equations. For vertex coverage the negative certificate names one vertex and adds its coordinate equation $x_v=1$. For edge coverage use both equations as written. For extension of a specified clique impose one such equation per required vertex. On perfect graphs the convex decomposition proves each equivalence. An infeasible sublist of at most $n+1$ maximal independent set equations suffices, so all four tests belong to coNP. Edge coverage hardness is proved in [RESULTS, §1](../../followup/RESULTS.md#1-a-weakly-chordal-reduction). Localizability on perfect graphs coincides with equal maximal independent set sizes, by perfection of the complement and §1. The same padded conflict graph proves coNP-hardness. A supplied partition can be taken from any one token part in that reduction.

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

The six-vertex graph on $x,y,a,b,c,d$ is weakly chordal. Its complement is the path $a,y,b,d,x,c$ with consecutive edges only. A path has neither long holes nor long antiholes. Gluing along the clique $xy$ preserves weak chordality. Indeed a hole meeting both exclusive sides would have to cross the separator twice with nonconsecutive separator vertices, giving a chord. In an antihole of length at least six meeting both exclusive sides, each vertex on either exclusive side has at most two nonneighbors, so each side has at most two vertices. Since the separator has size two, only a six-antihole with two on each side remains. The cross nonedges would form a four-cycle in the complementary induced six-cycle, impossible. Length five was handled as a hole. This proves the claimed lower bound for existence. It also proves hardness for extension through a specified edge by adding two universal vertices as in [RESULTS, §7](../../followup/RESULTS.md#7-an-exact-classification-for-two-related-problems). Universal vertices cannot enter a long hole or antihole.

## 3. Independence number

Fix $k\ge3$. There are at most $\sum_{i=1}^k\binom ni$ candidate nonempty stable sets on inputs with $\alpha\le k$. Enumerating and checking maximality puts both verification problems in P and the four existence or coverage problems in NP. For coverage one guesses a clique separately for each vertex or edge. The class and any requirement that all maximal stable sets have size exactly $k$ are also polynomial to check.

**Ordinary colouring.** Start from ordinary three-colourability. Replace any input containing $K_4$ by $K_1$ joined to $C_5$. Delete isolates, replace the empty result by $K_3$, and add a fresh tip adjacent just to the ends of each edge outside all triangles. These steps preserve the answer. Every maximal clique of the resulting $H$ has size three. Put $J=H\vee K_{k-3}$, where $\vee$ is complete join and $k=3$ leaves $H$ unchanged. The maximal cliques of $J$ have size $k$, and it is $k$-colourable exactly when $H$ is three-colourable.

Output $G=\overline{J\square K_k}$ using the Cartesian product. As in [RESULTS, §3](../../followup/RESULTS.md#3-a-different-obstruction-at-independence-number-three), the maximal cliques of the product are the fibres and the copies of maximal cliques within a colour layer. All have size $k$. Strong cliques in $G$ correspond exactly to proper $k$-colourings of $J$. The fibres force one colour per vertex and the other equations require all colours on each $k$-clique.

One colouring and its cyclic shifts by $1,\ldots,k-1$ partition the choices into strong cliques. Thus the same reduction works for existence, vertex coverage and partition existence. Also mark any edge of $J$ with distinct prescribed colours at its two ends. The corresponding choices are adjacent in $G$. A palette permutation meets that prescription whenever a colouring exists, proving NP-hardness for extension even through one specified edge. These equivalences use the constructed family only.

**Robust colouring for edge coverage.** Start from [Jackson's robust three-colouring problem](https://arxiv.org/pdf/1512.03127#page=21) on graphs with each edge in exactly one triangle. Delete isolates as before. They impose no constraints in any proper prescription. Use $K_3$ for an empty remainder. No triangle tips are needed. Form $J,G$ as above. Robustness means every proper prescription on at most two vertices extends.

For the forward direction assign distinct colours to the auxiliary clique respecting any prescribed colours there, avoiding all colours prescribed on $H$. This is possible because those colours are disjoint from the prescribed auxiliary colours and there are at most two prescribed on $H$. Exactly three colours remain for $H$, including every prescribed one. Robustness completes the colouring. Conversely prescribe up to two vertices of $H$ using colours from a fixed triple. A proper pair corresponds to an edge of $G$, and smaller prescriptions can first be augmented to such a pair. From a resulting colouring of $J$, biject the three colours remaining on $H$ to the fixed triple while fixing the prescribed colours. This establishes robustness of $H$. Hence edge coverage is NP-complete for every fixed $k\ge3$, even with all maximal independent sets of size $k$.

**At most two.** The singleton and pair equations of [RESULTS, §3](../../followup/RESULTS.md#3-a-different-obstruction-at-independence-number-three) handle existence, extension and both cover problems by fixing the required coordinates as appropriate. For partition existence a complete graph works. Otherwise all maximal stable sets must be pairs. Then a partition into two cliques exists precisely if the complement is bipartite, and both blocks are automatically strong. This completes the table.

## Part D. General partition on both or either side

Write GP for general partition recognition, equivalent to asking whether every edge lies in a strong clique. Use the proposed [rank upper bound](../../followup/RESULTS.md#4-the-unrestricted-problem) twice, still within logarithmically many NP queries. For hardness we reduce GP itself, relying on [the proposed lower bound](../../followup/GATE.md). Both transformations below work independently of the complexity classification.

**Either.** Map $G$ to its disjoint union with the 3-sun, a triangle with one new tip on each edge. The sun is GP because its tip triangles are strong. Its complement is the net, a triangle with three private leaves. The stable set of leaves misses every clique through an edge of the central triangle, so the net fails GP. Both disjoint union and join are conjunctive for GP [BGM, Proposition 4.4](https://arxiv.org/pdf/1505.05683#page=5). For the converse directions, a strong clique lives in a component for a union and restricts to a strong clique on each side for a join, by the form of their maximal stable sets. Thus only the original side can pass, precisely on GP inputs.

**Both.** Form $J$ from $\overline G$ by replacing each vertex by five mutually adjacent copies and then attaching a separate tip to each resulting edge, as in [the second separation](../../extensions/COMPLEMENT.md#5-a-second-separation). This has quadratic order and can be written out in polynomial time. The tip triangles make $J$ GP. Its maximal cliques are the expanded old maximal cliques and the tip triangles.

A strong clique of $\overline J$ is a stable set meeting every maximal clique in $J$. Its old members project to a strong clique of $G$, with at most one copy per vertex. Conversely from any strong clique of $G$, take one copy per member and add exactly the tips of edges with neither end selected. This is stable in $J$ and meets every required clique. If $\overline J$ is GP, applying projection to two old copies of the ends of each edge of $G$ proves GP for $G$.

Suppose $G$ is GP. Prescribe two nonadjacent vertices of $J$. The prescribed old vertices project to a clique of size at most two in $G$. Extend that clique to a strong clique using GP, using a singleton for an isolate or any strong clique if nothing is prescribed. Keep the prescribed old copies. Each prescribed tip forbids its two old neighbors and none of them was prescribed. In each other group at most four of five copies are forbidden. Select available copies and complete by the tip rule. This meets the prescription, so $\overline J$ is GP. The construction gives hardness on complements of edge-simplicial graphs. In the sense of [BGM, p. 4](https://arxiv.org/pdf/1505.05683#page=4), each edge of $J$ belongs to a clique that is the closed neighborhood of a vertex, here the corresponding tip. Multiple maximal cliques through an edge are allowed. Four copies would fail even for a one-vertex input. The tips on disjoint edges of the old four-clique would forbid all its vertices.

## Evidence and attribution

Section numbers are local to each part. The [graph suite](../../followup/README.md) covers the constructions and selected logical implications. The [edge example](../../followup/coverage.html) illustrates the effect of a single uncovered edge. The historical entries are 12–14.

Callam Ingram directed this project. AI systems contributed substantially to the mathematical arguments, text, code and internal reviews. These are proposed results without external peer review or established publication priority. References appear alongside the arguments that use them.
