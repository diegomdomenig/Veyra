# r2_ps55_rev_gate_illiq_shock__1530_iprev_spread

15:30 Z_3 times the close-panel spread part 2 R(sh) alone.

Family PS, catalogue idea PS55; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.70 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.76 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 14% / 29% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 1.88 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -2.62 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 12.9% |
| cost-model cost a year | 4.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / 1.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.88 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.88 |
| residual Sharpe after momentum and reversal | 0.70 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 1.01 |
| rank IC x 100 | 0.21 | 0.30 |
| IC t-stat | 1.88 | 2.49 |
| P&L t-stat, gross, unsmoothed | 0.67 | 1.18 |
| Sharpe, gross, best-net half-life | 0.69 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.69 | **0.70** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.53 | 0.53 | -0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.13 | -0.06 | 0.06 | 0.00 | -0.05 | -0.04 | -0.02 | 0.04 | 0.12 | 0.04 | 0.09 | 0.02 | -0.06 | 0.04 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.94 | 0.53 | -11.03% | 11.44% | 90.8% |
| 2 | -4.82 | 0.45 | -6.44% | 6.79% | 53.9% |
| 5 | -3.33 | 0.21 | -4.62% | 4.66% | 37.0% |
| 10 | -2.54 | 0.09 | -3.55% | 3.42% | 27.2% |
| 20 | -1.69 | 0.26 | -2.40% | 2.52% | 20.0% |
| 40 | -0.73 | 0.67 | -1.12% | 1.88% | 15.0% |
| 60 | -0.62 | 0.69 | -0.89% | 1.62% | 12.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.13 | 0.13 | 0.02 | -0.03 | 0.09 | -0.00 | 0.04 | 0.03 | 0.05 | -0.01 | -0.11 | -0.00 | 0.02 | -0.10 | 0.03 | 0.06 | -0.04 | 0.14 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.08 | 0.26 | -0.98 | -0.97 | -9.77 | 0.26 | -0.98 |
| 2023 | 0.34 | 1.20 | -0.21 | 2.35 | -8.11 | 1.20 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.69

- Top 1% of name-days: -24% of the gross P&L (14% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.00% against 0.98%).
- Against the market: long side -0.23% a year (Sharpe -0.22), short side 1.25% (Sharpe 1.29; positive = its names lagged the market); long share -22%. Raw: long 0.65%, short 0.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.07% | -0.08 | 0.33 |
| mid | 147% | 1.44% | 1.36 | 0.34 |
| high | -40% | -0.39% | -0.49 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VKTX@2015-04-29 | VKTX | 0.286% | 29.0% | 192 |
| PSAC@2020-09-02 | FFIE | -0.279% | -28.4% | 20 |
| RXDX@2021-03-12 |  | 0.212% | 21.6% | 187 |
| CVNA@2017-04-28 | CVNA | -0.170% | -17.3% | 481 |
| SIGA@2004-01-02 | SIGA | 0.134% | 13.6% | 274 |
| VTYX@2021-10-21 | VTYX | -0.125% | -12.7% | 230 |
| CTRA@2018-11-09 | AMR | 0.119% | 12.1% | 461 |
| APRN@2017-06-29 | APRN | -0.113% | -11.5% | 21 |
| XPDI@2021-04-08 | CORZ | 0.111% | 11.3% | 21 |
| SKYW@2004-01-02 | SKYW | 0.110% | 11.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00941 | 69.3% | 0.6519% | 33.3% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00429 | 82.0% | -0.3519% | -18.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00210 | 165.7% | 0.3475% | 17.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00096 | 259.7% | 0.2490% | 12.7% |  |
| 2023-09-07 | YEXT@2017-04-13 | YEXT | -0.00547 | -27.9% | 0.1524% | 7.8% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | 0.00413 | -35.0% | -0.1445% | -7.4% |  |
| 2023-09-06 | PSAC@2020-09-02 | FFIE | 0.00776 | -18.5% | -0.1439% | -7.4% |  |
| 2022-05-12 | APP@2021-04-15 | APP | 0.00414 | 34.7% | 0.1437% | 7.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00052 | 268.1% | 0.1395% | 7.1% |  |
| 2023-07-20 | GFAI@2021-09-29 | GFAI | -0.00235 | 57.5% | -0.1348% | -6.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -67% of the gross P&L (10% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.78% against 0.66%).
- Against the market: long side 0.65% a year (Sharpe 0.81), short side 0.00% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 1.58%, short -0.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -60% | -0.39% | -0.49 | 0.33 |
| mid | 25% | 0.17% | 0.21 | 0.34 |
| high | 134% | 0.89% | 1.20 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.127% | -19.3% | 501 |
| AMC@2013-12-18 | AMC | 0.111% | 16.8% | 417 |
| AFRM@2021-01-13 | AFRM | -0.103% | -15.6% | 500 |
| CYTK@2004-04-29 | CYTK | -0.092% | -13.9% | 496 |
| VERV@2021-06-17 | VERV | -0.088% | -13.3% | 333 |
| ADPT@2019-06-27 | ADPT | 0.079% | 12.0% | 461 |
| RDFN@2017-07-28 | RDFN | 0.079% | 11.9% | 420 |
| APLS@2017-11-09 | APLS | -0.077% | -11.7% | 501 |
| BTAI@2018-03-08 | BTAI | 0.077% | 11.7% | 419 |
| BILL@2019-12-12 | BILL | 0.072% | 10.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00104 | 198.9% | 0.2066% | 15.8% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00073 | 268.1% | -0.1968% | -15.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00091 | 165.7% | 0.1514% | 11.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00103 | 135.8% | 0.1395% | 10.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00037 | 259.7% | 0.0951% | 7.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00068 | 124.8% | -0.0852% | -6.5% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00098 | 82.5% | -0.0809% | -6.2% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00103 | -74.6% | 0.0771% | 5.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00062 | 118.4% | 0.0731% | 5.6% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00103 | 69.3% | 0.0714% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.18 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **4,306**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
