# Cover five on five distinguished resources

## Exact finite lemma

A finite set of groups carries nonempty supports drawn from five colours. Repeated supports are allowed. There is an undirected graph of links on the groups with maximum degree at most two. Two distinct groups conflict if they have a common colour or a link. A cover may buy any whole colour class, both endpoints of a link, or any single group, at unit cost per purchase. An independent set has no conflicts.

Suppose the cover number is five. If independence is at most three, then it is exactly three, and there exist two vertex-disjoint cycles of groups of lengths 3 and either 3 or 5. Each step uses one common colour or its link, and all witnesses on the same cycle are distinct. Different cycles may use a common colour. Parallel links may be collapsed, since one link between two groups suffices and no cycle here has length two.

In the application, the two lifted cycles cost at most three above the link baselines, since 1 + 2 = 3. All group separations are by distinct groups. No extra saving from shortening the interior traversals is required.

## Two small deductions

Every colour has a singleton support, or buying the other four colours would suffice. Take one singleton group per colour. Whenever two of these are linked, some **additional** group has support contained in those two colours. Otherwise their link together with the other three colours would cover all.

If independence were at most two, the graph of links on our five representatives would be a 5-cycle or a triangle with a disjoint edge. Indeed maximum degree is at most two. In the triangle-free case a disjoint union of paths and even cycles has independence at least three, leaving only a 5-cycle. A triangle saturates three vertices and the remaining pair must be linked.

On the 5-cycle the additional group for any adjacent pair packs with two nonadjacent representatives outside that pair, since all cycle degrees are saturated. In the triangle case take any additional group supported within two triangle colours. The third triangle vertex is saturated, so to rule out an independent triple the additional group must link to both representatives of the separate edge. They have capacity for at most one additional group of this kind. One nonempty support cannot be contained in all three pairs of triangle colours. Both cases contradict the previous paragraph.

## Reduction to two finite trees

Only independence at most three is needed for the trees. The links on the five representatives contain a matching of size two or a triangle. Indeed, in a graph without either, all edges have a common endpoint or there are no edges. In either case four of the representatives would be independent. After relabelling the five colours, we may therefore begin with either links 01 and 23 or links 01, 02 and 12. Other links remain unspecified.

Each node specifies some distinct groups with their exact supports, and some links known to exist. It makes **no** assumptions about absent links or how many other groups might exist. The binary certificate records a proof at each node by one of the following rules.

* **Four-group rule.** Four specified groups have pairwise disjoint supports and no specified link between them. At least one of the six pairs must be linked in any completion, else there would be an independent four. Check one child for every possible such link with both specified degrees less than two. Zero children mean there is no completion.
* **Cover rule.** An explicit purchase of at most four units covers all specified groups. In a completion with cover number five, there must be a group outside the specified list avoiding all colours of this purchase. For every nonempty support avoiding those colours, check a child adding one group with precisely that support and with no links specified yet. The new support may duplicate another one. This rule imposes no cap on the number of groups.
* **Cycles rule.** Two specified disjoint cycles with the indicated lengths and witnesses prove the claim for every completion. Additional adjacencies do not invalidate them.

Induction on a verified finite tree proves the result. Neither a conjectured bound on the number of groups nor an assumed group-size distribution enters the reduction.

## Certificate and independent check

Run `python3 -ISB verify.py` in this directory using Python 3.10 or later. This only decodes and checks the recorded proof, in about 0.25 seconds on the originating machine. The independent generator `python3 -ISB generate.py` took about six seconds and may be rerun in a copy of the directory to regenerate the certificate. No network or external packages are used. The verification script checks every child prescribed by the local rules and requires the file to end immediately after the second complete tree.

The file `case5.bin.gz` contains two consecutive preorder trees, gzip compressed. Every field occupies one byte. Group indices begin at zero. Support and payment masks use the five low bits. A tag 0 gives four group indices followed by its children in the order of pairs of listed positions, skipping saturated pairs. A tag 1 gives a paid-colour mask, a count of link purchases, those pairs of group indices, and a child for each admissible nonzero support mask in increasing order. Uncovered specified groups are charged singly. A tag 3 or 5 closes the branch with two cycles, first of length three and then of the indicated length. Each cycle gives its vertex sequence followed by its step witnesses, 0 through 4 for a colour and 5 for the specific link between that step's endpoints.

| Initial links | Nodes | Four-group rule | Cover rule | Two triangles | Triangle and pentagon |
|---|---:|---:|---:|---:|---:|
| Two disjoint | 40,518 | 19,701 | 2,491 | 11,446 | 6,880 |
| Triangle | 7,059 | 3,021 | 332 | 2,809 | 897 |
| Total | 47,577 | 22,722 | 2,823 | 14,255 | 7,777 |

At most ten groups were ever specified in one node. This is an observation about the certificate, not a hypothesis on the systems covered.
