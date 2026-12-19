# r2_sh79_flow_in_constrained_names__steep

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; a steeper weight 2 * (xr(CI) + 0.5): 0 in the least to 2 in the most constrained stock.

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 12% / 14% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.55 |
| IC t-stat (Newey-West, 10 lags) | -1.59 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.31 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -1.28 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.34 |
| residual Sharpe after momentum and reversal | 0.29 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.49 |
| rank IC x 100 | -0.09 | -0.07 |
| IC t-stat | -1.59 | -1.20 |
| P&L t-stat, gross, unsmoothed | 1.12 | 1.06 |
| Sharpe, gross, best-net half-life | 0.26 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.36 | **0.29** | 0.00 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.36 | 0.29 | 0.00 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.19 | -0.07 | 0.02 | 0.01 | -0.04 | -0.01 | -0.10 | -0.08 | 0.16 | 0.00 | -0.02 | -0.00 | -0.01 | -0.01 | 0.09 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.31 | 0.36 | -2.70% | 2.87% | 22.7% |
| 2 | -1.57 | 0.15 | -1.89% | 1.83% | 14.5% |
| 5 | -1.20 | 0.15 | -1.52% | 1.45% | 11.5% |
| 10 | -0.92 | 0.16 | -1.24% | 1.21% | 9.6% |
| 20 | -0.71 | 0.17 | -1.03% | 1.02% | 8.1% |
| 40 | -0.52 | 0.20 | -0.83% | 0.89% | 7.1% |
| 60 | -0.37 | 0.26 | -0.63% | 0.84% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.10 | -0.12 | -0.12 | -0.10 | -0.08 | -0.05 | -0.04 | -0.03 | -0.03 | -0.03 | -0.03 | -0.02 | -0.01 | 0.01 | 0.04 | 0.04 | 0.03 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | 0.93 | -2.56 | 0.93 | -2.56 | 0.77 | 0.02 |
| 2013 | 0.18 | 0.88 | -2.98 | 0.88 | -2.98 | 0.26 | -0.60 |
| 2014 | 0.59 | 3.39 | 0.34 | 3.39 | 0.34 | 0.51 | -0.03 |
| 2015 | 0.17 | 0.90 | -1.91 | 0.90 | -1.91 | -1.47 | -2.22 |
| 2016 | -0.27 | -0.43 | -3.21 | -0.43 | -3.21 | 0.84 | 0.09 |
| 2017 | 0.04 | 1.51 | -1.51 | 1.51 | -1.51 | 0.82 | 0.07 |
| 2018 | -0.43 | -0.32 | -3.12 | -0.32 | -3.12 | 0.86 | 0.13 |
| 2019 | -0.46 | -1.87 | -4.38 | -1.87 | -4.38 | -0.13 | -0.80 |
| 2020 | -0.22 | -0.07 | -1.91 | -0.07 | -1.91 | -0.53 | -0.98 |
| 2021 | -0.21 | -0.27 | -2.43 | -0.27 | -2.43 | 0.97 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.36

- Top 1% of name-days: 72% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.60% against 0.42%).
- Against the market: long side 0.56% a year (Sharpe 0.63), short side -0.14% (Sharpe -0.14; positive = its names lagged the market); long share 133%. Raw: long 8.44%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.09% | -0.12 | 0.32 |
| mid | 75% | 0.32% | 0.41 | 0.35 |
| high | 46% | 0.19% | 0.31 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.049% | -11.6% | 1574 |
| HP@2004-01-02 | HP | 0.037% | 8.9% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.036% | 8.5% | 2181 |
| AGIO@2013-07-24 | AGIO | 0.035% | 8.4% | 1868 |
| NVAX@2004-01-02 | NVAX | 0.033% | 7.8% | 985 |
| SNTA@2007-02-06 | MDGL | -0.033% | -7.8% | 1319 |
| AERI@2013-10-25 | AERI | 0.029% | 7.0% | 1723 |
| YELL@2004-01-02 | YRCW | -0.029% | -7.0% | 1386 |
| FSLR@2006-11-17 | FSLR | -0.029% | -7.0% | 2517 |
| GME@2004-01-02 | GME | 0.029% | 6.9% | 2252 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00108 | 230.9% | -0.2484% | -5.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00087 | 281.1% | -0.2448% | -5.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00119 | 193.5% | -0.2301% | -5.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00128 | 146.0% | -0.1869% | -4.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1414% | -3.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00116 | 114.4% | 0.1321% | 3.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00090 | 145.0% | -0.1307% | -3.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00113 | 112.2% | -0.1266% | -3.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00097 | 130.0% | -0.1261% | -3.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00122 | 95.2% | -0.1162% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | 0.03 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **81,671**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
