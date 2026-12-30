# Independent bounded labelled-transfer oracle

Baseline d39c4af63193487922048c73b99b8eb8ee6a1001. This is an executable, independent finite reference for the paper's Lemma 3 cycle criterion and the final witness checking part of Section 9. It does not import any manuscript code, certificate generator or checker. It accepts up to 24 selected labels and 48 host vertices. Its searches are exponential, not an implementation or proof of the manuscript's polynomial-time construction.

Inputs are labelled by list index in `triangles`; all vertices are nonnegative integers. Supply a JSON object with three keys: `edges` (full host edge list), `triangles` (selected distinct triangles in the host), and `exceptions` (a set of edges). Optionally provide `components` (list of lists of distinct selected-label indices), where a singleton is a representing edge and an odd list of length at least seven is the edge labels in cyclic order around a representing cycle. This form implicitly identifies a disjoint union of simple graphs, with no shared representing vertices between list elements.

The program checks actual host K4 and W5 absence using 3- and 5-cycles in open neighborhoods, triangle membership, distinct labels, the ordinary edge and label degree conditions, and the uniqueness of each adjacency witness. Independent memoized conflict-graph MIS and edge-cover branches compute exact optima on the bounded input. It enumerates witnessed simple odd cycles of length at most twice the packing plus one and searches for exactly the gap in pairwise disjoint cycles within Lemma 3's cost bound. A maximum independent family supplies unused singleton labels, and a separate component checker checks injection, incident-edge label adjacency, and both exact optimum counts. No inference from a failed cycle-criterion search to absence of *all* possible transfers is made in general. Six exceptions are intentionally accepted for the negative control, not the positive theorem's hypothesis.

Run:
```sh
python3 -B five-exceptions/referee-audit-2026-12-29/transfer_oracle.py --self-test
python3 -B five-exceptions/referee-audit-2026-12-29/transfer_oracle.py input.json
```

Python 3.12.16, exit zero:
```text
positive: 7 labels; optima (3, 4), transfer checked
positive: 19 labels; optima (8, 10), transfer checked
sharpness: 23 labels; optima (10,12), no disjoint witnessed cycles within budget among 43 candidates
PASS 3 invalid host/multiplicity cases and 2 duplicate-label and 2 false-incidence certificates rejected
```
The additional positive fixture combines two odd-rim wheels (of rim length seven and nine) with three triangles sharing one exceptional host edge. Supplied-certificate validation is also exercised. Negative inputs are a W5, a K4, and an ordinary side of multiplicity three. The sharp example is directly transcribed from the manuscript table; the finite reference independently confirms the two optima and failure of the witnessed-cycle criterion, while the manuscript's separate three-square argument rules out arbitrary simple labelled transfers.

This closes a useful bounded input/witness verification gap, not mathematical publication clearance. Corollary 7, Theorem 8, Corollary 9 formalization, primary prior-art/priority resolution and independent mathematical referee remain outstanding. No manuscript or archive is modified.
