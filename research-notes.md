# Saving one runner per 95 and the limits of two 473-runner layouts

**Research note · 18 December 2026 · English edition · Not peer reviewed**

We normalise one lap to length 1. A fixed observer stands at the flag and is excluded from the runner count. The runners have distinct positive integer speeds $v_i$ in laps per unit time. Their starting positions $s_i$ in laps may be chosen independently. Write $\lVert x\rVert$ for the distance from $x$ to the nearest integer. The largest distance from the flag to the nearest runner over one period is

$$
\gamma(v,s)=\max_{0\le t\le 1}\min_{1\le i\le n}\lVert v_i t+s_i\rVert.
$$

Let $\Gamma(n)$ be the infimum of $\gamma$ over all such $n$-runner configurations. We measure the improvement over the baseline by $E_n=1/\Gamma(n)-(n+1)$. On a track of length $L$ metres, a configuration with $\gamma\le 1/L$ puts at least one runner within 1 m of the flag at every instant.

[Illustrated proof](./proof-474.pdf) · [Verification instructions](./README.md) · [Expected results](./verification.txt)

## Results and scope

- We obtain $E_n\ge\lfloor n/95\rfloor$ for every positive integer $n$. For $n\ge 51{,}675$ we obtain $E_n\ge\lfloor n/94\rfloor$. Our earlier construction gave $\lfloor n/114\rfloor$.
- The asymptotic bound is $\liminf_{n\to\infty}E_n/n\ge 498607/46541393\approx 0.0107131946$.
- A second 474-runner configuration attains $\gamma=1/481$. The construction does not decide whether 473 runners could suffice. It leaves the common-start conjecture and the full scope of Question 8.5 unresolved. We make no claim of priority.
- On a 541 m track we remove 25 of the original 540 runners, move the starts of 32 others and add 18, leaving 533. Within the specified rules and combination procedure, the maximum saving is at most six for $N\le 539$ and reaches seven at $N=540$. This restriction is specific to the method.

The table gives a time when equality holds for each fixed configuration. We checked all times in each row by merging closed intervals. The time of equality makes the bound exact for that configuration.

| Track (m) | Baseline $N$ | Runners | Saved | Intervals | Time of equality |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 193 | 192 | 189 | 3 | 36,094 | 1/386 |
| 241 | 240 | 236 | 4 | 56,210 | 1/482 |
| 385 | 384 | 379 | 5 | 145,326 | 1/770 |
| 433 | 432 | 426 | 6 | 182,771 | 1/866 |
| 480 | 479 | 473 (earlier) | 6 | 225,482 | 1/960 |
| 480 | 479 | 473 (current) | 6 | 225,682 | 1/960 |
| 481 | 480 | 474 (earlier) | 6 | 226,073 | 3/962 |
| 481 | 480 | 474 (current) | 6 | 226,643 | 1/962 |
| 541 | 540 | 533 | 7 | 286,900 | 3/1082 |
| 601 | 600 | 593 | 7 | 355,420 | 1/1202 |
| 721 | 720 | 712 | 8 | 512,645 | 1/1442 |
| 841 | 840 | 831 | 9 | 696,871 | 3/1682 |
| 961 | 960 | 950 | 10 | 909,622 | 1/1922 |

Here 1 m corresponds to $1/(N+1)$ laps. The 473-runner rows refer to a **480 m track**. Section 4 examines what happens on a 481 m track. Another configuration considered earlier for 601 m has a different number of intervals.

For larger examples we use the proof by combining the finite rules in Sections 1–3.

| Runners $n$ | Guaranteed saving | Track length covered with a 1 m radius |
| ---: | ---: | ---: |
| 1,000 | 10 | 1,011 m |
| 10,000 | 109 | 10,110 m |
| 100,000 | 1,071 | 101,072 m |
| 1,000,000 | 10,713 | 1,010,714 m |

## Reproducing the calculations

Use Python 3.9 or later and its standard library. Run these commands in the directory containing the data. Keep assertions enabled by omitting `-O`. The two example CSV names must be unused.

```sh
python check474.py
python certificate.py
python verify.py
python construct.py --track 481 --out example474.csv
python construct.py --runners 473 --out example473.csv
python construct.py --runners 10000
python barrier.py
```

