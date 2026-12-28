#!/usr/bin/env python3
"""Independent finite verification of the 53-label example, Five.tex §6.2.
This file does not import or execute the author's verifier.
Input parameters are transcribed from examples/three_books.py.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
if not __debug__:
    raise RuntimeError('Assertions must remain enabled')

base = ((11,12),(13,14),(15,16))
color = (0,0,1,1,0,0,1,1,2,2,2)
plans = (
    ((0,2,1,3),(5,5,5,5)),
    ((4,5,6,7,8,9,10),(6,3,6,3,6,6,3)),
)
def pair(u,v):
    return tuple(sorted((u,v)))
def edge_set(t):
    return set(combinations(sorted(t),2))
def bits(s):
    while s:
        b=s&-s
        yield b.bit_length()-1
        s-=b

# Construct the host from edge-unions of base triangles and strip triples.
# Re-enumerate *all* its triangles rather than assume the specification complete.
tri=[tuple(sorted((i,*base[c]))) for i,c in enumerate(color)]
red=set(base)
fresh=17
strip_rows=[]
for component,(tips,lengths) in enumerate(plans):
    for j,L in enumerate(lengths):
        x,y=tips[j],tips[(j+1)%len(tips)]
        u,v=base[color[x]][1],base[color[y]][0]
        inner=list(range(fresh,fresh+L-3))
        fresh+=len(inner)
        sequence=([x,u]+inner+[v,y] if component==0 else [u,x]+inner+[y,v])
        ids=[x]
        for a,b,c in zip(sequence,sequence[1:],sequence[2:]):
            ids.append(len(tri))
            tri.append(tuple(sorted((a,b,c))))
            red.add(pair(a,c))
        strip_rows.append(ids+[y])
es=set().union(*(edge_set(t) for t in tri))
V=set(range(fresh))
real_tri=[q for q in combinations(sorted(V),3) if edge_set(q)<=es]
assert len(tri)==len(set(tri)) and set(real_tri)==set(tri)
assert (len(V),len(es),len(tri))==(37,98,53)
neighbors={v:{u for u in V if pair(u,v) in es} for v in V}

# K4 and W5 exclusion: exact explicit neighbourhood triples and 5-cycles.
for hub,ns in neighbors.items():
    assert not any(edge_set(q)<=es for q in combinations(ns,3))
    def cycle5(path):
        if len(path)==5:
            return path[-1] in neighbors[path[0]]
        return any(cycle5(path+[w]) for w in (ns & neighbors[path[-1]])-set(path))
    assert not any(cycle5([u]) for u in ns)

# Reconstruct edge-sharing and individual edge-cover masks.
by_edge=defaultdict(list)
for i,t in enumerate(tri):
    assert len(edge_set(t)&red)==1
    for e in edge_set(t):by_edge[e].append(i)
blue=es-red
assert [len(by_edge[e]) for e in base]==[4,4,3]
assert all(len(by_edge[e])==1 for e in red-set(base))
assert all(len(by_edge[e])==2 for e in blue)
edge_masks={e:sum(1<<i for i in by_edge[e]) for e in sorted(es)}
masks=list(edge_masks.values())
options=[[] for i in tri]
for mask in masks:
    for i in bits(mask):options[i].append(mask)
N=len(tri)
adj=[0]*N
for i,choices in enumerate(options):
    for mask in choices:adj[i]|=mask
    adj[i]&=~(1<<i)

# Decompose state into connected components of the current interaction graph.
def components(state):
    while state:
        todo=state&-state
        seen=todo
        while todo:
            v=(todo&-todo).bit_length()-1
            todo&=todo-1
            new=adj[v]&state&~seen
            seen|=new
            todo|=new
        yield seen
        state &= ~seen

# Direct conflict-graph branch recursion (unmarked/marked agnostic).
@lru_cache(None)
def pack(s):
    if not s:return 0
    comp=list(components(s))
    if len(comp)>1:return sum(pack(u) for u in comp)
    v=max(bits(s),key=lambda i:(adj[i]&s).bit_count())
    bit=1<<v
    return max(pack(s&~bit),1+pack(s&~bit&~adj[v]))
# Direct edge hitting-set recursion; each selected triangle needs one of its
# three actual host edges. Remove all labels incident to that edge.
@lru_cache(None)
def cover(s):
    if not s:return 0
    comp=list(components(s))
    if len(comp)>1:return sum(cover(u) for u in comp)
    v=min(bits(s),key=lambda i:len(set(m&s for m in options[i])))
    return 1+min(cover(s&~m) for m in options[v])

all_labels=(1<<N)-1
assert len(list(components(all_labels)))==1
nu=pack(all_labels)
tau=cover(all_labels)
assert (nu,tau)==(24,26)
def pack_witness(s):
    if not s:return []
    v=max(bits(s),key=lambda i:(adj[i]&s).bit_count())
    remaining=s&~(1<<v)&~adj[v]
    if pack(s)==1+pack(remaining):
        return [v]+pack_witness(remaining)
    return pack_witness(s&~(1<<v))
def cover_witness(s):
    if not s:return []
    v=min(bits(s),key=lambda i:len(set(m&s for m in options[i])))
    e=next(e for e,m in edge_masks.items() if m>>v&1 and cover(s)==1+cover(s&~m))
    return [e]+cover_witness(s&~edge_masks[e])
p=pack_witness(all_labels)
q=cover_witness(all_labels)
assert len(set(p))==nu and all(not (adj[u]>>v&1) for u,v in combinations(p,2))
assert len(set(q))==tau and all(edge_set(t)&set(q) for t in tri)

# Blue root reconstructed explicitly from blue host edges; each label has
# two blue sides so every label gives an edge of an ordinary simple graph.
blueadj={e:set() for e in blue}
for t in tri:
    a,b=sorted(edge_set(t)&blue)
    blueadj[a].add(b)
    blueadj[b].add(a)
assert all(len(v)==2 for v in blueadj.values())
unseen=set(blueadj); lengths=[]
while unseen:
    fringe=[unseen.pop()]; size=0
    while fringe:
        v=fringe.pop(); size+=1
        for w in blueadj[v]&unseen:
            unseen.remove(w)
            fringe.append(w)
    lengths.append(size)
assert sorted(lengths)==[20,33]
mu_blue=sum(n//2 for n in lengths)
assert mu_blue==26

# Induced C20, with its four length-five paths and two direct chords, verifies
# the totally odd subdivision and the specific separator used in §8.1.
rim=sum((p[:-1] for p in strip_rows[:4]),[])
assert len(set(rim))==len(rim)==20
rim_edges={(i,j) for i,j in combinations(range(20),2) if adj[rim[i]]>>rim[j]&1}
assert rim_edges=={pair(i,(i+1)%20) for i in range(20)}|{(0,10),(5,15)}
assert rim[::5]==[0,2,1,3]
assert all((len(p)-1)==5 for p in strip_rows[:4])
assert set(pair(p[0],p[-1]) for p in strip_rows[:4])|{(0,1),(2,3)}==set(combinations(range(4),2))
rim_mask=sum(1<<i for i in rim)
assert pack(rim_mask)==9 and cover(rim_mask)==10

# Independent bounded DFS for actual simple cycles, all labelled from the
# reconstructed interaction graph. Find cycles of lengths 7 and 11 and an
# incidence-preserving transfer. Isolated edges need no pairwise adjacency.
def odd_cycles(k,allowed):
    for start in bits(allowed):
        def walk(path,used):
            if len(path)==k:
                if len(path)>2 and (adj[path[-1]]>>start)&1 and path[1]<path[-1]:
                    yield tuple(path)
                return
            cand=adj[path[-1]]&allowed&~used&~((1<<(start+1))-1)
            for v in bits(cand):
                yield from walk(path+[v],used|(1<<v))
        yield from walk([start],1<<start)
witness=None
for c in odd_cycles(7,all_labels):
    remaining=all_labels & ~sum(1<<i for i in c)
    d=next(odd_cycles(11,remaining),None)
    if d:
        witness=(c,d);break
assert witness
c,d=witness
u=set(c+d)
isolated=tuple(i for i in range(N) if i not in u)[:16]
assert len(u|set(isolated))==34
for ring in (c,d):
    assert all((adj[x]>>y)&1 for x,y in zip(ring,ring[1:]+ring[:1]))
assert (len(c)//2+len(d)//2+len(isolated),(len(c)+1)//2+(len(d)+1)//2+len(isolated))==(nu,tau)
print('Host vertices/edges/triangles:',len(V),len(es),N)
print('K4 and W5 excluded; all host triangles match specified labels.')
print('Repeated red multiplicities:',[len(by_edge[e]) for e in base])
print('Connected interaction packing/cover:',nu,tau)
print('Direct recursion cache sizes (including witness recovery):',pack.cache_info().currsize,cover.cache_info().currsize)
print('Packing witness labels:',sorted(p))
print('Cover witness edges:',sorted(q))
print('Blue-root cycle sizes and matching:',sorted(lengths),mu_blue)
print('Induced separator: C20 + (0,10), (5,15), alpha/theta',pack(rim_mask),cover(rim_mask))
print('Transfer C7 labels:',list(c))
print('Transfer C11 labels:',list(d))
print('Transfer 16 disjoint root-edge labels:',list(isolated))
print('PASS: 53-label host example and induced separator, independent direct recursions.')
