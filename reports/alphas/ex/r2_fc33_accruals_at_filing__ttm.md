# r2_fc33_accruals_at_filing__ttm

The TTM level -(net_income_ttm - cfo_ttm) / mean of assets and assets[4], dated at the 10-Q and held 20 sessions (the old accruals as an event); other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.69 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.75 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 16% / 7% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 2.95 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.79 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.58 | 0.68 |
| residual Sharpe after momentum and reversal | 0.69 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.71 |
| rank IC x 100 | 0.17 | 0.13 |
| IC t-stat | 2.95 | 2.01 |
| P&L t-stat, gross, unsmoothed | 1.74 | 2.04 |
| Sharpe, gross, best-net half-life | 0.73 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.30 |
| best-net half-life | 20 | 20 |
| style R² | 0.22 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.79 | **0.69** | 0.11 | 0.01 | 0.09 |
| unsmoothed (h0) | 0.58 | 0.51 | 0.12 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.03 | 0.24 | -0.03 | -0.03 | 0.10 | 0.25 | -0.05 | 0.04 | -0.02 | -0.24 | -0.24 | -0.31 | -0.24 | 0.16 | 0.22 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.58 | -2.07% | 3.57% | 28.4% |
| 2 | -0.21 | 0.67 | -0.56% | 2.12% | 16.9% |
| 5 | -0.06 | 0.72 | -0.12% | 1.32% | 10.5% |
| 10 | 0.17 | 0.79 | 0.28% | 0.79% | 6.3% |
| 20 | 0.26 | 0.73 | 0.43% | 0.50% | 4.0% |
| 40 | 0.23 | 0.61 | 0.37% | 0.38% | 3.0% |
| 60 | 0.17 | 0.53 | 0.27% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.18 | 0.16 | 0.16 | 0.16 | 0.14 | 0.17 | 0.18 | 0.18 | 0.16 | 0.18 | 0.17 | 0.15 | 0.15 | 0.14 | 0.15 | 0.14 | 0.14 | 0.19 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | -0.03 | -0.77 | 0.29 | -1.12 | 0.30 | -0.29 |
| 2013 | 0.25 | 0.77 | -0.13 | 1.35 | -0.26 | 0.50 | -0.18 |
| 2014 | 0.32 | 0.28 | -0.51 | -0.70 | -2.12 | 0.45 | -0.15 |
| 2015 | 0.01 | 0.90 | 0.19 | -0.03 | -1.28 | 0.65 | 0.11 |
| 2016 | -0.08 | -0.43 | -1.11 | -1.40 | -2.76 | 0.04 | -0.45 |
| 2017 | 0.50 | 2.17 | 1.51 | 1.43 | 0.08 | 1.79 | 1.30 |
| 2018 | 0.48 | 3.24 | 2.69 | 1.92 | 0.58 | 2.82 | 2.41 |
| 2019 | -0.05 | -0.87 | -1.54 | 0.87 | -0.53 | -0.67 | -1.16 |
| 2020 | 0.03 | 0.50 | 0.10 | 0.94 | -0.01 | 0.31 | 0.00 |
| 2021 | 0.14 | 1.15 | 0.55 | 0.94 | -0.12 | 1.14 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.79

- Top 1% of name-days: 17% of the gross P&L (16% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.23% against 1.32%).
- Against the market: long side 1.14% a year (Sharpe 0.72), short side 0.19% (Sharpe 0.15; positive = its names lagged the market); long share 86%. Raw: long 9.00%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.20% | 0.22 | 0.33 |
| mid | 49% | 0.65% | 0.72 | 0.33 |
| high | 35% | 0.47% | 0.55 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.088% | -6.6% | 2259 |
| CVM@2004-01-02 | CVM | 0.064% | 4.9% | 588 |
| MU@2004-01-02 | MU | 0.060% | 4.5% | 2517 |
| RHAT@2004-01-02 |  | 0.054% | 4.1% | 1907 |
| IMMU@2004-01-02 |  | 0.051% | 3.8% | 926 |
| CLB@2004-01-02 | CLB | 0.048% | 3.6% | 2517 |
| PLUG@2004-01-02 | PLUG | -0.048% | -3.6% | 372 |
| CONN@2004-01-02 | CONN | 0.046% | 3.5% | 1902 |
| RUN@2015-08-05 | RUN | -0.045% | -3.4% | 1292 |
| OLLI@2015-07-16 | OLLI | -0.045% | -3.4% | 1341 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00610 | 72.5% | 0.4422% | 3.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00176 | 171.6% | -0.3023% | -2.3% |  |
| 2017-11-02 | NTLA@2016-05-06 | NTLA | -0.01577 | -17.6% | 0.2767% | 2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00200 | 134.8% | -0.2698% | -2.0% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00429 | 55.5% | -0.2380% | -1.8% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.00481 | 45.4% | 0.2182% | 1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00124 | 168.1% | 0.2083% | 1.6% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | 0.00714 | 28.6% | 0.2043% | 1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00200 | 92.7% | -0.1851% | -1.4% |  |
| 2020-03-09 | CLB@2004-01-02 | CLB | -0.00402 | -43.3% | 0.1739% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: -21% of the gross P&L (23% of the absolute contributions); top 10 names: -72%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.80% against 1.75%).
- Against the market: long side 0.75% a year (Sharpe 0.26), short side 1.01% (Sharpe 0.38; positive = its names lagged the market); long share 43%. Raw: long 8.68%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.17% | 0.09 | 0.32 |
| mid | 35% | 0.61% | 0.34 | 0.32 |
| high | 55% | 0.97% | 0.56 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RECN@2004-01-02 | RGP | -0.254% | -14.5% | 722 |
| CAMP@2004-01-02 | CAMP | -0.221% | -12.6% | 498 |
| KMX@2004-01-02 | KMX | -0.186% | -10.6% | 663 |
| MU@2004-01-02 | MU | 0.176% | 10.1% | 792 |
| ADXS@2013-10-17 | ADXS | -0.167% | -9.5% | 214 |
| CRMT@2004-01-02 | CRMT | -0.143% | -8.2% | 374 |
| SHLM@2004-01-02 | SHLM | -0.123% | -7.0% | 478 |
| ORCL@2004-01-02 | ORCL | -0.121% | -6.9% | 806 |
| GCO@2004-01-02 | GCO | -0.111% | -6.3% | 794 |
| VRA@2010-10-21 | VRA | -0.111% | -6.3% | 607 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-28 | CVM@2004-01-02 | CVM | 0.07042 | -22.4% | -1.5775% | -9.0% |  |
| 2016-10-18 | RECN@2004-01-02 | RECN | -0.08484 | 11.7% | -0.9939% | -5.7% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | 0.03320 | 28.6% | 0.9499% | 5.4% |  |
| 2015-10-09 | SMCI@2007-03-29 | SMCI | -0.05326 | -15.5% | 0.8236% | 4.7% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.01692 | 42.6% | -0.7209% | -4.1% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | -0.03604 | -19.2% | 0.6937% | 4.0% |  |
| 2017-07-20 | SHLM@2004-01-02 | SHLM | 0.04102 | -16.7% | -0.6859% | -3.9% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01301 | 51.9% | 0.6748% | 3.9% |  |
| 2021-06-21 | RAVN@2004-01-02 | RAVN | -0.01138 | 49.3% | -0.5608% | -3.2% |  |
| 2012-04-25 | AH@2010-05-20 | AH | -0.01290 | -41.9% | 0.5398% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.15 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **80,936**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
