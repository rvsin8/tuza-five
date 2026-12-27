const n = 23;
const edges = [...Array.from({length:n}, (_,i)=>[i,(i+1)%n]),
  [0,15],[1,14],[7,17],[8,16],[12,19],[13,18]];
function alpha(E) {
  const adjacency=Array(n).fill(0), memo=new Map([[0,0]]);
  for (const [u,v] of E) {adjacency[u]|=1<<v; adjacency[v]|=1<<u;}
  function visit(S) {
    if (memo.has(S)) return memo.get(S);
    const v=31-Math.clz32(S&-S), rest=S&~(1<<v);
    const val=Math.max(visit(rest),1+visit(rest&~adjacency[v]));
    memo.set(S,val); return val;
  }
  return visit((1<<n)-1);
}
console.log('alpha',alpha(edges));
console.log('alpha after each edge deletion',edges.map((_,i)=>alpha(edges.filter((_,j)=>i!==j))));
const A=new Set([1,2,3,4,5,6,7]), B=new Set([8,9,10,11,12]), C=new Set([19,20,21,22,0]);
const block=v=>A.has(v)?'A':B.has(v)?'B':C.has(v)?'C':String(v);
console.log('contracted edges',edges.map(([u,v])=>[block(u),block(v)]).filter(([u,v])=>u!==v));
