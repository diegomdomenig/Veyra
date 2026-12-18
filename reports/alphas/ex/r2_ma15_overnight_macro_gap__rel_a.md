# r2_ma15_overnight_macro_gap__rel_a

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: main only on payroll and CPI release sessions; flat otherwise.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.36 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.43 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 13% / 4% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / -0.07% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.31 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.31 | 0.30 |
| residual Sharpe after momentum and reversal | 0.36 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.29 |
| rank IC x 100 | 0.24 | 0.34 |
| IC t-stat | 0.84 | 0.92 |
| P&L t-stat, gross, unsmoothed | 1.01 | 0.99 |
| Sharpe, gross, best-net half-life | 0.45 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.13 |
| best-net half-life | 60 | 40 |
| style R² | 0.34 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.46 | **0.36** | 0.11 | 0.00 | 0.09 |
| unsmoothed (h0) | 0.31 | 0.27 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.20 | 0.22 | 0.05 | -0.03 | 0.07 | 0.28 | 0.01 | 0.39 | -0.08 | -0.24 | -0.35 | -0.31 | -0.32 | 0.28 | 0.34 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.14 | 0.31 | -2.27% | 2.45% | 19.4% |
| 2 | -2.05 | -0.19 | -2.59% | 2.24% | 17.8% |
| 5 | -1.20 | 0.05 | -1.94% | 1.83% | 14.5% |
| 10 | -0.17 | 0.40 | -0.30% | 0.75% | 6.0% |
| 20 | -0.07 | 0.41 | -0.12% | 0.55% | 4.4% |
| 40 | 0.03 | 0.46 | 0.05% | 0.47% | 3.7% |
| 60 | 0.03 | 0.45 | 0.06% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | -0.38 | 0.21 | -0.29 | -0.39 | 0.01 | 0.16 | 0.01 | 0.18 | 0.12 | -0.32 | -0.25 | 0.17 | 0.20 | 0.07 | 0.25 | -0.27 | -0.10 | -0.02 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.24 | -0.50 | 0.11 | -5.39 | 0.02 | -0.71 |
| 2013 | 0.41 | 0.28 | -0.58 | 0.95 | -5.93 | 0.22 | -0.60 |
| 2014 | -0.20 | 1.85 | 1.15 | -0.16 | -5.37 | 1.99 | 1.32 |
| 2015 | 0.51 | 1.63 | 1.21 | 0.51 | -2.40 | 1.52 | 1.10 |
| 2016 | 1.34 | -1.07 | -1.42 | 1.75 | -1.40 | -1.02 | -1.37 |
| 2017 | 0.75 | 1.19 | 0.65 | 1.56 | -4.78 | 1.31 | 0.79 |
| 2018 | -0.41 | 1.64 | 1.19 | -0.67 | -4.96 | 1.52 | 1.10 |
| 2019 | 0.34 | 1.34 | 0.89 | -0.33 | -2.77 | 1.37 | 0.96 |
| 2020 | -0.41 | 0.98 | 0.62 | 0.28 | -2.11 | 1.07 | 0.73 |
| 2021 | -0.09 | -1.34 | -1.62 | -0.19 | -2.85 | -1.45 | -1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.46

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.71% against 0.77%).
- Against the market: long side 0.80% a year (Sharpe 0.81), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 104%. Raw: long 8.67%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.31 |
| mid | 16% | 0.12% | 0.12 | 0.32 |
| high | 84% | 0.65% | 0.64 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.105% | -13.6% | 2303 |
| ARWR@2004-09-03 | ARWR | 0.061% | 7.9% | 1107 |
| AMC@2013-12-18 | AMC | -0.059% | -7.6% | 1167 |
| GERN@2004-01-02 | GERN | 0.055% | 7.1% | 71 |
| PACB@2010-10-27 | PACB | -0.055% | -7.1% | 593 |
| MCRI@2004-01-02 | MCRI | 0.050% | 6.4% | 440 |
| TROX@2012-06-18 | TROX | 0.046% | 5.9% | 1332 |
| PLUG@2004-01-02 | PLUG | -0.044% | -5.7% | 378 |
| BCRX@2004-01-02 | BCRX | 0.041% | 5.4% | 964 |
| SCST@2004-01-02 | SAIA | 0.041% | 5.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.01723 | 37.8% | -0.6508% | -8.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00670 | -62.9% | 0.4217% | 5.4% |  |
| 2014-03-26 | EXEL@2004-01-02 | EXEL | -0.00789 | -39.4% | 0.3105% | 4.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00271 | 95.2% | -0.2585% | -3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00125 | 193.5% | 0.2413% | 3.1% |  |
| 2021-02-18 | SM@2004-01-02 | SM | -0.00999 | -21.1% | 0.2104% | 2.7% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.00952 | 21.9% | 0.2081% | 2.7% |  |
| 2020-03-09 | PTIE@2004-01-02 | SAVA | -0.00992 | -19.5% | 0.1937% | 2.5% |  |
| 2021-03-19 | CLVS@2011-11-16 | CLVS | -0.00397 | 47.7% | -0.1896% | -2.4% |  |
| 2021-02-22 | SM@2004-01-02 | SM | -0.00999 | 18.4% | -0.1835% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: 88% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.21% against 0.20%).
- Against the market: long side 0.09% a year (Sharpe 0.21), short side 0.11% (Sharpe 0.25; positive = its names lagged the market); long share 44%. Raw: long 0.83%, short -0.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.04% | 0.15 | 0.03 |
| mid | 23% | 0.05% | 0.12 | 0.03 |
| high | 56% | 0.11% | 0.30 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.012% | -5.7% | 162 |
| VVI@2004-01-02 | VVI | -0.011% | -5.6% | 246 |
| SIG@2004-11-16 | SIG | 0.010% | 4.7% | 246 |
| ARIA@2004-01-02 |  | 0.009% | 4.3% | 117 |
| CLNE@2007-05-25 | CLNE | -0.009% | -4.2% | 111 |
| STRP@2013-08-01 | STRP | 0.009% | 4.2% | 23 |
| SM@2004-01-02 | SM | -0.008% | -4.2% | 226 |
| LCC@2005-09-27 | AAL | 0.008% | 4.0% | 246 |
| NOI@2004-01-02 | NOV | 0.008% | 3.9% | 246 |
| EXAS@2004-01-02 | EXAS | -0.008% | -3.9% | 241 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00113 | 99.8% | 0.1127% | 5.6% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00156 | -61.3% | -0.0954% | -4.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00123 | -64.1% | -0.0791% | -3.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00048 | 151.2% | 0.0727% | 3.6% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00123 | -52.5% | -0.0645% | -3.2% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00117 | 50.9% | -0.0597% | -3.0% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00145 | 37.8% | -0.0547% | -2.7% |  |
| 2020-03-12 | ERI@2014-09-22 | ERI | -0.00142 | -37.5% | 0.0531% | 2.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00065 | -75.9% | -0.0493% | -2.4% |  |
| 2014-04-07 | VOCS@2005-12-07 | VOCS | -0.00105 | 47.1% | -0.0493% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.10 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **24,908**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
