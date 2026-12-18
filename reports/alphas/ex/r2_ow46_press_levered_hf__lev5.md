# r2_ow46_press_levered_hf__lev5

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; LEV percentile, HF filers with LEV above 5 left out.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.21 / 1.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 16% / 14% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 2.90 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.65 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.84 |
| residual Sharpe after momentum and reversal | 1.21 | 1.21 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.90 |
| rank IC x 100 | 0.22 | 0.25 |
| IC t-stat | 2.90 | 2.81 |
| P&L t-stat, gross, unsmoothed | 2.97 | 2.65 |
| Sharpe, gross, best-net half-life | 0.42 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.13 |
| best-net half-life | 60 | 40 |
| style R² | 0.17 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **1.21** | -0.00 | -0.14 | 0.05 |
| unsmoothed (h0) | 0.99 | 1.21 | -0.00 | -0.14 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.10 | 0.09 | 0.04 | -0.05 | 0.01 | 0.34 | 0.10 | 0.17 | 0.09 | -0.17 | -0.20 | -0.21 | -0.19 | 0.13 | 0.17 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.65 | 0.99 | -3.67% | 5.63% | 44.7% |
| 2 | -0.80 | 0.59 | -1.73% | 2.77% | 22.0% |
| 5 | -0.62 | 0.41 | -1.33% | 1.98% | 15.7% |
| 10 | -0.41 | 0.40 | -0.88% | 1.50% | 11.9% |
| 20 | -0.19 | 0.44 | -0.41% | 1.13% | 8.9% |
| 40 | -0.07 | 0.43 | -0.15% | 0.86% | 6.8% |
| 60 | -0.03 | 0.42 | -0.06% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.11 | 0.08 | 0.10 | 0.07 | 0.04 | 0.02 | -0.03 | 0.01 | 0.01 | 0.09 | 0.07 | 0.11 | 0.13 | 0.07 | 0.08 | 0.05 | 0.10 | 0.06 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 1.01 | -3.38 | 1.01 | -3.38 | -0.29 | -0.98 |
| 2013 | -0.28 | -1.26 | -6.66 | -1.26 | -6.66 | -1.18 | -1.92 |
| 2014 | 0.25 | 2.05 | -0.97 | 2.05 | -0.97 | 1.88 | 1.35 |
| 2015 | 0.67 | 1.81 | -0.56 | 1.81 | -0.56 | 0.99 | 0.66 |
| 2016 | 0.11 | 1.35 | -0.68 | 1.35 | -0.68 | 0.01 | -0.49 |
| 2017 | -0.03 | 0.71 | -2.42 | 0.71 | -2.42 | 0.03 | -0.53 |
| 2018 | 0.42 | 0.82 | -2.24 | 0.82 | -2.24 | 0.26 | -0.24 |
| 2019 | 0.73 | 1.71 | -0.98 | 1.71 | -0.98 | -0.25 | -0.81 |
| 2020 | 0.34 | 0.08 | -1.84 | 0.08 | -1.84 | 1.19 | 0.90 |
| 2021 | 0.10 | 1.18 | -1.09 | 1.18 | -1.09 | 0.17 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 35% of the gross P&L (16% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.29% against 2.21%).
- Against the market: long side 1.52% a year (Sharpe 0.93), short side 0.69% (Sharpe 0.37; positive = its names lagged the market); long share 69%. Raw: long 9.40%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.71% | 0.55 | 0.37 |
| mid | 43% | 0.94% | 0.75 | 0.34 |
| high | 25% | 0.56% | 0.56 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.076% | 3.4% | 1569 |
| PBYI@2012-10-19 | PBYI | -0.066% | -3.0% | 1946 |
| XON@2013-08-08 |  | 0.066% | 3.0% | 1338 |
| TRGP@2010-12-07 | TRGP | 0.056% | 2.5% | 2517 |
| SM@2004-01-02 | SM | 0.049% | 2.2% | 2307 |
| AXK@2004-01-02 | AXDX | 0.048% | 2.2% | 1297 |
| NVRO@2014-11-06 | NVRO | 0.045% | 2.1% | 1547 |
| AXSM@2015-11-19 | AXSM | 0.045% | 2.1% | 690 |
| ARRY@2004-01-02 |  | -0.042% | -1.9% | 1017 |
| EGHT@2004-01-02 | EGHT | 0.042% | 1.9% | 2302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00179 | 295.4% | -0.5280% | -2.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00225 | 172.2% | 0.3869% | 1.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00305 | 85.3% | -0.2599% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00214 | 120.1% | -0.2567% | -1.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00278 | 88.3% | -0.2458% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00210 | 114.4% | -0.2403% | -1.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00224 | 106.0% | 0.2377% | 1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00204 | 112.2% | -0.2289% | -1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00219 | 103.9% | 0.2274% | 1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00185 | 121.7% | -0.2253% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.33 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **41,064**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
