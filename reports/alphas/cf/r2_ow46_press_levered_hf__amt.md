# r2_ow46_press_levered_hf__amt

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; numerator only: pressure scaled by the HF stake.

Family OW, catalogue idea OW46; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.69** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.70 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.55 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 18% / 23% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.42 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.19 |
| Sharpe, net, traded one session later | 1.10 |
| Sharpe, net of the cost model ($100M) | 0.39 |
| annual return, net of 5 bps | 4.19% |
| daily turnover | 8.8% |
| cost-model cost a year | 4.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.99% / 3.44% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.69 | 1.32 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.34 | 0.18 |
| residual Sharpe after momentum and reversal | 1.70 | 1.70 |
| Sharpe, gross, returns clipped at ±30% | 1.55 | 1.16 |
| rank IC x 100 | 0.12 | 0.09 |
| IC t-stat | 0.45 | 0.37 |
| P&L t-stat, gross, unsmoothed | 0.42 | 0.25 |
| Sharpe, gross, best-net half-life | 1.65 | 1.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.24 | 0.98 |
| best-net half-life | 40 | 20 |
| style R² | 0.11 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.69 | **1.70** | 0.07 | -0.09 | 0.03 |
| unsmoothed (h0) | 0.34 | 0.39 | -0.05 | -0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.19 | -0.12 | 0.01 | -0.03 | -0.06 | 0.14 | 0.15 | -0.14 | 0.12 | 0.17 | 0.14 | 0.15 | 0.12 | -0.08 | 0.11 | 0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | 0.34 | -4.89% | 5.64% | 44.8% |
| 2 | -0.34 | 0.71 | -0.99% | 2.80% | 22.2% |
| 5 | 0.29 | 1.08 | 0.85% | 2.09% | 16.6% |
| 10 | 0.80 | 1.44 | 2.46% | 1.68% | 13.3% |
| 20 | 1.19 | 1.69 | 3.81% | 1.35% | 10.7% |
| 40 | 1.24 | 1.65 | 4.19% | 1.11% | 8.8% |
| 60 | 0.86 | 1.26 | 2.71% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.30 | 0.18 | -0.14 | 0.03 | 0.16 | 0.38 | 0.42 | 0.36 | 0.22 | 0.33 | 0.34 | 0.31 | 0.49 | 0.39 | 0.39 | 0.09 | 0.08 | 0.04 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.09 | 1.83 | 1.34 | -0.19 | -2.26 | 2.07 | 1.66 |
| 2023 | 0.33 | 1.52 | 1.02 | 0.94 | -1.00 | 1.20 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.69

- Top 1% of name-days: 70% of the gross P&L (18% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 1.55 (return a year 4.50% against 5.40%).
- Against the market: long side 1.50% a year (Sharpe 0.45), short side 3.76% (Sharpe 0.92; positive = its names lagged the market); long share 29%. Raw: long 2.44%, short 2.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.63% | 0.71 | 0.38 |
| mid | 31% | 1.69% | 1.00 | 0.35 |
| high | 39% | 2.08% | 1.61 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.611% | 11.3% | 210 |
| PSAC@2020-09-02 | FFIE | -0.253% | -4.7% | 15 |
| OM@2020-09-15 | OM | 0.248% | 4.6% | 142 |
| CRTX@2019-05-09 | CRTX | -0.232% | -4.3% | 34 |
| CDLX@2018-02-09 | CDLX | 0.226% | 4.2% | 293 |
| CVNA@2017-04-28 | CVNA | 0.217% | 4.0% | 481 |
| BBIO@2019-06-27 | BBIO | 0.216% | 4.0% | 501 |
| SI@2019-11-07 | SI | 0.205% | 3.8% | 314 |
| RSVA@2021-01-05 | ENVX | 0.201% | 3.7% | 495 |
| MQ@2021-06-09 | MQ | -0.200% | -3.7% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.01044 | 135.8% | 1.4178% | 13.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00194 | 198.9% | 0.3853% | 3.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00232 | 165.7% | 0.3839% | 3.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00117 | 259.7% | 0.3040% | 2.8% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00440 | 65.7% | -0.2892% | -2.7% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00260 | -80.4% | 0.2091% | 1.9% | yes |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00265 | 75.9% | 0.2013% | 1.9% |  |
| 2023-10-04 | NUVL@2021-07-29 | NUVL | -0.00562 | 35.6% | -0.1998% | -1.9% |  |
| 2022-01-26 | CRTX@2019-05-09 | CRTX | 0.00588 | -31.5% | -0.1848% | -1.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00145 | 118.4% | -0.1713% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 54% of the gross P&L (16% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.68% against 1.00%).
- Against the market: long side 0.16% a year (Sharpe 0.05), short side 0.84% (Sharpe 0.25; positive = its names lagged the market); long share 16%. Raw: long 1.08%, short -0.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -124% | -1.24% | -0.56 | 0.39 |
| mid | 189% | 1.89% | 1.24 | 0.35 |
| high | 35% | 0.35% | 0.32 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.307% | 30.6% | 210 |
| MRTX@2013-07-15 | MRTX | -0.268% | -26.8% | 501 |
| RXDX@2021-03-12 |  | 0.247% | 24.6% | 173 |
| NSTG@2013-06-26 | NSTG | -0.230% | -23.0% | 376 |
| GOSS@2019-02-08 | GOSS | -0.216% | -21.5% | 252 |
| QURE@2014-02-05 | QURE | -0.188% | -18.8% | 501 |
| INBX@2020-08-19 | INBX | 0.188% | 18.8% | 265 |
| DCPH@2017-09-28 | DCPH | -0.168% | -16.8% | 501 |
| FHC@2007-07-09 | VERU | 0.165% | 16.5% | 179 |
| FSLY@2019-05-17 | FSLY | 0.165% | 16.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00279 | 135.8% | 0.3786% | 19.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00219 | 165.7% | 0.3629% | 18.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00095 | 259.7% | -0.2459% | -12.3% |  |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | 0.00449 | 42.3% | 0.1898% | 9.5% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00231 | -80.4% | 0.1861% | 9.3% | yes |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00191 | 97.0% | -0.1852% | -9.3% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00155 | 118.4% | 0.1837% | 9.2% |  |
| 2023-10-13 | OM@2020-09-15 | OM | -0.00365 | -49.9% | 0.1822% | 9.1% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00067 | 268.1% | 0.1797% | 9.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00085 | 198.9% | 0.1692% | 8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.26 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **3,368**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
