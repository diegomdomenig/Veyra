# r2_pa15_ou_expected_drift__tern

The distance ranked within terciles of the own in-window b (each speed tercile fills the tails equally).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.37** |
| Sharpe, gross, unsmoothed | 1.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.09 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.46 / 1.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.40 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 3.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.78 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.53% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.37 | 1.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.37 | 1.06 |
| residual Sharpe after momentum and reversal | 1.09 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.46 | 1.14 |
| rank IC x 100 | 0.24 | 0.23 |
| IC t-stat | 3.40 | 3.09 |
| P&L t-stat, gross, unsmoothed | 3.20 | 2.71 |
| Sharpe, gross, best-net half-life | 1.04 | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.37 | **1.09** | 0.05 | 0.27 | 0.44 |
| unsmoothed (h0) | 1.37 | 1.09 | 0.05 | 0.27 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.18 | 0.07 | -0.05 | 0.01 | 0.24 | -0.08 | -0.19 | 0.09 | -0.23 | 0.02 | 0.02 | 0.01 | -0.04 | -0.00 | 0.14 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.78 | 1.37 | -2.76% | 4.66% | 37.0% |
| 2 | -0.41 | 1.24 | -0.56% | 2.01% | 16.0% |
| 5 | -0.02 | 1.19 | -0.03% | 1.37% | 10.9% |
| 10 | 0.29 | 1.26 | 0.39% | 1.06% | 8.5% |
| 20 | 0.35 | 1.17 | 0.47% | 0.85% | 6.7% |
| 40 | 0.40 | 1.09 | 0.54% | 0.69% | 5.5% |
| 60 | 0.41 | 1.04 | 0.56% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.23 | 0.25 | 0.25 | 0.23 | 0.23 | 0.19 | 0.16 | 0.17 | 0.15 | 0.14 | 0.10 | 0.08 | 0.08 | 0.09 | 0.10 | 0.11 | 0.08 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 3.66 | -1.51 | 3.66 | -1.51 | 2.02 | 1.22 |
| 2013 | 0.09 | 1.12 | -4.60 | 1.12 | -4.60 | 0.82 | -0.15 |
| 2014 | 0.25 | 1.37 | -3.25 | 1.37 | -3.25 | 1.96 | 1.17 |
| 2015 | 0.36 | 1.57 | -3.06 | 1.57 | -3.06 | 0.42 | -0.31 |
| 2016 | 0.27 | 0.23 | -4.00 | 0.23 | -4.00 | 1.52 | 0.79 |
| 2017 | 0.05 | -0.54 | -5.25 | -0.54 | -5.25 | -0.04 | -0.85 |
| 2018 | 0.15 | 1.58 | -3.19 | 1.58 | -3.19 | 0.31 | -0.47 |
| 2019 | 0.09 | 0.64 | -3.08 | 0.64 | -3.08 | 0.64 | -0.07 |
| 2020 | 0.22 | 2.22 | 0.71 | 2.22 | 0.71 | 1.10 | 0.74 |
| 2021 | 0.49 | 2.23 | -0.45 | 2.23 | -0.45 | 1.94 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.37

- Top 1% of name-days: 41% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.46 (return a year 2.25% against 2.15%).
- Against the market: long side 0.89% a year (Sharpe 1.09), short side 1.27% (Sharpe 1.41; positive = its names lagged the market); long share 41%. Raw: long 8.77%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.57% | 0.74 | 0.33 |
| mid | 44% | 0.95% | 1.12 | 0.33 |
| high | 29% | 0.63% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.032% | 1.5% | 2479 |
| AVII@2004-01-02 | SRPT | -0.032% | -1.5% | 2162 |
| MSTR@2004-01-02 | MSTR | 0.030% | 1.4% | 2417 |
| MOH@2004-01-02 | MOH | 0.029% | 1.3% | 2401 |
| LE@2014-04-07 | LE | 0.025% | 1.2% | 1538 |
| CLB@2004-01-02 | CLB | -0.025% | -1.1% | 2406 |
| FARO@2004-01-02 | FARO | 0.024% | 1.1% | 2446 |
| NVAX@2004-01-02 | NVAX | 0.024% | 1.1% | 704 |
| BWS@2004-01-02 | CAL | 0.024% | 1.1% | 2456 |
| BLUE@2013-06-19 | BLUE | -0.023% | -1.1% | 1717 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1343% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 130.4% | -0.1335% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00128 | 99.8% | 0.1273% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00104 | 112.4% | 0.1166% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00106 | 109.7% | -0.1164% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00093 | 121.7% | 0.1134% | 0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00132 | 81.1% | -0.1069% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00112 | 95.1% | -0.1066% | -0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00118 | -87.3% | -0.1028% | -0.5% | yes |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00113 | 88.3% | 0.1002% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.37 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **28,716**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
