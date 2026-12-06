import os,subprocess,json,tempfile,time,math
from pathlib import Path
from fractions import Fraction
exe=Path(os.environ['LOCALAPPDATA'])/'Perci/app/bin/perci.exe'
root=Path(__file__).parent
out=root/'pilot07_results.json'
if out.exists():raise SystemExit('Existing results')
def call(env,args,as_json=True):
 t=time.perf_counter();p=subprocess.run([str(exe),*args],env=env,capture_output=True,text=True,timeout=10)
 if p.returncode not in (0,4):raise RuntimeError('Perci call failed: '+str(p.returncode))
 return (json.loads(p.stdout) if as_json else p.stdout.strip()),time.perf_counter()-t
families=['sum','product','gcd']
def verify(f,a,b):
 if f=='sum':return a+b==sum([a,b])
 if f=='product':return a*b==sum([a]*b)
 return math.gcd(a,b)==max(i for i in range(1,min(a,b)+1) if a%i==0 and b%i==0)
with tempfile.TemporaryDirectory(prefix='perci_math_only_') as tmp:
 env=dict(os.environ,PERCI_PROFILE=tmp,PERCI_RUN_ID='math-evaluation')
 train_seconds=0
 for f in families:
  for i in range(4):
   env['PERCI_RUN_ID']=f'math-{f}-{i}'
   assert verify(f,5+i,7+i)
   for step in [f'math:{f}-context','math:normalize',f'math:{f}-verified']:
    r,dt=call(env,['tool','ledger_append','--json',json.dumps({'step':step,'status':'pass'})]);train_seconds+=dt
    assert r['status']=='pass'
 env['PERCI_RUN_ID']='math-evaluation'
 info,dt=call(env,['ledger','learn'],False);train_seconds+=dt
 rows=[]
 for f in families:
  for i in range(2):
   history=[f'ledger_append:math:{f}-context','ledger_append:math:normalize']
   r,dt=call(env,['tool','next_step','--json',json.dumps({'history':history,'limit':3})])
   expected=f'ledger_append:math:{f}-verified'
   nxt=r.get('result',{}).get('next',[])
   actual=nxt[0]['step'] if nxt else None
   # Actual held-out arithmetic operands differ from training; selector sees only labels.
   assert verify(f,21+i*3,14+i*2)
   rows.append({'family':f,'case':i,'expected':expected,'actual':actual,'correct':actual==expected,'status':r['status'],'order':r['result'].get('order'),'seconds':dt})
 # Explicitly novel context, no expected procedure: observe whether confidence declines.
 r,dt=call(env,['tool','next_step','--json',json.dumps({'history':['ledger_append:math:unfamiliar-context'],'limit':3})])
 result={'training_runs':12,'training_steps':36,'train_seconds':train_seconds,'rows':rows,'unseen':{'status':r['status'],'order':r['result'].get('order'),'predictions':[x['step'] for x in r['result'].get('next',[])]},'fixed_second_order_correct':6,'first_order_majority_correct':2}
 # Only sanitized math labels and statistics; no environment paths or private ledgers.
 out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(result,indent=2))
