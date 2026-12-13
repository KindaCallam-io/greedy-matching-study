# Equistability on both sides of complementation

**Callam Ingram** · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Paper 05 · Research draft v0.3.0-draft.1 · December 2026

[PDF](paper.pdf) · [Series](../../README.md) · [Literature audit](../audit/README.md) · [AI contributions](../../CONTRIBUTIONS.md)

## Abstract

We give a 270-vertex graph and its complement, both strongly equistable, for which the complement has no strong clique. A disjoint union gives failure of general partition on both sides. A second construction on 960 vertices separates two-sided equistability from two-sided strong equistability.

**Proposed answer to a published question.** [Boros, Gurvich and Milanič (BGM), §9, p. 24](https://arxiv.org/pdf/1505.05683#page=24) ask if a graph and its complement must both be general partition graphs when both are equistable. We propose a negative answer even when **both are strongly equistable**. The example has 270 vertices. Two separately prompted AI reviewers checked an earlier version. We make no claim of minimal order or priority.

## 1. Definitions and attribution

All graphs here are nonempty, finite and simple. A stable set is an independent set. A normalized weighting is strictly positive and gives each maximal stable set total one. A graph is **equistable** if some normalized weighting gives total one only to maximal stable sets. It is **strongly equistable** if, for every nonempty subset $T$ that is not a maximal stable set and every real $g\le1$, some normalized weighting has sum on $T$ different from $g$. The weighting may depend on $T,g$. Strong equistability implies equistability by avoiding finitely many proper hyperplanes in the relatively open positive solution space. See [BGM, §§2–4](https://arxiv.org/pdf/1505.05683#page=3).

A **strong clique** meets every maximal stable set. A graph is **general partition** (GP) exactly when every edge lies in a strong clique. GP implies strong equistability. Indeed every vertex lies in a strong clique, including an isolated vertex in its singleton. The indicator of a strong clique sums to one on every maximal stable set. Averaging a covering family gives positive weights. If $T$ contains an edge, the indicator of a strong clique through that edge gives at least two on $T$. If $T$ is stable but not maximal, any normalized positive weighting gives it less than one. For $g<1$ in this latter case, use a strong clique through a member of $T$, giving one. Mixing a sufficiently small fraction of the positive average into an indicator preserves the required inequality.

Milanič and Trotignon already refuted the unrestricted implications from equistability to general partition and to strong equistability. Here the extra assumption concerns the complement as well. The odd-order matching obstruction comes from [Milanič and Trotignon, §4](https://arxiv.org/pdf/1407.1670#page=9). Attaching a triangle to each edge occurs in [BGM, §7.15](https://arxiv.org/pdf/1505.05683#page=17). A related five-cycle enlargement appears in [the fractional example](../../followup/RESULTS.md#6-why-the-unrestricted-linear-test-fails). The question here is whether the new triangle vertices preserve the required weighting property in the complement.

## 2. The graph

Construct $F$ from a five-cycle by replacing each vertex by three independent vertices and joining consecutive groups completely. It is triangle-free and 6-regular, with 15 vertices and 45 edges. Let $L$ be its line graph, in which two edges of $F$ are adjacent when they share an endpoint. Form $H$ from $L$ by adjoining a distinct new vertex $z_{ef}$ for each edge $ef$ of $L$, adjacent to just $e$ and $f$. Call these new vertices tips.

The maximal cliques of $H$ are precisely the 15 old stars of size six and the 225 new triangles. In a triangle-free graph, any pairwise intersecting family of at least two edges has a common endpoint. A full star persists since no tip sees all six vertices. Any maximal clique containing a tip is its triangle. Each old edge belongs to one star, so $H$ has $45+15\binom62=270$ vertices and $3\cdot225=675$ edges.

Every tip triangle is a strong clique in $H$. A maximal stable set disjoint from it could add its tip. These triangles cover every edge, so $H$ is GP. In $\overline H$ a strong clique would be a stable set in $H$ meeting every star. Its old vertices alone would be a perfect matching of $F$, impossible on 15 vertices. Hence $\overline H$ has no strong clique, and it has edges, for instance between distinct tips. It fails GP.

## 3. A support bound

Let $A$ be the unsigned vertex-edge incidence matrix of $F$. A nonzero vector in its real row space supported on at most six edges must be a multiple of a single star indicator.

To see this, write its entry on $uv$ as $y_u+y_v$ and delete its support. On remaining edges, the signs of the vertex values alternate. At least one odd cycle survives. Choosing one vertex per group gives $3^5$ distinct five-cycles and each edge belongs to $3^3$ of them. Six edges cannot hit them all. A connected component containing an odd cycle has all $y$ values zero.

A cut whose smaller side has size $2\le t\le7$ has at least $6t-2\lfloor t^2/4\rfloor\ge10$ edges. Indeed the induced subgraph is triangle-free, so each edge has endpoint degree sum at most $t$ within it. Summing and applying Cauchy–Schwarz gives at most $t^2/4$ induced edges. Thus deleting at most six edges can only disconnect $F$ by isolating one vertex. Isolation uses all six deletions. The remaining graph is connected because every group still contains a vertex and consecutive groups remain completely joined. It contains the surviving odd cycle. Only the isolated vertex may now have a nonzero value. This proves the bound.

## 4. Weights in the complement

The maximal stable sets of $\overline H$ are the maximal cliques of $H$. Take any solution near the constant $x_e=1/6$ of $Ax=\mathbf 1$ and assign

$$w_e=x_e,\qquad w_{z_{ef}}=1-x_e-x_f.$$

These weights are normalized and positive in a relatively open neighborhood of that solution. The uniform starting point gives each tip weight $2/3$. It alone is insufficient for equistability because any six old vertices have weight one there.

Suppose a nonempty subset has constant weight $g\le1$ throughout this neighborhood. Its linear part as a function of $x$ annihilates $\ker A$ by small perturbations in both directions, so its coefficient vector lies in the row space of $A$. At the starting point there can be at most one tip.

* With no tip, the set has at most six old vertices. The support bound implies its indicator is a star, a maximal stable set of the complement.
* With one tip $z_{ef}$, the set contains at most two old vertices, say the set $U$. The linear part is $\mathbf 1_U-\mathbf 1_{\{e,f\}}$, supported on at most four edges. It must vanish. Thus $U=\{e,f\}$ and the set is exactly the tip triangle.

This proves strong equistability of $\overline H$. Together with §2 it separates the classes in [BGM, §7.9](https://arxiv.org/pdf/1505.05683#page=14). The proof requires no complexity-class assumption.

**Neither side GP.** The disjoint union $H+\overline H$ and its complement are strongly equistable and both fail GP. For GP, a strong clique on a disjoint union is a strong clique of a component. On a complete join, it is exactly a union of a strong clique from each side. For strong equistability on a disjoint union, combine two normalized weightings with coefficients $t,1-t$ for $0<t<1$. A subset of constant value $g\le1$ across all these choices must have both restrictions of constant value $g$. Neither restriction can be empty since the whole subset is nonempty and weights are positive. Both must be maximal stable sets. On a join, simply concatenate the two weightings. If a sum is constant at most one over independent choices, each nonempty restriction is constant at most one and is therefore maximal stable of weight one. Exactly one side can contribute. This addresses the union question in [BGM, §7.12](https://arxiv.org/pdf/1505.05683#page=16).

## 5. A second separation

We can also separate equistability on both sides from strong equistability on both sides, as asked in BGM §7.12. Start with any equistable graph $G$ which is not strongly equistable. Replace each vertex of $\overline G$ by a clique of five copies, keeping all cross adjacencies, and then attach one tip per edge of this enlarged graph as in §2. Denote the result by $J$.

Again $J$ is GP. The maximal cliques of $J$ are the expanded maximal cliques of $\overline G$ and the tip triangles. Each old maximal clique now has size at least five. Split a fixed equistable weight of $G$ positively among the five copies in each group, near equal shares. Each original weight is at most one, so arrange all shares below $1/4$. Assign tip weights by the formula in §4. Every tip then weighs more than $1/2$.

A subset with identically unit weight over the relatively open set of such splits has at most one tip. With none, it consists of full groups because each group's coefficients must be constant under independent redistributions. The original weighting forces the selected groups to represent a maximal stable set of $G$. With tip $z_{ef}$, the coefficients on old copies are again $\mathbf 1_U-\mathbf 1_{\{e,f\}}$, constant within each group. Groups meeting $\{e,f\}$ have both endpoint and nonendpoint coordinates, hence their only possible constant is zero. The other groups contribute nonnegatively, and their total must vanish. Thus only the tip triangle remains. Avoiding all other unit hyperplanes simultaneously proves equistability of $\overline J$.

If $\overline J$ were strongly equistable, summing the weights on each five-copy group would witness strong equistability of $G$. Indeed each expanded maximal stable set of $G$ is a maximal stable set of $\overline J$, and each expanded nonempty nonmaximal set remains outside that family. This contradicts the seed assumption.

For a concrete 960-vertex example take $G$ to be the complement of the line graph of [Milanič and Trotignon's Figure 2, Proposition 2 and Corollary 1](https://arxiv.org/pdf/1407.1670#page=9). Their graph has the cycle $1,\ldots,9,1$ and chords $16,25,37,49,58$. Its line graph has 14 vertices and 30 edges, yielding $70+14\binom52+25\cdot30=960$ vertices. Their two-edge set $19,37$ always weighs $1/2$. To see this directly, alternate signs starting with $+1$ on the nine star equations in vertex order. The right side is one. Only edges $19$ and $37$ have two positive ends, and every other edge has opposite signs. Thus twice the pair weight is one.

The [seed certificate](../../extensions/SEED.md) explains why the 14-vertex example alone fails the two-sided requirement. For a separate result about equistability and weak CIS see [He, Theorems 1–3](https://doi.org/10.5281/zenodo.25067310). He studies substitution and an implication on one graph. Here we impose equistability simultaneously on the graph and its complement.

## 6. Verification

[graph270.json](../../extensions/graph270.json) lists the undirected edges of $H$ once with vertices numbered from zero. IDs 0–44 represent the lexicographically ordered edges of $F$, whose consecutive groups are $0,1,2$ through $12,13,14$. [test_complement.py](../../extensions/test_complement.py) checks all 16,384 bipartitions up to exchanging sides, the largest matching, the maximal cliques and their equations at the starting weighting. For the second seed it checks all nonempty subsets against a basis of the star-preserving perturbations. Each chord gives one alternating even-cycle perturbation, independent by its chord coordinate. These span because the odd nine-cycle alone gives full row rank. For a subset annihilating the kernel, compute its forced weight at the solution giving each cycle edge half and each chord zero. The test also checks every nonempty subset at a strictly positive rational weighting and verifies the signed star identity. The [log](../../extensions/complement.log) records these finite checks. The general perturbation argument is mathematical, not a report of enumerating all subsets of a 270-vertex graph.

## Why the 14-vertex seed does not suffice

The maximal stable sets of the line graph of the seed are the maximal matchings of the underlying nine-vertex graph. There are 42. Their incidence matrix has rational rank 14. Appending the column of ones increases rank to 15. Thus the equations assigning every maximal stable set total weight one are inconsistent even for signed real weights.

An exact certificate uses the following matching rows and coefficients. Each indicated matching is maximal. The linear combination is zero in every edge coordinate, while the coefficients sum to one.

| Matching edges | Coefficient |
|---|---:|
| 12, 34, 56, 78 | −2 |
| 12, 34, 67, 89 | 1 |
| 12, 37, 45, 89 | −1 |
| 12, 37, 49, 56 | 1 |
| 12, 37, 49, 58 | −1 |
| 12, 37, 56, 89 | 1 |
| 12, 45, 67, 89 | −2 |
| 12, 45, 78 | 3 |
| 16, 23, 45, 78 | −1 |
| 16, 34, 58 | 1 |
| 23, 45, 67, 89 | 1 |

For example, 91 denotes the edge joining 9 and 1. To check maximality, verify that each unused edge touches a displayed edge of the row. Multiplying the proposed normalization equations by the displayed coefficients and adding would yield zero equal to one. This observation arose in the internal AI review.

## Evidence and attribution

These are structural statements outside the nineteen recognition entries. [Graph data](../../extensions/graph270.json) and [exact checks](../../extensions/test_complement.py) accompany the proof. The 14-vertex seed comes from Milanič and Trotignon.

Callam Ingram directed this project. AI systems contributed substantially to the mathematical arguments, text, code and internal reviews. These are proposed results without external peer review or established publication priority. References appear alongside the arguments that use them.
