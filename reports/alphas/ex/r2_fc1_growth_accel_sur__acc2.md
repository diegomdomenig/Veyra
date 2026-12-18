# r2_fc1_growth_accel_sur__acc2

Two-quarter revenue acceleration G4(rev) - G4(rev)[2], unscaled; held 60 sessions from the release (a sustained change, less base noise).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.94 |
| IC t-stat (Newey-West, 10 lags) | 6.09 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0049 / 6.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.72 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.68% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.57 |
| residual Sharpe after momentum and reversal | 0.81 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.62 |
| rank IC x 100 | 0.49 | 0.54 |
| IC t-stat | 6.09 | 5.45 |
| P&L t-stat, gross, unsmoothed | 2.72 | 1.88 |
| Sharpe, gross, best-net half-life | 0.74 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.13 |
| best-net half-life | 40 | 40 |
| style R² | 0.40 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.81** | 0.22 | -0.03 | 0.33 |
| unsmoothed (h0) | 0.82 | 0.81 | 0.22 | -0.03 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.13 | 0.01 | -0.02 | 0.01 | -0.07 | 0.57 | 0.02 | 0.09 | 0.19 | -0.20 | -0.21 | -0.10 | -0.06 | 0.17 | 0.40 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.82 | 0.25% | 0.93% | 7.4% |
| 2 | 0.13 | 0.62 | 0.22% | 0.63% | 5.0% |
| 5 | 0.19 | 0.61 | 0.35% | 0.50% | 4.0% |
| 10 | 0.28 | 0.64 | 0.51% | 0.41% | 3.3% |
| 20 | 0.39 | 0.73 | 0.73% | 0.38% | 3.0% |
| 40 | 0.43 | 0.74 | 0.82% | 0.35% | 2.8% |
| 60 | 0.42 | 0.72 | 0.83% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.48 | 0.47 | 0.47 | 0.47 | 0.48 | 0.47 | 0.47 | 0.46 | 0.44 | 0.45 | 0.45 | 0.44 | 0.43 | 0.44 | 0.43 | 0.41 | 0.42 | 0.43 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 3.22 | 2.31 | 3.22 | 2.31 | 2.93 | 2.54 |
| 2013 | 0.47 | 0.87 | -0.33 | 0.87 | -0.33 | 0.73 | 0.26 |
| 2014 | 0.63 | 2.05 | 0.96 | 2.05 | 0.96 | 2.59 | 2.10 |
| 2015 | 0.84 | 1.82 | 1.05 | 1.82 | 1.05 | 1.34 | 1.04 |
| 2016 | 0.38 | -0.38 | -1.34 | -0.38 | -1.34 | -0.16 | -0.53 |
| 2017 | 0.43 | 2.33 | 1.45 | 2.33 | 1.45 | 1.80 | 1.43 |
| 2018 | 0.25 | 0.37 | -0.59 | 0.37 | -0.59 | -1.50 | -1.95 |
| 2019 | 0.38 | 0.54 | -0.21 | 0.54 | -0.21 | 0.10 | -0.22 |
| 2020 | 0.35 | -0.20 | -0.56 | -0.20 | -0.56 | -0.08 | -0.28 |
| 2021 | 0.47 | 0.75 | 0.11 | 0.75 | 0.11 | 1.29 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: -38% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.47% against 1.43%).
- Against the market: long side 1.11% a year (Sharpe 0.86), short side 0.32% (Sharpe 0.27; positive = its names lagged the market); long share 78%. Raw: long 8.98%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.43% | 0.49 | 0.34 |
| mid | 42% | 0.60% | 0.70 | 0.34 |
| high | 28% | 0.41% | 0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CEMP@2012-02-03 | CEMP | -0.049% | -3.4% | 434 |
| NVAX@2004-01-02 | NVAX | 0.046% | 3.2% | 882 |
| SRNE@2013-10-25 | SRNE | 0.044% | 3.1% | 800 |
| IMMU@2004-01-02 |  | 0.040% | 2.8% | 859 |
| NLNK@2011-11-11 | NLNK | 0.039% | 2.7% | 716 |
| PTCT@2013-06-20 | PTCT | -0.039% | -2.7% | 1631 |
| EXAS@2004-01-02 | EXAS | -0.037% | -2.6% | 1873 |
| ZONA@2004-01-02 | RPRX | 0.037% | 2.6% | 595 |
| MGNX@2013-10-10 | MGNX | 0.035% | 2.5% | 1568 |
| UNFI@2004-01-02 | UNFI | -0.035% | -2.4% | 2338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00142 | 230.9% | 0.3289% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00244 | 130.4% | 0.3184% | 2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00141 | 172.2% | 0.2422% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00140 | 170.8% | 0.2392% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00139 | 151.2% | 0.2102% | 1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00192 | 98.0% | 0.1878% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1773% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00131 | 130.0% | -0.1707% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00129 | 120.1% | -0.1549% | -1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00129 | 112.2% | -0.1451% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.53 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **12,210**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
