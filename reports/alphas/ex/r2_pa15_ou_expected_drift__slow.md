# r2_pa15_ou_expected_drift__slow

Control for __fast: the distance only in the slower half (gated).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.16** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.21 / 1.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.37 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.55 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.43% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.16 | 0.91 |
| residual Sharpe after momentum and reversal | 0.91 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 0.96 |
| rank IC x 100 | 0.23 | 0.23 |
| IC t-stat | 4.37 | 4.30 |
| P&L t-stat, gross, unsmoothed | 3.28 | 2.66 |
| Sharpe, gross, best-net half-life | 0.48 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.16 | **0.91** | 0.12 | 0.13 | 0.17 |
| unsmoothed (h0) | 1.16 | 0.91 | 0.12 | 0.13 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.05 | 0.14 | -0.03 | -0.01 | 0.05 | 0.58 | -0.09 | 0.30 | 0.05 | -0.23 | -0.27 | -0.19 | -0.25 | 0.16 | 0.38 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.55 | 1.16 | -4.45% | 6.22% | 49.4% |
| 2 | -0.87 | 0.91 | -1.42% | 2.65% | 21.0% |
| 5 | -0.48 | 0.73 | -0.76% | 1.67% | 13.2% |
| 10 | -0.26 | 0.64 | -0.42% | 1.18% | 9.4% |
| 20 | -0.12 | 0.57 | -0.19% | 0.84% | 6.7% |
| 40 | -0.03 | 0.51 | -0.04% | 0.62% | 4.9% |
| 60 | 0.01 | 0.48 | 0.01% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.18 | 0.21 | 0.21 | 0.15 | 0.14 | 0.12 | 0.09 | 0.13 | 0.14 | 0.12 | 0.11 | 0.10 | 0.09 | 0.12 | 0.13 | 0.13 | 0.15 | 0.12 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.76 | -2.84 | 1.76 | -2.84 | 0.55 | -0.05 |
| 2013 | 0.10 | 0.94 | -4.45 | 0.94 | -4.45 | 0.36 | -0.28 |
| 2014 | 0.30 | 1.45 | -3.38 | 1.45 | -3.38 | 1.14 | 0.53 |
| 2015 | 0.56 | 2.72 | -1.43 | 2.72 | -1.43 | 1.13 | 0.72 |
| 2016 | 0.15 | 0.01 | -4.42 | 0.01 | -4.42 | -1.15 | -1.63 |
| 2017 | 0.01 | -0.64 | -4.79 | -0.64 | -4.79 | 0.61 | 0.13 |
| 2018 | 0.20 | 0.78 | -3.46 | 0.78 | -3.46 | 0.96 | 0.51 |
| 2019 | -0.01 | 0.02 | -3.37 | 0.02 | -3.37 | -0.66 | -1.06 |
| 2020 | 0.21 | 1.72 | -0.55 | 1.72 | -0.55 | 0.38 | -0.09 |
| 2021 | 0.47 | 2.61 | -0.75 | 2.61 | -0.75 | 1.66 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.16

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 2.06% against 2.03%).
- Against the market: long side 1.04% a year (Sharpe 0.95), short side 0.99% (Sharpe 0.84; positive = its names lagged the market); long share 51%. Raw: long 8.92%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.67% | 0.69 | 0.32 |
| mid | 33% | 0.67% | 0.65 | 0.34 |
| high | 34% | 0.68% | 0.76 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.049% | -2.4% | 768 |
| MSTR@2004-01-02 | MSTR | 0.046% | 2.3% | 1139 |
| AVII@2004-01-02 | SRPT | -0.044% | -2.2% | 1219 |
| DOMO@2018-06-29 | DOMO | -0.041% | -2.0% | 370 |
| CUTR@2004-03-31 | CUTR | 0.040% | 2.0% | 443 |
| SPR@2006-11-21 | SPR | 0.038% | 1.9% | 1106 |
| UCO@2004-01-02 | AROC | 0.037% | 1.8% | 1022 |
| MTDR@2012-02-02 | MTDR | -0.037% | -1.8% | 974 |
| NVAX@2004-01-02 | NVAX | 0.037% | 1.8% | 370 |
| ATRA@2014-10-16 | ATRA | 0.036% | 1.8% | 683 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00214 | 130.4% | -0.2788% | -1.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00214 | 109.7% | -0.2343% | -1.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00219 | -87.3% | -0.1910% | -0.9% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00228 | 83.0% | -0.1890% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00156 | 112.4% | 0.1750% | 0.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00197 | 88.3% | 0.1738% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00133 | 130.0% | 0.1735% | 0.9% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00232 | 74.1% | 0.1718% | 0.8% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | 0.00272 | -60.5% | -0.1646% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00096 | 170.8% | 0.1632% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.30 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **28,772**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
