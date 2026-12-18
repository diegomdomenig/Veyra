# r2_fs78_opinc_reclass_shift__ctrl_om

Control: operating margin (op_income_ttm / revenue_ttm, clipped +-1), whole universe.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.11** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.03 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.04 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 416% / 13% / 86% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.65 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 3.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.43% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.11 | -0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.11 | -0.15 |
| residual Sharpe after momentum and reversal | -0.03 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.06 |
| rank IC x 100 | 0.43 | 0.82 |
| IC t-stat | 3.65 | 3.92 |
| P&L t-stat, gross, unsmoothed | -0.31 | -0.41 |
| Sharpe, gross, best-net half-life | -0.11 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.27 |
| best-net half-life | 0 | 60 |
| style R² | 0.50 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.11 | **-0.03** | -0.14 | 0.01 | 0.07 |
| unsmoothed (h0) | -0.11 | -0.03 | -0.14 | 0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.44 | 0.09 | 0.02 | -0.21 | -0.26 | -0.01 | -0.20 | 0.14 | 0.28 | 0.24 | 0.62 | 0.26 | -0.23 | 0.50 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | -0.11 | -0.88% | 0.38% | 3.0% |
| 2 | -0.40 | -0.16 | -0.93% | 0.31% | 2.5% |
| 5 | -0.43 | -0.20 | -1.00% | 0.29% | 2.3% |
| 10 | -0.45 | -0.22 | -1.05% | 0.28% | 2.2% |
| 20 | -0.46 | -0.23 | -1.06% | 0.28% | 2.2% |
| 40 | -0.45 | -0.22 | -1.02% | 0.28% | 2.2% |
| 60 | -0.44 | -0.21 | -0.99% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.42 | 0.41 | 0.41 | 0.41 | 0.41 | 0.41 | 0.41 | 0.40 | 0.39 | 0.40 | 0.39 | 0.38 | 0.38 | 0.38 | 0.37 | 0.37 | 0.37 | 0.37 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | -0.87 | -1.27 | -0.87 | -1.27 | -0.87 | -1.27 |
| 2013 | 0.17 | -2.00 | -2.41 | -2.00 | -2.41 | -2.00 | -2.41 |
| 2014 | 0.10 | -0.80 | -1.12 | -0.80 | -1.12 | -0.80 | -1.12 |
| 2015 | 0.53 | 0.53 | 0.22 | 0.53 | 0.22 | 0.53 | 0.22 |
| 2016 | 0.57 | 1.21 | 0.91 | 1.21 | 0.91 | 1.21 | 0.91 |
| 2017 | 0.79 | 0.01 | -0.34 | 0.01 | -0.34 | 0.01 | -0.34 |
| 2018 | 0.05 | -0.72 | -1.01 | -0.72 | -1.01 | -0.72 | -1.01 |
| 2019 | 0.29 | -0.10 | -0.40 | -0.10 | -0.40 | -0.10 | -0.40 |
| 2020 | -0.18 | -1.33 | -1.52 | -1.33 | -1.52 | -1.33 | -1.52 |
| 2021 | 1.48 | 1.97 | 1.76 | 1.97 | 1.76 | 1.97 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.11

- Top 1% of name-days: 416% of the gross P&L (13% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.10% against -0.25%).
- Against the market: long side 0.14% a year (Sharpe 0.10), short side -0.43% (Sharpe -0.19; positive = its names lagged the market); long share -46%. Raw: long 8.01%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -152% | 0.38% | 0.33 | 0.31 |
| mid | 67% | -0.17% | -0.15 | 0.35 |
| high | 185% | -0.47% | -0.48 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.079% | 31.4% | 2478 |
| UBNT@2011-10-14 | UI | 0.070% | -27.7% | 2307 |
| WLL@2004-01-02 | WLL | -0.067% | 26.7% | 1778 |
| STMP@2004-01-02 |  | 0.061% | -24.4% | 2424 |
| TTD@2016-09-21 | TTD | 0.059% | -23.2% | 1070 |
| CRM@2004-06-23 | CRM | -0.055% | 22.0% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.052% | 20.7% | 2480 |
| NBIX@2004-01-02 | NBIX | -0.051% | 20.2% | 2338 |
| AMZN@2004-01-02 | AMZN | -0.051% | 20.2% | 2517 |
| NKTR@2004-01-02 | NKTR | -0.050% | 20.0% | 2476 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00251 | 146.0% | 0.3667% | -14.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00120 | 168.1% | -0.2021% | 8.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00216 | 91.1% | 0.1968% | -7.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00127 | 151.2% | -0.1917% | 7.6% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00265 | 62.4% | 0.1652% | -6.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00153 | 97.6% | -0.1495% | 5.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1444% | 5.7% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00241 | 58.5% | 0.1406% | -5.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00162 | 87.0% | -0.1406% | 5.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00124 | 112.2% | -0.1389% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.34 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **39,272**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
