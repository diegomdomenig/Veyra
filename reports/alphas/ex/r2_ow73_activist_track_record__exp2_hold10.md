# r2_ow73_activist_track_record__exp2_hold10

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; n >= 2, v, HOLD 10.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.33 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.26 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 222% / 54% / 1% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -1.49 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 13.6% |
| cost-model cost a year | 14.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.83% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.26 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.15 | 0.12 |
| residual Sharpe after momentum and reversal | 0.33 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.29 |
| rank IC x 100 | 0.41 | 0.21 |
| IC t-stat | 1.35 | 1.16 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.38 |
| Sharpe, gross, best-net half-life | 0.24 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.11 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.24 | **0.33** | -0.05 | -0.24 | 0.01 |
| unsmoothed (h0) | 0.15 | 0.25 | -0.05 | -0.25 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.05 | -0.08 | 0.09 | -0.01 | -0.06 | -0.03 | 0.12 | 0.01 | 0.08 | 0.03 | -0.00 | 0.00 | 0.02 | -0.02 | 0.03 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.15 | -1.06% | 2.09% | 16.6% |
| 2 | 0.00 | 0.24 | 0.01% | 1.72% | 13.6% |
| 5 | -0.05 | 0.15 | -0.42% | 1.36% | 10.8% |
| 10 | -0.03 | 0.15 | -0.18% | 1.01% | 8.0% |
| 20 | -0.06 | 0.10 | -0.35% | 0.67% | 5.3% |
| 40 | -0.21 | -0.04 | -0.93% | 0.50% | 4.0% |
| 60 | -0.28 | -0.11 | -1.15% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.39 | 0.15 | 0.10 | 0.06 | -0.02 | 0.15 | 0.35 | 0.42 | 0.49 | 0.53 | 0.36 | 0.14 | 0.19 | 0.19 | 0.31 | 0.19 | -0.06 | -0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -0.32 | -0.51 | -1.05 | -1.29 | -0.32 | -0.51 |
| 2013 | 0.51 | -0.54 | -0.95 | 0.42 | -0.04 | -0.54 | -0.95 |
| 2014 | 0.65 | -0.53 | -0.83 | -0.65 | -1.01 | -0.53 | -0.83 |
| 2015 | 1.31 | -0.10 | -0.45 | -0.01 | -0.46 | -0.10 | -0.45 |
| 2016 | -1.54 | 0.78 | 0.63 | 0.50 | 0.27 | 0.78 | 0.63 |
| 2017 | -0.27 | 1.91 | 1.61 | 2.17 | 1.83 | 1.91 | 1.61 |
| 2018 | 0.04 | 1.32 | 0.99 | 1.33 | 0.96 | 1.32 | 0.99 |
| 2019 | 1.12 | 0.27 | 0.04 | 0.06 | -0.20 | 0.27 | 0.04 |
| 2020 | -0.26 | -0.81 | -0.94 | -0.80 | -0.95 | -0.81 | -0.94 |
| 2021 | 3.62 | 0.73 | 0.52 | 0.69 | 0.44 | 0.73 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.24