- [check474.py](./check474.py) runs independently. [certificate.py](./certificate.py) matches its coefficients to the rules and CSVs and reproduces the table on page 4. [verify.py](./verify.py) performs the finite checks below. Its last line should be `PASS`. See [verification.txt](./verification.txt).
- [construct.py](./construct.py) accepts `--track` for a circumference in whole metres with a 1 m target radius, or `--runners` for a number of runners. The optional `--out` writes the speed, starting phase numerator and denominator to a new CSV file. Phases are in laps.
- [paper474.csv](./paper474.csv) and [paper473.csv](./paper473.csv) match the two generated examples and the PDF. The comparison layouts are `runners474.csv` and `runners473.csv`. The remaining `runners*.csv` files give examples for 426, 533, 712, 831 and 950 runners.
- [barrier.py](./barrier.py) checks the local obstructions in Section 4 for the earlier and current configurations. The witness data for deleting one runner are in [witness1d3.csv](./witness1d3.csv) and [alternate1d3.csv](./alternate1d3.csv), respectively.
- Each entry in [rules.json](./rules.json) has a `threshold` $T$, a `gain` $h$ and a `span` $s$. The `delete` list removes even speeds. Each `install` entry `[a,b,[v,…]]` assigns the pair $(a,b)$ to the listed speeds. Pairs $(0,0)$ explicitly reserve helpers at the flag to prevent collisions with other rules. Unlisted even speeds retain their original starts.

## 1. Divide the times covered by each original runner

Put $\delta=1/(N+1)$. For any time $t$, mark $0,2t,\ldots,2Nt$ on the unit circle. Two marks coincide or an adjacent gap is at most $\delta$. Taking their difference gives an even speed $q\in\{2,4,\ldots,2N\}$ with $\lVert qt\rVert\le\delta$. Choose the smallest such $q$. If that runner is unchanged, it covers this time.

Every removed or shifted even speed is divisible by 4. Write $qt=k+\delta z$ with $k$ integral and $|z|\le1$. An even $k$ would make $q/2$ a smaller qualifying even speed. Thus $k$ is odd. For a replacement of speed $v$ and phase $(a+b\delta)/4$, set $m=4v/q$. If $m$ is an integer, then

$$
vt+\frac{a+b\delta}{4}=\frac{mk+a}{4}+\frac{\delta(mz+b)}4.
$$

When $mk+a\equiv0\pmod 4$, it suffices to have $|mz+b|\le4$. For each residue $k\equiv1,3\pmod 4$ we test whether the intervals

$$
\left[\frac{-4-b}{m},\frac{4-b}{m}\right]
$$

cover $[-1,1]$. The 35 rules require 5,346 such checks. This is a sufficient test. A configuration that fails it could still cover the full period by other means.

**How the Inazuma construction enters.** Write $\theta=2\pi(vt+s_0)$ and $(x,y)=(\sin\theta,\cos\theta)$. For $0<\delta<1/4$, set $B=\cot(2\pi\delta)$. The two direction tests suggested by the landing rule for ϟ give heights $y-Bx$ and $y+Bx$. Both are nonnegative exactly when the runner lies within $\delta$ laps of the flag. One height vanishes at either endpoint. The proof counts the boundary and uses closed intervals. The verifier needs no trigonometric approximations.

**Independent time check.** For a phase $p/(4L)$ and target radius $1/L$ laps, solve $|4Lvt+p-4Lk|\le4$ for integer $k$. Sort and merge all the closed intervals that intersect $[0,1]$. Their union covers a full period precisely when it starts no later than 0, has no intervening gap before 1 and reaches at least 1. An equality witness is checked separately.

## 2. Scale the replacements without collisions

Each speed in a rule, helpers included, factors as $2^i3^j5^k7^r$ with nonnegative exponents and $0\le r<s$. The even speeds are at most $2T$. Multiply every speed by a positive odd integer $d$ with $dT\le N$. This keeps the original even speeds in range and preserves $m=4v/q$ and parity. Recalculate $\delta$ for the actual track, using the same pairs $(a,b)$.

