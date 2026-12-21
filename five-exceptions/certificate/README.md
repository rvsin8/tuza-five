# Five-colour group lemma

For a finite family of groups assign each a nonempty subset of five colours. Distinct groups may carry identical subsets. Also allow an undirected graph of links on the groups with maximum degree two. A packing consists of groups which are pairwise disjoint in colours and unlinked. A cover uses colours, linked pairs and individual groups. A colour pays for all groups carrying it. A cycle requires distinct groups and a resource witnessing each step, either a shared colour or that pair's link. Consecutive witnesses must be distinct, including across the closing step. Two cycles are disjoint if they use distinct groups.

The finite certificate proves all three implications below. The arguments allow arbitrarily many groups. Parallel links can be treated as a single link because only incidence matters, and a simple cycle of length at least three cannot use a given pair twice.

| Maximum packing at most | Minimum cover at least | Consequence |
|---:|---:|---|
|2|4|Two disjoint triangles|
|2|5|Impossible|
|3|5|Two disjoint triangles, or a triangle and a pentagon disjoint from it|

No distinctness of witnesses on different cycles is asserted or required.

## Complete reduction

Reason by contradiction for each row, writing a for its packing bound and t for its cover bound. A partial record embeds in a hypothetical counterexample if it displays some distinct groups with exactly the indicated colour sets, and every recorded link is present. Unrecorded links are unrestricted. Repeated colour sets are always permitted. A proof tree excludes such an embedding.

If t=4, rename colours so those occurring as the entire set of some group are the first k colours, for one k from 0 through 5. Start with one such group per colour among the first k. For every pair among the remaining colours, include one group whose entire colour set equals that pair. Such a group exists because the complementary three colours do not cover everything, and neither singleton type of the pair is available. If t=5, every singleton type must occur since the other four colours cannot cover everything. Start with one of each. In all cases initially no links are recorded.

Each node uses one of four rules. Their validity concerns an arbitrary embedding, with no assumption that the current groups exhaust the counterexample.

* **I** exhibits a+1 distinct groups with disjoint colour sets and no recorded links among them. The packing bound forces a link within that list. Branch on every pair whose two recorded degrees are below two, inserting the chosen link. With fewer than two free groups there is no such branch and an embedding is impossible.
* **C** certifies a cover of all current groups with fewer than t resources. Some as-yet unseen group must avoid all colours used by this cover. Otherwise the same cover would suffice globally, since all recorded pairs still exist. Append a distinct new group, branching on **every** nonempty colour set avoiding the paid colours and obeying the restriction on singleton types. In particular a set already seen can occur again, and no size bound is imposed on the full family.
* **T** exhibits two disjoint triangles. This ends a branch for the first or third row.
* **P** exhibits a triangle and a disjoint pentagon. This ends a branch for the third row only.

Every putative counterexample must therefore embed some initial record and, from any internal record where it embeds, must admit an embedding into at least one child. No leaf is possible. The displayed finite trees establish termination by exhaustion. In particular the maximum of ten groups actually reached in a record is an observed statistic. No bound of ten on a counterexample is assumed. Both programs abort on storage overflow.

## Format and replay

Use Bash, gzip, C++17 and standard shell utilities. Run `bash run.sh`. It checks the supplied compressed certificate, then independently regenerates its uncompressed bytes and compares counts. The first part alone suffices for verification.

```
c++ -std=c++17 -O3 verify.cpp -o verify
gzip -dc groups.cert.gz | ./verify
```

The certificate is plain text after decompression. Each line is one node in preorder, starting with its rule. The eight roots, without headers, occur in table order, with k increasing in the first row. Initial groups are indexed by singleton colours in order followed by the required pairs in lexicographic order. Indices begin at zero.

* **I** lists group indices in increasing order, each given by a letter beginning with a for zero. Child pairs are in lexicographic order.
* **C** lists the paid colours, from a to e. To check the cost of the remaining groups, the verifier recursively takes one as an individual or pairs it with any remaining linked neighbour. This tests every partition. A covering family of pairs and singletons can be reduced to a partition at the same or lower cost by assigning each group to a single resource and shrinking overlaps to singletons. Child colour sets are in increasing bit-mask order with a the low bit. New indices follow the existing ones.
* **T** lists six indices, split into consecutive ordered triples. **P** lists eight indices, the first three forming the triangle. The verifier enumerates possible witnesses on all sides and checks consecutive distinctness, independently of the writer's triangle test by Hall's theorem.

The verifier neither imports the writer nor reruns its search for independent tuples or cycles. It checks the supplied claims, required children, and end-of-file. The expected output is `PASS 8 trees, 912210 nodes`. Exact counts per root are in groups.log.
