# r2_fc1_growth_accel_sur__accm4

Revenue growth G4 minus the mean of the previous four quarters' G4, unscaled; held 60 sessions from the release (growth against its recent norm).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 5.08 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 5.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.46 |
| residual Sharpe after momentum and reversal | 0.61 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.46 |
| rank IC x 100 | 0.44 | 0.48 |
| IC t-stat | 5.08 | 4.66 |
| P&L t-stat, gross, unsmoothed | 2.16 | 1.48 |
| Sharpe, gross, best-net half-life | 0.51 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.00 |
| best-net half-life | 20 | 10 |
| style R² | 0.44 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.61** | 0.25 | -0.02 | 0.40 |
| unsmoothed (h0) | 0.68 | 0.61 | 0.25 | -0.02 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.14 | 0.03 | -0.03 | 0.00 | -0.06 | 0.60 | 0.02 | 0.09 | 0.18 | -0.22 | -0.22 | -0.11 | -0.07 | 0.23 | 0.44 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.68 | 0.05% | 0.93% | 7.4% |
| 2 | 0.06 | 0.53 | 0.11% | 0.61% | 4.8% |
| 5 | 0.12 | 0.51 | 0.22% | 0.48% | 3.8% |
| 10 | 0.17 | 0.51 | 0.33% | 0.38% | 3.0% |
| 20 | 0.20 | 0.51 | 0.38% | 0.35% | 2.8% |
| 40 | 0.17 | 0.47 | 0.34% | 0.33% | 2.6% |
| 60 | 0.15 | 0.44 | 0.30% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.42 | 0.41 | 0.41 | 0.41 | 0.44 | 0.42 | 0.41 | 0.40 | 0.38 | 0.40 | 0.39 | 0.39 | 0.37 | 0.39 | 0.38 | 0.37 | 0.37 | 0.38 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.49 | 0.64 | 1.49 | 0.64 | 1.70 | 1.29 |
| 2013 | 0.38 | 0.72 | -0.41 | 0.72 | -0.41 | -0.14 | -0.65 |
| 2014 | 0.63 | 2.08 | 1.04 | 2.08 | 1.04 | 1.91 | 1.42 |
| 2015 | 0.78 | 1.53 | 0.85 | 1.53 | 0.85 | 1.10 | 0.79 |
| 2016 | 0.33 | -0.67 | -1.55 | -0.67 | -1.55 | -0.49 | -0.86 |
| 2017 | 0.59 | 2.22 | 1.35 | 2.22 | 1.35 | 1.56 | 1.16 |
| 2018 | 0.21 | 0.10 | -0.85 | 0.10 | -0.85 | -1.36 | -1.82 |
| 2019 | 0.27 | 0.23 | -0.47 | 0.23 | -0.47 | 0.15 | -0.19 |
| 2020 | 0.30 | -0.40 | -0.75 | -0.40 | -0.75 | -0.17 | -0.37 |
| 2021 | 0.53 | 1.68 | 1.10 | 1.68 | 1.10 | 1.72 | 1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: -43% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.17% against 1.23%).
- Against the market: long side 1.02% a year (Sharpe 0.77), short side 0.20% (Sharpe 0.16; positive = its names lagged the market); long share 84%. Raw: long 8.90%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.48% | 0.55 | 0.33 |
| mid | 36% | 0.44% | 0.50 | 0.34 |
| high | 25% | 0.31% | 0.35 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.060% | 4.9% | 1568 |
| NVAX@2004-01-02 | NVAX | 0.059% | 4.8% | 882 |
| UNFI@2004-01-02 | UNFI | -0.047% | -3.8% | 2338 |
| CEMP@2012-02-03 | CEMP | -0.045% | -3.7% | 329 |
| MARA@2014-07-28 | MARA | 0.043% | 3.5% | 218 |
| PTCT@2013-06-20 | PTCT | -0.042% | -3.4% | 1631 |
| SRNE@2013-10-25 | SRNE | 0.041% | 3.3% | 800 |
| IMMU@2004-01-02 |  | 0.040% | 3.3% | 859 |
| RVNC@2014-02-06 | RVNC | -0.040% | -3.2% | 1380 |
| GME@2004-01-02 | GME | -0.039% | -3.2% | 2017 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00150 | 230.9% | 0.3472% | 2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00265 | 130.4% | 0.3462% | 2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00153 | 170.8% | 0.2611% | 2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00142 | 151.2% | 0.2142% | 1.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00198 | 98.0% | 0.1936% | 1.6% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | 0.00396 | 42.4% | 0.1679% | 1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00136 | 120.1% | -0.1637% | -1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00124 | 130.0% | -0.1612% | -1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00154 | 103.9% | -0.1599% | -1.3% |  |
| 2021-02-08 | APPY@2007-08-28 | RIOT | 0.00382 | 40.2% | 0.1537% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.41 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **12,644**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
