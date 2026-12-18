# r2_fc1_growth_accel_sur__shrink

Revenue acceleration over sd + the session's cross-sectional median sd (the own-history scale shrunk toward the typical one; between the main score and __raw).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 4.57 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.50 |
| residual Sharpe after momentum and reversal | 0.53 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.51 |
| rank IC x 100 | 0.35 | 0.40 |
| IC t-stat | 4.57 | 4.41 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.46 |
| Sharpe, gross, best-net half-life | 0.52 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.53** | 0.13 | -0.02 | 0.17 |
| unsmoothed (h0) | 0.59 | 0.53 | 0.13 | -0.02 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.11 | 0.04 | -0.02 | 0.00 | -0.06 | 0.59 | -0.02 | 0.08 | 0.18 | -0.19 | -0.20 | -0.13 | -0.08 | 0.18 | 0.41 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.59 | -0.39% | 0.97% | 7.7% |
| 2 | -0.28 | 0.37 | -0.41% | 0.70% | 5.5% |
| 5 | -0.30 | 0.24 | -0.47% | 0.59% | 4.6% |
| 10 | -0.18 | 0.27 | -0.29% | 0.50% | 4.0% |
| 20 | 0.02 | 0.42 | 0.04% | 0.45% | 3.6% |
| 40 | 0.16 | 0.50 | 0.30% | 0.41% | 3.3% |
| 60 | 0.21 | 0.52 | 0.41% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.32 | 0.32 | 0.31 | 0.31 | 0.32 | 0.31 | 0.30 | 0.30 | 0.29 | 0.30 | 0.29 | 0.29 | 0.28 | 0.29 | 0.29 | 0.27 | 0.29 | 0.31 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.49 | -0.51 | 0.49 | -0.51 | 2.01 | 1.59 |
| 2013 | 0.44 | 0.95 | -0.27 | 0.95 | -0.27 | 0.33 | -0.18 |
| 2014 | 0.26 | 0.50 | -0.73 | 0.50 | -0.73 | 1.75 | 1.25 |
| 2015 | 0.58 | 1.91 | 0.98 | 1.91 | 0.98 | 1.03 | 0.70 |
| 2016 | 0.38 | 0.08 | -1.05 | 0.08 | -1.05 | -0.47 | -0.85 |
| 2017 | 0.24 | 1.29 | 0.24 | 1.29 | 0.24 | 1.46 | 1.07 |
| 2018 | 0.46 | 0.96 | -0.03 | 0.96 | -0.03 | -0.70 | -1.12 |
| 2019 | 0.26 | 0.47 | -0.45 | 0.47 | -0.45 | -0.33 | -0.66 |
| 2020 | 0.16 | -0.25 | -0.80 | -0.25 | -0.80 | -0.19 | -0.38 |
| 2021 | 0.56 | 0.69 | -0.04 | 0.69 | -0.04 | 1.72 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -63% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.81% against 0.84%).
- Against the market: long side 1.00% a year (Sharpe 1.01), short side -0.16% (Sharpe -0.16; positive = its names lagged the market); long share 119%. Raw: long 8.87%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.47% | 0.62 | 0.32 |
| mid | 34% | 0.28% | 0.37 | 0.34 |
| high | 10% | 0.09% | 0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | -0.041% | -4.8% | 295 |
| MRO@2004-01-02 | MRO | 0.039% | 4.6% | 2293 |
| CWEI@2004-01-02 |  | 0.037% | 4.4% | 988 |
| AIR@2004-01-02 | AIR | -0.036% | -4.2% | 2280 |
| SIG@2004-11-16 | SIG | 0.034% | 4.1% | 2267 |
| BBBY@2004-01-02 | BBBY | -0.034% | -4.0% | 2327 |
| UNXLD@2010-12-10 | UNXL | -0.034% | -4.0% | 392 |
| BE@2018-07-25 | BE | -0.033% | -4.0% | 474 |
| PTCT@2013-06-20 | PTCT | -0.033% | -4.0% | 1609 |
| RUBI@2014-04-02 | MGNI | 0.033% | 3.9% | 842 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00141 | 151.2% | 0.2133% | 2.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00191 | 98.0% | 0.1867% | 2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00109 | 168.1% | -0.1835% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 230.9% | 0.1748% | 2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00150 | 114.4% | 0.1720% | 2.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00126 | 120.1% | -0.1517% | -1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00162 | 83.0% | -0.1341% | -1.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00138 | 95.1% | -0.1310% | -1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00112 | 112.2% | 0.1252% | 1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00091 | 134.8% | -0.1223% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.37 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **57,500**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
