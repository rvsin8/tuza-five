#!/usr/bin/env python3
"""Bounded independent exact transfer oracle; no manuscript solver imports."""
import argparse, collections, functools, itertools, json
MAX_LABELS=24
def require(ok,msg):
    if not ok: raise ValueError(msg)
def normal(values,k):
    require(len(values)==k and all(type(x) is int and x>=0 for x in values),"bad vertex tuple")
    require(len(set(values))==k,"repeated vertex")
    return tuple(sorted(values))
def edges(t):return set(itertools.combinations(t,2))
def inspect(doc):
    raw=doc["edges"]; host={normal(e,2) for e in raw}
    require(len(host)==len(raw),"duplicate host edge")
    raw=doc["triangles"]; ts=[normal(t,3) for t in raw]
    require(len(ts)==len(set(ts))<=MAX_LABELS,"duplicate or too many labels")
    require(all(edges(t)<=host for t in ts),"triangle not in host")
    raw=doc["exceptions"]; S={normal(e,2) for e in raw}
    require(len(S)==len(raw) and S<=host,"bad exceptions")
    vs=set(itertools.chain.from_iterable(host)); require(len(vs)<=48,"too many host vertices")
    adj={v:set() for v in vs}
    for u,v in host:adj[u].add(v);adj[v].add(u)
    # Exact simple cycle search of neighborhood lengths 3 and 5.
    # A wheel is a subgraph, not necessarily induced.
    def has_cycle(N,k):
        def extend(path):
            if len(path)==k:return path[0] in adj[path[-1]]
            return any(extend(path+(w,)) for w in adj[path[-1]]&N-set(path) if w>path[0])
        return any(extend((v,)) for v in N)
    require(not any(has_cycle(N,3) or has_cycle(N,5) for N in adj.values()),"host K4 or W5")
    et=[edges(t) for t in ts]; incidence=collections.defaultdict(int)
    for i,ee in enumerate(et):
        for e in ee:incidence[e]|=1<<i
    require(all(e in S or mask.bit_count()<=2 for e,mask in incidence.items()),"ordinary edge multiplicity")
    require(all(sum(e not in S and incidence[e].bit_count()==2 for e in ee)<=2 for ee in et),"ordinary label degree")
    n=len(ts); shared={}; neighbor=[0]*n
    for i,j in itertools.combinations(range(n),2):
        inter=et[i]&et[j]
        if inter:
            require(len(inter)==1,"nonunique shared side")
            shared[i,j]=shared[j,i]=next(iter(inter));neighbor[i]|=1<<j;neighbor[j]|=1<<i
    return n,S,et,incidence,shared,neighbor
def solve(n,et,incidence,neighbor):
    full=(1<<n)-1
    @functools.lru_cache(None)
    def pack(mask):
        if not mask:return ()
        i=max((j for j in range(n) if mask>>j&1),key=lambda j:(neighbor[j]&mask).bit_count())
        left=mask&~(1<<i)
        return max(pack(left),(i,)+pack(left&~neighbor[i]),key=len)
    @functools.lru_cache(None)
    def cover(mask):
        if not mask:return ()
        i=min(j for j in range(n) if mask>>j&1)
        return min(((e,)+cover(mask&~incidence[e]) for e in et[i]),key=len)
    return pack(full),cover(full)
def cycles(n,shared,neighbor,budget):
    out=[]
    def extend(path,used):
        first,last=path[0],path[-1]
        if len(path)>=7 and len(path)%2 and (last,first) in shared and path[1]<last:
            names=[shared[a,b] for a,b in zip(path,path[1:]+path[:1])]
            if all(a!=b for a,b in zip(names,names[1:]+names[:1])):out.append((used,path))
        if len(path)>=min(n,2*budget+1):return
        for v in range(first+1,n):
            if (neighbor[last]>>v&1) and not(used>>v&1):
                if len(path)>1 and shared[path[-2],last]==shared[last,v]:continue
                extend(path+(v,),used|(1<<v))
    for i in range(n):extend((i,),1<<i)
    return out
def verify(components,nu,tau,n,shared):
    seen=set();mu=b=0
    for comp in components:
        comp=tuple(comp);k=len(comp)
        require(k==1 or (k>=7 and k%2),"bad component shape")
        require(all(type(i) is int and 0<=i<n for i in comp),"bad label")
        require(len(set(comp))==k and not(seen&set(comp)),"noninjective labels")
        seen.update(comp)
        if k==1:mu+=1;b+=1
        else:
            require(all((i,j) in shared for i,j in zip(comp,comp[1:]+comp[:1])),"false incidence")
            mu+=k//2;b+=(k+1)//2
    require((mu,b)==(nu,tau),"wrong optima")
