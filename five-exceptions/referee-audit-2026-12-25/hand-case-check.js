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
