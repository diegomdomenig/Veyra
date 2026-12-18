# r2_in32_plan_stop__noiii_h30

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 30); 4 of 5 months; without condition (iii).

Family IN, catalogue idea IN32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-1.53** |
| Sharpe, gross, unsmoothed | -1.69 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -1.53 / -1.67 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -1.26 / -1.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 21% / 31% |
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0127 / 1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -1.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.76 |
| Sharpe, net, traded one session later | -1.75 |
| Sharpe, net of the cost model ($100M) | -2.02 |
| annual return, net of 5 bps | -5.02% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -5.49% / 1.13% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -1.53 | -1.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -1.69 | -1.37 |
| residual Sharpe after momentum and reversal | -1.53 | -1.43 |
| Sharpe, gross, returns clipped at ±30% | -1.26 | -0.93 |
| rank IC x 100 | 0.70 | 0.44 |
| IC t-stat | 1.20 | 1.07 |
| P&L t-stat, gross, unsmoothed | -2.44 | -2.20 |
| Sharpe, gross, best-net half-life | -1.53 | -1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.76 | -1.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -1.53 | **-1.53** | -0.15 | 0.01 | 0.08 |
| unsmoothed (h0) | -1.69 | -1.67 | -0.06 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.33 | 0.27 | 0.20 | 0.07 | 0.21 | -0.31 | -0.05 | 0.12 | -0.29 | -0.27 | -0.54 | -0.36 | -0.50 | 0.20 | 0.50 | -1.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.05 | -1.69 | -6.77% | 0.95% | 7.6% |
| 2 | -2.12 | -1.80 | -6.87% | 0.80% | 6.3% |
| 5 | -2.25 | -1.95 | -7.04% | 0.68% | 5.4% |
| 10 | -2.30 | -2.03 | -6.96% | 0.57% | 4.5% |
| 20 | -2.17 | -1.92 | -6.29% | 0.48% | 3.8% |
| 40 | -1.94 | -1.71 | -5.51% | 0.42% | 3.3% |
| 60 | -1.76 | -1.53 | -5.02% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.70 | 0.55 | 0.49 | 0.49 | 0.55 | 0.66 | 0.67 | 0.55 | 0.51 | 0.41 | 0.37 | 0.41 | 0.34 | 0.32 | 0.28 | 0.26 | 0.26 | 0.32 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.86 | -2.25 | -2.46 | -1.75 | -2.13 | -2.25 | -2.46 |
| 2023 | -0.47 | -0.59 | -0.85 | -1.62 | -1.97 | -0.59 | -0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -1.53

- Top 1% of name-days: 52% of the gross P&L (21% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe -1.26 (return a year -3.57% against -4.37%).
- Against the market: long side -5.49% a year (Sharpe -1.10), short side 1.13% (Sharpe 0.39; positive = its names lagged the market); long share 126%. Raw: long -4.61%, short 0.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | -1.78% | -1.53 | 0.27 |
| mid | 10% | -0.42% | -0.30 | 0.33 |
| high | 50% | -2.17% | -1.05 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARQT@2020-01-31 | ARQT | -0.373% | 8.5% | 251 |
| CVNA@2017-04-28 | CVNA | -0.308% | 7.0% | 481 |
| OM@2020-09-15 | OM | -0.283% | 6.5% | 147 |
| COIN@2021-04-14 | COIN | -0.263% | 6.0% | 438 |
| TWST@2018-10-31 | TWST | -0.261% | 6.0% | 501 |
| RDFN@2017-07-28 | RDFN | -0.255% | 5.8% | 420 |
| ADPT@2019-06-27 | ADPT | -0.232% | 5.3% | 461 |
| ROIV@2021-10-01 | ROIV | 0.219% | -5.0% | 249 |
| AFRM@2021-01-13 | AFRM | 0.202% | -4.6% | 500 |
| EXTR@2004-01-02 | EXTR | 0.201% | -4.6% | 480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-10 | XMTR@2021-06-30 | XMTR | 0.00681 | 39.9% | 0.2720% | -3.1% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00399 | -67.2% | -0.2678% | 3.1% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.00485 | -53.4% | -0.2590% | 3.0% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.00501 | -49.0% | -0.2455% | 2.8% |  |
| 2023-02-15 | KCAC@2020-08-17 | QS | 0.00671 | 32.3% | 0.2165% | -2.5% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00360 | 58.8% | 0.2117% | -2.4% |  |
| 2023-11-09 | VERX@2020-07-29 | VERX | 0.00982 | 21.0% | 0.2065% | -2.4% |  |
| 2023-07-17 | APLS@2017-11-09 | APLS | 0.00542 | -37.9% | -0.2054% | 2.4% |  |
| 2022-08-05 | HCAT@2019-07-25 | HCAT | 0.00528 | -37.9% | -0.1999% | 2.3% |  |
| 2022-01-10 | ZNGA@2011-12-16 | ZNGA | 0.00477 | 40.7% | 0.1939% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.69

- Top 1% of name-days: 58% of the gross P&L (32% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe -1.48 (return a year -4.65% against -5.56%).
- Against the market: long side -7.06% a year (Sharpe -1.27), short side 1.51% (Sharpe 0.43; positive = its names lagged the market); long share 127%. Raw: long -6.17%, short 0.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | -3.64% | -1.94 | 0.26 |
| mid | 3% | -0.19% | -0.09 | 0.33 |
| high | 31% | -1.74% | -0.78 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VTYX@2021-10-21 | VTYX | -0.625% | 11.2% | 230 |
| SILK@2019-04-04 | SILK | -0.621% | 11.2% | 501 |
| RDFN@2017-07-28 | RDFN | -0.563% | 10.1% | 420 |
| FIVN@2014-04-04 | FIVN | 0.410% | -7.4% | 501 |
| CDLX@2018-02-09 | CDLX | -0.374% | 6.7% | 293 |
| RVNC@2014-02-06 | RVNC | -0.369% | 6.6% | 501 |
| TWST@2018-10-31 | TWST | -0.365% | 6.6% | 501 |
| XMTR@2021-06-30 | XMTR | -0.331% | 6.0% | 376 |
| ROIV@2021-10-01 | ROIV | 0.328% | -5.9% | 249 |
| ETSY@2015-04-16 | ETSY | -0.316% | 5.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00997 | -80.6% | -0.8037% | 7.3% | yes |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.01216 | -53.4% | -0.6494% | 5.9% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.01094 | -49.0% | -0.5363% | 4.9% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00667 | 75.9% | 0.5060% | -4.6% |  |
| 2023-03-01 | XMTR@2021-06-30 | XMTR | 0.01052 | -39.5% | -0.4156% | 3.8% |  |
| 2022-11-10 | CDLX@2018-02-09 | CDLX | 0.01214 | 33.2% | 0.4035% | -3.6% |  |
| 2023-01-10 | OSH@2020-08-06 | OSH | 0.01308 | 27.5% | 0.3593% | -3.2% |  |
| 2023-05-10 | XMTR@2021-06-30 | XMTR | 0.00897 | 39.9% | 0.3582% | -3.2% |  |
| 2023-07-12 | SILK@2019-04-04 | SILK | 0.01179 | -28.6% | -0.3369% | 3.0% |  |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00660 | -49.9% | -0.3297% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.09 | 0.96 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **5,132**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