def audit(doc):
    n,S,et,incidence,shared,neighbor=inspect(doc)
    packing,cover=solve(n,et,incidence,neighbor)
    nu,tau=len(packing),len(cover);d=tau-nu
    if "components" in doc:verify(doc["components"],nu,tau,n,shared)
    require(d>=0,"optimum contradiction")
    all_cycles=cycles(n,shared,neighbor,nu) if d else []
    def search(start,used,remaining,budget):
        if not remaining:return ()
        for j in range(start,len(all_cycles)):
            bit,path=all_cycles[j];cost=len(path)//2
            if cost<=budget and not(used&bit):
                extra=search(j+1,used|bit,remaining-1,budget-cost)
                if extra is not None:return (path,)+extra
        return None
    C=search(0,0,d,nu)
    result={"labels":n,"exceptions":len(S),"nu":nu,"tau":tau,"packing":packing,"cover":cover,"witnessed_cycles":len(all_cycles),"components":None}
    if C is not None:
        used=set(itertools.chain.from_iterable(C));s=sum(len(c)//2 for c in C)
        isolated=[i for i in packing if i not in used][:nu-s]
        components=C+tuple((i,) for i in isolated)
        verify(components,nu,tau,n,shared);result["components"]=components
    return result
def fixture(ts,S):
    ts=[tuple(sorted(t)) for t in ts]
    return {"triangles":ts,"edges":sorted(set().union(*(edges(t) for t in ts))),"exceptions":S}
def self_test():
    ring=lambda g,k:[(g,g+1+i,g+1+((i+1)%k)) for i in range(k)]
    positives=[fixture(ring(0,7),[]),fixture(ring(0,7)+ring(8,9)+[(30,31,32),(30,31,33),(30,31,34)],[(30,31)])]
    for doc,goal in zip(positives,[(3,4),(8,10)]):
        r=audit(doc);require((r["nu"],r["tau"])==goal and r["components"] is not None,"positive fixture")
        n,S,et,inc,sh,nb=inspect(doc)
        bad=list(r["components"]);bad.append((bad[0][0],))
        try:verify(bad,r["nu"],r["tau"],n,sh)
        except ValueError:pass
        else:raise AssertionError("duplicate label accepted")
        wrong=[list(c) for c in r["components"]];wrong[0][1],wrong[0][2]=wrong[0][2],wrong[0][1]
        try:verify(wrong,r["nu"],r["tau"],n,sh)
        except ValueError:pass
        else:raise AssertionError("false incidence accepted")
        supplied=dict(doc,components=r["components"]);require(audit(supplied)["components"] is not None,"supplied verification")
        print(f"positive: {n} labels; optima {goal}, transfer checked")
    sharp=[(0,1,2),(0,2,6),(2,6,14),(2,13,14),(12,13,14),(9,12,13),(7,9,12),(7,8,9),(1,8,9),(1,9,11),(6,9,11),(5,6,11),(4,5,6),(3,4,6),(0,3,6),(0,1,3),(1,3,8),(3,7,8),(3,4,7),(4,5,7),(5,7,10),(2,7,10),(1,2,10)]
    r=audit(fixture(sharp,[(0,1),(0,6),(7,8),(1,8),(4,5),(3,4)]));require((r["nu"],r["tau"],r["components"])==(10,12,None),"sharp fixture")
    print(f"sharpness: 23 labels; optima (10,12), no disjoint witnessed cycles within budget among {r['witnessed_cycles']} candidates")
    invalid=[fixture(ring(0,5),[]),fixture([(0,1,2),(0,1,3),(0,2,3),(1,2,3)],[]),fixture([(0,1,2),(0,1,3),(0,1,4)],[])]
    for doc in invalid:
        try:audit(doc)
        except ValueError:pass
        else:raise AssertionError("invalid host or multiplicity accepted")
    print("PASS 3 invalid host/multiplicity cases and 2 duplicate-label and 2 false-incidence certificates rejected")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("input",nargs="?");p.add_argument("--self-test",action="store_true");a=p.parse_args()
    if a.self_test:self_test()
    elif a.input:
        with open(a.input) as f:print(json.dumps(audit(json.load(f)),indent=2))
    else:p.error("choose --self-test or an input JSON")
