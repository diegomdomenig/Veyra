# r2_fc33_accruals_at_filing__eneg

The main where the same quarter's eps_sue < 0 (bad earnings news; catalogue: slower and longer); other names neutral; no position on sessions with fewer than 50 live names (FC33 d).

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.69 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.73 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 20% / 3% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.38% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.56 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.62 | 0.48 |
| residual Sharpe after momentum and reversal | 0.69 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.55 |
| rank IC x 100 | 0.10 | 0.11 |
| IC t-stat | 1.97 | 2.02 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.42 |
| Sharpe, gross, best-net half-life | 0.52 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.72 | **0.69** | -0.03 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.62 | 0.58 | -0.02 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | -0.06 | -0.02 | -0.00 | 0.00 | -0.07 | -0.01 | -0.17 | -0.02 | 0.09 | 0.10 | 0.06 | 0.07 | -0.09 | 0.04 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.62 | -1.04% | 2.87% | 22.8% |
| 2 | -0.17 | 0.49 | -0.50% | 1.81% | 14.4% |
| 5 | 0.12 | 0.72 | 0.32% | 1.33% | 10.6% |
| 10 | -0.07 | 0.43 | -0.16% | 0.91% | 7.2% |
| 20 | 0.01 | 0.41 | 0.02% | 0.56% | 4.5% |
| 40 | 0.16 | 0.52 | 0.32% | 0.45% | 3.6% |
| 60 | 0.17 | 0.52 | 0.33% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.05 | 0.07 | 0.06 | 0.06 | 0.07 | 0.12 | 0.12 | 0.10 | 0.11 | 0.14 | 0.07 | 0.08 | 0.04 | 0.06 | 0.04 | 0.02 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.53 | 0.00 | 1.11 | 0.22 | 1.47 | 1.20 |
| 2013 | 0.28 | 1.58 | 0.67 | 2.21 | 0.74 | 1.72 | 1.25 |
| 2014 | 0.20 | 0.01 | -0.80 | 1.12 | -0.04 | -0.82 | -1.14 |
| 2015 | 0.17 | 0.35 | -0.42 | -1.16 | -2.25 | -0.33 | -0.78 |
| 2016 | 0.19 | 0.61 | -0.02 | 1.40 | 0.38 | 1.20 | 0.80 |
| 2017 | 0.29 | 2.01 | 1.37 | 1.92 | 1.11 | 1.01 | 0.65 |
| 2018 | 0.08 | 1.98 | 1.55 | 0.63 | -0.19 | 1.50 | 1.13 |
| 2019 | -0.05 | 1.34 | 0.63 | 0.29 | -0.83 | 1.47 | 1.08 |
| 2020 | -0.24 | -1.62 | -2.08 | -0.25 | -1.06 | -2.30 | -2.61 |
| 2021 | 0.06 | 1.34 | 0.85 | -0.14 | -0.87 | 1.42 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.72

- Top 1% of name-days: 49% of the gross P&L (20% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.77% against 1.87%).
- Against the market: long side 0.87% a year (Sharpe 0.34), short side 0.99% (Sharpe 0.41; positive = its names lagged the market); long share 47%. Raw: long 7.63%, short -5.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.78% | 0.47 | 0.28 |
| mid | 28% | 0.52% | 0.33 | 0.27 |
| high | 30% | 0.57% | 0.36 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RHAT@2004-01-02 | RHT | 0.201% | 10.8% | 430 |
| STRP@2013-08-01 | STRP | 0.193% | 10.3% | 284 |
| ASPS@2009-08-10 | ASPS | 0.155% | 8.3% | 968 |
| CEMP@2012-02-03 | CEMP | -0.108% | -5.8% | 214 |
| FSLR@2006-11-17 | FSLR | -0.099% | -5.3% | 1108 |
| SIG@2004-11-16 | SIG | -0.099% | -5.3% | 421 |
| EDMC@2009-10-02 | EDMC | -0.095% | -5.1% | 61 |
| OCGN@2019-09-30 | OCGN | 0.089% | 4.8% | 24 |
| AMBA@2012-10-10 | AMBA | -0.088% | -4.7% | 545 |
| SPLK@2012-04-19 | SPLK | -0.086% | -4.6% | 629 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.04434 | 45.4% | 2.0123% | 10.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00814 | 151.2% | 1.2315% | 6.6% |  |
| 2019-10-28 | ASPS@2009-08-10 | ASPS | -0.09502 | -7.5% | 0.7104% | 3.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.01016 | -61.9% | -0.6292% | -3.4% |  |
| 2019-10-29 | ASPS@2009-08-10 | ASPS | -0.05881 | -10.4% | 0.6138% | 3.3% |  |
| 2018-02-09 | WGOV@2004-01-02 | WWD | -0.04461 | -13.6% | 0.6084% | 3.3% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.01394 | 42.9% | 0.5982% | 3.2% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00945 | 61.9% | -0.5848% | -3.1% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.01854 | 30.3% | 0.5614% | 3.0% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | -0.01376 | 40.2% | -0.5530% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: 72% of the gross P&L (20% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.81% against 2.01%).
- Against the market: long side 0.47% a year (Sharpe 0.15), short side 1.51% (Sharpe 0.53; positive = its names lagged the market); long share 24%. Raw: long 6.10%, short -4.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.05% | 0.47 | 0.23 |
| mid | -1% | -0.02% | -0.01 | 0.22 |
| high | 49% | 0.98% | 0.51 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| THLD@2005-02-04 | MTEM | 0.268% | 13.4% | 78 |
| CONN@2004-01-02 | CONN | 0.232% | 11.6% | 141 |
| STRP@2013-08-01 | STRP | 0.214% | 10.7% | 84 |
| RHAT@2004-01-02 | RHT | 0.201% | 10.0% | 45 |
| NAV@2004-01-02 | NAV | -0.157% | -7.8% | 195 |
| FSLR@2006-11-17 | FSLR | -0.151% | -7.5% | 379 |
| EXPR@2010-05-13 | EXPR | -0.147% | -7.3% | 192 |
| NVTL@2004-01-02 | INSG | 0.144% | 7.2% | 80 |
| ADXS@2013-10-17 | ADXS | -0.142% | -7.1% | 95 |
| URBN@2004-01-02 | URBN | -0.118% | -5.9% | 234 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.01360 | 151.2% | 2.0565% | 10.3% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.04434 | 45.4% | 2.0123% | 10.0% |  |
| 2021-04-07 | FIXX@2018-03-28 | FIXX | 0.04955 | -22.8% | -1.1295% | -5.6% |  |
| 2021-04-05 | THLD@2005-02-04 | MTEM | -0.04645 | -23.6% | 1.0942% | 5.5% |  |
| 2014-04-07 | VOCS@2005-12-07 | VOCS | -0.02078 | 47.1% | -0.9792% | -4.9% |  |
| 2017-04-26 | CONN@2004-01-02 | CONN | 0.05087 | 18.2% | 0.9280% | 4.6% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.02327 | 38.4% | 0.8930% | 4.5% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | 0.02318 | 32.9% | 0.7623% | 3.8% |  |
| 2018-12-26 | DLTH@2015-11-20 | DLTH | 0.07084 | 10.5% | 0.7472% | 3.7% |  |
| 2013-09-17 | ARO@2004-01-02 | ARO | 0.04059 | 18.1% | 0.7355% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.03 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **80,502**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
