# r2_fl78_lockup_predrift__fo90_b7_post

FL78 follow-on lock-up, after the date (adapted to members; post hoc): -1 on X' and the 9 sessions after it, X' = the offering's known date + 90 calendar days, for equity offerings (424B7 resale by selling holders only; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL78; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.18 / 1.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.14 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 57% / 148% |
| rank IC (1 session ahead), mean | -0.0060 |
| IC information ratio, annualised | -0.61 |
| IC t-stat (Newey-West, 10 lags) | -0.80 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.80 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -2.17 |
| annual return, net of 5 bps | 8.34% |
| daily turnover | 27.2% |
| cost-model cost a year | 35.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -3.11% / 15.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 1.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 1.28 |
| residual Sharpe after momentum and reversal | 1.18 | 1.41 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 1.28 |
| rank IC x 100 | -0.60 | -0.21 |
| IC t-stat | -0.80 | -0.41 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.67 |
| Sharpe, gross, best-net half-life | 1.14 | 1.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 | 1.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **1.18** | -0.14 | -0.20 | 0.01 |
| unsmoothed (h0) | 1.14 | 1.18 | -0.14 | -0.20 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | -0.07 | 0.07 | -0.09 | -0.08 | -0.05 | 0.02 | 0.03 | -0.03 | -0.02 | -0.02 | -0.01 | 0.03 | -0.06 | 0.04 | 1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.80 | 1.14 | 8.34% | 3.43% | 27.2% |
| 2 | 0.25 | 0.55 | 2.15% | 2.28% | 18.1% |
| 5 | 0.27 | 0.52 | 1.87% | 1.53% | 12.1% |
| 10 | 0.11 | 0.33 | 0.63% | 1.06% | 8.4% |
| 20 | 0.07 | 0.26 | 0.33% | 0.76% | 6.0% |
| 40 | 0.08 | 0.27 | 0.38% | 0.59% | 4.7% |
| 60 | 0.17 | 0.36 | 0.72% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.60 | -1.01 | -0.75 | -0.27 | -0.44 | 0.26 | 0.07 | 0.43 | 0.48 | -0.37 | 0.17 | 0.23 | -0.57 | -0.14 | -0.27 | -0.60 | -0.63 | -0.57 | -0.93 | -0.99 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.36 | 1.87 | 1.57 | 1.87 | 1.57 | 1.87 | 1.57 |
| 2023 | 0.31 | 0.05 | -0.40 | 0.05 | -0.40 | 0.05 | -0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: 85% of the gross P&L (57% of the absolute contributions); top 10 names: 148%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 11.82% against 11.99%).
- Against the market: long side -3.11% a year (Sharpe -0.59), short side 15.17% (Sharpe 1.30; positive = its names lagged the market); long share -26%. Raw: long -1.27%, short 13.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 1.03% | 0.17 | 0.29 |
| mid | 71% | 8.48% | 0.97 | 0.30 |
| high | 21% | 2.48% | 0.46 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BDE@2010-06-11 | CLAR | 6.762% | 56.4% | 304 |
| AFRM@2021-01-13 | AFRM | 3.068% | 25.6% | 446 |
| TWOU@2014-03-28 | TWOU | 2.739% | 22.8% | 329 |
| EVH@2015-06-05 | EVH | 2.114% | 17.6% | 447 |
| TGI@2004-01-02 | TGI | 1.919% | 16.0% | 447 |
| SSYS@2004-01-02 | SSYS | -1.806% | -15.1% | 447 |
| ROIV@2021-10-01 | ROIV | -1.675% | -14.0% | 204 |
| EGHT@2004-01-02 | EGHT | 1.599% | 13.3% | 143 |
| PACB@2010-10-27 | PACB | 1.586% | 13.2% | 404 |
| TLRY@2018-07-19 | TLRY | 1.430% | 11.9% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-26 | BDE@2010-06-11 | CLAR | -0.32024 | -17.4% | 5.5648% | 23.3% |  |
| 2022-08-29 | BDE@2010-06-11 | CLAR | -0.31865 | -15.8% | 5.0297% | 21.1% |  |
| 2023-01-03 | ESTE@2011-01-26 | ESTE | -0.39573 | -8.4% | 3.3094% | 13.9% |  |
| 2022-02-25 | EVBG@2016-09-16 | EVBG | -0.09054 | -33.9% | 3.0669% | 12.9% |  |
| 2022-03-25 | TLRY@2018-07-19 | TLRY | -0.12151 | 22.8% | -2.7720% | -11.6% |  |
| 2023-05-01 | TWOU@2014-03-28 | TWOU | -0.17770 | -15.2% | 2.6943% | 11.3% |  |
| 2022-02-28 | EVBG@2016-09-16 | EVBG | -0.09129 | 29.1% | -2.6573% | -11.1% |  |
| 2023-05-25 | ACXM@2004-01-02 | RAMP | -0.22621 | -11.7% | 2.6523% | 11.1% |  |
| 2022-10-17 | EVA@2015-04-29 | EVA | -0.28026 | 8.9% | -2.4974% | -10.5% |  |
| 2022-12-28 | ESTE@2011-01-26 | ESTE | -0.39426 | -6.1% | 2.4027% | 10.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.86 | -0.77 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **4,978**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
