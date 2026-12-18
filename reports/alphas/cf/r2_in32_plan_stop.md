# r2_in32_plan_stop

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months.

Family IN, catalogue idea IN32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-1.44** |
| Sharpe, gross, unsmoothed | -1.82 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -1.49 / -2.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -1.30 / -1.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 23% / -10% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 0.74 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0090 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -1.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.67 |
| Sharpe, net, traded one session later | -1.65 |
| Sharpe, net of the cost model ($100M) | -1.90 |
| annual return, net of 5 bps | -4.47% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -4.49% / 0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -1.44 | -1.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -1.82 | -1.77 |
| residual Sharpe after momentum and reversal | -1.49 | -1.50 |
| Sharpe, gross, returns clipped at ±30% | -1.30 | -1.23 |
| rank IC x 100 | 0.36 | 0.38 |
| IC t-stat | 0.74 | 0.92 |
| P&L t-stat, gross, unsmoothed | -2.35 | -2.35 |
| Sharpe, gross, best-net half-life | -1.44 | -1.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.67 | -1.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -1.44 | **-1.49** | 0.08 | -0.01 | 0.02 |
| unsmoothed (h0) | -1.82 | -2.01 | 0.20 | -0.02 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.10 | 0.26 | 0.17 | 0.07 | 0.02 | 0.11 | 0.01 | 0.10 | -0.10 | -0.33 | -0.51 | -0.28 | -0.47 | 0.24 | 0.39 | -1.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.15 | -1.82 | -6.57% | 0.79% | 6.3% |
| 2 | -2.15 | -1.86 | -6.43% | 0.60% | 4.8% |
| 5 | -2.00 | -1.75 | -5.98% | 0.52% | 4.2% |
| 10 | -1.90 | -1.65 | -5.58% | 0.48% | 3.8% |
| 20 | -1.89 | -1.65 | -5.35% | 0.43% | 3.4% |
| 40 | -1.83 | -1.60 | -4.98% | 0.39% | 3.1% |
| 60 | -1.67 | -1.44 | -4.47% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.41 | 0.40 | 0.40 | 0.33 | 0.32 | 0.33 | 0.30 | 0.15 | 0.19 | 0.14 | 0.13 | 0.10 | 0.04 | -0.00 | 0.06 | 0.12 | 0.03 | 0.07 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.24 | -2.29 | -2.52 | -2.44 | -2.78 | -2.29 | -2.52 |
| 2023 | -0.53 | -0.55 | -0.78 | -1.16 | -1.49 | -0.55 | -0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -1.44

- Top 1% of name-days: 62% of the gross P&L (23% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe -1.30 (return a year -3.42% against -3.86%).
- Against the market: long side -4.49% a year (Sharpe -1.15), short side 0.64% (Sharpe 0.30; positive = its names lagged the market); long share 117%. Raw: long -3.60%, short -0.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | -1.05% | -0.94 | 0.25 |
| mid | 4% | -0.15% | -0.10 | 0.32 |
| high | 69% | -2.67% | -1.37 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OM@2020-09-15 | OM | -0.380% | 9.8% | 147 |
| CVNA@2017-04-28 | CVNA | -0.276% | 7.2% | 481 |
| ROIV@2021-10-01 | ROIV | 0.275% | -7.1% | 249 |
| AFRM@2021-01-13 | AFRM | 0.243% | -6.3% | 500 |
| FRSH@2021-09-22 | FRSH | 0.238% | -6.2% | 312 |
| DUOL@2021-07-28 | DUOL | 0.230% | -6.0% | 356 |
| KRTX@2019-06-28 | KRTX | 0.213% | -5.5% | 480 |
| FROG@2020-09-16 | FROG | 0.208% | -5.4% | 501 |
| BILL@2019-12-12 | BILL | -0.195% | 5.1% | 501 |
| ADPT@2019-06-27 | ADPT | -0.189% | 4.9% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-10 | XMTR@2021-06-30 | XMTR | 0.00641 | 39.9% | 0.2559% | -3.3% |  |
| 2023-07-17 | APLS@2017-11-09 | APLS | 0.00591 | -37.9% | -0.2241% | 2.9% |  |
| 2023-03-01 | XMTR@2021-06-30 | XMTR | 0.00556 | -39.5% | -0.2197% | 2.9% |  |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00433 | -49.9% | -0.2159% | 2.8% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | 0.00415 | 51.2% | 0.2123% | -2.8% |  |
| 2023-10-10 | ETNB@2019-11-11 | ETNB | 0.00570 | -37.1% | -0.2113% | 2.8% |  |
| 2022-11-10 | BROS@2021-09-15 | BROS | 0.00944 | 22.4% | 0.2111% | -2.8% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00292 | 71.8% | 0.2096% | -2.7% |  |
| 2023-02-03 | BILL@2019-12-12 | BILL | 0.00772 | -26.7% | -0.2059% | 2.7% |  |
| 2023-04-17 | ROIV@2021-10-01 | ROIV | 0.00967 | 19.8% | 0.1918% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.82

- Top 1% of name-days: 99% of the gross P&L (33% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe -1.70 (return a year -5.12% against -5.53%).
- Against the market: long side -6.73% a year (Sharpe -1.55), short side 1.23% (Sharpe 0.52; positive = its names lagged the market); long share 122%. Raw: long -5.86%, short 0.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | -1.10% | -0.72 | 0.25 |
| mid | 25% | -1.39% | -0.73 | 0.32 |
| high | 55% | -3.04% | -1.47 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDFN@2017-07-28 | RDFN | -0.462% | 8.4% | 420 |
| YMAB@2018-09-21 | YMAB | 0.436% | -7.9% | 210 |
| FRSH@2021-09-22 | FRSH | 0.432% | -7.8% | 312 |
| XMTR@2021-06-30 | XMTR | -0.412% | 7.4% | 376 |
| OSH@2020-08-06 |  | 0.383% | -6.9% | 355 |
| APLS@2017-11-09 | APLS | 0.380% | -6.9% | 501 |
| INSW@2016-12-01 | INSW | 0.371% | -6.7% | 501 |
| DASH@2020-12-09 | DASH | -0.326% | 5.9% | 501 |
| CDLX@2018-02-09 | CDLX | -0.319% | 5.8% | 293 |
| U@2020-09-18 | U | -0.308% | 5.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-10 | CDLX@2018-02-09 | CDLX | 0.01762 | 33.2% | 0.5856% | -5.3% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.01000 | -53.4% | -0.5341% | 4.9% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00609 | 75.9% | 0.4619% | -4.2% |  |
| 2023-01-10 | OSH@2020-08-06 | OSH | 0.01304 | 27.5% | 0.3583% | -3.3% |  |
| 2022-11-08 | HOOD@2021-07-29 | HOOD | 0.01733 | -19.0% | -0.3299% | 3.0% |  |
| 2022-06-24 | ZEN@2014-05-15 | ZEN | 0.01172 | 28.0% | 0.3280% | -3.0% |  |
| 2022-06-09 | AMPH@2014-06-25 | AMPH | 0.01512 | -21.2% | -0.3199% | 2.9% |  |
| 2022-11-04 | CDLX@2018-02-09 | CDLX | 0.01756 | -18.1% | -0.3187% | 2.9% |  |
| 2022-05-10 | CARG@2017-10-12 | CARG | 0.01346 | -22.9% | -0.3078% | 2.8% |  |
| 2022-05-10 | YMAB@2018-09-21 | YMAB | 0.01384 | 22.0% | 0.3047% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.89 | 0.65 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **5,146**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