Take $d=c\,7^j$ with $\gcd(c,210)=1$. Removing the factors 2, 3, 5 and 7 recovers $c$ uniquely from any scaled speed. Distinct values of $c$ therefore use disjoint speed sets. For fixed $c$, a rule of span $s$ at exponent $j$ reserves exponents $j,\ldots,j+s-1$. Continue at $j+s$ or later to avoid collisions, even among helpers.

For $x=\lfloor N/(c\,7^j)\rfloor$ let $F(x)$ be the maximum available saving from this point. It is zero for $x<96$. Otherwise we can skip an exponent or select a feasible rule. Summing the savings over $c$ gives

$$
F(x)=\max\left\{F(\lfloor x/7\rfloor),\ \max_{(T,h,s):\,T\le x}\big(h+F(\lfloor x/7^s\rfloor)\big)\right\},
$$

$$
G(N)=\sum_{\substack{c\ge1\\\gcd(c,210)=1}}F(\lfloor N/c\rfloor).
$$

By induction, $F$ is nondecreasing and can jump only at $T\,7^j$. List the jump points as $U_1,U_2,\ldots$, repeating each according to the size of its increase. Let $C(y)$ count positive integers at most $y$ coprime to 210. Counting each unit of saving separately gives

$$
G(N)=\sum_j C(N/U_j).
$$

For a fixed $c$ we use only one optimal plan. Repeated jump points count the size of the saving from that plan.

If $N=n+h$ and $G(N)\ge h$, add $G(N)-h$ runners at previously unused positive integer speeds to the $N-G(N)$ runners obtained. This gives exactly $n$ runners and proves $E_n\ge h$.

To find the best saving in this family for a target $n$, put $H=24$, $T_0=96$ and $z=7H/(6T_0)$. At exponent $j$ there are at most $N/(T_0\,7^j)$ possible rule placements. Summing gives $G(N)\le zN$. Start at $h=\lfloor zn/(1-z)\rfloor$ and iterate $h\leftarrow G(n+h)$. Monotonicity keeps the sequence above every feasible saving, and the first update cannot increase the initial bound. The integer sequence stabilises at the largest saving allowed by this procedure.

## 3. Reduce the uniform bounds to finite checks

There are 48 reduced residue classes modulo 210. Over $r=0,\ldots,209$ the maximum of $8(r+1)/35-C(r)$ is $53/35$. The term $r+1$ allows for the fractional part of a real argument. Thus $C(y)\ge8y/35-53/35$ for $y\ge0$.

The first $J=74$ jumps, including multiplicities, are at most one million. They give

$$
\alpha=\frac8{35}\sum_{j=1}^{J}\frac1{U_j}=\frac{153885653}{14521248000},
\qquad G(N)\ge\alpha N-\frac{53J}{35}.
$$

1. Set $h=\lfloor n/95\rfloor$. Then $n+h\ge96h$. For $h\ge6{,}463$, $(96\alpha-1)h\ge53J/35$. For $1\le h\le6{,}462$ we verify $\sum_{j\le J} C(96h/U_j)\ge h$ directly. The case $h=0$ follows from the baseline.
2. For $n\ge51{,}675$, put $h=\lfloor n/94\rfloor$. Then $n+h\ge95h$. The estimate works for $h\ge16{,}624$. For $550\le h\le16{,}623$ we evaluate the truncated sum at $95h$. For $h=549$ we verify the sum at $51{,}675+549=52{,}224$ is at least 549.

### Asymptotic improvement

The largest saving from a span-one rule is 19, available at $T=9{,}600$. Every rule saves at most 24. For $x\ge67{,}200$, two consecutive span-one rules save 38, after which we can still use $F(\lfloor x/49\rfloor)$. This dominates every initial choice of span at least two. A span-one rule also improves on skipping the first exponent. Consequently

$$
F(x)=19+F(\lfloor x/7\rfloor)\qquad(x\ge67{,}200).
$$

The jumps above 67,200 are seven times those above 9,600, including multiplicities. Let $V$ be the multiset of jumps up to and including 67,200. The remaining reciprocal terms follow geometric series of ratio $1/7$. Hence

$$
\beta=\frac8{35}\left(\sum_{u\in V}\frac1u+\sum_{\substack{u\in V\\u>9600}}\frac1{6u}\right)=\frac{498607}{47040000}.
$$

