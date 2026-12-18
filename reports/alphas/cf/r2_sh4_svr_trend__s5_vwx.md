# r2_sh4_svr_trend__s5_vwx

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (5, 63), volume-weighted short window, the earnings-reaction days out.

Family SH, catalogue idea SH4; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.24** |
| Sharpe, gross, unsmoothed | -1.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.25 / -1.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.34 / -1.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 14% / -0% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -1.33 |
| IC t-stat (Newey-West, 10 lags) | -1.74 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -1.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 7.1% |
| cost-model cost a year | 2.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 1.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 0.69 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -1.41 | -1.29 |
| residual Sharpe after momentum and reversal | 1.25 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 0.74 |
| rank IC x 100 | -0.22 | -0.23 |
| IC t-stat | -1.74 | -1.51 |
| P&L t-stat, gross, unsmoothed | -1.97 | -1.75 |
| Sharpe, gross, best-net half-life | 1.24 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.24 | **1.25** | 0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | -1.41 | -1.45 | 0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.20 | -0.14 | 0.06 | -0.04 | -0.24 | -0.03 | 0.06 | -0.13 | 0.26 | -0.14 | 0.03 | -0.02 | -0.00 | -0.17 | 0.19 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.44 | -1.41 | -6.94% | 4.89% | 38.8% |
| 2 | -3.42 | -0.99 | -4.44% | 2.91% | 23.1% |
| 5 | -1.98 | -0.48 | -2.70% | 1.80% | 14.3% |
| 10 | -1.18 | 0.01 | -1.62% | 1.39% | 11.0% |
| 20 | -0.44 | 0.55 | -0.62% | 1.12% | 8.9% |
| 40 | 0.01 | 0.83 | 0.01% | 0.96% | 7.6% |
| 60 | 0.52 | 1.24 | 0.83% | 0.90% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.13 | -0.11 | -0.04 | -0.07 | -0.03 | -0.02 | 0.02 | 0.06 | 0.06 | 0.11 | 0.10 | 0.09 | 0.03 | 0.04 | 0.06 | 0.09 | 0.17 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.09 | 1.32 | 0.63 | -0.75 | -4.55 | 1.32 | 0.63 |
| 2023 | -0.34 | 1.14 | 0.39 | -2.18 | -6.50 | 1.14 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.24

- Top 1% of name-days: -12% of the gross P&L (14% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 2.01% against 1.98%).
- Against the market: long side 0.57% a year (Sharpe 0.53), short side 1.41% (Sharpe 1.11; positive = its names lagged the market); long share 29%. Raw: long 1.46%, short 0.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.66% | 0.53 | 0.35 |
| mid | 23% | 0.46% | 0.42 | 0.33 |
| high | 44% | 0.86% | 0.90 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOTV@2021-02-01 | FRGE | 0.197% | 9.9% | 64 |
| CENX@2004-01-02 | CENX | -0.168% | -8.5% | 480 |
| IMGN@2004-01-02 | IMGN | 0.165% | 8.3% | 210 |
| CRTX@2019-05-09 | CRTX | -0.152% | -7.7% | 39 |
| VTYX@2021-10-21 | VTYX | -0.145% | -7.3% | 230 |
| XPDI@2021-04-08 | CORZ | -0.143% | -7.2% | 21 |
| INDO@2019-12-19 | INDO | 0.122% | 6.2% | 169 |
| NNOX@2020-08-21 | NNOX | -0.121% | -6.1% | 125 |
| RNA@2020-06-12 | RNA | 0.120% | 6.1% | 210 |
| RETA@2016-05-26 |  | 0.118% | 6.0% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00250 | 135.8% | 0.3398% | 8.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00149 | 165.7% | -0.2462% | -6.3% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00322 | -54.4% | 0.1751% | 4.5% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00168 | 99.7% | -0.1670% | -4.2% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | -0.00281 | -56.7% | 0.1595% | 4.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00065 | 198.9% | 0.1299% | 3.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00049 | 259.7% | 0.1263% | 3.2% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00154 | 79.2% | -0.1216% | -3.1% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00122 | 97.0% | -0.1186% | -3.0% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00175 | 66.3% | 0.1158% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.41

- Top 1% of name-days: 57% of the gross P&L (10% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe -1.48 (return a year -1.74% against -1.79%).
- Against the market: long side -0.36% a year (Sharpe -0.46), short side -1.42% (Sharpe -1.77; positive = its names lagged the market); long share 20%. Raw: long 0.57%, short -2.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | -1.04% | -1.16 | 0.34 |
| mid | 33% | -0.59% | -0.64 | 0.34 |
| high | 9% | -0.16% | -0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.141% | 7.8% | 441 |
| EBIX@2004-01-02 | EBIX | -0.125% | 7.0% | 442 |
| VTYX@2021-10-21 | VTYX | -0.119% | 6.7% | 209 |
| SNTA@2007-02-06 | MDGL | 0.109% | -6.1% | 461 |
| MARA@2014-07-28 | MARA | 0.103% | -5.8% | 441 |
| RETA@2016-05-26 |  | 0.102% | -5.7% | 403 |
| OMI@2004-01-02 | OMI | 0.094% | -5.2% | 461 |
| TMDX@2019-05-02 | TMDX | -0.090% | 5.0% | 461 |
| BBBY@2004-01-02 | BBBY | -0.088% | 4.9% | 175 |
| TWST@2018-10-31 | TWST | -0.085% | 4.8% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00083 | 268.1% | 0.2214% | -6.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00103 | 198.9% | 0.2041% | -5.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00051 | 259.7% | 0.1322% | -3.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00086 | 118.4% | -0.1019% | 2.9% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00123 | -80.6% | -0.0995% | 2.8% | yes |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00121 | -80.4% | -0.0975% | 2.7% | yes |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00145 | 65.6% | -0.0949% | 2.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00068 | 135.8% | -0.0922% | 2.6% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00135 | 68.4% | -0.0920% | 2.6% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00091 | 99.7% | -0.0904% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.06 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **4,432**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
