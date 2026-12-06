// Independently reproduced pilot05 workload; fixed dictionary comparator.
function gcd(a,b){return b?gcd(b,a%b):a}
const methods=[(a,b)=>a+b,(a,b)=>a*b,gcd,Math.min,Math.max,(a,b)=>Math.abs(a-b)];
function exact(i,a,b){
 switch(i){case 0:return a+b;case 1:return Array.from({length:b},()=>a).reduce((s,x)=>s+x,0);case 2:for(let d=Math.min(a,b);d>=1;d--)if(a%d===0&&b%d===0)return d;break;case 3:return a<b?a:b;case 4:return a>b?a:b;case 5:return a>=b?a-b:b-a}
}
let seed=20261206;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n}
const dictionary=new Map(methods.map((op,i)=>[op(3,8),i]));
if(dictionary.size!==6)throw Error("nonunique demonstration");
let n=0,correct=0,reads=0,checks=0;
for(let s=0;s<64;s++){
 let prev=-1;
 for(let e=0;e<4;e++){
  let k=rnd(6);if(k===prev)k=(k+1)%6;
  const demo=exact(k,3,8),size=1+rnd(8);
  for(let i=0;i<size;i++){
   const a=10+s*32+e*8+i,b=2+rnd(15),want=exact(k,a,b);
   const route=dictionary.get(demo);reads++;
   const valid=exact(route,3,8)===demo;checks++;
   const answer=valid?methods[route](a,b):null;
   if(answer!==want)throw Error("mismatch");
   n++;correct++;
  }
  prev=k;
 }
}
const result={queries:n,correct,setup_evaluations:6,setup_writes:6,reads,checks,counted_cost:12+reads+checks};
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));result
