# r2_nw3_bad_news_drift_asymmetry__ctrl_1530_neg_all

[1530] control for __1530_neg: the negative leg on every name with z1530[t] <= -1, against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.12 / 1.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 14% / -6% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 36% |
| event IC (scored names only), mean / t-stat | 0.0030 / 3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.69 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / -0.18% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.37 |
| residual Sharpe after momentum and reversal | 1.12 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.36 |
| rank IC x 100 | 0.13 | -0.03 |
| IC t-stat | 1.52 | -0.32 |
| P&L t-stat, gross, unsmoothed | 1.08 | 1.31 |
| Sharpe, gross, best-net half-life | -0.02 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **1.12** | -0.00 | -0.36 | 0.42 |
| unsmoothed (h0) | 0.34 | 1.12 | -0.00 | -0.36 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.31 | -0.03 | 0.03 | -0.00 | -0.17 | 0.56 | 0.24 | 0.16 | 0.21 | -0.22 | -0.32 | -0.20 | -0.26 | 0.07 | 0.49 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.69 | 0.34 | -3.49% | 3.94% | 31.3% |
| 2 | -1.56 | -0.18 | -3.15% | 2.53% | 20.1% |
| 5 | -1.45 | -0.35 | -2.86% | 1.92% | 15.2% |
| 10 | -1.25 | -0.40 | -2.51% | 1.46% | 11.6% |
| 20 | -0.98 | -0.33 | -2.05% | 1.11% | 8.8% |
| 40 | -0.64 | -0.14 | -1.43% | 0.86% | 6.8% |
| 60 | -0.45 | -0.02 | -1.04% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.09 | 0.02 | 0.02 | 0.02 | 0.07 | 0.11 | 0.08 | 0.05 | 0.03 | -0.01 | -0.07 | -0.03 | 0.01 | -0.02 | -0.00 | -0.02 | -0.01 | -0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.40 | -1.82 | 1.40 | -1.82 | -0.76 | -1.31 |
| 2013 | 0.53 | 3.65 | -0.08 | 3.65 | -0.08 | 1.67 | 1.10 |
| 2014 | 0.79 | 2.82 | 0.41 | 2.82 | 0.41 | 1.44 | 1.00 |
| 2015 | 0.38 | 1.23 | -1.14 | 1.23 | -1.14 | 1.81 | 1.48 |
| 2016 | 0.16 | -0.25 | -2.69 | -0.25 | -2.69 | -1.91 | -2.42 |
| 2017 | -0.05 | 0.94 | -2.27 | 0.94 | -2.27 | 0.31 | -0.23 |
| 2018 | -0.34 | -1.73 | -4.68 | -1.73 | -4.68 | -0.36 | -0.92 |
| 2019 | -0.19 | 0.04 | -2.58 | 0.04 | -2.58 | -1.19 | -1.69 |
| 2020 | -0.06 | -0.71 | -1.72 | -0.71 | -1.72 | -1.08 | -1.40 |
| 2021 | -0.13 | -0.43 | -2.31 | -0.43 | -2.31 | -0.09 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: -38% of the gross P&L (14% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.72% against 0.71%).
- Against the market: long side -0.17% a year (Sharpe -0.18), short side 0.91% (Sharpe 0.70; positive = its names lagged the market); long share -23%. Raw: long 7.67%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.26% | 0.28 | 0.34 |
| mid | -13% | -0.10% | -0.09 | 0.34 |
| high | 77% | 0.55% | 0.62 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.046% | 6.6% | 2014 |
| RCII@2004-01-02 | RCII | -0.040% | -5.7% | 2517 |
| WVE@2015-11-11 | WVE | 0.038% | 5.4% | 632 |
| ALLK@2018-07-19 | ALLK | -0.032% | -4.5% | 610 |
| NPTN@2011-02-02 | NPTN | 0.030% | 4.3% | 1261 |
| GCO@2004-01-02 | GCO | -0.030% | -4.3% | 2517 |
| PCR@2004-01-02 | TPC | -0.029% | -4.1% | 2517 |
| ARCT@2017-11-16 | ARCT | -0.029% | -4.1% | 357 |
| GME@2004-01-02 | GME | 0.029% | 4.1% | 2285 |
| FLGT@2016-09-29 | FLGT | -0.028% | -4.0% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00214 | 96.0% | -0.2056% | -2.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00182 | 108.0% | -0.1962% | -2.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00210 | -87.3% | 0.1833% | 2.6% | yes |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00239 | -60.9% | 0.1457% | 2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00050 | 281.1% | 0.1405% | 2.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00187 | 74.1% | -0.1387% | -2.0% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00219 | -62.8% | 0.1373% | 1.9% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00198 | 69.2% | -0.1368% | -1.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00141 | 92.6% | -0.1303% | -1.8% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | -0.00262 | -49.6% | 0.1301% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.09 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **33,994**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
