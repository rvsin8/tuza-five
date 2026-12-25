# Proof obligations

Pinned source: 3be78abedb25d7fffb2246ae2073a6f1a816d2ce.

| Obligation | Evidence and status |
|---|---|
| Translate host packing/covering to alpha/theta (§2) | (a) Hand established, common edge clique and LBT Thm 13(c). |
| Lemma 3 exact labelled transfer | (a) Hand established, one-way incidence and disjoint labels. |
| §2.1 pruning and restoration | (a) Hand established, fixed exceptional set. |
| §3 compression/baselines | (a) Hand established; (c) clarify all-even circuit pairing and parallel links. |
| §3 witnessed and invalid cycles | (a) Hand established. |
| Lemma 5 gap ≤1 | (a) Hand established using prior perfect graph theorem. |
| §4.1 split | (a) Hand established: shared group only at disjoint closed chain portions. |
| §4.2 and Table 1 | (a) Hand established; independent finite support cross-check supplementary. |
| Lemma 6 root coverage and branching | (a) Hand established, exact-support embedding, no ten-group assumption. |
| All certificate nodes | (a) Original replay and from-scratch text/binary verifiers; mutation tests. |
| Host-to-abstract fidelity | (a) Hand established: invalid self-links and repeated colour groups removed; max degree two and duplicate support allowed. |
| §6 examples | (a) Original replay passes; full host reconstruction of the 53-label and wheel examples was not independently reimplemented in this audit. |
| §7 obstruction and threshold | (a) Independent exact reconstruction of host, optima, odd cycles and parity. Six is sharp for labelled transfer, not numeric 4/3. |
| §8.1 normalization | (a) Hand established from cited theorem; independent separator. |
| §8.2 polynomial construction | (c) Explicit bound missing from manuscript; independent complexity proof in HAND_PROOF_DETAIL.md. |
| Full theorem machine formalization | Unresolved. Neither passing checker nor earlier companion proofs certify this exact manuscript's complete hand argument in Lean. |
| Originality of numeric bound | Unresolved; restricted scope overlaps older bounds. |
| Originality of labelled transfer | Unresolved; classical implication on Sewell–Trotter and Schrijver domains confirmed, wider host class separated. |
| Originality of six-exception threshold | Unresolved; classical T9 core identified, host realization and threshold not resolved. |
| Independent human assessment | Not obtained; no journal referee appointment or external communication. |

No (b) finding against the stated theorem was established. A missing full paper is a priority blocker, not a falsification.
