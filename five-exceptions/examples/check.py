import sys,json,itertools,functools
from collections import Counter
H=json.load(open(sys.argv[1]))
R,B=(set(map(tuple,H[c])) for c in ('red','blue'))
assert not R&B and all(i<j for i,j in R|B)
E=R|B
V=sorted(set(sum(list(E),())))
N={v:{w for w in V if tuple(sorted((v,w))) in E} for v in V}
for l in N.values():
 for i in l:
  W=set().union(*(N[j]&l for j in N[i]&l))
  assert all(not N[k]&W for k in W)
T=[t for t in itertools.combinations(V,3) if set(itertools.combinations(t,2))<=E]
L=[set(itertools.combinations(t,2)) for t in T]
assert all(len(S&R)==1 for S in L)
M=Counter(e for S in L for e in S)
assert set(M)==E and all(M[e]==2 for e in B)
assert set(M.values())=={1,2} and sum(M[e]==2 for e in R)==6
C=[T.index(tuple(t)) for t in H['core']]
A=[{j for j,P in enumerate(L) if i!=j and P&S} for i,S in enumerate(L)]
assert all(len(a)==2+(i in C) for i,a in enumerate(A))
assert all(not A[i]&A[j] for i in range(len(T)) for j in A[i])
paths={}
for u,i in enumerate(C):
 for j in A[i]:
  path=[i,j]
  while path[-1] not in C:
   p,=A[path[-1]]-{path[-2]}
   path.append(p)
  v=C.index(path[-1]);assert v!=u
  if u<v:
   assert (u,v) not in paths
   paths[u,v]=path
assert set(range(len(T)))==set(sum(paths.values(),[]))
assert sum(len(p)-1 for p in paths.values())==sum(map(len,A))//2
goal={(u,v):p for u,v,p in [map(int,row.split()) for row in open('suspect.txt').read().splitlines()[1:]]}
assert goal=={e:(len(p)-1)%2 for e,p in paths.items()}
redlinks=[e for e,(i,*_,j) in paths.items() if L[i]&L[j]&R]
assert sorted(sum(redlinks,()))==list(range(12))
print('v e n',len(V),len(E),len(T),'lengths',[len(paths[e])-1 for e in goal], 'repeated',redlinks)
@functools.cache
def alpha(U):
 if not U:return 0
 i=max(U,key=lambda u:len(A[u]&U))
 return max(1+alpha(U-{i}-A[i]),alpha(U-{i}))
@functools.cache
def mu(U):
 if not U:return 0
 i=min(U,key=lambda u:len(A[u]&U))
 val=mu(U-{i})
 for j in A[i]&U:
  val=max(val,1+mu(U-{i,j}))
  if val==len(U)//2:break
 return val
U=frozenset(range(len(T)))
print('nu, tau',alpha(U),len(T)-mu(U))
