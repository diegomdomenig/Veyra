# r2_ma15_overnight_macro_gap__crd

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the CRD term alone (joint exposure), orthogonal to e_on.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 13% / 20% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.13 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -3.29 |
| annual return, net of 5 bps | -1.78% |
| daily turnover | 15.4% |
| cost-model cost a year | 5.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / -0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.37 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.37 |
| residual Sharpe after momentum and reversal | 0.25 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.38 |
| rank IC x 100 | 0.02 | 0.02 |
| IC t-stat | 0.25 | 0.19 |
| P&L t-stat, gross, unsmoothed | 0.81 | 1.21 |
| Sharpe, gross, best-net half-life | 0.26 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 | -0.99 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.25** | 0.10 | -0.05 | 0.09 |
| unsmoothed (h0) | 0.24 | 0.27 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.03 | -0.02 | 0.07 | -0.14 | 0.27 | 0.13 | 0.20 | -0.03 | -0.12 | -0.19 | -0.10 | -0.22 | 0.08 | 0.16 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.24 | 0.24 | -12.39% | 12.50% | 99.2% |
| 2 | -4.92 | 0.10 | -8.93% | 8.85% | 70.3% |
| 5 | -4.08 | -0.23 | -7.01% | 6.38% | 50.7% |
| 10 | -2.71 | 0.02 | -4.54% | 4.32% | 34.3% |
| 20 | -2.01 | 0.22 | -3.29% | 3.39% | 26.9% |
| 40 | -1.44 | 0.18 | -2.32% | 2.35% | 18.7% |
| 60 | -1.13 | 0.26 | -1.78% | 1.94% | 15.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.02 | -0.04 | 0.05 | 0.07 | -0.05 | -0.11 | 0.05 | 0.03 | -0.12 | 0.05 | 0.03 | 0.00 | 0.08 | 0.11 | -0.08 | 0.04 | 0.18 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -0.56 | -2.71 | 1.04 | -7.63 | -0.56 | -2.71 |
| 2013 | -0.14 | -0.37 | -2.17 | -0.59 | -11.32 | -0.37 | -2.17 |
| 2014 | 0.12 | 1.22 | -0.26 | 0.83 | -8.94 | 1.22 | -0.26 |
| 2015 | 0.23 | 1.66 | 0.62 | 0.61 | -5.26 | 1.66 | 0.62 |
| 2016 | -0.24 | -0.73 | -1.79 | -0.53 | -6.91 | -0.73 | -1.79 |
| 2017 | -0.36 | -0.92 | -3.63 | -1.11 | -11.07 | -0.92 | -3.63 |
| 2018 | 0.24 | 0.79 | -0.16 | 0.55 | -7.93 | 0.79 | -0.16 |
| 2019 | 0.08 | 1.26 | 0.11 | -0.06 | -10.77 | 1.26 | 0.11 |
| 2020 | 0.27 | 0.41 | -0.29 | 0.75 | -4.64 | 0.41 | -0.29 |
| 2021 | -0.03 | -0.03 | -2.00 | 0.34 | -6.07 | -0.03 | -2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: -56% of the gross P&L (13% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.47% against 0.40%).
- Against the market: long side 0.89% a year (Sharpe 0.77), short side -0.49% (Sharpe -0.44; positive = its names lagged the market); long share 223%. Raw: long 8.76%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.11% | 0.11 | 0.31 |
| mid | 59% | 0.24% | 0.27 | 0.33 |
| high | 15% | 0.06% | 0.07 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTEN@2004-01-02 | PTEN | 0.085% | 21.2% | 2096 |
| STRP@2013-08-01 |  | 0.068% | 16.8% | 248 |
| GME@2004-01-02 | GME | -0.053% | -13.1% | 2285 |
| CLNE@2007-05-25 | CLNE | 0.051% | 12.7% | 1136 |
| AR@2013-10-10 | AR | 0.051% | 12.7% | 1150 |
| EXEL@2004-01-02 | EXEL | -0.044% | -11.0% | 1659 |
| GTE@2008-04-08 | GTE | -0.040% | -9.9% | 466 |
| CEMP@2012-02-03 | CEMP | 0.040% | 9.8% | 167 |
| LGF.B@2016-12-09 | LGF.B | -0.039% | -9.6% | 21 |
| CCS@2014-06-18 | CCS | -0.038% | -9.5% | 480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00287 | 151.2% | 0.4340% | 10.8% |  |
| 2021-12-02 | PTEN@2004-01-02 | PTEN | 0.08265 | 5.0% | 0.4168% | 10.3% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | 0.01622 | 23.1% | 0.3747% | 9.3% |  |
| 2021-12-14 | NET@2019-09-13 | NET | 0.04087 | -9.0% | -0.3672% | -9.1% |  |
| 2017-08-03 | CZN@2004-01-02 | FTR | 0.02165 | -14.7% | -0.3188% | -7.9% |  |
| 2021-12-02 | LGF.B@2016-12-09 | LGF.B | -0.07821 | 3.8% | -0.3004% | -7.5% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.01179 | 22.5% | 0.2657% | 6.6% |  |
| 2021-12-07 | NET@2019-09-13 | NET | 0.04578 | 5.8% | 0.2654% | 6.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00264 | 95.2% | -0.2514% | -6.2% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | -0.00892 | 27.4% | -0.2444% | -6.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -31% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.38% against 0.36%).
- Against the market: long side 0.93% a year (Sharpe 0.80), short side -0.56% (Sharpe -0.48; positive = its names lagged the market); long share 254%. Raw: long 8.81%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -54% | -0.20% | -0.23 | 0.31 |
| mid | 48% | 0.17% | 0.22 | 0.33 |
| high | 106% | 0.39% | 0.40 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLAY@2014-10-10 | PLAY | -0.054% | -14.8% | 1257 |
| HP@2004-01-02 | HP | 0.044% | 12.2% | 2517 |
| PVAC@2016-12-28 | PVAC | -0.038% | -10.4% | 122 |
| DVN@2004-01-02 | DVN | -0.034% | -9.4% | 2517 |
| NOI@2004-01-02 | NOV | -0.033% | -9.2% | 2517 |
| UAUA@2006-02-02 | UAL | 0.033% | 9.1% | 2517 |
| HAL@2004-01-02 | HAL | 0.031% | 8.6% | 2517 |
| GME@2004-01-02 | GME | -0.030% | -8.2% | 2285 |
| MHO@2004-01-02 | MHO | 0.029% | 7.9% | 2517 |
| AERI@2013-10-25 | AERI | 0.028% | 7.7% | 1404 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00095 | 171.6% | -0.1635% | -4.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00170 | 95.2% | 0.1617% | 4.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00172 | 92.7% | -0.1592% | -4.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00103 | 134.8% | -0.1387% | -3.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1356% | -3.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00092 | 146.0% | -0.1346% | -3.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00147 | 88.3% | 0.1297% | 3.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00085 | 124.5% | 0.1055% | 2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00061 | 172.2% | -0.1051% | -2.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00084 | 120.1% | -0.1012% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.10 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **23,690**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
