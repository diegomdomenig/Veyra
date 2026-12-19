# r2_fq89_believable_earnings_composite__xst_xcbop

Doubt test: __xst at equal CBOP / A_lag (FQ2a), rank residual.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 9% / -20% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.16 | 0.29 |
| residual Sharpe after momentum and reversal | 0.37 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.39 |
| rank IC x 100 | 0.13 | 0.42 |
| IC t-stat | 0.60 | 1.70 |
| P&L t-stat, gross, unsmoothed | 0.19 | 0.37 |
| Sharpe, gross, best-net half-life | 0.33 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.37** | -0.03 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.16 | 0.20 | -0.05 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.12 | 0.12 | 0.11 | 0.18 | -0.00 | -0.14 | 0.09 | 0.10 | -0.09 | -0.26 | -0.57 | -0.37 | -0.50 | 0.05 | 0.45 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.16 | -0.36% | 0.41% | 3.3% |
| 2 | -0.16 | 0.15 | -0.30% | 0.34% | 2.7% |
| 5 | -0.12 | 0.18 | -0.23% | 0.32% | 2.5% |
| 10 | -0.09 | 0.20 | -0.17% | 0.31% | 2.4% |
| 20 | -0.05 | 0.24 | -0.09% | 0.30% | 2.4% |
| 40 | 0.00 | 0.29 | 0.00% | 0.29% | 2.3% |
| 60 | 0.04 | 0.33 | 0.08% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.14 | 0.14 | 0.17 | 0.16 | 0.17 | 0.18 | 0.19 | 0.20 | 0.20 | 0.18 | 0.18 | 0.18 | 0.17 | 0.18 | 0.18 | 0.17 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.11 | 0.41 | 0.13 | 0.28 | -0.02 | 0.41 | 0.13 |
| 2023 | 0.14 | 0.24 | -0.08 | -0.02 | -0.46 | 0.24 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: 5% of the gross P&L (9% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.55% against 0.62%).
- Against the market: long side 0.34% a year (Sharpe 0.23), short side 0.26% (Sharpe 0.24; positive = its names lagged the market); long share 57%. Raw: long 1.24%, short -0.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.08% | -0.09 | 0.32 |
| mid | 101% | 0.63% | 0.65 | 0.32 |
| high | 12% | 0.07% | 0.07 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.164% | 26.6% | 501 |
| LPG@2014-05-08 | LPG | 0.134% | 21.7% | 501 |
| GDRX@2020-09-23 | GDRX | -0.122% | -19.9% | 232 |
| IMGN@2004-01-02 | IMGN | -0.112% | -18.2% | 210 |
| INGN@2014-02-14 | INGN | -0.100% | -16.3% | 461 |
| BLI@2004-01-02 | BIG | 0.088% | 14.3% | 461 |
| GMHI@2019-03-25 | LAZR | -0.088% | -14.3% | 400 |
| MSTR@2004-01-02 | MSTR | 0.088% | 14.3% | 501 |
| VSPR@2020-11-24 | SKIN | -0.086% | -14.0% | 420 |
| CHRS@2014-11-06 | CHRS | -0.086% | -14.0% | 375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00120 | 268.1% | 0.3219% | 26.3% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00155 | 79.2% | -0.1230% | -10.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00070 | 165.7% | 0.1167% | 9.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00086 | 135.8% | -0.1166% | -9.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00090 | 124.8% | -0.1118% | -9.1% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00120 | -83.1% | -0.0998% | -8.2% | yes |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00108 | 82.8% | -0.0890% | -7.3% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00116 | 69.3% | 0.0801% | 6.5% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00106 | 68.5% | 0.0727% | 5.9% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.00103 | 65.7% | 0.0677% | 5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 88% of the gross P&L (9% of the absolute contributions); top 10 names: -178%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.30% against 0.30%).
- Against the market: long side 0.25% a year (Sharpe 0.17), short side 0.04% (Sharpe 0.04; positive = its names lagged the market); long share 86%. Raw: long 1.15%, short -0.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -68% | -0.21% | -0.23 | 0.32 |
| mid | 203% | 0.62% | 0.64 | 0.32 |
| high | -36% | -0.11% | -0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.151% | 49.6% | 501 |
| IMGN@2004-01-02 | IMGN | -0.128% | -42.2% | 210 |
| GDRX@2020-09-23 | GDRX | -0.117% | -38.5% | 232 |
| LPG@2014-05-08 | LPG | 0.113% | 37.3% | 501 |
| SCSS@2004-01-02 | SNBR | -0.108% | -35.7% | 501 |
| INGN@2014-02-14 | INGN | -0.101% | -33.3% | 461 |
| CHRS@2014-11-06 | CHRS | -0.093% | -30.7% | 375 |
| GMHI@2019-03-25 | LAZR | -0.091% | -30.0% | 400 |
| NVAX@2004-01-02 | NVAX | -0.084% | -27.7% | 501 |
| CTRN@2005-05-18 | CTRN | -0.083% | -27.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00111 | 268.1% | 0.2965% | 49.0% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00165 | 79.2% | -0.1306% | -21.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00103 | 124.8% | -0.1282% | -21.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00090 | 135.8% | -0.1227% | -20.3% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00143 | 82.8% | -0.1180% | -19.5% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00136 | -83.1% | -0.1130% | -18.7% | yes |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00064 | 165.7% | 0.1065% | 17.6% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00083 | 118.4% | 0.0986% | 16.3% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00109 | 68.5% | 0.0748% | 12.4% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00104 | 69.3% | 0.0718% | 11.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.40 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **6,994**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
