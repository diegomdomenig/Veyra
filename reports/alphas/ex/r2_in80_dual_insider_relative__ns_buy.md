# r2_in80_dual_insider_relative__ns_buy

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; the not-traded leg: on companies where the owner did not trade, rel = -(the mean a of their other companies), where the owner is a net buyer elsewhere (rel < 0); score = its sum over owners.

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.01 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.25 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1048% / 18% / -479% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.36 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / -0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.16 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | 0.16 |
| residual Sharpe after momentum and reversal | 0.01 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.08 |
| rank IC x 100 | 0.48 | 0.08 |
| IC t-stat | 3.36 | 0.79 |
| P&L t-stat, gross, unsmoothed | 0.08 | 0.54 |
| Sharpe, gross, best-net half-life | 0.12 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.23 |
| best-net half-life | 60 | 40 |
| style R² | 0.21 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.13 | **0.01** | 0.09 | 0.01 | 0.08 |
| unsmoothed (h0) | 0.03 | 0.01 | 0.06 | -0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.03 | 0.15 | 0.07 | -0.03 | -0.08 | 0.27 | -0.04 | 0.32 | 0.00 | -0.23 | -0.21 | -0.21 | -0.25 | 0.17 | 0.21 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.03 | -0.93% | 0.71% | 5.7% |
| 2 | -0.54 | -0.01 | -0.79% | 0.53% | 4.2% |
| 5 | -0.51 | -0.02 | -0.74% | 0.46% | 3.7% |
| 10 | -0.45 | 0.01 | -0.65% | 0.41% | 3.3% |
| 20 | -0.34 | 0.09 | -0.48% | 0.36% | 2.9% |
| 40 | -0.27 | 0.13 | -0.38% | 0.31% | 2.5% |
| 60 | -0.27 | 0.12 | -0.37% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.47 | 0.49 | 0.51 | 0.52 | 0.52 | 0.51 | 0.53 | 0.50 | 0.52 | 0.48 | 0.49 | 0.52 | 0.50 | 0.50 | 0.52 | 0.51 | 0.50 | 0.51 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.66 | 0.78 | 0.23 | 0.10 | -0.74 | 0.81 | 0.28 |
| 2013 | 0.64 | -2.01 | -2.56 | -0.96 | -1.75 | -2.31 | -2.85 |
| 2014 | 0.77 | 0.11 | -0.42 | -0.32 | -1.13 | -0.16 | -0.66 |
| 2015 | 0.75 | -0.43 | -0.94 | -0.49 | -1.28 | -0.36 | -0.86 |
| 2016 | -0.46 | -1.29 | -1.75 | 0.30 | -0.38 | -1.46 | -1.91 |
| 2017 | 0.77 | 1.02 | 0.56 | 1.39 | 0.62 | 1.03 | 0.59 |
| 2018 | 0.28 | 0.76 | 0.30 | -0.12 | -0.78 | 0.90 | 0.44 |
| 2019 | 0.43 | 0.80 | 0.39 | -0.26 | -0.96 | 0.86 | 0.46 |
| 2020 | 0.25 | 0.86 | 0.56 | 0.03 | -0.45 | 0.96 | 0.67 |
| 2021 | 0.67 | -0.12 | -0.40 | 0.33 | -0.21 | -0.16 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.13

- Top 1% of name-days: -1048% of the gross P&L (18% of the absolute contributions); top 10 names: -479%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.33% against 0.18%).
- Against the market: long side 0.27% a year (Sharpe 0.34), short side -0.09% (Sharpe -0.06; positive = its names lagged the market); long share 147%. Raw: long 8.14%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.16% | 0.24 | 0.23 |
| mid | 190% | 0.34% | 0.42 | 0.32 |
| high | -182% | -0.33% | -0.36 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.223% | -123.8% | 2285 |
| ACAD@2004-05-27 | ACAD | -0.111% | -61.8% | 2245 |
| INCY@2004-01-02 | INCY | -0.087% | -48.2% | 2517 |
| GEVA@2011-11-04 |  | -0.070% | -38.9% | 669 |
| SGEN@2004-01-02 | SGEN | -0.070% | -38.7% | 2517 |
| STMP@2004-01-02 |  | -0.066% | -36.6% | 2475 |
| LCC@2005-09-27 | AAL | -0.063% | -34.8% | 2516 |
| AR@2013-10-10 | AR | -0.060% | -33.2% | 1467 |
| RLI@2004-01-02 | RLI | -0.058% | -32.4% | 2517 |
| XENT@2014-07-24 | XENT | -0.055% | -30.4% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00443 | 134.8% | -0.5969% | -33.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00378 | 112.2% | -0.4237% | -23.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00453 | 92.7% | -0.4198% | -23.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00302 | 103.9% | -0.3143% | -17.5% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00458 | 64.4% | -0.2948% | -16.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00422 | 67.9% | -0.2865% | -15.9% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00490 | 57.4% | -0.2813% | -15.6% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00347 | -73.9% | 0.2565% | 14.3% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00404 | -60.0% | 0.2427% | 13.5% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00472 | 51.1% | -0.2413% | -13.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -4496% of the gross P&L (22% of the absolute contributions); top 10 names: -1989%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.00% against 0.04%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side 0.06% (Sharpe 0.04; positive = its names lagged the market); long share -4%. Raw: long 7.86%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 458% | 0.17% | 0.20 | 0.21 |
| mid | 602% | 0.22% | 0.24 | 0.31 |
| high | -960% | -0.35% | -0.37 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.105% | -286.1% | 2285 |
| ACAD@2004-05-27 | ACAD | -0.101% | -274.4% | 2245 |
| NVAX@2004-01-02 | NVAX | -0.080% | -217.9% | 985 |
| STMP@2004-01-02 |  | -0.077% | -208.7% | 2475 |
| GEVA@2011-11-04 |  | -0.069% | -188.2% | 669 |
| SGEN@2004-01-02 | SGEN | -0.065% | -176.0% | 2517 |
| AA@2016-11-01 | AA | -0.061% | -166.7% | 1048 |
| INCY@2004-01-02 | INCY | -0.060% | -162.5% | 2517 |
| PLT@2004-01-02 | POLY | -0.059% | -159.4% | 2517 |
| LCC@2005-09-27 | AAL | -0.055% | -149.3% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00730 | 64.9% | -0.4738% | -128.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00443 | -85.4% | 0.3781% | 102.7% | yes |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00646 | 57.4% | -0.3708% | -100.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00319 | 112.2% | -0.3582% | -97.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00224 | 146.0% | -0.3269% | -88.8% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00411 | -72.0% | 0.2957% | 80.3% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00424 | 64.4% | -0.2732% | -74.2% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | -0.00509 | -47.8% | 0.2436% | 66.2% |  |
| 2016-10-27 | CYH@2004-01-02 | CYH | -0.00480 | -49.7% | 0.2384% | 64.7% |  |
| 2019-11-25 | LJPC@2004-01-02 | LJPC | -0.00438 | -53.6% | 0.2348% | 63.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.43 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **89,203**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
