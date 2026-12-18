# r2_pa15_ou_expected_drift__r2

PA15 x the AR(1) fit's R^2.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.39** |
| Sharpe, gross, unsmoothed | 1.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.48 / 1.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.51 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.68 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.54% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.39 | 1.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.39 | 1.08 |
| residual Sharpe after momentum and reversal | 1.11 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.48 | 1.16 |
| rank IC x 100 | 0.25 | 0.24 |
| IC t-stat | 3.51 | 3.21 |
| P&L t-stat, gross, unsmoothed | 3.24 | 2.77 |
| Sharpe, gross, best-net half-life | 1.05 | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.39 | **1.11** | 0.05 | 0.27 | 0.42 |
| unsmoothed (h0) | 1.39 | 1.11 | 0.05 | 0.27 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.16 | 0.08 | -0.05 | 0.01 | 0.23 | -0.04 | -0.18 | 0.10 | -0.22 | 0.00 | 0.01 | -0.00 | -0.05 | 0.01 | 0.13 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.68 | 1.39 | -2.63% | 4.58% | 36.3% |
| 2 | -0.42 | 1.20 | -0.58% | 2.00% | 15.8% |
| 5 | -0.04 | 1.17 | -0.06% | 1.37% | 10.8% |
| 10 | 0.28 | 1.25 | 0.37% | 1.06% | 8.4% |
| 20 | 0.33 | 1.14 | 0.44% | 0.84% | 6.7% |
| 40 | 0.41 | 1.09 | 0.55% | 0.68% | 5.4% |
| 60 | 0.42 | 1.05 | 0.58% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.23 | 0.24 | 0.24 | 0.21 | 0.21 | 0.18 | 0.16 | 0.17 | 0.15 | 0.14 | 0.10 | 0.08 | 0.07 | 0.08 | 0.10 | 0.10 | 0.08 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 3.76 | -1.38 | 3.76 | -1.38 | 2.02 | 1.21 |
| 2013 | 0.12 | 1.21 | -4.36 | 1.21 | -4.36 | 1.09 | 0.11 |
| 2014 | 0.27 | 1.45 | -3.08 | 1.45 | -3.08 | 1.92 | 1.15 |
| 2015 | 0.39 | 1.76 | -2.75 | 1.76 | -2.75 | 0.58 | -0.14 |
| 2016 | 0.27 | 0.14 | -4.01 | 0.14 | -4.01 | 1.37 | 0.65 |
| 2017 | 0.03 | -0.65 | -5.20 | -0.65 | -5.20 | 0.04 | -0.75 |
| 2018 | 0.13 | 1.63 | -3.02 | 1.63 | -3.02 | 0.30 | -0.47 |
| 2019 | 0.08 | 0.49 | -3.10 | 0.49 | -3.10 | 0.59 | -0.10 |
| 2020 | 0.25 | 2.28 | 0.82 | 2.28 | 0.82 | 1.06 | 0.70 |
| 2021 | 0.52 | 2.30 | -0.40 | 2.30 | -0.40 | 1.97 | 1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.39

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.48 (return a year 2.29% against 2.19%).
- Against the market: long side 0.90% a year (Sharpe 1.09), short side 1.30% (Sharpe 1.44; positive = its names lagged the market); long share 41%. Raw: long 8.78%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.55% | 0.71 | 0.33 |
| mid | 44% | 0.96% | 1.11 | 0.33 |
| high | 31% | 0.68% | 0.94 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.033% | -1.5% | 2141 |
| MOH@2004-01-02 | MOH | 0.029% | 1.3% | 2401 |
| CAKE@2004-01-02 | CAKE | 0.028% | 1.3% | 2479 |
| MSTR@2004-01-02 | MSTR | 0.028% | 1.3% | 2398 |
| CLB@2004-01-02 | CLB | -0.027% | -1.2% | 2406 |
| NVAX@2004-01-02 | NVAX | 0.025% | 1.1% | 704 |
| FARO@2004-01-02 | FARO | 0.025% | 1.1% | 2441 |
| BLUE@2013-06-19 | BLUE | -0.025% | -1.1% | 1717 |
| LE@2014-04-07 | LE | 0.024% | 1.1% | 1538 |
| DOMO@2018-06-29 | DOMO | -0.023% | -1.1% | 549 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 130.4% | -0.1395% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00092 | 145.0% | 0.1331% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00110 | 109.7% | -0.1202% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00106 | 112.4% | 0.1186% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00112 | 99.8% | 0.1114% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00116 | 95.1% | -0.1106% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00090 | 121.7% | 0.1096% | 0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00125 | 81.1% | -0.1014% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00088 | 112.2% | -0.0986% | -0.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00109 | 88.3% | 0.0963% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.37 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **28,058**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
