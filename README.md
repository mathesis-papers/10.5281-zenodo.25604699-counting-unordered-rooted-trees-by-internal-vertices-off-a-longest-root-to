# Counting unordered rooted trees by internal vertices off a longest root-to-leaf path. Extending Ma and Zhang's proof of Wu's conjectures

**Authors:** Haobo Ma, Wenlin Zhang

By separating the tallest child subtree, we extend Ma and Zhang's proof (28 November 2026, Corollary 2) of Wu's generating function and recurrence conjectures for OEIS A358587 (revision 14, Formula, 15 April 2024) from one internal vertex off a longest root-to-leaf path to any fixed number d ≥ 0. For each fixed d, the joint series by size and internal count is rational. Weighting each internal vertex by y>0 gives a pole of order d+1 at 1/(1+y). At y=1 the number of unordered rooted trees of size n in this class is asymptotic to 2^n n^d/(4^{d+1}d!).

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25604700](https://doi.org/10.5281/zenodo.25604700)
- Concept DOI: [https://doi.org/10.5281/zenodo.25604699](https://doi.org/10.5281/zenodo.25604699)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [oeis-a358587-unordered-rooted-trees](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a358587-unordered-rooted-trees?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Counting unordered rooted trees by internal vertices off a longest root-to-leaf path. Extending Ma and Zhang's proof of Wu's conjectures. Mathesis, version 1. https://doi.org/10.5281/zenodo.25604700

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cd297835c8f120bd3243a281614c8ea8eb2c141f/D5/S3/Combinatorics/UnorderedTrees/A358587.lean#L271) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cd297835c8f120bd3243a281614c8ea8eb2c141f/D5/S3/Combinatorics/UnorderedTrees/A358587.lean#L271) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
