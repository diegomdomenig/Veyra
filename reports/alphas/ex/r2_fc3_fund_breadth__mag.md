# r2_fc3_fund_breadth__mag

Magnitude composite (control for breadth): mean of the centred cross-sectional ranks of the ten underlying changes (at least 6).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -129% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0082 |
| IC information ratio, annualised | 2.27 |
| IC t-stat (Newey-West, 10 lags) | 6.86 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0082 / 6.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.41 |
| residual Sharpe after momentum and reversal | 0.36 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.43 |
| rank IC x 100 | 0.82 | 0.84 |
| IC t-stat | 6.86 | 6.45 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.28 |
| Sharpe, gross, best-net half-life | 0.45 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.14 |
| best-net half-life | 60 | 0 |
| style R² | 0.63 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.36** | 0.41 | -0.00 | 0.60 |
| unsmoothed (h0) | 0.52 | 0.36 | 0.41 | -0.00 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.09 | 0.04 | -0.02 | -0.00 | 0.65 | -0.05 | 0.33 | 0.15 | -0.35 | -0.34 | -0.18 | -0.23 | 0.52 | 0.63 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.52 | 0.46% | 0.54% | 4.3% |
| 2 | 0.11 | 0.40 | 0.28% | 0.45% | 3.6% |
| 5 | 0.09 | 0.36 | 0.21% | 0.42% | 3.3% |
| 10 | 0.10 | 0.36 | 0.25% | 0.40% | 3.1% |
| 20 | 0.15 | 0.39 | 0.37% | 0.37% | 2.9% |
| 40 | 0.21 | 0.44 | 0.55% | 0.34% | 2.7% |
| 60 | 0.23 | 0.45 | 0.59% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.82 | 0.77 | 0.74 | 0.74 | 0.73 | 0.71 | 0.70 | 0.70 | 0.68 | 0.68 | 0.69 | 0.68 | 0.67 | 0.66 | 0.66 | 0.66 | 0.66 | 0.66 | 0.65 | 0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.90 | 0.91 | 0.45 | 0.91 | 0.45 | 0.78 | 0.46 |
| 2013 | 0.74 | 0.81 | 0.24 | 0.81 | 0.24 | 0.36 | -0.01 |
| 2014 | 0.75 | 1.55 | 0.97 | 1.55 | 0.97 | 1.57 | 1.20 |
| 2015 | 1.45 | 1.06 | 0.73 | 1.06 | 0.73 | 1.08 | 0.86 |
| 2016 | 0.34 | -1.09 | -1.42 | -1.09 | -1.42 | -1.28 | -1.49 |
| 2017 | 1.87 | 2.74 | 2.40 | 2.74 | 2.40 | 1.90 | 1.69 |
| 2018 | 0.82 | 0.69 | 0.27 | 0.69 | 0.27 | 0.72 | 0.46 |
| 2019 | -0.06 | -0.72 | -1.11 | -0.72 | -1.11 | -1.10 | -1.36 |
| 2020 | 0.37 | -0.45 | -0.65 | -0.45 | -0.65 | -0.07 | -0.23 |
| 2021 | 1.06 | 1.74 | 1.40 | 1.74 | 1.40 | 1.51 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: -129% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.30% against 1.25%).
- Against the market: long side 0.83% a year (Sharpe 0.45), short side 0.41% (Sharpe 0.31; positive = its names lagged the market); long share 67%. Raw: long 8.70%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.05% | 0.05 | 0.33 |
| mid | 64% | 0.81% | 0.76 | 0.33 |
| high | 31% | 0.39% | 0.34 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.087% | -6.9% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.047% | 3.7% | 985 |
| NVCR@2015-10-02 | NVCR | 0.044% | 3.5% | 1113 |
| DXCM@2005-04-14 | DXCM | 0.043% | 3.5% | 2480 |
| ENPH@2012-03-30 | ENPH | 0.041% | 3.3% | 989 |
| IMGN@2004-01-02 | IMGN | 0.038% | 3.0% | 1340 |
| CLVS@2011-11-16 | CLVS | -0.038% | -3.0% | 739 |
| LE@2014-04-07 | LE | 0.037% | 2.9% | 1649 |
| WTW@2004-01-02 | WW | 0.036% | 2.9% | 2411 |
| WLL@2004-01-02 | WLL | 0.036% | 2.9% | 1985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00123 | 230.9% | 0.2850% | 2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00165 | 172.2% | 0.2846% | 2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00175 | 134.8% | -0.2354% | -1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00201 | 103.9% | -0.2088% | -1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00192 | -92.8% | 0.1785% | 1.4% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00144 | 112.2% | -0.1612% | -1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00174 | 92.7% | -0.1611% | -1.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00147 | 95.1% | -0.1401% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00104 | 130.0% | 0.1355% | 1.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00144 | 92.5% | 0.1333% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.84 | 0.97 |

## Trials

Trials in this window, every evaluation counted: **20,274**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
