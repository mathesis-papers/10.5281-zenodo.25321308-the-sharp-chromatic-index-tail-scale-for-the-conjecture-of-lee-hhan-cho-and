# The sharp chromatic-index tail scale for the conjecture of Lee, Hhan, Cho and Kwon

**Authors:** Haobo Ma, Wenlin Zhang

We refute the conjecture of Lee, Hhan, Cho and Kwon (arXiv:2507.17871v3, Supplemental Material Section 4, p. 18, after Eq. (87)) and determine the sharp colour threshold at failure probability epsilon = 2^(-t^(1+c)) for independently sampled uniform hyperedge occurrences. For fixed c > 0 and beta > 0 in their parameterization the threshold is asymptotic to t^(1+c)/(c log_2 t), compared with the conjectured O(t log_2 t) in the range beta > 1+c. Crowding at a single vertex and a greedy colouring bound give the same leading tail exponent.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25321309](https://doi.org/10.5281/zenodo.25321309)
- Concept DOI: [https://doi.org/10.5281/zenodo.25321308](https://doi.org/10.5281/zenodo.25321308)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [lee-hhan-cho-kwon-2025-chromatic-index-tail](https://mathesis-omega-research.apps.chrono-ai.fun/papers/lee-hhan-cho-kwon-2025-chromatic-index-tail?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The sharp chromatic-index tail scale for the conjecture of Lee, Hhan, Cho and Kwon. Mathesis, version 2. https://doi.org/10.5281/zenodo.25321309

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c92a690a73c08944bb000152d391fbf022464a65/D5/S3/Combinatorics/Hypergraphs/LeeHhanChoKwonChromaticIndexTail.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c92a690a73c08944bb000152d391fbf022464a65/D5/S3/Combinatorics/Hypergraphs/LeeHhanChoKwonChromaticIndexTail.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
