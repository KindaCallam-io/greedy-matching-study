"""Rebuild the five Markdown manuscripts from the proof modules. Run at repository root."""
from pathlib import Path
import posixpath
import re
import sys

def excerpt(file, start=None, end=None):
    path=Path(file)
    s=path.read_text(encoding='utf8')
    if start:
        s=s[s.index(start):]
    if end:
        s=s[:s.index(end)]
    def rel(m):
        u=m[1]
        if u.startswith(('https:', 'http:', '#')):
            return m[0]
        return '](' + posixpath.normpath('../../'+str(path.parent)+'/'+u)+')'
    return re.sub(r'\]\(([^)]+)\)',rel,s.strip())

def paper(folder, title, abstract, body, closing, companion=''):
    i=folder[:2]
    prefix = companion.strip() + '\n\n' if companion else ''
    contents=f"""# {title}

**Callam Ingram** · [ORCID 0009-0007-1492-0907](https://orcid.org/0009-0007-1492-0907) · Paper {i} · Research draft v0.3.0-draft.1 · December 2026

[PDF](paper.pdf) · [Series](../../README.md) · [Literature audit](../audit/README.md) · [AI contributions](../../CONTRIBUTIONS.md)

{prefix}## Abstract

{abstract}

{body.strip()}

## Evidence and attribution

{closing}

Callam Ingram directed this project. AI systems contributed substantially to the mathematical arguments, text, code and internal reviews. These are proposed results without external peer review or established publication priority. References appear alongside the arguments that use them.
"""
    p=Path('papers')/folder/'README.md'
    if '--check' in sys.argv:
        if p.read_text(encoding='utf8') != contents:
            raise SystemExit(f'Stale manuscript: {p}')
    else:
        p.parent.mkdir(exist_ok=True)
        p.write_text(contents,encoding='utf8')
    print(p)

E='extensions/README.md'
T='followup/TRIANGLE.md'
R='followup/RESULTS.md'
asp=excerpt(T,'## Proof','## Reproducible check').replace('## Proof','## A padded formula construction')
lemma=excerpt(R,'**Structural lemma.**','**Hardness.**')
paper('01-matchings','Greedy perfect matchings in uniform partite hypergraphs',
      excerpt('PROOF.md','Given an explicitly','## 1.'),
      excerpt('PROOF.md','## 1.'),
      'The [matching demonstration](../../index.html) compares two examples with the same local obstruction. The [test guide](../../verification/README.md) separates executable checks from the written complexity arguments. Paper 02 strengthens the graph hardness result.')
r=excerpt(R,'This note extends')
r=r.replace('**Hardness.** Use the padded formula',asp.replace('## A padded formula construction','### The graph used for hardness')+'\n\n**Hardness.** Use the padded formula')
r=r.replace('every maximal stable set hits every token block by the uniform partite realization. Those blocks are cliques covering all edges.', 'the preceding argument shows that every maximal clique is strong. Every edge extends to such a clique.')
r=r[:r.index('## 5. Three')] + '## 5. Recognition consequences\n\nThe separation in §1 also yields hardness for three related recognition tests. [Paper 03](../03-equistability/README.md) gives their upper bounds and complementary variants.\n\n'+r[r.index('## 6. Why'):]
r=r.replace('This note extends','This section extends')
r=r.replace('A negative certificate exhibits', 'The triangle condition requires a common neighbor in each maximal independent set for every edge outside it. A negative certificate exhibits')
gate=excerpt('followup/GATE.md','**Claim.**')
six=excerpt('followup/SIX.md','We use the six')
gp=excerpt(E,'## 2. General partition','## 3.').replace('## 2. General partition','## Part D. General partition')
paper('02-cliques','Strong cliques and general partition recognition',
      'When can every edge be extended to a clique that meets every maximal independent set? We propose a classification by the number of NP oracle queries needed. A rank argument gives membership in $\\Theta_2^P$. A construction with at most one uncovered edge gives the matching lower bound. We compare six related questions and the effects of complementation.',
      '## Part A. Bounds and graph restrictions\n\n'+r+'\n\n## Part B. The lower bound for edge and vertex coverage\n\n'+gate+'\n\n## Part C. Six decision problems\n\n'+six+'\n\n'+gp,
      'Section numbers are local to each part. The [graph suite](../../followup/README.md) covers the constructions and selected logical implications. The [edge example](../../followup/coverage.html) illustrates the effect of a single uncovered edge. The historical entries are 12–14.')
