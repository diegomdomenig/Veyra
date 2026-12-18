# r2_fq2_cbop_true__cfwc_vs

__cfwc sized by inverse volatility.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.15 / 1.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.28 / 1.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 11% / 19% |
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 2.67 |
| IC t-stat (Newey-West, 10 lags) | 7.92 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 7.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.35 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.73 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 0.52 |
| residual Sharpe after momentum and reversal | 1.15 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 0.63 |
| rank IC x 100 | 0.74 | 0.91 |
| IC t-stat | 7.92 | 6.56 |
| P&L t-stat, gross, unsmoothed | 3.35 | 1.49 |
| Sharpe, gross, best-net half-life | 1.14 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 | 0.28 |
| best-net half-life | 0 | 0 |
| style R² | 0.22 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **1.15** | 0.07 | -0.03 | 0.05 |
| unsmoothed (h0) | 1.14 | 1.15 | 0.07 | -0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.22 | 0.08 | -0.00 | -0.13 | 0.18 | 0.09 | 0.08 | 0.14 | -0.05 | -0.17 | 0.25 | -0.10 | 0.02 | 0.22 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.73 | 1.14 | 1.15% | 0.39% | 3.1% |
| 2 | 0.67 | 1.06 | 1.05% | 0.36% | 2.8% |
| 5 | 0.65 | 1.03 | 1.01% | 0.35% | 2.7% |
| 10 | 0.61 | 0.99 | 0.95% | 0.34% | 2.7% |
| 20 | 0.58 | 0.95 | 0.89% | 0.33% | 2.6% |
| 40 | 0.56 | 0.94 | 0.85% | 0.32% | 2.6% |
| 60 | 0.55 | 0.93 | 0.83% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.72 | 0.70 | 0.69 | 0.68 | 0.68 | 0.68 | 0.67 | 0.67 | 0.66 | 0.66 | 0.65 | 0.65 | 0.64 | 0.64 | 0.65 | 0.64 | 0.64 | 0.64 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | -1.23 | -1.69 | -1.23 | -1.69 | -1.23 | -1.69 |
| 2013 | 0.17 | 0.03 | -0.53 | 0.03 | -0.53 | 0.03 | -0.53 |
| 2014 | 0.95 | 0.83 | 0.36 | 0.83 | 0.36 | 0.83 | 0.36 |
| 2015 | 0.75 | 1.89 | 1.41 | 1.89 | 1.41 | 1.89 | 1.41 |
| 2016 | 0.43 | 1.11 | 0.64 | 1.11 | 0.64 | 1.11 | 0.64 |
| 2017 | 0.87 | 1.00 | 0.48 | 1.00 | 0.48 | 1.00 | 0.48 |
| 2018 | 1.42 | 3.43 | 3.02 | 3.43 | 3.02 | 3.43 | 3.02 |
| 2019 | 0.28 | -0.72 | -1.19 | -0.72 | -1.19 | -0.72 | -1.19 |
| 2020 | 0.27 | 0.29 | -0.05 | 0.29 | -0.05 | 0.29 | -0.05 |
| 2021 | 1.88 | 3.73 | 3.43 | 3.73 | 3.43 | 3.73 | 3.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: -19% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 1.97% against 1.79%).
- Against the market: long side 1.30% a year (Sharpe 0.77), short side 0.48% (Sharpe 0.31; positive = its names lagged the market); long share 73%. Raw: long 9.17%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.59% | 0.70 | 0.29 |
| mid | 37% | 0.66% | 0.78 | 0.33 |
| high | 31% | 0.55% | 0.66 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | 0.073% | 4.1% | 2477 |
| MED@2004-01-02 | MED | 0.060% | 3.3% | 2465 |
| ALNY@2004-05-28 | ALNY | -0.058% | -3.2% | 2517 |
| STMP@2004-01-02 |  | 0.056% | 3.1% | 2424 |
| IDXX@2004-01-02 | IDXX | 0.054% | 3.0% | 2517 |
| CHH@2004-01-02 | CHH | 0.051% | 2.9% | 2476 |
| CORE@2005-12-02 |  | 0.050% | 2.8% | 2407 |
| MANH@2004-01-02 | MANH | 0.049% | 2.8% | 2480 |
| MASI@2007-08-08 | MASI | 0.049% | 2.7% | 2517 |
| SRV@2004-01-02 | SCI | -0.048% | -2.7% | 2487 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1563% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00118 | 130.4% | 0.1539% | 0.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00158 | -89.9% | 0.1420% | 0.8% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00083 | 168.1% | -0.1393% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00105 | 130.0% | -0.1363% | -0.8% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00167 | 80.4% | -0.1338% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00108 | 112.4% | -0.1216% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1206% | -0.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00123 | 97.6% | -0.1197% | -0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00107 | 110.5% | -0.1186% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.82 | 0.67 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **6,106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
