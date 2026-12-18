# r2_ow46_press_levered_hf__raw

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; z(HP) without the ORTH step.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 16% / 9% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.66 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.49 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.69% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.52 |
| residual Sharpe after momentum and reversal | 1.23 | 1.21 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.56 |
| rank IC x 100 | 0.22 | 0.27 |
| IC t-stat | 2.66 | 2.41 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.71 |
| Sharpe, gross, best-net half-life | 0.45 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **1.23** | -0.01 | -0.32 | 0.22 |
| unsmoothed (h0) | 0.72 | 1.23 | -0.01 | -0.32 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.17 | 0.03 | 0.05 | -0.02 | -0.02 | 0.43 | 0.14 | 0.20 | 0.17 | -0.22 | -0.25 | -0.22 | -0.23 | 0.14 | 0.28 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.49 | 0.72 | -3.88% | 5.49% | 43.5% |
| 2 | -0.77 | 0.42 | -1.93% | 2.74% | 21.8% |
| 5 | -0.60 | 0.29 | -1.50% | 1.97% | 15.6% |
| 10 | -0.41 | 0.29 | -1.01% | 1.49% | 11.9% |
| 20 | -0.17 | 0.38 | -0.42% | 1.12% | 8.9% |
| 40 | 0.01 | 0.43 | 0.02% | 0.86% | 6.8% |
| 60 | 0.08 | 0.45 | 0.21% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.13 | 0.09 | 0.08 | 0.08 | 0.06 | 0.04 | 0.00 | 0.03 | 0.04 | 0.12 | 0.14 | 0.13 | 0.15 | 0.06 | 0.06 | 0.07 | 0.09 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.41 | -2.30 | 1.41 | -2.30 | -0.68 | -1.09 |
| 2013 | -0.12 | -0.92 | -5.27 | -0.92 | -5.27 | 0.01 | -0.58 |
| 2014 | 0.38 | 2.17 | -0.43 | 2.17 | -0.43 | 1.76 | 1.27 |
| 2015 | 0.80 | 1.95 | 0.06 | 1.95 | 0.06 | 1.32 | 1.02 |
| 2016 | 0.13 | 1.05 | -0.79 | 1.05 | -0.79 | -0.50 | -0.95 |
| 2017 | -0.16 | 0.17 | -2.57 | 0.17 | -2.57 | -0.21 | -0.72 |
| 2018 | 0.43 | 0.52 | -2.33 | 0.52 | -2.33 | 1.25 | 0.80 |
| 2019 | 0.56 | 1.03 | -1.51 | 1.03 | -1.51 | -1.37 | -1.82 |
| 2020 | 0.08 | -0.68 | -2.08 | -0.68 | -2.08 | 1.23 | 1.00 |
| 2021 | -0.02 | 1.06 | -0.85 | 1.06 | -0.85 | 0.72 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 25% of the gross P&L (16% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.93% against 1.86%).
- Against the market: long side 0.84% a year (Sharpe 0.53), short side 0.99% (Sharpe 0.50; positive = its names lagged the market); long share 46%. Raw: long 8.71%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.49% | 0.38 | 0.37 |
| mid | 38% | 0.70% | 0.51 | 0.34 |
| high | 36% | 0.66% | 0.65 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.070% | 3.8% | 1574 |
| PBYI@2012-10-19 | PBYI | -0.067% | -3.6% | 1951 |
| AVII@2004-01-02 | SRPT | -0.057% | -3.0% | 2328 |
| AXSM@2015-11-19 | AXSM | 0.053% | 2.8% | 695 |
| AXK@2004-01-02 | AXDX | 0.047% | 2.5% | 1302 |
| XON@2013-08-08 |  | 0.046% | 2.4% | 1343 |
| NVRO@2014-11-06 | NVRO | 0.045% | 2.4% | 1552 |
| ALLK@2018-07-19 | ALLK | -0.043% | -2.3% | 610 |
| TRGP@2010-12-07 | TRGP | 0.042% | 2.3% | 2517 |
| EGHT@2004-01-02 | EGHT | 0.039% | 2.1% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00247 | 199.7% | -0.4928% | -2.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00153 | 295.4% | -0.4533% | -2.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00238 | 172.2% | 0.4096% | 2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00222 | 151.2% | 0.3351% | 1.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00244 | 110.5% | -0.2696% | -1.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00273 | 88.3% | -0.2407% | -1.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00192 | 120.1% | -0.2304% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00190 | 114.4% | -0.2178% | -1.2% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00222 | -91.8% | -0.2039% | -1.1% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00165 | 121.7% | -0.2002% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.27 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **40,812**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
