# Recognizing normal graphs and related covering properties

**Callam Ingram** · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Paper 04 · Research draft v0.3.0-draft.1 · December 2026

[PDF](paper.pdf) · [Series](../../README.md) · [Literature audit](../audit/README.md) · [AI contributions](../../CONTRIBUTIONS.md)

## Standalone note · 15 December 2026

**[Recognizing normal graphs is NP-complete](normal-graphs.pdf)** · [LaTeX source](normal-graphs.tex)

The three-page note focuses on normality. It explains the graph entropy connection, derives the five-cycle constraint from one observation about disjoint edges, and gives a cover with four independent sets. The original proof below uses five. The set containing $r$ and the unshifted colour choices can be omitted because the last set already covers those choices and the two shifted sets still cover $r$ and every $b_i$.

This gives a further proposed corollary. Deciding whether a normal cover exists with at most four independent sets is NP-complete even under the same diameter and clique number restrictions. The bound concerns the number of sets, irrespective of how many vertices each contains. The proof is self-contained. The earlier Lean checks cover the original reduction.

## Abstract

A five-cycle forces a choice in a pair of intersecting covers. We propose NP-completeness of recognizing normal graphs even on connected graphs of diameter at most four and clique number four. A separate construction translates robust colouring into weak CIS and weak triangle tests.

## Normality

