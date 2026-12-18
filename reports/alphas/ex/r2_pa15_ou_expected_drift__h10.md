# r2_pa15_ou_expected_drift__h10

PA15 with h = 10.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.39** |
| Sharpe, gross, unsmoothed | 1.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.48 / 1.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.49 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.70 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.53% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.39 | 1.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.39 | 1.08 |
| residual Sharpe after momentum and reversal | 1.11 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 1.48 | 1.16 |
| rank IC x 100 | 0.25 | 0.24 |
| IC t-stat | 3.49 | 3.17 |
| P&L t-stat, gross, unsmoothed | 3.22 | 2.74 |
| Sharpe, gross, best-net half-life | 1.03 | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.39 | **1.11** | 0.05 | 0.27 | 0.43 |
| unsmoothed (h0) | 1.39 | 1.11 | 0.05 | 0.27 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.17 | 0.07 | -0.05 | 0.01 | 0.24 | -0.07 | -0.19 | 0.10 | -0.23 | 0.01 | 0.02 | 0.00 | -0.05 | 0.00 | 0.13 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.70 | 1.39 | -2.65% | 4.59% | 36.4% |
| 2 | -0.42 | 1.21 | -0.58% | 2.01% | 15.9% |
| 5 | -0.05 | 1.17 | -0.06% | 1.38% | 10.9% |
| 10 | 0.27 | 1.25 | 0.37% | 1.07% | 8.5% |
| 20 | 0.32 | 1.13 | 0.43% | 0.85% | 6.7% |
| 40 | 0.39 | 1.08 | 0.53% | 0.69% | 5.4% |
| 60 | 0.40 | 1.03 | 0.55% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.23 | 0.24 | 0.24 | 0.21 | 0.21 | 0.19 | 0.16 | 0.16 | 0.14 | 0.14 | 0.10 | 0.08 | 0.06 | 0.07 | 0.09 | 0.10 | 0.07 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 3.80 | -1.34 | 3.80 | -1.34 | 2.08 | 1.27 |
| 2013 | 0.11 | 1.15 | -4.44 | 1.15 | -4.44 | 0.99 | 0.01 |
| 2014 | 0.27 | 1.41 | -3.15 | 1.41 | -3.15 | 1.90 | 1.12 |
| 2015 | 0.36 | 1.58 | -2.96 | 1.58 | -2.96 | 0.49 | -0.24 |
| 2016 | 0.27 | 0.19 | -3.96 | 0.19 | -3.96 | 1.46 | 0.72 |
| 2017 | 0.04 | -0.60 | -5.18 | -0.60 | -5.18 | 0.03 | -0.78 |
| 2018 | 0.13 | 1.64 | -3.00 | 1.64 | -3.00 | 0.27 | -0.50 |
| 2019 | 0.09 | 0.53 | -3.08 | 0.53 | -3.08 | 0.59 | -0.11 |
| 2020 | 0.24 | 2.28 | 0.80 | 2.28 | 0.80 | 1.03 | 0.68 |
| 2021 | 0.52 | 2.31 | -0.38 | 2.31 | -0.38 | 1.90 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.39

- Top 1% of name-days: 38% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.48 (return a year 2.30% against 2.19%).
- Against the market: long side 0.90% a year (Sharpe 1.08), short side 1.29% (Sharpe 1.45; positive = its names lagged the market); long share 41%. Raw: long 8.78%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.51% | 0.66 | 0.33 |
| mid | 46% | 1.00% | 1.15 | 0.33 |
| high | 31% | 0.68% | 0.94 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.032% | 1.5% | 2479 |
| AVII@2004-01-02 | SRPT | -0.030% | -1.4% | 2141 |
| MOH@2004-01-02 | MOH | 0.029% | 1.3% | 2401 |
| MSTR@2004-01-02 | MSTR | 0.027% | 1.2% | 2398 |
| CLB@2004-01-02 | CLB | -0.026% | -1.2% | 2406 |
| NVAX@2004-01-02 | NVAX | 0.025% | 1.1% | 704 |
| LE@2014-04-07 | LE | 0.025% | 1.1% | 1538 |
| FARO@2004-01-02 | FARO | 0.024% | 1.1% | 2441 |
| BLUE@2013-06-19 | BLUE | -0.024% | -1.1% | 1717 |
| CAND@2004-01-02 | ICON | -0.023% | -1.0% | 1387 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1517% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 130.4% | -0.1400% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00110 | 109.7% | -0.1211% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00106 | 112.4% | 0.1188% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00117 | 99.8% | 0.1168% | 0.5% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00175 | 66.2% | -0.1155% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00094 | 121.7% | 0.1142% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00114 | 95.1% | -0.1084% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00129 | 81.1% | -0.1046% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00095 | 108.0% | -0.1021% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.38 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **27,904**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
