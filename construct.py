"""Reproduce the local replacements, count the saving, and export a configuration."""
import argparse
import csv
import json
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from pathlib import Path

DIR = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Run without -O. The checks require assertions.")

def load_rules():
    data = json.loads((DIR / "rules.json").read_text(encoding="utf-8"))
    rules = []
    for r in data:
        T, h, s = (r[k] for k in ("threshold", "gain", "span"))
        assert all(type(x) is int and x > 0 for x in (T,h,s))
        A = {}
        for v in r["delete"]:
            assert v not in A and v%2 == 0
            A[v] = None
        for a,b,vs in r["install"]:
            assert type(a) is type(b) is int
            for v in vs:
                assert v not in A
                A[v] = (a,b)
        for v in A:
            assert type(v) is int and v > 0
            if v%2 == 0:
                assert v%4 == 0 and v <= 2*T
            z = v
            for p in [2,3,5]:
                while z%p == 0:
                    z //= p
            assert z in {7**j for j in range(s)}
        assert len(r["delete"])-sum(v%2 for v in A) == h
        rules.append((T,h,s,A))
    return rules

RULES = load_rules()
T0 = min(t for t,_,_,_ in RULES)
H = max(h for _,h,_,_ in RULES)
RES = [r for r in range(1,211) if gcd(r,210)==1]
PREFIX = [sum(r <= x for r in RES) for x in range(210)]
assert len(RES)==48 and 7*H < 6*T0

def local(T,h,s,A):
    # Only explicitly listed speeds may help, including phase (0,0).
    checks = 0
    for q,x in A.items():
        if q%2 or x == (0,0):
            continue
        for k in (1,3):
            pieces = []
            for v,y in A.items():
                if y is None or (4*v)%q:
                    continue
                a,b = y
                m = 4*v//q
                if (m*k+a)%4 == 0:
                    pieces.append((F(-4-b,m),F(4-b,m)))
            end = -1
            for l,r in sorted(pieces):
                if l > end:
                    break
                end = max(end,r)
            assert end >= 1, (T,h,q,k,end)
            checks += 1
    return checks

@lru_cache(None)
def best(x):
    """Return (gain, tuple of (relative multiplier, rule index))."""
    if x < T0:
        return 0, ()
    g,P = best(x//7)
    choice = (g, tuple((7*m,i) for m,i in P))
    for i,(T,h,s,_) in enumerate(RULES):
        if x < T:
            continue
        u = 7**s
        g,P = best(x//u)
        if h+g > choice[0]:
            choice = (h+g, ((1,i),)+tuple((u*m,j) for m,j in P))
    return choice

def jumps(X):
    # Every possible discontinuity of best(x) is of the form T*7**k.
    points = set()
    for t,_,_,_ in RULES:
        while t <= X:
            points.add(t)
            t *= 7
    U = []
    for x in sorted(points):
        h = best(x)[0]
        assert h >= len(U)
        U.extend([x]*(h-len(U)))
    return U

def coprime_count(y):
    return (y//210)*48 + PREFIX[y%210]

def count(N,U):
    return sum(coprime_count(N//t) for t in U)

def choose(n):
    # An upper bound uses at most H runners per occupied exponent.
    assert n > 0
    h = 7*H*n//(6*T0-7*H)
    U = jumps(n+h)
    while True:
        g = count(n+h,U)
        if g == h:
            return n+h
        assert 0 <= g < h
        h = g

def construct(N):
    assert N > 0
    per = 4*(N+1)
    P = dict.fromkeys(range(2,2*N+1,2),0)
    gain = 0
    used = set()
    for c in range(1,N//T0+1):
        if gcd(c,210) != 1:
            continue
        g,plan = best(N//c)
        for m,i in plan:
            t,h,s,A = RULES[i]
            assert t*m*c <= N
            for v,y in A.items():
                w = c*m*v
                assert w not in used and (w in P) == (w%2==0)
                used.add(w)
                if y is None:
                    del P[w]
                else:
                    a,b = y
                    P[w] = (a*(N+1)+b)%per
        gain += g
    assert gain == count(N,jumps(N)) == N-len(P)
    return P

def export(P,N,path):
    with Path(path).open("x",newline="",encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["speed","phase_numerator","phase_denominator"])
        w.writerows((v,P[v],4*(N+1)) for v in sorted(P))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--runners",type=int,help="number of runners n")
    group.add_argument("--track",type=int,help="integer circumference N+1 in metres (radius 1 m)")
    parser.add_argument("--out",help="new CSV path (no overwrite)")
    args = parser.parse_args()
    if (args.runners is not None and args.runners < 1) or (args.track is not None and args.track < 2):
        parser.error("need n >= 1 or N+1 >= 2")
    for row in RULES:
        local(*row)
    N = choose(args.runners) if args.runners is not None else args.track-1
    n = N-count(N,jumps(N))
    assert args.runners is None or n==args.runners
    print(f"N={N}, runners={n}, saved={N-n}, radius <= 1/{N+1}")
    if args.out:
        export(construct(N),N,args.out)
