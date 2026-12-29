# Revised manuscript clearance supplement (29 December 2026)

**Pinned revised manuscript:** `b2cc45354fe779621f2b3913f816ed40f4a04ab8`, 28 December revision. **Current base:** `9bb723fffd75ace14a3986cd0b325d9c68357718`, including the additive independent host replay. This is an AI-assisted internal technical review, not an external referee report.

## A. Original audit obligations, checked against the revised text

The [December 25 proof obligation ledger](referee-audit-2026-12-25/PROOF_OBLIGATIONS.md) concerns an earlier revision. Its explicitly deferred or qualified tasks now stand as follows.

| Obligation | Current finding |
|---|---|
| §3.1 all-even circuits | **(a)** Now explicit: starting at a mark, marks are at even positions, odd positions yield the independent baseline, and alternating edges pair the entire circuit. Includes a single mark on an even circuit. |
| §3.2 parallel links and retained lifting contacts | **(a)** Current text keeps an actual odd interval and both contact marks. Replacing parallel adjacency witnesses by one abstract pair is sound for the simple cycles used by the finite lemma; a chosen pair can be realized by a single retained interval. It neither asserts two distinct group vertices for a duplicate nor creates a two-edge cycle. |
| §5 record embeddings, repeated supports, I/C/T/P coverage | **(a)** Current wording explicitly preserves exact-support indices and recorded links, while allowing extra groups/links. For q=4 absence of a pair among nonsingleton colors allows the other three colors to cover everything; for q=5 missing singleton would allow a four-color cover. I branches all still-possible pair insertions, since an independent tuple in a putative counterexample must contain an additional conflict; disjoint supports exclude a color conflict. C keeps the paid colors fixed and appends a missing distinct group whose support avoids them; every allowed support is branched. Terminals are monotone under additional groups/links. Current exact proof bytes independently replayed (Section C). |
| §6 wheel and 53-label reconstructions | **(a)** Closed by the separate [independent reconstruction report](INDEPENDENT_HOST_REPLAY_2026-12-29.md); exact optima and actual witness incidences checked. |
| §7 odd rim cover wording | **(a)** Now eleven consecutive disjoint pairs and a final label, exactly twelve resources. |
| Earlier §8.1, now §9.1 | **(a)** Normalization remains valid; overlapping odd cycles can drop one to a matching covering its other vertices, chorded odd cycles shorten with the leftover path paired. The 20-label subfamily is independently checked to have independence 9 and minimum circuit-cover cost 10. Application remains limited to the specified classical premise and does not settle priority. |
| Earlier §8.2, now §9.2 polynomial construction | **(a)** Explicit upper bounds and witness recovery now stated. There are at most O(n^10) candidate sets of up to five host edges, each scanned against f labels; host exclusion checks at most six vertices. Group searches use at most nine positions and a constant witness menu of five colors/two links. Contact properties depend on at most linear scans of actual label chains; even if an abstract group has two uses, test disjointness on its lifted labels. The O((f+1)^10) term accommodates nine choices followed by scans. No need to count the fixed proof tree as input-dependent running time. This is a conservative algorithmic bound, not a claim that a complete standalone implementation of the general construction has shipped. |

## B. New Section 8: cycle-rank six theorem, proof reconstruction

