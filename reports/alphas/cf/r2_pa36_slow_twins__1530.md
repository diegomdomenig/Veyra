# r2_pa36_slow_twins__1530

PA36 with the gap ending at 15:30 of t: the last 4 full sessions plus the partial day (same beta and sd).

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.44 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.65 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 15% / -49% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.82% / 0.51% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.77 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.77 |
| residual Sharpe after momentum and reversal | 1.44 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.77 |
| rank IC x 100 | 0.09 | 0.30 |
| IC t-stat | 0.29 | 0.81 |
| P&L t-stat, gross, unsmoothed | 0.18 | 1.18 |
| Sharpe, gross, best-net half-life | 0.66 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **1.44** | -0.52 | 0.25 | 0.71 |
| unsmoothed (h0) | 0.13 | -0.06 | 0.03 | 0.62 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.46 | 0.39 | -0.08 | 0.00 | -0.01 | 0.39 | -0.72 | -0.30 | 0.06 | -0.41 | 0.09 | 0.08 | -0.07 | 0.07 | -0.07 | 0.72 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.54 | 0.13 | -7.70% | 7.84% | 62.2% |
| 2 | -1.34 | 0.05 | -4.37% | 4.29% | 34.1% |
| 5 | -0.86 | 0.13 | -2.90% | 3.11% | 24.6% |
| 10 | -0.55 | 0.25 | -1.83% | 2.41% | 19.1% |
| 20 | -0.09 | 0.50 | -0.32% | 1.78% | 14.1% |
| 40 | 0.06 | 0.50 | 0.21% | 1.27% | 10.1% |
| 60 | 0.29 | 0.66 | 1.02% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.28 | -0.20 | -0.46 | -0.26 | -0.21 | -0.09 | -0.23 | -0.06 | -0.03 | -0.01 | -0.01 | 0.20 | 0.16 | 0.12 | -0.05 | -0.07 | -0.04 | -0.13 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.15 | 0.36 | 0.05 | -0.29 | -2.54 | 0.36 | 0.05 |
| 2023 | 0.34 | 1.10 | 0.64 | 0.79 | -2.70 | 1.10 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: 71% of the gross P&L (15% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.27% against 2.31%).
- Against the market: long side 1.82% a year (Sharpe 0.98), short side 0.51% (Sharpe 0.26; positive = its names lagged the market); long share 78%. Raw: long 2.74%, short -0.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.50% | 0.39 | 0.32 |
| mid | 44% | 1.02% | 0.70 | 0.32 |
| high | 34% | 0.79% | 0.38 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.281% | -12.1% | 333 |
| DCT@2020-08-14 |  | -0.213% | -9.2% | 59 |
| VKTX@2015-04-29 | VKTX | 0.196% | 8.5% | 192 |
| APAT@2004-01-02 | CLFD | -0.188% | -8.1% | 225 |
| KRTX@2019-06-28 | KRTX | -0.174% | -7.5% | 393 |
| FOUR@2020-06-05 | FOUR | -0.163% | -7.0% | 198 |
| CYH@2004-01-02 | CYH | -0.158% | -6.8% | 101 |
| MCRB@2015-06-26 | MCRB | 0.156% | 6.7% | 83 |
| QURE@2014-02-05 | QURE | -0.154% | -6.7% | 387 |
| INMD@2019-08-08 | INMD | -0.150% | -6.5% | 435 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00634 | 69.3% | 0.4393% | 9.5% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | -0.00914 | 46.5% | -0.4250% | -9.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00147 | 135.8% | 0.1994% | 4.3% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00233 | -83.1% | 0.1939% | 4.2% | yes |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00255 | 71.8% | -0.1834% | -4.0% |  |
| 2022-11-10 | PTC@2004-01-02 | PAR | 0.00743 | 24.0% | 0.1782% | 3.9% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00200 | -80.4% | -0.1609% | -3.5% | yes |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00249 | -61.5% | -0.1530% | -3.3% |  |
| 2023-06-21 | QURE@2014-02-05 | QURE | 0.00373 | -40.2% | -0.1502% | -3.3% |  |
| 2023-08-10 | APP@2021-04-15 | APP | -0.00511 | 26.5% | -0.1352% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -117% of the gross P&L (10% of the absolute contributions); top 10 names: -65%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.34% against 0.38%).
- Against the market: long side 0.99% a year (Sharpe 0.53), short side -0.61% (Sharpe -0.31; positive = its names lagged the market); long share 257%. Raw: long 1.92%, short -1.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -287% | -1.10% | -1.05 | 0.26 |
| mid | 171% | 0.66% | 0.53 | 0.32 |
| high | 217% | 0.83% | 0.49 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | -0.129% | -33.7% | 410 |
| TWST@2018-10-31 | TWST | -0.122% | -31.8% | 501 |
| GH@2018-10-04 | GH | -0.116% | -30.2% | 438 |
| FTCH@2018-09-21 | FTCH | 0.113% | 29.4% | 306 |
| TDOC@2015-07-01 | TDOC | 0.110% | 28.7% | 500 |
| ANF@2004-01-02 | ANF | -0.108% | -28.2% | 478 |
| PINS@2019-04-18 | PINS | 0.108% | 28.1% | 438 |
| MARA@2014-07-28 | MARA | -0.105% | -27.4% | 477 |
| BE@2018-07-25 | BE | -0.100% | -25.9% | 483 |
| FVRR@2019-06-13 | FVRR | 0.099% | 25.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00174 | 58.8% | 0.1026% | 13.4% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00144 | 69.3% | 0.1000% | 13.1% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00162 | 60.7% | 0.0985% | 12.9% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00183 | 53.7% | -0.0983% | -12.9% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00105 | 93.9% | -0.0983% | -12.9% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | -0.00199 | 46.5% | -0.0925% | -12.1% |  |
| 2023-03-06 | BBIO@2019-06-27 | BBIO | 0.00169 | 52.0% | 0.0881% | 11.5% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.00163 | -49.0% | -0.0800% | -10.5% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00157 | 49.9% | 0.0784% | 10.3% |  |
| 2023-10-27 | B@2004-01-02 | B | 0.00238 | -32.8% | -0.0780% | -10.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.65 | 0.20 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **5,762**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
