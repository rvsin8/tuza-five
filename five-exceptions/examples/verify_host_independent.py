"""Independent host/resource replay for Sections 6, 7 and 9.1 (Dec 28 revision).

Construct the Section 6 families with symbolic vertex identities, then
recover ALL host triangles by neighbor intersection. Compute exact optima
using generic component-splitting branch recursion on the actual conflict
graph, not the wheel/path formulas or the original generator/checkers.
Use no external package. The only file input is the archived 63-triangle
host and its witnesses, plus the published 23-triangle obstruction.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import json


def edge(u, v):
    assert u != v
    return frozenset((u, v))


def sides(t):
    return frozenset(edge(u, v) for u, v in combinations(t, 2))


def bit_indices(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b


def components(mask, adj):
    while mask:
        todo = mask & -mask
        component = todo
        while todo:
            neighbors = 0
            for i in bit_indices(todo):
                neighbors |= adj[i]
            todo = neighbors & mask & ~component
            component |= todo
        yield component
        mask ^= component


def graph(rows, permitted):
    # Resource incidence induces pairs on all labels using that resource.
    owner = defaultdict(int)
    for i, row in enumerate(rows):
        for e in row & permitted:
            owner[e] |= 1 << i
    adj = [0] * len(rows)
    for mask in owner.values():
        for i in bit_indices(mask):
            adj[i] |= mask ^ (1 << i)
    return tuple(adj), owner


def independent(adj, mask=None):
    @lru_cache(None)
    def rec(U):
        if not U:
            return 0
        parts = tuple(components(U, adj))
        if len(parts) > 1:
            return sum(rec(X) for X in parts)
        v = max(bit_indices(U), key=lambda i: (adj[i] & U).bit_count())
        V = U ^ (1 << v)
        return max(rec(V), 1 + rec(V & ~adj[v]))
    return rec((1 << len(adj))-1 if mask is None else mask)


def matching(adj, mask):
    @lru_cache(None)
    def rec(U):
        if not U:
            return 0
        parts = tuple(components(U, adj))
        if len(parts) > 1:
            return sum(rec(X) for X in parts)
        v = min(bit_indices(U), key=lambda i: (adj[i] & U).bit_count())
        V = U ^ (1 << v)
        return max([rec(V)] + [1 + rec(V ^ (1 << w))
                               for w in bit_indices(adj[v] & V)])
    return rec(mask)


def exact_cover(rows, resources):
    # Enumerate which large book resources are paid for. All other resources
    # cover <=2 remaining labels. Pairing disjoint labels saves one resource
    # per matched pair relative to individual coverage; this is exact when
    # every residual label has an available resource.
    _, owners = graph(rows, resources)
    high = tuple(e for e, m in owners.items() if m.bit_count() > 2)
    low = resources - set(high)
    adj, _ = graph(rows, low)
    available = sum(1 << i for i, row in enumerate(rows) if row & low)
    N = (1 << len(rows)) - 1
    best = len(rows)
    for use in product((False, True), repeat=len(high)):
        covered = 0
        for take, e in zip(use, high):
            if take:
                covered |= owners[e]
        Q = N & ~covered
        if Q & ~available:
            continue
        best = min(best, sum(use) + Q.bit_count() - matching(adj, Q))
    return best


def host_triangles(E):
    N = defaultdict(set)
    for e in E:
        u, v = e
        N[u].add(v); N[v].add(u)
    F = {frozenset((u, v, w)) for e in E for u, v in [tuple(e)]
         for w in N[u] & N[v]}
    # Direct simple-cycle search in each open neighborhood (triangle / pentagon).
    def closes(start, path, allowed, order):
        if len(path) == order:
            return start in N[path[-1]]
        return any(closes(start, path + [w], allowed, order)
                   for w in (N[path[-1]] & allowed) - set(path))
    for u, link in N.items():
        for v in link:
            for k in (3, 5):
                assert not closes(v, [v], link, k), (u, v, k)
    return set(N), F


def check_host(red, blue, triangles=None, sharpness=False):
    E = red | blue
    assert not red & blue
    vertices, F = host_triangles(E)
    if triangles is not None:
        assert len(triangles) == len(set(triangles)) and set(triangles) == F
    rows = [sides(t) for t in F]
    assert all(len(r & red) == 1 for r in rows)
    counts = Counter(e for row in rows for e in row)
    assert set(counts) == E
    G, _ = graph(rows, E)
    B, _ = graph(rows, blue)
    assert len(tuple(components((1 << len(rows)) - 1, G))) == 1
    high = {e for e, m in counts.items() if m > 2}
    S = high | ({e for e in red if counts[e] > 1} if sharpness else set())
    assert len(S) <= (6 if sharpness else 5)
    assert all(counts[e] <= 2 for e in E-S)
    assert all(sum(counts[e] == 2 for e in row-S) <= 2 for row in rows)
    result = (len(vertices), len(E), len(F),
              independent(G), exact_cover(rows, E), independent(B))
    return result, counts, F


def check_transfer(circuits, isolated, F, nu, tau):
    labels = [t for C in circuits for t in C] + list(isolated)
    assert len(labels) == len(set(labels)) and set(labels) <= F
    for C in circuits:
        assert len(C) >= 7 and len(C) % 2
        assert all(sides(u) & sides(v) for u, v in zip(C, C[1:] + C[:1]))
    assert sum(len(C)//2 for C in circuits) + len(isolated) == nu
    assert sum(len(C)//2+1 for C in circuits) + len(isolated) == tau


def wheels(sizes):
    # Explicit symbolic names distinguish all fresh vertices except the
    # prescribed block-joining spokes. No numeric generator convention.
    v = 'center'
    red = set(); E = set(); groups = {}
    shared = {(0, 1): 'joinAB', (1, 1): 'joinAB',
              (1, 2): 'joinBC', (2, 1): 'joinBC'}
    for i, n in enumerate(sizes):
        h = f'base{i}'
        for j in range(n + 1):
            if j == 0:
                hub, rim = h, [v] + [f'main{i}.{z}' for z in range(6)]
                red.add(edge(h, v))
            else:
                hub = shared.get((i, j), f'aux{i}.{j}')
                rim = [h, v] + [f'rim{i}.{j}.{z}' for z in range(5)]
            labels = []
            for a, b in zip(rim, rim[1:] + rim[:1]):
                t = frozenset((hub, a, b))
                labels.append(t); E |= sides(t)
                if j or v not in (a, b):
                    red.add(edge(a, b))
            groups[i, j] = labels
    F = [t for labels in groups.values() for t in labels]
    result, counts, allF = check_host(red, E-red, F)
    w = 3 + sum(sizes)
    assert result[2:] == (7*w, 3*w, 3*w+3, 3*w+3)
    assert sorted(m for m in counts.values() if m > 2) == sorted([s+2 for s in sizes] + [4,4])
    C = [groups[i, 0] for i in range(3)]
    remaining = sorted(allF - {t for c in C for t in c}, key=lambda t: sorted(t))
    check_transfer(C, remaining[:3*(w-3)], allF, 3*w, 3*w+3)
    print('wheel counts', tuple(sizes), ':', result)
    return result


def three_books():
    # Declarative chain specification of the published 53-label example.
    owner = 'AABBAABBCCC'
    bases = {q: (q+'-L', q+'-R') for q in 'ABC'}
    tips = [f'tip{i}' for i in range(11)]
    red = {edge(*pair) for pair in bases.values()}
    marked = [frozenset((tips[i], *bases[q])) for i,q in enumerate(owner)]
    F = list(marked); paths = []
    layout = (([0,2,1,3],[5,5,5,5]), ([4,5,6,7,8,9,10],[6,3,6,3,6,6,3]))
    for j, (slots, lens) in enumerate(layout):
        for i, dest, length in zip(slots, slots[1:] + slots[:1], lens):
            L = (tips[i], bases[owner[i]][1])
            R = (bases[owner[dest]][0], tips[dest])
            if j:
                L = tuple(reversed(L)); R = tuple(reversed(R))
            middle = [f'chain{j}.{i}.{k}' for k in range(length-3)]
            seq = [*L, *middle, *R]
            inner = []
            for a, b, c in zip(seq, seq[1:], seq[2:]):
                red.add(edge(a,c)); inner.append(frozenset((a,b,c)))
            paths.append([marked[i], *inner, marked[dest]])
            F.extend(inner)
    E = set(e for t in F for e in sides(t))
    result, counts, allF = check_host(red, E-red, F)
    assert result == (37,98,53,24,26,26)
    assert sorted(m for e,m in counts.items() if e in red and m>1) == [3,4,4]
    # The first four paths are odd subdivisions between the four page tips.
    B, _ = graph([sides(t) for t in F], E-red)
    assert all(d.bit_count() == 2 for d in B)
    assert sorted(c.bit_count() for c in components((1<<len(F))-1,B)) == [20,33]
    C = paths[0] + paths[1][1:]
    D = paths[4]
    remain = sorted(allF - set(C+D), key=lambda t: sorted(t))
    check_transfer([C,D], remain[:16], allF, 24,26)
    sub = [t for p in paths[:4] for t in p[:-1]]
    assert len(sub) == len(set(sub)) == 20
    H,_ = graph([sides(t) for t in sub], E)
    expected = {(min(i,(i+1)%20),max(i,(i+1)%20)) for i in range(20)} | {(0,10),(5,15)}
    found = {(i,j) for i,a in enumerate(H) for j in bit_indices(a) if i<j}
    assert found == expected and independent(H) == 9
    cycles = odd_cycles(H)
    assert cycles and all(c.bit_count()==11 for c in cycles)
    assert all(x & y for x,y in combinations(cycles,2))
    # A circuit cover can be made vertex-disjoint by the paper's normalization.
    full = (1<<20)-1
    optimum = min([20-matching(H,full)] +
                  [5+(full^c).bit_count()-matching(H,full^c) for c in cycles])
    assert optimum == 10
    print('three books:', result, '; induced 20-label alpha=9, circuit cost=10')


def odd_cycles(adj):
    # Up to orientation; this returns unique vertex sets, adequate for
    # testing vertex disjointness and the residual vertex-cover cost.
    out = set()
    for s in range(len(adj)):
        def visit(v, path, count):
            if count >= 3 and count % 2 and adj[v] & (1<<s):
                out.add(path)
            for u in bit_indices(adj[v] & ~path & ~((1<<(s+1))-1)):
                visit(u, path | (1<<u), count+1)
        visit(s, 1<<s, 1)
    return out


def archived_books(data):
    red,blue = ({frozenset(e) for e in data[c]} for c in ('red','blue'))
    result,_,F = check_host(red,blue)
    assert result == (56,118,63,27,30,30)
    for field, permitted, count in (('packing',red|blue,27),('blue_matching',blue,30)):
        pack = [frozenset(t) for t in data[field]]
        assert len(pack) == len(set(pack)) == count and set(pack) <= F
        assert all(not (sides(x) & sides(y) & permitted) for x,y in combinations(pack,2))
    cover = {frozenset(e) for e in data['cover']}
    assert len(cover) == 30 and cover <= red|blue and all(sides(t)&cover for t in F)
    print('archived 63-label host and all explicit witnesses:', result)


def sharp(data):
    red,blue = ({frozenset(e) for e in data[c]} for c in ('red','blue'))
    result,counts,F = check_host(red,blue,sharpness=True)
    assert result[:5] == (15,40,23,10,12)
    assert sorted(Counter(counts.values()).items()) == [(1,11),(2,29)]
    rows = [sides(t) for t in F]
    G,owners = graph(rows,red|blue)
    cubic = sum(1<<i for i,a in enumerate(G) if a.bit_count()==3)
    assert cubic.bit_count() == 12 and max(a.bit_count() for a in G) == 3
    assert all(not G[i]&G[j] for i,a in enumerate(G) for j in bit_indices(a))
    forced = {e for e in red if counts[e]==2}
    assert len(forced)==6
    covered = 0
    for e in forced:
        covered |= owners[e]
    assert cubic & ~covered == 0
    # Each exceptional resource can cover at most two cubic labels, so
    # six suffice and are necessary, even without the red designation.
    assert sum(a.bit_count() for a in G)//2 - len(G) + 1 == 7
    assert matching(G, (1<<len(G))-1) == 11
    assert len(G) - independent(G) == 13
    cycles = odd_cycles(G)
    assert cycles and not any(not x&y for x,y in combinations(cycles,2))
    assert not __import__('functools').reduce(int.__and__,cycles)
    print('sharp host:', result, '; exception minimum=6, intersecting odd-cycle supports=',len(cycles))


def main(folder):
    if not __debug__:
        raise SystemExit('Enable assertions.')
    assert wheels((2,2,2)) == (56,118,63,27,30,30)
    assert wheels((5,3,7)) == (110,235,126,54,57,57)
    book = json.loads((folder/'books.json').read_text())
    archived_books(book)
    three_books()
    witness = json.loads((folder/'host23.json').read_text())
    sharp(witness)
    # Deliberate corruptions test rejection, not mathematical correctness.
    controls = [
        (archived_books, dict(book, packing=[book['packing'][0]]+book['packing'][:-1])),
        (archived_books, dict(book, cover=book['cover'][:-1])),
        (sharp, dict(witness, blue=witness['blue'][:-1])),
    ]
    for verify, bad in controls:
        try:
            verify(bad)
        except AssertionError:
            continue
        raise AssertionError('Malformed host or witness was accepted')
    print('Rejected 3 deliberately corrupted inputs.')
    print('PASS: four host instances and archived explicit witnesses')


if __name__ == '__main__':
    main(Path(__file__).resolve().parent)
