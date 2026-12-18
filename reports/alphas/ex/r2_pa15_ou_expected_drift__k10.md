# r2_pa15_ou_expected_drift__k10

__kmed with the crossing at 0.10 (fade more of the window).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.12 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 11% / -1% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.00 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.64 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.90% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 0.83 |
| residual Sharpe after momentum and reversal | 1.08 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.85 |
| rank IC x 100 | -0.00 | -0.06 |
| IC t-stat | -0.00 | -0.37 |
| P&L t-stat, gross, unsmoothed | 2.64 | 2.36 |
| Sharpe, gross, best-net half-life | 0.83 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.33 |
| best-net half-life | 5 | 5 |
| style R² | 0.55 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **1.08** | -0.22 | 0.45 | 0.54 |
| unsmoothed (h0) | 1.08 | 1.08 | -0.22 | 0.45 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.33 | -0.04 | -0.11 | 0.07 | 0.26 | -0.48 | -0.38 | -0.11 | -0.34 | 0.22 | 0.30 | 0.22 | 0.21 | -0.10 | 0.55 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 1.08 | -0.69% | 3.35% | 26.6% |
| 2 | 0.37 | 1.00 | 0.99% | 1.42% | 11.2% |
| 5 | 0.38 | 0.83 | 1.01% | 0.96% | 7.6% |
| 10 | 0.25 | 0.61 | 0.67% | 0.74% | 5.9% |
| 20 | 0.08 | 0.37 | 0.22% | 0.60% | 4.8% |
| 40 | -0.09 | 0.14 | -0.30% | 0.50% | 4.0% |
| 60 | -0.18 | 0.02 | -0.63% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.00 | 0.00 | -0.05 | -0.07 | -0.06 | -0.10 | -0.11 | -0.14 | -0.15 | -0.15 | -0.22 | -0.21 | -0.21 | -0.21 | -0.20 | -0.23 | -0.26 | -0.27 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 2.73 | 0.85 | 2.73 | 0.85 | 2.40 | 1.81 |
| 2013 | 0.01 | 0.19 | -2.31 | 0.19 | -2.31 | -0.27 | -1.01 |
| 2014 | 0.07 | 0.10 | -2.14 | 0.10 | -2.14 | 0.24 | -0.47 |
| 2015 | -0.70 | -0.94 | -2.79 | -0.94 | -2.79 | -1.26 | -1.82 |
| 2016 | 0.48 | 2.15 | 0.22 | 2.15 | 0.22 | 2.64 | 2.01 |
| 2017 | -0.02 | 0.23 | -2.05 | 0.23 | -2.05 | 0.10 | -0.57 |
| 2018 | -0.56 | 0.00 | -1.99 | 0.00 | -1.99 | -0.87 | -1.45 |
| 2019 | 0.04 | 0.87 | -0.91 | 0.87 | -0.91 | 1.39 | 0.83 |
| 2020 | 0.19 | 2.17 | 1.54 | 2.17 | 1.54 | 1.65 | 1.42 |
| 2021 | 0.00 | 2.06 | 0.76 | 2.06 | 0.76 | 1.45 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 76% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.97% against 2.91%).
- Against the market: long side 1.44% a year (Sharpe 1.07), short side 1.47% (Sharpe 1.03; positive = its names lagged the market); long share 49%. Raw: long 9.32%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.82% | 0.83 | 0.33 |
| mid | 39% | 1.13% | 1.06 | 0.33 |
| high | 33% | 0.95% | 0.75 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.032% | 1.1% | 2450 |
| GLNG@2004-01-02 | GLNG | 0.032% | 1.1% | 2414 |
| MGNX@2013-10-10 | MGNX | 0.027% | 0.9% | 1392 |
| BOOT@2014-10-30 | BOOT | -0.026% | -0.9% | 1305 |
| WLL@2004-01-02 | WLL | -0.026% | -0.9% | 1762 |
| CLVS@2011-11-16 | CLVS | -0.026% | -0.9% | 1638 |
| INSM@2004-01-02 | INSM | 0.026% | 0.9% | 1928 |
| TDSC@2004-01-02 | DDD | -0.025% | -0.9% | 2260 |
| TRUP@2014-07-18 | TRUP | -0.022% | -0.8% | 817 |
| FSLR@2006-11-17 | FSLR | -0.022% | -0.7% | 2354 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00119 | 170.8% | 0.2034% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00099 | 193.5% | -0.1912% | -0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00129 | 109.7% | 0.1416% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 130.4% | 0.1320% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00092 | 130.0% | 0.1200% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00103 | 112.4% | -0.1158% | -0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00091 | 120.1% | -0.1093% | -0.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00132 | 74.1% | -0.0978% | -0.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00111 | -87.3% | -0.0967% | -0.3% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00100 | 95.1% | -0.0951% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.01 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **29,822**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
