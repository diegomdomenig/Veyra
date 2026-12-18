# r2_in5_buy_breadth__big

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; only purchases of at least 1 bp of market cap (IN1's scale) count; NB / sqrt(ROSTER + 1) where NB >= 2; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.35 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.34 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 455% / 38% / 42% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0064 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.02% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.28 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.02 | 0.17 |
| residual Sharpe after momentum and reversal | 0.35 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.30 |
| rank IC x 100 | 0.36 | 0.10 |
| IC t-stat | 1.20 | 0.52 |
| P&L t-stat, gross, unsmoothed | 0.07 | 0.49 |
| Sharpe, gross, best-net half-life | 0.18 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.06 |
| best-net half-life | 20 | 5 |
| style R² | 0.19 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.26 | **0.35** | -0.16 | 0.03 | 0.08 |
| unsmoothed (h0) | 0.02 | 0.10 | -0.12 | 0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.17 | -0.07 | -0.08 | 0.02 | 0.02 | -0.33 | -0.02 | -0.20 | -0.08 | 0.21 | 0.25 | 0.19 | 0.25 | -0.10 | 0.19 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.02 | -1.11% | 1.03% | 8.2% |
| 2 | -0.44 | -0.05 | -1.08% | 0.81% | 6.4% |
| 5 | -0.09 | 0.26 | -0.24% | 0.73% | 5.8% |
| 10 | -0.25 | 0.06 | -0.67% | 0.64% | 5.1% |
| 20 | -0.07 | 0.18 | -0.19% | 0.48% | 3.8% |
| 40 | -0.24 | -0.00 | -0.62% | 0.38% | 3.0% |
| 60 | -0.35 | -0.11 | -0.87% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.38 | 0.43 | 0.38 | 0.47 | 0.52 | 0.50 | 0.56 | 0.62 | 0.80 | 0.74 | 0.80 | 0.82 | 0.73 | 0.85 | 0.82 | 0.85 | 0.92 | 1.01 | 0.85 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.41 | -0.81 | 0.06 | -0.47 | 0.42 | 0.10 |
| 2013 | -0.06 | 1.00 | 0.67 | 1.04 | 0.54 | 0.75 | 0.52 |
| 2014 | 1.00 | -0.49 | -0.88 | -0.92 | -1.43 | 0.07 | -0.21 |
| 2015 | 0.73 | -0.40 | -0.73 | -0.91 | -1.41 | -1.48 | -1.69 |
| 2016 | -1.16 | 0.70 | 0.35 | 0.17 | -0.28 | 1.35 | 1.06 |
| 2017 | 0.40 | 1.29 | 0.86 | 0.54 | 0.02 | 1.02 | 0.72 |
| 2018 | -0.10 | -0.37 | -0.79 | -1.42 | -2.12 | -0.19 | -0.48 |
| 2019 | 1.15 | 0.76 | 0.35 | 1.25 | 0.67 | 1.01 | 0.75 |
| 2020 | 1.27 | -0.27 | -0.57 | -0.32 | -0.76 | -0.07 | -0.29 |
| 2021 | 1.17 | 1.22 | 1.02 | 1.10 | 0.86 | -0.61 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.26

- Top 1% of name-days: 455% of the gross P&L (38% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.86% against 0.67%).
- Against the market: long side 0.47% a year (Sharpe 0.14), short side 0.19% (Sharpe 0.09; positive = its names lagged the market); long share 72%. Raw: long 4.93%, short -4.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 168% | 1.12% | 0.60 | 0.30 |
| mid | -90% | -0.60% | -0.35 | 0.22 |
| high | 22% | 0.14% | 0.14 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.173% | 26.0% | 1634 |
| ESPR@2013-06-26 | ESPR | 0.100% | 15.1% | 1263 |
| VSTO@2015-02-10 | VSTO | 0.098% | 14.7% | 1035 |
| VVI@2004-01-02 | VVI | -0.091% | -13.6% | 1693 |
| AXK@2004-01-02 | AXDX | 0.090% | 13.5% | 957 |
| MTDR@2012-02-02 | MTDR | -0.088% | -13.3% | 1353 |
| PVA@2004-01-02 | PVA | -0.087% | -13.1% | 335 |
| BCO@2004-01-02 | BCO | 0.085% | 12.7% | 1693 |
| MXWL@2004-01-02 | MXWL | -0.085% | -12.7% | 538 |
| OMI@2004-01-02 | OMI | 0.085% | 12.7% | 1549 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-04-24 | VOCS@2005-12-07 | VOCS | 0.01689 | -37.1% | -0.6272% | -9.4% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01336 | -44.1% | -0.5891% | -8.9% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00850 | -64.1% | -0.5450% | -8.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00793 | 67.6% | 0.5361% | 8.1% |  |
| 2016-01-11 | TMSTw@2014-06-19 | TMST | 0.01268 | -41.2% | -0.5219% | -7.8% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.01024 | 47.3% | 0.4840% | 7.3% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.01337 | 35.7% | 0.4766% | 7.2% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | 0.01249 | -36.7% | -0.4577% | -6.9% |  |
| 2013-07-02 | ACHN@2006-10-26 | ACHN | 0.01704 | -25.1% | -0.4279% | -6.4% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.00996 | 39.4% | 0.3926% | 5.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: 6284% of the gross P&L (40% of the absolute contributions); top 10 names: 876%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.25% against 0.06%).
- Against the market: long side 0.19% a year (Sharpe 0.06), short side -0.14% (Sharpe -0.07; positive = its names lagged the market); long share 377%. Raw: long 4.92%, short -4.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1523% | 0.85% | 0.49 | 0.24 |
| mid | -1354% | -0.75% | -0.48 | 0.17 |
| high | -69% | -0.04% | -0.04 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.173% | 310.8% | 1307 |
| TMSTw@2014-06-19 | TMST | -0.132% | -236.7% | 800 |
| OLG@2004-01-02 | BRS | 0.121% | 217.4% | 965 |
| WFR@2004-01-02 | SUNE | 0.107% | 191.8% | 339 |
| ESPR@2013-06-26 | ESPR | 0.107% | 191.6% | 1038 |
| VSTO@2015-02-10 | VSTO | 0.105% | 189.0% | 845 |
| RRGB@2004-01-02 | RRGB | 0.099% | 178.2% | 1356 |
| MTDR@2012-02-02 | MTDR | -0.097% | -174.4% | 1098 |
| CWEI@2004-01-02 | CWEI | 0.094% | 169.5% | 725 |
| ICHR@2016-12-09 | ICHR | -0.090% | -160.8% | 532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.02030 | -44.1% | -0.8951% | -160.8% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01114 | 67.6% | 0.7532% | 135.3% |  |
| 2016-01-11 | TMSTw@2014-06-19 | TMST | 0.01629 | -41.2% | -0.6701% | -120.4% |  |
| 2013-07-02 | ACHN@2006-10-26 | ACHN | 0.02178 | -25.1% | -0.5472% | -98.3% |  |
| 2016-12-27 | ELGX@2004-01-02 | ELGX | 0.01992 | -26.7% | -0.5320% | -95.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00804 | -64.1% | -0.5154% | -92.6% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.01037 | 47.3% | 0.4903% | 88.1% |  |
| 2015-10-27 | PCRX@2011-02-03 | PCRX | 0.02284 | 19.4% | 0.4437% | 79.7% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00839 | -52.5% | -0.4405% | -79.1% |  |
| 2020-05-08 | SIG@2004-11-16 | SIG | 0.01627 | 26.9% | 0.4375% | 78.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.11 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **31,894**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
