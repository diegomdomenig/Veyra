# r2_pm6_id_mom_term

T-stat of the industry-relative open-to-close return over t-252..t-22, z (catalogue main).

Family PM, catalogue idea PM6; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.81 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.43 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -75% / 12% / 43% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 1.44% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.46 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.39 | 0.40 |
| residual Sharpe after momentum and reversal | 0.81 | 1.09 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.45 |
| rank IC x 100 | 0.59 | 1.31 |
| IC t-stat | 1.97 | 2.56 |
| P&L t-stat, gross, unsmoothed | 0.62 | 0.73 |
| Sharpe, gross, best-net half-life | 0.50 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.37 |
| best-net half-life | 10 | 20 |
| style R² | 0.85 | 0.92 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.50 | **0.81** | 0.66 | -0.04 | 0.87 |
| unsmoothed (h0) | 0.39 | 0.51 | 0.68 | -0.02 | 0.87 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.36 | -0.32 | 0.03 | 0.06 | -0.02 | -0.30 | 0.88 | 0.13 | 0.04 | 0.32 | -0.16 | -0.09 | 0.09 | -0.02 | 0.06 | 0.85 | 0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.39 | -0.07% | 1.31% | 10.4% |
| 2 | 0.22 | 0.46 | 0.83% | 0.64% | 5.1% |
| 5 | 0.29 | 0.49 | 1.07% | 0.49% | 3.9% |
| 10 | 0.32 | 0.50 | 1.15% | 0.41% | 3.3% |
| 20 | 0.32 | 0.49 | 1.12% | 0.37% | 2.9% |
| 40 | 0.26 | 0.43 | 0.90% | 0.35% | 2.7% |
| 60 | 0.20 | 0.37 | 0.66% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.63 | 0.66 | 0.65 | 0.69 | 0.70 | 0.70 | 0.67 | 0.66 | 0.69 | 0.68 | 0.69 | 0.70 | 0.69 | 0.70 | 0.69 | 0.67 | 0.66 | 0.64 | 0.69 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.57 | 0.63 | 0.45 | 0.49 | 0.08 | 0.63 | 0.45 |
| 2023 | 0.62 | 0.35 | 0.17 | 0.29 | -0.13 | 0.35 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.50

- Top 1% of name-days: -75% of the gross P&L (12% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.55% against 1.81%).
- Against the market: long side 0.36% a year (Sharpe 0.19), short side 1.44% (Sharpe 0.74; positive = its names lagged the market); long share 20%. Raw: long 1.28%, short 0.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.14% | 0.08 | 0.34 |
| mid | 48% | 0.87% | 0.56 | 0.34 |
| high | 44% | 0.80% | 0.55 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RNG@2013-09-27 | RNG | 0.110% | 6.1% | 501 |
| SBNY@2004-03-23 |  | 0.107% | 5.9% | 314 |
| ELF@2016-09-22 | ELF | 0.098% | 5.4% | 501 |
| HSAC@2019-06-21 | IMVT | 0.097% | 5.4% | 249 |
| VACQ@2020-11-24 | RKLB | 0.094% | 5.2% | 209 |
| TMDX@2019-05-02 | TMDX | 0.091% | 5.0% | 501 |
| EVA@2015-04-29 | EVA | 0.090% | 5.0% | 378 |
| ASAN@2020-09-30 | ASAN | -0.089% | -4.9% | 501 |
| CDLX@2018-02-09 | CDLX | 0.088% | 4.8% | 293 |
| RETA@2016-05-26 |  | 0.086% | 4.7% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00079 | 198.9% | 0.1563% | 4.3% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00161 | 97.0% | 0.1562% | 4.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00084 | 165.7% | 0.1396% | 3.9% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00121 | 99.7% | -0.1201% | -3.3% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00133 | -83.1% | -0.1102% | -3.1% | yes |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00134 | -67.2% | 0.0902% | 2.5% |  |
| 2023-03-21 | HAQ.U@2005-07-29 | ALT | 0.00160 | -54.7% | -0.0875% | -2.4% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00156 | -55.0% | 0.0860% | 2.4% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00119 | 69.3% | 0.0822% | 2.3% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00070 | 109.2% | 0.0763% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -93% of the gross P&L (11% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.15% against 1.48%).
- Against the market: long side 0.04% a year (Sharpe 0.02), short side 1.42% (Sharpe 0.71; positive = its names lagged the market); long share 3%. Raw: long 0.97%, short 0.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.25% | 0.13 | 0.34 |
| mid | 49% | 0.73% | 0.45 | 0.34 |
| high | 34% | 0.51% | 0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RNG@2013-09-27 | RNG | 0.111% | 7.5% | 501 |
| EVA@2015-04-29 | EVA | 0.099% | 6.7% | 378 |
| SBNY@2004-03-23 |  | 0.099% | 6.7% | 314 |
| ELF@2016-09-22 | ELF | 0.095% | 6.4% | 501 |
| FTI@2004-01-02 | FTI | 0.095% | 6.4% | 501 |
| RETA@2016-05-26 |  | 0.093% | 6.3% | 439 |
| VACQ@2020-11-24 | RKLB | 0.091% | 6.1% | 209 |
| CDLX@2018-02-09 | CDLX | 0.089% | 6.0% | 293 |
| YNDX@2011-05-24 |  | 0.089% | 6.0% | 40 |
| HSAC@2019-06-21 | IMVT | 0.088% | 5.9% | 249 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00095 | 198.9% | 0.1891% | 6.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00157 | 97.0% | 0.1521% | 5.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00074 | 165.7% | 0.1230% | 4.2% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00113 | 99.7% | -0.1130% | -3.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00078 | 124.8% | 0.0971% | 3.3% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00142 | -67.2% | 0.0954% | 3.2% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00114 | -83.1% | -0.0947% | -3.2% | yes |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00120 | 69.3% | 0.0828% | 2.8% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00073 | 109.2% | 0.0799% | 2.7% |  |
| 2023-03-21 | HAQ.U@2005-07-29 | ALT | 0.00143 | -54.7% | -0.0780% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.48 | 0.87 |

## Trials

Trials in this window, every evaluation counted: **526**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
