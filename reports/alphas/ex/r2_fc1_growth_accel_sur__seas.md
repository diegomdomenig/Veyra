# r2_fc1_growth_accel_sur__seas

Revenue against a two-year seasonal norm: ln(rev / rev[1]) minus the mean of the same fiscal quarter's sequential change 1 and 2 years earlier, standardised by its previous 7 values; held 60 sessions from the release (FC1 f, capped).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -152% / 12% / -31% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.48 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.34 |
| residual Sharpe after momentum and reversal | 0.20 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.36 |
| rank IC x 100 | 0.28 | 0.33 |
| IC t-stat | 3.48 | 3.62 |
| P&L t-stat, gross, unsmoothed | 0.98 | 1.00 |
| Sharpe, gross, best-net half-life | 0.31 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.20** | 0.16 | -0.02 | 0.23 |
| unsmoothed (h0) | 0.31 | 0.20 | 0.16 | -0.02 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.13 | 0.07 | 0.01 | -0.01 | -0.03 | 0.59 | -0.05 | 0.18 | 0.15 | -0.19 | -0.21 | -0.15 | -0.08 | 0.27 | 0.42 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.31 | -0.80% | 1.02% | 8.1% |
| 2 | -0.53 | 0.10 | -0.82% | 0.72% | 5.7% |
| 5 | -0.52 | -0.01 | -0.87% | 0.61% | 4.8% |
| 10 | -0.41 | 0.04 | -0.71% | 0.53% | 4.2% |
| 20 | -0.23 | 0.17 | -0.43% | 0.49% | 3.9% |
| 40 | -0.10 | 0.25 | -0.20% | 0.45% | 3.6% |
| 60 | -0.03 | 0.31 | -0.06% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.24 | 0.24 | 0.21 | 0.20 | 0.22 | 0.21 | 0.19 | 0.20 | 0.19 | 0.19 | 0.18 | 0.20 | 0.21 | 0.22 | 0.24 | 0.23 | 0.26 | 0.25 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.55 | -1.34 | -0.55 | -1.34 | 0.35 | -0.14 |
| 2013 | 0.37 | 1.07 | -0.21 | 1.07 | -0.21 | 0.91 | 0.27 |
| 2014 | 0.09 | -0.02 | -1.30 | -0.02 | -1.30 | 2.08 | 1.51 |
| 2015 | 0.42 | 0.99 | 0.15 | 0.99 | 0.15 | 0.76 | 0.45 |
| 2016 | 0.31 | -0.51 | -1.65 | -0.51 | -1.65 | -0.91 | -1.27 |
| 2017 | 0.18 | 1.61 | 0.52 | 1.61 | 0.52 | 2.01 | 1.59 |
| 2018 | 0.40 | 0.56 | -0.52 | 0.56 | -0.52 | -1.90 | -2.32 |
| 2019 | 0.23 | 0.17 | -0.74 | 0.17 | -0.74 | -0.79 | -1.11 |
| 2020 | 0.21 | -0.54 | -1.05 | -0.54 | -1.05 | -0.63 | -0.82 |
| 2021 | 0.80 | 1.89 | 1.05 | 1.89 | 1.05 | 2.70 | 2.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: -152% of the gross P&L (12% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.49% against 0.47%).
- Against the market: long side 0.77% a year (Sharpe 0.58), short side -0.25% (Sharpe -0.20; positive = its names lagged the market); long share 149%. Raw: long 8.61%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.35% | 0.51 | 0.27 |
| mid | 32% | 0.15% | 0.21 | 0.30 |
| high | -6% | -0.03% | -0.03 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADBE@2004-01-02 | ADBE | 0.248% | 52.4% | 2398 |
| WUw@2006-09-20 | WU | -0.143% | -30.2% | 2352 |
| ADSK@2004-01-02 | ADSK | -0.093% | -19.6% | 2367 |
| JCP@2004-01-02 | JCP | -0.065% | -13.7% | 1259 |
| BBBY@2004-01-02 | BBBY | -0.050% | -10.6% | 2264 |
| DHR@2004-01-02 | DHR | -0.045% | -9.4% | 2361 |
| ATRO@2004-01-02 | ATRO | -0.037% | -7.8% | 1749 |
| STRP@2013-08-01 |  | 0.036% | 7.6% | 381 |
| MRO@2004-01-02 | MRO | 0.036% | 7.6% | 2274 |
| JPM@2004-01-02 | JPM | -0.034% | -7.2% | 776 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-10 | ADBE@2004-01-02 | ADBE | 0.43658 | 2.3% | 1.0253% | 21.7% |  |
| 2012-01-18 | ADBE@2004-01-02 | ADBE | 0.40000 | 1.8% | 0.7359% | 15.6% |  |
| 2012-01-18 | ADSK@2004-01-02 | ADSK | -0.10000 | 6.8% | -0.6779% | -14.3% |  |
| 2012-01-18 | WUw@2006-09-20 | WU | -0.40000 | 1.7% | -0.6703% | -14.2% |  |
| 2012-01-03 | ADBE@2004-01-02 | ADBE | 0.43108 | 1.1% | 0.4575% | 9.7% |  |
| 2012-01-17 | WUw@2006-09-20 | WU | -0.25000 | -1.8% | 0.4381% | 9.3% |  |
| 2012-01-04 | ADBE@2004-01-02 | ADBE | 0.42921 | -1.0% | -0.4357% | -9.2% |  |
| 2012-01-10 | ADSK@2004-01-02 | ADSK | -0.09311 | 4.7% | -0.4344% | -9.2% |  |
| 2012-01-13 | OTEX@2004-01-02 | OTEX | -0.13736 | -3.1% | 0.4278% | 9.1% |  |
| 2012-01-19 | ADBE@2004-01-02 | ADBE | 0.32833 | 1.2% | 0.3845% | 8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.26 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **57,416**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
