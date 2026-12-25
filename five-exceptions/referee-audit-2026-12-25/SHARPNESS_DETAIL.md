# Independent sharpness report, 25 December 2026
Pinned main: 3be78abedb25d7fffb2246ae2073a6f1a816d2ce. Manuscript source blob: 720d885cd057742cec30ab61f928e152244751b6.

## Findings
1. (a) VERIFIED, §7 Table host and sharpness proof: independent transcription of all 23 labelled triangles and designated red edges confirms 15 vertices, 40 host edges, exactly 23 host triangles (all 455 triples checked), 17 red and 23 blue edges, every edge multiplicity at most 2. Exhaustive K4 and simple length-five neighborhood-path closure searches exclude K4 and W5 as subgraphs; the wheel test checks closure, not just induced cycles. Exactly 48 oriented simple 5-vertex rim paths were checked across neighborhoods.
2. (a) VERIFIED, §7: interaction graph is precisely the 23-cycle plus the six specified disjoint red chords, with 12 degree-3 labels. Each exceptional edge removes at most one adjacency because the actual multiplicity is at most 2. To bring all 12 degree-3 labels down to residual degree 2 requires exceptional edges covering at least 12 endpoint incidences, hence at least 6 exceptional edges. The six red chords achieve this; no 5-element S can satisfy hypothesis 2. This is independent of colors; any host edges may be selected.
3. (a) VERIFIED, §7: exact DP over 2^23 subsets computes 38,599 stable sets including empty, 112 maximum stable sets of size 10. The paper's displayed packing is valid. Cover lower bound ceil(23/2)=12 since every host edge covers at most 2 labels. Eleven rim pairs (0,1), ..., (20,21) and a host edge covering label 22 attain 12. Thus nu=10, tau=12.
4. (a) VERIFIED, §7: independent DFS enumerates 107 simple cycles without rotation/reversal duplication, 48 odd and 59 even. Every pair among the 48 odd cycles intersects (1,128 checks). Independent parity recursion over six chord subsets and two rim choices gives exactly 64 odd even-degree subgraphs, and all 2,016 distinct pairs of their supports intersect. The manuscript's odd completion criterion is correct for this concrete graph.
5. (a) VERIFIED, §7: interaction graph is triangle-free; by incidence-preserving injection, a simple candidate P has max degree ≤2. Thus each component is path, cycle, or isolate; b-mu=1 on odd cycles and 0 otherwise. Gap 2 needs two vertex-disjoint odd cycles of labels, impossible by finding 4. Each root cycle gives simple interaction cycle because edge labels are distinct. This rules out every simple P, not merely the stated triangle/pentagon-free P. The numerical inequality is **not** refuted: 3 tau=36<40=4 nu.
6. (c) EXPOSITION, §7: “Twelve alternating rim pairs cover all” can be made precise as eleven disjoint consecutive pairs plus the pair (22,0); alternately use a singleton edge for label 22. No mathematical gap.
7. (a) VERIFIED, §8.1: if overlapping odd cycles C,D, retain C and pair vertices of D minus a shared vertex consecutive along the remaining even-order path, covering all D vertices excluding the retained shared one with cost (|D|-1)/2. For chord of an odd cycle of length 2k+1, retain the odd subcycle and pair the even number of remaining vertices on the other arc. Cost preserved. Strictly decreases sum of cycle lengths, so terminates. Any resulting triangle gives one clique; longer odd cycles after chord pruning have length ≥7 (T has no induced pentagon). A circuit cover of cost alpha implies theta ≤ alpha + #long odd cycles by partitioning cycles into ordinary clique pairs and one singleton. Hence at least theta-alpha such cycles and total cost within alpha. Lemma 3 independently checked: a maximum independent set has at most sum_j (|C_j|-1)/2 vertices on cycles, leaving at least nu-s labels for isolated edges. No logical gap in this argument, conditional on applicability of the stated circuit-cover theorem (literature referee verifies source).
8. (c) EXPOSITION/complexity, §8.2: packing enumeration ≤ sum_{j=0}^5 binom(m,j), each induced ordinary path/cycle independence computable O(m+|E(T)|) or O(m) after preprocessing marks. Cover enumeration at most 32 choices, each O(m) after mark extraction. But general construction lifting needs explicit contact enumeration and exact interval-completion/witness complexity. See separate hand referee. No claim that the proof of main theorem is verified by this local audit.

