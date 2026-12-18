# r2_fq2_cbop_true__cfwc_vs

__cfwc sized by inverse volatility.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.14 / 1.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.27 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 11% / 19% |
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 2.67 |
| IC t-stat (Newey-West, 10 lags) | 7.90 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 7.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.32 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.72 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 1.13% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.13 | 0.51 |
| residual Sharpe after momentum and reversal | 1.14 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.27 | 0.63 |
| rank IC x 100 | 0.74 | 0.91 |
| IC t-stat | 7.90 | 6.55 |
| P&L t-stat, gross, unsmoothed | 3.32 | 1.48 |
| Sharpe, gross, best-net half-life | 1.13 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 | 0.27 |
| best-net half-life | 0 | 0 |
| style R² | 0.22 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.13 | **1.14** | 0.07 | -0.03 | 0.05 |
| unsmoothed (h0) | 1.13 | 1.14 | 0.07 | -0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | -0.22 | 0.08 | -0.00 | -0.13 | 0.18 | 0.09 | 0.08 | 0.14 | -0.05 | -0.17 | 0.25 | -0.10 | 0.02 | 0.22 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.72 | 1.13 | 1.13% | 0.39% | 3.1% |
| 2 | 0.66 | 1.05 | 1.03% | 0.36% | 2.8% |
| 5 | 0.64 | 1.02 | 0.99% | 0.35% | 2.7% |
| 10 | 0.60 | 0.98 | 0.94% | 0.34% | 2.7% |
| 20 | 0.57 | 0.95 | 0.87% | 0.33% | 2.6% |
| 40 | 0.56 | 0.94 | 0.85% | 0.32% | 2.6% |
| 60 | 0.55 | 0.93 | 0.83% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.72 | 0.70 | 0.69 | 0.68 | 0.67 | 0.68 | 0.67 | 0.67 | 0.66 | 0.65 | 0.64 | 0.64 | 0.64 | 0.64 | 0.65 | 0.64 | 0.64 | 0.63 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | -1.23 | -1.68 | -1.23 | -1.68 | -1.23 | -1.68 |
| 2013 | 0.17 | 0.02 | -0.54 | 0.02 | -0.54 | 0.02 | -0.54 |
| 2014 | 0.94 | 0.79 | 0.31 | 0.79 | 0.31 | 0.79 | 0.31 |
| 2015 | 0.75 | 1.89 | 1.41 | 1.89 | 1.41 | 1.89 | 1.41 |
| 2016 | 0.43 | 1.11 | 0.64 | 1.11 | 0.64 | 1.11 | 0.64 |
| 2017 | 0.86 | 0.96 | 0.44 | 0.96 | 0.44 | 0.96 | 0.44 |
| 2018 | 1.41 | 3.42 | 3.01 | 3.42 | 3.01 | 3.42 | 3.01 |
| 2019 | 0.28 | -0.72 | -1.20 | -0.72 | -1.20 | -0.72 | -1.20 |
| 2020 | 0.27 | 0.30 | -0.04 | 0.30 | -0.04 | 0.30 | -0.04 |
| 2021 | 1.87 | 3.71 | 3.42 | 3.71 | 3.42 | 3.71 | 3.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.13

- Top 1% of name-days: -20% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 1.96% against 1.78%).
- Against the market: long side 1.30% a year (Sharpe 0.76), short side 0.47% (Sharpe 0.31; positive = its names lagged the market); long share 73%. Raw: long 9.16%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.59% | 0.70 | 0.29 |
| mid | 36% | 0.64% | 0.76 | 0.33 |
| high | 31% | 0.55% | 0.65 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | 0.073% | 4.1% | 2477 |
| MED@2004-01-02 | MED | 0.060% | 3.4% | 2465 |
| ALNY@2004-05-28 | ALNY | -0.058% | -3.3% | 2517 |
| STMP@2004-01-02 |  | 0.056% | 3.1% | 2424 |
| IDXX@2004-01-02 | IDXX | 0.054% | 3.0% | 2517 |
| CHH@2004-01-02 | CHH | 0.051% | 2.9% | 2476 |
| CORE@2005-12-02 |  | 0.050% | 2.8% | 2407 |
| MANH@2004-01-02 | MANH | 0.049% | 2.8% | 2480 |
| MASI@2007-08-08 | MASI | 0.049% | 2.8% | 2517 |
| SRV@2004-01-02 | SCI | -0.048% | -2.7% | 2487 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1579% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00118 | 130.4% | 0.1539% | 0.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00157 | -89.9% | 0.1413% | 0.8% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00083 | 168.1% | -0.1394% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00105 | 130.0% | -0.1363% | -0.8% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00166 | 80.4% | -0.1333% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00108 | 112.4% | -0.1215% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1206% | -0.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00123 | 97.6% | -0.1197% | -0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00107 | 110.5% | -0.1186% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.82 | 0.66 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **53,818**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
