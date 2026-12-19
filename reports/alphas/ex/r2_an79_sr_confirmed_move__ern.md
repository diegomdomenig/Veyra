# r2_an79_sr_confirmed_move__ern

As main on shocks with an earnings / guidance article known in d-1 .. d only (overlaps post-earnings drift).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 20% / -0% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / -0.60% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | -0.02 |
| residual Sharpe after momentum and reversal | 0.28 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.37 |
| rank IC x 100 | -0.01 | 0.02 |
| IC t-stat | -0.30 | 0.47 |
| P&L t-stat, gross, unsmoothed | 0.81 | -0.05 |
| Sharpe, gross, best-net half-life | 0.43 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.28** | 0.28 | -0.01 | 0.28 |
| unsmoothed (h0) | 0.25 | 0.22 | 0.22 | -0.07 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.03 | 0.16 | -0.01 | -0.01 | -0.02 | 0.51 | -0.03 | 0.25 | 0.09 | -0.24 | -0.21 | -0.21 | -0.18 | 0.19 | 0.30 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.25 | -2.90% | 3.99% | 31.6% |
| 2 | -0.65 | -0.10 | -3.04% | 2.34% | 18.6% |
| 5 | -0.58 | -0.09 | -2.08% | 1.50% | 11.9% |
| 10 | -0.32 | 0.09 | -0.94% | 0.96% | 7.6% |
| 20 | -0.02 | 0.33 | -0.05% | 0.66% | 5.3% |
| 40 | 0.11 | 0.41 | 0.27% | 0.49% | 3.9% |
| 60 | 0.14 | 0.43 | 0.34% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.00 | -0.02 | 0.01 | 0.02 | 0.02 | 0.04 | -0.02 | -0.03 | -0.06 | -0.05 | -0.06 | -0.03 | 0.02 | 0.01 | 0.04 | 0.06 | 0.03 | -0.00 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.14 | -0.40 | -1.42 | -2.23 | -0.14 | -0.40 |
| 2013 | 0.09 | 1.39 | 1.00 | 0.85 | -0.11 | 1.39 | 1.00 |
| 2014 | -0.11 | 0.30 | -0.13 | 0.32 | -0.75 | 0.30 | -0.13 |
| 2015 | -0.45 | 0.01 | -0.37 | -2.30 | -3.25 | 0.01 | -0.37 |
| 2016 | 0.22 | 0.13 | -0.21 | 1.47 | 0.71 | 0.13 | -0.21 |
| 2017 | -0.19 | 0.38 | -0.01 | 0.66 | -0.35 | 0.38 | -0.01 |
| 2018 | -0.11 | 1.64 | 1.35 | -0.39 | -1.43 | 1.64 | 1.35 |
| 2019 | 0.04 | -0.39 | -0.64 | 0.63 | -0.35 | -0.39 | -0.64 |
| 2020 | 0.14 | 0.16 | -0.08 | 0.06 | -0.53 | 0.16 | -0.08 |
| 2021 | 0.40 | 1.07 | 0.87 | 1.86 | 1.32 | 1.07 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: -21% of the gross P&L (20% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.99% against 1.02%).
- Against the market: long side 1.63% a year (Sharpe 0.68), short side -0.60% (Sharpe -0.34; positive = its names lagged the market); long share 159%. Raw: long 9.49%, short -8.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.27% | 0.30 | 0.15 |
| mid | 37% | 0.38% | 0.31 | 0.32 |
| high | 36% | 0.37% | 0.20 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVETV@2019-02-05 | CVET | 0.102% | 10.0% | 458 |
| AMRS@2010-09-28 | AMRS | -0.098% | -9.6% | 292 |
| TDSC@2004-01-02 | DDD | 0.095% | 9.3% | 2395 |
| W@2014-10-02 | W | -0.091% | -8.9% | 1355 |
| TLRY@2018-07-19 | TLRY | -0.089% | -8.7% | 576 |
| PINS@2019-04-18 | PINS | -0.086% | -8.4% | 415 |
| TSLA@2010-06-29 | TSLA | 0.085% | 8.4% | 2517 |
| ADBE@2004-01-02 | ADBE | 0.079% | 7.7% | 2517 |
| TTD@2016-09-21 | TTD | 0.079% | 7.7% | 1038 |
| FLDM@2011-02-10 | FLDM | -0.078% | -7.6% | 727 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-31 | PINS@2019-04-18 | PINS | -0.01375 | 36.1% | -0.4966% | -4.9% |  |
| 2013-06-04 | ET@2012-03-22 | ET | 0.00881 | 52.4% | 0.4622% | 4.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00263 | 170.8% | 0.4489% | 4.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00390 | 92.6% | 0.3608% | 3.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00248 | 145.0% | 0.3597% | 3.5% |  |
| 2020-11-25 | WORK@2019-06-20 | WORK | -0.00799 | 37.6% | -0.3003% | -2.9% |  |
| 2012-11-12 | AVII@2004-01-02 | SRPT | 0.01500 | 19.3% | 0.2889% | 2.8% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00440 | 65.0% | -0.2859% | -2.8% |  |
| 2020-04-27 | CVETV@2019-02-05 | CVET | 0.00835 | 32.5% | 0.2712% | 2.7% |  |
| 2012-01-13 | TSLA@2010-06-29 | TSLA | 0.01348 | -19.3% | -0.2606% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 46% of the gross P&L (20% of the absolute contributions); top 10 names: -56%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 1.26% against 1.32%).
- Against the market: long side 1.98% a year (Sharpe 0.42), short side -0.67% (Sharpe -0.15; positive = its names lagged the market); long share 151%. Raw: long 9.58%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.69% | 0.29 | 0.12 |
| mid | 95% | 1.26% | 0.40 | 0.30 |
| high | -47% | -0.62% | -0.15 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REXX@2007-07-25 | REXX | -0.398% | -30.0% | 51 |
| AVII@2004-01-02 | SRPT | -0.351% | -26.5% | 189 |
| GCO@2004-01-02 | GCO | 0.336% | 25.4% | 340 |
| SPLK@2012-04-19 | SPLK | -0.335% | -25.3% | 273 |
| ARCT@2017-11-16 | ARCT | -0.329% | -24.9% | 42 |
| ZM@2019-04-18 | ZM | 0.272% | 20.5% | 104 |
| ADBE@2004-01-02 | ADBE | 0.267% | 20.2% | 294 |
| SYRG@2011-07-27 | SRCI | 0.262% | 19.7% | 85 |
| MU@2004-01-02 | MU | -0.234% | -17.7% | 130 |
| SHOP@2015-05-21 | SHOP | -0.228% | -17.2% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.13308 | 35.6% | -4.7441% | -35.9% |  |
| 2021-01-12 | ARCT@2017-11-16 | ARCT | -0.15756 | -9.7% | 1.5333% | 11.6% |  |
| 2020-12-22 | NVTL@2004-01-02 | INSG | -0.06599 | 23.1% | -1.5240% | -11.5% |  |
| 2021-01-22 | INTC@2004-01-02 | INTC | 0.15189 | -9.3% | -1.4104% | -10.7% |  |
| 2019-10-21 | FSCT@2017-10-27 | FSCT | 0.10690 | 12.8% | 1.3652% | 10.3% |  |
| 2015-10-05 | NAV@2004-01-02 | NAV | -0.07165 | 18.7% | -1.3424% | -10.1% |  |
| 2014-10-09 | CREE@2004-01-02 | CREE | -0.23300 | -5.6% | 1.3111% | 9.9% |  |
| 2015-07-22 | REXX@2007-07-25 | REXX | 0.06330 | -19.6% | -1.2390% | -9.4% |  |
| 2016-10-20 | FLDM@2011-02-10 | FLDM | 0.10636 | 11.6% | 1.2362% | 9.3% |  |
| 2014-07-01 | TKR@2004-01-02 | TKR | -0.04247 | -29.0% | 1.2296% | 9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.09 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **94,495**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
