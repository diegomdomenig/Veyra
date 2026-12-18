# r2_fc1_growth_accel_sur__cfo

Operating-cash-flow acceleration: g = SD4(CFO) / assets[4], (g - g[1]) standardised by its own previous 8 quarters; held 60 sessions from the 10-Q (FC1 e).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 15% / 15% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.73 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 3.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.24 |
| residual Sharpe after momentum and reversal | 0.54 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.49 |
| rank IC x 100 | 0.21 | 0.23 |
| IC t-stat | 3.73 | 3.75 |
| P&L t-stat, gross, unsmoothed | 0.58 | 0.74 |
| Sharpe, gross, best-net half-life | 0.60 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.54** | 0.09 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.18 | 0.14 | 0.04 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.03 | 0.01 | 0.01 | -0.12 | 0.28 | -0.01 | 0.02 | 0.10 | -0.10 | -0.09 | -0.12 | -0.02 | 0.16 | 0.13 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | 0.18 | -1.12% | 1.06% | 8.4% |
| 2 | -1.00 | -0.00 | -1.08% | 0.83% | 6.6% |
| 5 | -0.87 | 0.01 | -0.96% | 0.73% | 5.8% |
| 10 | -0.72 | 0.01 | -0.82% | 0.59% | 4.7% |
| 20 | -0.38 | 0.29 | -0.45% | 0.54% | 4.3% |
| 40 | -0.07 | 0.53 | -0.09% | 0.50% | 4.0% |
| 60 | 0.06 | 0.60 | 0.08% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.13 | 0.09 | 0.09 | 0.10 | 0.10 | 0.09 | 0.10 | 0.11 | 0.11 | 0.13 | 0.11 | 0.13 | 0.14 | 0.13 | 0.14 | 0.12 | 0.10 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.11 | 0.57 | -0.34 | -1.42 | 1.11 | 0.57 |
| 2013 | -0.03 | -0.16 | -0.88 | -1.07 | -2.71 | -0.16 | -0.88 |
| 2014 | 0.27 | 0.18 | -0.46 | 0.69 | -0.69 | 0.18 | -0.46 |
| 2015 | 0.45 | 0.28 | -0.37 | 2.04 | 0.73 | 0.28 | -0.37 |
| 2016 | 0.34 | 2.10 | 1.41 | 0.73 | -0.61 | 2.10 | 1.41 |
| 2017 | 0.28 | 3.02 | 2.38 | 0.38 | -1.18 | 3.02 | 2.38 |
| 2018 | 0.28 | 1.88 | 1.31 | 1.31 | -0.08 | 1.88 | 1.31 |
| 2019 | -0.13 | -0.69 | -1.28 | -0.97 | -2.32 | -0.69 | -1.28 |
| 2020 | 0.07 | -1.42 | -1.80 | -1.41 | -2.34 | -1.42 | -1.80 |
| 2021 | 0.35 | 1.44 | 0.98 | 1.11 | 0.02 | 1.44 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: 19% of the gross P&L (15% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.82% against 0.81%).
- Against the market: long side 0.63% a year (Sharpe 0.61), short side 0.17% (Sharpe 0.16; positive = its names lagged the market); long share 79%. Raw: long 8.50%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.41% | 0.51 | 0.31 |
| mid | 4% | 0.04% | 0.04 | 0.32 |
| high | 45% | 0.37% | 0.44 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.109% | -13.4% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.076% | 9.3% | 973 |
| TNDM@2013-11-14 | TNDM | 0.047% | 5.7% | 903 |
| IMGN@2004-01-02 | IMGN | 0.042% | 5.2% | 1048 |
| PRTA@2012-12-21 | PRTA | -0.040% | -4.9% | 1676 |
| STLD@2004-01-02 | STLD | -0.039% | -4.9% | 2427 |
| LCI@2004-01-02 | LCI | 0.037% | 4.6% | 1639 |
| NTN@2004-01-02 | BTX | 0.037% | 4.6% | 127 |
| ITMN@2004-01-02 |  | 0.037% | 4.5% | 228 |
| DV@2004-01-02 | ATGE | 0.036% | 4.4% | 2492 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00172 | 170.8% | 0.2929% | 3.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00182 | 134.8% | -0.2452% | -3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00160 | 145.0% | 0.2318% | 2.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00265 | -82.8% | -0.2192% | -2.7% | yes |
| 2012-07-06 | INFA@2004-01-02 | INFA | 0.00783 | -27.6% | -0.2163% | -2.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00223 | 95.9% | -0.2142% | -2.6% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00252 | 72.7% | -0.1830% | -2.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00168 | 103.9% | -0.1747% | -2.2% |  |
| 2012-09-20 | SWKS@2004-01-02 | SWKS | -0.00936 | -18.5% | 0.1731% | 2.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00186 | 92.7% | -0.1723% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -355% of the gross P&L (12% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.28% against 0.19%).
- Against the market: long side 0.28% a year (Sharpe 0.29), short side -0.09% (Sharpe -0.09; positive = its names lagged the market); long share 149%. Raw: long 8.15%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 249% | 0.48% | 0.72 | 0.29 |
| mid | -185% | -0.36% | -0.54 | 0.31 |
| high | 35% | 0.07% | 0.10 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEX@2004-01-02 | TEX | 0.055% | 28.4% | 2270 |
| FSLR@2006-11-17 | FSLR | 0.045% | 23.2% | 2270 |
| NIHD@2004-01-02 | NIHD | -0.044% | -22.6% | 380 |
| CONN@2004-01-02 | CONN | 0.039% | 20.2% | 1406 |
| CSC@2004-01-02 |  | -0.037% | -19.0% | 1054 |
| PTEN@2004-01-02 | PTEN | 0.035% | 18.1% | 1928 |
| ICPT@2012-10-11 | ICPT | -0.034% | -17.8% | 1583 |
| FLGT@2016-09-29 | FLGT | 0.034% | 17.8% | 403 |
| CWEI@2004-01-02 |  | 0.034% | 17.7% | 753 |
| VSTO@2015-02-10 | VSTO | -0.031% | -16.0% | 1073 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.00894 | 18.5% | -0.1658% | -8.6% |  |
| 2014-02-19 | ZLC@2004-01-02 | ZLC | -0.00399 | 40.3% | -0.1608% | -8.3% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | -0.00312 | 47.5% | -0.1482% | -7.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00130 | 112.4% | 0.1461% | 7.6% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | 0.00446 | -32.8% | -0.1460% | -7.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1398% | -7.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00131 | 103.9% | -0.1362% | -7.1% |  |
| 2012-07-26 | WDC@2004-01-02 | WDC | 0.00649 | 20.9% | 0.1359% | 7.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00139 | 95.9% | -0.1337% | -6.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00140 | 91.1% | -0.1273% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.06 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **56,324**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
