# r2_fq89_believable_earnings_composite

Believable earnings: mean within-industry rank of CBOP / A_lag (FQ2a), 12-quarter cash backing (FQ29a), tax-backed earnings (FQ67a), -stock-pay burden (FQ4a), -loss frequency (FQ26a) and -serial special items (FQ15a), at least 3 present; ex-financials (variant a).

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -41% / 10% / -51% |
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 2.14 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0065 / 3.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.06 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.44 |
| residual Sharpe after momentum and reversal | 0.72 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.50 |
| rank IC x 100 | 0.65 | 1.57 |
| IC t-stat | 3.02 | 2.92 |
| P&L t-stat, gross, unsmoothed | 1.06 | 0.71 |
| Sharpe, gross, best-net half-life | 0.70 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.35 |
| best-net half-life | 5 | 5 |
| style R² | 0.61 | 0.95 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.72** | 0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.74 | 0.72 | 0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.24 | -0.49 | -0.09 | -0.11 | -0.25 | 0.05 | 0.02 | 0.13 | 0.22 | 0.24 | 0.21 | 0.68 | 0.31 | -0.18 | 0.61 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.74 | 1.00% | 0.44% | 3.5% |
| 2 | 0.43 | 0.69 | 0.97% | 0.36% | 2.8% |
| 5 | 0.44 | 0.70 | 1.00% | 0.33% | 2.7% |
| 10 | 0.43 | 0.68 | 0.98% | 0.32% | 2.6% |
| 20 | 0.40 | 0.65 | 0.89% | 0.31% | 2.5% |
| 40 | 0.33 | 0.58 | 0.75% | 0.31% | 2.5% |
| 60 | 0.30 | 0.55 | 0.67% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.61 | 0.60 | 0.59 | 0.62 | 0.62 | 0.64 | 0.63 | 0.60 | 0.62 | 0.60 | 0.59 | 0.61 | 0.61 | 0.60 | 0.60 | 0.59 | 0.58 | 0.60 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.67 | 0.77 | 0.49 | 0.77 | 0.49 | 0.73 | 0.48 |
| 2023 | 0.64 | 0.72 | 0.38 | 0.72 | 0.38 | 0.67 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: -41% of the gross P&L (10% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.90% against 1.69%).
- Against the market: long side 1.04% a year (Sharpe 0.71), short side 0.57% (Sharpe 0.36; positive = its names lagged the market); long share 65%. Raw: long 1.97%, short -0.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.05% | -0.05 | 0.33 |
| mid | 52% | 0.88% | 0.74 | 0.34 |
| high | 51% | 0.86% | 0.95 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.159% | -9.4% | 501 |
| EVA@2015-04-29 | EVA | 0.153% | 9.1% | 378 |
| EGRX@2014-02-12 | EGRX | -0.139% | -8.2% | 501 |
| EBIX@2004-01-02 | EBIX | -0.125% | -7.4% | 482 |
| SCSS@2004-01-02 | SNBR | -0.116% | -6.8% | 501 |
| CTRN@2005-05-18 | CTRN | -0.105% | -6.2% | 501 |
| RXDX@2021-03-12 |  | -0.098% | -5.8% | 187 |
| PRVB@2018-07-24 |  | -0.096% | -5.7% | 81 |
| MRVI@2020-11-20 | MRVI | -0.093% | -5.5% | 501 |
| KRTX@2019-06-28 | KRTX | -0.092% | -5.4% | 480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00083 | 259.7% | -0.2160% | -6.4% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00281 | 57.7% | 0.1619% | 4.8% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00139 | 99.7% | 0.1390% | 4.1% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00079 | 165.7% | -0.1302% | -3.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00085 | 135.8% | -0.1155% | -3.4% |  |
| 2023-08-28 | HE@2004-01-02 | HE | 0.00229 | 44.6% | 0.1024% | 3.0% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00134 | -67.2% | 0.0897% | 2.7% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00121 | 71.8% | -0.0871% | -2.6% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00099 | 87.5% | 0.0870% | 2.6% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00123 | 69.7% | -0.0855% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.98 | 0.66 |

## Trials

Trials in this window, every evaluation counted: **6,966**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
