# r2_pa15_ou_expected_drift__drift

Extrapolation leg of the OU gap: (m - window mean of X) / sigma_e, large for b near 1 with a drift in the window.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.63 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.32 / -0.73 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.16 / -0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -373% / 13% / 58% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.19 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.63 | -0.55 |
| residual Sharpe after momentum and reversal | -0.32 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.06 |
| rank IC x 100 | 0.17 | 0.22 |
| IC t-stat | 1.19 | 1.45 |
| P&L t-stat, gross, unsmoothed | -1.68 | -1.62 |
| Sharpe, gross, best-net half-life | 0.15 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.81 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **-0.32** | 0.68 | -0.06 | 0.81 |
| unsmoothed (h0) | -0.63 | -0.73 | 0.32 | -0.30 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.12 | 0.04 | -0.04 | -0.10 | 0.85 | 0.03 | 0.31 | 0.28 | -0.32 | -0.33 | -0.25 | -0.24 | 0.24 | 0.81 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.68 | -0.63 | -4.31% | 2.45% | 19.4% |
| 2 | -1.05 | -0.55 | -2.75% | 1.05% | 8.4% |
| 5 | -0.80 | -0.43 | -2.10% | 0.73% | 5.8% |
| 10 | -0.56 | -0.25 | -1.52% | 0.59% | 4.6% |
| 20 | -0.36 | -0.10 | -1.03% | 0.49% | 3.9% |
| 40 | -0.16 | 0.06 | -0.50% | 0.43% | 3.4% |
| 60 | -0.04 | 0.15 | -0.14% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.17 | 0.23 | 0.26 | 0.25 | 0.27 | 0.26 | 0.29 | 0.29 | 0.30 | 0.33 | 0.32 | 0.32 | 0.33 | 0.33 | 0.35 | 0.36 | 0.36 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | -0.70 | -0.92 | -2.19 | -3.50 | -0.70 | -0.92 |
| 2013 | 0.21 | 1.03 | 0.75 | 0.81 | -0.88 | 1.03 | 0.75 |
| 2014 | 0.05 | -0.13 | -0.42 | 0.06 | -1.58 | -0.13 | -0.42 |
| 2015 | 1.06 | 1.07 | 0.87 | 1.51 | 0.24 | 1.07 | 0.87 |
| 2016 | -0.44 | -1.70 | -1.93 | -2.06 | -3.49 | -1.70 | -1.93 |
| 2017 | 0.28 | 0.84 | 0.61 | 0.60 | -0.86 | 0.84 | 0.61 |
| 2018 | 0.88 | 1.45 | 1.26 | 1.17 | -0.14 | 1.45 | 1.26 |
| 2019 | -0.21 | -0.77 | -0.96 | -1.03 | -2.24 | -0.77 | -0.96 |
| 2020 | -0.04 | -0.25 | -0.37 | -1.81 | -2.37 | -0.25 | -0.37 |
| 2021 | 0.24 | 1.01 | 0.84 | -1.45 | -2.50 | 1.01 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -373% of the gross P&L (13% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.54% against 0.51%).
- Against the market: long side 0.62% a year (Sharpe 0.34), short side -0.10% (Sharpe -0.06; positive = its names lagged the market); long share 120%. Raw: long 8.48%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.02% | 0.02 | 0.32 |
| mid | 94% | 0.48% | 0.34 | 0.34 |
| high | 1% | 0.01% | 0.00 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.059% | 11.6% | 2235 |
| PBYI@2012-10-19 | PBYI | -0.044% | -8.7% | 1902 |
| PCYC@2004-01-02 |  | 0.039% | 7.7% | 857 |
| NVDA@2004-01-02 | NVDA | 0.037% | 7.3% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.036% | 7.1% | 1354 |
| ARIA@2004-01-02 |  | 0.036% | 7.0% | 1257 |
| ENPH@2012-03-30 | ENPH | 0.035% | 6.8% | 820 |
| BLUE@2013-06-19 | BLUE | 0.034% | 6.6% | 1818 |
| CCw@2015-06-19 | CC | 0.034% | 6.6% | 1335 |
| SEDG@2015-03-26 | SEDG | 0.032% | 6.3% | 1398 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00129 | 295.4% | -0.3802% | -7.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00246 | 109.7% | -0.2696% | -5.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00189 | 134.8% | 0.2549% | 5.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00188 | 92.7% | 0.1748% | 3.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00166 | 95.2% | 0.1581% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00068 | 230.9% | -0.1565% | -3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00110 | 130.0% | -0.1426% | -2.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00123 | 103.9% | 0.1278% | 2.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00188 | 67.9% | 0.1275% | 2.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00132 | 95.1% | -0.1252% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.63

- Top 1% of name-days: 115% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe -0.64 (return a year -1.61% against -1.61%).
- Against the market: long side -0.68% a year (Sharpe -0.50), short side -0.93% (Sharpe -0.72; positive = its names lagged the market); long share 42%. Raw: long 7.20%, short -8.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.49% | -0.53 | 0.33 |
| mid | 37% | -0.60% | -0.58 | 0.34 |
| high | 33% | -0.52% | -0.42 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.036% | 2.3% | 1392 |
| AVII@2004-01-02 | SRPT | -0.028% | 1.7% | 2162 |
| MNK@2013-07-01 | MNK | 0.027% | -1.7% | 1128 |
| WLL@2004-01-02 | WLL | 0.026% | -1.6% | 1762 |
| NVDA@2004-01-02 | NVDA | 0.026% | -1.6% | 2337 |
| HIBB@2004-01-02 | HIBB | 0.026% | -1.6% | 2423 |
| MU@2004-01-02 | MU | 0.025% | -1.6% | 2395 |
| DXPE@2004-01-02 | DXPE | -0.024% | 1.5% | 1957 |
| ENPH@2012-03-30 | ENPH | 0.024% | -1.5% | 736 |
| STMP@2004-01-02 | STMP | 0.023% | -1.5% | 2279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00108 | 193.5% | 0.2098% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1725% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00100 | 170.8% | -0.1700% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00119 | 130.0% | -0.1550% | 1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00121 | 109.7% | -0.1332% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00089 | 130.4% | -0.1160% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00096 | 120.1% | 0.1155% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00098 | 112.4% | 0.1104% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00045 | 230.9% | -0.1040% | 0.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00121 | 74.1% | 0.0897% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.21 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **29,318**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
