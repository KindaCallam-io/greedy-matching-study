# What is verified

## Formal statements

The Lean sources use only Std. Formulas are modeled by a function from a clause and a variable to an optional Boolean sign. Legal labels are literal labels, markers, and signed fillers belonging to absent variables.

1. [Core.lean](Core.lean) proves `Core.mainResult`. Every maximal independent set hits the three block types exactly in the coverage sense used in the paper if and only if the formula is unsatisfiable. The diagonal is included in the conflict relation to express closed-neighborhood domination.
2. [Incidence.lean](Incidence.lean) proves `Core.decision`. For any token family meeting the hypotheses of `Layout`, token conflicts agree with the source graph and every maximal matching covers all tokens if and only if the formula is unsatisfiable.
3. [Strong.lean](Strong.lean) proves `Core.graphDecision`. For any such layout and two distinct clauses with no common signed literal, every graph edge lies in a strong clique if and only if the formula is unsatisfiable.
4. [Shift.lean](Shift.lean) proves `Core.Rows.build`. Given a nonempty row set, a positive slot count, valid slot tables attaining each compatible name, and valid leftover columns, the shifted columns, pairs and special blocks satisfy `Layout`. Slot index addition in the proof enumerates the inverse of the shifts in the paper. The set of columns is unchanged. The negative control `Core.fixed_marker_fails` proves that fixing an absent coordinate at the marker throughout the side tokens violates the layout condition.
5. [Mixed.lean](Mixed.lean) proves `Mixed.onePerIndex`, `Mixed.cover` and `Mixed.productSizes`. Every maximal matching in the private-token component contains exactly one choice per set index. A perfect matching exists there exactly when the ground family admits an exact cover. Adding a constant first component on a nonempty product preserves and reflects equality of sizes.

### Connecting the finite construction to Lean

The marker and one filler slot for each of the $n-3$ absent variables supply all $b=n-2$ legal slot names in each row. For a special block indexed by $t$, name the slot in **every** row by its original slot at $t$, even when only a single filler is taken because the variable is absent. Incidence ignores that coordinate in an absent row. The stronger `Layout.choose` condition still asks for every compatible slot there. For example, in the row $(1,2,3)$ with variable 4 absent, the index of the filler pair for 4 must realize the coordinate `some 4`. A constant marker would fail.

The extra columns in `Core.Rows.build` correspond to the leftover columns in the variable parts. They always choose one whole legal slot per row. Take the image of the token occurrences under these names. Equal token terms collapse in this image, and distinct terms can also have equal incidence. Duplicating an incidence block changes neither pairwise sharing nor the condition of hitting every token. Counts and uniformity in the paper use all occurrences.

The Lean statements do not verify the Python implementation, derive the finite row tables from a CNF parser, count all token occurrences, prove that supports are distinct, or prove polynomial runtime. The complexity classifications, the disjoint-union matching correspondence, the approximation gap and the induced test rely on the arguments in [PROOF.md](../PROOF.md). The exported statements are selected lemmas, not a formalization of the full article.

## Replay

In this directory with Lean 4.36.0, check the source files in order.

```sh
export LEAN_PATH=.
lean -o Core.olean Core.lean
lean -o Incidence.olean Incidence.lean
lean -o Strong.olean Strong.lean
lean -o Shift.olean Shift.lean
lean -o Mixed.olean Mixed.lean
lean Audit.lean
```

From a release checkout, `python3 -B verification/reproduce.py --full --node --lean` runs the matching suites in a temporary copy and compares regenerated files with the manifest. It requires Python 3.10+, Node, a POSIX shell and the Lean tools below. Leave off flags for components you do not have. The default uses Python alone.

A complete formal replay with leanchecker, leanchecker-paranoid, leanexport and nanoda_bin available uses `sh check.sh`. This regenerates Proof.ndjson. With only Nanoda available, run `nanoda_bin nanoda.json` on the provided export. The [recorded replay](lean.log) includes the permitted standard Lean axioms and 763 checked declarations. These are declarations, not separate research theorems.

## Computational scope

Run `python3 -B verify.py` from the repository root. The [recorded run](tests.log) includes 902 formula tests, some overlapping. They cover every nonempty subset of the eight clauses on one triple with a fourth unused variable, every one- or two-clause subset on four variables, a duplicate clause example, seeded formulas with up to eight variables, and eighteen tests of the strong clique condition. In this original suite the 18 unsatisfiable inputs all include the eight signed clauses on the first triple. Only one of the 18 strong clique tests is unsatisfiable. Graph adjacency is generated independently from the formula. There are two small-instance enumerators. One searches the disjointness graph and the other extends directly using token masks. The larger cases are checked by comparing the graph enumerator with predictions from the full truth table.

Additional tests cover every family of up to four distinct triples on six elements, four combinations of the two DP predicates, and all 32,768 simple hypergraphs without empty edges on four labeled vertices, including isolated vertices. The induced test is compared with an independent tabulation of full-host maximal cardinalities on all restrictions. These calculations can expose coding mistakes. They provide no general complexity proof on their own.

The offline page embeds the two exported datasets. The optional command `node verification/replay-test.cjs`, run from the repository root, exercises 38 replay states, forward and reverse wraparound, and the displayed token counts using a small simulated document. It also checks the identity of every displayed token and compares the embedded data with the exported JSON. It does not require installing packages. The search logs document discovery queries and title or citation lookups. They are independent of proof verification.


## Additional adversarial suite

Run `python3 -B adversarial.py --full` from the root. The [recorded output](adversarial.log) distinguishes three groups. Counts are executions within a group, and some inputs overlap across groups.

* The independent suite reconstructs the graph using joins and token incidence masks. It branches on the first undominated vertex, partitioning possibilities by the first chosen dominator. It includes every three-clause multiset on four variables, repeated clauses, isolated ground elements, repeated triples, empty instances, and random tests with a fixed seed. It checks 6,321 formula instances, 5,010 X3C inputs and ten disjoint unions. Independent enumeration is separate from the main test algorithm. The constructors under test are shared.
* The padding tests send all 256 subsets of the signed clauses on one triple through `reduce_formula` with sparse variable IDs. The empty formula has no occurring variables. Each original satisfying assignment extends in exactly 49 ways, since each new clause allows seven assignments. The suite checks the full support and individual-edge promises.
* The optional full census tests two six-variable graphs. Start with the eight signed clauses on variables 1–3 and append $(1,2,3)$ and $(4,5,6)$. In the second graph replace the original all-negative clause with the all-positive clause. The two appended clauses are disjoint from one another, which suffices for the graph proof. This test exhausts maximal cliques of each graph through its complement and compares them to every maximal independent set. It makes no assumption that strong cliques must come from tokens.

The tests include deliberately broken variants and malformed inputs. Checking the same finite examples in several ways reduces the chance of shared implementation errors. No finite census proves a complexity classification.
