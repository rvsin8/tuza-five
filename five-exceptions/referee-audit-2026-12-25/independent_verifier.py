#!/usr/bin/env python3
"""Independent finite certificate reviewer; no imports from manuscript repository.
Usage: python3 independent_verifier.py <five-exceptions path>
Strict textual and binary grammar, independent matching-by-components
and witness assignment enumeration. All checks active with Python -O.
"""
import collections
import gzip
import itertools
import pathlib
import sys
import time

class Invalid(ValueError):
    pass

def require(ok, message):
    if not ok:
        raise Invalid(message)

def components(vertices, links):
    remaining = set(vertices)
    while remaining:
        start = remaining.pop()
        found = {start}
        frontier = [start]
        while frontier:
            v = frontier.pop()
            ns = {w for e in links if v in e for w in e if w != v}
            reachable = remaining.intersection(ns)
            remaining.difference_update(reachable)
            found.update(reachable)
            frontier.extend(reachable)
        yield found

def residual_cost(supports, links, paid):
    vertices = {i for i,m in enumerate(supports) if not m & paid}
    # Components of a finite simple graph of max degree two are paths,
    # cycles or singleton vertices; maximum matching is floor(size/2).
    return sum((len(c)+1)//2 for c in components(vertices, links))

def degrees(n, links):
    d = [0]*n
    for u,v in links:
        require(0 <= u < v < n, "bad link")
        d[u] += 1; d[v] += 1
    require(max(d, default=0)<=2,"degree overflow")
    return d

def available_extensions(supports, links, vertices, p):
    n=len(supports)
    require(len(vertices)==p+1 and len(set(vertices))==p+1 and all(0<=v<n for v in vertices),"packing tuple")
    ds=degrees(n,links)
    for u,v in itertools.combinations(vertices,2):
        e=tuple(sorted((u,v)))
        require(not supports[u]&supports[v] and e not in links,"tuple conflict")
        if ds[u]<2 and ds[v]<2:
            yield e

def marks(supports, links, u, v):
    common=supports[u]&supports[v]
    possible=[j for j in range(5) if common & (1<<j)]
    if tuple(sorted((u,v))) in links:
        possible.append(tuple(sorted((u,v))))
    return possible

def witnessed(supports, links, cycle):
    opts=[marks(supports,links,u,v) for u,v in zip(cycle,cycle[1:]+cycle[:1])]
    return any(all(a!=b for a,b in zip(w,w[1:]+w[:1])) for w in itertools.product(*opts))

class TextVerifier:
    def __init__(self, lines):
        self.lines=iter(lines)
        self.count=0
        self.counts=[]
        self.kinds=collections.Counter()
        self.maxn=0
    def check(self, s, e, p, q, k):
        self.count+=1
        try:
            line=next(self.lines)
        except StopIteration:
            raise Invalid("premature EOF") from None
        require(len(line)>=1, "blank node")
        kind,arg=line[0],line[1:]
        self.kinds[kind]+=1
        self.maxn=max(self.maxn,len(s))
        require(all("a"<=x<="z" for x in arg),"non-letter payload")
        ids=tuple(ord(x)-97 for x in arg)
        if kind=="C":
            require(len(set(ids))==len(ids) and all(0<=x<5 for x in ids),"paid colours")
            paid=sum(1<<x for x in ids)
            require(paid.bit_count()+residual_cost(s,e,paid)<q,"cover expense")
            for m in range(1,32):
                if m&paid: continue
                if m.bit_count()==1 and m.bit_length()-1>=k: continue
                self.check(s+(m,),e,p,q,k)
        elif kind=="I":
            require(tuple(sorted(ids))==ids,"unordered I")
            children=list(available_extensions(s,e,ids,p))
            for uv in children:
                self.check(s,e|{uv},p,q,k)
        elif kind in ("T","P"):
            require(q==p+2 and (kind!="P" or (p,q)==(3,5)), "forbidden cycle terminal")
            require(len(ids)==(6 if kind=="T" else 8) and len(set(ids))==len(ids) and all(0<=x<len(s) for x in ids),"cycle indices")
            require(witnessed(s,e,ids[:3]) and witnessed(s,e,ids[3:]),"incorrect cycles")
        else:
            raise Invalid("unknown kind "+kind)
    def run(self):
        for p,q,k in [(2,4,j) for j in range(6)]+[(2,5,5),(3,5,5)]:
            before=self.count
            start=tuple(1 << j for j in range(k))
            if q==4:
                start+=tuple((1<<i)|(1<<j) for i,j in itertools.combinations(range(k,5),2))
            self.check(start,frozenset(),p,q,k)
            self.counts.append((p,q,k,self.count-before))
        require(next(self.lines,None) is None,"trailing node")
        return self.counts

class BinaryVerifier:
    def __init__(self, data):
        self.data=data
        self.offset=0
        self.count=0
        self.maxn=0
        self.kinds=collections.Counter()
    def take(self,n):
        require(self.offset+n<=len(self.data),"premature binary EOF")
        out=tuple(self.data[self.offset:self.offset+n])
        self.offset+=n
        return out
    def cycle(self, s,e,n):
        v=self.take(n); w=self.take(n)
        require(len(set(v))==n and all(0<=x<len(s) for x in v),"bad binary cycle")
        actual=[]
        for i,m in enumerate(w):
            u,z=v[i],v[(i+1)%n]
            require(m<=5,"bad witness")
            m=tuple(sorted((u,z))) if m==5 else m
            require(m in marks(s,e,u,z),"absent witness")
            actual.append(m)
        # Binary format asserts the stronger all-distinct witness property.
        require(len(set(actual))==n,"repeated witness")
        return set(v)
    def check(self,s,e):
        self.count+=1
        self.maxn=max(self.maxn,len(s))
        tag,=self.take(1)
        self.kinds[tag]+=1
        if tag==0:
            vs=self.take(4)
            for uv in list(available_extensions(s,e,vs,3)):
                self.check(s,e|{uv})
        elif tag==1:
            paid,n=self.take(2)
            require(0<=paid<32,"invalid payment mask")
            covered={j for j,sup in enumerate(s) if sup&paid}
            for _ in range(n):
                u,v=self.take(2)
                require(tuple(sorted((u,v))) in e,"nonexistent purchased link")
                covered.update((u,v))
            require(paid.bit_count()+n+len(s)-len(covered)<5,"invalid cover")
            for m in range(1,32):
                if not paid&m:
                    self.check(s+(m,),e)
        elif tag in (3,5):
            a=self.cycle(s,e,3); b=self.cycle(s,e,tag)
            require(a.isdisjoint(b),"overlapping cycles")
        else: raise Invalid("invalid binary tag")
    def run(self):
        counts=[]
        for links in ({(0,1),(2,3)},{(0,1),(0,2),(1,2)}):
            before=self.count
            self.check((1,2,4,8,16),frozenset(links))
            counts.append(self.count-before)
        require(self.offset==len(self.data),"trailing bytes")
        return counts

def corruption_tests(rows,data):
    # Each mutation must fail with an explicit validation error, not merely
    # ordinary parsing exhaustion; use early mutations to keep this cheap.
    variants=[
        ("text missing first child/root",rows[1:]),
        ("text invalid opcode",["X"+rows[0][1:]]+rows[1:]),
        ("text duplicate triangle vertex",["Taaaaaa"]+rows[1:]),
        ("text illegal index",["Tzzzzzz"]+rows[1:]),
        ("text invalid cover",["Cabcde"]+rows[1:]),
        ("text omitted final node",rows[:-1]),
        ("text trailing node",rows+["Iabc"]),
    ]
    for label, mutation in variants:
        try: TextVerifier(mutation).run()
        except Invalid as ex: print("REJECT",label,":",ex)
        else: raise RuntimeError("accepted corruption "+label)
    for label, mutation in [
        ("binary invalid tag", bytes([255])+data[1:]),
        ("binary missing final byte",data[:-1]),
        ("binary trailing byte",data+b"\x00"),
        ("binary fake terminal",bytes([3])+bytes([0])*12+data[13:]),
    ]:
        try: BinaryVerifier(mutation).run()
        except Invalid as ex: print("REJECT",label,":",ex)
        else: raise RuntimeError("accepted corruption "+label)

def boundaries():
    s=(1,1,2,4)
    require(residual_cost(s,frozenset({(0,2),(2,3)}),1)==1,"remaining pair")
    require(residual_cost(s,frozenset({(0,2),(2,3)}),0)==3,"odd path plus isolate")
    require(residual_cost((1,2,4),frozenset({(0,1),(1,2),(0,2)}),0)==2,"odd cycle")
    # Test unsaturated and saturated candidate groups.
    require(list(available_extensions((1,2,4,8,16),frozenset({(0,4),(1,4)}),(0,1,2,3),3))==[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)],"all feasible branches retained")
    require(list(available_extensions((1,2,4,8,16,16),frozenset({(0,4),(0,5),(1,4),(1,5)}),(0,1,2,3),3))==[(2,3)],"saturation")
    require(witnessed((1,1,3,2,2),frozenset({(0,4)}),(0,1,2,3,4)) is False,"same consecutive colour")
    require(witnessed((3,5,6),frozenset(),(0,1,2)),"rainbow triangle")
    # Parallel links are a single pair resource: different copies cannot create a legal 2-cycle.
    print("PASS boundary checks: components, duplicate supports, saturation, witnesses")

def main():
    base=pathlib.Path(sys.argv[1])
    rows=gzip.decompress((base/"certificate/groups.cert.gz").read_bytes()).decode("ascii").splitlines()
    data=gzip.decompress((base/"audit5/case5.bin.gz").read_bytes())
    start=time.monotonic()
    boundaries()
    t=TextVerifier(rows); counts=t.run()
    print("TEXT counts",counts,"total",t.count,"maximum groups",t.maxn,"tags",dict(t.kinds),"elapsed",round(time.monotonic()-start,3))
    b=BinaryVerifier(data); counts=b.run()
    print("BINARY counts",counts,"total",b.count,"maximum groups",b.maxn,"tags",dict(b.kinds),"elapsed",round(time.monotonic()-start,3))
    if "--mutate" in sys.argv:
        corruption_tests(rows,data)
    print("PASS independent verification")

if __name__=="__main__": main()

