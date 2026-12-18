# r2_pa15_ou_expected_drift__w90

PA15 with a 90-session fit (window plateau).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.12 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.45 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.51% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.10 | 0.83 |
| residual Sharpe after momentum and reversal | 0.74 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.85 |
| rank IC x 100 | 0.13 | 0.12 |
| IC t-stat | 1.72 | 1.54 |
| P&L t-stat, gross, unsmoothed | 2.60 | 2.20 |
| Sharpe, gross, best-net half-life | 0.76 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.30 |
| best-net half-life | 40 | 40 |
| style R² | 0.18 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **0.74** | 0.03 | 0.27 | 0.42 |
| unsmoothed (h0) | 1.10 | 0.74 | 0.03 | 0.27 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.19 | 0.07 | -0.06 | 0.03 | 0.25 | -0.15 | -0.24 | 0.07 | -0.25 | 0.04 | 0.06 | 0.06 | -0.02 | 0.00 | 0.18 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.45 | 1.10 | -2.26% | 3.75% | 29.7% |
| 2 | -0.42 | 0.93 | -0.59% | 1.64% | 13.0% |
| 5 | -0.06 | 0.93 | -0.08% | 1.12% | 8.9% |
| 10 | 0.12 | 0.92 | 0.17% | 0.87% | 6.9% |
| 20 | 0.18 | 0.85 | 0.25% | 0.69% | 5.5% |
| 40 | 0.18 | 0.76 | 0.26% | 0.57% | 4.5% |
| 60 | 0.16 | 0.70 | 0.24% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.17 | 0.16 | 0.14 | 0.14 | 0.11 | 0.09 | 0.06 | 0.04 | 0.05 | 0.02 | 0.02 | 0.05 | 0.04 | 0.09 | 0.09 | 0.08 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.78 | -1.32 | 2.78 | -1.32 | 2.40 | 1.66 |
| 2013 | -0.04 | -0.02 | -4.77 | -0.02 | -4.77 | 0.10 | -0.81 |
| 2014 | 0.22 | 0.48 | -3.38 | 0.48 | -3.38 | 0.85 | 0.09 |
| 2015 | -0.07 | 0.18 | -3.36 | 0.18 | -3.36 | -0.51 | -1.28 |
| 2016 | 0.35 | 1.29 | -1.98 | 1.29 | -1.98 | 0.97 | 0.30 |
| 2017 | 0.01 | -0.08 | -4.03 | -0.08 | -4.03 | 0.97 | 0.18 |
| 2018 | -0.03 | 0.46 | -3.39 | 0.46 | -3.39 | 0.38 | -0.40 |
| 2019 | 0.04 | 0.69 | -2.70 | 0.69 | -2.70 | 0.57 | -0.09 |
| 2020 | 0.08 | 1.86 | 0.66 | 1.86 | 0.66 | 0.74 | 0.43 |
| 2021 | 0.41 | 2.71 | 0.34 | 2.71 | 0.34 | 1.54 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.74% against 1.73%).
- Against the market: long side 0.62% a year (Sharpe 0.76), short side 1.12% (Sharpe 1.21; positive = its names lagged the market); long share 36%. Raw: long 8.50%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.43% | 0.56 | 0.33 |
| mid | 49% | 0.84% | 1.04 | 0.33 |
| high | 26% | 0.46% | 0.63 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.032% | 1.8% | 1989 |
| BGC@2004-01-02 | BGC | 0.030% | 1.7% | 1453 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 1.7% | 2100 |
| CAKE@2004-01-02 | CAKE | 0.028% | 1.6% | 2484 |
| MGEE@2004-01-02 | MGEE | 0.026% | 1.5% | 2425 |
| HRTX@2014-01-23 | HRTX | 0.025% | 1.4% | 1528 |
| VIVO@2004-01-02 | VIVO | 0.025% | 1.4% | 2357 |
| GCO@2004-01-02 | GCO | 0.024% | 1.4% | 2420 |
| WLL@2004-01-02 | WLL | -0.024% | -1.4% | 1692 |
| BC@2004-01-02 | BC | 0.023% | 1.4% | 2497 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00091 | 170.8% | 0.1547% | 0.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00193 | 66.2% | -0.1279% | -0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00117 | 99.8% | 0.1169% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00096 | 121.7% | 0.1162% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00094 | 112.4% | 0.1052% | 0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00120 | -87.3% | -0.1044% | -0.6% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00121 | -85.4% | 0.1030% | 0.6% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00053 | 193.5% | -0.1022% | -0.6% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00181 | 55.7% | -0.1009% | -0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00103 | 95.1% | -0.0981% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.19 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **29,430**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
