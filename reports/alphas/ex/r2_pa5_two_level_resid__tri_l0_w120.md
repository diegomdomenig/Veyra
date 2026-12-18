# r2_pa5_two_level_resid__tri_l0_w120

__tri_l0 with a 120-session kernel (plateau check).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.18** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.24 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.10 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 6.7% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 1.10% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.18 | 0.89 |
| residual Sharpe after momentum and reversal | 0.87 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 0.93 |
| rank IC x 100 | 0.32 | 0.34 |
| IC t-stat | 3.27 | 3.26 |
| P&L t-stat, gross, unsmoothed | 3.10 | 2.73 |
| Sharpe, gross, best-net half-life | 1.08 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.44 |
| best-net half-life | 5 | 5 |
| style R² | 0.37 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.18 | **0.87** | 0.02 | 0.46 | 0.47 |
| unsmoothed (h0) | 1.18 | 0.87 | 0.02 | 0.46 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.30 | 0.04 | -0.14 | 0.07 | 0.27 | -0.01 | -0.49 | 0.05 | -0.19 | 0.04 | 0.15 | 0.13 | 0.11 | 0.05 | 0.37 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 1.18 | 0.16% | 2.54% | 20.1% |
| 2 | 0.52 | 1.17 | 1.14% | 1.18% | 9.3% |
| 5 | 0.53 | 1.08 | 1.05% | 0.85% | 6.7% |
| 10 | 0.40 | 0.90 | 0.75% | 0.69% | 5.5% |
| 20 | 0.23 | 0.70 | 0.43% | 0.60% | 4.8% |
| 40 | 0.07 | 0.49 | 0.14% | 0.55% | 4.4% |
| 60 | 0.04 | 0.43 | 0.08% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.32 | 0.31 | 0.29 | 0.28 | 0.27 | 0.24 | 0.23 | 0.21 | 0.16 | 0.15 | 0.12 | 0.10 | 0.09 | 0.07 | 0.07 | 0.03 | 0.00 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 2.65 | 0.45 | 2.65 | 0.45 | 3.05 | 2.21 |
| 2013 | 0.23 | 0.70 | -2.08 | 0.70 | -2.08 | 0.58 | -0.48 |
| 2014 | 0.47 | 0.88 | -1.05 | 0.88 | -1.05 | 0.48 | -0.33 |
| 2015 | -0.02 | 0.07 | -1.85 | 0.07 | -1.85 | -0.27 | -1.06 |
| 2016 | 0.52 | 2.21 | 0.27 | 2.21 | 0.27 | 2.36 | 1.54 |
| 2017 | 0.34 | 1.13 | -1.07 | 1.13 | -1.07 | 0.88 | 0.02 |
| 2018 | 0.21 | 1.48 | -0.55 | 1.48 | -0.55 | 0.42 | -0.41 |
| 2019 | 0.24 | 1.04 | -0.98 | 1.04 | -0.98 | 1.20 | 0.40 |
| 2020 | 0.60 | 1.92 | 1.45 | 1.92 | 1.45 | 1.64 | 1.39 |
| 2021 | 0.09 | 1.71 | 0.26 | 1.71 | 0.26 | 1.36 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.18

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 2.97% against 2.95%).
- Against the market: long side 1.49% a year (Sharpe 1.13), short side 1.46% (Sharpe 1.09; positive = its names lagged the market); long share 51%. Raw: long 9.37%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.82% | 0.89 | 0.32 |
| mid | 41% | 1.20% | 1.14 | 0.33 |
| high | 32% | 0.93% | 0.82 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.033% | 1.1% | 1343 |
| ZGNX@2010-11-23 | ZGNX | 0.028% | 1.0% | 1414 |
| TGI@2004-01-02 | TGI | 0.027% | 0.9% | 2517 |
| W@2014-10-02 | W | -0.027% | -0.9% | 1414 |
| X@2004-01-02 | X | -0.026% | -0.9% | 2517 |
| MAXR@2017-10-10 | MAXR | 0.025% | 0.9% | 469 |
| AGIO@2013-07-24 | AGIO | 0.025% | 0.8% | 1629 |
| PCR@2004-01-02 | TPC | 0.024% | 0.8% | 2517 |
| SA@2004-04-20 | SA | 0.024% | 0.8% | 2231 |
| KEX@2004-01-02 | KEX | -0.023% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1856% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1658% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 130.4% | 0.1378% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00089 | 151.2% | -0.1344% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1254% | 0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00100 | 120.1% | -0.1197% | -0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00098 | 112.2% | 0.1102% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00098 | 112.4% | -0.1099% | -0.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00062 | 172.2% | 0.1072% | 0.4% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00122 | -81.4% | -0.0996% | -0.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.25 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **11,860**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
