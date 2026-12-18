"""Verify the finite certificates without an optimizer. Use Python 3.9+ without -O."""
from math import ceil
from fractions import Fraction as F
from construct import (DIR, T0, PREFIX, RULES, best, choose, construct, count,
                       jumps, local)
from barrier import read_csv, verify_barriers
import csv

def all_times(P,N):
    """Independent check for every time. P[v]/(4*(N+1)) is the phase."""
    K = 4
    H = K*(N+1)
    B = max(P)**2+1
    intervals = []
    for v,p in P.items():
        assert v > 0 and 0 <= p < H
        for k in range(v+2):
            l = k*H-p-K
            r = l+2*K
            if l <= v*H and r >= 0:
                # Distinct left endpoints without the common denominator H
                # differ by at least 1/max(P)^2, so the floor preserves order.
                intervals.append((l*B//v,l,r,v))
    intervals.sort()
    top,den = 0,1
    ties = []
    for _,l,r,v in intervals:
        assert l*den <= top*v, ("gap", F(top,den*H), F(l,v*H))
        if l*den == top*v:
            ties.append(F(l,v*H))
        if r*den > top*v:
            top,den = r,v
    assert top >= H*den
    for t in ties:
        def dist(u):
            r = (u*t+F(P[u],H))%1
            return min(r,1-r)
        if min(map(dist,P)) == F(1,N+1):
            return len(intervals),t
    raise AssertionError("no equality witness found")

def theorem():
    checks = sum(local(*row) for row in RULES)
    print(f"{len(RULES)} rules, {checks} rational covers")
    assert T0 == 96
    density = F(8,35)
    loss = max(density*(r+1)-PREFIX[r] for r in range(210))
    assert loss == F(53,35)
    U = jumps(1000000)
    assert all(best(t)[0] >= j for j,t in enumerate(U,1))
    alpha = sum(density/t for t in U)
    assert len(RULES) == 35 and checks == 5346
    assert len(U) == 74 and alpha == F(153885653,14521248000)
    assert 96*alpha > 1
    H0 = ceil(loss*len(U)/(96*alpha-1))
    for h in range(1,H0):
        assert count(96*h,U) >= h, h
    print(f"J={len(U)}, alpha={alpha}, loss={loss}, h0={H0}")
    print("All h >= 1 verified: G(96*h) >= h")
    assert 95*alpha > 1
    H1 = ceil(loss*len(U)/(95*alpha-1))
    assert (H0,H1)==(6463,16624)
    for h in range(550,H1):
        assert count(95*h,U) >= h, h
    assert count(51675+549,U) >= 549
    print(f"h1={H1}. All n >= 51675 verified for floor(n/94)")
    # Infinite extension: when x >= 7*tA, two span-1 replacements
    # dominate any span >= 2. From there best(x)=A+best(x//7).
    A = max(h for _,h,s,_ in RULES if s == 1)
    tA = min(T for T,h,s,_ in RULES if s == 1 and h == A)
    assert all(h <= 2*A for _,h,_,_ in RULES)
    V = jumps(7*tA)
    slope = sum(density/t for t in V) + sum(density/(6*t) for t in V if t>tA)
    ratio = slope/(1-slope)
    assert (A,tA)==(19,9600)
    assert slope == F(498607,47040000) and ratio == F(498607,46541393)
    assert len(construct(9600)) == 9496 and choose(10000) == 10109
    assert alpha <= slope < 1 and ratio > F(1,94)
    print("A =",A,"tA =",tA,"V =",V)
    print(f"slope={slope}, liminf E_n/n >= {ratio} ~ {float(ratio):.10f}")
    print("G(480) =",count(480,U),"G(539) =",count(539,U),"G(540) =",count(540,U))
    assert (count(480,U),count(539,U),count(540,U)) == (6,6,7)
    for n in [85,95,189,236,379,426,473,474,533,712,831,950,1000,10000,100000,1000000]:
        N = choose(n)
        assert N >= n+n//95
        if n <= 100000:
            assert len(construct(N)) == n
        print(f"n={n:7}, h={N-n:6}, radius <= 1/{N+1}")
    return U

def examples():
    for n in (473,474):
        N = n+6
        P = read_csv(n)
        size,t = all_times(P,N)
        print(f"archived n={n}, {size} intervals, exact 1/{N+1} at {t}")
        alt = construct(N)
        assert alt != P and len(alt) == n
        size,t = all_times(alt,N)
        print(f"alternate n={n}, {size} intervals, exact 1/{N+1} at {t}")
    for N in (192,240,384,432,540,600,720,840,960):
        P = construct(N)
        size,t = all_times(P,N)
        path = DIR / f"runners{len(P)}.csv"
        if N in [432,540,720,840,960]:
            with path.open(newline="") as f:
                rows = list(csv.reader(f))
                assert rows[0] == ["speed","phase_numerator","phase_denominator"]
                assert [tuple(map(int,r)) for r in rows[1:]] == [(v,P[v],4*(N+1)) for v in sorted(P)]
        print(f"N={N}, n={len(P)}, {size} intervals, exact 1/{N+1} at {t}")

if __name__ == "__main__":
    theorem()
    verify_barriers()
    verify_barriers(True)
    examples()
    print("PASS")