## Independent code
Commands: save the exact JS below as sharpness.js (final LF); node sharpness.js > sharpness.json; sha256sum sharpness.js sharpness.json. Executed independently using the tool's V8 JS isolate (console.log redirected to text); all assertions passed, not a Node shell run. Python hashlib computed digests over exact UTF-8 source and exact JSON output with final LF:
- sharpness.js: 450dde7670455c02059eac24924c7f3140c867725410ff67b71cb42dd1b18c63
- sharpness.json: dfbd3f625cf06af926da71c9254c242c481292184925ad5648c16169c034239a

```javascript
// Standalone independent audit of Five.tex, Table host (Section 7), rev 3be78abedb25d7fffb2246ae2073a6f1a816d2ce.
// Run with Node.js: node sharpness.js
// Uses no project code, packages or certificate files; data is transcribed from the manuscript.
const assert = (p,msg) => {if(!p) throw new Error(msg)};
const F=[[0,1,2],[0,2,6],[2,6,14],[2,13,14],[12,13,14],[9,12,13],[7,9,12],[7,8,9],[1,8,9],[1,9,11],[6,9,11],[5,6,11],[4,5,6],[3,4,6],[0,3,6],[0,1,3],[1,3,8],[3,7,8],[3,4,7],[4,5,7],[5,7,10],[2,7,10],[1,2,10]];
const R=[[0,1],[0,6],[6,14],[2,13],[12,14],[9,13],[7,12],[7,8],[1,8],[1,11],[6,9],[5,11],[4,5],[3,4],[0,6],[0,1],[1,8],[7,8],[3,4],[4,5],[5,10],[2,7],[1,10]];
const n=15,m=F.length,full=(1<<m)-1;
const key=(a,b)=>a<b?a+','+b:b+','+a;
const pop=x=>{let k=0;for(;x;x&=x-1)++k;return k;};
let h=Array.from({length:n},()=>new Set()), inc=new Map(), red=new Set(R.map(e=>key(...e)));
for(let i=0;i<m;i++) {
 let [a,b,c]=F[i];let es=[[a,b],[b,c],[a,c]].map(e=>key(...e));
 assert(es.includes(key(...R[i])),'red contained');
 assert(es.filter(e=>red.has(e)).length===1,'exactly one red edge');
 for(let [u,v] of [[a,b],[b,c],[a,c]]){h[u].add(v); h[v].add(u);let e=key(u,v);inc.set(e,(inc.get(e)||0)|(1<<i));}
}
let triangles=[];
for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++)if(h[a].has(b)&&h[a].has(c)&&h[b].has(c))triangles.push([a,b,c]);
assert(triangles.length===m&&triangles.every(t=>F.some(f=>String(f)===String(t))),'full host triangle family');
for(let v=0;v<n;v++)for(let a of h[v])for(let b of h[a])for(let c of h[b]) {
 if(c!==v&&a!==b&&a!==c&&b!==c&&h[v].has(b)&&h[v].has(c)&&h[c].has(a)) throw Error('K4');
}
let wheelChecks=0;
for(let v=0;v<n;v++){
 function rim(path){
  if(path.length===5){wheelChecks++;assert(!h[path[4]].has(path[0]),'W5');return}
  for(let u of h[path.at(-1)])if(h[v].has(u)&&!path.includes(u))rim([...path,u]);
 }
 for(let u of h[v])rim([u]);
}
let adj=Array(m).fill(0),ordinary=Array(m).fill(0),reds=[],blues=[];
for(let [e,mask] of inc){let k=pop(mask);assert(k<=2,'edge multiplicity'); if(k===2){let [a,b]=Array.from({length:m},(_,i)=>i).filter(i=>mask&(1<<i));adj[a]|=1<<b;adj[b]|=1<<a;if(red.has(e))reds.push([a,b]);else{blues.push([a,b]);ordinary[a]|=1<<b;ordinary[b]|=1<<a;}}}
assert(inc.size===40&&red.size===17&&reds.length===6&&blues.length===23,'red/blue counts');
assert(ordinary.every((mask,i)=>mask===((1<<((i+1)%m))|(1<<((i+m-1)%m)))),'blue cycle');
assert(adj.filter(a=>pop(a)===3).length===12&&adj.every(a=>pop(a)===2||pop(a)===3),'degree count');
assert(reds.every(([a,b])=>pop(adj[a])===3&&pop(adj[b])===3),'six red exceptions suffice');
for(let v=0;v<m;v++)for(let u=0;u<m;u++)if(adj[v]&(1<<u))assert((adj[v]&adj[u])===0,'triangle-free interaction');
let nu=0,best=0,stableCount=0,maximumCount=0;
const stable=new Uint8Array(1<<m);stable[0]=1;
for(let s=1;s<=full;s++){let bit=s&-s,v=31-Math.clz32(bit),rest=s^bit;if(stable[rest]&&!(rest&adj[v])){stable[s]=1;stableCount++;let k=pop(s);if(k>nu){nu=k;best=s;maximumCount=1}else if(k===nu) maximumCount++;}}
assert(nu===10,'packing number');
const pack=[1,3,5,7,9,11,13,16,19,22];assert(stable[pack.reduce((s,i)=>s|(1<<i),0)]===1,'paper packing witness');
const coverMask=Array.from({length:11},(_,j)=> (1<<(2*j))|(1<<(2*j+1)));coverMask.push(1<<22);
assert(coverMask.reduce((a,b)=>a|b,0)===full&&coverMask.every(p=>[...inc.values()].some(q=>(p&q)===p)), '12 host edge cover witness');
// Also independently reproduce the even-degree completion statement.
// Solve parity on rim variables r_i (edge i--i+1) from the final rim bit.
let completions=[];
for(let chords=0;chords<(1<<reds.length);chords++) {
 let parity=0;
 for(let j=0;j<reds.length;j++)if(chords&(1<<j)){const [u,v]=reds[j];parity^=(1<<u)|(1<<v);}
 let oddCompletions=0;
 for(let tail=0;tail<=1;tail++){
  let prev=tail, rim=0;
  for(let i=0;i<m;i++){let next=prev^((parity>>i)&1);rim|=next<<i;prev=next;}
  assert(prev===tail,'closure parity');
  if((pop(rim)+pop(chords))%2===1){
    oddCompletions++;
    let support=rim|((rim<<1)&full)|(rim>>(m-1))|parity;
    completions.push(support);
  }
 }
 assert(oddCompletions===1,'one odd completion');
}
for(let i=0;i<completions.length;i++)for(let j=i+1;j<completions.length;j++)assert(completions[i]&completions[j],'disjoint odd completion supports');
const tau=Math.ceil(m/2);assert(tau===12,'tau lower bound');
let odd=[],even=0;
for(let start=0;start<m;start++){
 function dfs(cur,mask,path){
  if(path.length>=3&&(adj[cur]&(1<<start))&&path[1]<cur){
   if(path.length%2)odd.push({mask,path:[...path]});else even++;
  }
  for(let v=start+1;v<m;v++)if((adj[cur]&(1<<v))&&!(mask&(1<<v)))dfs(v,mask|(1<<v),[...path,v]);
 }
 dfs(start,1<<start,[start]);
}
for(let i=0;i<odd.length;i++)for(let j=i+1;j<odd.length;j++)assert((odd[i].mask&odd[j].mask)!==0,'disjoint odd cycles exist');
const hist={};odd.forEach(x=>hist[x.path.length]=(hist[x.path.length]||0)+1);
console.log(JSON.stringify({hostVertices:n,hostEdges:inc.size,triangles:triangles.length,redEdges:red.size,blueEdges:inc.size-red.size,distinctRimPathsOfFiveVertices:wheelChecks,maxMultiplicity:Math.max(...[...inc.values()].map(pop)),degree3Labels:adj.map((x,i)=>pop(x)===3?i:null).filter(x=>x!==null),redChords:reds,stableSets:stableCount+1,nu,maximumStableSets:maximumCount,oneMaximumPack:Array.from({length:m},(_,i)=>i).filter(i=>best&(1<<i)),tau,inequality:[3*tau,4*nu],oddCompletions:completions.length,completionPairChecks:completions.length*(completions.length-1)/2,oddCycles:odd.length,evenCycles:even,oddCycleLengths:hist,oddCyclePairChecks:odd.length*(odd.length-1)/2,disjointOddCyclePairs:0},null,2));
```

