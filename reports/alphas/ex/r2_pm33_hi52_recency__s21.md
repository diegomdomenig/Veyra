# r2_pm33_hi52_recency__s21

Recency of the 252-session closing high as of t-22 (skip a month).

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 12% / 12% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.48 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0071 / 4.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.29 |
| residual Sharpe after momentum and reversal | 0.48 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.32 |
| rank IC x 100 | 0.71 | 0.94 |
| IC t-stat | 4.48 | 4.49 |
| P&L t-stat, gross, unsmoothed | 1.72 | 0.95 |
| Sharpe, gross, best-net half-life | 0.46 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.10 |
| best-net half-life | 5 | 60 |
| style R² | 0.84 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.48** | 0.65 | -0.00 | 0.89 |
| unsmoothed (h0) | 0.51 | 0.48 | 0.65 | -0.00 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.14 | 0.07 | 0.01 | -0.03 | -0.06 | 0.87 | 0.00 | 0.31 | 0.25 | -0.32 | -0.32 | -0.22 | -0.22 | 0.23 | 0.84 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.51 | 0.31% | 1.02% | 8.1% |
| 2 | 0.21 | 0.49 | 0.65% | 0.63% | 5.0% |
| 5 | 0.23 | 0.46 | 0.71% | 0.50% | 4.0% |
| 10 | 0.21 | 0.42 | 0.68% | 0.43% | 3.4% |
| 20 | 0.17 | 0.36 | 0.56% | 0.37% | 3.0% |
| 40 | 0.16 | 0.33 | 0.53% | 0.34% | 2.7% |
| 60 | 0.19 | 0.36 | 0.63% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.71 | 0.71 | 0.71 | 0.71 | 0.71 | 0.71 | 0.72 | 0.73 | 0.72 | 0.71 | 0.70 | 0.69 | 0.70 | 0.69 | 0.70 | 0.69 | 0.69 | 0.68 | 0.67 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 0.62 | 0.13 | 0.62 | 0.13 | 0.73 | 0.42 |
| 2013 | 0.50 | 0.33 | -0.60 | 0.33 | -0.60 | 0.27 | -0.15 |
| 2014 | 0.30 | -0.25 | -0.88 | -0.25 | -0.88 | -0.27 | -0.64 |
| 2015 | 1.74 | 1.77 | 1.44 | 1.77 | 1.44 | 1.75 | 1.55 |
| 2016 | -0.12 | -0.95 | -1.40 | -0.95 | -1.40 | -1.17 | -1.44 |
| 2017 | 0.74 | 0.87 | 0.32 | 0.87 | 0.32 | 0.90 | 0.60 |
| 2018 | 0.88 | 0.87 | 0.44 | 0.87 | 0.44 | 0.88 | 0.63 |
| 2019 | 0.42 | -0.13 | -0.47 | -0.13 | -0.47 | -0.21 | -0.42 |
| 2020 | 0.83 | 0.31 | 0.11 | 0.31 | 0.11 | 0.24 | 0.09 |
| 2021 | 1.28 | 1.47 | 1.02 | 1.47 | 1.02 | 1.36 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: -14% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.54% against 1.58%).
- Against the market: long side 1.18% a year (Sharpe 0.63), short side 0.41% (Sharpe 0.28; positive = its names lagged the market); long share 74%. Raw: long 9.04%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.21% | 0.20 | 0.34 |
| mid | 52% | 0.82% | 0.59 | 0.34 |
| high | 35% | 0.55% | 0.39 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.038% | 2.4% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.030% | 1.9% | 2244 |
| VSTO@2015-02-10 | VSTO | 0.029% | 1.9% | 1491 |
| AXSM@2015-11-19 | AXSM | 0.029% | 1.8% | 695 |
| TROX@2012-06-18 | TROX | 0.028% | 1.8% | 1658 |
| BLUE@2013-06-19 | BLUE | 0.027% | 1.7% | 1868 |
| MGNX@2013-10-10 | MGNX | -0.027% | -1.7% | 1742 |
| VRX@2004-01-02 | BHC | -0.027% | -1.7% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.027% | 1.7% | 817 |
| TUP@2004-01-02 | TUP | 0.027% | 1.7% | 2368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00140 | 199.7% | 0.2790% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00072 | 230.9% | -0.1659% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00116 | 140.1% | 0.1629% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1556% | -1.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00150 | 74.6% | -0.1122% | -0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00082 | 130.0% | -0.1069% | -0.7% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00111 | -91.8% | -0.1017% | -0.6% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00056 | 172.2% | 0.0967% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00057 | 168.1% | -0.0965% | -0.6% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00148 | 63.2% | 0.0935% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.62 | 0.94 |

## Trials

Trials in this window, every evaluation counted: **26,994**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
