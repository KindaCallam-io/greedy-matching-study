# Greedy Matchings and Strong Cliques

**Callam Ingram · v0.2.0-draft.1 · Research draft for comment**

This edition brings the original matching manuscript together with the strong clique study, two offline demonstrations and a new exploratory appendix. It includes proofs, executable examples, recorded test results, selected Lean proofs and proof exports. [Read the manuscript](output/pdf/greedy-matchings-and-strong-cliques.pdf) or [browse the study](README.md).

## Changes since v0.1.0-draft.1

* The graph study proposes an exact general complexity bound for Strong Clique Edge Cover and a classification across six related problems.
* A short triangle-condition argument addresses a conjecture of Kloks, Lee, Liu and Müller. It adapts work of Tao, Yang and Zang.
* New, separately labelled arguments address normal graph recognition and equistability under complementation. The latter includes an explicit 270-vertex graph. A table connects the proposed results to questions catalogued by Boros, Gurvich and Milanič.
* The repository now includes a citation file, [contribution statement](CONTRIBUTIONS.md), independent test implementations and reproduction instructions.

## Review requested

AI systems produced substantial mathematical, programming and editorial work under Callam Ingram's direction. The two internal AI reviews covered earlier snapshots. The new appendix has not had a separate referee review. No external peer review or priority is claimed.

Particularly useful checks include the pair cases in the [coverage construction](followup/GATE.md), the [five-cycle argument](extensions/NORMAL.md), and the [support bound and perturbation proof](extensions/COMPLEMENT.md). Reports of earlier equivalent proofs are welcome.

To reproduce the results, extract the archive and follow the [commands in the README](README.md#reproduce-the-checks). The [manifest](SHA256SUMS) records a SHA-256 digest for each distributed file except itself. The optional full census takes longer than the default run.
