# Additive referee check: independent host reconstruction (29 December 2026)

**Base revision:** `b2cc45354fe779621f2b3913f816ed40f4a04ab8` (the 28 December revised preprint). No manuscript, certificate, generator, frozen manifest or historical audit files are modified.

The [December 25 proof ledger](referee-audit-2026-12-25/PROOF_OBLIGATIONS.md) established many internal checks but explicitly left full independent host reconstruction of the wheel and 53-label examples unimplemented. The [new standard-library checker](examples/verify_host_independent.py) addresses that particular obligation; it is AI-assisted, not external human review.

## Findings

1. **(a), Sections 6.1 and 6.2:** Reconstruct the two wheel instances using symbolic vertex names and prescribed common spokes, and reconstruct the 53-label host from its declarative two-circuit chain specification. Enumerate all triangles by intersecting the neighborhoods of each actual host edge, and test explicitly for simple cycles of lengths 3 and 5 in each open neighborhood. Thus the graph excludes K4 and W5 without assuming bipartiteness or relying on the original closed-walk routine. Verify exactly one red edge per triangle, the exception hypotheses and connected interactions.
2. **(a), Sections 6.1–6.2:** Compute the exact packing and blue-only packing directly by maximum-independent-set recursion on actual conflicts, decomposing components. Compute the minimum host-edge cover by enumerating the paid high-multiplicity resources and exactly solving the residual maximum matching. This uses a general finite resource-cover identity: after paying a fixed subset of high resources, each other resource hits at most two uncovered labels. Assigning labels to covering edges partitions them into singletons and pairs; disjoint pairs are bounded by a maximum matching. Conversely, pairing a maximum matching and individually covering the rest reaches that bound when each residual label has an available ordinary resource. This calculation avoids the original local path/cycle formulas.
3. **(a), Section 6:** For both wheel instances and the 53-label host verify the labelled transfer by directly checking all incidences, label uniqueness, actual membership of every label in the host, and both claimed optima. Independently read the archived 63-label JSON and check its distinct packing, cover and blue matching witnesses. The symbolic wheel reconstruction changes the vertex naming; no byte-for-byte equivalence of differently labelled constructions is claimed.
4. **(a), Section 9.1:** The induced 20-label interaction is the specified C20 with two diameters; independently compute independence 9, enumerate the simple odd-cycle vertex supports (all of size 11 and pairwise intersecting), and compute circuit-cover cost 10 under the stated cycle-disjoint normalization. This directly verifies the numerical separation at that subfamily, not the wider novelty claim.
5. **(a), Section 7 and Theorem 8 failure:** Independently recover the published sharp host from its red/blue edge sets, obtaining 23 triangles, packing 10 and covering 12. It has 12 cubic labels, 6 repeated-red resources suffice and each resource hits at most two cubic labels, so at least 6 exceptions are required even when colors are ignored. Its interaction graph has cycle rank 7, matching 11 and vertex cover 13. All 44 distinct odd-cycle vertex supports intersect pairwise (different cycles can have the same vertex set; the existing count of 48 circuits is not contradicted). As the interaction is triangle-free, a representing simple graph cannot have degree 3 or greater. A gap of 2 would require two disjoint odd cycle components, hence two vertex-disjoint odd cycles among labels, which do not exist. This is failure of transfer, not failure of the numerical bound.
6. **(a), checker robustness:** Duplicate packing labels, incomplete cover, and a removed blue host edge each cause the checker to reject the corrupted input. The exact current original rank-core checker was also replayed separately and returned 5, 302, and 6,057 matrices at orders 5,7,9, with 1, 43, 1,971 of defect at least three, respectively. This is provenance/replay evidence, not new enumeration methodology for the rank theorem.

## Reproduce

From the repository root use Python 3.10+ with assertions enabled:

```sh
python3 -IB five-exceptions/examples/verify_host_independent.py
python3 -IB five-exceptions/examples/verify_rank.py
```

Observed on Python 3.12.16. In the read-only audit environment, the exact source was executed in a Python process; the two JSON file reads were supplied from the fetched revision bytes without altering the checker or storing files locally. No new data or package was required; the full archived certificate replay was not rerun in this pass.

The tuples are host vertices, host edges, triangle count, packing, covering and blue-only packing.

```text
wheel counts (2, 2, 2) : (56, 118, 63, 27, 30, 30)
wheel counts (5, 3, 7) : (110, 235, 126, 54, 57, 57)
archived 63-label host and all explicit witnesses: (56, 118, 63, 27, 30, 30)
three books: (37, 98, 53, 24, 26, 26) ; induced 20-label alpha=9, circuit cost=10
sharp host: (15, 40, 23, 10, 12, 11) ; exception minimum=6, intersecting odd-cycle supports= 44
Rejected 3 deliberately corrupted inputs.
PASS: four host instances and archived explicit witnesses
```

SHA-256 of `examples/verify_host_independent.py`: `25c47f008d9fe93b3521d0746fbd1c4c340d4f550dc45932087353cdece6d316`.

## Residual obligations

The additive checks close the named example-reconstruction omission in the earlier internal audit. They are not a second formal proof of Theorem 1, a full independent certificate replay of the current revision, external human assessment, or a literature-priority result. External correctness and citation review, and verification of the revised hand arguments, remain appropriate before submission.
