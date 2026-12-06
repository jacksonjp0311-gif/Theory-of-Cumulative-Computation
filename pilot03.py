import json,time,urllib.request,random,math,itertools
from fractions import Fraction as F
from pathlib import Path
root=Path(__file__).parent
out=root/'pilot03_results.jsonl'
if out.exists():raise SystemExit('Existing receipts; not overwriting')
URL='http://127.0.0.1:8082'
def req(path,data=None,timeout=30):
    r=urllib.request.Request(URL+path,data=None if data is None else json.dumps(data).encode(),headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(r,timeout=timeout) as f:return json.load(f)
def calc(route,x):
    if route=='A':
        m=x;a,b,c=m[0];d,e,f=m[1];g,h,i=m[2]
        return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
    if route=='B':
        return sum((F(a,b) for a,b in x),F(0))
    if route=='C':
        return math.gcd(*x)
    raise ValueError('unknown procedure')
def ref(family,x):
    if family=='det':
        return sum((-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))*math.prod(x[i][p[i]] for i in range(3)) for p in itertools.permutations(range(3)))
    if family=='fraction':
        d=math.prod(b for a,b in x)
        return F(sum(a*(d//b) for a,b in x),d)
    return max(i for i in range(1,min(x)+1) if all(v%i==0 for v in x))
fixed={'det':'A','fraction':'B','gcd':'C'}
training=[('det',[[1,2,3],[0,1,4],[5,6,0]]),('fraction',[(1,3),(2,7)]),('gcd',[12,18])]
history={}
for family,x in training:
    route=fixed[family]
    assert calc(route,x)==ref(family,x)
    history[family]=route
cases=[('D1','det',[[4,1,2],[3,-2,5],[1,6,3]]),('D2','det',[[2,7,1],[4,0,-2],[6,3,5]]),('F1','fraction',[(11,24),(-3,14),(5,18)]),('F2','fraction',[(7,22),(9,35),(-2,15)]),('G1','gcd',[252,198]),('G2','gcd',[391,299])]
p=req('/props',timeout=5);model=Path(p['model_path']).name
deadline=time.monotonic()+180
for ident,family,x in cases:
    expected=ref(family,x)
    for arm in ['fixed','history','model']:
        if time.monotonic()>deadline:raise SystemExit('budget exhausted')
        start=time.monotonic()
        row={'id':ident,'family':family,'input':x,'expected':str(expected),'arm':arm,'model':model,'tokens':0}
        route=None
        if arm=='fixed':route=fixed[family]
        elif arm=='history':route=history.get(family)
        else:
            prompt=f'Select one procedure for mathematical task type {family}. A=3 by 3 matrix determinant; B=sum signed rational fractions; C=greatest common divisor. Reply with exactly one letter A, B, or C.'
            try:
                slots=req('/slots',timeout=5)
                if isinstance(slots,list) and any(s.get('is_processing') for s in slots):raise RuntimeError('server busy')
                r=req('/v1/chat/completions',{'model':model,'messages':[{'role':'user','content':prompt}],'temperature':0,'max_tokens':16,'chat_template_kwargs':{'enable_thinking':False},'cache_prompt':False})
                route=(r['choices'][0]['message'].get('content') or '').strip()
                row.update(prompt=prompt,response=route,usage=r.get('usage'),tokens=r['usage']['total_tokens'])
            except Exception as e:row['error']=type(e).__name__+': '+str(e)
        row['route']=route
        # Restrict arithmetic procedure application to correct input type.
        row['correct']=False
        if route==fixed[family]:
            result=calc(route,x);row.update(result=str(result),correct=result==expected)
        row['seconds']=round(time.monotonic()-start,6)
        with out.open('a',encoding='utf-8') as f:f.write(json.dumps(row)+'\n')
        print(ident,arm,row['correct'],row['tokens'],flush=True)
        if 'error'in row:raise SystemExit('transport error')

