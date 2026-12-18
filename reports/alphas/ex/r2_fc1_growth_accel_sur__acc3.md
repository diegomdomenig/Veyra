# r2_fc1_growth_accel_sur__acc3

Three-quarter revenue acceleration G4(rev) - G4(rev)[3], unscaled; held 60 sessions from the release (plateau check of __acc2).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.70 |
| IC t-stat (Newey-West, 10 lags) | 5.39 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 5.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.85 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.51 |
| residual Sharpe after momentum and reversal | 0.85 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.50 |
| rank IC x 100 | 0.46 | 0.48 |
| IC t-stat | 5.39 | 4.64 |
| P&L t-stat, gross, unsmoothed | 2.85 | 1.68 |
| Sharpe, gross, best-net half-life | 0.74 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.11 |
| best-net half-life | 20 | 20 |
| style R² | 0.43 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.85** | 0.25 | -0.02 | 0.40 |
| unsmoothed (h0) | 0.86 | 0.85 | 0.25 | -0.02 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.15 | 0.02 | -0.02 | 0.00 | -0.07 | 0.59 | 0.02 | 0.08 | 0.19 | -0.21 | -0.21 | -0.10 | -0.07 | 0.20 | 0.43 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.86 | 0.41% | 0.92% | 7.3% |
| 2 | 0.25 | 0.71 | 0.47% | 0.60% | 4.7% |
| 5 | 0.35 | 0.74 | 0.66% | 0.47% | 3.7% |
| 10 | 0.40 | 0.73 | 0.75% | 0.38% | 3.0% |
| 20 | 0.42 | 0.74 | 0.79% | 0.35% | 2.7% |
| 40 | 0.33 | 0.63 | 0.62% | 0.33% | 2.6% |
| 60 | 0.29 | 0.59 | 0.56% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.45 | 0.44 | 0.44 | 0.44 | 0.45 | 0.44 | 0.43 | 0.43 | 0.41 | 0.42 | 0.41 | 0.41 | 0.39 | 0.41 | 0.41 | 0.40 | 0.39 | 0.40 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 2.23 | 1.42 | 2.23 | 1.42 | 2.21 | 1.79 |
| 2013 | 0.47 | 0.92 | -0.25 | 0.92 | -0.25 | 0.50 | 0.00 |
| 2014 | 0.75 | 2.88 | 1.79 | 2.88 | 1.79 | 2.85 | 2.35 |
| 2015 | 0.72 | 1.58 | 0.89 | 1.58 | 0.89 | 1.47 | 1.16 |
| 2016 | 0.38 | 0.28 | -0.56 | 0.28 | -0.56 | -0.46 | -0.82 |
| 2017 | 0.47 | 1.63 | 0.78 | 1.63 | 0.78 | 1.64 | 1.26 |
| 2018 | 0.27 | 0.70 | -0.25 | 0.70 | -0.25 | -0.67 | -1.14 |
| 2019 | 0.19 | -0.51 | -1.25 | -0.51 | -1.25 | -0.13 | -0.49 |
| 2020 | 0.41 | -0.03 | -0.38 | -0.03 | -0.38 | -0.22 | -0.42 |
| 2021 | 0.40 | 1.54 | 1.00 | 1.54 | 1.00 | 1.94 | 1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: -10% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.50% against 1.58%).
- Against the market: long side 1.23% a year (Sharpe 0.92), short side 0.34% (Sharpe 0.28; positive = its names lagged the market); long share 79%. Raw: long 9.11%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.68% | 0.76 | 0.33 |
| mid | 28% | 0.45% | 0.50 | 0.34 |
| high | 29% | 0.45% | 0.52 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | 0.050% | 3.2% | 218 |
| IMGN@2004-01-02 | IMGN | 0.045% | 2.8% | 1283 |
| ZGNX@2010-11-23 | ZGNX | 0.042% | 2.7% | 1064 |
| OMER@2009-10-08 | OMER | -0.038% | -2.4% | 1557 |
| UNFI@2004-01-02 | UNFI | -0.038% | -2.4% | 2338 |
| GME@2004-01-02 | GME | -0.038% | -2.4% | 2017 |
| OSUR@2004-01-02 | OSUR | 0.037% | 2.4% | 1277 |
| FLGT@2016-09-29 | FLGT | 0.036% | 2.2% | 402 |
| IMMU@2004-01-02 |  | 0.035% | 2.2% | 859 |
| HTI@2004-11-01 | HALO | 0.035% | 2.2% | 2243 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00153 | 172.2% | 0.2633% | 1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2616% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00141 | 170.8% | 0.2415% | 1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00147 | 151.2% | 0.2229% | 1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00198 | 98.0% | 0.1943% | 1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00181 | 97.6% | 0.1772% | 1.1% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00293 | -57.8% | 0.1693% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00139 | 120.1% | -0.1675% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00129 | 130.0% | -0.1674% | -1.1% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | 0.00382 | 42.4% | 0.1621% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.37 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **12,616**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
