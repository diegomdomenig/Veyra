# r2_ma15_overnight_macro_gap__rel_f1530_a

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: ``__rel_f1530`` on payroll and CPI sessions only.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.50 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.58 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.56 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.56 |
| residual Sharpe after momentum and reversal | 0.50 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.56 |
| rank IC x 100 | 0.39 | 0.74 |
| IC t-stat | 1.22 | 1.74 |
| P&L t-stat, gross, unsmoothed | 1.45 | 1.90 |
| Sharpe, gross, best-net half-life | 0.58 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | -0.01 |
| best-net half-life | 40 | 40 |
| style R² | 0.28 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.58 | **0.50** | 0.10 | -0.00 | 0.07 |
| unsmoothed (h0) | 0.45 | 0.44 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.15 | 0.20 | 0.01 | 0.01 | 0.07 | 0.23 | -0.02 | 0.36 | -0.08 | -0.19 | -0.33 | -0.28 | -0.31 | 0.25 | 0.28 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.97 | 0.45 | -2.17% | 2.45% | 19.4% |
| 2 | -1.57 | 0.28 | -2.02% | 2.25% | 17.9% |
| 5 | -1.38 | -0.22 | -2.41% | 1.82% | 14.5% |
| 10 | -0.10 | 0.41 | -0.19% | 0.71% | 5.6% |
| 20 | 0.10 | 0.55 | 0.18% | 0.52% | 4.2% |
| 40 | 0.17 | 0.58 | 0.29% | 0.45% | 3.6% |
| 60 | 0.14 | 0.54 | 0.24% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.04 | -0.12 | -0.30 | -0.19 | -0.15 | -0.29 | -0.20 | -0.05 | 0.30 | -0.11 | 0.01 | 0.24 | -0.50 | 0.13 | 0.30 | -0.31 | -0.27 | 0.12 | 0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.57 | -0.09 | 0.29 | -5.47 | 0.57 | -0.09 |
| 2013 | 1.03 | 0.64 | -0.07 | 1.25 | -5.55 | 0.64 | -0.07 |
| 2014 | 0.05 | 1.78 | 1.21 | 0.17 | -5.53 | 1.78 | 1.21 |
| 2015 | 1.89 | 1.85 | 1.51 | 1.59 | -1.73 | 1.85 | 1.51 |
| 2016 | -1.52 | -1.30 | -1.56 | -0.36 | -2.45 | -1.30 | -1.56 |
| 2017 | 0.00 | 1.55 | 1.15 | -0.11 | -5.28 | 1.55 | 1.15 |
| 2018 | 0.17 | 1.76 | 1.24 | 0.68 | -4.55 | 1.76 | 1.24 |
| 2019 | 0.45 | 1.44 | 0.92 | -0.10 | -2.91 | 1.44 | 0.92 |
| 2020 | 0.20 | 0.64 | 0.25 | 0.54 | -1.76 | 0.64 | 0.25 |
| 2021 | 1.35 | -0.77 | -1.11 | 1.42 | -1.83 | -0.77 | -1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.58

- Top 1% of name-days: 49% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.96% against 0.99%).
- Against the market: long side 0.97% a year (Sharpe 0.93), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 8.84%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.20% | 0.19 | 0.31 |
| mid | 25% | 0.24% | 0.24 | 0.33 |
| high | 55% | 0.55% | 0.55 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.108% | -10.9% | 2303 |
| AMC@2013-12-18 | AMC | -0.064% | -6.4% | 1167 |
| NVAX@2004-01-02 | NVAX | -0.057% | -5.8% | 971 |
| EXEL@2004-01-02 | EXEL | 0.049% | 5.0% | 1649 |
| AGYS@2004-01-02 | AGYS | -0.046% | -4.7% | 440 |
| MCRI@2004-01-02 | MCRI | 0.045% | 4.6% | 440 |
| CLNE@2007-05-25 | CLNE | 0.043% | 4.3% | 1132 |
| ARWR@2004-09-03 | ARWR | 0.042% | 4.2% | 1107 |
| GERN@2004-01-02 | GERN | 0.042% | 4.2% | 71 |
| TWP@2004-01-02 | TREX | 0.037% | 3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-03-26 | EXEL@2004-01-02 | EXEL | -0.00926 | -39.4% | 0.3645% | 3.7% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00530 | -62.9% | 0.3337% | 3.4% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00856 | 37.8% | 0.3233% | 3.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00288 | 95.2% | -0.2746% | -2.8% |  |
| 2021-02-18 | SM@2004-01-02 | SM | -0.01086 | -21.1% | 0.2285% | 2.3% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | -0.01136 | -19.7% | 0.2239% | 2.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00263 | 76.3% | 0.2005% | 2.0% |  |
| 2021-02-22 | SM@2004-01-02 | SM | -0.01085 | 18.4% | -0.1993% | -2.0% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | 0.00384 | -50.3% | -0.1932% | -2.0% |  |
| 2021-02-24 | SM@2004-01-02 | SM | -0.01085 | 16.4% | -0.1782% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.32% against 0.30%).
- Against the market: long side 0.11% a year (Sharpe 0.24), short side 0.19% (Sharpe 0.44; positive = its names lagged the market); long share 37%. Raw: long 0.85%, short -0.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.08% | 0.34 | 0.03 |
| mid | 10% | 0.03% | 0.09 | 0.03 |
| high | 63% | 0.19% | 0.48 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.014% | -4.8% | 226 |
| NOI@2004-01-02 | NOV | 0.010% | 3.3% | 246 |
| SCSS@2004-01-02 | SNBR | -0.009% | -3.1% | 246 |
| INSM@2004-01-02 | INSM | -0.009% | -3.1% | 168 |
| BBBY@2004-01-02 | BBBY | -0.009% | -2.9% | 245 |
| SNHY@2004-01-02 | HLIO | -0.009% | -2.9% | 246 |
| GTLS@2006-07-26 | GTLS | 0.008% | 2.7% | 246 |
| STRP@2013-08-01 | STRP | 0.008% | 2.7% | 23 |
| TRGP@2010-12-07 | TRGP | 0.008% | 2.7% | 216 |
| RUTH@2005-08-09 | RUTH | 0.008% | 2.7% | 74 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00111 | 98.0% | -0.1087% | -3.6% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00155 | -61.3% | -0.0951% | -3.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00092 | 99.8% | 0.0916% | 3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00052 | 151.2% | 0.0793% | 2.6% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00124 | 50.9% | -0.0633% | -2.1% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00103 | 58.7% | -0.0605% | -2.0% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00114 | -52.5% | -0.0599% | -2.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00049 | 119.6% | -0.0584% | -1.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00071 | -75.9% | -0.0536% | -1.8% |  |
| 2020-04-06 | ERI@2014-09-22 | ERI | -0.00140 | 38.1% | -0.0533% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.26 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **26,000**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
