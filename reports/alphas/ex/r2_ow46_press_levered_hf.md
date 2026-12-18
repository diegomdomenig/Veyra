# r2_ow46_press_levered_hf

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; HF filers, g = LEV percentile, w = 10, SNAP, ORTH (catalogue).

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.27 / 1.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 16% / 13% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.07 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 3.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.59 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.06 | 0.94 |
| residual Sharpe after momentum and reversal | 1.27 | 1.34 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.00 |
| rank IC x 100 | 0.23 | 0.30 |
| IC t-stat | 3.07 | 3.27 |
| P&L t-stat, gross, unsmoothed | 3.11 | 2.93 |
| Sharpe, gross, best-net half-life | 0.53 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.06 | **1.27** | -0.00 | -0.13 | 0.05 |
| unsmoothed (h0) | 1.06 | 1.27 | -0.00 | -0.13 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | 0.08 | 0.04 | -0.03 | 0.02 | 0.35 | 0.08 | 0.18 | 0.09 | -0.19 | -0.20 | -0.22 | -0.21 | 0.14 | 0.18 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.59 | 1.06 | -3.52% | 5.61% | 44.6% |
| 2 | -0.68 | 0.72 | -1.47% | 2.76% | 21.9% |
| 5 | -0.50 | 0.54 | -1.06% | 1.98% | 15.7% |
| 10 | -0.34 | 0.47 | -0.74% | 1.50% | 11.9% |
| 20 | -0.15 | 0.49 | -0.33% | 1.13% | 8.9% |
| 40 | 0.00 | 0.52 | 0.01% | 0.86% | 6.8% |
| 60 | 0.08 | 0.53 | 0.17% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.14 | 0.11 | 0.11 | 0.09 | 0.07 | 0.05 | 0.02 | 0.06 | 0.07 | 0.16 | 0.13 | 0.14 | 0.15 | 0.06 | 0.07 | 0.06 | 0.08 | 0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.81 | -2.48 | 1.81 | -2.48 | 0.13 | -0.62 |
| 2013 | -0.19 | -2.04 | -7.19 | -2.04 | -7.19 | -0.93 | -1.70 |
| 2014 | 0.33 | 2.26 | -0.90 | 2.26 | -0.90 | 2.04 | 1.46 |
| 2015 | 0.77 | 2.08 | -0.26 | 2.08 | -0.26 | 1.22 | 0.86 |
| 2016 | 0.22 | 1.49 | -0.61 | 1.49 | -0.61 | -0.00 | -0.51 |
| 2017 | -0.04 | 0.84 | -2.18 | 0.84 | -2.18 | 0.10 | -0.46 |
| 2018 | 0.39 | 0.84 | -2.29 | 0.84 | -2.29 | 0.91 | 0.42 |
| 2019 | 0.67 | 1.64 | -1.04 | 1.64 | -1.04 | -0.63 | -1.17 |
| 2020 | 0.28 | 0.12 | -1.79 | 0.12 | -1.79 | 1.15 | 0.86 |
| 2021 | -0.06 | 1.11 | -1.18 | 1.11 | -1.18 | 0.32 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.06

- Top 1% of name-days: 42% of the gross P&L (16% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 2.44% against 2.34%).
- Against the market: long side 1.44% a year (Sharpe 0.90), short side 0.90% (Sharpe 0.49; positive = its names lagged the market); long share 62%. Raw: long 9.33%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.81% | 0.62 | 0.37 |
| mid | 33% | 0.77% | 0.62 | 0.33 |
| high | 32% | 0.76% | 0.80 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.074% | 3.2% | 1569 |
| PBYI@2012-10-19 | PBYI | -0.070% | -3.0% | 1946 |
| AXSM@2015-11-19 | AXSM | 0.058% | 2.5% | 690 |
| XON@2013-08-08 |  | 0.052% | 2.2% | 1338 |
| AXK@2004-01-02 | AXDX | 0.050% | 2.1% | 1297 |
| NVRO@2014-11-06 | NVRO | 0.050% | 2.1% | 1547 |
| TRGP@2010-12-07 | TRGP | 0.047% | 2.0% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.042% | -1.8% | 1906 |
| OCGN@2019-09-30 | OCGN | 0.042% | 1.8% | 208 |
| EGHT@2004-01-02 | EGHT | 0.042% | 1.8% | 2302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00182 | 295.4% | -0.5368% | -2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00231 | 172.2% | 0.3975% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00252 | 151.2% | 0.3806% | 1.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00216 | 120.1% | -0.2594% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00215 | 114.4% | -0.2464% | -1.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00275 | 88.3% | -0.2426% | -1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00207 | 112.2% | -0.2326% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00182 | 121.7% | -0.2214% | -0.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00211 | 103.9% | 0.2193% | 0.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00201 | 106.0% | 0.2127% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.28 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **40,560**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
