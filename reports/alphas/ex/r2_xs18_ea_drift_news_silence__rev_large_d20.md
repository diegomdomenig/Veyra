# r2_xs18_ea_drift_news_silence__rev_large_d20

As __rev_large, decayed over 20 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.77** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.67 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.80 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 15% / 31% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 3.03 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 2.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.53 |
| annual return, net of 5 bps | 1.63% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.98% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.57 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.14 |
| residual Sharpe after momentum and reversal | 0.67 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.57 |
| rank IC x 100 | 0.15 | 0.14 |
| IC t-stat | 3.03 | 2.66 |
| P&L t-stat, gross, unsmoothed | -0.72 | -0.48 |
| Sharpe, gross, best-net half-life | 0.77 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.77 | **0.67** | 0.44 | 0.03 | 0.49 |
| unsmoothed (h0) | -0.22 | -0.41 | 0.40 | -0.02 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | 0.25 | 0.02 | -0.04 | 0.09 | 0.63 | -0.05 | 0.50 | 0.04 | -0.43 | -0.41 | -0.33 | -0.35 | 0.49 | 0.65 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.30 | -0.22 | -5.39% | 4.25% | 33.8% |
| 2 | -0.62 | 0.10 | -2.32% | 2.47% | 19.6% |
| 5 | -0.04 | 0.51 | -0.12% | 1.47% | 11.7% |
| 10 | 0.27 | 0.66 | 0.78% | 0.88% | 7.0% |
| 20 | 0.43 | 0.71 | 1.24% | 0.56% | 4.5% |
| 40 | 0.54 | 0.76 | 1.55% | 0.40% | 3.2% |
| 60 | 0.57 | 0.77 | 1.63% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.17 | 0.14 | 0.17 | 0.13 | 0.16 | 0.16 | 0.18 | 0.17 | 0.17 | 0.17 | 0.16 | 0.14 | 0.15 | 0.16 | 0.19 | 0.17 | 0.16 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.73 | 0.42 | -0.00 | -1.21 | 0.73 | 0.42 |
| 2013 | -0.11 | -0.94 | -1.31 | -0.81 | -2.14 | -0.94 | -1.31 |
| 2014 | 0.17 | 1.11 | 0.78 | 0.33 | -1.00 | 1.11 | 0.78 |
| 2015 | 0.23 | 1.52 | 1.28 | 0.42 | -0.83 | 1.52 | 1.28 |
| 2016 | 0.13 | -1.17 | -1.39 | -2.78 | -4.01 | -1.17 | -1.39 |
| 2017 | 0.33 | 2.60 | 2.34 | 0.25 | -0.88 | 2.60 | 2.34 |
| 2018 | 0.22 | 2.59 | 2.35 | 2.39 | 0.96 | 2.59 | 2.35 |
| 2019 | 0.14 | 0.01 | -0.21 | -0.96 | -2.12 | 0.01 | -0.21 |
| 2020 | 0.03 | 0.72 | 0.59 | -0.30 | -1.03 | 0.72 | 0.59 |
| 2021 | 0.31 | 0.97 | 0.81 | -0.40 | -1.25 | 0.97 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.77

- Top 1% of name-days: 3% of the gross P&L (15% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.29% against 2.23%).
- Against the market: long side 1.98% a year (Sharpe 0.61), short side 0.25% (Sharpe 0.12; positive = its names lagged the market); long share 89%. Raw: long 9.85%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.06 | 0.03 |
| mid | 39% | 0.86% | 0.81 | 0.32 |
| high | 61% | 1.36% | 0.59 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTNT@2009-11-18 | FTNT | 0.158% | 7.1% | 2372 |
| PANW@2012-07-20 | PANW | 0.119% | 5.3% | 2036 |
| NOW@2012-06-29 | NOW | 0.110% | 4.9% | 2118 |
| HUBS@2014-10-09 | HUBS | 0.110% | 4.9% | 975 |
| EPAM@2012-02-08 | EPAM | 0.102% | 4.6% | 1674 |
| CRM@2004-06-23 | CRM | 0.096% | 4.3% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.088% | 3.9% | 1784 |
| CSC@2004-01-02 |  | -0.079% | -3.5% | 1340 |
| ZS@2018-03-16 | ZS | -0.077% | -3.4% | 651 |
| ANET@2014-06-06 | ANET | 0.074% | 3.3% | 1610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.01363 | 68.6% | -0.9354% | -4.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00473 | 98.0% | 0.4632% | 2.1% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.01292 | -32.6% | 0.4216% | 1.9% |  |
| 2021-06-03 | KOSS@2004-01-02 | KOSS | -0.01370 | -24.3% | 0.3327% | 1.5% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00743 | -42.9% | -0.3188% | -1.4% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.01076 | 28.0% | -0.3015% | -1.4% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00738 | 38.8% | 0.2862% | 1.3% |  |
| 2021-05-25 | KOSS@2004-01-02 | KOSS | -0.01151 | 22.9% | -0.2634% | -1.2% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.00929 | 28.1% | -0.2608% | -1.2% |  |
| 2017-12-05 | TACX@2004-01-27 | HMNY | -0.01110 | -21.0% | 0.2334% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 210% of the gross P&L (26% of the absolute contributions); top 10 names: 129%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.75% against -0.89%).
- Against the market: long side -1.51% a year (Sharpe -0.32), short side 0.61% (Sharpe 0.17; positive = its names lagged the market); long share 168%. Raw: long 6.19%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | -0.35% | -0.67 | 0.02 |
| mid | -54% | 0.48% | 0.24 | 0.28 |
| high | 115% | -1.03% | -0.28 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.401% | 44.9% | 754 |
| ORCL@2004-01-02 | ORCL | -0.392% | 43.9% | 764 |
| ADBE@2004-01-02 | ADBE | 0.383% | -42.9% | 764 |
| LULU@2007-07-30 | LULU | 0.351% | -39.3% | 729 |
| STZ@2004-01-02 | STZ | -0.339% | 38.0% | 730 |
| HQY@2014-07-31 | HQY | -0.312% | 35.0% | 320 |
| SMAR@2018-04-27 | SMAR | 0.265% | -29.6% | 217 |
| SPLS@2004-01-02 |  | -0.254% | 28.4% | 460 |
| ZS@2018-03-16 | ZS | -0.232% | 26.0% | 219 |
| FCEL@2004-01-02 | FCEL | -0.224% | 25.1% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-17 | GE@2004-01-02 | GE | -0.16776 | 9.6% | -1.6131% | 18.1% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.07397 | 21.2% | -1.5697% | 17.6% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | 0.07789 | -15.2% | -1.1822% | 13.3% |  |
| 2021-01-26 | FCEL@2004-01-02 | FCEL | -0.05318 | 19.9% | -1.0577% | 11.9% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.02973 | -32.6% | 0.9703% | -10.9% |  |
| 2020-04-06 | SMAR@2018-04-27 | SMAR | 0.06603 | 13.0% | 0.8580% | -9.6% |  |
| 2016-01-13 | AYI@2004-01-02 | AYI | 0.18560 | -4.6% | -0.8467% | 9.5% |  |
| 2016-01-25 | AYI@2004-01-02 | AYI | 0.22653 | -3.6% | -0.8161% | 9.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.01156 | 68.6% | -0.7934% | 8.9% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.01093 | 71.9% | -0.7859% | 8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.21 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **28,184**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
