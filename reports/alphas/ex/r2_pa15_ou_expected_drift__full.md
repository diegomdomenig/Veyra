# r2_pa15_ou_expected_drift__full

PA15 with the cluster's median b alone (full shrinkage: speed as a cluster property).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.40** |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.12 / 1.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.49 / 1.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 11% / -2% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.59 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.78 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.56% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.40 | 1.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.40 | 1.09 |
| residual Sharpe after momentum and reversal | 1.12 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.49 | 1.16 |
| rank IC x 100 | 0.26 | 0.25 |
| IC t-stat | 3.59 | 3.29 |
| P&L t-stat, gross, unsmoothed | 3.30 | 2.80 |
| Sharpe, gross, best-net half-life | 1.04 | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.40 | **1.12** | 0.05 | 0.25 | 0.40 |
| unsmoothed (h0) | 1.40 | 1.12 | 0.05 | 0.25 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.15 | 0.08 | -0.05 | 0.00 | 0.22 | 0.00 | -0.18 | 0.12 | -0.20 | -0.01 | -0.01 | -0.02 | -0.07 | 0.02 | 0.12 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.78 | 1.40 | -2.69% | 4.58% | 36.3% |
| 2 | -0.47 | 1.18 | -0.64% | 1.99% | 15.8% |
| 5 | -0.08 | 1.14 | -0.11% | 1.37% | 10.8% |
| 10 | 0.23 | 1.22 | 0.31% | 1.07% | 8.5% |
| 20 | 0.30 | 1.11 | 0.40% | 0.84% | 6.7% |
| 40 | 0.39 | 1.08 | 0.53% | 0.68% | 5.4% |
| 60 | 0.42 | 1.04 | 0.57% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.23 | 0.24 | 0.23 | 0.21 | 0.21 | 0.18 | 0.15 | 0.17 | 0.15 | 0.14 | 0.11 | 0.08 | 0.07 | 0.09 | 0.10 | 0.12 | 0.09 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 3.73 | -1.41 | 3.73 | -1.41 | 1.94 | 1.12 |
| 2013 | 0.12 | 1.29 | -4.37 | 1.29 | -4.37 | 1.23 | 0.25 |
| 2014 | 0.27 | 1.50 | -3.06 | 1.50 | -3.06 | 1.99 | 1.21 |
| 2015 | 0.43 | 2.02 | -2.58 | 2.02 | -2.58 | 0.67 | -0.04 |
| 2016 | 0.24 | 0.04 | -4.16 | 0.04 | -4.16 | 1.18 | 0.47 |
| 2017 | 0.03 | -0.72 | -5.22 | -0.72 | -5.22 | 0.10 | -0.68 |
| 2018 | 0.14 | 1.58 | -3.08 | 1.58 | -3.08 | 0.39 | -0.37 |
| 2019 | 0.07 | 0.46 | -3.14 | 0.46 | -3.14 | 0.51 | -0.17 |
| 2020 | 0.24 | 2.27 | 0.71 | 2.27 | 0.71 | 1.03 | 0.67 |
| 2021 | 0.50 | 2.29 | -0.46 | 2.29 | -0.46 | 1.94 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.40

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.49 (return a year 2.23% against 2.14%).
- Against the market: long side 0.87% a year (Sharpe 1.08), short side 1.27% (Sharpe 1.44; positive = its names lagged the market); long share 41%. Raw: long 8.75%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.54% | 0.70 | 0.33 |
| mid | 43% | 0.92% | 1.10 | 0.33 |
| high | 32% | 0.68% | 0.94 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.033% | -1.5% | 2141 |
| MSTR@2004-01-02 | MSTR | 0.028% | 1.3% | 2397 |
| MOH@2004-01-02 | MOH | 0.028% | 1.3% | 2400 |
| CLB@2004-01-02 | CLB | -0.028% | -1.3% | 2406 |
| NVAX@2004-01-02 | NVAX | 0.026% | 1.2% | 704 |
| DOMO@2018-06-29 | DOMO | -0.025% | -1.2% | 549 |
| LE@2014-04-07 | LE | 0.025% | 1.2% | 1537 |
| BLUE@2013-06-19 | BLUE | -0.025% | -1.2% | 1717 |
| OMER@2009-10-08 | OMER | -0.023% | -1.1% | 1556 |
| ITCI@2014-01-31 | ITCI | -0.023% | -1.1% | 1411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00108 | 130.4% | -0.1402% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00084 | 145.0% | 0.1211% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00110 | 109.7% | -0.1208% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00105 | 112.4% | 0.1179% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00068 | 170.8% | 0.1163% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00113 | 95.1% | -0.1071% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00087 | 121.7% | 0.1064% | 0.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00111 | 88.3% | 0.0980% | 0.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00106 | 92.5% | 0.0978% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00097 | 99.8% | 0.0970% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.37 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **27,974**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
