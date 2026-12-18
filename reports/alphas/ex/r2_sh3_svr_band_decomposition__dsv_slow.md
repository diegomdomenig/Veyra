# r2_sh3_svr_band_decomposition__dsv_slow

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; slow band on dsv.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.81 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.98 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 11% / 22% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.65 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 1.01 | 0.63 |
| residual Sharpe after momentum and reversal | 0.81 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.63 |
| rank IC x 100 | 0.04 | 0.05 |
| IC t-stat | 0.61 | 0.73 |
| P&L t-stat, gross, unsmoothed | 3.05 | 2.01 |
| Sharpe, gross, best-net half-life | 1.00 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.01 | **0.81** | 0.08 | 0.05 | 0.12 |
| unsmoothed (h0) | 1.01 | 0.83 | 0.07 | 0.05 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.11 | -0.02 | 0.02 | 0.07 | 0.27 | -0.22 | 0.07 | 0.02 | -0.16 | -0.11 | -0.13 | -0.10 | 0.19 | 0.16 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 1.01 | 0.20% | 0.77% | 6.1% |
| 2 | 0.36 | 0.98 | 0.43% | 0.51% | 4.0% |
| 5 | 0.43 | 0.99 | 0.52% | 0.42% | 3.3% |
| 10 | 0.47 | 0.99 | 0.57% | 0.37% | 2.9% |
| 20 | 0.51 | 1.00 | 0.61% | 0.33% | 2.6% |
| 40 | 0.55 | 1.01 | 0.66% | 0.30% | 2.4% |
| 60 | 0.55 | 1.00 | 0.66% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.03 | 0.03 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.04 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.37 | 0.76 | 1.41 | 0.10 | 1.25 | 0.68 |
| 2013 | -0.04 | 0.49 | -0.10 | 0.66 | -0.64 | 0.54 | -0.03 |
| 2014 | 0.40 | 1.88 | 1.34 | 2.45 | 1.35 | 1.98 | 1.46 |
| 2015 | -0.22 | -0.90 | -1.50 | -0.31 | -1.40 | -0.86 | -1.43 |
| 2016 | 0.09 | 1.75 | 1.23 | 1.26 | 0.35 | 1.86 | 1.35 |
| 2017 | 0.21 | 3.39 | 2.92 | 3.14 | 2.21 | 3.52 | 3.07 |
| 2018 | -0.10 | 0.19 | -0.31 | 0.50 | -0.39 | 0.11 | -0.37 |
| 2019 | 0.03 | 1.92 | 1.40 | 1.17 | 0.32 | 1.82 | 1.32 |
| 2020 | 0.17 | 0.33 | 0.03 | 0.51 | 0.06 | 0.27 | -0.04 |
| 2021 | -0.20 | 0.74 | 0.30 | 0.55 | -0.26 | 0.58 | 0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.01

- Top 1% of name-days: 54% of the gross P&L (11% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.14% against 1.20%).
- Against the market: long side 0.80% a year (Sharpe 1.07), short side 0.41% (Sharpe 0.45; positive = its names lagged the market); long share 66%. Raw: long 8.66%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.34% | 0.39 | 0.33 |
| mid | 27% | 0.33% | 0.39 | 0.34 |
| high | 44% | 0.53% | 0.80 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CROX@2006-02-08 | CROX | 0.040% | 3.3% | 2517 |
| AMC@2013-12-18 | AMC | 0.039% | 3.2% | 1323 |
| MGNX@2013-10-10 | MGNX | 0.039% | 3.2% | 1574 |
| CWEI@2004-01-02 |  | 0.037% | 3.1% | 1340 |
| CD@2004-01-02 | CAR | -0.036% | -3.0% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.032% | 2.7% | 2475 |
| DDS@2004-01-02 | DDS | 0.029% | 2.4% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.028% | 2.4% | 1572 |
| SSTK@2012-10-11 | SSTK | 0.028% | 2.3% | 1887 |
| GDOT@2010-07-22 | GDOT | 0.027% | 2.3% | 2455 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00109 | 230.9% | 0.2524% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00114 | 193.5% | -0.2197% | -1.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00133 | -89.9% | -0.1191% | -1.0% | yes |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00109 | 108.3% | -0.1183% | -1.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00132 | -84.5% | 0.1112% | 0.9% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00113 | 98.0% | 0.1105% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00064 | 170.8% | 0.1089% | 0.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00107 | 92.4% | -0.0988% | -0.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00109 | 86.9% | -0.0948% | -0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00084 | 112.2% | -0.0943% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.01

- Top 1% of name-days: 27% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.26% against 1.22%).
- Against the market: long side 0.85% a year (Sharpe 1.12), short side 0.38% (Sharpe 0.41; positive = its names lagged the market); long share 69%. Raw: long 8.71%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.19% | 0.23 | 0.33 |
| mid | 34% | 0.42% | 0.54 | 0.33 |
| high | 51% | 0.62% | 0.87 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.034% | -2.8% | 2517 |
| CLR@2007-05-15 | CLR | -0.032% | -2.6% | 2517 |
| DDS@2004-01-02 | DDS | 0.031% | 2.6% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.031% | -2.5% | 1406 |
| SLCA@2012-02-01 | SLCA | 0.028% | 2.3% | 1572 |
| GME@2004-01-02 | GME | 0.028% | 2.3% | 2285 |
| SSTK@2012-10-11 | SSTK | 0.028% | 2.3% | 1887 |
| HEES@2006-01-31 | HEES | 0.027% | 2.2% | 2370 |
| UEIC@2004-01-02 | UEIC | 0.025% | 2.1% | 2433 |
| CROX@2006-02-08 | CROX | 0.025% | 2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00119 | 193.5% | -0.2295% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 230.9% | 0.2052% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00087 | 171.6% | -0.1493% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00076 | 170.8% | 0.1306% | 1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00106 | 121.7% | -0.1289% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00098 | 130.0% | 0.1271% | 1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00107 | 114.4% | 0.1220% | 1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00062 | 172.2% | -0.1072% | -0.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00115 | -89.9% | -0.1030% | -0.8% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00105 | 92.4% | -0.0974% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.04 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **24,824**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
