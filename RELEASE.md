# Greedy Matchings and Strong Cliques

**Callam Ingram · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · v0.3.0-draft.1 · AI-assisted research draft**

This edition organizes the [research](README.md) as five manuscripts and a guided offline tour. The [previous combined manuscript](output/pdf/greedy-matchings-and-strong-cliques.pdf) is preserved as a historical snapshot of v0.2.0-draft.1. Its review status, evidence and presentation predate the revisions.

## Changes for reviewers

- The [literature audit](papers/audit/README.md) compares 18 classifications to prior work. It identifies a direct deduction from published CIS hardness and an unresolved fixed-edge record.
- The [guide](explore.html) shows how a greedy choice changes the outcome and why a five-cycle forces a colour. It indexes all 19 historical entries.
- The complement tests now check an explicit positive weighting, all forced values on the seed and the exact half-weight certificate. The proofs explain connectivity after deletion, define edge simpliciality and include the seed obstruction.
- The transfer suite adds a negative control for the disjoint union and complementary join. The normality suite includes the [Lean reduction](extensions/Normality.lean) from the internal review alongside the local cycle implication.

## Scope

Two additional AI reviews covered the applications at 774bdfd. They identified wording and evidence issues. The assembled manuscripts have no external peer review. A reader assessing novelty should check the unresolved source in the audit before attributing priority. See [AI involvement](CONTRIBUTIONS.md) and the [replay instructions](README.md#reproduce-the-checks).
