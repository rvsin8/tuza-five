# CERTIFICATE_AUDIT.md
## Independent referee: Lemma 6
Audit of `rvsin8/tuza-five` at commit `3be78abedb25d7fffb2246ae2073a6f1a816d2ce`. Manuscript `five-exceptions/Five.tex`, section 5 (lines 490–557), Lemma “Five colours” (label lem:finite), Table 2. No manuscript or tracked file was edited.

### Conclusion
(a) VERIFIED — The finite abstract group lemma is proved by sound case trees. The independent reviewer verified ALL eight C++ certificate trees (912,210 nodes) and both Python binary trees (47,577 nodes). The original generators reproduced the uncompressed bytes, and both original and independent checkers rejected deliberately malformed copies. This is not a proof of the entire manuscript by itself: the reduction to groups, lifting, cost accounting, and other cases have their own obligations.

### Hand audit of abstract proof rules
1. (a) VERIFIED — Root generation, Five.tex 525–532. An embedding is an injection from recorded vertices into actual groups preserving exact nonempty support and every recorded link (not reflecting missing links). For q=4, relabel so exactly the k colours with present singleton supports are first. For any pair among the other colours, the complementary three colours are not a cover; some group avoids them, so its support lies within that pair. Neither singleton type is available, so the group has exactly the two-element support. These representatives have distinct supports, hence can be chosen as distinct groups. Every hypothetical counterexample admits at least one of the six roots. For q=5, absence of any singleton means four colours cover all groups, contradiction; thus all five singleton roots are forced. Unrecorded links are unrestricted throughout.

2. (a) VERIFIED — Rule I, Five.tex 534–536; verify.cpp 93–104. The p+1 selected groups have pairwise disjoint supports and no recorded mutual link. In an embedding, packing ≤p requires at least one actual link between these groups. It cannot use an endpoint already of recorded degree two (two distinct actual neighbouring groups). All candidate pairs with two unsaturated endpoints are enumerated, so some child embeds. A zero-child I node rules out the embedding. Adding a link does not remove other recorded links or impose nonlinks. The simple link graph has degree at most two at every state.

3. (a) VERIFIED — Rule C, Five.tex 537–541; verify.cpp 66–84. A cover of recorded groups by <q resources consists of paid colours, recorded linked pairs, and individual groups. These resources extend as concrete resources in a completion; since q is a lower bound on global cover, their union misses a group. Every recorded group is covered, so the missed group is not the image of one previously recorded. Its exact nonempty mask avoids every paid colour. Its mask may duplicate an existing one, and the q=4 singleton condition is a global restriction inherited from its root: new singleton types cannot lie outside the first k. The enumerated 31 masks, filtered by paid colours and singleton restriction, therefore include the new group's exact support. Appending it with no specified links is valid even if it is actually linked to recorded or unseen groups. No bound on the number of unseen groups is presumed.
   For a fixed paid set, minimum extra cover cost of the uncovered induced link graph is |U| − maximum matching. Proof: restrict a cover to uncovered vertices, assign each vertex to one covering resource, shrink overlapping pairs to singletons or delete unused resources. This yields a partition into linked pairs and singletons with no higher cost. Conversely, such a partition gives a cover. The remaining graph has maximum degree two, so each component is a path, cycle, or singleton and has maximum matching floor(n/2), giving total extra cost sum ceil(n/2). I used this latter formula to avoid importing the writer's or author's checker's recursive residual-cover search.

4. (a) VERIFIED — Terminal rules T/P, Five.tex 542–545; verify.cpp 106–109. The indices of the cycles are all distinct. Each specified edge has a witness: intersecting support colour or recorded link; consecutive witnesses differ, including wraparound. Extra links or groups cannot remove a valid cycle. The row (p,q)=(2,4) permits two triangles; (3,5) permits triangles or triangle+pentagon; (2,5) permits no cycle leaf. C++ guard cover==packing+2 plus P=>packing==3 enforces exactly these possibilities.

5. (a) VERIFIED — Termination, Five.tex 547–557. The finite preorder tree exhausts required children. An embedding at a root must extend to at least one child at every internal record; each terminal contradicts the counterexample assumption. Finite depth suffices; no theorem-side cardinality cap is used. The 10-group maximum is an observation. The C++ array accommodates 26 groups and guarded append; it fails rather than assuming a case impossible at that cap.

6. (a) VERIFIED — Host model domain, §§2.1, 3.1–3.2 (Five.tex 193–309), as distinct from full proof of the interval bounds. B has degree ≤2 under Theorem 1's second hypothesis. Groups are maximal chains joined by even intervals after all-even circuits have been set aside. Each chain has at most two external odd-interval incidences; a singleton group has at most two ordinary adjacencies. Invalid self-link/repeated-colour groups are set aside, leaving distinct groups with nonempty support. Two groups may have identical support; they remain distinct vertices. Multiple links with the same endpoints can be collapsed: packing and covering depend only on existence of an endpoint pair, and a simple group cycle of length ≥3 uses any endpoint pair at most once. Selecting a representative actual link suffices, and group-disjoint cycles cannot compete for a given endpoint pair. Thus the simple abstract model admits all such valid groups, not just a generated subclass. Lifting and baseline validity are separately audited.

