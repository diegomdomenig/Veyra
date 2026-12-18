# r2_fc1_growth_accel_sur__acc2_vs

__acc2 sized by inverse volatility.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -31% / 10% / 12% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 6.04 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0049 / 6.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.97 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.59 |
| residual Sharpe after momentum and reversal | 0.91 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.61 |
| rank IC x 100 | 0.49 | 0.53 |
| IC t-stat | 6.04 | 5.40 |
| P&L t-stat, gross, unsmoothed | 2.97 | 1.98 |
| Sharpe, gross, best-net half-life | 0.79 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.08 |
| best-net half-life | 40 | 20 |
| style R² | 0.42 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.91** | 0.19 | -0.04 | 0.34 |
| unsmoothed (h0) | 0.88 | 0.91 | 0.19 | -0.04 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.14 | 0.01 | -0.01 | 0.00 | -0.08 | 0.58 | 0.03 | 0.08 | 0.19 | -0.20 | -0.21 | -0.09 | -0.06 | 0.17 | 0.42 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.88 | 0.07% | 0.98% | 7.8% |
| 2 | 0.07 | 0.68 | 0.11% | 0.67% | 5.3% |
| 5 | 0.17 | 0.68 | 0.26% | 0.55% | 4.4% |
| 10 | 0.25 | 0.71 | 0.40% | 0.46% | 3.6% |
| 20 | 0.36 | 0.78 | 0.57% | 0.42% | 3.4% |
| 40 | 0.39 | 0.79 | 0.63% | 0.40% | 3.2% |
| 60 | 0.38 | 0.77 | 0.63% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.47 | 0.47 | 0.46 | 0.46 | 0.47 | 0.47 | 0.46 | 0.45 | 0.44 | 0.45 | 0.44 | 0.43 | 0.43 | 0.43 | 0.42 | 0.40 | 0.41 | 0.42 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 3.20 | 2.00 | 3.20 | 2.00 | 3.10 | 2.57 |
| 2013 | 0.46 | 1.57 | -0.02 | 1.57 | -0.02 | 0.68 | 0.03 |
| 2014 | 0.63 | 2.40 | 0.91 | 2.40 | 0.91 | 2.64 | 1.98 |
| 2015 | 0.84 | 2.14 | 1.11 | 2.14 | 1.11 | 1.86 | 1.44 |
| 2016 | 0.38 | -0.30 | -1.52 | -0.30 | -1.52 | -0.19 | -0.70 |
| 2017 | 0.42 | 2.14 | 0.91 | 2.14 | 0.91 | 1.79 | 1.26 |
| 2018 | 0.24 | 0.74 | -0.47 | 0.74 | -0.47 | -0.93 | -1.51 |
| 2019 | 0.39 | 0.64 | -0.31 | 0.64 | -0.31 | 0.17 | -0.25 |
| 2020 | 0.35 | -0.23 | -0.64 | -0.23 | -0.64 | -0.23 | -0.46 |
| 2021 | 0.48 | 0.97 | 0.19 | 0.97 | 0.19 | 1.43 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: -31% of the gross P&L (10% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.31% against 1.31%).
- Against the market: long side 0.96% a year (Sharpe 0.68), short side 0.34% (Sharpe 0.30; positive = its names lagged the market); long share 74%. Raw: long 8.83%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.28% | 0.41 | 0.31 |
| mid | 50% | 0.65% | 0.95 | 0.33 |
| high | 28% | 0.37% | 0.49 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.028% | 2.1% | 2390 |
| SIG@2004-11-16 | SIG | 0.028% | 2.1% | 2267 |
| QDEL@2004-01-02 | QDEL | 0.026% | 2.0% | 2283 |
| IMMU@2004-01-02 |  | 0.025% | 1.9% | 859 |
| GHL@2004-05-06 | GHL | -0.025% | -1.9% | 2111 |
| ARII@2006-01-20 |  | 0.024% | 1.8% | 1339 |
| MGNX@2013-10-10 | MGNX | 0.024% | 1.8% | 1568 |
| LUK@2004-01-02 | JEF | 0.024% | 1.8% | 1915 |
| PRU@2004-01-02 | PRU | 0.023% | 1.8% | 2389 |
| UNFI@2004-01-02 | UNFI | -0.023% | -1.7% | 2338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 230.9% | 0.2396% | 1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00140 | 130.4% | 0.1827% | 1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00160 | 98.0% | 0.1571% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00111 | 130.0% | -0.1442% | -1.1% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00196 | -62.8% | 0.1230% | 0.9% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00232 | 51.2% | 0.1187% | 0.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00121 | -75.9% | 0.0921% | 0.7% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00120 | -75.5% | 0.0909% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00095 | 95.1% | -0.0906% | -0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00060 | 151.2% | 0.0902% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.53 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **56,100**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
