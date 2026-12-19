# r2_an32_pt_rev_own_prev__xown

As main with the stock's own 42-session log return through t-1 regressed out per session over the live names (the revision orthogonal to the price move).

Family AN, catalogue idea AN32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.14 / -1.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.00 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -397% / 17% / 260% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.70% / 1.13% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.37 | -0.17 |
| residual Sharpe after momentum and reversal | -0.14 | -0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | 0.08 |
| rank IC x 100 | 0.22 | 0.56 |
| IC t-stat | 1.00 | 1.64 |
| P&L t-stat, gross, unsmoothed | -0.55 | -0.25 |
| Sharpe, gross, best-net half-life | 0.13 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **-0.14** | 0.65 | 0.08 | 0.70 |
| unsmoothed (h0) | -0.37 | -1.04 | 0.66 | 0.18 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.14 | 0.09 | 0.05 | -0.07 | -0.18 | 0.81 | 0.03 | 0.12 | 0.22 | -0.18 | -0.12 | 0.04 | -0.06 | 0.22 | 0.74 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | -0.37 | -3.95% | 2.20% | 17.5% |
| 2 | -0.84 | -0.47 | -3.32% | 1.22% | 9.7% |
| 5 | -0.75 | -0.45 | -2.94% | 0.93% | 7.4% |
| 10 | -0.59 | -0.33 | -2.29% | 0.75% | 5.9% |
| 20 | -0.36 | -0.14 | -1.42% | 0.61% | 4.9% |
| 40 | -0.18 | 0.01 | -0.71% | 0.52% | 4.1% |
| 60 | -0.06 | 0.13 | -0.22% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.20 | 0.21 | 0.32 | 0.30 | 0.34 | 0.30 | 0.31 | 0.36 | 0.37 | 0.30 | 0.30 | 0.24 | 0.19 | 0.21 | 0.19 | 0.13 | 0.11 | 0.10 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.30 | 0.48 | 0.30 | 0.27 | -0.32 | 0.48 | 0.30 |
| 2023 | 0.13 | -0.29 | -0.49 | -1.10 | -1.72 | -0.29 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: -397% of the gross P&L (17% of the absolute contributions); top 10 names: 260%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against 0.51%).
- Against the market: long side -0.70% a year (Sharpe -0.22), short side 1.13% (Sharpe 0.30; positive = its names lagged the market); long share -162%. Raw: long 0.24%, short 0.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.05% | -0.02 | 0.27 |
| mid | 106% | 0.54% | 0.27 | 0.37 |
| high | 4% | 0.02% | 0.01 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.408% | 80.1% | 187 |
| IMGN@2004-01-02 | IMGN | 0.262% | 51.5% | 200 |
| EHTH@2006-10-13 | EHTH | 0.180% | 35.4% | 189 |
| RETA@2016-05-26 |  | 0.176% | 34.6% | 439 |
| CVNA@2017-04-28 | CVNA | 0.148% | 29.1% | 481 |
| IPOA@2017-09-29 | SPCE | 0.148% | 29.1% | 233 |
| ASAN@2020-09-30 | ASAN | -0.143% | -28.1% | 501 |
| MRVI@2020-11-20 | MRVI | 0.143% | 28.0% | 463 |
| EVA@2015-04-29 | EVA | 0.141% | 27.6% | 378 |
| AFRM@2021-01-13 | AFRM | -0.140% | -27.5% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00366 | 165.7% | 0.6062% | 59.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00210 | 135.8% | 0.2856% | 28.2% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00305 | 82.8% | 0.2522% | 24.9% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00353 | 69.7% | 0.2460% | 24.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00103 | 198.9% | 0.2055% | 20.3% |  |
| 2022-03-09 | BMBL@2021-02-11 | BMBL | -0.00478 | 41.9% | -0.2004% | -19.8% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00188 | 97.0% | 0.1822% | 18.0% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00263 | 65.6% | -0.1723% | -17.0% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00169 | 99.7% | -0.1687% | -16.7% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00200 | 82.0% | -0.1642% | -16.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 209% of the gross P&L (15% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -1.37% against -1.49%).
- Against the market: long side -0.95% a year (Sharpe -0.29), short side -0.58% (Sharpe -0.14; positive = its names lagged the market); long share 62%. Raw: long -0.02%, short -1.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | -1.53% | -0.89 | 0.26 |
| mid | -61% | 0.91% | 0.50 | 0.36 |
| high | 59% | -0.88% | -0.44 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.371% | 24.8% | 310 |
| CDNA@2014-07-17 | CDNA | 0.211% | -14.1% | 329 |
| SHLS@2021-01-27 | SHLS | 0.189% | -12.7% | 476 |
| VTYX@2021-10-21 | VTYX | -0.188% | 12.6% | 211 |
| COIN@2021-04-14 | COIN | -0.183% | 12.2% | 438 |
| EPAM@2012-02-08 | EPAM | -0.182% | 12.2% | 462 |
| BYND@2019-05-02 | BYND | -0.176% | 11.8% | 433 |
| TDOC@2015-07-01 | TDOC | 0.169% | -11.3% | 483 |
| EDIT@2016-02-03 | EDIT | 0.161% | -10.7% | 377 |
| FRPT@2014-11-07 | FRPT | -0.160% | 10.7% | 425 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00294 | -80.6% | -0.2366% | 8.0% | yes |
| 2022-02-25 | CARG@2017-10-12 | CARG | 0.00478 | 44.0% | 0.2102% | -7.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00150 | 135.8% | -0.2037% | 6.9% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | 0.00377 | -49.4% | -0.1859% | 6.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00086 | 198.9% | 0.1719% | -5.8% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00212 | -80.4% | 0.1704% | -5.7% | yes |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00276 | 58.8% | -0.1623% | 5.5% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00203 | 79.2% | 0.1607% | -5.4% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | 0.00356 | -43.3% | -0.1540% | 5.2% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00182 | 81.7% | 0.1489% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.14 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **7,134**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
