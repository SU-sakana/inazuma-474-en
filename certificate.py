from fractions import Fraction as F
from pathlib import Path
import csv
from check474 import ROWS, REMOVE, layout
from construct import construct, local, RULES

def chain(A,q,k):
    cand = []
    for v, pair in sorted(A.items()):
        if pair is None or (4*v)%q:
            continue
        a,b = pair
        m = 4*v//q
        if (m*k+a)%4 == 0:
            cand.append((F(-4-b,m),F(4-b,m),v))
    end = -1
    path = []
    while end < 1:
        r,v = max((right,-v) for left,right,v in cand if left<=end<right)
        path.append(-v)
        end = r
    return path

def certificate():
    T,h,s,A = next(row for row in RULES if row[:2]==(432,6))
    gone = {q for q,x in A.items() if x is None}
    assert gone == set(REMOVE)
    assert {v:(a,b) for a,b,vs in ROWS for v in vs} == {
        v:x for v,x in A.items() if x is not None and x!=(0,0)}
    Q = sorted(v for v,x in A.items() if v%2==0 and x!=(0,0))
    assert len(Q)==55 and local(T,h,s,A)==110
    return [(q,chain(A,q,1),chain(A,q,3)) for q in Q]

def label(vs):
    return ' '.join(map(str,vs))

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit('Run without -O')
    for N in (479,480):
        D = N+1
        p = layout(D)
        assert p == construct(N)
        path = Path(__file__).resolve().parent / f"paper{N-6}.csv"
        with path.open(newline="",encoding="utf-8-sig") as f:
            data = csv.reader(f)
            assert next(data) == ["speed","phase_numerator","phase_denominator"]
            assert [tuple(map(int,row)) for row in data] == [(v,p[v],4*D) for v in sorted(p)]
        assert min(abs((2*v+j+2*D)%(4*D)-2*D) for v,j in p.items() if j) == 28
    rows = certificate()
    print(f"PASS: {len(rows)} speeds, {2*len(rows)} covers. Both layouts agree.")
    for q,left,right in rows:
        print(f"{q:>3}  {label(left):<16} {label(right)}")