7. (a) VERIFIED — Binary certificate roots, audit5/README.md and audit5/verify.py 69–75. The five singleton groups have a link graph of max degree two and cannot pack an independent four under p=3. If no matching of size two and no triangle, every link meets every other and the edges share a common vertex (or graph has no links). Removing that vertex leaves four independent representatives, contradiction. Relabel to roots with two disjoint links or a triangle. Binary rules check distinct group indices, explicit pair purchases, every admissible fresh support, and explicit cycle witnesses. Their all-distinct-witness requirement for each cycle is stronger than consecutive-distinctness and hence sound.

8. (c) EXPOSITION — The C++ checker charges repeated paid letters separately while the mathematical resource set naturally has no duplicates (verify.cpp 67–78). This can only overcount a cover and reject otherwise valid proof records; it cannot forge an under-budget cover. The standalone reviewer requires distinct letters. The Python verifier deliberately rejects `-O` because it uses assertions; my verifier uses explicit validation exceptions. These are checker engineering/presentation details, not mathematical counterexamples.

### Reproduction and independent implementation
Environment: Linux x86_64 kernel 6.18.64, GCC 14.2.0 (Debian 14.2.0-19), Python 3.12.16, gzip 1.13, Bash 5.2.37. Clean shallow clone pinned to the exact HEAD above; `git status --short` blank before and after. 31/31 archived file hashes verified. Original `bash reproduce.sh`: exit0, elapsed 15.294 s (concurrent independent checker). Original checker and regenerated C++ text byte comparison passed; binary tree regenerated identically after decompression. Example tests also replayed but do not substitute for a hand theorem audit.

The standalone `independent_verifier.py` imports no source from the repository. It reads the formats documented by the repository, using an immutable support tuple and set of undirected link pairs. It independently recomputes the admissible child branches and cycle-witness products, using component-wise exact maximum matching for C. It verifies both supplied formats and enforces complete consumption. On this environment normal verification and boundary tests completed in 12.312 s; with independent mutation checks, elapsed 35.518 s, exit0.

| p | q | k | independent text nodes |
|---:|---:|---:|---:|
|2|4|0|1|
|2|4|1|25|
|2|4|2|1,109|
|2|4|3|7,326|
|2|4|4|6,532|
|2|4|5|2,062|
|2|5|5|403|
|3|5|5|894,752|
| | |Total|912,210|

Text counts by opcode: T 368,117; I 376,031; C 76,657; P 91,405. Maximum groups 10.
Binary roots: 40,518 and 7,059, total 47,577; max groups 10; tags: 1 2,823; 0 22,722; 5 7,777; 3 14,255.

### Mutation tests
Independent checker: all 11 malformed inputs rejected: deleted initial root; unknown text opcode; duplicated triangle vertex; out-of-range index; overbudget colour purchase; omitted final node; trailing node; invalid binary tag; missing final byte; trailing binary byte; fake binary triangle terminal. Boundary tests on component matching, duplicated supports, saturation, rainbow and repeated adjacent colour witnesses also passed.

Original checkers replayed unchanged in temporary scratch. Text baseline exit0; original C++ rejected 7 corrupted copies with exit -6 (aborted after explicit invalid proof exception): unknown tag (line 1), duplicated cycle label (line 1), impossible q4 payment (line 28), first child removed from C node `Ccd` (failure line 31), bogus cycle terminal in impossibility root (line 17056), missing final node (line 912210), trailing node (line 912210). Original Python accepted valid binary baseline and rejected all 4 malformed copies (unknown tag, duplicate terminal vertex, missing final byte, trailing byte) with exit1. No core dump generated; no tracked file changed.

These selected mutations establish fail-closed behaviour for those specific malformed certificates, not exhaustive parser security/fuzzing.

### Reproduction commands
From a clean clone pinned to 3be78abedb25d7fffb2246ae2073a6f1a816d2ce and a directory containing independent scripts:
```bash
git clone https://github.com/rvsin8/tuza-five.git repo
git -C repo checkout --detach 3be78abedb25d7fffb2246ae2073a6f1a816d2ce
(cd repo/five-exceptions && sha256sum -c SHA256SUMS && bash reproduce.sh)
python3 -ISB independent_verifier.py repo/five-exceptions --mutate
python3 -ISB author_corruptions.py repo/five-exceptions
sha256sum -c AUDIT_SHA256SUMS
git -C repo status --short
```
The audit SHA256 manifest refers to the archived original run logs; elapsed times and temporary filenames will differ on a fresh replay. Archive comparison should verify input identities and the asserted counts and exits, rather than requiring identical log timestamps.

### Input SHA-256
- certificate/groups.cert.gz: a74cdc13cd4655896a7d210e3daabd8f3b98a79a24ff2ddea9155cac36bbc660
- certificate/verify.cpp: a79909bc77a09800d7373b2e6524c5aba87bf79a2b783b2f8dda9990fa462664
- certificate/groups.cpp: 6ea46bac91a3bea6986b463b63499aef929611ab7a3439ee907278a238d84473
- audit5/case5.bin.gz: 8e5080fa22098141ff9f27285b0062c24c4332bbf2106fd5aa681842989b22b9
- audit5/verify.py: ff5442497ff6f9c1726b4733472c0be5b1238b1d888d522c0c861f04f29990e8
- audit5/generate.py: db0b69c04959cd00b34e4175f1d1ad48ddf29fb451ff751df18bddd1a6bf6da7

### Verdict for certificate scope
Verified, no blocking proof or soundness gap detected in Lemma 6 itself. This verdict does not cover novelty, Lemma 3 or 4, the split-group case analysis, complexity claims, or external mathematical review.

