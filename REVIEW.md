# Adversarial review of the research draft

**Internal AI-assisted review · 12 December 2026 · No external peer review**

The baseline was [commit f9d981f](https://github.com/KindaCallam-io/greedy-matching-study/commit/f9d981fb2904fc51d435c22ded9112b26a169241). Separate reviewers received isolated snapshots. The review below distinguishes failures of stronger statements from counterexamples to the proposed results. The changes and new checks belong to this revision.

Two independent AI reviewers, GPT-6.3 Astra and Claude Fable, reported no counterexample to the three stated theorems in the baseline. Both identified the same error in the description of the formal layout. Fable also identified the need to distinguish the explicit input from Caro, Sebő and Tarsi’s Theorem 2.4 and the supplied representation from graph recognition. The revised paper and literature notes address both distinctions.

Fable reported reconstructing the incidence construction directly from the paper for 465 formulas, including 13 unsatisfiable instances with varied cores, and separately testing strong cliques on 400 random inputs. Those counts are reviewer reports. The replay instructions below cover the bundled suites only.

## What failed

1. **The old explanation of the Lean layout was wrong.** In the row $(1,2,3)$ with variable 4 absent, the old note suggested fixing an ignored coordinate at the marker. But `Layout.choose` requires a token whose coordinate names the filler pair for 4. [Shift.lean](verification/Shift.lean) proves the obstruction in `Core.fixed_marker_fails`. The corrected naming uses the original slot at index $t$ in every row for both signs. It changes no incidence. `Core.Rows.build` proves the layout properties under explicit slot-table assumptions.
2. **The individual-edge promise can fail without preprocessing.** The one-clause input `construct(4, [(1,2,3)])` has two perfect matchings and neither contains any of the three positive clause literals. The hardness proof uses two fresh clauses. The new `reduce_formula` performs this step and compresses sparse variable IDs. The test checks the unpadded failure and the padded promise.
3. **Some malformed inputs passed validation.** Python negative indices could refer to edges from the end of the list and fractional ground IDs could falsely appear to cover a missing token. The code now checks integer types and bounds. [Regression controls](adversarial.py) exercise these cases.

## Challenges to each proposed result

### 1. Every maximal matching is perfect

Can a maximal independent set skip a variable? In a chosen row at most one filler of an absent variable can be selected. At least one corresponding literal remains available. For a present variable only the falsifying sign survives. With no row, the literal pairs force an assignment, and maximality rules out a false clause. This yields sizes $n$ and $2n-2$ with exact counts as in [Lemma 1](PROOF.md#21-the-conflict-graph-comes-from-earlier-work).

Could two labels merge or create an unintended conflict? The shifted columns align and separate slots across rows. The variable parts separate signs, and a special block receives at most one slot per row. The audit compares the incidence graph with a graph built using joins. The extra promise applies to the padded outputs on both sides of the reduction. The rank grows with the input.

### 2. General partition graph recognition

An uncovered token block would not by itself rule out another strong clique through the same graph edge. The two disjoint-clause markers prevent that escape. No literal sees both markers. A satisfying assignment is therefore missed by **every** clique through their edge. For unsatisfiable formulas, perfect matchings hit every token block and the blocks cover the graph edges. The conclusion is coNP-hardness only.

The independent census explored all maximal cliques of two six-variable graphs, including cliques not represented by tokens. It checked each for intersection with all maximal independent sets, stopping a clique test as soon as a disjoint set was found.

| Formula | Maximal independent sets | Maximal cliques | All edges in strong cliques? |
| --- | ---: | ---: | --- |
| Unsatisfiable | 80 | 1,052,437 | Yes |
| Satisfiable | 87 | 1,061,077 | No |

### 3. Existence of a perfect matching and equality of maximal sizes

Removing the private singleton edges can break the constant-size property. With those edges present, each triple index contributes exactly one choice. Repeated triples remain distinct via private vertices. Isolated ground elements survive and prevent exact coverage. On disjoint union with the uniform component, the possible sizes are $h+2n-2$ and, precisely when satisfiable, $h+n$. A perfect matching exists exactly when the X3C input has an exact cover. The construction permits containment among edges. DP-completeness does not follow from hardness of the two conjuncts alone. [Section 4](PROOF.md#4-mixed-edge-sizes) gives the joint reduction.

## How to reproduce

The [verification guide](verification/README.md) separates the mathematical arguments, finite tests, abstract Lean statements and assumptions. See the [original suite](verification/tests.log), [independent suite and census](verification/adversarial.log), and [kernel replay](verification/lean.log). The independent suite adapts the GPT-6.3 Astra referee's enumeration code. The constructors are shared. Several suites reuse examples, so their counts should not be summed as distinct inputs.

The literature and novelty limits are documented in [LITERATURE.md](LITERATURE.md). Earlier work supplies the conflict graph and the hereditary structure argument. No priority claim is made.