A finite simple graph is **normal** in the sense of Körner if there are two families, one of cliques and one of independent sets, such that each family covers every vertex and every clique in the first family meets every set in the second. Here we use nonempty graphs. See [Boros, Gurvich and Milanič, §4 and §9](https://arxiv.org/pdf/1505.05683#page=6) and [Minimal normal graph covers](https://arxiv.org/abs/1601.01129). The problem concerns recognition from the graph alone.

**Proposed theorem.** Recognizing normal graphs is NP-complete, even on connected graphs of diameter at most four with clique number four.

## Construction

Membership follows by retaining one set of each kind for every vertex and checking the two covers and all intersections. The restrictions can also be tested in polynomial time by distances and enumeration of four- and five-element subsets.

Reduce from [three-colourability](https://doi.org/10.1016/0304-3975%2876%2990059-1). We may suppose the input $X$ is nonempty and has no four-clique. Replace an empty input by a single vertex. Replace any input containing a four-clique by a five-cycle joined to a single vertex, which requires four colours and contains no four-clique.

Create adjacent vertices $r,q$. For every vertex $i$ of $X$, add seven vertices $p_i,a_i,b_i,c_i$ and $t_{i,0},t_{i,1},t_{i,2}$. Add the following edges and no others.

* Make $p_i,a_i,b_i,c_i,r$ a cycle in that order, including the edge $rp_i$.
* Make $p_i,t_{i,0},t_{i,1},t_{i,2}$ a four-clique.
* For each edge $ij$ of $X$ and each colour $k$, join $t_{i,k}$ to $t_{j,k}$.

The graph has $7|V(X)|+2$ vertices and $11|V(X)|+3|E(X)|+1$ edges. All vertices are within two steps of $r$. A clique using choices from different indices has a single colour and projects to a clique of $X$. Any clique through $a_i,b_i,c_i$ or $r$ has size at most two. A clique through $p_i$ stays within the four-clique or is a cycle edge or singleton. This proves the promised bounds.

## Why the cycle forces a colour

Enlarge all chosen cliques to maximal cliques. This preserves both coverage and every required intersection. Fix a cycle and drop subscripts. Its five edges are maximal cliques. Each of $a,b,c$ belongs only to its two incident edges among maximal cliques. Write “selected” for membership in the clique cover.

1. The edges $pa$ and $bc$ cannot both be selected. An independent set of the second family through $r$ excludes both $p$ and $c$, so meeting those two edges would force adjacent vertices $a,b$. Likewise $ab$ and $cr$ cannot both be selected, using a set through $p$.
2. If $pa$ were selected, $bc$ would be forbidden. Covering $b,c$ would force both $ab,cr$, impossible. Thus $pa$ is absent. Covering $a$ forces $ab$, which excludes $cr$ by step 1.
3. Consequently $ab$ and $bc$ must both be selected. An independent set through $a$ must include $c$ to meet $bc$. It therefore misses $rp$, so $rp$ cannot be selected.

The only remaining maximal clique covering $p_i$ is the four-clique. An independent set through the shared vertex $r$ must meet every such clique and cannot use any $p_i$. Its one chosen colour per vertex gives a proper three-colouring of $X$.

## Why a colouring suffices

Given a proper colouring $f$, take all four-cliques, all edges $a_ib_i,b_ic_i$ and the edge $rq$. These cliques cover the vertices. Use the following five independent sets.

* Take $q$ and every $p_i,b_i$.
* For each $d=0,1,2$ take $r$, every $b_i$ and every $t_{i,(f(i)+d)\bmod 3}$.
* Take $q$, every $a_i,c_i$ and every $t_{i,f(i)}$.

The colours in each set remain proper. Each set meets each chosen clique once. The shifts cover all choice vertices, and the other sets cover the remaining vertices. Thus the constructed graph is normal exactly when $X$ is three-colourable.

## Independent checks of the argument

[Normality.lean](../../extensions/Normality.lean) proves the equivalence between a cross-intersecting pair of vertex covers in the construction and a proper three-colouring of the source. It uses arbitrary covers, without first making them maximal. The input encoding, complexity bounds, diameter and clique number remain written arguments. Run both Lean checks with `python3 -B extensions/replay.py --lean` from the repository root.

[Cycle.lean](../../extensions/Cycle.lean) checks the local implication from coverage and three incompatibilities among selected edges. The proof above derives these incompatibilities from normality. [test_normal.py](../../extensions/test_normal.py) checks all 32 local edge selections, constructs the five sets on positive examples and runs a generic cover solver on the output graphs. The solver chooses maximal cliques covering vertices. At every partial choice it tests whether each vertex still lies in some independent set hitting all chosen cliques. This pruning is sound because adding more cliques only removes possibilities. At a complete cover the witnesses themselves form the second family.

The [quick run](../../extensions/normal.log) compares the solver on 53 inputs, six of them negative. Use `--full` to reproduce the [full log](../../extensions/normal-full.log). The full run tests 1,253 inputs through seven vertices, including 420 uncolourable inputs, plus a six-vertex wheel control. The tests feed even inputs containing four-cliques directly into the construction to exercise both outcomes. Preprocessing is needed only for the bound on clique number. Neither the machine check nor the finite census proves NP-completeness on its own.

## Weakly triangle and weakly CIS

Call a maximal stable set good if each edge outside it has a common neighbor in the set. A graph is **weakly triangle** if good sets cover all nonedges, meaning both endpoints of every nonedge occur together in some good set. It is **weakly CIS** if there are families of maximal cliques covering the edges and maximal stable sets covering the nonedges with every selected clique meeting every selected stable set. These definitions are from [BGM, Definitions 3.1 and 4.2](https://arxiv.org/pdf/1505.05683#page=4). The tests are in NP by retaining one witness per required pair on each side. Weakly CIS is self-complementary and implies weakly triangle on both sides. Indeed a selected clique through an outside edge supplies a common neighbor in every selected stable set.

Use [Jackson, Theorem 5.1](https://arxiv.org/pdf/1512.03127#page=21). Deciding whether every proper prescription of at most two vertex colours extends to a proper three-colouring is NP-complete even when each edge belongs to exactly one triangle. We may add isolated vertices so the input $X$ has at least two vertices. Put $D=X\square K_3$. Its vertices are $(i,k)$, a vertex and a colour, joined for different colours at the same vertex or the same colour at adjacent vertices. All edges lie in exactly one triangle. All maximal cliques are triangles, either the three choices at one vertex or a triangle of $X$ in one layer. No third vertex can mix these two types of adjacency.

In $D$ a good stable set hits every triangle, since if it missed one then an edge of that triangle would have its unique common neighbor outside the set. Conversely a stable set hitting every triangle is maximal and good. It chooses one colour at every vertex and the assignment is proper. Every proper colouring gives such a set because each input triangle uses all three colours. Consequently the nonedges of $D$ are exactly the compatible two-vertex prescriptions, and good sets cover them precisely for robust colourability. Smaller prescriptions can be augmented to a compatible pair.

The same sets and all triangles witness weakly CIS whenever the nonedge test passes. This proves NP-hardness for weakly triangle, weakly CIS and weakly triangle on both sides. For “either” use $D+\overline D$. On a yes input both parts are weakly triangle, and every vertex in each part occurs in some nonedge because $D$ has neither isolates nor universal vertices. Their good sets therefore cover the vertices too. Taking unions of good sets gives good sets covering both internal and cross nonedges. On a no input a nonedge of $D$ with no good witness still fails in the union and in the complementary join. In the union any witness restricts to a good set of $D$, and in the join a stable set containing that pair is confined to $D$.

Here $+$ denotes disjoint union. The complement of a disjoint union is the complete join of the complements.

## Evidence and attribution

See entries 15–19. [Transfer checks](../../extensions/test_transfer.py) include an instance with twelve proper colourings and an incompatible extension requirement. [Jackson’s robust colouring theorem](https://arxiv.org/pdf/1512.03127#page=21) is used only in the second reduction.

Callam Ingram directed this project. AI systems contributed substantially to the mathematical arguments, text, code and internal reviews. These are proposed results without external peer review or established publication priority. References appear alongside the arguments that use them.
