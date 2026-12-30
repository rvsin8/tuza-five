# Five exceptional edges in triangle packing and covering

![Nineteenth-century Punjabi phulkari with geometric diamond and triangle motifs](docs/project-cover.webp)

*Historical cover art: [Head Shawl (Phulkari), 19th century, Punjab, Cleveland Museum of Art, 1940.595](https://www.clevelandart.org/art/1940.595). Public domain (CC0); original museum photograph proportionally resized on a white matte. Not a project result.*

Ravneet Singh · Preprint, revised December 28, 2026 · [Independent feedback requested](https://github.com/rvsin8/tuza-five/issues/3). Priority remains open; audits are AI-assisted.

For a finite simple host with no K₄ or wheel on a five-vertex rim, select a family of distinct triangles. Allow at most five exceptional edges of arbitrary selected-triangle multiplicity; all other edges have multiplicity at most two. Each selected triangle may contain at most two ordinary edges of multiplicity two.

The paper proves a labelled graph of isolated edges and odd cycles of length ≥7 simultaneously realizes packing number ν and cover number τ as matching and vertex-cover numbers. Its edge labels are distinct selected triangles; incident edges label triangles sharing a host edge. Hence **3τ ≤ 4ν** for every subfamily.

## Why five is sharp

![Exact 23-label conflict graph, ten packed triangles, six exception chords and three-square parity argument](five-exceptions/visuals/six-exception-obstruction.svg)

With six exceptions, the 23-triangle obstruction has ν = 10, τ = 12 but admits no labelled transfer into any simple graph. The numerical inequality still holds: 36 < 40. This is not a solution to Tuza’s general conjecture.

[Figure verification](five-exceptions/visuals/README.md) · [Manuscript (PDF)](five-exceptions/Five.pdf) · [LaTeX](five-exceptions/Five.tex) · [Citation](CITATION.cff)

## Reproduce

From the repository root:

```sh
python3 -B five-exceptions/visuals/verify-obstruction-plate.py
python3 -B five-exceptions/referee-audit-2026-12-29/transfer_oracle.py --self-test
cd five-exceptions
bash reproduce.sh
```

The bounded standalone oracle checks exact optima and labelled witnesses; its exponential search is not the polynomial construction. [Full reproduction guide](five-exceptions/README.md) · [Bounded transfer oracle](five-exceptions/referee-audit-2026-12-29/TRANSFER_REFERENCE.md) · [Host replay](five-exceptions/INDEPENDENT_HOST_REPLAY_2026-12-29.md).

## Review status

- [Lean 4.26.0 theorem and sharpness replay](https://github.com/rvsin8/tuza-triangle-packing/actions/runs/52398138837) · [Combined theorem](https://github.com/rvsin8/tuza-triangle-packing/blob/559016a2f31bee7b1b3c1333e2cd8ae2767a987a/review/lean/Sharp.lean#L225-L251) · [Companion formalization](https://github.com/rvsin8/tuza-triangle-packing/tree/559016a2f31bee7b1b3c1333e2cd8ae2767a987a/review) · [Separate statement check](https://github.com/rvsin8/tuza-triangle-packing/blob/559016a2f31bee7b1b3c1333e2cd8ae2767a987a/review/checks/StatementCheck.lean).
- [Revision record](five-exceptions/REVISION.md), [proof clearance](five-exceptions/REVISED_PROOF_CLEARANCE_2026-12-29.md) and [literature comparison](five-exceptions/LITERATURE.md): the obstruction has a classical nine-vertex core; the infinite family, cycle-rank theorem and related proofs remain outside the Lean formalization.
- [Dated referee audit](five-exceptions/referee-audit-2026-12-25/REFEREE_REPORT.md) · [Companion publication report](https://github.com/rvsin8/tuza-triangle-packing/blob/559016a2f31bee7b1b3c1333e2cd8ae2767a987a/review/PUBLICATION_REPORT.md). Independent specialist review and priority remain open. The companion Higman–Sims calibration is separate.
