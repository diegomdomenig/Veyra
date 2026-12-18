# r2_fl73_surprisal_warning_score__brd2

FL73 breadth bucket: -1 for a firm with exactly 2 distinct warning kinds (the full set of the main) with an event known on rows t-251 .. t; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.42** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.44 / -0.53 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.51 / -0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 450% / 18% / 86% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -1.06 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0027 / -1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.83 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / -0.62% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.42 | -0.46 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.50 | -0.53 |
| residual Sharpe after momentum and reversal | -0.44 | -0.42 |
| Sharpe, gross, returns clipped at ±30% | -0.51 | -0.53 |
| rank IC x 100 | -0.11 | 0.07 |
| IC t-stat | -1.06 | 0.69 |
| P&L t-stat, gross, unsmoothed | -1.55 | -1.65 |
| Sharpe, gross, best-net half-life | -0.42 | -0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.83 | -0.85 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.42 | **-0.44** | 0.02 | -0.00 | 0.01 |
| unsmoothed (h0) | -0.50 | -0.53 | 0.03 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | 0.15 | 0.04 | -0.06 | 0.01 | 0.08 | 0.01 | 0.12 | -0.06 | -0.03 | -0.12 | -0.10 | -0.14 | 0.03 | 0.05 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | -0.50 | -1.44% | 0.49% | 3.9% |
| 2 | -1.05 | -0.59 | -1.47% | 0.39% | 3.1% |
| 5 | -1.00 | -0.56 | -1.39% | 0.36% | 2.8% |
| 10 | -0.94 | -0.52 | -1.30% | 0.33% | 2.6% |
| 20 | -0.90 | -0.49 | -1.21% | 0.30% | 2.4% |
| 40 | -0.87 | -0.47 | -1.14% | 0.28% | 2.2% |
| 60 | -0.83 | -0.42 | -1.05% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.13 | -0.13 | -0.15 | -0.15 | -0.12 | -0.12 | -0.14 | -0.14 | -0.14 | -0.13 | -0.13 | -0.14 | -0.13 | -0.12 | -0.12 | -0.15 | -0.16 | -0.14 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.61 | -1.17 | 0.41 | -0.26 | -0.61 | -1.17 |
| 2013 | -0.04 | -0.36 | -0.86 | -0.26 | -0.91 | -0.36 | -0.86 |
| 2014 | -0.55 | -1.40 | -1.83 | -1.82 | -2.45 | -1.40 | -1.83 |
| 2015 | 0.28 | -0.45 | -0.86 | -1.59 | -2.12 | -0.45 | -0.86 |
| 2016 | 0.33 | -1.35 | -1.81 | -0.53 | -1.14 | -1.35 | -1.81 |
| 2017 | -0.37 | 0.64 | 0.22 | 1.01 | 0.45 | 0.64 | 0.22 |
| 2018 | 0.33 | -0.10 | -0.51 | -1.04 | -1.53 | -0.10 | -0.51 |
| 2019 | -0.15 | 0.25 | -0.13 | 0.22 | -0.26 | 0.25 | -0.13 |
| 2020 | -0.28 | -1.39 | -1.74 | -1.36 | -1.77 | -1.39 | -1.74 |
| 2021 | -0.47 | 0.60 | 0.24 | 0.18 | -0.27 | 0.60 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.42

- Top 1% of name-days: 450% of the gross P&L (18% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe -0.51 (return a year -0.62% against -0.53%).
- Against the market: long side 0.08% a year (Sharpe 0.16), short side -0.62% (Sharpe -0.54; positive = its names lagged the market); long share -16%. Raw: long 7.95%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | -0.01% | -0.01 | 0.34 |
| mid | 91% | -0.48% | -0.57 | 0.33 |
| high | 6% | -0.03% | -0.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.084% | 16.0% | 2517 |
| MU@2004-01-02 | MU | -0.065% | 12.2% | 2517 |
| UNT@2004-01-02 | UNT | 0.062% | -11.7% | 1929 |
| ONNN@2004-01-02 | ON | -0.054% | 10.3% | 2517 |
| CTRN@2005-05-18 | CTRN | -0.054% | 10.3% | 2517 |
| VG@2006-05-24 | VG | -0.053% | 10.1% | 1490 |
| RUBI@2014-04-02 | MGNI | -0.053% | 10.0% | 944 |
| AAOI@2013-09-26 | AAOI | -0.051% | 9.7% | 1553 |
| PI@2016-07-21 | PI | -0.051% | 9.7% | 1113 |
| ITMN@2004-01-02 |  | -0.051% | 9.7% | 691 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00240 | 170.8% | -0.4100% | 7.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00112 | 230.9% | -0.2584% | 4.9% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00313 | 79.9% | -0.2505% | 4.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00307 | 69.2% | -0.2121% | 4.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00144 | 146.0% | -0.2103% | 4.0% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | -0.00329 | 63.2% | -0.2082% | 3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00106 | 171.6% | -0.1823% | 3.5% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00247 | 72.5% | -0.1794% | 3.4% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00278 | -64.1% | 0.1784% | -3.4% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00273 | 61.9% | -0.1693% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.50

- Top 1% of name-days: 408% of the gross P&L (20% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe -0.62 (return a year -0.84% against -0.70%).
- Against the market: long side 0.09% a year (Sharpe 0.14), short side -0.84% (Sharpe -0.61; positive = its names lagged the market); long share -11%. Raw: long 7.96%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | -0.19% | -0.20 | 0.34 |
| mid | 82% | -0.57% | -0.62 | 0.33 |
| high | -9% | 0.06% | 0.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.070% | 9.9% | 547 |
| TSLA@2010-06-29 | TSLA | -0.068% | 9.7% | 2517 |
| VG@2006-05-24 | VG | -0.063% | 9.0% | 1490 |
| RUBI@2014-04-02 | MGNI | -0.062% | 8.8% | 944 |
| SAM@2004-01-02 | SAM | -0.061% | 8.7% | 2517 |
| MU@2004-01-02 | MU | -0.058% | 8.3% | 2517 |
| PI@2016-07-21 | PI | -0.056% | 8.0% | 1113 |
| DY@2004-01-02 | DY | -0.055% | 7.8% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.054% | -7.6% | 442 |
| PBYI@2012-10-19 | PBYI | -0.054% | 7.6% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00318 | 146.0% | -0.4649% | 6.6% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00330 | 79.9% | -0.2641% | 3.8% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00319 | -75.9% | 0.2422% | -3.4% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00326 | -73.9% | 0.2406% | -3.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00318 | 72.5% | -0.2305% | 3.3% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00322 | -68.0% | 0.2190% | -3.1% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00314 | 69.2% | -0.2168% | 3.1% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00366 | 59.0% | -0.2161% | 3.1% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00271 | 76.2% | -0.2064% | 2.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00233 | 87.0% | -0.2027% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.21 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **63,380**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
