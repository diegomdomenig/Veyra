# r2_fl49_shelf_runup_hazard

FL49 shelf run-up hazard: minus Open x max(U, 0); Open = the firm's latest non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions with no offering prospectus (424B2/4/5, no note programmes) known since; U = z over the universe of the industry-adjusted log return over the 63 sessions to t-1; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL49; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.69** |
| Sharpe, gross, unsmoothed | 1.46 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.84 / 1.57 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.75 / 1.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 107% / 48% / 22% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.42 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0184 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.41 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.43 |
| Sharpe, net, traded one session later | 1.50 |
| Sharpe, net of the cost model ($100M) | 0.91 |
| annual return, net of 5 bps | 8.19% |
| daily turnover | 6.5% |
| cost-model cost a year | 4.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / 9.30% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.69 | 1.78 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.46 | 1.52 |
| residual Sharpe after momentum and reversal | 1.84 | 1.83 |
| Sharpe, gross, returns clipped at ±30% | 1.75 | 2.02 |
| rank IC x 100 | -0.22 | -0.22 |
| IC t-stat | -0.42 | -0.51 |
| P&L t-stat, gross, unsmoothed | 2.41 | 2.38 |
| Sharpe, gross, best-net half-life | 1.68 | 1.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.49 | 1.63 |
| best-net half-life | 5 | 5 |
| style R² | 0.19 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.69 | **1.84** | -0.32 | 0.06 | 0.09 |
| unsmoothed (h0) | 1.46 | 1.57 | -0.29 | 0.13 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.11 | -0.19 | -0.04 | 0.01 | 0.10 | -0.30 | -0.12 | 0.02 | -0.02 | 0.13 | 0.10 | 0.19 | 0.12 | -0.02 | 0.19 | 1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.96 | 1.46 | 5.41% | 2.61% | 20.7% |
| 2 | 1.43 | 1.69 | 7.73% | 1.17% | 9.3% |
| 5 | 1.49 | 1.68 | 8.19% | 0.82% | 6.5% |
| 10 | 1.38 | 1.54 | 8.02% | 0.67% | 5.3% |
| 20 | 1.27 | 1.41 | 7.57% | 0.56% | 4.4% |
| 40 | 1.10 | 1.22 | 6.33% | 0.49% | 3.9% |
| 60 | 1.05 | 1.18 | 5.99% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.15 | -0.31 | -0.32 | -0.13 | -0.34 | -0.40 | -0.52 | -0.41 | -0.63 | -0.51 | -0.56 | -0.60 | -0.51 | -0.87 | -0.85 | -0.92 | -0.92 | -0.92 | -0.98 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.87 | 2.18 | 1.91 | 2.08 | 1.55 | 2.55 | 2.34 |
| 2023 | 0.43 | 1.19 | 0.94 | 0.83 | 0.35 | 0.86 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.69

