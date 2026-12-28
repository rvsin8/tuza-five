"""Cross-check the host table, contractions, split choices and family in Section 7.

The abstract 15-vertex graph tests the short form of the connectors.
It does not assert a triangle-host realisation. Python 3.10+, standard library.
"""
import json
from pathlib import Path
import re
from functools import cache
from itertools import combinations, product
from collections import Counter

if not __debug__:
    raise SystemExit("Assertions must be enabled. Run without -O.")
HOST = [(0,1,2),(0,2,6),(2,6,14),(2,13,14),(12,13,14),(9,12,13),
        (7,9,12),(7,8,9),(1,8,9),(1,9,11),(6,9,11),(5,6,11),
        (4,5,6),(3,4,6),(0,3,6),(0,1,3),(1,3,8),(3,7,8),
        (3,4,7),(4,5,7),(5,7,10),(2,7,10),(1,2,10)]

def edge(x,y):
    assert x != y
    return (min(x,y),max(x,y))

def cycle(path):
    return {edge(a,b) for a,b in zip(path,path[1:]+path[:1])}

def adjacency(n,E):
    N = [set() for _ in range(n)]
    for x,y in E:
        N[x].add(y)
        N[y].add(x)
    return N

def interaction(tris):
    vertices = set().union(*map(set,tris))
    assert vertices == set(range(len(vertices)))
    sides = [set(combinations(sorted(t),2)) for t in tris]
    counts = Counter(e for s in sides for e in s)
    assert max(counts.values()) == 2
    N = adjacency(len(vertices),counts)
    all_triangles = {t for t in combinations(range(len(N)),3)
                     if all(e in counts for e in combinations(t,2))}
    assert all_triangles == {tuple(sorted(t)) for t in tris}
    assert len(all_triangles) == len(tris)
    # Check connectedness and bipartiteness of every open neighbourhood.
    seen = {0}
    for _ in range(len(N)):
        seen |= {y for x in seen for y in N[x]}
    assert len(seen) == len(N)
    for U in N:
        colour = {}
        for x in U:
            if x in colour:
                continue
            stack = [x]
            colour[x] = 0
            while stack:
                v = stack.pop()
                for y in N[v] & U:
                    if y not in colour:
                        colour[y] = 1-colour[v]
                        stack.append(y)
                    assert colour[y] != colour[v]
    # An odd closed walk of length five in a neighborhood exists iff
    # that neighborhood contains a 3-cycle or 5-cycle.
    for U in N:
        for x in U:
            W = {x}
            for _ in range(5):
                W = {y for v in W for y in N[v] if y in U}
            assert x not in W
    return {edge(i,j) for i,j in combinations(range(len(tris)),2)
            if sides[i] & sides[j]}

def alpha(n,E):
    masks = [sum(1<<x for x in nbr) for nbr in adjacency(n,E)]
    @cache
    def visit(S):
        if not S: return 0
        i = (S & -S).bit_length()-1
        rem = S ^ (1<<i)
        return max(visit(rem),1+visit(rem & ~masks[i]))
    return visit((1<<n)-1)

def all_odd_cycles(n,E):
    # Start at the least vertex, choose one of the two orientations.
    N = adjacency(n,E)
    def dfs(s,path,used):
        for v in N[path[-1]]:
            if v == s and len(path)>=3 and len(path)%2 and path[1] < path[-1]:
                yield tuple(path)
            elif v > s and v not in used:
                yield from dfs(s,path+[v],used|{v})
    return [c for s in range(n) for c in dfs(s,[s],{s})]

def check_gap(n,E):
    assert cycle(list(range(n))) <= E
    assert len(E)-n+1 == 7
    assert Counter(map(len,adjacency(n,E))) == {3:12,2:n-12}
    assert n%2
    matching = n//2  # take alternate edges of the odd spanning rim
    a = alpha(n,E)
    odd = all_odd_cycles(n,E)
    assert odd and min(map(len,odd)) >= 5
    for x,y in combinations(odd,2):
        assert set(x) & set(y) and cycle(x) & cycle(y)
    assert (n-a)-matching == 2
    # triangle-free, so a minimum clique partition pairs a maximum matching
    print(f'n={n}, m={len(E)}, alpha={a}, vertex cover={n-a}, matching={matching}, '
          f'clique cover={n-matching}, odd circuits={len(odd)}, max disjoint=1')
    return odd

def short_graph(lengths):
    # Three squares along a Hamilton cycle with prescribed intervening gaps.
    a,b,c = lengths
    i,j,k = 1+a, 2+a+b, 3+a+b
    n = 9+a+b+c
    return n,cycle(list(range(n))) | {edge(x,y) for x,y in
               [(0,k+2),(1,k+1),(i,k+4),(i+1,k+3),(j,k+6),(k,k+5)]}

def t9():
    # 0,1,2 mean X,Y,Z. 3,...,8 mean 13,...,18.
    return cycle([0,1,2]) | cycle(list(range(3,9))) | {
        (0,4),(0,7),(1,3),(1,6),(2,5),(2,8)}

