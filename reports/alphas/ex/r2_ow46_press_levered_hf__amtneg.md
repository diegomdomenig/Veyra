# r2_ow46_press_levered_hf__amtneg

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; numerator only, losing holders only: HF stake under loss.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -832% / 21% / -67% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.44 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / -0.40% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.09 | 0.12 |
| residual Sharpe after momentum and reversal | 0.35 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.24 |
| rank IC x 100 | -0.14 | 0.30 |
| IC t-stat | -1.11 | 2.55 |
| P&L t-stat, gross, unsmoothed | 0.26 | 0.34 |
| Sharpe, gross, best-net half-life | -0.23 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.09 | **0.35** | -0.13 | -0.15 | 0.09 |
| unsmoothed (h0) | 0.09 | 0.35 | -0.13 | -0.15 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.03 | -0.20 | -0.08 | 0.09 | -0.37 | -0.21 | 0.24 | -0.20 | -0.01 | 0.28 | 0.12 | 0.25 | 0.04 | -0.27 | 0.34 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.44 | 0.09 | -6.93% | 6.93% | 55.0% |
| 2 | -1.12 | -0.09 | -3.13% | 2.64% | 20.9% |
| 5 | -0.79 | -0.17 | -2.15% | 1.44% | 11.4% |
| 10 | -0.65 | -0.22 | -1.73% | 0.88% | 7.0% |
| 20 | -0.57 | -0.25 | -1.49% | 0.57% | 4.6% |
| 40 | -0.50 | -0.24 | -1.30% | 0.43% | 3.4% |
| 60 | -0.47 | -0.23 | -1.22% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.17 | -0.21 | -0.22 | -0.24 | -0.27 | -0.30 | -0.13 | -0.19 | -0.18 | -0.11 | -0.01 | -0.10 | -0.12 | -0.11 | -0.18 | -0.18 | -0.06 | -0.05 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.94 | -0.45 | -4.20 | -0.45 | -4.20 | -1.34 | -1.73 |
| 2013 | -0.12 | -1.39 | -5.65 | -1.39 | -5.65 | -0.71 | -1.07 |
| 2014 | -0.60 | 0.56 | -2.60 | 0.56 | -2.60 | -0.14 | -0.44 |
| 2015 | 0.03 | 1.39 | -1.04 | 1.39 | -1.04 | 0.72 | 0.42 |
| 2016 | 0.34 | 1.05 | -1.20 | 1.05 | -1.20 | 1.27 | 1.01 |
| 2017 | -0.55 | -0.32 | -3.24 | -0.32 | -3.24 | -0.74 | -1.01 |
| 2018 | 0.45 | 0.35 | -2.69 | 0.35 | -2.69 | -0.31 | -0.61 |
| 2019 | 0.74 | 0.51 | -2.00 | 0.51 | -2.00 | -0.61 | -0.92 |
| 2020 | 0.10 | -0.42 | -2.23 | -0.42 | -2.23 | -0.44 | -0.60 |
| 2021 | -0.87 | -0.41 | -2.48 | -0.41 | -2.48 | -0.38 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.09

- Top 1% of name-days: -832% of the gross P&L (21% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.51% against 0.25%).
- Against the market: long side 0.12% a year (Sharpe 0.06), short side 0.13% (Sharpe 0.04; positive = its names lagged the market); long share 48%. Raw: long 8.18%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 441% | 1.12% | 0.55 | 0.36 |
| mid | -103% | -0.26% | -0.16 | 0.35 |
| high | -238% | -0.61% | -0.50 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.094% | -37.0% | 2309 |
| GME@2004-01-02 | GME | -0.090% | -35.5% | 2276 |
| ACAD@2004-05-27 | ACAD | -0.081% | -31.6% | 2232 |
| BAS@2005-12-09 | BAS | 0.080% | 31.3% | 1376 |
| AKN@2004-11-24 | AKRX | 0.079% | 30.9% | 1754 |
| CRC@2014-12-01 | CRC | 0.077% | 30.3% | 936 |
| ONCE@2015-01-30 |  | -0.071% | -27.8% | 968 |
| ARVN@2018-09-27 | ARVN | -0.068% | -26.9% | 518 |
| FPRX@2013-09-18 | FPRX | -0.066% | -26.0% | 1148 |
| WFR@2004-01-02 | SUNE | 0.063% | 24.9% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00689 | 120.1% | -0.8272% | -32.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00502 | 95.1% | -0.4773% | -18.8% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.00718 | 56.9% | -0.4084% | -16.1% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00563 | 71.5% | -0.4023% | -15.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00125 | 295.4% | 0.3703% | 14.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00322 | 114.4% | -0.3686% | -14.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00208 | 170.8% | -0.3556% | -14.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00313 | 112.2% | -0.3509% | -13.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00444 | 77.5% | -0.3444% | -13.5% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00524 | 65.2% | -0.3414% | -13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.13 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **41,750**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