- Top 1% of name-days: 107% of the gross P&L (48% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 1.75 (return a year 9.16% against 9.15%).
- Against the market: long side -0.20% a year (Sharpe -0.08), short side 9.28% (Sharpe 1.61; positive = its names lagged the market); long share -2%. Raw: long 0.70%, short 8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 2.35% | 0.52 | 0.39 |
| mid | 52% | 4.74% | 1.51 | 0.27 |
| high | 22% | 2.05% | 0.77 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KCAC@2020-08-17 | QS | 1.104% | 12.1% | 501 |
| NVDA@2004-01-02 | NVDA | -1.027% | -11.2% | 501 |
| PTGX@2016-08-11 | PTGX | -0.926% | -10.1% | 438 |
| U@2020-09-18 | U | 0.893% | 9.8% | 501 |
| ALEC@2019-02-07 | ALEC | 0.886% | 9.7% | 501 |
| VTIQ@2018-06-11 | NKLA | 0.871% | 9.5% | 169 |
| RYTM@2017-10-05 | RYTM | 0.856% | 9.4% | 437 |
| SVFC@2021-03-09 | SYM | 0.843% | 9.2% | 104 |
| TALO@2018-05-10 | TALO | -0.766% | -8.4% | 501 |
| CENX@2004-01-02 | CENX | -0.715% | -7.8% | 480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-07 | PTGX@2016-08-11 | PTGX | -0.03079 | 51.9% | -1.5984% | -8.8% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.03798 | -35.0% | 1.3307% | 7.3% |  |
| 2023-11-10 | GRPN@2011-11-04 | GRPN | -0.03247 | -34.8% | 1.1306% | 6.2% |  |
| 2022-08-03 | IPOE@2020-11-30 | SOFI | -0.03575 | 28.4% | -1.0150% | -5.6% |  |
| 2023-11-09 | METC@2017-02-03 | METC | -0.02753 | 36.7% | -1.0093% | -5.5% |  |
| 2022-10-17 | JWS@2020-07-06 | CANO | -0.02242 | -42.5% | 0.9536% | 5.2% |  |
| 2022-07-28 | TPIC@2016-07-22 | TPIC | -0.03575 | 19.4% | -0.6932% | -3.8% |  |
| 2022-06-09 | AMPH@2014-06-25 | AMPH | -0.03258 | -21.2% | 0.6893% | 3.8% |  |
| 2023-08-04 | ALEC@2019-02-07 | ALEC | -0.02092 | 32.4% | -0.6773% | -3.7% |  |
| 2023-10-13 | GRPN@2011-11-04 | GRPN | -0.04070 | 16.2% | -0.6584% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.46

- Top 1% of name-days: 109% of the gross P&L (50% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 1.51 (return a year 8.25% against 8.27%).
- Against the market: long side -0.16% a year (Sharpe -0.06), short side 8.39% (Sharpe 1.37; positive = its names lagged the market); long share -2%. Raw: long 0.74%, short 7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 2.55% | 0.55 | 0.39 |
| mid | 44% | 3.65% | 1.09 | 0.27 |
| high | 25% | 2.07% | 0.75 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | -1.076% | -13.0% | 501 |
| KCAC@2020-08-17 | QS | 1.049% | 12.7% | 501 |
| ALEC@2019-02-07 | ALEC | 1.027% | 12.4% | 501 |
| VTIQ@2018-06-11 | NKLA | 0.885% | 10.7% | 169 |
| U@2020-09-18 | U | 0.828% | 10.0% | 501 |
| VERI@2017-05-12 | VERI | 0.791% | 9.6% | 210 |
| TALO@2018-05-10 | TALO | -0.764% | -9.2% | 501 |
| CENX@2004-01-02 | CENX | -0.738% | -8.9% | 480 |
| SD@2016-10-04 | SD | -0.733% | -8.9% | 397 |
| RYTM@2017-10-05 | RYTM | 0.729% | 8.8% | 437 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-07 | PTGX@2016-08-11 | PTGX | -0.02839 | 51.9% | -1.4739% | -9.0% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.03885 | -35.0% | 1.3611% | 8.3% |  |
| 2023-11-21 | SVFC@2021-03-09 | SYM | -0.03017 | 40.2% | -1.2114% | -7.4% |  |
| 2023-11-10 | GRPN@2011-11-04 | GRPN | -0.03129 | -34.8% | 1.0896% | 6.6% |  |
| 2022-08-03 | IPOE@2020-11-30 | SOFI | -0.03489 | 28.4% | -0.9907% | -6.0% |  |
| 2023-08-04 | ALEC@2019-02-07 | ALEC | -0.02999 | 32.4% | -0.9710% | -5.9% |  |
| 2023-11-09 | METC@2017-02-03 | METC | -0.02641 | 36.7% | -0.9683% | -5.9% |  |
| 2022-10-17 | JWS@2020-07-06 | CANO | -0.02252 | -42.5% | 0.9577% | 5.8% |  |
| 2023-02-24 | UPLD@2014-11-06 | UPLD | -0.02793 | -31.0% | 0.8669% | 5.3% |  |
| 2023-02-15 | KCAC@2020-08-17 | QS | -0.02587 | 32.3% | -0.8352% | -5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.75 | -0.30 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **3,858**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
