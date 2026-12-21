"""Stand-alone positive example for the special-edge theorem. No input files."""
from itertools import combinations,chain
from collections import Counter
if not __debug__:raise RuntimeError("Do not disable assertions")
def edge(x,y):return min(x,y),max(x,y)
def edges(t):return frozenset(edge(u,v) for u,v in combinations(t,2))
def make():
    # A, B and C are disjoint bases, with tips numbered 0..10.
    bb=[(11,12),(13,14),(15,16)]
    c=[0,0,1,1,0,0,1,1,2,2,2]
    red=set(bb)
    tri=[tuple(sorted([x,*bb[col]])) for x,col in enumerate(c)]
    paths=[]; new=17
    for slots,lens in (([0,2,1,3],[5]*4),([4,5,6,7,8,9,10],[6,3,6,3,6,6,3])):
        for x,y,l in zip(slots,slots[1:]+slots[:1],lens):
            u,v=bb[c[x]][1],bb[c[y]][0]
            middle=list(range(new,new+l-3))
            w=[x,u]+middle+[v,y] if len(paths)<4 else [u,x]+middle+[y,v]
            new+=l-3
            paths.append([x]+list(range(len(tri),len(tri)+l-1))+[y])
            for i in range(l-1):
                red.add(edge(w[i],w[i+2]))
                tri.append(tuple(sorted(w[i:i+3])))
    return new,red,tri,paths,bb
def check():
    m,red,tri,paths,bb=make()
    V=set(range(m));E=set().union(*map(edges,tri));blue=E-red
    ns={i:{j for j in V if edge(i,j) in E} for i in V}
    for x in V:
        for y in ns[x]:
            reach={y}
            for _ in range(5):reach={v for z in reach for v in ns[z]&ns[x]}
            assert y not in reach
    assert len(set(tri))==len(tri)
    assert {t for t in combinations(range(m),3) if edges(t)<=E}==set(tri)
    rows=list(map(edges,tri))
    counts=Counter(chain.from_iterable(rows))
    assert [counts[e] for e in bb]==[4,4,3]
    assert all(counts[e]==2 for e in blue)
    assert all(counts[e]==1 for e in red-set(bb))
    assert all(len(s&red)==1 for s in rows)
    labels=set(range(len(tri)))
    B={edge(i,j) for i,j in combinations(labels,2) if rows[i]&rows[j]&blue}
    T={edge(i,j) for i,j in combinations(labels,2) if rows[i]&rows[j]}
    assert {edge(i,j) for p in paths for i,j in zip(p,p[1:])}==B and len(B)==len(tri)
    # First four odd paths and the two direct red adjacencies are an odd subdivision of K4.
    assert {edge(p[0],p[-1]) for p in paths[:4]}|{(0,1),(2,3)}==set(combinations(range(4),2))
    assert all(len(p)%2==0 for p in paths[:4])
    assert {(0,1),(2,3)}<=T-B
    adj={i:{j for j in labels if edge(i,j) in T} for i in labels}
    s={0}
    while len(s)<len(labels):
        s1=s.union(*(adj[x] for x in s));assert s1!=s;s=s1
    # Exact counts via enumeration of the marked subset, and a path/cycle sum on unmarked rows.
    def pieces(X):
        while X:
            S={min(X)}
            while True:
                Y=S|{y for y in X if any(edge(x,y) in B for x in S)}
                if S==Y:break
                S=Y
            X=X-S
            yield len(S),sum(e[0] in S and e[1] in S for e in B)==len(S)
    def subsets(X):
        for n in range(len(X)+1):yield from map(set,combinations(X,n))
    def pack(M):
        rest=labels-set(range(11))-set().union(*(adj[x] for x in M))
        return len(M)+sum((n+1-cyc)//2 for n,cyc in pieces(rest))
    costs=[len(D)+sum((n+1)//2 for n,_ in pieces({i for i in labels if not D&rows[i]})) for D in subsets(bb)]
    stable=[pack(M) for M in subsets(range(11)) if not any({x,y}<=M for x,y in T)]
    q=sum(n//2 for n,_ in pieces(labels))
    assert (m,len(E),len(tri),min(costs),max(stable),q)==(37,98,53,26,24,26)
    assert sorted(pieces(labels))==[(20,True),(33,True)]
    assert [len(p)-1 for p in paths]==[5,5,5,5,6,3,6,3,6,6,3]
    assert costs==[27,27,27,27,26,28,28,26]
    print('37 host vertices, 98 edges, all 53 triangles. Repeated red classes 4,4,3.')
    print('Connected interactions, totally odd K4 subdivision, blue root C20 + C33.')
    print('Packing 24, cover 26, forgetting colour gives matching 26.')
    # The induced 20-label example separates the circuit-cover theorem.
    rim=sum((p[:-1] for p in paths[:4]),[])
    assert len(rim)==len(set(rim))==20 and rim[::5]==[0,2,1,3]
    conflict20={edge(rim.index(i),rim.index(j)) for i,j in T if i in rim and j in rim}
    assert conflict20=={edge(i,(i+1)%20) for i in range(20)}|{(0,10),(5,15)}
    for parity in (0,1):
        assert any(i%2==j%2==parity for i,j in conflict20)
    assert not any(i in range(2,20,2) and j in range(2,20,2) for i,j in conflict20)
    print('Induced 20-label graph is C20 with diameters 0-10 and 5-15. Packing 9.')
    # Labelled root is C11 + C7 + 16K2.
    C=paths[0]+paths[1][1:]
    D=paths[4]
    assert len(C)==11 and len(D)==7 and len(set(C+D))==18
    for cyc in (C,D):
        assert all(edge(x,y) in T for x,y in zip(cyc,cyc[1:]+cyc[:1]))
    assert len(labels-set(C+D))>=16
    print('Transfer labels on C11, C7 and 16 isolated edges:')
    print(C,D,sorted(labels-set(C+D))[:16])
if __name__=='__main__':check()
