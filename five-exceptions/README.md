# Five exceptional edges in triangle packing and covering

**Author** · Ravneet Singh

Revised preprint · 28 December 2026 · Computer-assisted proof

[Read the paper (PDF)](Five.pdf) · [LaTeX source](Five.tex) · [Build the PDF](#building-the-pdf)

Here **five** counts exceptional host edges. The packing number can be arbitrarily large.

The [revision record](REVISION.md) describes the three additions. The [literature comparison](LITERATURE.md) gives the classical results and the remaining questions of priority.

Section 1 gives Theorem 1 and its covering bound. Section 7 gives the sharpness example. The statement is about finite simple K4- and five-rim-wheel-free hosts, with multiplicities counted on a selected family of distinct triangles. Up to five host edges may have arbitrary multiplicity. Every other edge occurs at most twice, and a selected triangle has at most two twice-used edges outside those five. A disjoint union of isolated edges and odd cycles of length at least seven realizes the exact two optima. Its edges carry distinct selected labels and incident edges have overlapping labels. Thus 3τ ≤ 4ν. Six exceptions can defeat the labelled transfer, even if any simple representing graph is allowed. That witness satisfies the inequality.

For a red base and two blue sides on each triangle, three recurring red bases plus two blue edges of arbitrary multiplicity are allowed, with the remaining blue multiplicities at most two. The case of arbitrarily many high-multiplicity blues with three repeated reds remains open in this work. No claim about the general Tuza conjecture follows.

Section 7 gives a three-square proof and an infinite family of hosts. Section 8 gives a sharp cycle-rank bound for Jeurissen’s inequality and a shorter proof in the case of multiplicity at most two. Section 9 gives the circuit-cover comparison and polynomial construction.

## Replaying the proof

Use Bash, standard shell tools, gzip, a C++17 compiler and Python 3.10 or later with its standard library. The originating versions were GCC 14.2 and Python 3.12.14. No network or solver is needed. Run these commands from the repository root.

```bash
cd five-exceptions
sha256sum -c SHA256SUMS
bash reproduce.sh > actual-replay.log
diff -u replay.log actual-replay.log
```

These commands verify the checked-in files and rerun two proof checkers, two generators and the example checks. The two generators write into temporary directories.

* [certificate/README.md](certificate/README.md) gives the finite reduction, all rules, the complete child order and a short standalone command. The C++ verifier reads a text proof without importing the generator. It covers all three rows of Table 2 in Section 5.
* [audit5/README.md](audit5/README.md) supplies a separate Python derivation for the cover-five case, including a hand proof excluding packing two. Its certificate uses different initial cases and a binary format. This is an additional check within the same research effort.
* [examples/books.py](examples/books.py) checks gluings with 63 and 126 triangles, including local lower bounds and explicit optimizers. The smaller host and its witnesses are in books.json. [examples/three_books.py](examples/three_books.py) builds the 53-label example and checks the 20-label subfamily in Section 9.1.
* [examples/verify23.py](examples/verify23.py) checks every host triple, every forbidden neighbourhood walk, every candidate independent eleven, and all 64 odd completions in the obstruction. [examples/check.py](examples/check.py) separately computes independence and matching by recursion on the interaction graph. The obstruction and the reduced graph in suspect.txt come from the previous private threshold audit.
* [examples/verify_structure.py](examples/verify_structure.py) checks the printed table against [examples/host23.json](examples/host23.json), the three squares, contractions, all 27 labelled split choices and 15 positive parameters through r = 100. It also tests a separate abstract graph with 15 vertices.
* [examples/verify_rank.py](examples/verify_rank.py) checks the small-core argument in Section 8 against 6,364 degree-ordered matrices. Both new programs supplement direct proofs. The first reads the current LaTeX table, so preserve its row format.
* The [Lean companion](https://github.com/rvsin8/tuza-triangle-packing/blob/559016a2f31bee7b1b3c1333e2cd8ae2767a987a/review/lean/Sharp.lean) covers the five-exception statement and the sharp example, with a different finite verification. The [historical audit](referee-audit-2026-12-25/REFEREE_REPORT.md) refers to the earlier manuscript. Its source hashes and section numbers are frozen.

## Building the PDF

The paper is self-contained in [Five.tex](Five.tex), including the TikZ diagrams and the bibliography. Use pdfLaTeX with Latin Modern, the AMS packages, TikZ and the other packages listed in the preamble. A full TeX Live installation includes them. From this directory, run pdfLaTeX until references stabilize to resolve citations, cross-references and bookmarks.

```bash
mkdir -p build
for pass in 1 2 3; do
    pdflatex -halt-on-error -interaction=nonstopmode -output-directory=build Five.tex || exit 1
done
```

The result is `build/Five.pdf`. The checked-in PDF stays intact for checksum verification.
