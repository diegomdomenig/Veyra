# r2_pa26_sparse_basket_coint__1530_trend

__trend with the spread at 15:30 of t.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.71 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.63 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 11% / -67% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -0.75 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.10 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.63% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.52 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.07 | 0.11 |
| residual Sharpe after momentum and reversal | 0.71 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.57 |
| rank IC x 100 | -0.15 | -0.18 |
| IC t-stat | -0.75 | -0.89 |
| P&L t-stat, gross, unsmoothed | 0.10 | 0.16 |
| Sharpe, gross, best-net half-life | 0.53 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.08 |
| best-net half-life | 40 | 20 |
| style R² | 0.48 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.56 | **0.71** | -0.15 | 0.17 | 0.31 |
| unsmoothed (h0) | 0.07 | -0.04 | -0.01 | 0.29 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.46 | 0.36 | -0.04 | -0.05 | -0.04 | 0.33 | -0.47 | -0.26 | 0.03 | -0.41 | 0.18 | 0.13 | 0.05 | 0.07 | 0.05 | 0.48 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.22 | 0.07 | -4.27% | 4.16% | 33.0% |
| 2 | -1.25 | -0.03 | -2.40% | 2.09% | 16.6% |
| 5 | -0.96 | -0.06 | -1.81% | 1.45% | 11.5% |
| 10 | -0.41 | 0.26 | -0.77% | 1.01% | 8.0% |
| 20 | 0.04 | 0.56 | 0.09% | 0.76% | 6.0% |
| 40 | 0.10 | 0.53 | 0.21% | 0.62% | 4.9% |
| 60 | 0.03 | 0.41 | 0.06% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.33 | -0.31 | -0.31 | -0.25 | -0.25 | -0.18 | -0.24 | -0.16 | -0.15 | -0.13 | -0.09 | -0.11 | -0.04 | -0.02 | 0.00 | -0.06 | -0.09 | -0.05 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.20 | 0.67 | 0.17 | 0.08 | -2.12 | 0.60 | 0.19 |
| 2023 | -0.10 | 0.45 | -0.10 | 0.06 | -2.36 | 0.44 | 0.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.56

- Top 1% of name-days: 70% of the gross P&L (11% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.20% against 1.09%).
- Against the market: long side 0.50% a year (Sharpe 0.45), short side 0.58% (Sharpe 0.56; positive = its names lagged the market); long share 46%. Raw: long 1.43%, short -0.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.08% | -0.10 | 0.32 |
| mid | 104% | 1.13% | 1.08 | 0.34 |
| high | 4% | 0.04% | 0.04 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.161% | -14.8% | 293 |
| FRC@2010-12-09 |  | -0.155% | -14.2% | 308 |
| XMTR@2021-06-30 | XMTR | -0.110% | -10.1% | 364 |
| RYTM@2017-10-05 | RYTM | -0.110% | -10.0% | 421 |
| APP@2021-04-15 | APP | -0.103% | -9.4% | 435 |
| TGTX@2013-05-30 | TGTX | -0.101% | -9.2% | 413 |
| HMST@2012-02-10 | HMST | 0.095% | 8.7% | 256 |
| RXDX@2021-03-12 | RXDX | 0.090% | 8.2% | 171 |
| CUTR@2004-03-31 | CUTR | -0.089% | -8.1% | 355 |
| NINE@2018-01-19 | NINE | -0.088% | -8.0% | 78 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00145 | 118.4% | -0.1714% | -7.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00097 | 165.7% | 0.1614% | 7.4% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00149 | 82.0% | 0.1218% | 5.6% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00117 | 81.8% | 0.0958% | 4.4% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00117 | 79.2% | -0.0923% | -4.2% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00151 | 60.7% | 0.0914% | 4.2% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00111 | 81.7% | -0.0909% | -4.2% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00160 | -56.7% | -0.0905% | -4.2% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00101 | -80.4% | -0.0810% | -3.7% | yes |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00116 | 69.3% | -0.0805% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -4% of the gross P&L (10% of the absolute contributions); top 10 names: -349%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.07% against 0.14%).
- Against the market: long side 0.21% a year (Sharpe 0.17), short side -0.07% (Sharpe -0.07; positive = its names lagged the market); long share 154%. Raw: long 1.14%, short -1.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -608% | -0.84% | -0.87 | 0.31 |
| mid | 1035% | 1.43% | 1.40 | 0.34 |
| high | -327% | -0.45% | -0.44 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.143% | -103.8% | 327 |
| CVNA@2017-04-28 | CVNA | -0.124% | -89.9% | 312 |
| COIN@2021-04-14 | COIN | -0.119% | -86.0% | 367 |
| RETA@2016-05-26 | RETA | 0.101% | 73.4% | 256 |
| TGTX@2013-05-30 | TGTX | -0.101% | -73.2% | 309 |
| APP@2021-04-15 | APP | -0.097% | -70.7% | 301 |
| EVBG@2016-09-16 | EVBG | 0.097% | 70.6% | 455 |
| RYTM@2017-10-05 | RYTM | -0.096% | -69.5% | 309 |
| TPTX@2019-04-17 | TPTX | -0.092% | -66.4% | 52 |
| TTD@2016-09-21 | TTD | 0.091% | 66.2% | 441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00168 | 118.4% | -0.1989% | -72.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00091 | 198.9% | 0.1807% | 65.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00102 | 165.7% | 0.1687% | 61.5% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00157 | 82.0% | 0.1284% | 46.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00036 | 259.7% | -0.0936% | -34.1% |  |
| 2023-03-09 | SI@2019-11-07 | SI | 0.00219 | -42.2% | -0.0922% | -33.6% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00148 | -59.6% | -0.0883% | -32.2% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | 0.00134 | 60.9% | 0.0814% | 29.7% |  |
| 2022-05-27 | LBIO@2015-02-26 | IOVA | -0.00151 | -53.6% | 0.0810% | 29.5% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00098 | -80.4% | -0.0788% | -28.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.01 | -0.35 |

## Trials

Trials in this window, every evaluation counted: **4,390**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
