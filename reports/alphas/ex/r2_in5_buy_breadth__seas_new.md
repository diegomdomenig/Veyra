# r2_in5_buy_breadth__seas_new

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB where SEAS(NB) = 0 (no buying in the same windows 252, 504, 756 sessions before), else 0: the new-for-the-season leg; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.19** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.40 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.28 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 597% / 18% / 50% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.34 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.04 | 0.03 |
| residual Sharpe after momentum and reversal | 0.40 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.38 |
| rank IC x 100 | 0.26 | 0.02 |
| IC t-stat | 1.79 | 0.13 |
| P&L t-stat, gross, unsmoothed | -0.12 | 0.08 |
| Sharpe, gross, best-net half-life | 0.19 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.19 | **0.40** | -0.21 | 0.04 | 0.31 |
| unsmoothed (h0) | -0.04 | 0.02 | -0.15 | 0.05 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.17 | -0.21 | -0.08 | 0.04 | -0.02 | -0.51 | -0.06 | -0.26 | -0.09 | 0.31 | 0.32 | 0.28 | 0.33 | -0.25 | 0.39 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | -0.04 | -2.12% | 1.79% | 14.2% |
| 2 | -0.80 | -0.10 | -1.64% | 1.17% | 9.3% |
| 5 | -0.59 | -0.01 | -1.16% | 0.89% | 7.1% |
| 10 | -0.44 | 0.06 | -0.83% | 0.69% | 5.5% |
| 20 | -0.31 | 0.12 | -0.57% | 0.53% | 4.2% |
| 40 | -0.18 | 0.19 | -0.32% | 0.41% | 3.3% |
| 60 | -0.16 | 0.19 | -0.28% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.29 | 0.30 | 0.29 | 0.36 | 0.33 | 0.31 | 0.33 | 0.29 | 0.24 | 0.31 | 0.35 | 0.30 | 0.24 | 0.26 | 0.23 | 0.20 | 0.12 | 0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | -0.26 | -0.72 | -0.19 | -1.28 | -0.23 | -0.68 |
| 2013 | 0.26 | 1.42 | 0.85 | 2.88 | 1.54 | 1.26 | 0.72 |
| 2014 | 0.35 | -0.76 | -1.26 | -1.26 | -2.40 | -0.64 | -1.12 |
| 2015 | 0.11 | -1.10 | -1.44 | -1.18 | -2.14 | -1.15 | -1.47 |
| 2016 | 0.05 | 1.67 | 1.26 | 1.35 | 0.42 | 1.59 | 1.22 |
| 2017 | 0.00 | 1.52 | 1.11 | -1.00 | -2.14 | 1.48 | 1.10 |
| 2018 | 0.07 | -0.60 | -0.99 | -0.23 | -1.28 | -0.76 | -1.12 |
| 2019 | 0.72 | 1.79 | 1.46 | 1.86 | 0.81 | 1.83 | 1.53 |
| 2020 | 0.31 | -0.48 | -0.77 | -2.11 | -2.87 | -0.40 | -0.67 |
| 2021 | 0.41 | -0.48 | -0.83 | 0.52 | -0.24 | -0.44 | -0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.19

- Top 1% of name-days: 597% of the gross P&L (18% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.49% against 0.34%).
- Against the market: long side 0.31% a year (Sharpe 0.16), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 8.19%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.06% | 0.06 | 0.34 |
| mid | 136% | 0.46% | 0.43 | 0.33 |
| high | -54% | -0.18% | -0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.091% | 26.8% | 695 |
| BLNK@2018-02-14 | BLNK | 0.078% | 23.0% | 336 |
| IPOA@2017-09-29 | SPCE | 0.065% | 19.2% | 545 |
| GME@2004-01-02 | GME | -0.065% | -19.2% | 2285 |
| DBD@2004-01-02 | DBD | -0.057% | -16.9% | 1932 |
| UPWK@2018-10-03 | UPWK | 0.054% | 16.1% | 568 |
| FOSL@2004-01-02 | FOSL | 0.051% | 15.0% | 2053 |
| CD@2004-01-02 | CAR | 0.050% | 14.9% | 2517 |
| VVUS@2004-01-02 | VVUS | -0.049% | -14.5% | 628 |
| NIHD@2004-01-02 | NIHD | -0.049% | -14.3% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00378 | 87.7% | 0.3313% | 9.8% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00516 | 62.1% | 0.3207% | 9.5% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00490 | -62.3% | -0.3051% | -9.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.00537 | 47.8% | 0.2568% | 7.6% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00374 | -59.5% | -0.2224% | -6.6% |  |
| 2020-02-26 | CVM@2004-01-02 | CVM | 0.00619 | -33.8% | -0.2091% | -6.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00170 | 119.6% | 0.2032% | 6.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00102 | 199.7% | -0.2029% | -6.0% |  |
| 2020-03-09 | CADE@2017-04-13 | CADE | 0.00651 | -30.8% | -0.2009% | -5.9% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00266 | 75.0% | 0.1992% | 5.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -3971% of the gross P&L (29% of the absolute contributions); top 10 names: 194%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.12% against -0.08%).
- Against the market: long side -0.22% a year (Sharpe -0.08), short side 0.13% (Sharpe 0.09; positive = its names lagged the market); long share 250%. Raw: long 7.66%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -199% | 0.16% | 0.12 | 0.33 |
| mid | 241% | -0.19% | -0.14 | 0.33 |
| high | 58% | -0.05% | -0.04 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | -0.150% | 185.5% | 650 |
| UNT@2004-01-02 | UNT | -0.127% | 157.2% | 1929 |
| CVM@2004-01-02 | CVM | 0.075% | -93.2% | 588 |
| ATRA@2014-10-16 | ATRA | -0.071% | 88.2% | 1574 |
| CLR@2007-05-15 | CLR | 0.064% | -78.9% | 2517 |
| MTSC@2004-01-02 |  | -0.063% | 78.7% | 2348 |
| USCR@2011-02-01 |  | -0.060% | 74.2% | 1490 |
| SBGI@2004-01-02 | SBGI | 0.059% | -73.7% | 2517 |
| HEES@2006-01-31 | HEES | 0.059% | -72.6% | 2412 |
| LTD@2004-01-02 |  | 0.057% | -71.0% | 2433 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01915 | -62.3% | -1.1930% | 148.0% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | 0.02117 | -25.9% | -0.5479% | 68.0% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00713 | 62.1% | 0.4429% | -55.0% |  |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | 0.01736 | 21.7% | 0.3773% | -46.8% |  |
| 2021-11-04 | RCII@2004-01-02 | RCII | 0.01982 | -18.4% | -0.3646% | 45.2% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | 0.00874 | 39.3% | 0.3434% | -42.6% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.01866 | 18.1% | 0.3384% | -42.0% |  |
| 2021-02-11 | AMKR@2004-01-02 | AMKR | 0.01325 | 22.0% | 0.2915% | -36.2% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00649 | -44.1% | -0.2863% | 35.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00416 | 67.6% | 0.2810% | -34.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.23 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **32,398**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