- Top 1% of name-days: 222% of the gross P&L (54% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 2.13% against 1.91%).
- Against the market: long side 1.16% a year (Sharpe 0.14), short side 0.83% (Sharpe 0.25; positive = its names lagged the market); long share 58%. Raw: long 8.39%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.88% | 0.18 | 0.21 |
| mid | -26% | -0.50% | -0.08 | 0.25 |
| high | 80% | 1.53% | 0.37 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -0.782% | -40.9% | 1805 |
| SWIR@2004-01-02 | SWIR | 0.697% | 36.5% | 1343 |
| GDI@2004-01-02 |  | 0.575% | 30.1% | 296 |
| IDTI@2004-01-02 | IDTI | -0.561% | -29.4% | 1400 |
| AMHC@2004-01-02 | TVTY | 0.508% | 26.6% | 1805 |
| MTW@2004-01-02 | MTW | -0.459% | -24.1% | 1726 |
| BLOX@2012-04-20 |  | 0.430% | 22.5% | 694 |
| TSAI@2004-01-02 | ACIW | 0.402% | 21.1% | 1805 |
| PRSP@2018-06-01 |  | -0.398% | -20.8% | 309 |
| SNX@2004-01-02 | SNX | -0.393% | -20.6% | 1805 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33179 | 24.4% | 8.0835% | 42.4% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.32372 | 17.3% | 5.5938% | 29.3% |  |
| 2020-03-13 | OXY@2004-01-02 | OXY | 0.25980 | 19.9% | 5.1785% | 27.2% |  |
| 2020-04-17 | SWIR@2004-01-02 | SWIR | 0.19919 | 22.6% | 4.5082% | 23.6% |  |
| 2012-07-27 | GDI@2004-01-02 | GDI | 0.42108 | 10.1% | 4.2641% | 22.4% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | 0.24435 | -15.7% | -3.8383% | -20.1% |  |
| 2012-07-20 | GDI@2004-01-02 | GDI | 0.43744 | 7.7% | 3.3629% | 17.6% |  |
| 2012-05-01 | IDTI@2004-01-02 | IDTI | 0.33998 | -9.5% | -3.2367% | -17.0% |  |
| 2019-05-23 | CRZO@2004-01-02 | CRZO | 0.32250 | -9.7% | -3.1437% | -16.5% |  |
| 2014-06-05 | LTM@2004-06-30 | LTM | 0.26701 | -11.7% | -3.1226% | -16.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: 214% of the gross P&L (55% of the absolute contributions); top 10 names: -83%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 1.40% against 1.17%).
- Against the market: long side 0.04% a year (Sharpe 0.01), short side 1.24% (Sharpe 0.39; positive = its names lagged the market); long share 3%. Raw: long 4.58%, short -3.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 184% | 2.16% | 0.45 | 0.17 |
| mid | -253% | -2.97% | -0.53 | 0.20 |
| high | 169% | 1.99% | 0.49 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SWIR@2004-01-02 | SWIR | 1.070% | 91.0% | 1086 |
| PDX@2004-01-02 | MD | -0.948% | -80.7% | 1472 |
| PRSP@2018-06-01 |  | -0.629% | -53.5% | 245 |
| LTM@2004-06-30 |  | -0.501% | -42.7% | 559 |
| IDTI@2004-01-02 | IDTI | -0.488% | -41.6% | 1152 |
| GMS@2016-05-26 | GMS | 0.457% | 38.9% | 587 |
| BWLD@2004-01-02 |  | 0.450% | 38.3% | 954 |
| TRCO@2014-12-05 |  | 0.448% | 38.2% | 585 |
| MTW@2004-01-02 | MTW | -0.439% | -37.4% | 1410 |
| KMT@2004-01-02 | KMT | -0.391% | -33.3% | 1472 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-17 | SWIR@2004-01-02 | SWIR | 0.28053 | 22.6% | 6.3494% | 54.1% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.32374 | 17.3% | 5.5942% | 47.7% |  |
| 2020-03-13 | OXY@2004-01-02 | OXY | 0.25980 | 19.9% | 5.1785% | 44.1% |  |
| 2020-02-20 | PDX@2004-01-02 | MD | 0.18827 | -21.2% | -3.9864% | -34.0% |  |
| 2014-06-05 | LTM@2004-06-30 | LTM | 0.33744 | -11.7% | -3.9462% | -33.6% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | 0.24503 | -15.7% | -3.8490% | -32.8% |  |
| 2012-07-16 | GDI@2004-01-02 | GDI | 0.44481 | -8.6% | -3.8430% | -32.7% |  |
| 2016-07-27 | BWLD@2004-01-02 | BWLD | 0.37137 | 10.0% | 3.7188% | 31.7% |  |
| 2012-07-20 | GDI@2004-01-02 | GDI | 0.48349 | 7.7% | 3.7169% | 31.7% |  |
| 2017-03-01 | TRCO@2014-12-05 | TRCO | 0.40349 | 8.3% | 3.3429% | 28.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.32 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **65,326**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
