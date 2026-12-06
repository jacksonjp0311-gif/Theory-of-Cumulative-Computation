import json,time,urllib.request,math
from pathlib import Path
root=Path(__file__).parent;out=root/'pilot04_results.jsonl'
if out.exists():raise SystemExit('Existing receipts')
URL='http://127.0.0.1:8082'
def req(path,data=None,timeout=30):
 r=urllib.request.Request(URL+path,data=None if data is None else json.dumps(data).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(r,timeout=timeout) as f:return json.load(f)
ops={'A':lambda a,b:a+b,'B':lambda a,b:a*b,'C':math.gcd}
def verifier(route,a,b):
 if route=='A':return sum([a,b])
 if route=='B':return sum([a]*b)
 return max(i for i in range(1,min(a,b)+1) if a%i==0 and b%i==0)
def infer(a,b,y):
 hits=[k for k,fn in ops.items() if fn(a,b)==y]
 return hits[0] if len(hits)==1 else None
# Every regime teaches the same opaque label with a different verified demonstration.
# Two held-out operand pairs per regime; no identical task inputs.
regimes=[('R1','B',[(7,12),(9,14)]),('R2','C',[(20,28),(15,21)]),('R3','A',[(11,17),(19,23)])]
model=Path(req('/props',timeout=5)['model_path']).name
deadline=time.monotonic()+180
for j,(regime,true,queries) in enumerate(regimes):
 demo=(2,3,verifier(true,2,3))
 route=infer(*demo); assert route==true
 shuffled_true=regimes[(j+1)%len(regimes)][1]; shuffled_demo=(2,3,verifier(shuffled_true,2,3))
 shuffled=infer(*shuffled_demo)
 for q,(a,b) in enumerate(queries):
  expected=verifier(true,a,b)
  for arm in ['fresh_context','compiled_history','shuffled_history','static','model']:
   if time.monotonic()>deadline:raise SystemExit('budget exhausted')
   t=time.monotonic(); row={'regime':regime,'case':q,'arm':arm,'demo':demo,'input':[a,b],'expected':expected,'tokens':0,'candidate_checks':0}
   if arm=='fresh_context':sel=infer(*demo);row['candidate_checks']=3
   elif arm=='compiled_history':sel=route;row['candidate_checks']=3 if q==0 else 0
   elif arm=='shuffled_history':sel=shuffled;row['candidate_checks']=3 if q==0 else 0
   elif arm=='static':sel='A'
   else:
    prompt=f'Choose the operation matching this example: custom(2,3)={demo[2]}. A=sum, B=product, C=greatest common divisor. For the same convention, return exactly one letter A, B or C.'
    try:
     slots=req('/slots',timeout=5)
     if isinstance(slots,list) and any(s.get('is_processing') for s in slots):raise RuntimeError('server busy')
     r=req('/v1/chat/completions',{'model':model,'messages':[{'role':'user','content':prompt}],'temperature':0,'max_tokens':16,'chat_template_kwargs':{'enable_thinking':False},'cache_prompt':False})
     sel=(r['choices'][0]['message'].get('content') or '').strip();row.update(prompt=prompt,usage=r.get('usage'),tokens=r['usage']['total_tokens'])
    except Exception as e:row['error']=type(e).__name__+': '+str(e);sel=None
   row['route']=sel
   # Independent current demonstration check; a mismatch is abstention.
   permitted=sel in ops and verifier(sel,2,3)==demo[2]
   result=ops[sel](a,b) if permitted else None
   row.update(result=result,correct=result==expected,abstained=not permitted,seconds=round(time.monotonic()-t,6))
   with out.open('a',encoding='utf-8') as f:f.write(json.dumps(row)+'\n')
   print(regime,q,arm,row['correct'],row['tokens'],flush=True)
   if 'error' in row:raise SystemExit('transport error')

