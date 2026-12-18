# r2_pa15_ou_expected_drift__nos

PA15 without shrinkage (the stock's own b).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.45 / 1.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.79 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.10 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.42 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 6.8% |
| cost-model cost a year | 1.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.79% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.36 | 1.04 |
| residual Sharpe after momentum and reversal | 1.11 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.45 | 1.12 |
| rank IC x 100 | 0.22 | 0.20 |
| IC t-stat | 2.79 | 2.47 |
| P&L t-stat, gross, unsmoothed | 3.10 | 2.64 |
| Sharpe, gross, best-net half-life | 1.15 | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.42 |
| best-net half-life | 20 | 40 |
| style R² | 0.25 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.36 | **1.11** | 0.02 | 0.31 | 0.48 |
| unsmoothed (h0) | 1.36 | 1.11 | 0.02 | 0.31 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.25 | 0.01 | -0.08 | 0.03 | 0.28 | -0.18 | -0.29 | 0.03 | -0.26 | 0.09 | 0.14 | 0.10 | 0.07 | -0.01 | 0.25 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.42 | 1.36 | -2.36% | 4.39% | 34.8% |
| 2 | -0.21 | 1.29 | -0.31% | 2.00% | 15.8% |
| 5 | 0.12 | 1.25 | 0.17% | 1.38% | 11.0% |
| 10 | 0.36 | 1.27 | 0.53% | 1.08% | 8.5% |
| 20 | 0.40 | 1.15 | 0.60% | 0.86% | 6.8% |
| 40 | 0.38 | 1.01 | 0.57% | 0.69% | 5.5% |
| 60 | 0.34 | 0.90 | 0.52% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.21 | 0.23 | 0.22 | 0.21 | 0.22 | 0.19 | 0.16 | 0.16 | 0.14 | 0.12 | 0.08 | 0.06 | 0.05 | 0.06 | 0.07 | 0.07 | 0.04 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 4.10 | -0.70 | 4.10 | -0.70 | 3.07 | 2.12 |
| 2013 | 0.09 | 0.91 | -4.39 | 0.91 | -4.39 | 0.07 | -1.18 |
| 2014 | 0.23 | 1.12 | -3.13 | 1.12 | -3.13 | 1.74 | 0.69 |
| 2015 | 0.21 | 1.08 | -3.20 | 1.08 | -3.20 | -0.31 | -1.28 |
| 2016 | 0.31 | 0.58 | -3.17 | 0.58 | -3.17 | 2.38 | 1.47 |
| 2017 | 0.04 | -0.52 | -5.00 | -0.52 | -5.00 | -0.29 | -1.38 |
| 2018 | 0.08 | 1.65 | -2.69 | 1.65 | -2.69 | -0.10 | -1.10 |
| 2019 | 0.06 | 0.56 | -2.96 | 0.56 | -2.96 | 0.83 | -0.10 |
| 2020 | 0.20 | 2.26 | 0.97 | 2.26 | 0.97 | 1.48 | 1.11 |
| 2021 | 0.44 | 2.23 | -0.17 | 2.23 | -0.17 | 2.59 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.36

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.45 (return a year 2.39% against 2.27%).
- Against the market: long side 0.94% a year (Sharpe 1.07), short side 1.34% (Sharpe 1.43; positive = its names lagged the market); long share 41%. Raw: long 8.82%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.55% | 0.70 | 0.34 |
| mid | 47% | 1.06% | 1.21 | 0.33 |
| high | 29% | 0.66% | 0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.037% | 1.6% | 2479 |
| MOH@2004-01-02 | MOH | 0.029% | 1.3% | 2401 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.2% | 1553 |
| AVII@2004-01-02 | SRPT | -0.026% | -1.2% | 2162 |
| MSTR@2004-01-02 | MSTR | 0.026% | 1.1% | 2417 |
| BLUE@2013-06-19 | BLUE | -0.025% | -1.1% | 1717 |
| TEX@2004-01-02 | TEX | 0.024% | 1.1% | 2475 |
| CLB@2004-01-02 | CLB | -0.024% | -1.1% | 2406 |
| SNTA@2007-02-06 | MDGL | 0.024% | 1.0% | 1056 |
| OFG@2004-01-02 | OFG | -0.023% | -1.0% | 2401 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00117 | 145.0% | 0.1692% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00103 | 121.7% | 0.1252% | 0.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00188 | 66.2% | -0.1246% | -0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00122 | 99.8% | 0.1222% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00112 | 108.0% | -0.1205% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00112 | 95.1% | -0.1062% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00128 | 81.1% | -0.1038% | -0.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00120 | 85.3% | -0.1020% | -0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00088 | 112.2% | -0.0987% | -0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00090 | 109.7% | -0.0985% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.34 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **27,932**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
