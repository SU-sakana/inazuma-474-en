"""Check the 474- and 473-runner examples at all times. Python 3.9+, no input files."""
from fractions import Fraction as F

# Start all runners with speeds 2, 4, ..., 2(L-1) at the flag.
REMOVE = (
    4, 8, 20, 32, 40, 56, 72, 84, 100, 108, 112, 120, 128,
    140, 144, 200, 480, 540, 672, 720, 768, 840, 864,
)
# Each row is (a, b, speeds). The starting phase is (a*L+b)/(4*L) modulo one lap.
ROWS = [
    (0, -8, [504]),
    (0, -4, [16, 80, 280]),
    (0,  4, [64, 160, 224, 256, 288, 400]),
    (0,  8, [648]),
    (1, -3, [63]),
    (1, -1, [25, 45, 75, 225, 405]),
    (1,  0, [21]),
    (1,  1, [135]),
    (1,  3, [7]),
    (2, -6, [600]),
    (2, -2, [36, 48, 96, 168, 180, 192, 216, 240, 300, 324, 336, 384, 432]),
    (2,  2, [12, 24, 28, 60, 252, 360, 420]),
    (3, -1, [5, 81]),
    (3,  1, [3, 9, 27, 315]),
    (3,  3, [35, 105]),
]

def layout(L):
    """L is the reciprocal radius in laps. Use L=480 for the 473-runner layout even on a 481 m track."""
    p = dict.fromkeys(range(2, 2*L, 2), 0)
    for v in REMOVE:
        del p[v]
    changed = set()
    for a, b, speeds in ROWS:
        for v in speeds:
            if v <= 0 or v in changed or (v % 2 == 0) != (v in p):
                raise ValueError(("bad speed", v))
            p[v] = (a*L+b) % (4*L)
            changed.add(v)
    if (len(REMOVE), len(changed), sum(v%2 for v in p), len(p)) != (23, 49, 17, L-7):
        raise ValueError("wrong counts")
    return p

def cover(p, L):
    """Merge closed intervals by left endpoint using rational comparisons over the full period [0, 1]."""
    spans = []
    for v, code in p.items():
        for k in range(v+2):
            w = 4*L*k - code
            if w+4 >= 0 and w-4 <= 4*L*v:
                spans.append((F(w-4, 4*L*v), F(w+4, 4*L*v)))
    end = F(0)
    for left, right in sorted(spans):
        if left > end:
            raise ValueError(("gap", end, left))
        end = max(end, right)
    if end < 1:
        raise ValueError(("gap", end, 1))
    return len(spans)

def signed_turns(v, code, L, t):
    return (v*t + F(code, 4*L) + F(1, 2)) % 1 - F(1, 2)

def verify(L, expected):
    p = layout(L)
    count = cover(p, L)
    t = F(1, 2*L)
    pos = {v: L*signed_turns(v, c, L, t) for v, c in p.items()}
    near = {v: x for v, x in pos.items() if abs(x) <= 1}
    if count != expected or near != {2: 1, 2*L-2: -1}:
        raise ValueError((count, near))
    print(f"PASS n={len(p)}  intervals={count}  gamma=1/{L}  t={t}")
    print(f"     +1 at v=2, -1 at v={2*L-2}  (units of 1/{L} turn)")
    print(f"     worst distance on 481 m track = {F(481,L)} m")
    return p

def barrier(p):
    # Shift both times to reset speed 722. Speed 238 has the same displacement at both times.
    a, b = 238, 722
    times = (F(839,960), F(121,960))
    def metres(v, t):
        return 481*signed_turns(v, p[v], 480, t)
    R = F(481,480)
    if [(metres(a,t),metres(b,t)) for t in times] != [(R,-R),(-R,R)]:
        raise ValueError("wrong pair")
    for rho, expected in [(F(599,1000),R), (F(3,5),F(86809,86640))]:
        if R + rho*(1+F(a,b)) >= F(481,2):
            raise ValueError("wraparound")
        worst = R
        for v in p:
            if v not in (a,b):
                d = min(abs(metres(v,t)) for t in times)
                worst = min(worst, d-rho*(1+F(v,b)))
        if worst != expected or worst <= 1:
            raise ValueError(("lower bound", worst))
        print(f"PASS n=473  shifts <= {rho} m  worst distance >= {worst} m")

if __name__ == "__main__":
    verify(481, 226643)
    barrier(verify(480, 225682))
