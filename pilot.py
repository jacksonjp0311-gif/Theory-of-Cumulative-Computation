import json,time,urllib.request,random,re,sys
from fractions import Fraction
from pathlib import Path
root=Path(__file__).parent
URL="http://127.0.0.1:8082"
def req(path,data=None,timeout=40):
    r=urllib.request.Request(URL+path, data=None if data is None else json.dumps(data).encode(),headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(r,timeout=timeout) as f:return json.load(f)
def det(m):
    a,b,c=m[0];d,e,f=m[1];g,h,i=m[2]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
cases=[
 ("d1","det","Find the determinant of [[7,-3,5],[2,8,-4],[-6,1,9]].",str(det([[7,-3,5],[2,8,-4],[-6,1,9]]))),
 ("d2","det","Find the determinant of [[-8,4,11],[3,7,-2],[5,-9,6]].",str(det([[-8,4,11],[3,7,-2],[5,-9,6]]))),
 ("r1","frac","Compute 17/42 - 13/56 + 29/75.",str(Fraction(17,42)-Fraction(13,56)+Fraction(29,75))),
 ("r2","frac","Compute 23/84 + 19/55 - 11/72.",str(Fraction(23,84)+Fraction(19,55)-Fraction(11,72))),
]
hints={"det":"For rows (a,b,c),(d,e,f),(g,h,i), use a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g).",
       "frac":"Use a common denominator, then reduce numerator and denominator by their greatest common divisor."}
# Hand-authored hints are deliberately shared between procedure and expert arms.
# Exact pattern lookup has no hits: every problem is unique.
plan=[]
for case in cases:
    for arm in ["fresh","procedure","expert"]:
        plan.append((case,arm))
random.Random(20261206).shuffle(plan)
props=req("/props",timeout=5)
model=Path(props["model_path"]).name
records=root/"pilot_results.jsonl"
if records.exists():raise SystemExit("Existing pilot receipts; do not overwrite.")
deadline=time.monotonic()+540
for case,arm in plan:
    if time.monotonic()>deadline:break
    ident,family,question,answer=case
    prompt=question+" Return a single reduced fraction or integer on the last line as ANSWER: value. Show a brief calculation."
    if arm!="fresh":prompt+="\nVerified mathematical method: "+hints[family]
    t=time.monotonic()
    row={"id":ident,"family":family,"arm":arm,"expected":answer,"prompt":prompt,"model":model}
    try:
        slots=req("/slots",timeout=5)
        if isinstance(slots,list) and any(s.get("is_processing") for s in slots):raise RuntimeError("server busy")
        response=req("/v1/chat/completions",{"model":model,"messages":[{"role":"user","content":prompt}],"temperature":0,"seed":20261206,"max_tokens":160,"chat_template_kwargs":{"enable_thinking":False},"cache_prompt":False},timeout=min(45,max(1,int(deadline-time.monotonic()))))
        msg=response["choices"][0]["message"]
        content=msg.get("content") or ""
        hits=re.findall(r"ANSWER:\s*([-+]?\d+(?:/\d+)?)",content,re.I)
        correct=bool(hits) and Fraction(hits[-1])==Fraction(answer)
        row.update(content=content,correct=correct,usage=response.get("usage"),finish=response["choices"][0].get("finish_reason"))
    except Exception as e:row.update(error=type(e).__name__+": "+str(e),correct=False)
    row["seconds"]=round(time.monotonic()-t,3)
    with records.open("a",encoding="utf-8") as f:f.write(json.dumps(row)+"\n");f.flush()
    print(ident,arm,row["correct"],row.get("usage"),row.get("error"),flush=True)
    if "error" in row:break

