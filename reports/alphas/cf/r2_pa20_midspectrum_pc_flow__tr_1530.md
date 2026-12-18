# r2_pa20_midspectrum_pc_flow__tr_1530

__tr with the partial day t to 15:30 as the newer of the 2 days (residual of close t-1 to 15:30 on the same loadings).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.53** |
| Sharpe, gross, unsmoothed | -0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.51 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.59 / -0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -106% / 11% / -50% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -1.15 |
| IC t-stat (Newey-West, 10 lags) | -1.75 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0034 / -1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.81 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.00 |
| Sharpe, net, traded one session later | -1.84 |
| Sharpe, net of the cost model ($100M) | -3.62 |
| annual return, net of 5 bps | -3.79% |
| daily turnover | 14.1% |
| cost-model cost a year | 5.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.54% / -0.19% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.53 | -1.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.53 | -1.01 |
| residual Sharpe after momentum and reversal | -0.51 | -0.79 |
| Sharpe, gross, returns clipped at ±30% | -0.59 | -1.06 |
| rank IC x 100 | -0.34 | -0.50 |
| IC t-stat | -1.75 | -2.30 |
| P&L t-stat, gross, unsmoothed | -0.84 | -1.82 |
| Sharpe, gross, best-net half-life | -0.84 | -1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.81 | -1.95 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.53 | **-0.51** | 0.01 | -0.15 | 0.08 |
| unsmoothed (h0) | -0.53 | -0.51 | 0.01 | -0.15 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.30 | -0.13 | 0.01 | -0.01 | -0.07 | 0.27 | 0.15 | -0.13 | 0.17 | 0.13 | 0.02 | 0.27 | -0.00 | -0.04 | 0.22 | -2.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.00 | -0.53 | -13.56% | 12.11% | 96.1% |
| 2 | -4.55 | -1.06 | -10.33% | 7.68% | 60.9% |
| 5 | -3.54 | -0.99 | -7.67% | 5.27% | 41.8% |
| 10 | -3.01 | -1.10 | -6.45% | 3.84% | 30.5% |
| 20 | -2.61 | -1.21 | -5.66% | 2.79% | 22.1% |
| 40 | -2.06 | -0.97 | -4.37% | 2.06% | 16.4% |
| 60 | -1.81 | -0.84 | -3.79% | 1.78% | 14.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.40 | -0.27 | -0.02 | 0.19 | -0.16 | -0.14 | -0.17 | -0.08 | -0.06 | -0.12 | -0.08 | -0.01 | 0.22 | -0.18 | -0.08 | -0.05 | -0.08 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.26 | -0.49 | -5.28 | -0.49 | -5.28 | -0.37 | -1.14 |
| 2023 | -0.42 | -0.60 | -7.13 | -0.60 | -7.13 | -1.53 | -2.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.53

- Top 1% of name-days: -106% of the gross P&L (11% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe -0.59 (return a year -1.32% against -1.20%).
- Against the market: long side -0.92% a year (Sharpe -0.59), short side -0.27% (Sharpe -0.15; positive = its names lagged the market); long share 77%. Raw: long 0.00%, short -1.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | 0.39% | 0.35 | 0.33 |
| mid | 72% | -0.87% | -0.74 | 0.34 |
| high | 60% | -0.73% | -0.66 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RSVA@2021-01-05 | ENVX | -0.203% | 16.9% | 444 |
| CVNA@2017-04-28 | CVNA | 0.153% | -12.7% | 426 |
| OSH@2020-08-06 | OSH | 0.137% | -11.4% | 289 |
| AI@2020-12-09 | AI | 0.120% | -10.0% | 464 |
| LMND@2020-07-02 | LMND | 0.107% | -8.9% | 501 |
| TMDX@2019-05-02 | TMDX | 0.105% | -8.8% | 501 |
| STPK@2020-10-08 | STEM | -0.100% | 8.4% | 360 |
| SPAQ@2018-10-02 | FSR | 0.099% | -8.2% | 461 |
| APPY@2007-08-28 | RIOT | 0.098% | -8.2% | 303 |
| BCRX@2004-01-02 | BCRX | 0.088% | -7.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00144 | -83.1% | -0.1193% | 5.0% | yes |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00092 | 118.4% | 0.1091% | -4.6% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00119 | -80.6% | -0.0957% | 4.0% | yes |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00047 | 198.9% | 0.0930% | -3.9% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00092 | 97.0% | 0.0894% | -3.7% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00105 | 75.9% | 0.0798% | -3.3% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00098 | -80.4% | -0.0787% | 3.3% | yes |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00102 | -74.6% | 0.0760% | -3.2% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.00131 | 57.7% | -0.0754% | 3.2% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00133 | 56.0% | 0.0747% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.60 | -0.62 |

## Trials

Trials in this window, every evaluation counted: **2,724**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