membership=excerpt(R,'By [Boros, Gurvich and Milanič, Theorems','## 6. Why').replace('The two sides of §1','The positive and negative instances above')
transfer=excerpt(E,'## 1. ','## 2. General partition')
transfer=transfer.replace('## 1. ','## ').replace('Map the formula','Write $+$ for disjoint union and $\\vee$ for complete join. Map the formula')
paper('03-equistability','Recognizing the triangle condition and equistability',
      'A padded version of a known CIS reduction separates graphs whose maximal cliques meet every maximal independent set from graphs failing the triangle condition at a designated edge. We propose coNP-completeness for the triangle condition and two weight-existence tests on weakly chordal graphs. We derive complementary variants and a quasi CIS corollary. The fixed-edge literature requires further comparison.',
      excerpt(T,'[Kloks','## Proof')+'\n\n'+asp+'\n\n## Excluding long holes and antiholes\n\n'+lemma+'\n\n## Weight certificates\n\nA graph is general partition if every edge lies in a clique meeting all maximal stable sets. A CIS graph has this property since each edge extends to a maximal clique.\n\n'+membership+'\n\n'+transfer+'\n\n'+excerpt(T,'## Reproducible check','A targeted follow-up'),
      'See entries 2–11 of the audit. The general quasi CIS conclusion already follows from the published CIS theorem by taking two disjoint copies. The padded proof additionally handles weak chordality.')
paper('04-covers','Recognizing normal graphs and related covering properties',
      'A five-cycle forces a choice in a pair of intersecting covers. We propose NP-completeness of recognizing normal graphs even on connected graphs of diameter at most four and clique number four. A separate construction translates robust colouring into weak CIS and weak triangle tests.',
      '## Normality\n\n'+excerpt('extensions/NORMAL.md','A finite simple graph')+'\n\n'+excerpt(E,'## 3. ','## Verification').replace('## 3. ','## ')+'\n\nHere $+$ denotes disjoint union. The complement of a disjoint union is the complete join of the complements.',
      'See entries 15–19. [Transfer checks](../../extensions/test_transfer.py) include an instance with twelve proper colourings and an incompatible extension requirement. [Jackson’s robust colouring theorem](https://arxiv.org/pdf/1512.03127#page=21) is used only in the second reduction.',
      companion="""## Standalone note · 15 December 2026

**[Recognizing normal graphs is NP-complete](normal-graphs.pdf)** · [LaTeX source](normal-graphs.tex)

The three-page note focuses on normality. It explains the graph entropy connection, derives the five-cycle constraint from one observation about disjoint edges, and gives a cover with four independent sets. The original proof below uses five. The set containing $r$ and the unshifted colour choices can be omitted because the last set already covers those choices and the two shifted sets still cover $r$ and every $b_i$.

This gives a further proposed corollary. Deciding whether a normal cover exists with at most four independent sets is NP-complete even under the same diameter and clique number restrictions. The bound concerns the number of sets, irrespective of how many vertices each contains. The proof is self-contained. The earlier Lean checks cover the original reduction.""")
paper('05-complements','Equistability on both sides of complementation',
      'We give a 270-vertex graph and its complement, both strongly equistable, for which the complement has no strong clique. A disjoint union gives failure of general partition on both sides. A second construction on 960 vertices separates two-sided equistability from two-sided strong equistability.',
      excerpt('extensions/COMPLEMENT.md','**Proposed answer')+'\n\n#'+excerpt('extensions/SEED.md'),
      'These are structural statements outside the nineteen recognition entries. [Graph data](../../extensions/graph270.json) and [exact checks](../../extensions/test_complement.py) accompany the proof. The 14-vertex seed comes from Milanič and Trotignon.')
