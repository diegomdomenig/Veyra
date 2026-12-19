# r2_an79_sr_confirmed_move__ug

As main, ungated: the shocked names against every other universe name at 0.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.37 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.67 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 17% / 1% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 81% |
| event IC (scored names only), mean / t-stat | 0.0053 / 3.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.31% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.61 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.19 |
| residual Sharpe after momentum and reversal | 0.37 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.70 |
| rank IC x 100 | 0.01 | 0.18 |
| IC t-stat | 0.12 | 1.63 |
| P&L t-stat, gross, unsmoothed | 0.89 | 0.61 |
| Sharpe, gross, best-net half-life | 0.58 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.60 | **0.37** | 0.11 | 0.09 | 0.11 |
| unsmoothed (h0) | 0.27 | -0.12 | 0.13 | 0.21 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.05 | 0.08 | -0.03 | 0.00 | -0.00 | 0.30 | -0.14 | 0.21 | -0.01 | -0.15 | -0.08 | 0.00 | -0.06 | 0.18 | 0.15 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | 0.27 | -2.12% | 2.47% | 19.6% |
| 2 | -0.66 | 0.27 | -1.41% | 1.73% | 13.7% |
| 5 | -0.42 | 0.37 | -0.83% | 1.32% | 10.5% |
| 10 | -0.18 | 0.50 | -0.33% | 1.00% | 8.0% |
| 20 | 0.03 | 0.60 | 0.06% | 0.73% | 5.8% |
| 40 | 0.12 | 0.60 | 0.20% | 0.55% | 4.4% |
| 60 | 0.13 | 0.58 | 0.22% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.09 | -0.05 | -0.06 | -0.08 | -0.05 | -0.06 | -0.09 | -0.03 | -0.10 | -0.11 | -0.04 | -0.04 | -0.03 | -0.01 | -0.07 | -0.02 | -0.08 | -0.07 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | 2.02 | 1.37 | 0.82 | -0.73 | 1.62 | 1.16 |
| 2013 | -0.17 | 1.07 | 0.21 | -0.12 | -2.00 | 0.72 | 0.11 |
| 2014 | 0.35 | 0.35 | -0.23 | -0.16 | -1.58 | 0.48 | 0.01 |
| 2015 | -0.62 | 0.87 | 0.29 | -0.53 | -1.85 | 0.94 | 0.49 |
| 2016 | 0.27 | 0.12 | -0.46 | 0.51 | -0.73 | 0.15 | -0.31 |
| 2017 | 0.81 | 0.44 | -0.19 | 0.69 | -0.79 | 0.68 | 0.18 |
| 2018 | -0.23 | 2.22 | 1.54 | 0.44 | -1.31 | 1.73 | 1.20 |
| 2019 | 0.01 | -0.80 | -1.36 | 0.64 | -0.75 | -0.92 | -1.36 |
| 2020 | -0.42 | 0.19 | -0.26 | -0.66 | -1.37 | 0.35 | -0.06 |
| 2021 | 0.66 | 0.47 | 0.02 | 1.72 | 0.67 | 0.50 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.60

- Top 1% of name-days: -52% of the gross P&L (17% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.13% against 1.04%).
- Against the market: long side 0.79% a year (Sharpe 0.54), short side 0.25% (Sharpe 0.20; positive = its names lagged the market); long share 76%. Raw: long 8.65%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.27% | 0.36 | 0.19 |
| mid | 23% | 0.23% | 0.24 | 0.34 |
| high | 51% | 0.53% | 0.45 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.066% | -6.3% | 2285 |
| SOLR@2008-07-24 |  | 0.063% | 6.1% | 506 |
| TSLA@2010-06-29 | TSLA | 0.063% | 6.0% | 2517 |
| CWEI@2004-01-02 |  | -0.048% | -4.6% | 1340 |
| ICPT@2012-10-11 | ICPT | 0.047% | 4.5% | 2014 |
| BE@2018-07-25 | BE | -0.044% | -4.3% | 547 |
| AVII@2004-01-02 | SRPT | -0.044% | -4.2% | 2328 |
| MNTA@2004-06-22 |  | 0.042% | 4.0% | 2224 |
| FB@2012-05-18 | FB | 0.041% | 4.0% | 2162 |
| URBN@2004-01-02 | URBN | -0.039% | -3.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00235 | 134.8% | -0.3174% | -3.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00356 | 74.1% | -0.2640% | -2.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00280 | -92.8% | 0.2593% | 2.5% | yes |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00335 | 69.2% | 0.2316% | 2.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00230 | 92.7% | -0.2133% | -2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00179 | 114.4% | -0.2046% | -2.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00270 | 74.6% | -0.2014% | -1.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00228 | 87.7% | -0.1998% | -1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00185 | 103.9% | -0.1923% | -1.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00350 | -55.0% | 0.1923% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -171% of the gross P&L (24% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.75% against 0.61%).
- Against the market: long side 0.86% a year (Sharpe 0.46), short side -0.24% (Sharpe -0.13; positive = its names lagged the market); long share 137%. Raw: long 8.72%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.17% | 0.17 | 0.19 |
| mid | 6% | 0.04% | 0.03 | 0.34 |
| high | 66% | 0.40% | 0.27 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.115% | -19.0% | 2328 |
| CWEI@2004-01-02 |  | -0.082% | -13.6% | 1340 |
| TSLA@2010-06-29 | TSLA | 0.081% | 13.4% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.077% | -12.8% | 1742 |
| SPWRA@2008-09-30 | SPWR | 0.067% | 11.1% | 2331 |
| EAT@2004-01-02 | EAT | 0.066% | 10.8% | 2517 |
| SOLR@2008-07-24 |  | 0.059% | 9.7% | 506 |
| MYOK@2015-10-29 |  | -0.057% | -9.4% | 797 |
| SPLK@2012-04-19 | SPLK | -0.055% | -9.0% | 2184 |
| CREE@2004-01-02 | WOLF | -0.054% | -8.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00338 | 230.9% | -0.7795% | -12.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00443 | 92.6% | -0.4106% | -6.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00410 | -92.8% | 0.3805% | 6.3% | yes |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00385 | 89.7% | -0.3454% | -5.7% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00554 | -62.2% | -0.3444% | -5.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00429 | 74.6% | -0.3203% | -5.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00233 | 134.8% | -0.3144% | -5.2% |  |
| 2020-06-30 | BE@2018-07-25 | BE | -0.00938 | 32.4% | -0.3037% | -5.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00264 | 112.4% | -0.2972% | -4.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00270 | 96.0% | 0.2591% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.02 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **94,621**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
