# r2_xs51_insider_vs_short__bear_flow_k1

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; flow agree-bearish leg -1[IABS >= k, M_w(a) > 0] (1 + max(rk(PSI), 0)) on every name; k = 1, w = 21.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 22% / -45% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 3.23 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.68% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.71 |
| residual Sharpe after momentum and reversal | 0.99 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.65 |
| rank IC x 100 | 0.43 | 0.28 |
| IC t-stat | 3.23 | 2.54 |
| P&L t-stat, gross, unsmoothed | 2.33 | 2.35 |
| Sharpe, gross, best-net half-life | 0.50 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.06 |
| best-net half-life | 10 | 20 |
| style R² | 0.39 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.99** | -0.19 | 0.03 | 0.28 |
| unsmoothed (h0) | 0.70 | 0.99 | -0.19 | 0.03 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.11 | -0.09 | -0.02 | 0.02 | 0.05 | -0.59 | -0.08 | -0.25 | -0.13 | 0.26 | 0.26 | 0.14 | 0.18 | -0.21 | 0.39 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.70 | -1.18% | 2.06% | 16.3% |
| 2 | -0.33 | 0.55 | -0.54% | 1.18% | 9.4% |
| 5 | -0.14 | 0.54 | -0.23% | 0.87% | 6.9% |
| 10 | -0.06 | 0.50 | -0.10% | 0.68% | 5.4% |
| 20 | -0.06 | 0.41 | -0.10% | 0.52% | 4.1% |
| 40 | -0.10 | 0.31 | -0.15% | 0.40% | 3.2% |
| 60 | -0.11 | 0.28 | -0.17% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.45 | 0.54 | 0.51 | 0.50 | 0.48 | 0.46 | 0.41 | 0.38 | 0.43 | 0.41 | 0.41 | 0.43 | 0.45 | 0.33 | 0.39 | 0.35 | 0.38 | 0.36 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 1.34 | -0.55 | 1.34 | -0.55 | 1.17 | 0.41 |
| 2013 | 0.97 | 1.52 | -0.88 | 1.52 | -0.88 | 1.39 | 0.37 |
| 2014 | 0.71 | 2.01 | 0.04 | 2.01 | 0.04 | 0.83 | 0.01 |
| 2015 | 0.93 | -0.81 | -2.23 | -0.81 | -2.23 | -1.31 | -1.87 |
| 2016 | -0.05 | 0.82 | -0.85 | 0.82 | -0.85 | 2.12 | 1.48 |
| 2017 | 0.23 | 2.36 | 0.67 | 2.36 | 0.67 | 0.99 | 0.27 |
| 2018 | -0.15 | 0.56 | -0.94 | 0.56 | -0.94 | 0.38 | -0.27 |
| 2019 | 0.84 | 2.82 | 1.42 | 2.82 | 1.42 | 2.46 | 1.89 |
| 2020 | 0.65 | -0.47 | -1.30 | -0.47 | -1.30 | -0.53 | -0.85 |
| 2021 | -0.39 | -0.80 | -2.13 | -0.80 | -2.13 | -0.24 | -0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: -4% of the gross P&L (22% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.04% against 1.13%).
- Against the market: long side 0.17% a year (Sharpe 0.18), short side 0.97% (Sharpe 0.49; positive = its names lagged the market); long share 15%. Raw: long 8.03%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.88% | 0.96 | 0.31 |
| mid | 14% | 0.16% | 0.16 | 0.33 |
| high | 7% | 0.08% | 0.09 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVTA@2015-02-12 | NVTA | -0.084% | -7.4% | 819 |
| NVDA@2004-01-02 | NVDA | -0.069% | -6.1% | 2517 |
| TPX@2004-01-02 | TPX | -0.067% | -5.9% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.067% | -5.9% | 442 |
| FMI@2013-09-25 |  | -0.066% | -5.8% | 862 |
| CDIS@2004-01-02 | HLX | 0.066% | 5.8% | 1968 |
| AMC@2013-12-18 | AMC | -0.062% | -5.5% | 1491 |
| WING@2015-06-12 | WING | -0.059% | -5.2% | 1407 |
| ENPH@2012-03-30 | ENPH | -0.049% | -4.3% | 989 |
| TRHC@2016-09-29 | TRHC | -0.048% | -4.2% | 925 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00414 | 92.6% | -0.3831% | -3.4% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00436 | -78.8% | 0.3439% | 3.0% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00436 | -71.0% | 0.3095% | 2.7% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00375 | -75.5% | 0.2832% | 2.5% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | -0.00442 | 59.1% | -0.2614% | -2.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00228 | 103.9% | -0.2373% | -2.1% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00395 | 58.7% | -0.2318% | -2.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00356 | 57.0% | -0.2028% | -1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00211 | 95.2% | -0.2009% | -1.8% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00319 | 61.9% | -0.1976% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.31 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **67,531**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