```json
{
  "hostVertices": 15,
  "hostEdges": 40,
  "triangles": 23,
  "redEdges": 17,
  "blueEdges": 23,
  "distinctRimPathsOfFiveVertices": 48,
  "maxMultiplicity": 2,
  "degree3Labels": [
    0,
    1,
    7,
    8,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19
  ],
  "redChords": [
    [
      0,
      15
    ],
    [
      1,
      14
    ],
    [
      7,
      17
    ],
    [
      8,
      16
    ],
    [
      12,
      19
    ],
    [
      13,
      18
    ]
  ],
  "stableSets": 38599,
  "nu": 10,
  "maximumStableSets": 112,
  "oneMaximumPack": [
    0,
    2,
    4,
    6,
    8,
    10,
    12,
    14,
    17,
    20
  ],
  "tau": 12,
  "inequality": [
    36,
    40
  ],
  "oddCompletions": 64,
  "completionPairChecks": 2016,
  "oddCycles": 48,
  "evenCycles": 59,
  "oddCycleLengths": {
    "9": 10,
    "11": 11,
    "13": 9,
    "15": 5,
    "17": 2,
    "19": 3,
    "21": 3,
    "23": 5
  },
  "oddCyclePairChecks": 1128,
  "disjointOddCyclePairs": 0
}
```

