# r2_pm42_signed_volume_co__daily_nov_xmom

__daily_nov with plain 12-1 momentum regressed out each day.

Family PM, catalogue idea PM42; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.30** |
| Sharpe, gross, unsmoothed | -0.97 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.66 / -1.80 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.23 / -0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 216% / 12% / -68% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 0.86 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.88% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.30 | 0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.97 | -0.41 |
| residual Sharpe after momentum and reversal | -0.66 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | -0.23 | 0.17 |
| rank IC x 100 | 0.23 | 0.55 |
| IC t-stat | 0.86 | 1.74 |
| P&L t-stat, gross, unsmoothed | -1.23 | -0.60 |
| Sharpe, gross, best-net half-life | -0.30 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.30 | **-0.66** | 0.32 | 0.09 | 0.46 |
| unsmoothed (h0) | -0.97 | -1.80 | 0.41 | 0.03 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | -0.02 | 0.03 | -0.12 | -0.33 | 0.65 | -0.06 | 0.29 | 0.24 | -0.05 | 0.04 | 0.26 | 0.09 | 0.18 | 0.60 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.72 | -0.97 | -4.68% | 1.77% | 14.1% |
| 2 | -1.32 | -0.96 | -3.59% | 0.74% | 5.9% |
| 5 | -1.22 | -0.92 | -3.24% | 0.54% | 4.3% |
| 10 | -1.12 | -0.85 | -2.90% | 0.45% | 3.5% |
| 20 | -0.97 | -0.71 | -2.44% | 0.39% | 3.1% |
| 40 | -0.71 | -0.47 | -1.76% | 0.36% | 2.8% |
| 60 | -0.54 | -0.30 | -1.32% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.26 | 0.29 | 0.28 | 0.34 | 0.32 | 0.30 | 0.30 | 0.35 | 0.37 | 0.39 | 0.40 | 0.41 | 0.40 | 0.39 | 0.41 | 0.45 | 0.47 | 0.44 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.12 | -0.62 | -0.85 | -0.95 | -1.56 | -0.62 | -0.85 |
| 2023 | 0.33 | 0.11 | -0.15 | -1.09 | -2.12 | 0.11 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.30

- Top 1% of name-days: 216% of the gross P&L (12% of the absolute contributions); top 10 names: -68%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.55% against -0.73%).
- Against the market: long side -0.88% a year (Sharpe -0.64), short side 0.15% (Sharpe 0.11; positive = its names lagged the market); long share 121%. Raw: long 0.03%, short -0.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | -0.48% | -0.54 | 0.33 |
| mid | -23% | 0.17% | 0.13 | 0.33 |
| high | 57% | -0.41% | -0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.188% | 25.9% | 501 |
| AFRM@2021-01-13 | AFRM | 0.108% | -14.8% | 496 |
| VACQ@2020-11-24 | RKLB | 0.101% | -13.8% | 209 |
| AVYA@2018-01-17 | AVYA | 0.100% | -13.7% | 104 |
| MCAC@2020-08-31 | PLBY | 0.097% | -13.4% | 168 |
| CDLX@2018-02-09 | CDLX | 0.095% | -13.1% | 293 |
| RNG@2013-09-27 | RNG | 0.092% | -12.7% | 501 |
| JWS@2020-07-06 | CANO | 0.091% | -12.5% | 103 |
| OM@2020-09-15 | OM | 0.091% | -12.5% | 147 |
| CUTR@2004-03-31 | CUTR | -0.089% | 12.3% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00128 | 268.1% | -0.3433% | 23.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00110 | 165.7% | 0.1818% | -12.6% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00210 | 82.0% | -0.1723% | 11.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00133 | 124.8% | -0.1658% | 11.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00107 | 135.8% | 0.1457% | -10.1% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00216 | 66.5% | -0.1436% | 9.9% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | -0.00210 | -53.6% | 0.1125% | -7.8% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00113 | 97.0% | -0.1101% | 7.6% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | -0.00239 | 44.9% | -0.1075% | 7.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00041 | 259.7% | -0.1069% | 7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.97

- Top 1% of name-days: 91% of the gross P&L (11% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe -0.86 (return a year -2.33% against -2.66%).
- Against the market: long side -1.42% a year (Sharpe -0.96), short side -1.23% (Sharpe -0.88; positive = its names lagged the market); long share 54%. Raw: long -0.52%, short -2.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | -1.03% | -1.10 | 0.33 |
| mid | 34% | -0.90% | -0.70 | 0.33 |
| high | 27% | -0.72% | -0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.119% | 4.5% | 501 |
| RETA@2016-05-26 |  | -0.112% | 4.2% | 439 |
| CDLX@2018-02-09 | CDLX | 0.107% | -4.0% | 293 |
| SKYW@2004-01-02 | SKYW | 0.095% | -3.6% | 501 |
| OM@2020-09-15 | OM | 0.094% | -3.5% | 147 |
| PTGX@2016-08-11 | PTGX | 0.094% | -3.5% | 480 |
| CCXI@2012-02-08 |  | -0.092% | 3.5% | 210 |
| AVYA@2018-01-17 | AVYA | 0.087% | -3.3% | 104 |
| SPWRA@2008-09-30 | SPWR | 0.085% | -3.2% | 461 |
| MCAC@2020-08-31 | PLBY | 0.081% | -3.1% | 168 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00092 | 268.1% | -0.2464% | 4.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00105 | 198.9% | -0.2091% | 4.0% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00136 | 124.8% | -0.1701% | 3.2% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00166 | 82.0% | -0.1361% | 2.6% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00116 | 97.0% | -0.1124% | 2.1% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00148 | 66.5% | -0.0985% | 1.9% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | -0.00200 | 44.9% | -0.0899% | 1.7% |  |
| 2023-08-01 | TGTX@2013-05-30 | TGTX | -0.00174 | -49.3% | 0.0858% | -1.6% |  |
| 2023-03-07 | PTGX@2016-08-11 | PTGX | 0.00163 | 51.9% | 0.0845% | -1.6% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00120 | 68.5% | 0.0825% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.31 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **2,682**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
