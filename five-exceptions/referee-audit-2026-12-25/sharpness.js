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