1. **(a), Theorem 8 minimality reductions.** All quantities used in the component reduction are additive. For positive gap one, König's theorem rules out bipartiteness and a shortest odd cycle is induced; the alternating independent set in that cycle bounds its requested cost. For a minimal counterexample, deleting an edge while retaining independence cannot reduce the gap because matching cannot increase. Deleting a vertex that reduces the matching by one also cannot reduce the gap: its minimum vertex cover drops by at most one. In both reductions the smaller graph's independence is at most the original independence, and selecting only the needed number of cycles retains the bound. Thus every edge is independence-critical and every vertex can be absent from a maximum matching.
2. **(a), cited structural dependencies.** In [Gallai 1964, pp. 401–402, Satz (E.1)](https://real.mtak.hu/189486/1/cut_MATKUTINT_1964_3_pp401_-_413.pdf), the components induced by vertices which may be exposed by a maximum matching are factor-critical. Here every vertex is such a vertex and the graph is connected, so the graph itself is factor-critical, n=2μ+1. The paper's degree-two reduction is exactly the case covered by [Fiorini and Joret, Lemma 1, p. 2](https://arxiv.org/pdf/0712.3956). Its conditions (connected independence-critical graph, order at least four) hold, and it gives the needed nonadjacency, unique common neighbor and preservation of criticality. No stronger classification theorem is assumed for the core.
3. **(a), preservation and core bound.** Contracting the two edges at a degree-two vertex loses precisely two vertices and two edges because its neighbors are nonadjacent and have no second common neighbor. An old stable set meeting the triple in both neighbors can replace them by the merged vertex, and otherwise loses at most one vertex when discarding the intersection with the triple. Conversely, a new stable set containing the merged vertex gains one by restoring both neighbors; one avoiding the vertex may add the old center. Thus independence falls by one and defect is unchanged. At every intermediate graph alpha≥1 and defect≥3 ensure order≥5. The final minimum-degree-three core has odd order q, with 3q≤2m≤2q+10, hence q=5,7,9. Defect≥5 would give alpha≤0 at q=5, alpha≤1 forcing K7 at q=7, or alpha≤2 at q=9 forcing a triangle-free complement and at most 20 complement edges by Mantel. The last gives m≥16 rather than m≤14. Therefore defect=3, d=2 and alpha=(q−3)/2.
4. **(a), core cycles.** At q=5 the core is K5. Otherwise odd q and minimum degree three force a vertex of degree≥4, whose neighbors cannot be independent when alpha≤3. This yields a triangle X. If the remainder is not bipartite, it supplies an odd cycle disjoint from X. Otherwise each part has size alpha, because together they have q−3 vertices. Every vertex of X must meet both parts or extend an independent part. Consequently triangle vertices all have degree≥4 and 3q+3≤2m≤2q+10. Necessarily q=7, equality holds, and the complement of X has parts of size two and exactly three edges, forming a four-vertex path a-b-c-e. The leaf a has two neighbors in X, forming the first new triangle. The remaining vertex of X misses a, but meets c and either b or e; both b and e adjacent to c. This gives a second, vertex-disjoint triangle. No finite graph census is used for this inference.
5. **(a), reversing contractions.** An old vertex splits into a length-two path; each old neighbor belongs to precisely one end. A cycle through the vertex either uses the same end or traverses the two new edges. Its parity is unchanged; disjoint cycles remain disjoint. From K5, before a 2+2 split of a degree-four branch, every split adds two vertices on an existing branch path; all ten paths remain odd. At the first 2+2 split, choose the two K5 triangles corresponding to the two pairs of neighbors at that branch; their lifted cycles now use different end vertices and different branch-path interiors. They are vertex-disjoint and odd. Further splits preserve this. If no 2+2 split occurs, all five degree-four branches survive; two K5 triangles sharing just the chosen corner lift to edge-disjoint odd cycles, meeting that corner only. This is sufficient for the general result and impossible in the subcubic case.
6. **(a), cost and corollaries.** In the subcubic case the two lifted odd cycles have even combined length at most n−1 since n is odd. Their cost is at most (n−3)/2=alpha. The rank-seven witness has 29 edges on 23 vertices, gap 13−11=2, but only one edge-disjoint odd cycle can be chosen: edge-disjoint cycles in a subcubic graph cannot meet. In a triangle-free interaction graph at most ten cubic labels arise from five exceptional host edges (all multiplicities then at most two), hence rank≤6 componentwise. Otherwise deleting two vertices of an interaction triangle increases the matching by at least one upon restoration and the vertex cover by at most two. The triangle adds one edge-disjoint odd cycle because its edges are absent from the smaller graph. Induction gives the corollary. Under multiplicity two, theta=n−mu and the named-cycle condition is automatic, recovering the labelled transfer by the existing budget lemma.

No contradiction was found in this revised hand argument. The result does depend on the cited structural and extremal theorems; no formalization of this particular proof or claim of priority follows.

## C. Exact current finite certificates independently replayed

The earlier referee's [standalone verifier](referee-audit-2026-12-25/independent_verifier.py), with no imports from the manuscript's generator, was executed in Python 3.12.16. In the read-only audit environment the compressed GitHub blobs were streamed to the process and independently SHA-256 checked before decompression, then passed unchanged to the verifier's TextVerifier and BinaryVerifier. The current manifest hashes matched:

- `certificate/groups.cert.gz`: 972,862 bytes, `a74cdc13cd4655896a7d210e3daabd8f3b98a79a24ff2ddea9155cac36bbc660`.
- `audit5/case5.bin.gz`: 61,623 bytes, `8e5080fa22098141ff9f27285b0062c24c4332bbf2106fd5aa681842989b22b9`.

```text
PASS boundary checks: components, duplicate supports, saturation, witnesses
TEXT [(2, 4, 0, 1), (2, 4, 1, 25), (2, 4, 2, 1109), (2, 4, 3, 7326), (2, 4, 4, 6532), (2, 4, 5, 2062), (2, 5, 5, 403), (3, 5, 5, 894752)] 912210 10 {'T': 368117, 'I': 376031, 'C': 76657, 'P': 91405}
BINARY [40518, 7059] 47577 10 {1: 2823, 0: 22722, 5: 7777, 3: 14255}
REJECT invalid cover at first C cover expense
REJECT duplicate terminal labels cycle indices
REJECT invalid binary opcode invalid binary tag
PASS current certificate replay; seconds 9.134
```

For a normal checkout, run:

```sh
cd five-exceptions
sha256sum -c SHA256SUMS
python3 -ISB referee-audit-2026-12-25/independent_verifier.py . --mutate
python3 -ISB examples/verify_host_independent.py
python3 -ISB examples/verify_rank.py
```

This pass verified both full independent reader traversals and three targeted corruptions; it did not rerun the generators, C++ checker, all negative controls or the entire manifest. The certificate bytes themselves are unchanged from the archived proof. Do not count these nodes as new discoveries.

## D. Residual obligations and recommendation

The documented internal exposition/complexity omissions and example-audit omission are now addressed; the new rank-six proof has received a separate reconstruction and its main cited dependencies were inspected. The exact current manuscript and archives have not been rewritten. The substantive remaining limitations are independent **human** mathematical review, originality/priority across the breadth of the literature (including exact interpretation of older primary results), full formal verification of the revised hand argument if claimed, and a journal's authorship/disclosure and submission requirements. Those are not interchangeable with an additional code replay. The preprint is a strong candidate for external specialist review; publication readiness and mathematical priority remain distinct and unsettled.
