# r2_pm33_hi52_recency__bench_near_w504

Benchmark: nearness to the 504-session closing high as of t-6.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.29 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -78% / 13% / 24% |
| rank IC (1 session ahead), mean | 0.0079 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.85 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0074 / 3.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | -0.06 |
| residual Sharpe after momentum and reversal | 0.29 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.15 |
| rank IC x 100 | 0.79 | 1.22 |
| IC t-stat | 3.85 | 3.91 |
| P&L t-stat, gross, unsmoothed | 0.38 | -0.18 |
| Sharpe, gross, best-net half-life | 0.43 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | -0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.89 | 0.92 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.29** | 0.82 | -0.02 | 0.91 |
| unsmoothed (h0) | 0.12 | -0.25 | 0.76 | -0.13 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.18 | 0.10 | 0.04 | -0.04 | -0.09 | 0.89 | 0.00 | 0.46 | 0.24 | -0.37 | -0.37 | -0.26 | -0.29 | 0.28 | 0.89 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.12 | -1.63% | 1.85% | 14.7% |
| 2 | -0.11 | 0.17 | -0.42% | 0.81% | 6.5% |
| 5 | 0.01 | 0.21 | 0.03% | 0.56% | 4.4% |
| 10 | 0.10 | 0.28 | 0.41% | 0.44% | 3.5% |
| 20 | 0.19 | 0.34 | 0.74% | 0.37% | 3.0% |
| 40 | 0.25 | 0.39 | 0.97% | 0.33% | 2.7% |
| 60 | 0.28 | 0.43 | 1.11% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.79 | 0.80 | 0.81 | 0.83 | 0.82 | 0.83 | 0.87 | 0.89 | 0.89 | 0.88 | 0.87 | 0.90 | 0.91 | 0.94 | 0.95 | 0.97 | 0.96 | 0.96 | 0.98 | 0.98 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 0.11 | -0.08 | -0.52 | -1.07 | 0.11 | -0.08 |
| 2013 | 0.80 | 0.55 | 0.32 | 0.87 | -0.44 | 0.55 | 0.32 |
| 2014 | 0.58 | 0.25 | 0.01 | 0.93 | -0.16 | 0.25 | 0.01 |
| 2015 | 2.03 | 1.51 | 1.37 | 1.47 | 0.96 | 1.51 | 1.37 |
| 2016 | -0.21 | -1.27 | -1.43 | -1.30 | -1.84 | -1.27 | -1.43 |
| 2017 | 0.88 | 1.41 | 1.22 | 0.69 | -0.11 | 1.41 | 1.22 |
| 2018 | 1.14 | 0.99 | 0.83 | 1.10 | 0.44 | 0.99 | 0.83 |
| 2019 | 0.19 | 0.08 | -0.06 | -0.44 | -0.83 | 0.08 | -0.06 |
| 2020 | 0.87 | 0.21 | 0.11 | -0.34 | -0.61 | 0.21 | 0.11 |
| 2021 | 1.17 | 0.86 | 0.72 | 0.01 | -0.65 | 0.86 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: -78% of the gross P&L (13% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.64% against 1.68%).
- Against the market: long side 1.13% a year (Sharpe 0.49), short side 0.56% (Sharpe 0.32; positive = its names lagged the market); long share 67%. Raw: long 8.98%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.20% | 0.16 | 0.34 |
| mid | 56% | 0.94% | 0.54 | 0.34 |
| high | 32% | 0.55% | 0.30 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.061% | 3.6% | 695 |
| IMMU@2004-01-02 |  | 0.046% | 2.8% | 926 |
| GME@2004-01-02 | GME | 0.041% | 2.4% | 2285 |
| AEGR@2010-10-22 | AEGR | 0.041% | 2.4% | 817 |
| FATE@2013-10-01 | FATE | 0.040% | 2.3% | 775 |
| ENPH@2012-03-30 | ENPH | 0.039% | 2.3% | 989 |
| FLGT@2016-09-29 | FLGT | 0.037% | 2.2% | 442 |
| SHOP@2015-05-21 | SHOP | 0.037% | 2.2% | 1257 |
| PCYC@2004-01-02 |  | 0.035% | 2.1% | 857 |
| ARWR@2004-09-03 | ARWR | 0.033% | 2.0% | 1429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00153 | 199.7% | 0.3048% | 1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00160 | 140.1% | 0.2243% | 1.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00254 | 70.5% | 0.1789% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00102 | 170.8% | -0.1743% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00056 | 295.4% | -0.1658% | -1.0% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00254 | 61.9% | 0.1573% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1488% | -0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00146 | 98.0% | 0.1434% | 0.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00164 | 85.3% | 0.1396% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00080 | 171.6% | -0.1364% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -278% of the gross P&L (13% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.47% against 0.47%).
- Against the market: long side 0.55% a year (Sharpe 0.23), short side -0.08% (Sharpe -0.04; positive = its names lagged the market); long share 116%. Raw: long 8.42%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.00 | 0.34 |
| mid | 93% | 0.44% | 0.28 | 0.34 |
| high | 6% | 0.03% | 0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.046% | -9.9% | 1585 |
| IMMU@2004-01-02 |  | 0.046% | 9.8% | 926 |
| AXSM@2015-11-19 | AXSM | 0.042% | 9.0% | 695 |
| CARA@2014-01-31 | CARA | -0.033% | -7.1% | 1382 |
| PCYC@2004-01-02 |  | 0.030% | 6.5% | 857 |
| ARWR@2004-09-03 | ARWR | 0.030% | 6.4% | 1429 |
| MYGN@2004-01-02 | MYGN | -0.030% | -6.4% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.029% | 6.3% | 817 |
| HZNP@2011-07-28 | HZNP | 0.029% | 6.1% | 1992 |
| TREE@2008-08-21 | TREE | 0.029% | 6.1% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00121 | 199.7% | 0.2409% | 5.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00122 | 146.0% | 0.1779% | 3.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00128 | 130.0% | -0.1659% | -3.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00092 | 171.6% | -0.1580% | -3.4% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00244 | 61.9% | 0.1511% | 3.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00103 | 140.1% | 0.1438% | 3.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00190 | 70.5% | 0.1344% | 2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1333% | -2.8% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00173 | -75.9% | -0.1310% | -2.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00152 | 85.3% | 0.1296% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.74 | 1.12 |

## Trials

Trials in this window, every evaluation counted: **28,842**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
