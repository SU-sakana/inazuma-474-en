"""Build an LP for a bounded local replacement search. No solver required to export."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse
import json
from construct import RULES

def smooth(x,primes):
    for p in primes:
        while x%p == 0:
            x //= p
    return x == 1

def choices(N,primes):
    D = [q for q in range(4,2*N+1,4) if smooth(q,primes)]
    V = {q*m//4 for q in D if q%8 == 4 for m in (1,3,5,7) if q*m <= 6*N}
    opts = {}
    for q in D:
        opts[q] = [(0,0),(2,2),(2,-2)]
        if q%8 == 0:
            opts[q].extend((0,b) for b in (-8,-6,-4,4,6,8))
        if any(4*q%m == 0 and 4*q//m in D for m in (6,10,14)):
            opts[q].extend([(2,6),(2,-6)])
    for v in sorted(V):
        if not smooth(v,primes):
            continue
        bs = [-3,-1,0,1,3]
        if any(v%m==0 and 4*v//m in D for m in (3,5,7,9,11)):
            bs.extend([-5,5])
        opts[v] = list(product((1,3),bs))
    return D,opts

def build(N,primes):
    D,opts = choices(N,primes)
    var = {}
    by_speed = defaultdict(set)
    for v in opts:
        for a,b in opts[v]:
            j = 1+len(var)
            var[j] = (v,a,b)
            by_speed[v].add(j)
    cover = set()
    for q,k in product(D,(1,3)):
        event = defaultdict(list)
        for v,indices in by_speed.items():
            if 4*v%q:
                continue
            m = 4*v//q
            for j in indices:
                _,a,b = var[j]
                if (m*k+a)%4:
                    continue
                l,r = max(-1,F(-4-b,m)), min(1,F(4-b,m))
                if l < r:
                    event[l].append(j)
                    event[r].append(-j)
        active = set()
        assert min(event)==-1 and max(event)==1
        for t in sorted(event)[:-1]:
            for j in event[t]:
                if j > 0:
                    active.add(j)
                else:
                    active.remove(-j)
            assert active
            cover.add(frozenset(active))
    minimal = []
    for row in sorted(cover,key=lambda x:(len(x),sorted(x))):
        if not any(m <= row for m in minimal):
            minimal.append(row)
    return D,var,list(by_speed.values()),minimal

def check(N,rules,model):
    D,var,cols,rows = model
    T,h,s,A = max((r for r in rules if r[0]<=N),key=lambda r:r[1])
    selected = {i for i,(v,a,b) in var.items() if A.get(v, (0,0) if v in D else None) == (a,b)}
    assert len(selected) == len(D)-h
    assert all(len(c & selected) <= 1 for c in cols)
    assert all(c & selected for c in rows)
    print(f"Confirmed a feasible solution: N={N}, h={h}, {N-h} runners")

def emit(N,primes,model,name):
    D,var,cols,rows = model
    def term(ids):
        return " + ".join("x"+str(j) for j in sorted(ids))
    lp = Path(name+".lp")
    meta = Path(name+".json")
    if lp.exists() or meta.exists():
        raise SystemExit("Use a new --out prefix")
    with lp.open("x") as f:
        print("Minimize\n obj: "+term(var)+"\nSubject To",file=f)
        for ids in cols:
            print(" "+term(ids)+" <= 1",file=f)
        for ids in rows:
            print(" "+term(ids)+" >= 1",file=f)
        print("Binary",file=f)
        for j in var:
            print(" x"+str(j),file=f)
        print("End",file=f)
    with meta.open("x") as f:
        json.dump({"N":N,"primes":primes,"fixed":N-len(D),"choices":var},f,indent=1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("N",type=int,help="number before replacement, e.g. 480 or 540")
    parser.add_argument("--out",help="export .lp and .json with this new prefix")
    parser.add_argument("--prime",type=int,choices=(5,7,11,13),default=7)
    args = parser.parse_args()
    if args.N<2:
        parser.error("N must be at least 2")
    primes = [p for p in (2,3,5,7,11,13) if p<=args.prime]
    model = build(args.N,primes)
    D,var,cols,rows = model
    print(f"{len(var)} options, {len(rows)} covering constraints, fixed={args.N-len(D)}")
    if args.N in [480,540] and args.prime == 7:
        check(args.N,RULES,model)
    if args.out:
        emit(args.N,primes,model,args.out)
