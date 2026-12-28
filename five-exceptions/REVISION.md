# Revision record · 28 December 2026

[Revised paper](Five.pdf) · [Source](Five.tex) · [Literature](LITERATURE.md) · [Reproduction](README.md) · [Earlier paper](https://github.com/rvsin8/tuza-five/blob/a527109fef97cff131e374439b86ba556d00adee/five-exceptions/Five.pdf)

## What changed

| Result | Argument | Cross-check |
|---|---|---|
| Section 7, sharpness | Opposite pairs in three squares bound a stable set by ten. Two disjoint odd cycles would use all six connectors and six square edges, with odd total length 23. Eleven pairs and one singleton give the cover. | All 23 triangles, red sides, open neighbourhoods, and 48 simple odd cycles. The earlier check of 64 odd edge sets includes nonsimple sets. |
| Corollary 7, connected family | Replace the private side of label 3 by a path of length 2r + 1 and join its internal vertices to 14. There are 15 + 2r host vertices and 23 + 2r triangles. The optima are 10 + r and 12 + r. | The base case and r from 1 to 10, then 15, 20, 30, 50 and 100. Every tested case checks all host triangles, the packing witness, neighbourhoods and the interaction graph. |
| Theorem 8 and Corollary 9 | A minimal counterexample is critical. Contract to order 5, 7 or 9 and lift the required cycles. This proves the bound at rank six and gives a cost bound at maximum degree three. The same 23-label graph shows failure at rank seven. | An independent enumeration tests the core step on 6,364 adjacency matrices, including 2,015 satisfying the defect bound. The count uses degree ordering and one tie convention, with no claim of one matrix per isomorphism class. |

Each addition has a direct proof. The new numerical checks test finite consequences. Section 5 still needs the pre-existing finite certificate. The replay regenerates both proofs and checks their decompressed contents. The text proof has 912,210 nodes and the second, binary proof has 47,577 nodes in the cover-five case.

The revised proof keeps actual contact marks when parallel links are combined, explains the all-even circuit pairing and the strict saving at a shared group, and makes the record embeddings explicit. Section 9.2 states conservative time and space bounds and how to recover witnesses.

## Sources and scope

The seven contractions give the 15 edges of Surányi’s L₃, now also called T₉. The auxiliary program checks all 27 labelled choices of two-pair splits of the three degree-four corners. Eight choices prevent two vertex-disjoint odd cycles. This is a finite comparison before taking symmetries. It does not assert that each choice has a triangle host.

The [companion Lean statement](https://github.com/rvsin8/tuza-triangle-packing/blob/559016a2f31bee7b1b3c1333e2cd8ae2767a987a/review/lean/Sharp.lean#L225-L251) addresses the main transfer and the six-edge obstruction. Its [existing replay](https://github.com/rvsin8/tuza-triangle-packing/actions/runs/52398138837) is separate from this paper’s proof trees. It does not formalize Corollary 7, Theorem 8 or Corollary 9.

The [December 25 audit](referee-audit-2026-12-25/REFEREE_REPORT.md) is a historical record pinned to an earlier version. From this directory the existing independent certificate reader and negative controls can also be run against the present proof files.

```bash
python3 -ISB referee-audit-2026-12-25/independent_verifier.py . --mutate
python3 -ISB referee-audit-2026-12-25/author_corruptions.py .
```

## Before journal submission

This is an AI-assisted research preprint. The author should verify all arguments, rewrite AI-derived proofs in their own words, and check the target journal’s disclosure and submission rules. Independent feedback on correctness and prior work is [requested here](https://github.com/rvsin8/tuza-five/issues/3). The most useful priority check is whether a known covering theorem implies the exact labelled transfer when exceptional edges have unrestricted multiplicity. The rank theorem also merits a separate citation search. No journal submission or external referee endorsement is claimed.
