# r2_ow46_press_levered_hf__xact

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; resid on the same score from non-HF ACT filers.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 16% / 13% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.48 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.75 |
| residual Sharpe after momentum and reversal | 0.90 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.84 |
| rank IC x 100 | 0.11 | 0.16 |
| IC t-stat | 1.81 | 2.34 |
| P&L t-stat, gross, unsmoothed | 2.27 | 2.40 |
| Sharpe, gross, best-net half-life | 0.18 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.90** | 0.01 | -0.09 | 0.03 |
| unsmoothed (h0) | 0.74 | 0.90 | 0.01 | -0.09 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | 0.03 | 0.03 | -0.01 | -0.01 | 0.29 | 0.09 | 0.13 | 0.08 | -0.13 | -0.14 | -0.16 | -0.16 | 0.08 | 0.12 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.48 | 0.74 | -4.52% | 5.62% | 44.6% |
| 2 | -1.30 | 0.39 | -2.33% | 2.77% | 22.0% |
| 5 | -1.03 | 0.21 | -1.86% | 1.98% | 15.7% |
| 10 | -0.86 | 0.11 | -1.55% | 1.50% | 11.9% |
| 20 | -0.67 | 0.09 | -1.21% | 1.13% | 8.9% |
| 40 | -0.46 | 0.14 | -0.86% | 0.86% | 6.8% |
| 60 | -0.35 | 0.18 | -0.66% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.05 | 0.02 | 0.03 | 0.02 | 0.02 | -0.00 | -0.04 | 0.02 | 0.03 | 0.10 | 0.09 | 0.09 | 0.10 | 0.04 | 0.07 | 0.07 | 0.09 | 0.05 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 1.72 | -2.89 | 1.72 | -2.89 | -0.15 | -0.91 |
| 2013 | -0.23 | -2.11 | -7.47 | -2.11 | -7.47 | -0.89 | -1.66 |
| 2014 | 0.15 | 1.57 | -1.91 | 1.57 | -1.91 | 1.57 | 0.91 |
| 2015 | 0.59 | 1.57 | -1.28 | 1.57 | -1.28 | 0.75 | 0.33 |
| 2016 | 0.07 | 1.09 | -1.60 | 1.09 | -1.60 | -0.65 | -1.24 |
| 2017 | 0.01 | 1.02 | -2.38 | 1.02 | -2.38 | -0.10 | -0.70 |
| 2018 | 0.28 | 0.45 | -3.24 | 0.45 | -3.24 | 0.34 | -0.20 |
| 2019 | 0.47 | 0.94 | -2.32 | 0.94 | -2.32 | -0.83 | -1.41 |
| 2020 | 0.15 | 0.11 | -2.35 | 0.11 | -2.35 | 0.53 | 0.12 |
| 2021 | -0.25 | 0.57 | -2.40 | 0.57 | -2.40 | 0.60 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: 43% of the gross P&L (16% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.45% against 1.35%).
- Against the market: long side 0.80% a year (Sharpe 0.55), short side 0.54% (Sharpe 0.32; positive = its names lagged the market); long share 60%. Raw: long 8.69%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.45% | 0.39 | 0.37 |
| mid | 28% | 0.37% | 0.33 | 0.33 |
| high | 38% | 0.52% | 0.63 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.084% | -6.3% | 1946 |
| ZGNX@2010-11-23 | ZGNX | 0.062% | 4.6% | 1569 |
| XON@2013-08-08 |  | 0.055% | 4.1% | 1338 |
| AXSM@2015-11-19 | AXSM | 0.053% | 3.9% | 690 |
| NVRO@2014-11-06 | NVRO | 0.044% | 3.3% | 1547 |
| AXK@2004-01-02 | AXDX | 0.044% | 3.3% | 1297 |
| PTCT@2013-06-20 | PTCT | -0.041% | -3.1% | 1818 |
| OCGN@2019-09-30 | OCGN | 0.040% | 3.0% | 208 |
| W@2014-10-02 | W | 0.039% | 2.9% | 1569 |
| NLNK@2011-11-11 | NLNK | -0.039% | -2.9% | 1044 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00188 | 295.4% | -0.5547% | -4.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00230 | 172.2% | 0.3959% | 2.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00216 | 151.2% | 0.3268% | 2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00230 | 114.4% | -0.2628% | -2.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00209 | 120.1% | -0.2513% | -1.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00275 | 88.3% | -0.2429% | -1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00202 | 112.2% | -0.2269% | -1.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00221 | 96.0% | -0.2123% | -1.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00231 | 85.3% | -0.1975% | -1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00150 | 130.4% | -0.1962% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.14 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **41,876**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
