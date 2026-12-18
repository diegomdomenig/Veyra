# r2_pm59_seasonality_resid__y1to4

Main over years 1-4 with the residual on the current beta (enow): the whole capped history.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -200% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.73 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.10 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.20 | 0.10 |
| residual Sharpe after momentum and reversal | 0.08 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.14 |
| rank IC x 100 | 0.32 | 0.41 |
| IC t-stat | 3.73 | 3.79 |
| P&L t-stat, gross, unsmoothed | 0.63 | 0.30 |
| Sharpe, gross, best-net half-life | 0.07 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.08** | 0.12 | 0.00 | 0.09 |
| unsmoothed (h0) | 0.20 | 0.08 | 0.12 | 0.00 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.15 | 0.08 | -0.05 | -0.01 | 0.47 | -0.05 | 0.67 | -0.02 | -0.38 | -0.41 | -0.27 | -0.35 | 0.33 | 0.61 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.10 | 0.20 | -3.82% | 3.94% | 31.3% |
| 2 | -1.05 | 0.05 | -1.96% | 1.81% | 14.3% |
| 5 | -0.83 | -0.03 | -1.61% | 1.30% | 10.3% |
| 10 | -0.71 | -0.09 | -1.46% | 1.02% | 8.1% |
| 20 | -0.57 | -0.09 | -1.26% | 0.80% | 6.4% |
| 40 | -0.38 | -0.01 | -0.91% | 0.63% | 5.0% |
| 60 | -0.25 | 0.07 | -0.63% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.25 | 0.22 | 0.15 | 0.10 | 0.13 | 0.10 | 0.08 | 0.07 | 0.05 | 0.04 | 0.04 | 0.03 | 0.01 | -0.04 | -0.08 | -0.05 | -0.09 | -0.10 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 2.24 | -1.23 | 2.24 | -1.23 | -0.11 | -0.67 |
| 2013 | 0.31 | 1.08 | -2.90 | 1.08 | -2.90 | -0.36 | -0.99 |
| 2014 | 0.47 | 1.59 | -1.46 | 1.59 | -1.46 | 1.06 | 0.53 |
| 2015 | 1.11 | 3.12 | 0.45 | 3.12 | 0.45 | 2.24 | 1.88 |
| 2016 | 0.38 | -0.47 | -2.34 | -0.47 | -2.34 | -2.04 | -2.30 |
| 2017 | 1.25 | 2.72 | -0.04 | 2.72 | -0.04 | -0.61 | -1.06 |
| 2018 | 0.10 | 0.54 | -2.09 | 0.54 | -2.09 | -1.13 | -1.52 |
| 2019 | -0.51 | -2.20 | -4.68 | -2.20 | -4.68 | -0.41 | -0.72 |
| 2020 | -0.12 | -1.15 | -2.76 | -1.15 | -2.76 | 2.23 | 1.98 |
| 2021 | -0.30 | -1.60 | -3.30 | -1.60 | -3.30 | -0.38 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: -200% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.44% against 0.37%).
- Against the market: long side 0.40% a year (Sharpe 0.35), short side -0.05% (Sharpe -0.05; positive = its names lagged the market); long share 114%. Raw: long 8.28%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.25% | 0.25 | 0.34 |
| mid | 10% | 0.04% | 0.04 | 0.33 |
| high | 22% | 0.08% | 0.10 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.041% | -11.1% | 2285 |
| WATT@2014-03-28 | WATT | -0.038% | -10.3% | 669 |
| DXCM@2005-04-14 | DXCM | 0.038% | 10.2% | 2517 |
| TGTX@2013-05-30 | TGTX | -0.037% | -10.1% | 1501 |
| ITEK@2015-02-18 | RCKT | -0.031% | -8.4% | 483 |
| SHOP@2015-05-21 | SHOP | 0.031% | 8.3% | 1166 |
| STRP@2013-08-01 |  | 0.030% | 8.3% | 565 |
| ITMN@2004-01-02 |  | 0.030% | 8.2% | 691 |
| ANAB@2017-01-26 | ANAB | -0.030% | -8.2% | 742 |
| EXAS@2004-01-02 | EXAS | 0.030% | 8.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00183 | 170.8% | 0.3131% | 8.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00152 | 168.1% | -0.2563% | -7.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00162 | 112.4% | -0.1822% | -4.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00192 | 92.4% | 0.1772% | 4.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00190 | -89.9% | 0.1707% | 4.6% | yes |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00232 | 72.9% | -0.1691% | -4.6% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00188 | -78.8% | -0.1483% | -4.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00126 | 114.4% | 0.1441% | 3.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00170 | 83.4% | -0.1414% | -3.8% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00185 | -75.9% | -0.1403% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.27 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **44,172**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
