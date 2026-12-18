# r2_ma15_overnight_macro_gap__rel

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: main only on sessions with an 08:30 headline release (employment, CPI, PPI, retail sales, GDP); flat otherwise.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.53 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.65 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 0.08% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.44 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.27 | 0.36 |
| residual Sharpe after momentum and reversal | 0.53 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.46 |
| rank IC x 100 | 0.08 | 0.12 |
| IC t-stat | 0.45 | 0.51 |
| P&L t-stat, gross, unsmoothed | 0.89 | 1.16 |
| Sharpe, gross, best-net half-life | 0.65 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.05 |
| best-net half-life | 60 | 40 |
| style R² | 0.48 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.66 | **0.53** | 0.22 | 0.01 | 0.24 |
| unsmoothed (h0) | 0.27 | 0.24 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.21 | 0.27 | 0.03 | -0.01 | 0.07 | 0.45 | -0.02 | 0.47 | -0.05 | -0.32 | -0.39 | -0.37 | -0.35 | 0.35 | 0.48 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.91 | 0.27 | -5.15% | 5.36% | 42.5% |
| 2 | -2.24 | 0.08 | -3.85% | 3.79% | 30.1% |
| 5 | -0.91 | 0.16 | -1.75% | 1.80% | 14.3% |
| 10 | -0.37 | 0.43 | -0.69% | 1.25% | 9.9% |
| 20 | -0.02 | 0.58 | -0.05% | 0.93% | 7.3% |
| 40 | 0.18 | 0.66 | 0.35% | 0.71% | 5.7% |
| 60 | 0.22 | 0.65 | 0.44% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.21 | 0.06 | -0.19 | 0.13 | 0.06 | 0.15 | 0.04 | 0.41 | 0.03 | -0.21 | -0.19 | 0.14 | 0.19 | 0.10 | 0.21 | -0.39 | -0.03 | -0.07 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.51 | -0.54 | 0.44 | -6.90 | 0.13 | -0.81 |
| 2013 | -0.09 | 1.51 | 0.65 | 0.13 | -8.74 | 1.45 | 0.64 |
| 2014 | -0.13 | 0.87 | -0.04 | 0.11 | -9.21 | 0.94 | 0.10 |
| 2015 | 1.38 | 1.73 | 1.28 | 1.83 | -2.66 | 1.72 | 1.29 |
| 2016 | 1.13 | -0.51 | -0.95 | 1.85 | -2.46 | -0.68 | -1.07 |
| 2017 | -0.14 | 0.78 | -0.04 | -0.14 | -7.12 | 0.93 | 0.20 |
| 2018 | -0.34 | 2.42 | 1.64 | -1.45 | -8.09 | 2.42 | 1.74 |
| 2019 | 0.05 | 0.77 | 0.33 | -0.42 | -4.90 | 0.79 | 0.40 |
| 2020 | -0.44 | 1.61 | 1.33 | 0.04 | -3.29 | 1.67 | 1.41 |
| 2021 | -0.57 | -1.22 | -1.52 | -0.53 | -5.28 | -1.15 | -1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.66

- Top 1% of name-days: 59% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.29% against 1.31%).
- Against the market: long side 1.22% a year (Sharpe 1.13), short side 0.09% (Sharpe 0.06; positive = its names lagged the market); long share 93%. Raw: long 9.09%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.14% | 0.16 | 0.31 |
| mid | 29% | 0.38% | 0.38 | 0.32 |
| high | 61% | 0.80% | 0.69 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.059% | 4.5% | 1107 |
| GME@2004-01-02 | GME | -0.048% | -3.6% | 2284 |
| EXTR@2004-01-02 | EXTR | -0.046% | -3.5% | 750 |
| MCRI@2004-01-02 | MCRI | 0.045% | 3.5% | 440 |
| LPI@2011-12-15 | LPI | 0.039% | 2.9% | 1277 |
| SM@2004-01-02 | SM | -0.038% | -2.9% | 2303 |
| MWA@2006-05-26 | MWA | 0.036% | 2.8% | 2306 |
| CLNE@2007-05-25 | CLNE | -0.036% | -2.7% | 1132 |
| TROX@2012-06-18 | TROX | 0.033% | 2.5% | 1332 |
| PLUG@2004-01-02 | PLUG | -0.032% | -2.4% | 378 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00889 | 37.8% | -0.3357% | -2.6% |  |
| 2012-11-07 | JRCC@2005-01-25 | JRCC | 0.01024 | -30.0% | -0.3073% | -2.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00383 | 76.3% | 0.2920% | 2.2% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00370 | -62.9% | 0.2331% | 1.8% |  |
| 2012-11-09 | JRCC@2005-01-25 | JRCC | 0.01024 | -19.6% | -0.2011% | -1.5% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.00749 | 26.4% | 0.1979% | 1.5% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.00898 | 21.9% | 0.1962% | 1.5% |  |
| 2020-03-09 | PTIE@2004-01-02 | SAVA | -0.00781 | -19.5% | 0.1525% | 1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00157 | 95.2% | -0.1498% | -1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00106 | 134.8% | -0.1435% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 97% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.28% against 0.26%).
- Against the market: long side 0.05% a year (Sharpe 0.07), short side 0.22% (Sharpe 0.34; positive = its names lagged the market); long share 18%. Raw: long 1.42%, short -1.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.03% | -0.06 | 0.07 |
| mid | 39% | 0.10% | 0.19 | 0.08 |
| high | 71% | 0.19% | 0.34 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.024% | 9.0% | 233 |
| SM@2004-01-02 | SM | -0.022% | -8.4% | 539 |
| DRQ@2004-01-02 | DRQ | 0.016% | 5.9% | 589 |
| MTDR@2012-02-02 | MTDR | -0.013% | -5.0% | 389 |
| NOI@2004-01-02 | NOV | 0.012% | 4.7% | 589 |
| EXAS@2004-01-02 | EXAS | -0.012% | -4.6% | 577 |
| GME@2004-01-02 | GME | -0.012% | -4.5% | 533 |
| UCO@2004-01-02 | AROC | 0.011% | 4.3% | 470 |
| EEQ@2004-01-02 | EEQ | 0.011% | 4.3% | 404 |
| CHEF@2011-07-28 | CHEF | -0.011% | -4.3% | 119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00186 | -84.5% | 0.1571% | 6.0% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00113 | 99.8% | 0.1127% | 4.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00092 | 108.0% | -0.0990% | -3.8% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00156 | -61.3% | -0.0954% | -3.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00123 | -64.1% | -0.0791% | -3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00048 | 151.2% | 0.0727% | 2.8% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00123 | -52.5% | -0.0645% | -2.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00056 | 112.4% | 0.0629% | 2.4% |  |
| 2020-03-18 | CHEF@2011-07-28 | CHEF | 0.00118 | -53.1% | -0.0628% | -2.4% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00085 | 71.9% | 0.0608% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.16 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **24,096**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
