# r2_pa32_fresh_divergence__1530_z_d3

__1530_z with the age decay at 3 sessions.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.33 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.20 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 322% / 11% / -27% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -0.80 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.91 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / 0.72% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.38 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.02 | 0.37 |
| residual Sharpe after momentum and reversal | 0.33 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.38 |
| rank IC x 100 | -0.18 | -0.14 |
| IC t-stat | -0.80 | -0.50 |
| P&L t-stat, gross, unsmoothed | 0.04 | 0.64 |
| Sharpe, gross, best-net half-life | 0.14 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.88 | 0.94 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.19 | **0.33** | -0.29 | 0.49 | 0.70 |
| unsmoothed (h0) | 0.02 | -0.02 | -0.23 | 0.51 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.44 | 0.35 | -0.11 | -0.02 | -0.01 | 0.32 | -0.86 | -0.19 | -0.05 | -0.40 | 0.15 | 0.15 | -0.04 | 0.09 | -0.10 | 0.88 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.40 | 0.02 | -7.37% | 7.19% | 57.0% |
| 2 | -0.91 | 0.19 | -2.90% | 3.24% | 25.7% |
| 5 | -0.52 | 0.15 | -1.70% | 1.93% | 15.3% |
| 10 | -0.30 | 0.14 | -1.05% | 1.28% | 10.2% |
| 20 | -0.16 | 0.14 | -0.61% | 0.87% | 6.9% |
| 40 | -0.08 | 0.14 | -0.33% | 0.64% | 5.1% |
| 60 | -0.06 | 0.14 | -0.25% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.30 | -0.15 | -0.35 | -0.27 | -0.30 | -0.10 | -0.17 | -0.26 | -0.26 | -0.17 | -0.18 | -0.09 | -0.06 | -0.14 | -0.16 | -0.02 | -0.21 | -0.19 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.29 | 0.02 | -1.00 | -0.40 | -2.68 | 0.35 | 0.15 |
| 2023 | -0.07 | 0.39 | -0.81 | 0.56 | -2.08 | -0.11 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.19

- Top 1% of name-days: 322% of the gross P&L (11% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.62% against 0.59%).
- Against the market: long side 0.03% a year (Sharpe 0.02), short side 0.57% (Sharpe 0.35; positive = its names lagged the market); long share 5%. Raw: long 0.96%, short -0.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -136% | -0.80% | -0.69 | 0.32 |
| mid | 168% | 0.99% | 0.80 | 0.33 |
| high | 68% | 0.40% | 0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.123% | 20.8% | 493 |
| APPY@2007-08-28 | RIOT | -0.114% | -19.4% | 410 |
| RUBI@2014-04-02 | MGNI | 0.107% | 18.2% | 501 |
| LASR@2018-04-26 | LASR | -0.104% | -17.6% | 501 |
| BIGC@2020-08-05 | BIGC | 0.103% | 17.4% | 501 |
| TMDX@2019-05-02 | TMDX | -0.100% | -16.9% | 501 |
| TTD@2016-09-21 | TTD | 0.091% | 15.4% | 501 |
| RYTM@2017-10-05 | RYTM | -0.090% | -15.2% | 421 |
| RETA@2016-05-26 | RETA | -0.090% | -15.2% | 406 |
| SMCI@2007-03-29 | SMCI | -0.089% | -15.0% | 372 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00087 | 268.1% | 0.2324% | 19.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00115 | 124.8% | 0.1438% | 12.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00064 | 198.9% | -0.1271% | -10.8% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00144 | 87.5% | -0.1258% | -10.7% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00074 | 165.7% | 0.1232% | 10.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00129 | 82.8% | -0.1069% | -9.1% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00133 | -74.6% | -0.0989% | -8.4% |  |
| 2022-03-09 | BMBL@2021-02-11 | BMBL | 0.00193 | 41.9% | 0.0811% | 6.9% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00118 | 66.3% | 0.0785% | 6.7% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00109 | 69.4% | 0.0756% | 6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: 2598% of the gross P&L (12% of the absolute contributions); top 10 names: -305%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.13% against 0.07%).
- Against the market: long side -0.50% a year (Sharpe -0.26), short side 0.57% (Sharpe 0.37; positive = its names lagged the market); long share -734%. Raw: long 0.43%, short -0.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -894% | -0.62% | -0.51 | 0.32 |
| mid | 1026% | 0.71% | 0.59 | 0.33 |
| high | -32% | -0.02% | -0.02 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.112% | -161.3% | 495 |
| LASR@2018-04-26 | LASR | -0.111% | -159.1% | 501 |
| BIGC@2020-08-05 | BIGC | 0.109% | 157.3% | 501 |
| RUBI@2014-04-02 | MGNI | 0.109% | 156.1% | 501 |
| APP@2021-04-15 | APP | -0.106% | -153.1% | 412 |
| CDNA@2014-07-17 | CDNA | -0.106% | -152.2% | 501 |
| ASAN@2020-09-30 | ASAN | 0.103% | 147.7% | 501 |
| LPSN@2004-01-02 | LPSN | 0.101% | 145.4% | 302 |
| CHRS@2014-11-06 | CHRS | -0.100% | -144.1% | 355 |
| BAND@2017-11-10 | BAND | -0.099% | -142.1% | 493 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00065 | 268.1% | 0.1740% | 125.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00119 | 124.8% | 0.1484% | 107.4% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00166 | 65.7% | -0.1093% | -79.1% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00122 | 87.5% | -0.1071% | -77.5% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00126 | 81.7% | 0.1033% | 74.8% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00117 | 82.5% | -0.0968% | -70.1% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00115 | 82.8% | -0.0955% | -69.1% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | 0.00145 | 65.6% | 0.0953% | 68.9% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00125 | 71.8% | -0.0900% | -65.1% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00129 | 69.4% | 0.0893% | 64.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.22 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **5,510**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
