# r2_ow46_press_levered_hf__skip1

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; book returns over t-11 .. t-2 (skip the last session).

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 16% / 1% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.06 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.58 |
| residual Sharpe after momentum and reversal | 0.83 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.63 |
| rank IC x 100 | 0.14 | 0.18 |
| IC t-stat | 1.83 | 1.91 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.87 |
| Sharpe, gross, best-net half-life | 0.50 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.83** | -0.00 | -0.11 | 0.04 |
| unsmoothed (h0) | 0.66 | 0.83 | -0.00 | -0.11 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | 0.09 | 0.04 | -0.04 | 0.02 | 0.37 | 0.07 | 0.19 | 0.09 | -0.19 | -0.21 | -0.22 | -0.22 | 0.14 | 0.19 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.06 | 0.66 | -4.48% | 5.66% | 44.9% |
| 2 | -0.95 | 0.47 | -2.02% | 2.77% | 22.0% |
| 5 | -0.67 | 0.38 | -1.42% | 1.98% | 15.7% |
| 10 | -0.45 | 0.37 | -0.96% | 1.50% | 11.9% |
| 20 | -0.22 | 0.43 | -0.46% | 1.13% | 9.0% |
| 40 | -0.03 | 0.48 | -0.07% | 0.86% | 6.9% |
| 60 | 0.05 | 0.50 | 0.12% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.09 | 0.10 | 0.12 | 0.08 | 0.06 | 0.02 | 0.05 | 0.07 | 0.14 | 0.16 | 0.11 | 0.15 | 0.07 | 0.06 | 0.07 | 0.06 | 0.04 | 0.01 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 1.25 | -2.96 | 1.25 | -2.96 | 0.02 | -0.73 |
| 2013 | -0.38 | -2.75 | -7.97 | -2.75 | -7.97 | -0.71 | -1.46 |
| 2014 | 0.19 | 1.65 | -1.67 | 1.65 | -1.67 | 1.83 | 1.23 |
| 2015 | 0.81 | 2.08 | -0.41 | 2.08 | -0.41 | 1.18 | 0.82 |
| 2016 | 0.09 | 0.69 | -1.47 | 0.69 | -1.47 | -0.28 | -0.80 |
| 2017 | -0.02 | 0.40 | -2.66 | 0.40 | -2.66 | 0.14 | -0.40 |
| 2018 | 0.39 | 0.65 | -2.56 | 0.65 | -2.56 | 1.09 | 0.61 |
| 2019 | 0.34 | 0.91 | -1.88 | 0.91 | -1.88 | -0.76 | -1.30 |
| 2020 | 0.20 | 0.51 | -1.48 | 0.51 | -1.48 | 1.20 | 0.91 |
| 2021 | -0.27 | 0.27 | -2.00 | 0.27 | -2.00 | 0.32 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 51% of the gross P&L (16% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.55% against 1.43%).
- Against the market: long side 1.02% a year (Sharpe 0.65), short side 0.41% (Sharpe 0.22; positive = its names lagged the market); long share 71%. Raw: long 8.90%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.46% | 0.36 | 0.37 |
| mid | 34% | 0.49% | 0.39 | 0.33 |
| high | 34% | 0.49% | 0.51 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.074% | -5.1% | 1946 |
| LEAF@2013-10-16 | OMF | 0.057% | 4.0% | 1779 |
| RUN@2015-08-05 | RUN | 0.055% | 3.8% | 1295 |
| ZGNX@2010-11-23 | ZGNX | 0.050% | 3.5% | 1569 |
| AXSM@2015-11-19 | AXSM | 0.050% | 3.5% | 690 |
| OMER@2009-10-08 | OMER | -0.048% | -3.3% | 1737 |
| CRBP@2015-04-16 | CRBP | 0.041% | 2.9% | 854 |
| ARRY@2004-01-02 |  | -0.041% | -2.8% | 1017 |
| NVTA@2015-02-12 | NVTA | -0.040% | -2.8% | 814 |
| CONN@2004-01-02 | CONN | -0.040% | -2.8% | 1970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00163 | 295.4% | -0.4814% | -3.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00252 | 172.2% | 0.4347% | 3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00241 | 151.2% | 0.3645% | 2.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00265 | 114.4% | -0.3031% | -2.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00241 | 120.1% | -0.2896% | -2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00211 | 112.2% | -0.2368% | -1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00187 | 121.7% | -0.2271% | -1.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00208 | 101.1% | -0.2099% | -1.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00217 | 96.0% | -0.2087% | -1.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00189 | 108.0% | -0.2036% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.15 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **41,820**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
