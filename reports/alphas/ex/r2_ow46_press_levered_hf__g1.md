# r2_ow46_press_levered_hf__g1

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; all HF filers, no leverage weight (variant d).

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.36 / 1.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.22 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 16% / 14% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.56 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.29 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.35% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.95 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 0.95 |
| residual Sharpe after momentum and reversal | 1.36 | 1.34 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 1.00 |
| rank IC x 100 | 0.29 | 0.33 |
| IC t-stat | 3.56 | 3.29 |
| P&L t-stat, gross, unsmoothed | 3.35 | 2.93 |
| Sharpe, gross, best-net half-life | 0.54 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **1.36** | -0.01 | -0.15 | 0.05 |
| unsmoothed (h0) | 1.14 | 1.36 | -0.01 | -0.15 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | 0.10 | 0.05 | -0.06 | 0.04 | 0.36 | 0.08 | 0.18 | 0.09 | -0.18 | -0.20 | -0.22 | -0.21 | 0.14 | 0.19 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | 1.14 | -3.11% | 5.63% | 44.7% |
| 2 | -0.48 | 0.80 | -1.12% | 2.76% | 21.9% |
| 5 | -0.36 | 0.59 | -0.85% | 1.97% | 15.7% |
| 10 | -0.25 | 0.50 | -0.57% | 1.50% | 11.9% |
| 20 | -0.08 | 0.51 | -0.18% | 1.13% | 8.9% |
| 40 | 0.06 | 0.53 | 0.15% | 0.86% | 6.8% |
| 60 | 0.12 | 0.54 | 0.28% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.19 | 0.16 | 0.17 | 0.15 | 0.13 | 0.07 | 0.04 | 0.08 | 0.06 | 0.14 | 0.11 | 0.13 | 0.14 | 0.03 | 0.01 | 0.02 | 0.05 | 0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 2.09 | -1.97 | 2.09 | -1.97 | 0.45 | -0.24 |
| 2013 | -0.20 | -2.04 | -6.79 | -2.04 | -6.79 | -0.82 | -1.53 |
| 2014 | 0.52 | 2.56 | -0.34 | 2.56 | -0.34 | 1.89 | 1.37 |
| 2015 | 0.69 | 1.89 | -0.17 | 1.89 | -0.17 | 1.46 | 1.13 |
| 2016 | 0.23 | 1.55 | -0.37 | 1.55 | -0.37 | -0.01 | -0.47 |
| 2017 | 0.03 | 0.93 | -1.96 | 0.93 | -1.96 | 0.20 | -0.35 |
| 2018 | 0.53 | 1.25 | -1.62 | 1.25 | -1.62 | 0.51 | 0.02 |
| 2019 | 0.76 | 2.05 | -0.58 | 2.05 | -0.58 | -0.04 | -0.54 |
| 2020 | 0.23 | -0.19 | -1.94 | -0.19 | -1.94 | 1.04 | 0.78 |
| 2021 | 0.08 | 1.32 | -0.73 | 1.32 | -0.73 | -0.04 | -0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: 37% of the gross P&L (16% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.84% against 2.77%).
- Against the market: long side 1.69% a year (Sharpe 0.98), short side 1.07% (Sharpe 0.55; positive = its names lagged the market); long share 61%. Raw: long 9.58%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.10% | 0.84 | 0.37 |
| mid | 33% | 0.91% | 0.69 | 0.34 |
| high | 27% | 0.76% | 0.73 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.080% | 2.9% | 1569 |
| XON@2013-08-08 |  | 0.054% | 2.0% | 1338 |
| PBYI@2012-10-19 | PBYI | -0.053% | -1.9% | 1946 |
| AXK@2004-01-02 | AXDX | 0.049% | 1.8% | 1297 |
| EBIX@2004-01-02 | EBIX | 0.047% | 1.7% | 2517 |
| NVRO@2014-11-06 | NVRO | 0.046% | 1.7% | 1547 |
| AXSM@2015-11-19 | AXSM | 0.046% | 1.6% | 690 |
| BCRX@2004-01-02 | BCRX | 0.045% | 1.6% | 987 |
| OCGN@2019-09-30 | OCGN | 0.041% | 1.5% | 208 |
| EGHT@2004-01-02 | EGHT | 0.040% | 1.5% | 2302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00174 | 295.4% | -0.5147% | -1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00225 | 172.2% | 0.3879% | 1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00253 | 151.2% | 0.3821% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00175 | 170.8% | 0.2993% | 1.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00289 | 88.3% | -0.2549% | -0.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00298 | 85.3% | -0.2543% | -0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00210 | 120.1% | -0.2517% | -0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00190 | 119.6% | 0.2270% | 0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00209 | 106.0% | 0.2217% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00197 | 112.2% | -0.2209% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.32 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **40,966**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
