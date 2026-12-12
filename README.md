> **Research branch.** The [follow-up study](followup/README.md) proposes exact classifications for [six strong clique problems](followup/SIX.md), including [the unrestricted edge coverage problem](followup/GATE.md). The three-result draft below is preserved at the [private pre-release](https://github.com/KindaCallam-io/greedy-matching-study/releases/tag/v0.1.0-draft.1). Its scope statements concern that earlier version.

# Can every maximal matching be perfect?

**Research draft · 12 December 2026 · AI-assisted · No external peer review · Priority unverified**

Suppose each task consumes a fixed set of tokens and no token can be reused. One schedule uses every token. Can a different schedule get stuck with tokens left over?

[Read the proofs](PROOF.md) · [Adversarial review](REVIEW.md) · [Verification guide](verification/README.md) · [Prior work](LITERATURE.md)

## Three proposed results

| Question | Claim | Scope |
| --- | --- | --- |
| [1. Is every maximal matching perfect?](PROOF.md#2-main-theorem) | coNP-complete | Explicit uniform partite hypergraphs of variable rank, even with a supplied partition and perfect matching and each edge individually extendible |
| [2. Does every graph edge belong to a strong clique?](PROOF.md#3-general-partition-graphs) | coNP-hard | General partition graph recognition. The exact complexity remains unresolved here. |
| [3. Does a perfect matching exist and do all maximal matchings have equal size?](PROOF.md#4-mixed-edge-sizes) | DP-complete | Explicit hypergraphs of unrestricted rank. Distinct edges may be nested. |

The first and third questions coincide when all edges have the same size. They can give opposite answers in either direction on two vertices when sizes differ. DP here means the class of intersections of an NP language with a coNP language.

## Try the experiment

Download the [research draft](https://github.com/KindaCallam-io/greedy-matching-study/releases/tag/v0.1.0-draft.1), extract its ZIP and open `index.html`. The [single HTML file](index.html) also works offline on its own. Select A or B and use the arrows to inspect each maximal matching. Switch to the 70-token restriction to see why the local test cannot answer the full-host question.

| Example | Four-edge stops | Six-edge stops | Every maximal matching perfect? |
| --- | ---: | ---: | --- |
| [All eight clauses](examples/unsat.json) | 0 | 16 | Yes |
| [One clause replaced by a repeated clause](examples/sat.json) | 2 | 16 | No |

Both examples have 144 tokens, 24 parts and 32 edges. Both contain exactly the same three edges on the same 70-token restriction. In the second example two full-host matchings leave 48 tokens unused. These are small unpadded illustrations.

## Reproduce the checks

From the extracted directory, use Python 3.10 or later. The Python checks require only the standard library.

```sh
python3 -B demo.py
python3 -B verification/reproduce.py
python3 -B verification/reproduce.py --full
```

The last command adds the independent tests and the complete maximal-clique census of two examples. To include the interactive replay, Lean checks and Nanoda verification, see the [tool requirements and proof boundary](verification/README.md) and run the following command.

```sh
python3 -B verification/reproduce.py --full --node --lean
```

* [reduction.py](reduction.py) implements the incidence construction. Use `reduce_formula(clauses)` for the complete reduction including renumbering and fresh clauses. `construct(n, clauses)` is the lower-level layout and does not enforce the individual-edge promise.
* [matching.py](matching.py) contains the local test, exact cover component and matching enumerator. Enumerating all maximal matchings may take exponential time.
* [verify.py](verify.py) and [adversarial.py](adversarial.py) use different enumeration strategies. The proof never relies on enumerating all cliques or all matchings efficiently.
* [verification](verification/) contains Lean sources, a proof export, replay scripts, logs and the recorded literature searches. [SHA256SUMS](SHA256SUMS) covers the files in the distribution except the manifest itself.

## Background and limits

[Caro, Sebő and Tarsi (1996), p. 155](https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/jalg96cst.pdf#page=19) posed an unbounded-rank recognition question. We distinguish two readings of greedy matchability. Our reductions adapt the graph of [Tao, Yang and Zang](https://arxiv.org/abs/2608.11289). The key additional construction represents its vertices by hyperedges in equal-sized parts.

An earlier local test in this project sought obstructions on at most $3k-2$ tokens when edge sizes are bounded by $k$. [Section 5](PROOF.md#5-where-the-local-algorithm-applies) derives it from the 1996 structure argument. The global results here concern explicitly listed hypergraphs. They do not classify the dynamics of a particular Wolfram rule.

We welcome counterexamples, corrections and earlier references. Independent AI checks and kernel-checked lemmas leave the complete complexity arguments open to human review.
