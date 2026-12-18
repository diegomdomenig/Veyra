# r2_ps31_ats_signed_move__1530_perp_k1

__1530_perp with k = 1.

Family PS, catalogue idea PS31; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.73** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.73 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.82 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / -35% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 0.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.10 |
| Sharpe, net, traded one session later | -1.87 |
| Sharpe, net of the cost model ($100M) | -4.08 |
| annual return, net of 5 bps | -3.90% |
| daily turnover | 17.8% |
| cost-model cost a year | 6.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.91% / -0.45% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.62 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.19 | -0.28 |
| residual Sharpe after momentum and reversal | 0.73 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.70 |
| rank IC x 100 | 0.06 | 0.02 |
| IC t-stat | 0.55 | 0.14 |
| P&L t-stat, gross, unsmoothed | -0.26 | -0.38 |
| Sharpe, gross, best-net half-life | -0.68 | -0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.90 | -1.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.73 | **0.73** | -0.02 | 0.13 | 0.14 |
| unsmoothed (h0) | -0.19 | -0.20 | -0.01 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.41 | 0.32 | 0.07 | 0.00 | 0.41 | -0.26 | -0.23 | 0.17 | -0.31 | 0.02 | -0.15 | -0.35 | -0.20 | 0.25 | 0.41 | -2.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.61 | -0.19 | -17.10% | 16.59% | 131.7% |
| 2 | -6.10 | 0.73 | -9.17% | 10.02% | 79.5% |
| 5 | -4.21 | 0.40 | -6.46% | 6.82% | 54.1% |
| 10 | -3.23 | 0.02 | -5.18% | 4.95% | 39.3% |
| 20 | -2.63 | -0.38 | -4.48% | 3.59% | 28.5% |
| 40 | -2.32 | -0.78 | -4.36% | 2.64% | 21.0% |
| 60 | -1.90 | -0.68 | -3.90% | 2.25% | 17.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.02 | 0.12 | 0.00 | -0.20 | 0.13 | 0.07 | -0.07 | -0.05 | -0.16 | -0.02 | 0.03 | -0.04 | -0.09 | -0.05 | -0.14 | -0.02 | -0.08 | 0.23 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.01 | -0.30 | -6.97 | -0.77 | -12.41 | -2.02 | -3.11 |
| 2023 | 0.14 | 1.82 | -5.20 | 0.48 | -12.90 | 1.10 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.73

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.17% against 1.09%).
- Against the market: long side 0.19% a year (Sharpe 0.18), short side 0.91% (Sharpe 1.25; positive = its names lagged the market); long share 18%. Raw: long 1.12%, short -0.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | -0.39% | -0.40 | 0.34 |
| mid | 91% | 1.00% | 1.16 | 0.34 |
| high | 44% | 0.48% | 0.54 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.138% | 12.6% | 146 |
| VRX@2004-01-02 | BHC | -0.111% | -10.2% | 478 |
| HMST@2012-02-10 | HMST | -0.109% | -10.0% | 461 |
| CVAC@2020-08-14 | CVAC | -0.108% | -9.9% | 501 |
| SILK@2019-04-04 | SILK | -0.105% | -9.6% | 501 |
| SI@2019-11-07 | SI | 0.098% | 8.9% | 314 |
| SWTX@2019-09-13 | SWTX | -0.095% | -8.7% | 465 |
| VTYX@2021-10-21 | VTYX | -0.094% | -8.6% | 195 |
| PTEN@2004-01-02 | PTEN | 0.091% | 8.4% | 487 |
| YNDX@2011-05-24 |  | -0.091% | -8.4% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00123 | 165.7% | 0.2041% | 9.4% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00178 | 81.7% | 0.1458% | 6.7% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00160 | -80.6% | -0.1286% | -5.9% | yes |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00140 | 82.0% | 0.1151% | 5.3% |  |
| 2022-02-28 | YNDX@2011-05-24 |  | 0.00200 | -55.0% | -0.1101% | -5.1% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00178 | -61.8% | -0.1101% | -5.1% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00123 | -83.1% | 0.1021% | 4.7% | yes |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00038 | 268.1% | -0.1015% | -4.7% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00142 | -70.5% | -0.1004% | -4.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00037 | 259.7% | 0.0967% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: 139% of the gross P&L (10% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.09% against -0.26%).
- Against the market: long side 0.02% a year (Sharpe 0.02), short side -0.27% (Sharpe -0.35; positive = its names lagged the market); long share -7%. Raw: long 0.95%, short -1.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 282% | -0.72% | -0.76 | 0.34 |
| mid | -117% | 0.30% | 0.37 | 0.34 |
| high | -65% | 0.17% | 0.22 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCT@2017-11-16 | ARCT | -0.102% | 39.9% | 501 |
| NBR@2004-01-02 | NBR | -0.094% | 36.5% | 501 |
| SILK@2019-04-04 | SILK | -0.092% | 35.8% | 501 |
| PRVB@2018-07-24 |  | 0.088% | -34.4% | 44 |
| SWTX@2019-09-13 | SWTX | -0.084% | 32.6% | 465 |
| CVAC@2020-08-14 | CVAC | -0.083% | 32.2% | 501 |
| PRTA@2012-12-21 | PRTA | 0.080% | -31.2% | 501 |
| KCAC@2020-08-17 | QS | -0.080% | 31.1% | 487 |
| XMTR@2021-06-30 | XMTR | 0.078% | -30.4% | 341 |
| RAD@2004-01-02 | RAD | 0.078% | -30.2% | 231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00100 | 198.9% | -0.1992% | 39.1% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00070 | 268.1% | -0.1885% | 37.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00064 | 259.7% | 0.1674% | -32.8% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00119 | 81.7% | 0.0969% | -19.0% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00073 | 118.4% | -0.0865% | 17.0% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | 0.00157 | -55.0% | -0.0862% | 16.9% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00106 | -80.4% | -0.0852% | 16.7% | yes |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00051 | 165.7% | 0.0850% | -16.7% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00102 | -70.5% | -0.0716% | 14.0% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00104 | 67.7% | 0.0704% | -13.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.18 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **2,108**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
