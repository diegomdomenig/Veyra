# r2_fc1_growth_accel_sur__acc2_vs

__acc2 sized by inverse volatility.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 10% / 11% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.94 |
| IC t-stat (Newey-West, 10 lags) | 6.09 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0049 / 6.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.03 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.53% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.61 |
| residual Sharpe after momentum and reversal | 0.94 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.63 |
| rank IC x 100 | 0.49 | 0.54 |
| IC t-stat | 6.09 | 5.45 |
| P&L t-stat, gross, unsmoothed | 3.03 | 2.04 |
| Sharpe, gross, best-net half-life | 0.82 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.10 |
| best-net half-life | 40 | 20 |
| style R² | 0.42 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.94** | 0.19 | -0.04 | 0.34 |
| unsmoothed (h0) | 0.90 | 0.94 | 0.19 | -0.04 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.14 | 0.02 | -0.01 | -0.00 | -0.08 | 0.58 | 0.03 | 0.08 | 0.19 | -0.20 | -0.21 | -0.09 | -0.06 | 0.17 | 0.42 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.90 | 0.10% | 0.98% | 7.8% |
| 2 | 0.09 | 0.70 | 0.14% | 0.67% | 5.3% |
| 5 | 0.19 | 0.70 | 0.29% | 0.55% | 4.4% |
| 10 | 0.28 | 0.73 | 0.43% | 0.46% | 3.6% |
| 20 | 0.37 | 0.80 | 0.59% | 0.42% | 3.4% |
| 40 | 0.42 | 0.82 | 0.67% | 0.40% | 3.2% |
| 60 | 0.41 | 0.80 | 0.68% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.48 | 0.47 | 0.47 | 0.47 | 0.48 | 0.47 | 0.47 | 0.46 | 0.44 | 0.45 | 0.45 | 0.44 | 0.43 | 0.44 | 0.43 | 0.41 | 0.42 | 0.43 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 3.33 | 2.13 | 3.33 | 2.13 | 3.22 | 2.68 |
| 2013 | 0.47 | 1.68 | 0.11 | 1.68 | 0.11 | 0.74 | 0.09 |
| 2014 | 0.63 | 2.39 | 0.91 | 2.39 | 0.91 | 2.64 | 1.98 |
| 2015 | 0.84 | 2.16 | 1.13 | 2.16 | 1.13 | 1.92 | 1.51 |
| 2016 | 0.38 | -0.27 | -1.49 | -0.27 | -1.49 | -0.17 | -0.68 |
| 2017 | 0.43 | 2.16 | 0.93 | 2.16 | 0.93 | 1.84 | 1.32 |
| 2018 | 0.25 | 0.79 | -0.43 | 0.79 | -0.43 | -0.93 | -1.50 |
| 2019 | 0.38 | 0.63 | -0.32 | 0.63 | -0.32 | 0.18 | -0.23 |
| 2020 | 0.35 | -0.22 | -0.63 | -0.22 | -0.63 | -0.23 | -0.47 |
| 2021 | 0.47 | 0.95 | 0.17 | 0.95 | 0.17 | 1.44 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: -29% of the gross P&L (10% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.34% against 1.34%).
- Against the market: long side 0.98% a year (Sharpe 0.69), short side 0.35% (Sharpe 0.31; positive = its names lagged the market); long share 74%. Raw: long 8.85%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.30% | 0.43 | 0.31 |
| mid | 50% | 0.66% | 0.96 | 0.33 |
| high | 28% | 0.37% | 0.50 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.028% | 2.1% | 2390 |
| SIG@2004-11-16 | SIG | 0.028% | 2.1% | 2267 |
| QDEL@2004-01-02 | QDEL | 0.026% | 2.0% | 2283 |
| GHL@2004-05-06 | GHL | -0.025% | -1.9% | 2111 |
| IMMU@2004-01-02 |  | 0.025% | 1.9% | 859 |
| ARII@2006-01-20 |  | 0.024% | 1.8% | 1339 |
| LUK@2004-01-02 | JEF | 0.024% | 1.8% | 1915 |
| MGNX@2013-10-10 | MGNX | 0.024% | 1.8% | 1568 |
| PRU@2004-01-02 | PRU | 0.023% | 1.7% | 2389 |
| UNFI@2004-01-02 | UNFI | -0.023% | -1.7% | 2338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 230.9% | 0.2398% | 1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00140 | 130.4% | 0.1827% | 1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00160 | 98.0% | 0.1571% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00111 | 130.0% | -0.1444% | -1.1% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00198 | -62.8% | 0.1241% | 0.9% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00231 | 51.2% | 0.1186% | 0.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00121 | -75.9% | 0.0921% | 0.7% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00121 | -75.5% | 0.0910% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00095 | 95.1% | -0.0906% | -0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00060 | 151.2% | 0.0902% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.53 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **12,756**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
