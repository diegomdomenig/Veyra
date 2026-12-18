# r2_nw4_overnight_news_gap_drift__ox_1530_z2_h5

NW2's main on overnight news only: a non-LIST article of any channel in the OVN slot (not earnings) and |z1530[t]| >= 2; z1530[t] at row t, then the full-day z[t] held to t+4, gated.

Family NW, catalogue idea NW4; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.66 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.03 / -0.62 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.16 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 429% / 27% / 201% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.98 |
| IC t-stat (Newey-West, 10 lags) | -1.44 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0058 / -0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.97 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 7.5% |
| cost-model cost a year | 3.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.95% / 2.15% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.19 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.66 | -1.02 |
| residual Sharpe after momentum and reversal | 0.03 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | -0.16 | -0.08 |
| rank IC x 100 | -0.17 | -0.12 |
| IC t-stat | -1.44 | -0.97 |
| P&L t-stat, gross, unsmoothed | -0.97 | -1.58 |
| Sharpe, gross, best-net half-life | 0.05 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.14 |
| best-net half-life | 20 | 40 |
| style R² | 0.27 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.05 | **0.03** | 0.21 | -0.23 | 0.20 |
| unsmoothed (h0) | -0.66 | -0.62 | -0.11 | -0.89 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.38 | -0.31 | -0.05 | -0.07 | 0.04 | -0.34 | 0.31 | 0.23 | -0.12 | 0.27 | 0.00 | -0.09 | 0.03 | -0.03 | -0.08 | 0.27 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | -0.66 | -16.97% | 8.96% | 71.1% |
| 2 | -1.66 | -1.08 | -13.08% | 4.31% | 34.2% |
| 5 | -1.25 | -0.76 | -6.82% | 2.46% | 19.6% |
| 10 | -0.82 | -0.39 | -3.46% | 1.57% | 12.5% |
| 20 | -0.31 | 0.05 | -1.02% | 0.95% | 7.5% |
| 40 | -0.34 | -0.02 | -0.99% | 0.68% | 5.4% |
| 60 | -0.82 | -0.51 | -2.28% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.22 | -0.09 | -0.07 | -0.12 | -0.05 | -0.05 | -0.13 | -0.17 | -0.13 | -0.04 | 0.06 | 0.24 | -0.03 | -0.10 | -0.05 | 0.02 | -0.06 | -0.05 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.09 | 0.55 | 0.22 | 0.37 | -0.36 | 0.55 | 0.22 |
| 2023 | -0.23 | -0.50 | -0.89 | -1.68 | -2.50 | -0.50 | -0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.05

- Top 1% of name-days: 429% of the gross P&L (27% of the absolute contributions); top 10 names: 201%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.49% against 0.18%).
- Against the market: long side -1.95% a year (Sharpe -0.70), short side 2.15% (Sharpe 0.64; positive = its names lagged the market); long share -981%. Raw: long -1.04%, short 1.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1056% | 1.88% | 0.94 | 0.26 |
| mid | -141% | -0.25% | -0.12 | 0.36 |
| high | -815% | -1.45% | -0.73 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RYTM@2017-10-05 | RYTM | 0.514% | 288.4% | 311 |
| SI@2019-11-07 | SI | 0.488% | 273.5% | 202 |
| QURE@2014-02-05 | QURE | 0.421% | 235.9% | 501 |
| EPAM@2012-02-08 | EPAM | -0.398% | -223.2% | 501 |
| TPTX@2019-04-17 |  | 0.377% | 211.7% | 168 |
| SPWRA@2008-09-30 | SPWR | -0.376% | -210.7% | 461 |
| LBIO@2015-02-26 | IOVA | -0.375% | -210.2% | 439 |
| VTYX@2021-10-21 | VTYX | 0.335% | 188.0% | 177 |
| CUTR@2004-03-31 | CUTR | -0.329% | -184.4% | 461 |
| VACQ@2020-11-24 | RKLB | -0.300% | -168.2% | 120 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00546 | 118.4% | 0.6458% | 182.2% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00644 | -83.1% | 0.5353% | 151.1% | yes |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | -0.01188 | 42.3% | -0.5019% | -141.6% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00544 | 82.8% | -0.4499% | -126.9% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00645 | 66.5% | -0.4288% | -121.0% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00478 | -80.6% | 0.3857% | 108.8% | yes |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | -0.00555 | -63.8% | 0.3545% | 100.0% |  |
| 2022-08-09 | NVAX@2004-01-02 | NVAX | -0.01181 | -29.6% | 0.3500% | 98.8% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00428 | 75.9% | 0.3245% | 91.6% |  |
| 2022-06-23 | RDUS@2014-06-06 | RDUS | 0.01491 | 21.7% | 0.3230% | 91.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.66

- Top 1% of name-days: 14% of the gross P&L (15% of the absolute contributions); top 10 names: 101%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -6.50% against -7.79%).
- Against the market: long side -2.14% a year (Sharpe -0.27), short side -5.58% (Sharpe -0.57; positive = its names lagged the market); long share 28%. Raw: long 1.61%, short -9.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | -4.50% | -0.65 | 0.24 |
| mid | 69% | -5.39% | -0.67 | 0.31 |
| high | -27% | 2.10% | 0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -2.623% | 33.7% | 20 |
| BTAI@2018-03-08 | BTAI | -2.512% | 32.2% | 23 |
| SBNY@2004-03-23 |  | 1.843% | -23.6% | 10 |
| RTRX@2014-01-10 | TVTX | -1.839% | 23.6% | 36 |
| SNAP@2017-03-02 | SNAP | -1.758% | 22.6% | 24 |
| AI@2020-12-09 | AI | 1.545% | -19.8% | 14 |
| RSVA@2021-01-05 | ENVX | -1.534% | 19.7% | 35 |
| APLS@2017-11-09 | APLS | 1.483% | -19.0% | 61 |
| NVCR@2015-10-02 | NVCR | -1.306% | 16.8% | 36 |
| AMC@2013-12-18 | AMC | -1.185% | 15.2% | 12 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-04-25 | AXSM@2015-11-19 | AXSM | 0.19790 | -22.0% | -4.3529% | 28.1% |  |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | -0.09127 | 42.3% | -3.8568% | 24.9% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.04822 | -55.0% | 2.6520% | -17.1% |  |
| 2023-02-21 | RTRX@2014-01-10 | TVTX | -0.13287 | 19.5% | -2.5948% | 16.8% |  |
| 2023-08-28 | HE@2004-01-02 | HE | -0.05617 | 44.6% | -2.5063% | 16.2% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.04033 | 58.8% | -2.3722% | 15.3% |  |
| 2022-06-23 | RDUS@2014-06-06 | RDUS | 0.09760 | 21.7% | 2.1142% | -13.6% |  |
| 2022-07-01 | TWOU@2014-03-28 | TWOU | 0.10429 | 17.0% | 1.7731% | -11.4% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.02160 | 81.7% | -1.7651% | 11.4% |  |
| 2023-11-01 | AVII@2004-01-02 | SRPT | -0.12625 | 13.7% | -1.7275% | 11.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.09 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **3,536**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
