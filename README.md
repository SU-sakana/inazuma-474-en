# 474 runners on a 481 m track

Hi! We got the runner count down from 475 to 474 in the shifted lonely runner problem! · [日本語で読む](https://github.com/SU-sakana/inazuma-474)

Can you arrange 474 runners so that at least one of them is within one metre of a fixed flag **at every instant**? Yes, if each runner may choose a starting point. The runners move in the same direction at distinct positive integer speeds, measured in laps per unit time. The observer at the flag stays put and does not count as a runner.

This is a **research note on the shifted lonely runner problem**. It has not been peer reviewed.

[Illustrated proof (8-page PDF)](./proof-474.pdf) · [Standalone Python checker](./check474.py) · [All 474 starting positions](./paper474.csv) · [Detailed mathematical notes](./research-notes.md)

## Run the check

Save [check474.py](./check474.py) and run the following command from its directory. It uses only the Python 3.9+ standard library. The script works offline and needs no other files.

```sh
python check474.py
```

The first line confirms that the intervals cover a full period and that the nearest runner is exactly 1 m from the flag at time 1/962.

```text
PASS n=474  intervals=226643  gamma=1/481  t=1/962
```

| Layout | Closed intervals checked | Greatest distance to the nearest runner on a 481 m track | One time of equality |
| --- | ---: | ---: | ---: |
| [474 runners](./paper474.csv) | 226,643 | **1 m** | 1/962 |
| [473 runners for comparison](./paper473.csv) | 225,682 | 481/480 m | 1/960 |

**Why does the 473-runner example also print `PASS`?** Each test checks a claimed value. For this particular 473-runner layout the nearest runner is about 2.08 mm beyond the target at the worst instant. The last two tests establish lower bounds when each runner can move their starting point by a limited amount. Expect four lines beginning with `PASS`.

## How to check every instant

Start 480 runners at the flag with speeds 2, 4, …, 960. Remove 23, shift the starting points of 32 others and add 17 runners with odd speeds. This leaves 474 runners.

At time `1/962` the runner at speed 2 is exactly 1 m beyond the flag. The runner at speed 960 is 1 m short of completing a lap. One leaves the target arc just as the other enters. All 472 others are farther away.

For each runner we compute the closed time intervals when that runner is within 1 m of the flag. We sort their endpoints using exact fractions and merge the intervals to check that they cover the whole period from 0 to 1. Integer speeds make the pattern repeat.

## Reproduce the tables and bounds

Keep all the files together. Run Python with assertions enabled, without the `-O` flag.

```sh
python certificate.py
python verify.py
```

- [certificate.py](./certificate.py) compares the checker’s coefficients with the [rule data](./rules.json) and both `paper*.csv` files. It reproduces the 110 covers for 55 speeds on page 4 of the PDF.
- [verify.py](./verify.py) checks 5,346 interval covers across 35 rules, the finite calculations for the general bounds, full periods for example layouts and bounds on changes to the starting positions. The last line should read `PASS`. Compare the [full output](./verification.txt).

With n runners the general construction guarantees a track length of **n + 1 + ⌊n/95⌋ metres**. For 474 runners this gives 479 m. The specific arrangement above reaches 481 m. The [mathematical notes](./research-notes.md) explain how to combine the rules and how the bound improves for larger n.

<details>
<summary>Read the data and compare configurations</summary>

- [paper474.csv](./paper474.csv) and [paper473.csv](./paper473.csv) match the PDF. Each row contains a speed and the numerator and denominator of a starting phase. Divide the numerator by the denominator to obtain the position in laps measured forward from the flag.
- `runners474.csv` and `runners473.csv` contain earlier configurations. The [verification log](./verification.txt) calls them `archived` and labels the PDF configurations `alternate`. The other `runners*.csv` files cover different sizes.
- [barrier.py](./barrier.py) checks the effects of shifting starts in the 473-runner layouts and of dropping a runner from a 474-runner layout before shifting the remaining starts. The witness times are in `alternate1d3.csv` for the current layout and `witness1d3.csv` for the earlier one.

</details>

<details>
<summary>Generate a configuration or inspect the search model</summary>

```sh
python construct.py --track 481 --out example474.csv
python construct.py --runners 10000
python search.py 480 --out model480
```

The first command uses [construct.py](./construct.py) to reproduce the PDF layout in a new CSV file. The second prints the radius for 10,000 runners. The third uses [search.py](./search.py) to export an integer programming model and a variable map. Choose unused output names. An external solver is needed only to solve the model for new configurations.

</details>

## Scope and credits

We show that 474 runners suffice. The minimum remains undetermined by this work. Neither the original common-start conjecture nor Question 8.5 in full is resolved here. We make no priority claim.

The direction and landing tests in the author’s “Inazuma numbers” (ϟ) suggested a way to describe the two boundaries of the target arc. The proof uses integers and rational arithmetic. We used ChatGPT (Codex) for the search, proof development and verification code.

- [Yuhan Zhang, *Tight instances of the Lonely Runner Conjecture*, Question 8.5](https://arxiv.org/pdf/2608.13599v3#page=18) gives the problem setting.
- [Daria Poliakova, *More (shifted) runners, less loneliness*](https://arxiv.org/pdf/2609.23952#page=3) motivates choosing the smallest qualifying speed.
- [Chengyi Fang, *Compatible local replacements for shifted lonely runners*, v1](https://hexagonmath.org/pdf/2611.01188v1#page=3) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) provides the local replacement and counting approach. We changed the coefficient notation, the combinations of speeds and phases, and the verification procedure.