def core_test(E):
    # Contract degree-two triples successively, including previously merged blocks.
    blocks = {v:{v} for v in range(23)}
    for v in [2,4,6,9,11,20,22]:
        u,w = sorted(adjacency(23,E)[v])
        K = {u,v,w}
        assert edge(u,w) not in E
        blocks[u] |= blocks.pop(v) | blocks.pop(w)
        new = {edge(u if x in K else x,u if y in K else y) for x,y in E
               if not {x,y} <= K}
        assert len(new)==len(E)-2
        E = new
    partition = [set(range(1,8)),set(range(8,13)),{19,20,21,22,0}]
    partition += [{v} for v in range(13,19)]
    ids = {u:partition.index(S) for u,S in blocks.items()}
    assert {edge(ids[x],ids[y]) for x,y in E} == t9()
    assert alpha(9,t9()) == 3
    print('All 15 contracted edges agree with the L3 / T9 graph.')

def split_test():
    # At each corner partition four incident edges into two nonempty pairs.
    base = t9()
    N = adjacency(9,base)
    failed = 0
    for choices in product(range(3),repeat=3):
        left = []
        for v,b in enumerate(choices):
            a,c,d,e = sorted(N[v])
            left.append({a,[c,d,e][b]})
        def part(x,y):
            if x >= 3 or y in left[x]: return x
            return 9+2*x
        F = {edge(part(x,y),part(y,x)) for x,y in base}
        for v in range(3):
            F |= {edge(v,10+2*v),edge(9+2*v,10+2*v)}
        o = all_odd_cycles(15,F)
        obstruction = not any(set(x).isdisjoint(y) for x,y in combinations(o,2))
        assert obstruction == all(b != 0 for b in choices)
        assert alpha(15,F)==6
        failed += obstruction
    assert failed == 8
    print('Of 27 labelled corner splits, 8 prevent two vertex-disjoint odd cycles.')

def check_table():
    folder = Path(__file__).resolve().parent
    source = (folder.parent / 'Five.tex').read_text(encoding='utf-8')
    body = source.split(r'\label{tab:host}',1)[1].split(r'\end{table}',1)[0]
    records = re.findall(r'(\d+)\s*&\s*(\d+,\d+,\d+)\s*&\s*(\d+,\d+)',body)
    assert len(records) == 23
    rows = sorted((int(i),tuple(map(int,t.split(','))),tuple(map(int,e.split(','))))
                  for i,t,e in records)
    assert [(i,t) for i,t,e in rows] == list(enumerate(HOST))
    data = json.loads((folder/'host23.json').read_text(encoding='utf-8'))
    red = Counter(e for i,t,e in rows)
    assert set(red) == set(map(tuple,data['red']))
    assert Counter(red.values()) == {1:11,2:6}
    assert red[(2,13)] == 1
    blue = set(map(tuple,data['blue']))
    assert len(blue) == 23 and not blue.intersection(red)
    owners = {e:set() for e in blue}
    for i,t,e in rows:
        sides = set(combinations(t,2))
        assert sides & red.keys() == {e}
        for side in sides-{e}:
            owners[side].add(i)
    assert {edge(*v) for v in owners.values()} == cycle(list(range(23)))
    print('All 23 labels and red sides in the LaTeX table match the host and blue rim.')


def check_packing(F,r):
    indices = {1,3,5,7,9,11,13,16,19,22}
    chosen = {x if x<3 else x+2*r for x in indices if x!=3}
    chosen.update(range(3,4+2*r,2))
    assert len(chosen)==10+r
    assert all(not {x,y} <= chosen for x,y in F)


def main():
    check_table()
    N = adjacency(15,{e for t in HOST for e in combinations(t,2)})
    assert sum(map(len,N)) == 80
    expected = ['C4','P7','P7','C6','C4','P5','P8','P8',
                'C4','P7','P4','P4','P4','P4','P4']
    for U,shape in zip(N,expected):
        k=int(shape[1:])
        assert len(U)==k
        seen = {min(U)}
        for _ in range(k):
            seen |= {y for x in seen for y in N[x] & U}
        assert seen==U
        deg = sorted(len(N[v]&U) for v in U)
        assert deg==([2]*k if shape.startswith('C') else [1,1]+[2]*(k-2))
    print('Base host has 15 vertices, 40 edges and all 15 predicted neighborhoods.')
    T = interaction(HOST)
    check_packing(T,0)
    assert T == short_graph((6,4,4))[1]
    assert all(alpha(23,T-{xy})==11 for xy in T)
    odds = check_gap(23,T)
    assert len(odds)==48 and min(map(len,odds))==9
    for a,b,c,d in [(0,1,14,15),(7,8,16,17),(12,13,18,19)]:
        assert cycle([a,b,c,d]) <= T
    core_test(T)
    split_test()
    check_gap(*short_graph((2,2,2)))
    # Grow the private side 2--13 in label 3, always coning to vertex 14.
    for r in (*range(1,11),15,20,30,50,100):
        p = [2]+list(range(15,15+2*r))+[13]
        tris = HOST[:3]+[(x,y,14) for x,y in zip(p,p[1:])]+HOST[4:]
        F = interaction(tris)
        assert (len(tris),F) == short_graph((6+2*r,4,4))
        check_packing(F,r)
        check_gap(len(tris),F)
    print('All finite checks passed.')

if __name__=='__main__':
    main()
