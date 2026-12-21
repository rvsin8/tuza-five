# Five exceptional edges in triangle packing and covering

Research note · 21 December 2026 · Computer-assisted proof

Here **five** counts exceptional host edges. The packing number can be arbitrarily large. The project described in the [repository overview](../README.md) asks a separate question about packings of size at most five.

The [literature comparison](LITERATURE.md) treats the positive transfer as **CANDIDATE NOVEL**. Priority remains unconfirmed.

Start with [Five.pdf](Five.pdf), especially the theorem on p. 1 and the explicit sharpness example on p. 9. The statement is about finite simple K4- and five-rim-wheel-free hosts, with multiplicities counted on a selected family of distinct triangles. Up to five host edges may have arbitrary multiplicity. Every other edge occurs at most twice, and a selected triangle has at most two twice-used edges outside those five. A disjoint union of isolated edges and odd cycles of length at least seven realizes the exact two optima. Its edges carry distinct selected labels and incident edges have overlapping labels. Thus 3τ ≤ 4ν. Six exceptions can defeat the labelled transfer, even for the broader root class of the prior audit. That witness satisfies the inequality.

For a red base and two blue sides on each triangle, three recurring red bases plus two blue edges of arbitrary multiplicity are allowed, with the remaining blue multiplicities at most two. The case of arbitrarily many high-multiplicity blues with three repeated reds remains open in this work. No claim about the general Tuza conjecture follows.

## Replaying the proof

Use Bash, standard shell tools, gzip, a C++17 compiler and Python 3.10 or later with its standard library. The originating versions were GCC 14.2 and Python 3.12.14. No network or solver is needed. Run these commands from the repository root.

```bash
cd five-exceptions
sha256sum -c SHA256SUMS
bash reproduce.sh > actual-replay.log
diff -u replay.log actual-replay.log
```

These commands verify the checked-in files and rerun two proof checkers, two generators and the example checks. The two generators write into temporary directories. Rebuilding the paper is optional and requires pdfLaTeX with TikZ, Palatino and the packages listed in Five.tex. Use two runs of pdflatex Five.tex in a copy.

* [certificate/README.md](certificate/README.md) gives the finite reduction, all rules, the complete child order and a short standalone command. The C++ verifier reads a text proof without importing the generator. It covers all three rows on p. 7.
* [audit5/README.md](audit5/README.md) supplies a separate Python derivation for the cover-five case, including a hand proof excluding packing two. Its certificate uses different initial cases and a binary format. This is an additional check within the same research effort.
* [examples/books.py](examples/books.py) checks gluings with 63 and 126 triangles, including local lower bounds and explicit optimizers. The smaller host and its witnesses are in books.json. [examples/three_books.py](examples/three_books.py) builds the 53-label example and checks the 20-label subfamily from p. 10.
* [examples/verify23.py](examples/verify23.py) checks every host triple, every forbidden neighbourhood walk, every candidate independent eleven, and all 64 odd completions in the obstruction. [examples/check.py](examples/check.py) separately computes independence and matching by recursion on the interaction graph. The obstruction and the reduced graph in suspect.txt come from the previous private threshold audit.
* [LITERATURE.md](LITERATURE.md) records the implications, retrieval limits and what is known. The new argument combines hand reasoning and checked finite deductions. It has no Lean certification or external referee report.