## Supplemental independent hand audit: §4 and §8.2

9. (a) VERIFIED, §4 opening reduction. If a=1 any two distinct groups conflict. A singleton support G is disjoint in color from at most two other groups because each then needs a link from G, which has link degree at most 2. The singleton color covers all remaining groups, and these ≤2 exceptional groups can be covered by one resource (pairwise conflict or singleton). Thus t≤2 if a singleton exists. For t≥4 all ten 2-subsets of the five colors must occur: the complementary three colors otherwise cover all groups, since singleton supports are absent. Each pair has three disjoint pairs among these representatives, impossible at link degree 2. Hence t=3.

10. (a) VERIFIED, §4.1. If G has two support-disjoint groups U,V, its two necessary links use opposite ends (each non-singleton chain end has at most one spare ordinary adjacency). A singleton G with two link endpoints would have only one host-edge slot for colors, contradicting support size ≥2; hence G is long, every mark has ordinary degree two and one color. For additional groups, the color-contact graph between support(G) and groups outside G,U,V must have a matching of size two: otherwise all incidences are empty, centered at one color, or centered at one group (two-edge matching characterization for bipartite graphs). In the common-color case that color covers G and all additional groups, and pairwise conflict covers U,V with one resource. Common-group/empty case leaves ≤4 groups total, covered by two resources using pairwise conflict. Distinct colors X,Y chosen from distinct additional J,K occupy different positions, so order them from U to V. Cycles G-U-J-G and G-V-K-G share no lifted labels, although they share G at abstract level: each uses one end segment, separated by a positive even interval. Their ordinary-link interiors also differ; witness between U,J cannot be X since U disjoint from G, and cannot be the link G-U because its endpoints differ; similarly V,K. This proves distinct adjacent witnesses, disjoint lifts and at least one saved baseline unit.

