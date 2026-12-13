# A candidate exact bound for Strong Clique Edge Cover

**Callam Ingram · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Research draft v0.3.0-draft.1 · [AI contributions](../CONTRIBUTIONS.md) · No external peer review · Priority unverified**

**Claim.** General Partition Graph Recognition, also called Strong Clique Edge Cover (EC), is $\Theta_2^P$-complete under polynomial many-one reductions. This argument aims to close the gap in [the first note, §4](RESULTS.md#4-the-unrestricted-problem). The upper bound there uses the rank of augmented maximal stable set equations. Here we give a proposed lower bound.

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

We use the ordinary three-colouring construction of [§7](RESULTS.md#7-an-exact-classification-for-two-related-problems). Produce a nonempty graph $D$ with all maximal cliques triangles such that $D$ has a transversal exactly when $A$ is three-colourable. If $A$ has a four-clique, first replace it by a fixed four-clique-free non-three-colourable graph, for instance $K_1$ completely joined to $C_5$ on six vertices in total. An empty graph can be replaced by a singleton. Add a fresh triangle tip on each edge not already in a triangle. Then take the Cartesian product with $K_3$. Its maximal cliques are the colour fibres and single-colour copies of triangles. A transversal chooses exactly one colour per vertex, respects edges, and hits each triangle in every colour. Conversely every proper colouring does so. All these triangles can be listed explicitly. The six-vertex replacement has no four-clique and its universal vertex would force the odd rim to use only two colours.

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

For the upper bound use [the rank algorithm](RESULTS.md#4-the-unrestricted-problem), with one clique through each vertex. For the lower bound repeat §§1–4 with just **one** global control $u$. For each maximal triangle of $D_x$ use two alternatives controlled by $u,x$, respectively. This gives five-cliques in place of the six-cliques. The small triangles and the rule for completing their private vertices stay the same. The maximal-clique proof still applies, since each alternative has its own control within its five-clique and no control sees a second member of it.

A transversal containing $u$ exists precisely when $A$ is three-colourable or $B$ is unsatisfiable. Indeed, with $u$ chosen, both controls of a selected plain label are on, so that copy requires a colouring. A satisfying assignment forces selection of some plain label. Conversely, use a colouring in every copy, or select just the full rows in the base and use the plain alternatives everywhere.

Every other single vertex can be prescribed with $u$ off. For a base vertex choose a partition through it. For a prescription in a copy choose a base partition avoiding its plain control. In that copy both controls are off. Select just the prescribed original if there is one, or respect the prescribed alternative if there is one. Any unhit five-clique still has an alternative since a prescribed private vertex blocks at most one. In all untouched copies the $u$-alternative is available. Complete the private vertices. This proves the one-vertex assertion, including the case of a private prescription.

Disjoint union is conjunctive for vertex coverage, by the same characterization of componentwise maximal stable sets. Apply §6 with the vertex construction. At most one vertex remains uncovered in the union. The union contains a strong clique, since the graphs have covered base vertices and the empty union convention uses $K_1$. Adding a universal vertex thus preserves every old vertex's status and covers the new one.

## 9. Verification boundary

[gate.py](gate.py) constructs $H$ for both variants. [test_gate.py](test_gate.py) computes maximal cliques of the entire graph and solves the resulting exact-one constraints. It tests all unordered pairs for the edge version and all vertices for the vertex version, including the auxiliary vertices. Identical copies are checked for equality of their equations before reusing computations. The answers for pairs across copies are grouped by exact feasibility under each control assignment. The [test log](gate.log) gives four small input pairs and a separate finite test of the transcript logic. See [the replay guide](README.md) for details. The complexity bounds and the general construction require the mathematical arguments above.
