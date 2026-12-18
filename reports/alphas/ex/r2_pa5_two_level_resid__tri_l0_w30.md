# r2_pa5_two_level_resid__tri_l0_w30

__tri_l0 with a 30-session kernel (plateau check).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.23** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.94 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.30 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 15% / 1% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 11.7% |
| cost-model cost a year | 3.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 1.44% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 0.89 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.80 | 0.56 |
| residual Sharpe after momentum and reversal | 0.94 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 0.93 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 1.10 | 0.88 |
| P&L t-stat, gross, unsmoothed | 1.86 | 1.41 |
| Sharpe, gross, best-net half-life | 1.20 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.23 | **0.94** | 0.01 | 0.31 | 0.30 |
| unsmoothed (h0) | 0.80 | 0.22 | 0.08 | 0.49 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.34 | 0.04 | -0.11 | 0.05 | 0.24 | 0.02 | -0.49 | 0.04 | -0.20 | 0.05 | 0.18 | 0.08 | 0.14 | 0.05 | 0.37 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | 0.80 | -3.48% | 5.12% | 40.6% |
| 2 | -0.54 | 0.80 | -1.16% | 2.62% | 20.8% |
| 5 | -0.22 | 0.93 | -0.44% | 2.10% | 16.6% |
| 10 | 0.07 | 1.11 | 0.14% | 1.85% | 14.7% |
| 20 | 0.25 | 1.19 | 0.52% | 1.67% | 13.3% |
| 40 | 0.38 | 1.23 | 0.82% | 1.54% | 12.2% |
| 60 | 0.41 | 1.20 | 0.90% | 1.47% | 11.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.08 | 0.11 | 0.10 | 0.10 | 0.15 | 0.14 | 0.14 | 0.14 | 0.15 | 0.18 | 0.12 | 0.12 | 0.09 | 0.07 | 0.07 | 0.01 | 0.01 | 0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 2.13 | 0.80 | 1.61 | -3.39 | 2.21 | 1.03 |
| 2013 | -0.01 | 0.12 | -1.35 | 0.52 | -4.59 | 0.06 | -1.28 |
| 2014 | 0.18 | -0.02 | -1.10 | 1.13 | -2.68 | -0.28 | -1.24 |
| 2015 | 0.19 | 1.00 | -0.16 | 1.07 | -2.99 | 0.97 | -0.06 |
| 2016 | -0.28 | 2.10 | 1.01 | -0.38 | -4.49 | 1.91 | 0.92 |
| 2017 | 0.26 | 1.36 | 0.01 | 0.63 | -3.95 | 1.39 | 0.21 |
| 2018 | 0.30 | 0.72 | -0.50 | 2.20 | -2.01 | 0.78 | -0.33 |
| 2019 | -0.40 | 1.88 | 0.66 | -0.91 | -4.49 | 1.84 | 0.75 |
| 2020 | 0.45 | 1.26 | 0.88 | 1.53 | 0.60 | 1.19 | 0.84 |
| 2021 | 0.20 | 3.02 | 2.17 | 1.10 | -1.27 | 3.06 | 2.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.23

- Top 1% of name-days: 54% of the gross P&L (15% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 2.67% against 2.60%).
- Against the market: long side 1.16% a year (Sharpe 0.97), short side 1.42% (Sharpe 1.23; positive = its names lagged the market); long share 45%. Raw: long 9.03%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.64% | 0.67 | 0.34 |
| mid | 38% | 0.98% | 0.90 | 0.34 |
| high | 38% | 0.99% | 1.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLO@2018-10-11 | ALLO | 0.057% | 2.2% | 457 |
| PBYI@2012-10-19 | PBYI | -0.052% | -2.0% | 1864 |
| INSM@2004-01-02 | INSM | 0.049% | 1.9% | 1948 |
| PTCT@2013-06-20 | PTCT | 0.045% | 1.7% | 1738 |
| CLVS@2011-11-16 | CLVS | -0.034% | -1.3% | 1732 |
| MRNA@2018-12-07 | MRNA | -0.034% | -1.3% | 436 |
| STNE@2018-10-25 | STNE | 0.033% | 1.3% | 457 |
| HUBS@2014-10-09 | HUBS | 0.033% | 1.3% | 1486 |
| PLUG@2004-01-02 | PLUG | -0.032% | -1.2% | 289 |
| TALO@2018-05-10 | TALO | -0.032% | -1.2% | 499 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00227 | 295.4% | -0.6698% | -2.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00446 | -75.9% | 0.3387% | 1.3% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | -0.00628 | 45.1% | -0.2830% | -1.1% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00299 | -73.9% | 0.2208% | 0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00160 | 124.5% | 0.1992% | 0.8% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | 0.00549 | 36.0% | 0.1973% | 0.8% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | 0.00408 | 47.2% | 0.1926% | 0.7% |  |
| 2016-04-04 | VA@2014-11-14 | VA | -0.00452 | 41.7% | -0.1885% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00080 | 230.9% | -0.1856% | -0.7% |  |
| 2015-12-01 | TERP@2014-07-18 | TERP | 0.00558 | 32.6% | 0.1819% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 58% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.95% against 1.89%).
- Against the market: long side 0.93% a year (Sharpe 0.75), short side 0.96% (Sharpe 0.77; positive = its names lagged the market); long share 49%. Raw: long 8.81%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.18% | 0.18 | 0.33 |
| mid | 46% | 0.87% | 0.81 | 0.33 |
| high | 45% | 0.85% | 0.87 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.035% | -1.9% | 1393 |
| KOP@2006-02-01 | KOP | 0.031% | 1.6% | 2517 |
| BZH@2004-01-02 | BZH | 0.027% | 1.4% | 2200 |
| RRR@2016-04-27 | RRR | -0.025% | -1.3% | 1087 |
| PLCE@2004-01-02 | PLCE | -0.025% | -1.3% | 2517 |
| NKTR@2004-01-02 | NKTR | -0.024% | -1.3% | 2449 |
| ITMN@2004-01-02 | ITMN | 0.024% | 1.3% | 678 |
| PTCT@2013-06-20 | PTCT | 0.024% | 1.3% | 1713 |
| BAS@2005-12-09 | BAS | 0.024% | 1.3% | 1295 |
| ITG@2004-01-02 |  | -0.024% | -1.3% | 1803 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1806% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1401% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00072 | 170.8% | 0.1234% | 0.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00161 | 74.6% | 0.1198% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00104 | 112.2% | -0.1169% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00109 | 99.8% | 0.1086% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00083 | 130.0% | -0.1076% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 130.4% | 0.1041% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00096 | 108.0% | -0.1039% | -0.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00128 | 81.1% | -0.1035% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.16 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **11,804**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
