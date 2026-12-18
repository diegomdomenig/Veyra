# r2_ps55_rev_gate_illiq_shock__1530_iprev_k5

__1530_gate_iprev with k = 5.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.16** |
| Sharpe, gross, unsmoothed | 2.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.27 / 2.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.22 / 2.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 2.66 |
| IC t-stat (Newey-West, 10 lags) | 8.20 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 8.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 7.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.90 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 10.3% |
| cost-model cost a year | 3.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.16 | 2.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.16 | 2.06 |
| residual Sharpe after momentum and reversal | 2.27 | 2.18 |
| Sharpe, gross, returns clipped at ±30% | 2.22 | 2.09 |
| rank IC x 100 | 0.41 | 0.42 |
| IC t-stat | 8.20 | 7.57 |
| P&L t-stat, gross, unsmoothed | 7.01 | 6.58 |
| Sharpe, gross, best-net half-life | 0.83 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.16 | **2.27** | -0.00 | -0.03 | 0.01 |
| unsmoothed (h0) | 2.16 | 2.27 | -0.00 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.11 | 0.14 | -0.05 | 0.00 | -0.02 | 0.30 | 0.11 | 0.03 | 0.17 | -0.10 | -0.11 | -0.09 | -0.09 | 0.05 | 0.15 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.90 | 2.16 | -7.53% | 9.63% | 76.5% |
| 2 | -3.38 | 1.56 | -3.92% | 5.47% | 43.4% |
| 5 | -2.20 | 1.15 | -2.64% | 3.77% | 29.9% |
| 10 | -1.48 | 0.93 | -1.86% | 2.77% | 22.0% |
| 20 | -0.84 | 0.85 | -1.14% | 2.03% | 16.1% |
| 40 | -0.32 | 0.85 | -0.48% | 1.51% | 12.0% |
| 60 | -0.12 | 0.83 | -0.19% | 1.29% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.20 | 0.13 | 0.05 | -0.00 | -0.02 | -0.03 | -0.05 | -0.06 | -0.11 | -0.04 | -0.01 | -0.04 | 0.01 | 0.02 | 0.05 | 0.02 | 0.06 | 0.05 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 3.45 | -7.50 | 3.45 | -7.50 | 0.51 | -0.29 |
| 2013 | 0.64 | 3.20 | -8.40 | 3.20 | -8.40 | 0.56 | -0.81 |
| 2014 | 0.52 | 3.13 | -7.86 | 3.13 | -7.86 | 1.63 | 0.85 |
| 2015 | 0.31 | 1.19 | -8.36 | 1.19 | -8.36 | -0.17 | -1.25 |
| 2016 | 0.36 | 1.41 | -7.32 | 1.41 | -7.32 | 2.23 | 1.09 |
| 2017 | 0.33 | 2.53 | -9.83 | 2.53 | -9.83 | 0.68 | -0.51 |
| 2018 | 0.37 | 2.84 | -7.71 | 2.84 | -7.71 | 1.95 | 0.86 |
| 2019 | 0.26 | 1.47 | -8.38 | 1.47 | -8.38 | -0.29 | -1.39 |
| 2020 | 0.49 | 2.29 | -3.51 | 2.29 | -3.51 | 0.35 | -0.41 |
| 2021 | 0.22 | 1.50 | -5.97 | 1.50 | -5.97 | 1.03 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.16

- Top 1% of name-days: 34% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 2.22 (return a year 2.33% against 2.35%).
- Against the market: long side 1.25% a year (Sharpe 1.84), short side 1.10% (Sharpe 1.74; positive = its names lagged the market); long share 53%. Raw: long 9.13%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.23% | 1.77 | 0.33 |
| mid | 24% | 0.56% | 0.82 | 0.34 |
| high | 24% | 0.56% | 0.93 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.038% | 1.6% | 1319 |
| ICPT@2012-10-11 | ICPT | 0.032% | 1.4% | 2009 |
| BCEI@2011-12-15 |  | 0.030% | 1.3% | 1570 |
| SGMS@2004-01-02 | SGMS | 0.029% | 1.2% | 2517 |
| VECO@2004-01-02 | VECO | -0.029% | -1.2% | 2517 |
| SIG@2004-11-16 | SIG | -0.029% | -1.2% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.027% | -1.2% | 1595 |
| OLG@2004-01-02 | BRS | -0.027% | -1.2% | 1742 |
| ZONA@2004-01-02 | RPRX | 0.026% | 1.1% | 674 |
| ARIA@2004-01-02 |  | 0.023% | 1.0% | 1249 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00097 | 281.1% | 0.2734% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1774% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00117 | 124.5% | 0.1456% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1354% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00046 | 295.4% | -0.1351% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00087 | 140.1% | -0.1226% | -0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00061 | 199.7% | 0.1218% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 130.4% | -0.1134% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00088 | 119.6% | 0.1054% | 0.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00107 | 98.0% | -0.1051% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.31 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **60,076**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