Retain any finite prefix of the jump sequence, divide the lower bound by $N$ and let $N$ tend to infinity. Increasing the prefix length gives $\liminf G(N)/N\ge\beta$. For $0<r<\beta/(1-\beta)$ and $h=\lfloor rn\rfloor$ we have $h/(n+h)\to r/(1+r)<\beta$. Thus eventually $G(n+h)\ge h$ and $E_n\ge h$. Letting $r$ approach the endpoint yields

$$
\liminf_{n\to\infty}\frac{E_n}{n}\ge\frac{498607}{46541393}\approx0.0107131946.
$$

## 4. Two local obstructions on a 481 m track

Keep all speeds fixed and let each runner move their starting position independently. The following claims cover only the earlier and current layouts specified in the data.

- For both 473-runner layouts, $\gamma=1/480$ laps. On the 481 m track the excess is $1/480$ m, about 2.083 mm. Shifts of up to 59.9 cm per runner cannot reduce that worst-case distance. Allowing 60 cm still gives a lower bound of $86809/86640$ m, about 1.00195 m.
- Delete any one runner from either 474-runner layout. Even after shifting each remaining start by up to $1/3$ m, there is a time at which the nearest runner is farther than 1 m. The worst-case distance is at least $479/478$ m for the earlier layout and $481/480$ m for the current one.

In the witness files, `deleted` gives the removed speed and `denominator` gives $D$. For a `single` row, compute the minimum original distance among the remaining runners at time $i/D$ and subtract the allowed shift.

For a `pair` row we have $a+b=D$. At the two times $i/D$ and $j/D$, speeds $a$ and $b$ exchange signed positions $+R$ and $-R$ with $R=962/D$ metres. Let $e_u$ denote the displacement of speed $u$ in metres, with $|e_u|\le\rho$. Add the same time correction $\tau=-e_b/(481b)$ to both times. Speed $b$ returns to its original position in each row. The displacement of speed $a$ is $e_a-(a/b)e_b$ in both rows. In at least one row its distance is at least $R$. The code checks that these changes cannot carry it beyond half a lap.

For every other speed $u$, let $d_u$ denote the smaller of the two original distances. After moving the starts and correcting the times, both distances are at least $d_u-\rho(1+u/b)$. Take the minimum over these bounds and $R$. For the 473-runner layouts use $a=238$, $b=722$, $D=960$, $i=839$ and $j=121$. For the deletion test, the earlier layout has 380 single witnesses and 94 pairs. The current layout has 381 singles and 93 pairs. The bounds leave other speeds and larger shifts open.

## 5. Recreate the search model

```sh
python search.py 480 --out model480
python search.py 540 --out model540
```

The commands generate an LP file and a JSON variable map for the principal candidate family. Each binary variable represents a speed and a pair of phase coefficients. The denominator is 4 and the default primes are 2, 3, 5 and 7. Choose at most one phase for each speed. For each $q$ and residue, sort the interval endpoints and require at least one chosen runner on every segment between consecutive endpoints. Closed intervals include the endpoints.

Add the reported fixed count to the objective value to recover the number of runners. As it builds the model, [search.py](./search.py) checks feasible solutions with 474 runners at $N=480$ and 533 at $N=540$.

The search also used HiGHS. Some runs had time limits, changed the denominator to 8 or 12, or included additional primes. This package includes the reproducible checks and a search model. The full search history is omitted. All accepted configurations were checked using rational arithmetic. The verifier needs no solver.

## Sources and changes

- [Yuhan Zhang, *Tight instances of the Lonely Runner Conjecture*](https://arxiv.org/pdf/2608.13599v3#page=18), Question 8.5 and notation.
- [Daria Poliakova, *More (shifted) runners, less loneliness*](https://arxiv.org/pdf/2609.23952#page=3), least qualifying speed and replacement rules.
- [Chengyi Fang, *Compatible local replacements for shifted lonely runners*, v1](https://hexagonmath.org/pdf/2611.01188v1#page=3), local replacements and the counting of multipliers. This manuscript is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We express coefficients as integer pairs and searched again for combinations of speeds and phases. The new table combines rules by exponent span and uses separate verification code. The Lean verification in the cited work does not cover this table.
