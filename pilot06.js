// Synthetic evidence accumulation with varying examples and held-out procedure families.
const f=[(a,b)=>a+b,(a,b)=>a*b,(a,b)=>Math.min(a,b),(a,b)=>Math.max(a,b),(a,b)=>Math.abs(a-b),gcd];
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function ref(k,a,b){switch(k){case 0:return a+b;case 1:return Array(b).fill(a).reduce((x,y)=>x+y,0);case 2:return a<b?a:b;case 3:return a>b?a:b;case 4:return a>=b?a-b:b-a;case 5:for(let i=Math.min(a,b);i;i--)if(a%i===0&&b%i===0)return i}}
let sums={},unique=new Set();
function tally(arm,score,abstain,c,v,r,w,heldout){let t=sums[arm]??={queries:0,correct:0,abstain:0,candidate_checks:0,verification:0,reads:0,writes:0,heldout_queries:0,heldout_correct:0};t.queries++;t.correct+=+score;t.abstain+=+abstain;t.candidate_checks+=c;t.verification+=v;t.reads+=r;t.writes+=w;t.heldout_queries+=+heldout;t.heldout_correct+=+(heldout&&score)}
for(let s=0;s<64;s++){
 let seed=(20261206+s*7919)>>>0;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n}
 // First two regimes: previously supported families; final two: no prior observed family.
 const ks=[rnd(4),rnd(4),4,5];
 for(let e=0;e<4;e++){
  let k=ks[e],heldout=e>=2,examples=[],cand=[0,1,2,3,4,5],cache=[0,1,2,3,4,5];
  for(let step=0;step<6;step++){
   let a=1+rnd(9),b=1+rnd(9),demo=[a,b,ref(k,a,b)];examples.push(demo);unique.add(a+','+b);
   let hCost=cand.length,cCost=cache.length;
   cand=cand.filter(j=>f[j](a,b)===demo[2]);cache=cache.filter(j=>f[j](a,b)===demo[2]);
   let freshCost=0,base=[0,1,2,3,4,5];
   for(let d of examples){freshCost+=base.length;base=base.filter(j=>f[j](d[0],d[1])===d[2])}
   let x=11+s*24+e*6+step,y=2+rnd(13),expected=ref(k,x,y);
   for(let [arm,arr,cost,rd,wr] of [['fresh',base,freshCost,0,0],['history',cand,hCost,1,1],['adaptive_cache',cache,cCost,1,1],['wrong_history',cand.length===1?[(k+1)%6]:[],hCost,1,1]]){
    let route=arr.length===1?arr[0]:null,checks=0,ok=route!==null;
    if(ok)for(let d of examples){checks++;if(ref(route,d[0],d[1])!==d[2]){ok=false;break}}
    let out=ok?f[route](x,y):null;if(ok&&out!==expected)throw Error('wrong result released');
    tally(arm,out===expected,!ok,cost,checks,rd,wr,heldout)
   }
  }
 }
}
const result={sessions:64,regimes:256,distinct_demo_pairs:unique.size,totals:sums};if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));result
