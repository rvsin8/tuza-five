# Five exceptional edges in triangle packing and covering

**Author** · Ravneet Singh

**Revised preprint · 28 December 2026.** [Independent feedback requested](https://github.com/rvsin8/tuza-five/issues/3) before submission. The existing audits are AI-assisted. Priority remains open.

The host is a finite simple graph with no K₄ or wheel on a five-vertex rim. Count multiplicities within the selected family of distinct triangles. Up to five exceptional host edges may have arbitrary multiplicity. Every other edge belongs to at most two selected triangles. Each selected triangle contains at most two nonexceptional edges of multiplicity exactly two.

Under these assumptions a labelled graph of isolated edges and odd cycles of length at least seven realizes both optima. Its matching number is the packing number ν and its vertex-cover number is the cover number τ. The edge labels are distinct selected triangles. Incident edges must label triangles that share a host edge. This gives **3τ ≤ 4ν** for every subfamily.

Six exceptions can prevent any such labelled transfer, even into an arbitrary simple graph. The base obstruction has 23 triangles, ν = 10 and τ = 12. It satisfies 36 < 40. This threshold concerns the representation alone. The paper does not resolve Tuza’s general conjecture.

## See the sharpness obstruction

The exact interaction graph puts the 23 triangle labels on the rim, with six repeated-red chords. Squares mark the twelve degree-three labels, filled labels give a packing of ten, and the three-square decomposition accounts for every edge. Two vertex-disjoint odd cycles would together use exactly 23 edges, an impossibility because the sum of two odd lengths is even. This prevents the labelled representation, not the numerical inequality.

![Exact 23-label conflict graph with six repeated-red chords; three-square parity proof of the transfer obstruction](five-exceptions/visuals/six-exception-obstruction.svg)

[Visual supplement, verification and rendering](five-exceptions/visuals/README.md) · [Full proof and table, Section 7](five-exceptions/Five.pdf)

## What changed in this revision

- **Section 7** gives a direct proof with three squares, identifies Surányi’s classical nine-vertex graph, and constructs connected examples with 23 + 2r triangles for every integer r ≥ 0.
- **Section 8** proves Jeurissen’s inequality for graphs of cycle rank at most six in each component. The result is sharp at seven. The subcubic version gives a shorter proof of the transfer when all multiplicities are at most two.
- **Section 9** spells out the construction and its running time. The unrestricted multiplicity case still uses the certificate in Section 5.

## Manuscript and verification

- [Read the paper (PDF)](five-exceptions/Five.pdf)
- [View the LaTeX source](five-exceptions/Five.tex)
- [Replay the computer-assisted proof](five-exceptions/README.md)
- [Check the literature comparison](five-exceptions/LITERATURE.md)

The [Lean 4.26.0 replay](https://github.com/rvsin8/tuza-triangle-packing/actions/runs/52398138837) checks the [combined theorem](https://github.com/rvsin8/tuza-triangle-packing/blob/559016a2f31bee7b1b3c1333e2cd8ae2767a987a/review/lean/Sharp.lean#L225-L251), four negative controls and a [separate restatement](https://github.com/rvsin8/tuza-triangle-packing/blob/559016a2f31bee7b1b3c1333e2cd8ae2767a987a/review/checks/StatementCheck.lean). The formal proof uses its own finite verification. The Lean proof covers the main statement and sharpness at six. The infinite family, cycle-rank theorem and their proofs are outside that formalization.

The [December 25 audit](https://github.com/rvsin8/tuza-five/blob/4aa3cadceb7673ecd73564f434d8c4937a1ebeaf/five-exceptions/referee-audit-2026-12-25/REFEREE_REPORT.md) and [companion publication report](https://github.com/rvsin8/tuza-triangle-packing/blob/559016a2f31bee7b1b3c1333e2cd8ae2767a987a/review/PUBLICATION_REPORT.md) predate this revision. The [revision record](five-exceptions/REVISION.md) maps the findings to the revised proofs and checks. Independent specialist review of the statements and priority remains open.

The [companion repository](https://github.com/rvsin8/tuza-triangle-packing/tree/559016a2f31bee7b1b3c1333e2cd8ae2767a987a/review) contains this formalization. Its Higman–Sims example is a separate calibration.

## Citation

Ravneet Singh. *[Five exceptional edges in triangle packing and covering](five-exceptions/Five.pdf).* Preprint, December 21, 2026. Revised December 28, 2026.

Copy the BibTeX entry below or use the [citation metadata](CITATION.cff).

```bibtex
@unpublished{singh2026five,
  author = {Singh, Ravneet},
  title  = {Five exceptional edges in triangle packing and covering},
  year   = {2026},
  month  = dec,
  note   = {Preprint, revised 28 December 2026},
  url    = {https://github.com/rvsin8/tuza-five/blob/main/five-exceptions/Five.pdf}
}
```
