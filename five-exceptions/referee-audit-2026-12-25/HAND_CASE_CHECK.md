# Standalone support-case check of §4.2

Pinned manuscript revision: 3be78abedb25d7fffb2246ae2073a6f1a816d2ce. Independent JavaScript enumeration of the necessary pair-type and independent-triple support family, not the manuscript's certificate generator/checker. Exact successful V8 script used in the audit, with one leading `text` adapter to emit compact JSON in standalone Node. No source repository changes.

## Run instructions

Save the fenced code below as `hand-case-check.js`, UTF-8 and LF line endings, including exactly one trailing newline. Then run:

```sh
node hand-case-check.js > hand-case-check.log
sha256sum hand-case-check.js hand-case-check.log
```

The original and repeated execution used the isolated V8 functions-exec runtime, whose exact version is not exposed. The Node command above is a **reproduction command**, not a claimed separately run Node experiment. On the original successful call, the tool reported completion with exit by successful JS evaluation and wall time 0.2 s; a repetition with the same source and a JSON capture callback returned exactly the log shown below. An earlier preliminary test script erroneously entered the star branch for non-pairwise-intersecting pair types (without having normalized a disjoint pair to AB, CD), threw an absent-support error, and was corrected by restricting that branch to the manuscript's pairwise-intersecting hypothesis. The final script below contains that guard. This is not a manuscript counterexample.

## hand-case-check.js

```javascript
const text = value => console.log(JSON.stringify(value));
let pairs=[],triples=[];const pop=s=>s.toString(2).replace(/0/g,"").length;for(let s=1;s<32;s++){if(pop(s)==2)pairs.push(s);if(pop(s)==3)triples.push(s)}
let cases={two_disjoint:0,triangle:0,star:0,one:0,empty:0},checks=0;
const M=s=>[...s].reduce((x,c)=>x|(1<<"ABCDE".indexOf(c)),0)
const witness=(u,v,w)=>w==="L" ? !(u&v) : !!(u&v&M(w));
function check(fam,triads){const used=[];for(const [t,w] of triads){if(t.some(s=>!fam.includes(s)))throw Error("absent "+JSON.stringify({fam,t,w}));if(new Set(t).size!==3||new Set(w).size!==3||!w.every((s,i)=>witness(t[i],t[(i+1)%3],s)))throw Error("witness "+JSON.stringify({t,w}));used.push(...t)}if(new Set(used).size!==used.length)throw Error("overlap");checks++}
function run(fam,R){
let has=s=>R.includes(M(s));let P=s=>has(s)?M(s):M(s+"E");
let opp=(a,b)=>!(a&b)?"L":"E";
if(has("AB")&&has("CD")){
let AB=M("AB"),CD=M("CD"),AC=P("AC"),BD=P("BD"),AD=P("AD"),BC=P("BC");
let Z=opp(AC,BD),Q=opp(AD,BC);
check(fam,[[[AB,CD,AC],["L","C","A"]],[[AD,BD,BC],["D","B",Q]]]);
check(fam,[[[AC,BD,AD],[Z,"D","A"]],[[AB,CD,BC],["L","C","B"]]]);
check(fam,[[[AC,BD,BC],[Z,"B","C"]],[[AB,CD,AD],["L","D","A"]]]);
return "two_disjoint";
}
if(R.some(a=>R.some(b=>!(a&b))))return null;
if(has("AB")&&has("AC")&&has("BC")){
check(fam,[[["AB","CDE","AC"].map(M),["L","C","A"]],[["BC","ADE","BDE"].map(M),["L","D","B"]]]);return "triangle";
}
if(has("AB")&&has("AC")){
for(const c of "CDE"){let u="BCD".includes(c)?"BCD":"BCE";let v=u==="BCD"?"BCE":"BCD";
check(fam,[[["AB","CDE",u].map(M),["L",c,"B"]],[["AC","BDE",v].map(M),["L","B","C"]]])}
return "star";
}
if(has("AB")&&R.length===1){
check(fam,[[["AB","CDE","BCD"].map(M),["L","C","B"]],[["ACD","ACE","BDE"].map(M),["A","E","D"]]]);return "one"
}
if(R.length===0){
check(fam,[[["ACD","ACE","BDE"].map(M),["A","E","D"]],[["ABD","ABC","CDE"].map(M),["A","C","D"]]]);return "empty"
}
return null
}
function perms(arr){return arr.length===0?[[]]:arr.flatMap((x,i)=>perms(arr.filter((_,j)=>i!==j)).map(p=>[x,...p]))}
let allP=perms([0,1,2,3,4]),validR=0,normalizations=0;
for(let mask=0;mask<1024;mask++){let R=pairs.filter((_,i)=>mask>>i&1);let fam=R.concat(triples.filter(s=>!R.some(r=>(r&s)===r)));if(fam.some(a=>fam.filter(b=>!(a&b)).length>1))continue;validR++;for(let perm of allP){let map=s=>perm.reduce((m,b,i)=>m|((s>>i&1)<<b),0);let R2=R.map(map),fam2=fam.map(map);
let k=run(fam2,R2);if(k){normalizations++;cases[k]++}
}}
text({validR,normalizations,cases,checks})
```

## Successful log

```json
{"validR":261,"normalizations":2760,"cases":{"two_disjoint":1920,"triangle":120,"star":480,"one":120,"empty":120},"checks":7560}
```

## SHA-256 manifest

```text
89cd81d5361329f344981b85092676172bd11523e4e93479bec859a25a3fd9c3  hand-case-check.js
bfa8f3c2cf23d13e5994698a44149f0093e079d8233ad4e973ca2ed60e021f25  hand-case-check.log
```

Hashes computed in the same isolated V8 runtime using an independent ASCII SHA-256 implementation, checked against the known SHA-256 digest of the test string abc (ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad); the parent may cross-check using sha256sum.

**Scope:** 1,024 graphs R; 261 necessary support families passing disjointness-matching filter; 2,760 applicable named normalizations over the 120 permutations; 7,560 pairs of triangles checked. Pair-wise witnesses are checked against actual support intersection or mandatory link under a=1. It verifies the six chosen support types are distinct, present and correctly witnessed in each pair. It neither proves physical host realizability nor interval-contact geometry. Long-chain savings and vertex-disjoint lifted cycles are handled by the hand proof. For cases with additional duplicate groups, the proof chooses specific representatives; the check only tests the required distinct types, not arbitrary duplicated group lists.
