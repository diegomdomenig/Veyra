# r2_fc32_cash_confirmation__gap2

The main where the 10-Q came 2 or more business days after the release (the cash flow is new at the 10-Q); other names neutral.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.04 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -265% / 12% / 68% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.61 |
| IC t-stat (Newey-West, 10 lags) | 5.14 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0059 / 5.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / -0.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | -0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | -0.01 |
| residual Sharpe after momentum and reversal | -0.04 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.00 |
| rank IC x 100 | 0.29 | 0.32 |
| IC t-stat | 5.14 | 5.07 |
| P&L t-stat, gross, unsmoothed | 0.64 | -0.04 |
| Sharpe, gross, best-net half-life | 0.08 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.32 |
| best-net half-life | 40 | 20 |
| style R² | 0.39 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **-0.04** | 0.27 | -0.00 | 0.38 |
| unsmoothed (h0) | 0.19 | -0.04 | 0.27 | -0.00 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.15 | -0.02 | 0.02 | -0.01 | -0.09 | 0.54 | -0.02 | 0.19 | 0.17 | -0.21 | -0.21 | -0.00 | -0.15 | 0.26 | 0.39 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.19 | -0.99% | 1.12% | 8.9% |
| 2 | -0.42 | 0.10 | -0.80% | 0.74% | 5.9% |
| 5 | -0.38 | 0.06 | -0.71% | 0.57% | 4.5% |
| 10 | -0.33 | 0.06 | -0.62% | 0.47% | 3.8% |
| 20 | -0.26 | 0.09 | -0.48% | 0.40% | 3.2% |
| 40 | -0.24 | 0.08 | -0.44% | 0.34% | 2.7% |
| 60 | -0.25 | 0.07 | -0.45% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.27 | 0.26 | 0.26 | 0.25 | 0.22 | 0.23 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.21 | 0.22 | 0.21 | 0.21 | 0.21 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.09 | -0.64 | 0.09 | -0.64 | 0.59 | 0.25 |
| 2013 | 0.16 | -1.68 | -2.82 | -1.68 | -2.82 | -0.97 | -1.49 |
| 2014 | 0.42 | 1.03 | -0.03 | 1.03 | -0.03 | 0.56 | 0.07 |
| 2015 | 0.82 | 1.89 | 1.09 | 1.89 | 1.09 | 1.32 | 0.97 |
| 2016 | 0.30 | 0.19 | -0.58 | 0.19 | -0.58 | -0.59 | -0.92 |
| 2017 | 0.60 | 1.51 | 0.70 | 1.51 | 0.70 | 1.43 | 1.10 |
| 2018 | 0.08 | -1.02 | -1.82 | -1.02 | -1.82 | -0.88 | -1.23 |
| 2019 | -0.14 | -1.07 | -2.01 | -1.07 | -2.01 | -2.84 | -3.30 |
| 2020 | 0.09 | -0.68 | -1.08 | -0.68 | -1.08 | -0.72 | -0.94 |
| 2021 | 0.45 | 2.26 | 1.50 | 2.26 | 1.50 | 2.60 | 2.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: -265% of the gross P&L (12% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.36% against 0.38%).
- Against the market: long side 0.99% a year (Sharpe 0.56), short side -0.61% (Sharpe -0.33; positive = its names lagged the market); long share 260%. Raw: long 8.85%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.27% | 0.29 | 0.28 |
| mid | -29% | -0.11% | -0.10 | 0.31 |
| high | 57% | 0.21% | 0.18 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.102% | 27.0% | 2284 |
| ABFS@2004-01-02 | ARCB | 0.069% | 18.3% | 1979 |
| SFIX@2017-11-17 | SFIX | -0.058% | -15.4% | 102 |
| AA@2016-11-01 | AA | 0.051% | 13.4% | 725 |
| IMGN@2004-01-02 | IMGN | 0.050% | 13.1% | 893 |
| GPS@2004-01-02 | GPS | -0.049% | -13.1% | 2068 |
| CRM@2004-06-23 | CRM | -0.049% | -12.9% | 1876 |
| CDT@2004-01-02 | BDC | 0.048% | 12.8% | 1958 |
| LRCX@2004-01-02 | LRCX | 0.048% | 12.8% | 2042 |
| LSCC@2004-01-02 | LSCC | 0.046% | 12.3% | 1570 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01454 | 18.5% | -0.2697% | -7.2% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00352 | 69.6% | 0.2455% | 6.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00183 | 114.4% | -0.2095% | -5.6% |  |
| 2012-02-23 | DDS@2004-01-02 | DDS | 0.01877 | 10.8% | 0.2024% | 5.4% |  |
| 2018-08-02 | WIFI@2011-05-04 | WIFI | 0.00448 | 41.5% | 0.1860% | 4.9% |  |
| 2012-10-17 | CYMI@2004-01-02 | CYMI | -0.00364 | 49.4% | -0.1800% | -4.8% |  |
| 2014-02-18 | FRX@2004-01-02 | FRX | 0.00654 | 27.5% | 0.1799% | 4.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00192 | -92.8% | 0.1780% | 4.7% | yes |
| 2012-07-26 | AKAM@2004-01-02 | AKAM | -0.00739 | 24.0% | -0.1776% | -4.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00212 | 83.0% | -0.1763% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.23 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **77,786**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
