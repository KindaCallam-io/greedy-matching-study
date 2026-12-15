# Reading and verification guide

[Series home](../README.md) · [Interactive tour](../explore.html) · [Literature audit](audit/README.md) · [Search ledger](audit/queries.tsv)

## Choose a route

* **A first example.** Open the tour from the extracted repository. Try the move using bd and then try cg. [Paper 01](01-matchings/README.md) explains the difference between a bad restriction and a bad whole instance.
* **A short proof.** Start with the five-cycle puzzle and the [three-page proof of normal graph recognition hardness](04-covers/normal-graphs.pdf). [Paper 04](04-covers/README.md) also treats weakly CIS and weakly triangle graphs.
* **An explicit counterexample.** [Paper 05](05-complements/README.md) begins with a five-cycle, expands it and adds triangle tips. Its 270, 540 and 960 vertex examples address implications, separate from deciding membership in a class.
* **A complexity proof.** Read the rank argument in [Paper 02, Part A](02-cliques/README.md) before the two-input construction in Part B. Part C relates the six strong clique problems. Part D derives the complement variants.
* **A priority check.** Read [Paper 03](03-equistability/README.md) with [the unresolved record](audit/README.md#why-the-distinctions-matter). The same padded reduction appears in Paper 02 so either paper can be read independently.

## Proof dependencies

| Manuscript | Editable proof modules | Verification and scope |
|---|---|---|
| 01 | [Matching](../PROOF.md) | [Tests and selected Lean implications](../verification/README.md) |
| 02 | [Bounds](../followup/RESULTS.md), [formula construction](../followup/TRIANGLE.md), [lower bound](../followup/GATE.md), [six problems](../followup/SIX.md), [complement transfers](../extensions/README.md) | [Graph suites](../followup/README.md). The exact general classification requires both rank and lower bound. |
| 03 | [Triangle proof](../followup/TRIANGLE.md), [structural lemma and weight certificates](../followup/RESULTS.md), [transfers](../extensions/README.md) | [Triangle census](../followup/triangle.log). Independent of the general lower bound in 02. |
| 04 | [Normality](../extensions/NORMAL.md), [weak covers](../extensions/README.md) | [Cover equivalence](../extensions/Normality.lean), [local lemma](../extensions/Cycle.lean), [tests](../extensions/test_transfer.py). Jackson's theorem enters the weak-cover results only. |
| 05 | [Complement constructions](../extensions/COMPLEMENT.md), [seed certificate](../extensions/SEED.md) | [Exact seed and graph tests](../extensions/test_complement.py). The proofs reason about families of weights. |

## Terms

**P** means polynomial-time solvable. **NP** admits efficiently checkable yes certificates. **coNP** admits efficiently checkable no certificates. **DP** takes the intersection of an NP language with a coNP language. **Θ₂ᴾ** allows a polynomial-time algorithm logarithmically many queries to an NP oracle. Completeness includes a hardness proof under polynomial many-one reductions. No separation between these classes is assumed.

## Build and cite

The [standalone normal graph note](04-covers/normal-graphs.pdf) has its own [LaTeX source](04-covers/normal-graphs.tex). Run `tectonic papers/04-covers/normal-graphs.tex` from the repository root to build it separately.

Edit the modules linked above. From the repository root, use Python 3.10 or later to run the following commands. The first two rebuild the Markdown manuscripts and local guide. The last two are optional and require Python Playwright with Chromium. PDF rendering also uses Pandoc with MathML and pypdf for author metadata. Set CHROMIUM to a local headless Chromium executable if needed.

```sh
python3 -B papers/assemble.py
python3 -B guide/build.py
python3 -B papers/print.py
python3 -B guide/check.py
```

Use `python3 -B papers/assemble.py --check` to compare the current manuscripts with their modules. PDF pagination and metadata can vary by platform. [Recorded checksums](../SHA256SUMS) refer to the supplied files. The [research tests](../README.md#reproduce-the-checks) run independently of typesetting.

Cite **Callam Ingram** ([ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907)), the individual paper title, the version and commit, and describe it as an AI-assisted research draft. The [contribution statement](../CONTRIBUTIONS.md) distinguishes the contributions of the project director, AI systems and cited authors. There is no external peer review or claim to publication priority.
