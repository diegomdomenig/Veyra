# r2_sh79_flow_in_constrained_names__inv_steep_xflow

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; the inverted steep weight on CI without its flow component: -M_10(a) * 2 * (0.5 - xr(CI)), all names.

Family SH, catalogue idea SH79; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | -1.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.69 / -1.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.69 / -0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 12% / 23% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -1.37 |
| IC t-stat (Newey-West, 10 lags) | -1.82 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.66% / -0.73% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -1.03 | -0.91 |
| residual Sharpe after momentum and reversal | 0.69 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.35 |
| rank IC x 100 | -0.22 | -0.22 |
| IC t-stat | -1.82 | -1.58 |
| P&L t-stat, gross, unsmoothed | -1.57 | -1.31 |
| Sharpe, gross, best-net half-life | 0.66 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.69** | -0.02 | -0.01 | 0.01 |
| unsmoothed (h0) | -1.03 | -1.11 | 0.04 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.11 | -0.00 | 0.06 | 0.00 | 0.02 | -0.11 | -0.01 | -0.24 | 0.10 | -0.11 | 0.05 | -0.09 | 0.02 | -0.14 | 0.17 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.58 | -1.03 | -3.84% | 2.50% | 19.9% |
| 2 | -2.49 | -0.86 | -2.85% | 1.63% | 12.9% |
| 5 | -1.92 | -0.63 | -2.29% | 1.31% | 10.4% |
| 10 | -1.29 | -0.19 | -1.58% | 1.11% | 8.8% |
| 20 | -0.93 | 0.02 | -1.14% | 0.92% | 7.3% |
| 40 | -0.56 | 0.28 | -0.70% | 0.80% | 6.4% |
| 60 | -0.08 | 0.66 | -0.11% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.20 | -0.21 | -0.10 | -0.09 | -0.05 | -0.09 | -0.05 | -0.08 | -0.07 | -0.07 | -0.07 | -0.08 | -0.08 | -0.04 | -0.06 | -0.03 | 0.04 | 0.06 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.15 | 1.02 | 0.30 | -1.09 | -3.57 | 1.02 | 0.30 |
| 2023 | -0.30 | 0.24 | -0.52 | -0.97 | -3.65 | 0.24 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: 89% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 0.88% against 0.89%).
- Against the market: long side 1.66% a year (Sharpe 1.38), short side -0.73% (Sharpe -0.62; positive = its names lagged the market); long share 178%. Raw: long 2.54%, short -1.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.34% | 0.35 | 0.34 |
| mid | -47% | -0.42% | -0.50 | 0.31 |
| high | 108% | 0.97% | 1.41 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.223% | 25.0% | 210 |
| CENX@2004-01-02 | CENX | -0.149% | -16.7% | 480 |
| WFRD@2021-06-02 | WFRD | -0.103% | -11.6% | 397 |
| PRTA@2012-12-21 | PRTA | 0.087% | 9.8% | 501 |
| SHC@2020-11-20 | SHC | -0.087% | -9.7% | 312 |
| USM@2004-01-02 | USM | 0.083% | 9.3% | 501 |
| AOSL@2010-04-29 | AOSL | 0.081% | 9.1% | 480 |
| ACVA@2021-03-24 | ACVA | -0.081% | -9.0% | 376 |
| PUMP@2017-03-17 | PUMP | 0.078% | 8.8% | 397 |
| WOW@2017-05-25 | WOW | 0.071% | 7.9% | 357 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00257 | 135.8% | 0.3491% | 19.7% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00192 | 99.7% | -0.1911% | -10.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00101 | 165.7% | -0.1670% | -9.4% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00147 | 92.9% | 0.1369% | 7.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00039 | 268.1% | -0.1057% | -6.0% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00124 | 81.8% | -0.1019% | -5.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00084 | 118.4% | -0.0999% | -5.6% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00147 | 66.3% | 0.0974% | 5.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00035 | 259.7% | 0.0919% | 5.2% |  |
| 2022-06-09 | AMPH@2014-06-25 | AMPH | -0.00432 | -21.2% | 0.0915% | 5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.03

- Top 1% of name-days: 39% of the gross P&L (9% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe -0.99 (return a year -1.02% against -1.10%).
- Against the market: long side 0.62% a year (Sharpe 0.40), short side -1.72% (Sharpe -1.26; positive = its names lagged the market); long share -57%. Raw: long 0.86%, short -1.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | -0.62% | -0.82 | 0.31 |
| mid | 58% | -0.64% | -0.87 | 0.28 |
| high | -15% | 0.16% | 0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SHC@2020-11-20 | SHC | -0.082% | 7.5% | 276 |
| PRTA@2012-12-21 | PRTA | 0.072% | -6.6% | 465 |
| WWW@2004-01-02 | WWW | -0.071% | 6.5% | 465 |
| USM@2004-01-02 | USM | 0.071% | -6.4% | 465 |
| OMI@2004-01-02 | OMI | 0.070% | -6.4% | 465 |
| EPAM@2012-02-08 | EPAM | 0.069% | -6.2% | 465 |
| ZS@2018-03-16 | ZS | 0.065% | -5.9% | 465 |
| FROG@2020-09-16 | FROG | -0.061% | 5.6% | 465 |
| UNFI@2004-01-02 | UNFI | 0.060% | -5.5% | 465 |
| PARR@2014-07-22 | PARR | -0.059% | 5.4% | 465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | USM@2004-01-02 | USM | 0.00111 | 92.9% | 0.1036% | -4.7% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00100 | 99.7% | -0.1000% | 4.6% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00078 | 118.4% | -0.0927% | 4.2% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00023 | 268.1% | 0.0626% | -2.9% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00077 | -80.4% | -0.0616% | 2.8% | yes |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00093 | 65.6% | -0.0607% | 2.8% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00098 | -60.9% | 0.0596% | -2.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00066 | 87.5% | 0.0579% | -2.6% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00066 | 87.8% | -0.0577% | 2.6% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | -0.00097 | -56.7% | 0.0549% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | -0.31 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **6,252**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
