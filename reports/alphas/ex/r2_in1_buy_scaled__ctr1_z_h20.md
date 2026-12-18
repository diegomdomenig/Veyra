# r2_in1_buy_scaled__ctr1_z_h20

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; signed size ln((1 + bps) / (1 + centre)), centre 1 bp, decayed over 20 sessions, z-scored.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.95 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.89 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 150% / 23% / 43% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.70 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0022 / -0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.81 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.81 |
| residual Sharpe after momentum and reversal | 0.95 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.72 |
| rank IC x 100 | 0.42 | -0.01 |
| IC t-stat | 2.70 | -0.08 |
| P&L t-stat, gross, unsmoothed | 2.68 | 2.54 |
| Sharpe, gross, best-net half-life | 0.93 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.93 | **0.95** | 0.09 | -0.05 | 0.05 |
| unsmoothed (h0) | 0.86 | 0.93 | 0.06 | -0.09 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.02 | 0.16 | -0.02 | -0.04 | 0.07 | 0.18 | 0.08 | 0.14 | -0.00 | -0.14 | -0.16 | -0.23 | -0.15 | 0.14 | 0.11 | 0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.86 | -0.22% | 2.24% | 17.7% |
| 2 | -0.00 | 0.71 | -0.01% | 1.54% | 12.2% |
| 5 | 0.04 | 0.66 | 0.10% | 1.16% | 9.2% |
| 10 | 0.19 | 0.72 | 0.38% | 0.86% | 6.8% |
| 20 | 0.40 | 0.84 | 0.79% | 0.61% | 4.9% |
| 40 | 0.54 | 0.91 | 1.04% | 0.45% | 3.6% |
| 60 | 0.59 | 0.93 | 1.12% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.45 | 0.41 | 0.43 | 0.44 | 0.43 | 0.41 | 0.47 | 0.46 | 0.49 | 0.49 | 0.49 | 0.52 | 0.48 | 0.47 | 0.48 | 0.47 | 0.47 | 0.47 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 0.91 | 0.71 | 1.26 | 0.61 | 0.91 | 0.71 |
| 2013 | 0.18 | -0.19 | -0.68 | -0.10 | -1.09 | -0.19 | -0.68 |
| 2014 | 0.94 | 0.47 | -0.01 | 0.75 | -0.51 | 0.47 | -0.01 |
| 2015 | 1.06 | 1.00 | 0.62 | 0.03 | -0.97 | 1.00 | 0.62 |
| 2016 | -0.60 | 1.44 | 1.05 | 0.95 | 0.14 | 1.44 | 1.05 |
| 2017 | 0.29 | 1.63 | 1.23 | 1.42 | 0.31 | 1.63 | 1.23 |
| 2018 | 0.00 | 0.38 | -0.01 | 0.36 | -0.83 | 0.38 | -0.01 |
| 2019 | 0.80 | 2.08 | 1.74 | 1.22 | 0.18 | 2.08 | 1.74 |
| 2020 | 0.12 | 1.57 | 1.26 | 2.15 | 1.34 | 1.57 | 1.26 |
| 2021 | 1.06 | -0.42 | -0.79 | 0.05 | -0.99 | -0.42 | -0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.93

- Top 1% of name-days: 150% of the gross P&L (23% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.46% against 1.76%).
- Against the market: long side 1.23% a year (Sharpe 0.67), short side 0.53% (Sharpe 0.28; positive = its names lagged the market); long share 70%. Raw: long 9.11%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.89% | 0.63 | 0.32 |
| mid | 7% | 0.13% | 0.08 | 0.30 |
| high | 42% | 0.74% | 0.71 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.250% | 14.2% | 2328 |
| OPK@2007-06-13 | OPK | 0.142% | 8.0% | 1321 |
| BLNK@2018-02-14 | BLNK | 0.114% | 6.4% | 336 |
| LC@2014-12-11 | LC | -0.102% | -5.8% | 819 |
| MDCO@2004-01-02 |  | 0.097% | 5.5% | 2034 |
| MNK@2013-07-01 | MNK | 0.097% | 5.5% | 1302 |
| NGM@2019-04-04 | NGM | 0.086% | 4.9% | 442 |
| FAST@2004-01-02 | FAST | -0.084% | -4.7% | 2517 |
| AXK@2004-01-02 | AXDX | 0.083% | 4.7% | 1302 |
| TROX@2012-06-18 | TROX | 0.077% | 4.4% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01414 | 199.7% | 2.8244% | 16.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00319 | 193.5% | 0.6163% | 3.5% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00799 | 47.8% | -0.3819% | -2.2% |  |
| 2018-03-28 | SRNE@2013-10-25 | SRNE | 0.01369 | -27.0% | -0.3693% | -2.1% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.00882 | 39.4% | 0.3478% | 2.0% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.00908 | -36.0% | -0.3268% | -1.9% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00594 | -54.9% | 0.3258% | 1.8% |  |
| 2016-12-30 | OPK@2007-06-13 | OPK | -0.01623 | -18.8% | 0.3058% | 1.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00345 | 87.7% | 0.3026% | 1.7% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | -0.00822 | 35.7% | -0.2930% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 93% of the gross P&L (39% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.98% against 2.26%).
- Against the market: long side 1.72% a year (Sharpe 0.66), short side 0.55% (Sharpe 0.21; positive = its names lagged the market); long share 76%. Raw: long 9.59%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.65% | 0.94 | 0.31 |
| mid | 29% | 0.65% | 0.31 | 0.30 |
| high | -2% | -0.04% | -0.03 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.306% | 13.5% | 2314 |
| AXK@2004-01-02 | AXDX | 0.267% | 11.8% | 1296 |
| CVM@2004-01-02 | CVM | 0.123% | 5.4% | 579 |
| KOD@2018-10-04 | KOD | 0.113% | 5.0% | 495 |
| KMRT@2004-01-02 | SHLD | 0.112% | 5.0% | 1485 |
| OVAS@2013-04-30 | OVAS | 0.105% | 4.6% | 463 |
| HIBB@2004-01-02 | HIBB | 0.100% | 4.4% | 2503 |
| ASPS@2009-08-10 | ASPS | 0.099% | 4.4% | 2218 |
| LXK@2004-01-02 |  | 0.093% | 4.1% | 1238 |
| LTD@2004-01-02 |  | -0.092% | -4.1% | 2423 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01491 | 199.7% | 2.9787% | 13.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01407 | 67.6% | 0.9514% | 4.2% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | -0.02562 | -27.7% | 0.7104% | 3.1% |  |
| 2019-10-22 | ATNX@2017-06-14 | ATNX | -0.02901 | 19.8% | -0.5742% | -2.5% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02492 | 22.9% | 0.5716% | 2.5% |  |
| 2015-07-21 | LXK@2004-01-02 | LXK | -0.02399 | -20.2% | 0.4852% | 2.1% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00980 | 46.6% | 0.4561% | 2.0% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.02445 | 18.1% | 0.4433% | 2.0% |  |
| 2016-08-02 | EIGI@2013-10-25 | EIGI | -0.01845 | -23.3% | 0.4305% | 1.9% |  |
| 2020-07-29 | LTD@2004-01-02 | LB | -0.01184 | 35.4% | -0.4188% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.08 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **14,674**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
