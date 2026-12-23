# Five exceptional edges in triangle packing and covering

**Author** · Ravneet Singh

I wanted to know how many edges could break the usual multiplicity rule before an exact transfer stopped working. Here, **five counts exceptional host edges, not the size of a triangle packing**.

- [Read the paper (PDF)](five-exceptions/Five.pdf)
- [View the LaTeX source](five-exceptions/Five.tex)
- [Replay the computer-assisted proof](five-exceptions/README.md)
- [Check the literature comparison](five-exceptions/LITERATURE.md)

For the restricted hosts and triangle families in the paper, up to five exceptional edges still permit an exact labelled transfer, which gives `3τ ≤ 4ν`. Six exceptional edges can defeat the transfer; the six-edge example does **not** violate the inequality. This is not a proof of the general Tuza conjecture.

The note and verification materials are public. The positive transfer is a candidate for novelty, not an established priority claim. The finite parts have replayable checkers; there is no Lean certification or external referee report for this release.

The companion repository [Tuza Triangle Packing](https://github.com/rvsin8/tuza-triangle-packing) holds a runnable checker for a known example, a cone over the Higman–Sims graph with packing number 50 and cover number 78. It is a baseline: it contains no small-packing theorem and no part of the proof in this paper.

## Citation

Ravneet Singh. *[Five exceptional edges in triangle packing and covering](five-exceptions/Five.pdf).* Preprint, December 21, 2026.

Copy the BibTeX entry below or use the [citation metadata](CITATION.cff).

```bibtex
@unpublished{singh2026five,
  author = {Singh, Ravneet},
  title  = {Five exceptional edges in triangle packing and covering},
  year   = {2026},
  month  = dec,
  note   = {Preprint},
  url    = {https://github.com/rvsin8/tuza-five/blob/main/five-exceptions/Five.pdf}
}
```
