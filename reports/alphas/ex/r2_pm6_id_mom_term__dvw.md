# r2_pm6_id_mom_term__dvw

Main on intraday returns weighted by relative dollar volume (capped at 5x).

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 13% / 14% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.60% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | -0.00 |
| residual Sharpe after momentum and reversal | 0.37 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.13 |
| rank IC x 100 | 0.30 | 0.28 |
| IC t-stat | 2.30 | 1.61 |
| P&L t-stat, gross, unsmoothed | 1.31 | -0.01 |
| Sharpe, gross, best-net half-life | 0.51 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.81 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.37** | 0.56 | 0.01 | 0.81 |
| unsmoothed (h0) | 0.40 | 0.19 | 0.60 | -0.02 | 0.87 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.09 | 0.17 | -0.01 | -0.02 | -0.05 | 0.87 | -0.02 | 0.38 | 0.11 | -0.34 | -0.37 | -0.27 | -0.31 | 0.24 | 0.81 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.40 | -0.03% | 0.94% | 7.4% |
| 2 | 0.14 | 0.41 | 0.42% | 0.52% | 4.1% |
| 5 | 0.19 | 0.42 | 0.55% | 0.41% | 3.2% |
| 10 | 0.22 | 0.43 | 0.62% | 0.35% | 2.8% |
| 20 | 0.24 | 0.44 | 0.67% | 0.32% | 2.5% |
| 40 | 0.28 | 0.47 | 0.78% | 0.29% | 2.3% |
| 60 | 0.32 | 0.51 | 0.90% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.29 | 0.30 | 0.30 | 0.31 | 0.31 | 0.32 | 0.32 | 0.31 | 0.31 | 0.31 | 0.30 | 0.28 | 0.28 | 0.28 | 0.30 | 0.30 | 0.31 | 0.31 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.20 | 0.97 | 0.94 | 0.40 | 1.20 | 0.97 |
| 2013 | 0.22 | 1.79 | 1.51 | 1.19 | 0.56 | 1.79 | 1.51 |
| 2014 | 0.15 | 1.09 | 0.79 | 1.11 | 0.48 | 1.09 | 0.79 |
| 2015 | 1.15 | 1.30 | 1.14 | 1.32 | 0.97 | 1.30 | 1.14 |
| 2016 | -0.27 | -0.77 | -0.98 | -0.50 | -1.02 | -0.77 | -0.98 |
| 2017 | 0.11 | 0.77 | 0.54 | 0.82 | 0.32 | 0.77 | 0.54 |
| 2018 | 0.93 | 0.80 | 0.59 | 1.25 | 0.83 | 0.80 | 0.59 |
| 2019 | -0.07 | -0.44 | -0.61 | -0.51 | -0.92 | -0.44 | -0.61 |
| 2020 | 0.21 | 0.21 | 0.06 | -0.46 | -0.71 | 0.21 | 0.06 |
| 2021 | 0.27 | 0.40 | 0.23 | 0.28 | -0.14 | 0.40 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: 21% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.39% against 1.43%).
- Against the market: long side 0.82% a year (Sharpe 0.51), short side 0.60% (Sharpe 0.44; positive = its names lagged the market); long share 58%. Raw: long 8.69%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.76% | 0.74 | 0.34 |
| mid | 50% | 0.71% | 0.56 | 0.34 |
| high | -3% | -0.04% | -0.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.043% | -3.0% | 525 |
| CVNA@2017-04-28 | CVNA | 0.038% | 2.7% | 903 |
| MAXR@2017-10-10 | MAXR | 0.035% | 2.5% | 756 |
| OCN@2004-01-02 | OCN | 0.035% | 2.5% | 1125 |
| AMC@2013-12-18 | AMC | -0.035% | -2.5% | 1491 |
| NTRA@2015-07-02 | NTRA | 0.034% | 2.4% | 838 |
| OMI@2004-01-02 | OMI | 0.034% | 2.4% | 2367 |
| CDLX@2018-02-09 | CDLX | 0.034% | 2.3% | 588 |
| CONN@2004-01-02 | CONN | 0.034% | 2.3% | 1970 |
| NVDA@2004-01-02 | NVDA | 0.033% | 2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00130 | 230.9% | -0.2991% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00164 | 171.6% | -0.2819% | -2.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00187 | 140.1% | 0.2622% | 1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00090 | 281.1% | 0.2539% | 1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00165 | 146.0% | -0.2413% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00152 | 145.0% | 0.2201% | 1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00182 | 95.2% | -0.1730% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1603% | 1.1% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00178 | 74.3% | -0.1321% | -0.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00143 | 87.3% | 0.1248% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 14% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.10% against 1.16%).
- Against the market: long side 0.75% a year (Sharpe 0.48), short side 0.40% (Sharpe 0.27; positive = its names lagged the market); long share 65%. Raw: long 8.62%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.58% | 0.56 | 0.34 |
| mid | 56% | 0.65% | 0.52 | 0.34 |
| high | -6% | -0.07% | -0.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MAXR@2017-10-10 | MAXR | 0.040% | 3.5% | 756 |
| CONN@2004-01-02 | CONN | 0.037% | 3.2% | 1970 |
| MRNA@2018-12-07 | MRNA | -0.034% | -2.9% | 525 |
| CVNA@2017-04-28 | CVNA | 0.033% | 2.9% | 903 |
| SCST@2004-01-02 | SAIA | 0.033% | 2.8% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.032% | 2.7% | 2517 |
| NTRA@2015-07-02 | NTRA | 0.031% | 2.7% | 838 |
| TDSC@2004-01-02 | DDD | -0.031% | -2.7% | 2434 |
| SIG@2004-11-16 | SIG | 0.030% | 2.6% | 2517 |
| TREE@2008-08-21 | TREE | 0.030% | 2.6% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00154 | 171.6% | -0.2644% | -2.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00155 | 140.1% | 0.2169% | 1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00144 | 146.0% | -0.2105% | -1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00075 | 281.1% | 0.2104% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00121 | 145.0% | 0.1755% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1412% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1325% | -1.1% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00178 | -74.4% | -0.1324% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00100 | 120.1% | 0.1204% | 1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00127 | 91.1% | -0.1159% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.35 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **5,518**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
