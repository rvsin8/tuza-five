# Sharpness visual supplement

This original vector figure makes the actual three-square argument of Section 7 visible on one sheet. The 17-page manuscript, its LaTeX, proof trees and checksum manifest remain exactly as in main `e69dd8b5d29aa0336771ef05f47276e7a44168dd`. No theorem, labeling, optima or claim was altered.

The [December 28 paper](https://github.com/rvsin8/tuza-five/blob/e69dd8b5d29aa0336771ef05f47276e7a44168dd/five-exceptions/Five.pdf) already has a conventional and legible mathematical presentation. On pages 10–11 the table, motifs, rim diagram and parity proof span two pages; the supplement brings the relevant pieces together. The new [obstruction plate](six-exception-obstruction.svg) draws every conflict edge, differentiates selected labels by fill and cubic labels by shape, then gives the exact connector table and parity argument. It deliberately does not cover the rim with a central text panel.

The caption is also a textual equivalent: the 23-cycle plus six chords has 12 cubic labels, each exception can touch at most two, so six exceptional host edges are necessary. The graph is triangle-free. If a simple representing graph had degree at least three, its distinct incident edge labels would form a triangle in this interaction graph. Hence the representing graph has degree at most two; its cover-minus-matching gap of two would require two disjoint odd cycle components. Those cycles would lift to vertex-disjoint odd cycles in the interaction graph. The three squares and six connectors show their total length would be 23, contradictory. The actual packing and cover are 10 and 12, so 3τ=36<40=4ν; this is not a counterexample to the inequality or a general Tuza conjecture result.

## Verification and render

```sh
python3 -B five-exceptions/visuals/verify-obstruction-plate.py
inkscape five-exceptions/visuals/six-exception-obstruction.svg --export-type=png --export-width=1200 --export-filename=/tmp/tuza-obstruction.png
```

Actual standalone verifier ran from a temporary exact-manuscript checkout: 23 nodes, 29 drawn conflict edges and endpoints, six repeated-red chords, ten selected labels, and the full three-square decomposition matched the published table. Before PDF was downloaded at the exact Git revision and its SHA-256 was checked against the manuscript manifest (`b95fd11290b9a66c182bf4473f20f8b7476b10adc3da863c4169db3feed8ce44`). Before pages 10–11 were rendered at longest edge 1200 using pdftoppm. After SVG was rendered at width 1200 with Inkscape 1.4 and manually inspected. PNG hashes:

- Page 10 before: `bb886420f222c6c6d5fd97736da9d310f40efd9548fbf6dd4d3e555344a2ebc6`
- Page 11 before: `22bd70ec751414768d7d1e4bf952d8c44abe6d549e789eaa124c780bf2d2810d`
- Supplement after: `fc0de78aa3a4f12177868a52a1d9e235007043bbd71cbc7cc4e1c2b97ceea234`

The SVG is vector print/zoom source with accessible title, description and independent textual caption. No browser/device or external referee validation claimed. Its SHA-256 is `4a11db848dda1a3d451156cd6911103c5e1c855a18fc8799c9cecfc345500b35`.
