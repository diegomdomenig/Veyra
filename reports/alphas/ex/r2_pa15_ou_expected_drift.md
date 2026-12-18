# r2_pa15_ou_expected_drift

Expected 5-session OU move of the cumulative PCA residual e^pca (60-session AR(1) fit, b shrunk halfway to its cluster median) over sigma_e sqrt 5: (m - X) (1 - b~^5) / (sigma_e sqrt 5); bars to t-1.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.39** |
| Sharpe, gross, unsmoothed | 1.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.48 / 1.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.44 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.73 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.53% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.39 | 1.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.39 | 1.07 |
| residual Sharpe after momentum and reversal | 1.11 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 1.48 | 1.16 |
| rank IC x 100 | 0.25 | 0.24 |
| IC t-stat | 3.44 | 3.12 |
| P&L t-stat, gross, unsmoothed | 3.21 | 2.72 |
| Sharpe, gross, best-net half-life | 1.03 | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.39 | **1.11** | 0.04 | 0.27 | 0.43 |
| unsmoothed (h0) | 1.39 | 1.11 | 0.04 | 0.27 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.17 | 0.07 | -0.05 | 0.01 | 0.24 | -0.09 | -0.18 | 0.09 | -0.23 | 0.02 | 0.03 | 0.01 | -0.04 | -0.00 | 0.14 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.73 | 1.39 | -2.68% | 4.60% | 36.5% |
| 2 | -0.43 | 1.22 | -0.60% | 2.02% | 16.1% |
| 5 | -0.05 | 1.18 | -0.07% | 1.39% | 11.0% |
| 10 | 0.27 | 1.26 | 0.37% | 1.08% | 8.5% |
| 20 | 0.32 | 1.14 | 0.44% | 0.85% | 6.8% |
| 40 | 0.39 | 1.08 | 0.53% | 0.69% | 5.5% |
| 60 | 0.40 | 1.03 | 0.55% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.22 | 0.24 | 0.23 | 0.21 | 0.21 | 0.19 | 0.16 | 0.16 | 0.15 | 0.13 | 0.09 | 0.08 | 0.06 | 0.07 | 0.09 | 0.10 | 0.07 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 3.93 | -1.26 | 3.93 | -1.26 | 2.13 | 1.33 |
| 2013 | 0.11 | 1.11 | -4.49 | 1.11 | -4.49 | 1.00 | 0.01 |
| 2014 | 0.26 | 1.37 | -3.21 | 1.37 | -3.21 | 1.92 | 1.13 |
| 2015 | 0.35 | 1.52 | -3.07 | 1.52 | -3.07 | 0.42 | -0.32 |
| 2016 | 0.27 | 0.19 | -3.96 | 0.19 | -3.96 | 1.53 | 0.79 |
| 2017 | 0.05 | -0.61 | -5.22 | -0.61 | -5.22 | 0.01 | -0.81 |
| 2018 | 0.14 | 1.67 | -2.99 | 1.67 | -2.99 | 0.23 | -0.55 |
| 2019 | 0.09 | 0.57 | -3.08 | 0.57 | -3.08 | 0.60 | -0.11 |
| 2020 | 0.23 | 2.27 | 0.78 | 2.27 | 0.78 | 1.04 | 0.69 |
| 2021 | 0.50 | 2.27 | -0.43 | 2.27 | -0.43 | 1.85 | 1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.39

- Top 1% of name-days: 41% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.48 (return a year 2.28% against 2.17%).
- Against the market: long side 0.88% a year (Sharpe 1.07), short side 1.29% (Sharpe 1.45; positive = its names lagged the market); long share 41%. Raw: long 8.76%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.49% | 0.63 | 0.33 |
| mid | 47% | 1.01% | 1.17 | 0.33 |
| high | 31% | 0.67% | 0.92 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.034% | 1.6% | 2479 |
| AVII@2004-01-02 | SRPT | -0.030% | -1.4% | 2141 |
| MOH@2004-01-02 | MOH | 0.030% | 1.4% | 2401 |
| MSTR@2004-01-02 | MSTR | 0.026% | 1.2% | 2398 |
| LE@2014-04-07 | LE | 0.026% | 1.2% | 1538 |
| CLB@2004-01-02 | CLB | -0.025% | -1.2% | 2406 |
| NVAX@2004-01-02 | NVAX | 0.024% | 1.1% | 704 |
| BLUE@2013-06-19 | BLUE | -0.024% | -1.1% | 1717 |
| HRTX@2014-01-23 | HRTX | 0.024% | 1.1% | 1553 |
| FARO@2004-01-02 | FARO | 0.023% | 1.1% | 2441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1591% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 130.4% | -0.1397% | -0.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00188 | 66.2% | -0.1245% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00111 | 109.7% | -0.1220% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00106 | 112.4% | 0.1193% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00096 | 121.7% | 0.1165% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00115 | 99.8% | 0.1152% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00100 | 108.0% | -0.1082% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00114 | 95.1% | -0.1081% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00129 | 81.1% | -0.1044% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.38 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **27,680**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
