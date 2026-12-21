"""Python 3.10+ checker for host23.json, independent of the search."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Do not disable assertions")
data = json.loads(Path(__file__).with_name("host23.json").read_text())
R = set(map(tuple, data["red"]))
B = set(map(tuple, data["blue"]))
V = range(15)
assert len(R) == len(data["red"]) == 17 and len(B) == len(data["blue"]) == 23
assert not (R & B) and R | B <= set(combinations(V, 2))


def edge(i, j):
    return (min(i, j), max(i, j))


def edges(t):
    return set(combinations(t, 2))


G = R | B
neighbours = [{v for v in V if edge(u, v) in G} for u in V]
for link in neighbours:
    # The link has neither a triangle nor a pentagon iff it has no
    # 5-step closed walk. This excludes both K4 and W5 at every hub.
    for start in link:
        layer = {start}
        for _ in range(5):
            layer = {v for u in layer for v in neighbours[u] & link}
        assert start not in layer

triangles = [t for t in combinations(V, 3) if edges(t) <= G]
assert len(triangles) == 23
multiplicity = Counter()
for t in triangles:
    assert len(edges(t) & R) == 1
    multiplicity.update(edges(t))
assert all(multiplicity[b] == 2 for b in B)
assert Counter(multiplicity[r] for r in R) == {1: 11, 2: 6}
order = [0, 2, 8, 10, 22, 21, 20, 19, 6, 7, 18, 16, 14, 11, 3, 1, 5, 13, 12, 15, 17, 9, 4]
T = [edges(triangles[i]) for i in order]
assert sorted(order) == list(range(23))
vertices = range(23)
rim = [edge(i, (i + 1) % 23) for i in vertices]
chords = [(0, 15), (1, 14), (7, 17), (8, 16), (12, 19), (13, 18)]
conflicts = {(i, j) for i, j in combinations(vertices, 2) if T[i] & T[j]}
assert conflicts == set(rim + chords)
cubic = {v for e in chords for v in e}
red_pairs = {(i, j) for i, j in conflicts if T[i] & T[j] & R}
core = [0, 15, 12, 19, 16, 14, 8, 7, 18, 17, 13, 1]
assert [list(triangles[order[x]]) for x in core] == data["core"]
assert red_pairs == set(chords) and {v for e in red_pairs for v in e} == cubic
print("Host and all 23 triangles verified. Repeated red pairs in cycle order:", sorted(red_pairs))

# Nu is at most 11 on a 23-cycle. An 11-set would have one gap of three
# and ten gaps of two, leaving only the following 23 possible sets.
for j in vertices:
    S = {(j + 2*t) % 23 for t in range(11)}
    assert any({a, b} <= S for a, b in chords)
I = {1, 3, 5, 7, 9, 11, 13, 16, 19, 22}
assert len(I) == 10 and not (conflicts & set(combinations(sorted(I), 2)))
# No host edge covers three triangles. Twelve alternating rim edges suffice.
cover = set().union(*(T[i] & T[(i+1) % 23] for i in range(0, 23, 2)))
assert len(cover) == 12 and all(t & cover for t in T)
print("Packing 10 and cover 12 verified.")

# Every even-degree edge set is determined by its chords and the last rim
# edge, since the degree equation at i determines the next rim edge.
# Exactly one completion is odd because the two differ by the odd rim.
supports = []
for mask in range(64):
    fixed = {e for j, e in enumerate(chords) if mask >> j & 1}
    odd = []
    for seed in range(2):
        chosen = fixed | ({rim[-1]} if seed else set())
        for i in range(22):
            if sum(i in e for e in chosen) % 2:
                chosen.add(rim[i])
        assert all(sum(i in e for e in chosen) % 2 == 0 for i in vertices)
        if len(chosen) % 2:
            odd.append({v for e in chosen for v in e})
    assert len(odd) == 1
    supports.extend(odd)
assert all(A & B for A, B in combinations(supports, 2))
assert not set.intersection(*supports)
print("Every pair of odd cycles meets. No single vertex hits all odd cycles.")
