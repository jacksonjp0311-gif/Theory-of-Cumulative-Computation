// Synthetic mathematical qualification; run with node pilot05.js.
const ops=[(a,b)=>a+b,(a,b)=>a*b,gcd,(a,b)=>Math.min(a,b),(a,b)=>Math.max(a,b),(a,b)=>Math.abs(a-b)];
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
function reference(k,a,b){switch(k){case 0:return a+b;case 1:return Array(b).fill(a).reduce((x,y)=>x+y,0);case 2:for(let i=Math.min(a,b);i>=1;i--)if(a%i===0&&b%i===0)return i;case 3:return a<b?a:b;case 4:return a>b?a:b;case 5:return a>=b?a-b:b-a}}
function run(){
let seed=20261206;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
const totals={};function add(arm,correct,abstain,discovery,verify,read,write){let t=totals[arm]??={n:0,correct:0,abstain:0,discovery:0,verify:0,read:0,write:0};t.n++;t.correct+=+correct;t.abstain+=+abstain;t.discovery+=discovery;t.verify+=verify;t.read+=read;t.write+=write}
let seen=0,matched=0;
for(let session=0;session<64;session++){let prev=-1;for(let epoch=0;epoch<4;epoch++){let k=rnd(6);if(k===prev)k=(k+1)%6;let demo=reference(k,3,8);function discover(){let matches=ops.map((f,i)=>f(3,8)===demo?i:-1).filter(i=>i>=0);if(matches.length!==1)throw Error('ambiguous');return matches[0]}let compiled=discover(),cached=discover(),stale=(k+1)%6;let n=1+rnd(8);for(let i=0;i<n;i++){let a=10+session*32+epoch*8+i,b=2+rnd(15),want=reference(k,a,b);for(let [arm,route,discovery,read,write] of [["fresh",discover(),6,0,0],["compiled",compiled,i===0?6:0,i===0?0:1,i===0?1:0],["strong_cache",cached,i===0?6:0,i===0?0:1,i===0?1:0],["wrong_history",stale,0,1,0]]){let valid=reference(route,3,8)===demo;let out=valid?ops[route](a,b):null;if(valid&&out!==want)throw Error("incorrect release");add(arm,out===want,!valid,discovery,1,read,write)}seen++;matched+=Number(compiled===cached)}prev=k}}
return {sessions:64,regimes:256,queries:seen,matched_compiled_cache:matched,totals}
}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));result
