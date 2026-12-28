# Independent follow-up: 53-label example and induced separator

**Source revision:** [4aa3cad](https://github.com/rvsin8/tuza-five/tree/4aa3cadceb7673ecd73564f434d8c4937a1ebeaf/five-exceptions). Manuscript and existing certificate unchanged. This is a bounded AI-assisted supplemental check, not independent human peer review or a priority claim.

## Why this check

The December 25 referee obligation table (Section 6 examples) identified that the original 53-label host computation was replayed rather than independently reconstructed; the induced C20 separator was checked separately. This supplement verifies the full host from a deterministic parameter list and an independent direct optimization recurrence. It deliberately does not rerun Lemma 6's finite certificates or duplicate the already detailed Section 4 split/vertex-disjointness proof.

## Result

- 37 vertices, 98 host edges, exactly 53 triangles, no K4 or W5. The script explicitly searches for any triangle or simple 5-cycle in each vertex neighbourhood.
- Each triangle has one red side. Red base multiplicities are 4, 4, 3; all other red edges occur once and all blue edges twice. The 53-label interaction graph is connected. Choosing just the three red bases as exceptions leaves ordinary degree two.
- Exact packing 24 and cover 26 checked by direct independent-set and host-edge hitting-set recursion over the 53 actual triangles. Both optima have concrete witnesses. The blue root has cycles of lengths 20 and 33; hence its matching number is 26.
- The first ring induces exactly C20 plus antipodal diameters 0–10 and 5–15. Its independently calculated independence and minimum host-edge cover are 9 and 10. These also equal the minimum clique-cover count because all label cliques share a host edge here. Four length-five paths and the two direct red adjacencies give the claimed totally odd K4 subdivision.
- A separate bounded DFS finds disjoint cycles of lengths 7 and 11 in the full interaction graph. Sixteen unused labels furnish isolated root edges. All incident root edges correspond to conflicting host triangles, with unique labels. Thus the root has matching number 3+5+16=24 and vertex cover 4+6+16=26, exactly the target optima.

## Independent method

Construction parameters (three disjoint red bases, 11 tip colours, two specified cyclic strip schedules) are transcribed from `examples/three_books.py` and constitute the input instance, not an independent discovery. The checker constructs edge-unions, enumerates all 37 choose 3 possible host triangles, and verifies that the intended list is exactly the complete triangle set. It does not import, invoke, or reuse the author's marked-subset/path optimizer.

The direct packing recurrence picks a label v, and branches on excluding it versus selecting it and excluding all its conflicts. Every independent set makes one of these two choices. The direct covering recurrence chooses an uncovered triangle t, and branches on purchasing one of the three actual host edges in t; every cover contains at least one. Each selected edge may cover all remaining incident labels. Both algorithms split disconnected residual interaction components: no selected host edge can meet distinct components, because shared incidence itself induces adjacency. The recursions strictly reduce the residual bitset and memoize exact states. Witness recovery follows equal optimal subproblem values; separate assertions verify pairwise packing independence and actual edge coverage. The recorded cache sizes include witness recovery. No broad sweep or unbounded search over host classes occurred.

The transfer checker traverses actual label adjacencies, checks cycle vertex disjointness, injectivity, and the exact matching/cover budget. This only verifies the finite example, not the general theorem. It does not show original priority for the old circuit-cover or critical graph result. Primary Jeurissen and Surányi full texts remain unavailable in the bounded search; novelty and independent human review remain open.

## Reproduction

From the repository root, run:

```sh
python3 five-exceptions/referee-followup-2026-12-28/verify_53.py
```

Inspect `verify_53.log` for the recorded output and concrete witnesses. Python 3.10+ standard library, no extra dependencies, input files, network, generated certificate, or paid service. Assertions are required.

**Verdict:** The remaining independent reconstruction obligation for the 53-label example is now satisfied within this internal audit. The general theorem, publication-readiness grade, and priority are not newly certified. The manuscript is unchanged.
