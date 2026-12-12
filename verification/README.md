# What is verified

## Formal statements

The Lean sources use only Std. Formulas are modeled by a function from a clause and a variable to an optional Boolean sign. Legal labels are literal labels, markers, and signed fillers belonging to absent variables.

1. [Core.lean](Core.lean) proves `Core.mainResult`. Every maximal independent set hits the three block types exactly in the coverage sense used in the paper if and only if the formula is unsatisfiable. The diagonal is included in the conflict relation to express closed-neighborhood domination.
2. [Incidence.lean](Incidence.lean) proves `Core.decision`. For any token family meeting the hypotheses of `Layout`, token conflicts agree with the source graph and every maximal matching covers all tokens if and only if the formula is unsatisfiable.
3. [Strong.lean](Strong.lean) proves `Core.graphDecision`. For any such layout and two distinct clauses with no common signed literal, every graph edge lies in a strong clique if and only if the formula is unsatisfiable.

The assumptions in `Layout` are existence of each literal pair and at least one pure column, validity of column and special selections, alignment of any compatible two slots, and availability of a special block for any requested slot. For a variable absent from a row the choice of slot in a special block is ignored. A valid placeholder such as the marker suffices in that row. In the concrete layout, shifted columns give alignment and the variable parts give all special choices. Lean identifies duplicate blocks. Repeating a block changes neither conflicts nor the predicate of hitting every token. The size and uniformity count in the paper retains all token occurrences.

The Lean checks do not prove that the Python implementation is correct, that the concrete finite layout meets those hypotheses for all sizes, or that the reductions run in polynomial time. These steps are argued in [PROOF.md](../PROOF.md). The mixed-size DP reduction, approximation consequence and induced-size bound are also outside the three Lean statements.

## Replay

In this directory with Lean 4.36.0, check the source files in order.

```sh
export LEAN_PATH=.
lean -o Core.olean Core.lean
lean -o Incidence.olean Incidence.lean
lean Strong.lean
```

A complete replay with leanchecker, leanchecker-paranoid, leanexport and nanoda_bin available uses `sh check.sh`. This regenerates Proof.ndjson. With only Nanoda available, run `nanoda_bin nanoda.json` on the provided export. The [recorded replay](lean.log) includes the permitted standard Lean axioms and 626 checked declarations. These are declarations, not separate research theorems.

## Computational scope

Run `python3 -B verify.py` from the repository root. The [recorded run](tests.log) includes 902 formula tests, some overlapping. They cover every nonempty subset of the eight clauses on one triple with a fourth unused variable, every one- or two-clause subset on four variables, a duplicate clause example, seeded formulas with up to eight variables, and eighteen tests of the strong clique condition. Graph adjacency is generated independently from the formula. There are two small-instance enumerators. One searches the disjointness graph and the other extends directly using token masks. The larger cases are checked by comparing the graph enumerator with predictions from the full truth table.

Additional tests cover every family of up to four distinct triples on six elements, four combinations of the two DP predicates, and all 32,768 simple hypergraphs without empty edges on four labeled vertices, including isolated vertices. The induced test is compared with an independent tabulation of full-host maximal cardinalities on all restrictions. These calculations can expose coding mistakes. They provide no general complexity proof on their own.

The offline page embeds the two exported datasets. The optional command `node verification/replay-test.cjs`, run from the repository root, exercises 38 replay states, forward and reverse wraparound, and the displayed token counts using a small simulated document. It does not require installing packages. The search logs document discovery queries and title or citation lookups. They are independent of proof verification.