11. (a) VERIFIED, §4.2. With support-disjoint graph a matching, distinct 2-set supports form R. Missing independent triple would allow its complementary 2 colors to cover all supports (no singleton/binary contained in triple), contradiction to t=3. Two distinct host edges uniquely determine their possible joint triangle; three pairwise intersecting edges concurrent give K4 if their three pairs are on distinct labels; if nonconcurrent they form one triangle, not three. 
- Two disjoint edges AB and CD: every other binary support meets both, so P* can be binary P or independent triple P+E. Each complementary opposite pair P*,Q* uses a genuine link when either binary, E otherwise. Adding any non-opposite cross pair X yields exactly its two distinct letters as witnesses, different from E or link. Complementary group triple valid likewise. Some representative must be long because all singletons-in-position would realize pairwise color co-occurrences of A,B,C,D across six labels, violating the host observation on any three. If AB or CD long, exactly two color marks; forced link enters one end and choosing letter A at that end means triangle AB,CD,AC* traverses no even interval in AB. Table 1 checks explicitly: A,C row uses AB-CD link, C, A and remaining AD*/BD*/BC*: AD* and BC* are opposite, witness link or E; BD* shares D with AD* and B with BC*. A,Z row uses AC*-BD* Z, D(shared BD*-AD*), A, residual AB-CD link,C,B. C,Z row uses AC*-BD* Z,B(shared BD*-BC*),C, residual AB-CD link,D,A. Every pair of contacts is obtainable; for any three positions on nontrivial chain, either one pair lacks an endpoint or duplicated contacts have same position, so some pair omits at least one positive even interval.
- Triangle AB,AC,BC: CDE linked to AB, ADE linked to BC, supports are independent triple types. At least one pair group long by host observation. Chosen AB uses its linked-end color A in AB-CDE-AC; second BC-ADE-BDE uses link,D,B; all six groups distinct.
- Star AB,AC (possibly AD,AE): CDE,BCD,BCE,BDE independent triples; if CDE had a single mark with three exception colors and a link, a triangle would use four distinct host edges, impossible. Thus CDE is long; linked end has one color X. Choose U of BCD/BCE containing X, other V. AB-CDE-U uses link,X,B, while AC-BDE-V uses link,B,C. These six groups are distinct, and first triangle skips CDE intervals.
- Only AB: CDE linked end X can be renamed C, then AB-CDE-BCD uses link,C,B; ACD-ACE-BDE uses A,E,D. Distinct groups and saved CDE intervals.
- Empty R: ACD-ACE-BDE and ABD-ABC-CDE use A,E,D and A,C,D. Six distinct triples, leaving four distinct triple types; if all four remaining representatives were each a single mark, they would require 12 distinct unordered pairs of colors among only ten, impossible by unique co-occurrence. At least one unused long group provides savings.
Thus every §4 group case respects distinct witnesses, host incidence, vertex-disjoint lifts, and extra cost ≤2−1=1. No blocking gap found (conditional on earlier reductions).

12. (c) EXPOSITION / explicit polynomial bound missing, §8.2. One defensible explicit bound, not a silent change to manuscript: write n=|V(G)| and m=|F|. With S provided, construct incidences and T in O(n²+m²); maintain ordinary paths/cycles, marks and groups as indexed ordered arrays in O(n²+m²). Enumerate all at most five compatible marked-label subsets for maximum independent set, checking conflicts and scanning ordinary components in O(m) per choice after preprocessing, giving O((m+1)^6). Cover tries ≤32 paid-color subsets, with deterministic linear pair/singleton reconstruction. For a,t enumerate ≤5 groups/resources; ≤m groups, ≤m links and ≤m singleton resources plus five colors, check a candidate in O(m) from precomputed incidence/conflict matrices, hence O((m+1)^6). Recover invalid cycles by checking each self-link or repeated color and slicing the even interval chain between marks (linear scans with stored first contact); sum size O(m). For each group step there are at most 7 witness choices (≤5 common colors + ≤2 parallel links). For t=a+1 enumerate simple odd witnessed closed sequences of at most 2a+1≤9 groups, selecting concrete witnesses including the identities of parallel links; constant-factor resource assignments per sequence. Contact traversal (including internal even chains), cycle simplicity, color-name distinctness, costs and disjointness with invalid cycles can be checked by scanning at most O(m) positions and stored chains. O((m+1)^10) overall. For a=1,t=3, enumerate pairs of triangles, allowing common groups, O((m+1)^6) pairs times O(m) for actual lifted vertex-disjointness and cost (not just checking group identities). §4 handles the case of shared G by deterministic contact slices, no subset of interior intervals to search. For (a,t)=(2,4) or (3,5) enumerate group-disjoint triangle-triangle or triangle-pentagon sequences: at most 8 positions, O((m+1)^8) candidates times O(m) for verification. No hidden enumeration of pairings is needed: chains and interval interiors are fixed linear arrays, and parity determines an ordinary alternating path/cycle independent set or clique pairing (see §3). After chosen disjoint cycles, obtain maximum independent set from the marked-subset computation, choose nu-s labels outside selected cycles for isolated edges as Lemma 3 prescribes, restore removed components in O(m). Thus a conservative O(n²+(m+1)^10) construction time bound and O(n²+(m+1)^2) memory if enumerating candidates streaming, modulo Lemma 6 correctness. If S unknown, test all subsets of host edges of size ≤5, at most O((n+1)^10), each verifying multiplicities and per-triangle conditions in O(n²+m) or faster with precomputed arrays. Total O((n+1)^10(n²+m)+(m+1)^10), polynomial. This demonstrates a concrete repair/exposition route but should be explicitly added by author after the formal audit.
