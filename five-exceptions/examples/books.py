"""Connected three-red examples. All data derived from wheel gluings."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
if not __debug__: raise RuntimeError('Enable assertions')

def edge(x,y):
    assert x!=y
    return tuple(sorted((x,y)))

def host(counts):
    assert len(counts)==3 and min(counts)>=2
    wheels={}; R=set(); E=set()
    v=0
    # Each base is the spoke (v,h_i). Shared blue spokes at v
    # use hubs 4 and 5. All other vertices have fresh names.
    last=6
    for i,r in enumerate(counts):
        h=i+1
        for j in range(r+1):
            if j==0:
                a=h
                rim=[v]+list(range(last,last+6));last+=6
                R.add(edge(h,v))
            else:
                if (i,j) in [(0,1),(1,1)]:a=4
                elif (i,j) in [(1,2),(2,1)]:a=5
                else:a=last;last+=1
                rim=[h,v]+list(range(last,last+5));last+=5
            T=[]
            for q in range(7):
                b,c=rim[q],rim[(q+1)%7]
                if j or q not in [0,6]:R.add(edge(b,c))
                E.update((edge(a,b),edge(a,c),edge(b,c)))
                T.append(tuple(sorted((a,b,c))))
            wheels[i,j]=(a,rim,T)
    return set(range(last)),R,E-R,wheels

def check(counts):
    V,R,B,W=host(counts); E=R|B
    N=[{w for w in V if v!=w and edge(v,w) in E} for v in V]
    for L in N:
        for x in L:
            S={x}
            for _ in range(5):S={y for u in S for y in N[u]&L}
            assert x not in S
    F={t for t in combinations(sorted(V),3) if set(combinations(t,2))<=E}
    assert len(F)==7*len(W) and F=={t for a,r,T in W.values() for t in T}
    cols={t:set(combinations(t,2)) for t in F}
    m=Counter(e for C in cols.values() for e in C)
    assert all(len(C&R)==1 for C in cols.values())
    high={e for e in E if m[e]>2}
    assert high=={edge(0,i) for i in range(1,6)}
    assert [m[edge(0,i)] for i in range(1,6)]==[x+2 for x in counts]+[4,4]
    assert all(sum(m[e]==2 for e in C)<=2 for C in cols.values())
    pack=[];blue=[];cover={edge(0,i) for i in range(1,4)}
    lower=set()
    for (i,j),(a,r,T) in W.items():
        pack.extend(T[k] for k in ([1,3,5] if not j else [2,4,6]))
        blue.extend(T[k] for k in ([0,2,4,6] if not j else [2,4,6]))
        cover.update(edge(a,r[k]) for k in [2,4,6])
        # Each wheel's seven labels contain C7. Thus pack at most 3.
        for k in range(7):assert cols[T[k]]&cols[T[(k+1)%7]]
        if j:
            # Seven distinct blue conflicts make a blue-root odd cycle.
            shared=[next(iter(cols[T[k]]&cols[T[(k+1)%7]])) for k in range(7)]
            assert len(set(shared))==7 and set(shared)<=B
        # Separate cover lower bounds on these local label sets.
        req=T if j==0 else T[2:]
        uses=Counter(e for t in req for e in cols[t])
        assert lower.isdisjoint(uses) and max(uses.values())==2
        lower.update(uses)
    assert len(pack)==len(W)*3 and all(not cols[x]&cols[y] for x,y in combinations(pack,2))
    assert len(blue)==len(W)*3+3 and all(not cols[x]&cols[y]&B for x,y in combinations(blue,2))
    assert all(C&cover for C in cols.values()) and len(cover)==len(W)*3+3
    interaction={t:{u for u in F if u!=t and cols[t]&cols[u]} for t in F}
    assert any(all(u not in interaction[v] for u,v in combinations(neigh,2)) for S in interaction.values() for neigh in combinations(S,3))
    seen={next(iter(F))}
    while True:
        plus=seen|set().union(*(interaction[t] for t in seen))
        if plus==seen:break
        seen=plus
    assert seen==F
    print('secondary wheels',counts,'host',len(V),len(E),'triangles',len(F),'nu tau mu(Q)',len(pack),len(cover),len(blue))
    return dict(red=sorted(R),blue=sorted(B),packing=pack,cover=sorted(cover),blue_matching=blue)

if __name__=='__main__':
    D=check([2,2,2])
    check([5,3,7])
    path=Path(__file__).with_name('books.json')
    import sys
    if '--export' in sys.argv:path.write_text(json.dumps(D,indent=1)+'\n')
    else:assert json.loads(path.read_text())==json.loads(json.dumps(D))
