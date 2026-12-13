# Strong clique edge covers across three graph classes

**Callam Ingram · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Research draft v0.3.0-draft.1 · [AI contributions](../CONTRIBUTIONS.md) · No external peer review · Priority unverified**

This note extends [the earlier matching draft](../PROOF.md). None of these claims has external peer review or established publication priority. All graphs are finite, simple and undirected. We take them nonempty to avoid vacuous weight conventions. A stable set is an independent set. Maximal always means maximal by inclusion.

## Proposed results

A **strong clique** hits every maximal stable set. Write **EC** for the decision problem asking whether every edge is contained in a strong clique, equivalently recognition of general partition graphs. [Hujdurović, Milanič and Ries, Table 1 and §7](https://arxiv.org/pdf/1808.08817#page=19) specifically leave EC open for weakly chordal graphs and general graphs.

| Inputs | Proposed classification |
| --- | --- |
| Weakly chordal graphs | EC is coNP-complete |
| Perfect graphs | EC is coNP-complete |
| Graphs with independence number exactly three, even when all maximal stable sets have size three | EC is NP-complete |
| General graphs | EC belongs to $\Theta_2^P$ by §4. The [companion proof](GATE.md) proposes completeness |

There is a further consequence for recognizing graphs satisfying the triangle condition, equistable graphs and strongly equistable graphs. All three problems are coNP-complete even on weakly chordal graphs. These statements concern recognition from an explicit graph. In particular no weight vector is supplied. All hardness claims use polynomial many-one reductions.

## 1. A weakly chordal reduction

**Structural lemma.** The graph in [§2.1 of the matching draft](../PROOF.md#21-the-conflict-graph-comes-from-earlier-work), adapted from [Tao, Yang and Zang (5)–(8)](https://arxiv.org/pdf/2608.11289#page=3), is weakly chordal. The argument uses only the following properties.

* Literal vertices induce disjoint pairs. Each row consists of slots, each a singleton marker or a pair of adjacent fillers. Within a row there are no edges between slots. Different rows are completely joined.
* Into a fixed row a literal sees all, none, or just its one signed filler. For opposite literals the alternatives are all and none, or the two single fillers of one slot.

Thus the row subgraph has no induced path on four vertices. Indeed, a path using different rows would have the endpoints of every nonedge in one row. In a four-vertex path the nonedges connect all four vertices, but a single row is a union of cliques. This also rules out an induced four-vertex path in the complement of the row subgraph, since that path is self-complementary.

**No induced cycle of length at least five in the graph.** Suppose there is such a cycle. It has at least two literal vertices, since removing a sole literal leaves an induced path on at least four row vertices. A cycle made entirely of literals is impossible. Two consecutive literals would be opposites. Their other cycle neighbors are row vertices, nonadjacent to each other and hence in one row. They see the two different signs, each missing the other. This requires the two fillers of a single slot, which are adjacent. Consequently literals are separated by nonempty runs of row vertices.

There are at least two runs. Vertices in different runs are nonadjacent, so all row vertices lie in one row. Each literal sees its two distinct row neighbors and must therefore see the entire row. Inducedness forces exactly two row vertices. Separated literals then give a cycle of length at most four, a contradiction.

**No induced cycle of length at least five in the complement.** A five-cycle is self-complementary, so let the length be at least six. Literal vertices induce a complete multipartite graph with parts of size two. Four of them would induce minimum degree at least two, impossible on a proper subset of a chordless cycle. A cycle entirely of literals also has too many chords. Three literals must induce a path of length two and hence occur consecutively. There must be at least two literals by the same four-vertex path argument above.

If all literals are consecutive, the remaining run has at least three vertices in one row. An end literal of the literal run sees exactly one of these vertices. But in the complement a literal sees none, all, or all but one vertex of a row. Thus the only possibility is two separated literals. They are opposite signs. Each of the two row runs must have an attachment to both signs and each sign sees exactly one vertex per run. No run can have length at least three. In a run of length two the two attachments would have to be the opposite fillers of one slot, nonadjacent in the complement. This too is impossible. Both runs would have length one. This completes the lemma.

**Hardness.** Use the padded formula in [§2](../PROOF.md#2-main-theorem) of the matching draft. This is a reduction from UNSAT for clauses with three distinct variables. For an unsatisfiable formula, every maximal stable set hits every token block by the uniform partite realization. Those blocks are cliques covering all edges. For a satisfiable formula, take the maximal stable set of true literals and the edge of the two fresh clause markers. Neither marker belongs to this set, and no member is adjacent to both. This refutes even the **triangle condition**, which asks for such a common neighbor for every edge disjoint from a maximal stable set. In particular, no strong clique covers this edge. We have coNP-hardness on weakly chordal graphs, hence also on perfect graphs.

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

Combining this upper bound with [the rejecting-path construction](GATE.md#6-from-the-disjunction-to-the-exact-bound) gives the proposed $\Theta_2^P$-completeness result.

## 5. Three recognition consequences

The triangle condition here is exactly the one in [Kloks, Lee, Liu and Müller, §5, Conjecture 1 (2003)](https://doi.org/10.1007/978-3-540-39890-5_24). [A short note with a direct proof](TRIANGLE.md) explains how the padded construction addresses this conjecture. Priority has not been established.

By [Boros, Gurvich and Milanič, Theorems 2.1, 2.2 and 3.2](https://arxiv.org/pdf/1505.05683#page=3), general partition graphs are strongly equistable, strongly equistable graphs are equistable, and equistable graphs satisfy the triangle condition. The two sides of §1 therefore separate all three intermediate decision problems. Each is coNP-hard on weakly chordal graphs. A maximal stable set and an offending edge directly certify failure of the triangle condition.

For the two weight problems let $W$ consist of **strictly positive** real weights $w$ solving $w(S)=1$ for all maximal stable sets. Equistability asks that one such weighting avoid $w(T)=1$ simultaneously for all other nonempty vertex subsets $T$. Strong equistability asks that for each such $T$ and each real $\gamma\le1$, some such weighting avoid $w(T)=\gamma$. With a nonempty vertex set, $W$ empty precludes both properties. Indeed if there are no other nonempty subsets the graph is a singleton and $W$ is nonempty.

If $W$ is nonempty, equistability fails exactly when one such $T$ has weight identically one on $W$. A finite union of proper affine hyperplanes cannot cover the nonempty relatively open region $W$ in its affine solution space. Strong equistability fails exactly when some such $T$ has constant weight at most one on $W$, by its quantifiers.

For a negative certificate guess at most $n+1$ augmented rows from actual maximal stable sets. Use rational linear programming to test strict positivity by imposing $w_i\ge t$, $0\le t\le1$ and maximizing $t$, treating infeasibility or optimum zero as failure. If no positive solution exists even for this sublist, accept. Otherwise guess a nonempty $T$ that is not a maximal stable set and test whether its linear form is constant on the affine solutions of the guessed equations, and whether the constant equals one or is at most one as applicable. Gaussian elimination suffices. Positivity is relatively open, so constancy on the positive solutions is equivalent to constancy on the affine space. Any obstruction on a sublist survives all remaining equations, and taking a basis of the full augmented rows ensures completeness. No real constant needs to be guessed. Both recognition problems are therefore in coNP even on general graphs.

The same recognition statements hold with a nonnegative convention. An equistable vector cannot have a zero coordinate, since deleting that vertex from a maximal stable set containing it would preserve the sum. For strong equistability each coordinate can be made positive by the singleton test at $\gamma=0$, or is forced to one if its singleton is maximal. Average those witnesses to obtain a positive vector. A small perturbation of any avoiding witness towards that average preserves the required inequality and gives positivity.

The weight arguments concern existence of a suitable weighting. [Milanič and collaborators' earlier cost verification result](https://doi.org/10.1007/s10479-010-0720-3) concerns a given weighting.

## 6. Why the unrestricted linear test fails

**One edge.** Join $K_2$ completely to $C_5$. For the edge on the two universal vertices, give the endpoints value one and the other five vertices value $1/2$. This satisfies (1). A strong clique would require a zero-one vector summing to one on each nonedge pair of the cycle. That would two-colour a five-cycle.

**All edges.** The following stronger obstruction was contributed by the independent GPT-6.3 Astra review. Replace each vertex of a five-cycle by five independent vertices, joining consecutive groups completely, obtaining $F$. Let $G$ be the complement of its line graph. The maximal stable sets of $G$ are the 25 full stars of $F$, since a pairwise intersecting edge family of size at least two in a triangle-free graph lies in a star, and all degrees are ten. A strong clique in $G$ would be a perfect matching of the odd-order graph $F$. There is none.

Nevertheless (1) is feasible for **every** edge of $G$. Its endpoints are two disjoint edges of $F$. Give each value one and every other edge incident with either of them value zero. With subscripts modulo five let $q_i$ be the number of prescribed edges between groups $i$ and $i+1$. Then $s_i=5-q_{i-1}-q_i$ vertices of group $i$ remain untouched. On each remaining edge between groups $i$ and $i+1$ put weight

$$\frac{5/2-q_i}{s_i s_{i+1}}.$$

These are positive since $q_i\le2$ and $s_i\ge3$. At any untouched vertex the sum of contributions from the two adjacent groups is $(5-q_{i-1}-q_i)/s_i=1$. Each star equation holds. This graph has 125 vertices and 6,625 edges. It invalidates the proposed unrestricted test even if one solves (1) separately for every edge.

## 7. An exact classification for two related problems

**Proposed theorem.** On unrestricted graphs, deciding whether there is a strong clique is $\Theta_2^P$-complete. So is deciding whether **one specified edge** lies in a strong clique. The latter is also a special case of Strong Clique Extension. EC requires a covering family for all edges. [Its separate proof](GATE.md) uses a different construction.

**Upper bound.** In the last NP query of §4, guess one clique, requiring any specified vertices to belong to it. The basis argument is unchanged. It also works for an arbitrary specified clique.

**NP-hardness of existence.** Reduce from ordinary 3-colourability. For a nonempty source graph $H$ containing a four-clique return the fixed negative instance $C_5$. Otherwise add one new degree-two vertex for each edge not already in a triangle, adjacent just to its endpoints. A proper three-colouring extends to every new vertex, and restriction gives the reverse implication. The new graph has no four-clique and every edge is in a triangle. This is sufficient for the maximal-clique classification of §3, since uniqueness of the triangle was used there only to exclude a four-clique. Thus its three-colour construction has a strong clique precisely for a three-colourable source. An empty input can be mapped to a fixed yes instance.

**coNP-hardness of existence.** This direction also follows from the UNSAT orientation in [Hujdurović, Milanič and Ries, Theorem 3.4](https://arxiv.org/pdf/1808.08817#page=8). For clarity, here is a variant using five-cycles on unrestricted graphs. Start with a padded formula as in §1. Make the clause vertices a clique $C$, the literals a disjoint matching of opposite pairs, and join each clause to its three literals. For each literal attach a fresh induced five-cycle sharing only that literal with the graph so far. Each attachment adds four private vertices and five edges, with no other adjacencies.

A clique is missed by some maximal stable set precisely when a stable set outside the clique dominates it. One can extend any such set greedily. Only maximal cliques can be strong. Every new cycle edge is missed by a stable set dominating its ends within that five-cycle. An opposite literal pair is dominated by taking one private cycle neighbor of each. A maximal mixed clique contains one literal and some clauses containing it. Take its private cycle neighbor and a clause missing the variable, guaranteed by padding. These are independent outside the clique and dominate it. No two literals of the same pair occur together in a clause. Finally $C$ is maximal because every variable misses some clause. A stable set outside $C$ can dominate $C$ precisely by a consistent selection of literals meeting all clauses. This is equivalent to satisfiability. Thus a strong clique exists precisely on UNSAT inputs.

**Combining the two directions.** For nonempty graphs, strong clique existence acts as OR on disjoint union and AND on complete join. In a union the clique lies in one summand and maximal stable sets combine across all summands. In a join the maximal stable sets are exactly those of individual summands, and cliques combine across them.

Take any deterministic polynomial-time machine using at most $O(\log n)$ adaptive queries to a fixed NP language. Unroll its binary answer tree. It has polynomially many nodes, since the query bound holds on all simulated branches, treating attempts to exceed the time or query bounds as rejecting leaves. A limit of $c\log_2(n+2)$ queries yields at most $(n+2)^c$ leaves. For each accepting path take the conjunction of the assertions that its simulated yes answers are correct and its simulated no answers are correct. Each is an NP or coNP test on the query string determined by the path. Use the corresponding many-one reduction above for each test and combine them by complete join. Combine all accepting paths by disjoint union. Use $K_1$ for the empty conjunction and $C_5$ for the empty disjunction. The output has polynomial size, and an accepting path with all answers correct exists exactly when the machine accepts. This proves $\Theta_2^P$-hardness of strong clique existence without requiring a promise on the source answers.

**One specified edge.** Completely join the input to a fresh $K_2$ and mark its edge. A strong clique must contain both new universal vertices, since each forms a maximal stable singleton. Its restriction to the original nonempty graph must hit every old maximal stable set. Conversely adjoining the universal pair to any old strong clique works. This proves the specified-edge claim even for two universal endpoints, and completeness for Strong Clique Extension.

**Why EC needs a separate construction.** EC acts as AND on disjoint union. Replacing the last disjunction in this proof by disjoint union for EC would reverse its required behavior. This composition by itself only classifies existence and extension. [GATE.md](GATE.md) uses rejecting transcripts and a different disjunction.
