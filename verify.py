import json
from pathlib import Path
from fractions import Fraction
d=json.loads(Path(__file__).with_name("evidence.json").read_text(encoding="utf-8-sig"))
assert sum(d["outcomes"].values())==d["entries"]
assert d["math_entries"]-d["math_unique_keys"]==d["math_repeat_occurrences"]
assert d["token_cost"] is None
def savings(N,k,F,R,H,M,S):
    return k*(F-R)-(N-k)*H-N*M-S
checks=0
for N in range(1,21):
    for k in range(N+1):
        for F in range(1,5):
            for R in range(5):
                for H in range(3):
                    M,S=1,2
                    assert savings(N,k,F,R,H,M,S)==N*F-(S+k*R+(N-k)*(F+H)+N*M)
                    checks+=1
print("Aggregate consistency checks passed; accounting identities:",checks)
print("Exact repeated math occurrence rate:",Fraction(d["math_repeat_occurrences"],d["math_entries"]))

