# One slow book at the closing auction

Own studies, no lab tests. All numbers 2012-2023. Newest cycle last.

## What I believe now

1. **Ten slow scores together survive the costs of the closing auction; most of them alone hardly do.** Plain mean, all names: Sharpe 3.6 gross, 2.9 net at $100,000, 2.6 at $1 million; 2018-23 2.5 and 2.3. Their trades net, their profits are nearly unrelated, none of them carries the book.
2. **What can be held:** at $100,000 a neutral book of 50 names a side (P5): net Sharpe 2.0, 2018-23 1.9, 9% a year at gross 100%, risk 4.5%, about 17 orders a day. At $1 million about 1,900 names with a band that follows from the costs (P6): net 2.4, 2018-23 2.35, 4% a year, risk 1.7%. No losing year in either.
3. **How it is traded matters less than that it is a mix.** Trading less doubles what each dollar traded earns and halves the dependence on the costs, but does not lift the net Sharpe.
4. **The numbers are too good**, for the ten were chosen on these years. Corrected by the audit: 35 to 40% of the gross has to go, not 25%. Rules of choice that are fixed on one half of the years keep about 60% of their gross in the other. For years like 2018-23 that leaves net about 1.0 at $100,000 (P5) and 1.3 at $1 million (P6).
5. **Borrowing is the weak spot of P6, not of P5** (corrected). Fees by name cost P5 almost nothing (2.38 to 2.31 in the audit), and it can leave out what is hard to borrow (2.33). P6 loses half a point without those shorts (2.55 to 1.97) and is no longer neutral, unless what is missing is made good.
6. **Differences under 0.3 in the Sharpe of P5 mean nothing** (from the audit): details of how the scores are made neutral move it by 0.4, a little noise in the scores by as much.
7. The model's small cost of small closing orders has not been measured on our own orders.

The book is frozen in code: [book_freeze.md](book_freeze.md). Beliefs 4 to 6 were corrected on 2 January 2027; the cycles below stand as they were written.

## Cycle 1: the plain book

**Question.** Ten slow scores, each too small for its own trades: what is left of their mean after the costs of the closing auction, at $100,000 and $1 million?

**Who is in, decided before any look at a mix.** One form of each idea; where there are two, the slower one, because costs are the trouble.

| In | Idea | Left out | Why |
|---|---|---|---|
| #306 | own moves without news come back, half-life 20 | #305 | the same at 0.97, faster |
| #299 | own moves of larger similar companies, half-life 42 | #301, #296 | the same idea, faster |
| #197 | late credit after large market moves | #79 | the same, 12% against 28% turnover |
| #151 | short share of volume, 21 sessions | | weak since 2018; stays in: leaving it out would be choosing by the number |
| #267 | figures against similar companies | | |
| #65 | similar companies' months 2 to 12 | | |
| #232 | similar companies' reactions, until the own next release | | not on the list; part of #314, an idea of its own, slow |
| #240 | four slow figures | | |
| #207 | cash at once, broad form | #209 | the same, 16% against 25% |
| #274 | share of the night in the variance, 126 sessions | | |

**How.** Each score as its author sends it (rank or z), spread 1 on each day, unknown = 0; plain mean; neutral to industry and styles as in the lab; gross exposure 100% of the capital. Traded in the closing auction, earns close to close, positions drift with prices. Costs: `trading.costs_at("close")` at the size of the book, 1% a year on shorts.

**Expected.** The ten are nearly unrelated, so gross Sharpe about 3 (each about 1.3 alone) with about 10% turnover; net about 2 at $100,000, 1.5 at $1 million. But 2,000 names at $100,000 are $50 each, which nobody can trade in whole shares: that book is an upper bound, not a proposal. **Wrong if** the net Sharpe of 2018-23 is below 1.

**All ten were chosen on these same years**, each the best of several forms: the numbers are too good from the start. A yardstick will be in the last cycle.

**Checks.** Each score computed again from its code and run through the lab's engine gives the lab's Sharpe and its daily P&L (correlation 0.999 to 1.000). A fault of my first run: positions in stocks that were delisted stayed in the book for ever (no profit, but 500 dead names and borrow fees); corrected, the numbers below are after that.

| Plain mean of ten, gross 100% | gross > net Sharpe | % a year | vol | traded a day | bp per dollar | 2012-17 | 2018-23 | 2020-23 | worst fall |
|---|---|---|---|---|---|---|---|---|---|
| $100,000 | 3.63 > **2.86** | 6.7 > 5.2 | 1.8% | 17% | 15.5 > 12.2 | 4.56 > 3.56 | 3.16 > 2.51 | 3.26 > 2.67 | 2.2% |
| $1 million | 3.63 > **2.58** | 6.7 > 4.7 | | | > 11.0 | > 3.16 | > 2.31 | > 2.48 | 2.4% |
| $100,000, costs x2 | > 2.35 | > 4.3 | | | > 10.0 | > 2.91 | > 2.09 | > 2.27 | 2.6% |
| $1 million, costs x2 | > 1.80 | > 3.3 | | | > 7.7 | > 2.10 | > 1.68 | > 1.89 | 3.1% |

