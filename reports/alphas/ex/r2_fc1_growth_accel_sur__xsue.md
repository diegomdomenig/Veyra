# r2_fc1_growth_accel_sur__xsue

The main score minus its cross-sectional fit on the revenue SUE (both held 60 sessions): acceleration beyond the seasonal surprise.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 11% / -1% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / -0.60% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.14 |
| residual Sharpe after momentum and reversal | 0.37 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.15 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 1.45 | 1.44 |
| P&L t-stat, gross, unsmoothed | 0.89 | 0.42 |
| Sharpe, gross, best-net half-life | 0.10 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.37** | 0.00 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.30 | 0.37 | 0.00 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.00 | -0.12 | -0.07 | 0.06 | -0.15 | 0.12 | 0.01 | -0.33 | 0.14 | 0.17 | 0.14 | 0.13 | 0.19 | -0.26 | 0.30 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.30 | -0.85% | 0.99% | 7.9% |
| 2 | -0.72 | -0.01 | -0.95% | 0.69% | 5.5% |
| 5 | -0.69 | -0.10 | -0.96% | 0.57% | 4.5% |
| 10 | -0.58 | -0.07 | -0.83% | 0.48% | 3.8% |
| 20 | -0.41 | 0.04 | -0.62% | 0.43% | 3.4% |
| 40 | -0.29 | 0.11 | -0.46% | 0.39% | 3.1% |
| 60 | -0.27 | 0.10 | -0.45% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.07 | 0.06 | 0.05 | 0.04 | 0.06 | 0.04 | 0.04 | 0.04 | 0.03 | 0.04 | 0.03 | 0.04 | 0.03 | 0.03 | 0.03 | 0.00 | 0.02 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.77 | -0.29 | 0.77 | -0.29 | 2.02 | 1.60 |
| 2013 | 0.42 | 1.74 | 0.45 | 1.74 | 0.45 | 1.01 | 0.50 |
| 2014 | -0.00 | -0.18 | -1.51 | -0.18 | -1.51 | 0.33 | -0.15 |
| 2015 | 0.20 | 1.17 | 0.00 | 1.17 | 0.00 | -0.57 | -1.06 |
| 2016 | 0.44 | 0.73 | -0.43 | 0.73 | -0.43 | 0.22 | -0.22 |
| 2017 | -0.19 | 0.04 | -1.01 | 0.04 | -1.01 | -0.01 | -0.41 |
| 2018 | 0.11 | 0.25 | -0.72 | 0.25 | -0.72 | -1.64 | -1.99 |
| 2019 | -0.08 | 0.60 | -0.52 | 0.60 | -0.52 | 0.19 | -0.24 |
| 2020 | -0.29 | -1.60 | -2.27 | -1.60 | -2.27 | -2.02 | -2.31 |
| 2021 | 0.48 | 1.03 | 0.28 | 1.03 | 0.28 | 2.34 | 2.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 8% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.35% against 0.39%).
- Against the market: long side 0.80% a year (Sharpe 0.87), short side -0.40% (Sharpe -0.40; positive = its names lagged the market); long share 199%. Raw: long 8.66%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 0.37% | 0.51 | 0.30 |
| mid | 25% | 0.10% | 0.14 | 0.33 |
| high | -20% | -0.08% | -0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | -0.037% | -9.6% | 1353 |
| STRP@2013-08-01 |  | 0.036% | 9.3% | 508 |
| YELL@2004-01-02 | YRCW | -0.034% | -8.9% | 1300 |
| SIG@2004-11-16 | SIG | 0.034% | 8.7% | 2267 |
| CWEI@2004-01-02 |  | 0.033% | 8.6% | 988 |
| EDMC@2009-10-02 | EDMC | 0.033% | 8.5% | 120 |
| BLNK@2018-02-14 | BLNK | -0.033% | -8.4% | 295 |
| BBBY@2004-01-02 | BBBY | -0.033% | -8.4% | 2324 |
| JCP@2004-01-02 | JCP | -0.030% | -7.9% | 1287 |
| RUBI@2014-04-02 | MGNI | 0.029% | 7.6% | 842 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00162 | 151.2% | 0.2446% | 6.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00100 | 168.1% | -0.1674% | -4.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00131 | 114.4% | 0.1499% | 3.9% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00223 | 55.5% | 0.1235% | 3.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1202% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1192% | 3.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00119 | 98.0% | -0.1170% | -3.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00140 | 83.0% | -0.1161% | -3.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00117 | 95.1% | -0.1110% | -2.9% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.00226 | 45.5% | 0.1028% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.09 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **57,822**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
