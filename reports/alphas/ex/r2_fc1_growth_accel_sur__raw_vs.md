# r2_fc1_growth_accel_sur__raw_vs

Unscaled revenue acceleration sized by inverse volatility.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 10% / 1% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.77 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.74 |
| residual Sharpe after momentum and reversal | 0.79 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.73 |
| rank IC x 100 | 0.35 | 0.40 |
| IC t-stat | 4.77 | 4.60 |
| P&L t-stat, gross, unsmoothed | 2.56 | 2.34 |
| Sharpe, gross, best-net half-life | 0.55 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | -0.01 |
| best-net half-life | 60 | 40 |
| style R² | 0.41 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.79** | 0.09 | -0.01 | 0.14 |
| unsmoothed (h0) | 0.83 | 0.79 | 0.09 | -0.01 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.14 | 0.01 | -0.00 | -0.01 | -0.09 | 0.57 | 0.02 | 0.07 | 0.19 | -0.20 | -0.21 | -0.10 | -0.07 | 0.15 | 0.41 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.83 | -0.32% | 1.02% | 8.1% |
| 2 | -0.36 | 0.49 | -0.42% | 0.74% | 5.9% |
| 5 | -0.34 | 0.36 | -0.44% | 0.64% | 5.1% |
| 10 | -0.23 | 0.36 | -0.31% | 0.55% | 4.4% |
| 20 | -0.05 | 0.46 | -0.07% | 0.51% | 4.0% |
| 40 | 0.10 | 0.54 | 0.15% | 0.47% | 3.7% |
| 60 | 0.13 | 0.55 | 0.22% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.31 | 0.31 | 0.31 | 0.30 | 0.31 | 0.30 | 0.29 | 0.29 | 0.28 | 0.29 | 0.28 | 0.28 | 0.26 | 0.27 | 0.27 | 0.26 | 0.28 | 0.29 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.31 | -0.01 | 1.31 | -0.01 | 2.89 | 2.36 |
| 2013 | 0.49 | 1.75 | 0.17 | 1.75 | 0.17 | 1.01 | 0.31 |
| 2014 | 0.21 | 1.32 | -0.36 | 1.32 | -0.36 | 2.01 | 1.37 |
| 2015 | 0.69 | 2.59 | 1.31 | 2.59 | 1.31 | 2.08 | 1.63 |
| 2016 | 0.33 | 0.16 | -1.18 | 0.16 | -1.18 | -0.44 | -0.95 |
| 2017 | 0.16 | 1.17 | -0.25 | 1.17 | -0.25 | 0.75 | 0.18 |
| 2018 | 0.35 | 0.76 | -0.55 | 0.76 | -0.55 | -1.26 | -1.83 |
| 2019 | 0.30 | 0.63 | -0.54 | 0.63 | -0.54 | -0.34 | -0.79 |
| 2020 | 0.17 | -0.13 | -0.81 | -0.13 | -0.81 | -0.54 | -0.78 |
| 2021 | 0.45 | 0.77 | -0.14 | 0.77 | -0.14 | 1.58 | 1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: -38% of the gross P&L (10% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 0.90% against 0.95%).
- Against the market: long side 0.78% a year (Sharpe 0.64), short side 0.18% (Sharpe 0.17; positive = its names lagged the market); long share 81%. Raw: long 8.64%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.39% | 0.62 | 0.31 |
| mid | 41% | 0.39% | 0.63 | 0.33 |
| high | 18% | 0.18% | 0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QDEL@2004-01-02 | QDEL | 0.028% | 2.9% | 2298 |
| MRO@2004-01-02 | MRO | 0.028% | 2.9% | 2293 |
| AIR@2004-01-02 | AIR | -0.028% | -2.9% | 2280 |
| MET@2004-01-02 | MET | 0.025% | 2.6% | 2346 |
| ATRO@2004-01-02 | ATRO | -0.024% | -2.5% | 1749 |
| ATU@2004-01-02 | EPAC | -0.024% | -2.5% | 2365 |
| OSUR@2004-01-02 | OSUR | 0.024% | 2.5% | 1277 |
| MGNX@2013-10-10 | MGNX | 0.023% | 2.4% | 1568 |
| AVAV@2007-01-23 | AVAV | -0.023% | -2.4% | 2217 |
| ARVN@2018-09-27 | ARVN | -0.023% | -2.4% | 457 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 230.9% | 0.2317% | 2.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00164 | 98.0% | 0.1610% | 1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00106 | 130.0% | -0.1381% | -1.5% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00236 | 51.2% | 0.1208% | 1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00091 | 114.4% | 0.1042% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00085 | 120.1% | -0.1015% | -1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00105 | 95.1% | -0.0998% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00054 | 170.8% | 0.0930% | 1.0% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00147 | -62.8% | 0.0926% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00060 | 151.2% | 0.0914% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.38 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **12,308**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
