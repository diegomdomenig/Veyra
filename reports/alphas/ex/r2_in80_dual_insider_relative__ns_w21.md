# r2_in80_dual_insider_relative__ns_w21

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 21; the not-traded leg: on companies where the owner did not trade, rel = -(the mean a of their other companies); score = its sum over owners.

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.39 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 19% / 16% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -1.99 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | 0.10 |
| residual Sharpe after momentum and reversal | 0.32 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.46 |
| rank IC x 100 | -0.25 | -0.25 |
| IC t-stat | -1.99 | -2.15 |
| P&L t-stat, gross, unsmoothed | 0.22 | 0.36 |
| Sharpe, gross, best-net half-life | 0.33 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.32** | 0.06 | -0.03 | 0.04 |
| unsmoothed (h0) | 0.06 | 0.08 | 0.03 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | 0.04 | 0.06 | -0.04 | 0.03 | 0.16 | 0.09 | 0.17 | 0.00 | -0.17 | -0.16 | -0.17 | -0.11 | 0.09 | 0.08 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | 0.06 | -2.42% | 2.30% | 18.2% |
| 2 | -0.64 | 0.27 | -1.26% | 1.54% | 12.2% |
| 5 | -0.47 | 0.31 | -0.85% | 1.16% | 9.2% |
| 10 | -0.43 | 0.26 | -0.69% | 0.86% | 6.8% |
| 20 | -0.34 | 0.25 | -0.50% | 0.62% | 4.9% |
| 40 | -0.19 | 0.32 | -0.26% | 0.46% | 3.6% |
| 60 | -0.13 | 0.33 | -0.18% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.31 | -0.30 | -0.30 | -0.24 | -0.16 | -0.15 | -0.18 | -0.18 | -0.23 | -0.28 | -0.15 | -0.15 | -0.16 | -0.22 | -0.15 | -0.12 | -0.10 | -0.09 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.90 | 0.37 | 0.14 | -1.20 | 0.90 | 0.37 |
| 2013 | 0.23 | -0.98 | -1.60 | 1.08 | -0.52 | -0.98 | -1.60 |
| 2014 | -0.20 | 0.81 | 0.25 | 1.08 | -0.37 | 0.81 | 0.25 |
| 2015 | -0.43 | -0.66 | -1.13 | 0.08 | -1.09 | -0.66 | -1.13 |
| 2016 | -0.08 | -0.77 | -1.25 | 0.64 | -0.56 | -0.77 | -1.25 |
| 2017 | -0.40 | 2.23 | 1.74 | 0.30 | -1.16 | 2.23 | 1.74 |
| 2018 | -0.57 | 1.17 | 0.70 | 0.65 | -0.57 | 1.17 | 0.70 |
| 2019 | -0.41 | -1.39 | -1.89 | -1.42 | -2.78 | -1.39 | -1.89 |
| 2020 | -0.69 | 1.24 | 0.90 | 0.12 | -0.86 | 1.24 | 0.90 |
| 2021 | -0.13 | 0.16 | -0.31 | -1.48 | -2.54 | 0.16 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: 43% of the gross P&L (19% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.52% against 0.46%).
- Against the market: long side 0.62% a year (Sharpe 0.54), short side -0.15% (Sharpe -0.16; positive = its names lagged the market); long share 133%. Raw: long 8.48%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -47% | -0.21% | -0.23 | 0.25 |
| mid | 98% | 0.45% | 0.43 | 0.33 |
| high | 49% | 0.22% | 0.28 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GEVA@2011-11-04 |  | -0.088% | -19.1% | 669 |
| INCY@2004-01-02 | INCY | -0.086% | -18.6% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.080% | -17.4% | 2245 |
| WAL@2005-06-30 | WAL | 0.071% | 15.5% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.070% | 15.2% | 2517 |
| BE@2018-07-25 | BE | 0.063% | 13.8% | 547 |
| LSCC@2004-01-02 | LSCC | 0.063% | 13.7% | 1933 |
| BLNK@2018-02-14 | BLNK | 0.061% | 13.2% | 336 |
| LEN@2004-01-02 | LEN | -0.060% | -13.1% | 2517 |
| IMMU@2004-01-02 |  | 0.059% | 12.8% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00514 | 112.2% | -0.5761% | -12.5% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00460 | 64.4% | -0.2963% | -6.4% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00312 | 75.0% | 0.2342% | 5.1% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | -0.00622 | -36.0% | 0.2237% | 4.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00272 | -81.4% | -0.2212% | -4.8% | yes |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00297 | 63.2% | 0.1877% | 4.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00139 | 124.5% | 0.1736% | 3.8% |  |
| 2017-03-09 | IMMU@2004-01-02 | IMMU | 0.00879 | 19.5% | 0.1713% | 3.7% |  |
| 2016-11-04 | LILAK@2015-07-02 | LILAK | 0.00623 | -26.9% | -0.1675% | -3.6% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.00298 | -53.5% | -0.1593% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: 31% of the gross P&L (33% of the absolute contributions); top 10 names: -318%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.31% against 0.13%).
- Against the market: long side 0.47% a year (Sharpe 0.26), short side -0.33% (Sharpe -0.22; positive = its names lagged the market); long share 336%. Raw: long 8.34%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 123% | 0.16% | 0.12 | 0.25 |
| mid | 256% | 0.33% | 0.23 | 0.32 |
| high | -280% | -0.36% | -0.26 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GEVA@2011-11-04 |  | -0.137% | -107.1% | 669 |
| LCC@2005-09-27 | AAL | -0.114% | -88.7% | 2516 |
| CNSL@2005-07-22 | CNSL | 0.106% | 82.3% | 1865 |
| QDEL@2004-01-02 | QDEL | -0.104% | -80.7% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.103% | -80.6% | 985 |
| TSRO@2012-06-28 |  | 0.094% | 73.6% | 1407 |
| CNK@2007-04-24 | CNK | 0.091% | 71.1% | 2517 |
| LEN@2004-01-02 | LEN | -0.085% | -66.4% | 2517 |
| MED@2004-01-02 | MED | -0.083% | -64.4% | 2517 |
| JOYG@2004-01-02 |  | -0.074% | -57.4% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00808 | 112.2% | -0.9063% | -70.7% |  |
| 2020-11-09 | ARCT@2017-11-16 | ARCT | 0.01119 | -45.4% | -0.5077% | -39.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00472 | 103.9% | -0.4910% | -38.3% |  |
| 2021-01-29 | IRTC@2016-10-20 | IRTC | 0.01415 | -32.9% | -0.4656% | -36.3% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00632 | -71.0% | 0.4490% | 35.0% |  |
| 2020-11-09 | CNK@2007-04-24 | CNK | 0.00955 | 45.2% | 0.4315% | 33.7% |  |
| 2020-11-09 | VVI@2004-01-02 | VVI | -0.01110 | 37.4% | -0.4156% | -32.4% |  |
| 2021-02-09 | GLUU@2007-03-22 | GLUU | 0.01179 | 34.9% | 0.4118% | 32.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00456 | -89.9% | -0.4102% | -32.0% | yes |
| 2017-07-24 | HIBB@2004-01-02 | HIBB | 0.01186 | -33.5% | -0.3973% | -31.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.21 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **89,315**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
