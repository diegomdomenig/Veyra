# r2_pa15_ou_expected_drift__kmed

The OU gap's kernel at a fixed crossing, no fit: sum of the 60 window residuals x (0.21 - (j - 1) / 59) / sigma_e (0.21 = the median b's 1 / (59 (1 - b))), on the names with a valid fit.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.18** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.14 / 1.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.22 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.85 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 8.4% |
| cost-model cost a year | 2.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / 1.07% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.18 | 0.88 |
| residual Sharpe after momentum and reversal | 1.14 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 0.91 |
| rank IC x 100 | 0.05 | -0.00 |
| IC t-stat | 0.36 | -0.02 |
| P&L t-stat, gross, unsmoothed | 2.85 | 2.52 |
| Sharpe, gross, best-net half-life | 0.96 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.35 |
| best-net half-life | 5 | 5 |
| style R² | 0.52 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.18 | **1.14** | -0.17 | 0.46 | 0.54 |
| unsmoothed (h0) | 1.18 | 1.14 | -0.17 | 0.46 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.35 | -0.03 | -0.11 | 0.07 | 0.27 | -0.42 | -0.41 | -0.08 | -0.33 | 0.20 | 0.29 | 0.20 | 0.20 | -0.08 | 0.52 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 1.18 | -0.80% | 3.62% | 28.7% |
| 2 | 0.42 | 1.12 | 1.08% | 1.55% | 12.3% |
| 5 | 0.45 | 0.96 | 1.15% | 1.05% | 8.4% |
| 10 | 0.32 | 0.73 | 0.83% | 0.82% | 6.5% |
| 20 | 0.14 | 0.47 | 0.40% | 0.67% | 5.3% |
| 40 | -0.04 | 0.22 | -0.12% | 0.56% | 4.4% |
| 60 | -0.13 | 0.09 | -0.44% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.06 | 0.01 | -0.02 | -0.01 | -0.05 | -0.05 | -0.09 | -0.10 | -0.10 | -0.17 | -0.15 | -0.15 | -0.16 | -0.15 | -0.17 | -0.21 | -0.21 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 2.76 | 0.55 | 2.76 | 0.55 | 2.49 | 1.81 |
| 2013 | 0.08 | 0.56 | -2.33 | 0.56 | -2.33 | -0.05 | -0.91 |
| 2014 | 0.11 | 0.17 | -2.32 | 0.17 | -2.32 | 0.28 | -0.52 |
| 2015 | -0.56 | -0.73 | -2.86 | -0.73 | -2.86 | -1.21 | -1.86 |
| 2016 | 0.47 | 2.14 | -0.01 | 2.14 | -0.01 | 2.68 | 1.99 |
| 2017 | 0.06 | 0.48 | -2.18 | 0.48 | -2.18 | 0.35 | -0.43 |
| 2018 | -0.42 | 0.46 | -1.85 | 0.46 | -1.85 | -0.61 | -1.29 |
| 2019 | -0.07 | 0.61 | -1.44 | 0.61 | -1.44 | 1.32 | 0.67 |
| 2020 | 0.27 | 2.26 | 1.57 | 2.26 | 1.57 | 1.80 | 1.55 |
| 2021 | 0.10 | 2.20 | 0.79 | 2.20 | 0.79 | 1.73 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.18

- Top 1% of name-days: 74% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 3.14% against 3.07%).
- Against the market: long side 1.50% a year (Sharpe 1.14), short side 1.58% (Sharpe 1.14; positive = its names lagged the market); long share 49%. Raw: long 9.38%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.87% | 0.88 | 0.33 |
| mid | 39% | 1.20% | 1.13 | 0.33 |
| high | 33% | 1.00% | 0.82 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.035% | 1.1% | 2414 |
| TGI@2004-01-02 | TGI | 0.035% | 1.1% | 2450 |
| INSM@2004-01-02 | INSM | 0.030% | 1.0% | 1928 |
| BOOT@2014-10-30 | BOOT | -0.027% | -0.9% | 1305 |
| TDSC@2004-01-02 | DDD | -0.026% | -0.9% | 2260 |
| WLL@2004-01-02 | WLL | -0.026% | -0.9% | 1762 |
| MGNX@2013-10-10 | MGNX | 0.025% | 0.8% | 1392 |
| GKOS@2015-06-25 | GKOS | 0.024% | 0.8% | 1259 |
| CLVS@2011-11-16 | CLVS | -0.024% | -0.8% | 1638 |
| LL@2007-11-09 | LL | 0.024% | 0.8% | 1995 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00124 | 170.8% | 0.2109% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00093 | 193.5% | -0.1792% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00126 | 109.7% | 0.1377% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1359% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00103 | 112.4% | -0.1155% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00111 | 95.1% | -0.1057% | -0.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00078 | 130.0% | 0.1018% | 0.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00084 | 120.1% | -0.1011% | -0.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00115 | -87.3% | -0.1006% | -0.3% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00130 | 74.1% | -0.0964% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.04 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **29,794**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
