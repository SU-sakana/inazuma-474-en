"""Rational certificates for the two specific speed sets on a 481 metre track."""
from pathlib import Path
from fractions import Fraction as F
import csv

DIR = Path(__file__).resolve().parent
L = 481
if not __debug__:
    raise SystemExit("Run without -O. The checks require assertions.")

def read_csv(n):
    P = {}
    with (DIR / f"runners{n}.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f)
        assert next(rows) == ["speed", "phase_numerator", "phase_denominator"]
        for row in rows:
            v, num, den = map(int, row)
            assert v > 0 and v not in P and 0 <= num < den
            assert den == 4 * (n + 7)
            P[v] = num
    assert len(P) == n
    return P

def distance(u, num, per, i, D):
    # Metres at time i/D, with initial position num/per in turns.
    H = per * D
    z = (u*i*per + num*D) % H
    return F(L * min(z, H-z), H)

def pair(P, per, rho, i, D, j, a, b):
    assert a != b and a+b == D and P[a] == P[b] == 0
    assert (a*i % D, b*i % D, a*j % D, b*j % D) == (2, D-2, D-2, 2)
    R = F(2*L,D)
    # Shift both test times by -e_b/(L*b). Speed b regains its
    # nominal position. Speed a moves away in one of the two tests.
    assert R + rho*(1+F(a,b)) < F(L,2)
    floor = R
    for u, nu in P.items():
        if u in (a,b):
            continue
        nominal = min(distance(u,nu,per,t,D) for t in (i,j))
        floor = min(floor, nominal-rho*(1+F(u,b)))
    assert floor > 1, (i, D, j, a, b, floor)
    return floor

def verify_barriers(alternate=False):
    if alternate:
        from construct import construct
        P,Q473 = construct(480),construct(479)
        filename = "alternate1d3.csv"
        print("Configurations from construct.py:")
    else:
        P,Q473 = read_csv(474),read_csv(473)
        filename = "witness1d3.csv"
        print("Configurations from the archived CSV files:")
    seen = set()
    singles = pairs = 0
    rho = F(1,3)
    floor = L
    with (DIR / filename).open(newline="") as f:
        rows = csv.reader(f)
        assert next(rows) == ["deleted", "type", "i", "denominator", "j", "a", "b"]
        for v, mode, *params in rows:
            v = int(v)
            assert v in P and v not in seen
            seen.add(v)
            Q = P.copy()
            del Q[v]
            i, D, j, a, b = map(int,params)
            assert 0 <= i < D and 0 <= j < D
            if mode == "single":
                singles += 1
                bound = min(distance(u,nu,1924,i,D) for u,nu in Q.items()) - rho
            else:
                assert mode == "pair" and D == v
                pairs += 1
                bound = pair(Q,1924,rho,i,D,j,a,b)
            assert bound > 1
            floor = min(floor,bound)
    assert seen == P.keys()
    print(f"474 minus one, shifts <= 1/3 m: {singles} single, {pairs} pair, lower bound {floor} m")
    Q = Q473
    z = pair(Q,1920,F(3,5),839,960,121,238,722)
    assert z == F(86809,86640)
    print(f"Redesigned 473, shifts <= 60 cm: lower bound {z} m")
    z = pair(Q,1920,F(599,1000),839,960,121,238,722)
    assert z == F(481,480)
    print(f"Redesigned 473, shifts <= 59.9 cm: lower bound {z} m")

if __name__ == "__main__":
    verify_barriers()
    verify_barriers(True)
