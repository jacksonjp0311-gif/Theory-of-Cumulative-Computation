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
 ("d1","det","Find the determinant of [[3,-2,1],[4,5,-1],[2,1,3]].",str(det([[3,-2,1],[4,5,-1],[2,1,3]]))),
 ("d2","det","Find the determinant of [[2,3,-1],[1,-2,4],[5,1,2]].",str(det([[2,3,-1],[1,-2,4],[5,1,2]]))),
 ("r1","frac","Compute 7/18 - 5/24 + 11/36.",str(Fraction(7,18)-Fraction(5,24)+Fraction(11,36))),
 ("r2","frac","Compute 13/30 + 7/20 - 5/12.",str(Fraction(13,30)+Fraction(7,20)-Fraction(5,12))),
]
hints={"det":"For rows (a,b,c),(d,e,f),(g,h,i), use a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g).",
       "frac":"Use a common denominator, then reduce numerator and denominator by their greatest common divisor."}
# Hand-authored hints are deliberately shared between procedure and expert arms.
# Exact pattern lookup has no hits: every problem is unique.
plan=[]
for case in cases:
    for arm in ["fresh","procedure","expert"]:
        plan.append((case,arm))
random.Random(20261207).shuffle(plan); plan.sort(key=lambda v: v[1]!="fresh")
props=req("/props",timeout=5)
model=Path(props["model_path"]).name
records=root/"pilot02_results.jsonl"
if records.exists():raise SystemExit("Existing pilot receipts; do not overwrite.")
deadline=time.monotonic()+540
baseline=[]
for case,arm in plan:
    if time.monotonic()>deadline:break
    if arm!="fresh" and (len(baseline)!=4 or not all(baseline)):break
    ident,family,question,answer=case
    prompt=question+" Return ONLY the reduced fraction or integer. No explanation, no markdown, no calculation."
    if arm!="fresh":prompt+="\nVerified mathematical method: "+hints[family]
    t=time.monotonic()
    row={"id":ident,"family":family,"arm":arm,"expected":answer,"prompt":prompt,"model":model}
    try:
        slots=req("/slots",timeout=5)
        if isinstance(slots,list) and any(s.get("is_processing") for s in slots):raise RuntimeError("server busy")
        response=req("/v1/chat/completions",{"model":model,"messages":[{"role":"user","content":prompt}],"temperature":0,"seed":20261206,"max_tokens":384,"chat_template_kwargs":{"enable_thinking":False},"cache_prompt":False},timeout=min(45,max(1,int(deadline-time.monotonic()))))
        msg=response["choices"][0]["message"]
        content=msg.get("content") or ""
        hits=re.findall(r"^\s*([-+]?\d+(?:/\d+)?)\s*$",content)
        correct=bool(hits) and Fraction(hits[-1])==Fraction(answer)
        row.update(content=content,correct=correct,usage=response.get("usage"),finish=response["choices"][0].get("finish_reason"))
    except Exception as e:row.update(error=type(e).__name__+": "+str(e),correct=False)
    row["seconds"]=round(time.monotonic()-t,3)
    with records.open("a",encoding="utf-8") as f:f.write(json.dumps(row)+"\n");f.flush()
    print(ident,arm,row["correct"],row.get("usage"),row.get("error"),flush=True)
    if arm=="fresh":baseline.append(row["correct"])
    if "error" in row:break