Net % a year at $100,000, 2012 to 2023: 4.0, 4.6, 4.2, 5.7, 7.7, 3.8, 4.7, 1.7, 4.9, 9.2, 8.6, 3.7. The third with the least trading gives 40% of the net, the middle 28%, the liquid one 32%.

- **Better than expected**: net 2.5 in 2018-23, where I had set 1 as the line. The ten are nearly unrelated in scores (figures and slow four 0.46, the two of similar companies 0.24, else under 0.15) and in profits.
- Alone at $100,000 they have net Sharpes from -0.2 to 1.8; the best alone (#207 cash) 1.82, and 1.18 in 2018-23. The mix is worth far more than its parts, because the trades net: 17% a day, as much as one of the faster ones alone, and 15 bp a dollar instead of 3 to 17 (slow four, which hardly trades: 36).
- **No one carries it.** Without any single one the net Sharpe is 2.47 to 2.89. Most missed: #207 and #306 (2.47, 2.49). Not missed: #267 (2.89), #274 (2.86), #151 (2.83), #232 (2.80). I leave them in: dropping them now would be choosing by the number.

## Cycle 2: how to trade it

1,980 names at $100,000 are $50 each: no whole shares. So fewer names is no fine tuning but a need.

**Ways of trading, fixed before the look.**
- **P0** the full target each day (above).
- **P1** each day a fifth of the way to the target.
- **P2** a band that follows from the costs: a name is moved only if it is further from its target than c / (H x L x s2), and then only to the edge. c = spread and impact of that trade, s2 = its variance, H = the days the target needs to turn over once, L = the risk aversion at which the target would be the best book without costs (its gross profit a day over the sum of s2 x target2). H and L from earlier years only (2012: 6 days, 2 bp a day). Nothing to choose.
- **P3** few names: a side holds K names of equal size; one comes in when its score is among the K best, and leaves when it is no longer among the 3K best. K such that a position is $1,000 at $100,000 (50 a side) and $2,500 at $1 million (200 a side).
- **P4** as P3, size by the inverse of volatility (between half and twice the usual).

**Expected.** P1 loses about a third of the gross and wins little: fast parts suffer. P2 is the best for $1 million, turnover about half, net Sharpe a little above P0. P3 has more risk of single names: net Sharpe about 1.5 at $100,000, more % a year since the best scores earn more each. P4 a little better than P3.
**Control.** Three books of chance: each of the ten replaced by noise with its own day-to-day persistence, prepared in the same way. Their gross must be about 0, their net about minus the costs.

Gross > net Sharpe, and net % a year at gross 100%:

| Way | $100,000 | % | traded a day | bp per dollar | 2018-23 | 2020-23 | costs x2 | $1 million | % | 2018-23 | costs x2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P0 full | 3.63 > **2.86** | 5.2 | 17% | 16 > 12 | 2.51 | 2.67 | 2.35 | > **2.58** | 4.7 | 2.31 | 1.80 |
| P1 a fifth | 2.80 > 2.35 | 4.0 | 6% | 32 > 26 | 2.22 | 2.52 | | > 2.29 | 3.9 | 2.18 | |
| P2 band | 3.24 > **2.75** | 4.9 | 8% (6%) | 31 > 26 | 2.54 | 2.75 | 2.36 | 2.97 > **2.46** | 4.3 | 2.45 | **2.05** |
| P3 few (100, 400 names) | 2.27 > 1.91 | **9.6** | 8% (4%) | 54 > 45 | 1.85 | 1.95 | 1.66 | 2.49 > 2.01 | 5.6 | 1.77 | 1.72 |
| P4 few, by risk | 2.39 > 2.03 | 8.4 | 9% (4%) | 46 > 39 | 1.83 | 1.94 | | 2.53 > 2.03 | 4.6 | 1.73 | |
| chance (three), P0 / P2 / P3 | 0.0 > -1.9 / -0.6 / -0.5 | | | | | | | 0 > -2.7 / -0.8 / -1.0 | | | |

- **My expectation of the band was wrong.** It halves the trades and doubles what a dollar traded earns, but the net Sharpe is no better: the trades it saves were worth their cost. In this cost model small trades at the close are nearly free. Its merit is that it depends half as much on the costs: with costs twice as high it is level with P0 at $100,000 and ahead at $1 million.
- A slower approach (P1) only loses.
- Few names: a better return on the capital (9.6% a year), at three times the risk and with a lower Sharpe, still 1.9 in 2018-23 for a book that can really be held with $100,000. The risk is higher than single names explain (5.0% against 3.8% for the same book of chance): **the few best are alike**, in industry or style.
- The books of chance earn nothing before costs and lose theirs after, as they must. (They trade more at P0 than the ten, 26%, so their cost is an upper figure; at P2 they trade less.)

## Cycle 3: a book that can be held

**Before the look.** Three things are missing in P3: (1) the few are not neutral; (2) whole shares; (3) how many orders.
- **P5** few, neutral: names as in P3; each day weights as near as possible to the equal ones (least squares) with no exposure, as a whole, to the market and to the styles that the lab takes out, and dollar neutral in total; a position is changed only when it is more than a quarter off. Industries: no side holds more than a fifth of its names in one two-digit industry; the next best comes in instead.
- **P6** band of P2, in whole shares at the true price of the day, at $1 million and $100,000, and no order under $200.
- With $100,000 also gross 200% (an account with margin): 200 names of $1,000, K = 100 a side. Financing of the extra is not counted.

**Expected.** P5: risk from 5.0 to about 4%, net Sharpe 2.2 at $100,000. P6 at $1 million as P2 within 0.1; at $100,000 about 1.5, since most targets are less than one share. 

| Whole shares, no order under $200 | gross > net Sharpe | net % a year | vol | traded a day | bp per dollar | 2012-17 | 2018-23 | 2020-23 | worst fall | costs x2 |
|---|---|---|---|---|---|---|---|---|---|---|
| **P5, $100,000**, 50 a side, gross 100% | 2.38 > **1.99** | 9.0 | 4.5% | 9% (17 orders) | 49 > 41 | 2.18 | **1.87** | 1.93 | 7.1% | 1.71 |
| P5, $100,000, 100 a side, gross 200% | 2.58 > **2.17** | 15.3 | 7.0% | 13% (28) | 57 > 48 | 2.35 | 2.08 | 2.32 | 11.9% | |
| P6 band, $100,000 | 0.97 > 0.90 | 0.5 | | | | | | | | |
| **P6 band, $1 million** | 2.85 > **2.38** | 4.1 | 1.7% | 4% (183) | 47 > 39 | 2.59 | **2.35** | 2.60 | 2.6% | |
| P5, $1 million, 200 a side | 2.63 > 2.13 | 5.7 | 2.7% | 4% | 69 > 56 | 2.44 | 1.96 | 2.35 | 5.4% | 1.83 |

Net % a year 2012 to 2023: P5 $100,000: 6, 6, 3, 13, 17, 5, 9, 5, 5, 22, 7, 9. P6 $1 million: 2, 2, 2, 5, 7, 2, 4, 0, 4, 9, 8, 4. No losing year in either.

- Making the few neutral helps less than I thought: risk 5.0 to 4.5% and net Sharpe 1.91 to 2.00 (I had said 2.2). What the few have in common is not the three styles of the lab; they lean a little against momentum and to much-traded stocks.
- Whole shares cost nothing with few names, nor with $1 million in the band. With $100,000 the band book cannot be held (36 names, 6% invested), as expected, even worse.
- Books of chance through P5: gross 0.0 on average, net -0.8, -0.3, -0.5.

## Cycle 4: how much of it is choice?

**Before the look.** The ten were picked from about 200 tests at the close, on these years. Three yardsticks, from the lab's own daily gross P&L of all closing tests:
1. *Nothing is true*: take each test's mean away, draw the days again in blocks of 21, choose the ten best that are less than 0.5 correlated, mix them at equal weight. This is what choosing alone gives.
2. *Some of it is true*: give each test a true mean shrunk towards the average of all (as much as the noise of 12 years asks), draw again, choose in the same way, compare the Sharpe of the chosen mix with its true one. The difference is the haircut.
3. *Choose early, look late*: the ten best of 2012-17 by the same rule, and what they gave in 2018-23 (the ideas themselves had been seen on all years, so this is still too kind).
**Expected:** 1: about 1.5; 2: a haircut of 0.5 to 0.8 on a gross Sharpe of 3.6; 3: 2.5 gross.
Then: the daily net of P5 beside that of the frozen morning book (`release.md`): they share the cash line, I expect a correlation of 0.1 to 0.3.

Results, gross:

| Yardstick | |
|---|---|
| 204 tests at the close: mean Sharpe 0.93, spread 0.67, noise of twelve years 0.29 | |
| 1. nothing is true, ten best mixed | 1.42 (5 to 95%: 1.05 to 1.82) |
| our ten, lab P&L at equal risk | **3.81** |
| the ten best by number, had I picked so | 5.75 |
| 2. some true: the chosen ten, seen and true | 5.17 and 4.54: 12% too high (0.1 to 1.2 off) |
| our ten alone: mean Sharpe seen and shrunk | 1.34 and 1.26 |
| 3. ten best of 2012-17: then, and in 2018-23 | 7.78, then **3.66** |
| ours: 2012-17, 2018-23 | 4.81, 3.31 |
| ten best of 2018-23: then, and in 2012-17 | 4.25, and 6.12 |

- Choice alone can't make this book: 1.4 against 3.8. The ten best by number would look much better and be worth less than they look; ours lose less by this measure, because they were taken one for each idea.
- Yardstick 2 is too mild. It sees only what was sent to the lab, and not the hundreds of looks in the researchers' own scripts before; and it takes the noise of related tests as separate. **My own judgement, not a calculation: count three quarters of the gross.** P5 at $100,000 in 2018-23 then has 2.20 x 0.75 less 0.32 of costs = 1.3; P6 at $1 million 2.81 x 0.75 less 0.46 = 1.65. *(Too kind, says the audit: count 60 to 65%; then 1.0 to 1.1 and 1.2 to 1.4.)*
- Everything here earned about a third less in 2018-23 than in 2012-17. Whether that goes on can't be seen here.

**With the frozen morning book:** correlation of the daily net 0.06, less than I expected though both use cash. Each at $100,000 of its own: net Sharpe 2.00 and 1.82 alone, **2.60** together (2018-23 2.48, 2020-23 2.00), 18.7% a year on $100,000 if one account carries both (gross up to 200%), risk 7.2%, worst fall 13%, no losing year (2020: 3%).

## Cycle 5: does it hang on a detail?

Only to see how firm it is; **nothing is chosen from this table**, K stays 50 and 3K.

| P5, $100,000, net Sharpe | all | 2018-23 | 2020-23 |
|---|---|---|---|
| as it is | 2.00 | 1.88 | 1.93 |
| 40 / 65 names a side | 1.88 / 2.20 | 1.86 / 2.19 | 1.91 / 2.50 |
| leaves at 2K / 4K | 2.12 / 1.85 | 2.19 / 1.77 | 2.38 / 2.02 |
| scores a day late | 1.76 | 1.78 | 1.95 |
| shorts cost 5% a year, not 1% | **1.57** | 1.50 | 1.58 |
| without one score, worst (#207; #65; #299) | 1.66; 1.68; 1.72 | 1.73; 1.67; 1.74 | 2.13; 2.00; 1.89 |
| without #274 | 1.88 | 1.55 | 1.46 |
| without one score, best (#240) | 2.19 | 2.30 | 2.65 |
| P2 at $1 million: a day late / shorts at 5% | 1.99 / **1.39** | 2.08 / 1.52 | 2.37 / 1.85 |

- Firm: no number of names, no single score, not even a day's delay breaks it.
- **Borrowing is the weak spot**, most for the $1 million book, whose return on the capital is small: at 5% a year on all shorts half of its profit is gone. Most large stocks cost far less than 1%, but small ones that are sold short heavily can cost much more, and #151 (short share) goes short in just those. *(The audit, with fees by name: true for P6, not for P5. 5% on all shorts was too hard a test.)*

**I stop here.** More cycles would choose K, weights or members on the same twelve years.

## What should come next

1. Borrow fees and what can be borrowed, by name: take out of the short side what can't be had, and see what is left.
2. Costs of own orders in the closing auction, from the paper account: is a $1,000 order really 1 to 5 bp?
3. One look at 2024-26, with P5 (50, 3K) and P6 as they stand here, if the owner wants it. That is the only fresh evidence there is.

## How to build it

- Scores: #306, #299, #197, #151, #267, #65, #232, #240, #207, #274 from their code in the lab, decided at 15:45. Each: rank among the members (#207: z-score cut at 3), divided by its spread of the day, unknown = 0; less industry (two digits), beta, volatility and size; plain mean of the ten.
- P5: 50 longs and 50 shorts, in when among the 50 best (worst), out when beyond the 150 best; at most 10 a side from one two-digit industry. Weights: equal (1% of capital), then the nearest weights with zero sum, beta, volatility and size (least squares), between half and twice 1%, no change of sign. Changed only when a quarter or more off. Whole shares, no order under $200 but to close.
- P6: target = the mean scaled to gross 100%. A name moves only if further from its target than c / (H x L x s2), to that edge; c = half spread and impact of that trade at the close, s2 = variance of 63 sessions; H = 1 / turnover of the target, L = its gross profit a day over the sum of s2 x target2, both from earlier years (6 days; 430 to 560). Whole shares, no order under $200 but to close.
- Costs: `trading.costs_at("close")`, 1% a year on shorts; no financing, no commission.
- Code and scores: scratch folder `round1/book` (`score.py`, `target.py`, `sim.py`, `c1b.py` to `c5.py`; scores in `s/`, neutral ones in `z/`).

(Looks: about 90 books, most of them single scores, leave-one-outs and books of chance; five ways of trading, all reported.)

