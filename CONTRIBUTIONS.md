# Authorship, AI use and prior work

**Callam Ingram · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Greedy Matchings and Strong Cliques · v0.3.0-draft.1**

## Who did what

**Callam Ingram** initiated and directed the investigation, starting with computational experiments on graph rewriting. He asked for a general theorem, tests against counterexamples, searches for prior results, independent checks and applications to open problems. The byline does not imply he independently derived or verified every argument.

**OpenAI ChatGPT and Codex** provided substantive mathematical and technical contributions. AI systems proposed reductions and counterexamples, developed the proofs, searched and interpreted the literature, wrote the manuscript and software, produced the Lean formalizations and demonstrations, ran computational checks and revised the arguments. This contribution extended to core research ideas. In particular, the proposed normal graph and complement constructions in the extensions were generated during an AI-led search at Ingram's request.

**Two separately prompted AI reviewers**, identified in the project as GPT-6.3 Astra and Claude Fable, examined earlier snapshots. They challenged assumptions, reported tests and identified corrections, including a mismatch between the first description of the slot layout and a Lean hypothesis. The Astra review also contributed a fractional counterexample. The [matching review](REVIEW.md) and [graph review scope](followup/README.md#proof-and-review-boundary) describe what was checked. These are internal AI reports. They do not constitute independent human peer review. Neither reviewer examined the new [applications](extensions/README.md) as part of those reports.

Two additional Claude reviewers separately reconstructed the applications on snapshot 774bdfd. They found no counterexample to those arguments and suggested clarifications and stronger tests. An internal AI reviewer also supplied the rational witness checked in `extensions/test_complement.py`. The paper series incorporates revisions after review. Its final presentation has not received human peer review. The literature screening, organization and editing were AI-assisted.

## Reading the claims

The proofs may contain errors. Priority remains unverified. “We” refers to this investigation. Ingram is the contact for corrections.

The Lean exports cover selected statements. The empirical checks cover finite instances. The mathematical claims about computational complexity and the structural counterexamples rely on the written arguments. The [verification notes](verification/README.md), [graph guide](followup/README.md) and [new checks](extensions/README.md#verification-and-search-limits) distinguish the evidence.

## Dependencies and credit

* [Caro, Sebő and Tarsi](https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/jalg96cst.pdf) supply the critical structure behind the local matching test. The bound derived from it is treated as a consequence.
* [Tao, Yang and Zang](https://arxiv.org/abs/2608.11289) supply the conflict graph, maximal stable set analysis and CIS classification. Their work is central to the matching and triangle-condition arguments.
* [Hujdurović, Milanič and Ries](https://arxiv.org/abs/1808.08817) and their [localizability paper](https://arxiv.org/abs/1609.06961) supply the six problems, earlier reductions and restricted results. [Jackson](https://arxiv.org/abs/1512.03127) supplies the robust-colouring hardness result.
* [Boros, Gurvich and Milanič](https://arxiv.org/abs/1505.05683) supply the family of recognition questions, inclusion results and an earlier triangle attachment. [Milanič and Trotignon](https://arxiv.org/abs/1407.1670) supply the earlier matching obstruction and the seed for the second separation.

Please credit the [original sources](LITERATURE.md). Corrections should identify the version, statement and a reference or counterexample.
