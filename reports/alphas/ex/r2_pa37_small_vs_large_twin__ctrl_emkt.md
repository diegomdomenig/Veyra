# r2_pa37_small_vs_large_twin__ctrl_emkt

Control: minus the 5-session sum of e^mkt over its sd x sqrt 5 (the market as the replica), on the names PA37 scores.

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 91% / 12% / -1% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.63 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.71 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -1.68 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 13.8% |
| cost-model cost a year | 6.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.25% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.66 |
| residual Sharpe after momentum and reversal | 0.02 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.69 |
| rank IC x 100 | -0.10 | -0.12 |
| IC t-stat | -0.63 | -0.65 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.57 |
| Sharpe, gross, best-net half-life | 0.36 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.10 |
| best-net half-life | 20 | 20 |
| style R² | 0.48 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.02** | -0.00 | 0.81 | 0.86 |
| unsmoothed (h0) | 0.73 | 0.02 | -0.00 | 0.81 | 0.86 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.32 | -0.01 | -0.10 | 0.05 | 0.20 | -0.42 | -0.42 | -0.12 | -0.32 | 0.20 | 0.27 | 0.18 | 0.21 | -0.07 | 0.48 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.71 | 0.73 | -5.57% | 7.72% | 61.3% |
| 2 | -0.78 | 0.58 | -2.58% | 4.25% | 33.7% |
| 5 | -0.49 | 0.52 | -1.60% | 3.04% | 24.1% |
| 10 | -0.25 | 0.51 | -0.82% | 2.28% | 18.1% |
| 20 | -0.21 | 0.36 | -0.74% | 1.74% | 13.8% |
| 40 | -0.29 | 0.13 | -1.08% | 1.33% | 10.5% |
| 60 | -0.35 | 0.01 | -1.35% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.10 | -0.19 | -0.27 | -0.27 | -0.22 | -0.15 | -0.02 | 0.08 | 0.12 | 0.14 | 0.10 | 0.02 | -0.07 | -0.01 | 0.06 | -0.06 | -0.08 | -0.03 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.67 | -1.74 | 2.67 | -1.74 | 1.34 | 0.54 |
| 2013 | -0.06 | 1.27 | -3.46 | 1.27 | -3.46 | -1.22 | -2.23 |
| 2014 | -0.32 | -0.65 | -4.10 | -0.65 | -4.10 | -0.51 | -1.17 |
| 2015 | -0.30 | 0.36 | -2.75 | 0.36 | -2.75 | -0.57 | -1.16 |
| 2016 | -1.03 | -2.21 | -5.60 | -2.21 | -5.60 | 0.92 | 0.21 |
| 2017 | 0.05 | 0.03 | -3.64 | 0.03 | -3.64 | 0.96 | 0.15 |
| 2018 | 0.21 | 1.48 | -2.04 | 1.48 | -2.04 | 0.11 | -0.65 |
| 2019 | -0.62 | -1.04 | -4.67 | -1.04 | -4.67 | 0.99 | 0.29 |
| 2020 | 0.65 | 2.42 | 1.28 | 2.42 | 1.28 | 0.27 | -0.03 |
| 2021 | -0.02 | 1.08 | -1.09 | 1.08 | -1.09 | 1.31 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: 91% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.44% against 2.40%).
- Against the market: long side 1.21% a year (Sharpe 0.56), short side 1.19% (Sharpe 0.48; positive = its names lagged the market); long share 50%. Raw: long 9.09%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.05% | 0.47 | 0.67 |
| mid | 55% | 1.32% | 0.83 | 0.33 |
| high | 1% | 0.02% | 0.52 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.079% | -3.3% | 1148 |
| MGNX@2013-10-10 | MGNX | 0.062% | 2.6% | 1418 |
| HOLI@2008-08-01 | HOLI | 0.062% | 2.6% | 2374 |
| MXWL@2004-01-02 | MXWL | -0.060% | -2.5% | 879 |
| CHRS@2014-11-06 | CHRS | 0.054% | 2.2% | 1480 |
| ICPT@2012-10-11 | ICPT | -0.052% | -2.2% | 297 |
| HYH@2014-11-03 | AVNS | 0.049% | 2.0% | 1532 |
| GTHX@2017-05-17 | GTHX | -0.049% | -2.0% | 858 |
| CTRN@2005-05-18 | CTRN | -0.046% | -1.9% | 2458 |
| CENX@2004-01-02 | CENX | 0.046% | 1.9% | 1338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00140 | 281.1% | -0.3945% | -1.6% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00534 | 57.4% | 0.3068% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00175 | 145.0% | 0.2539% | 1.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00210 | 109.7% | 0.2304% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00133 | 171.6% | 0.2276% | 0.9% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00277 | 82.0% | 0.2274% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 230.9% | 0.2215% | 0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00270 | 81.1% | -0.2190% | -0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00223 | 95.1% | -0.2121% | -0.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00216 | 95.9% | 0.2075% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.07 | nan |

## Trials

Trials in this window, every evaluation counted: **81,349**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
