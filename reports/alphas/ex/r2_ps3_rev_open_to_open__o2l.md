# r2_ps3_rev_open_to_open__o2l

Minus the residual move from the open of t-1 to 15:30 of t over sigma: the PS3 window extended to the decision time.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.69 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.00 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.57 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 21.6% |
| cost-model cost a year | 7.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.81% / 1.10% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.62 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.58 | 0.16 |
| residual Sharpe after momentum and reversal | 0.69 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.64 |
| rank IC x 100 | 0.40 | 0.41 |
| IC t-stat | 2.57 | 2.17 |
| P&L t-stat, gross, unsmoothed | 1.78 | 0.57 |
| Sharpe, gross, best-net half-life | 0.70 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.69 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.96 | **0.69** | -0.06 | 0.99 | 0.80 |
| unsmoothed (h0) | 0.58 | 0.16 | 0.06 | 0.50 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.39 | 0.06 | -0.11 | 0.07 | 0.23 | -0.35 | -0.68 | -0.10 | -0.28 | 0.15 | 0.28 | 0.18 | 0.07 | -0.06 | 0.69 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.15 | 0.58 | -10.69% | 12.40% | 98.4% |
| 2 | -0.96 | 0.94 | -3.83% | 7.37% | 58.5% |
| 5 | -0.32 | 0.96 | -1.33% | 5.07% | 40.2% |
| 10 | -0.06 | 0.90 | -0.25% | 3.72% | 29.5% |
| 20 | -0.02 | 0.70 | -0.07% | 2.72% | 21.6% |
| 40 | -0.11 | 0.41 | -0.49% | 2.00% | 15.9% |
| 60 | -0.20 | 0.24 | -0.89% | 1.70% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.02 | 0.11 | 0.01 | -0.15 | -0.02 | -0.01 | 0.01 | -0.24 | -0.18 | 0.02 | 0.10 | 0.16 | 0.05 | -0.17 | -0.03 | 0.01 | 0.04 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.30 | -0.40 | 1.58 | -5.78 | 2.32 | 1.17 |
| 2013 | 0.10 | 1.83 | -1.42 | 0.37 | -8.07 | 1.02 | -0.48 |
| 2014 | 0.07 | -0.33 | -2.16 | -1.06 | -6.71 | -0.75 | -1.62 |
| 2015 | 0.70 | 0.71 | -1.15 | 0.95 | -4.19 | -0.43 | -1.27 |
| 2016 | 0.70 | 1.07 | -0.84 | 1.78 | -2.95 | 1.26 | 0.22 |
| 2017 | 0.77 | 1.46 | -1.09 | 1.37 | -5.35 | 0.82 | -0.42 |
| 2018 | 0.70 | 1.45 | -0.85 | 2.39 | -3.98 | -0.09 | -1.16 |
| 2019 | -0.17 | 0.28 | -1.76 | -1.49 | -7.08 | 1.53 | 0.45 |
| 2020 | 0.51 | 1.78 | 1.23 | 0.72 | -0.93 | 1.18 | 0.86 |
| 2021 | 0.25 | 0.68 | -0.34 | 0.48 | -2.44 | 0.95 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.96

- Top 1% of name-days: 69% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 4.03% against 3.99%).
- Against the market: long side 2.20% a year (Sharpe 0.96), short side 1.79% (Sharpe 0.90; positive = its names lagged the market); long share 55%. Raw: long 10.05%, short -6.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.48% | 0.94 | 0.34 |
| mid | 36% | 1.43% | 0.93 | 0.34 |
| high | 27% | 1.08% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.043% | -1.1% | 2014 |
| AMC@2013-12-18 | AMC | -0.033% | -0.8% | 1491 |
| INSM@2004-01-02 | INSM | 0.033% | 0.8% | 2055 |
| GME@2004-01-02 | GME | -0.032% | -0.8% | 2285 |
| BZH@2004-01-02 | BZH | 0.032% | 0.8% | 2307 |
| BTE@2006-03-27 | BTE | -0.030% | -0.7% | 984 |
| OSTK@2004-01-02 | OSTK | -0.028% | -0.7% | 2181 |
| SUPN@2012-05-01 | SUPN | 0.027% | 0.7% | 1638 |
| GLNG@2004-01-02 | GLNG | 0.027% | 0.7% | 2517 |
| GCO@2004-01-02 | GCO | 0.026% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00143 | 281.1% | -0.4030% | -1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00240 | 110.5% | 0.2650% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00166 | 134.8% | -0.2239% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00185 | 95.2% | -0.1759% | -0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00124 | 140.1% | 0.1740% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00118 | 145.0% | 0.1713% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00147 | 112.4% | -0.1647% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00150 | 95.1% | -0.1424% | -0.4% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00463 | -29.0% | 0.1342% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00106 | 124.5% | 0.1322% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: -0% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.02% against 1.96%).
- Against the market: long side 0.70% a year (Sharpe 0.39), short side 1.26% (Sharpe 0.74; positive = its names lagged the market); long share 36%. Raw: long 8.56%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 1.69% | 1.21 | 0.34 |
| mid | 16% | 0.31% | 0.22 | 0.34 |
| high | -2% | -0.04% | -0.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | -2.4% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.043% | -2.2% | 2012 |
| WATT@2014-03-28 | WATT | 0.033% | 1.7% | 669 |
| PRTA@2012-12-21 | PRTA | 0.031% | 1.6% | 1932 |
| SGEN@2004-01-02 | SGEN | -0.030% | -1.5% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.030% | -1.5% | 2180 |
| ZAGG@2009-11-10 | ZAGG | 0.030% | 1.5% | 1087 |
| MBI@2004-01-02 | MBI | -0.030% | -1.5% | 2517 |
| NAHC@2005-04-21 | HOLI | 0.028% | 1.4% | 2390 |
| OCN@2004-01-02 | OCN | -0.026% | -1.3% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00091 | 281.1% | -0.2570% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00100 | 230.9% | -0.2320% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00152 | 134.8% | -0.2052% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00079 | 193.5% | 0.1526% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00088 | 168.1% | 0.1476% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00110 | 130.0% | -0.1429% | -0.7% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00067 | 188.8% | 0.1260% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00086 | 145.0% | 0.1241% | 0.6% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00220 | 53.7% | 0.1180% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00092 | 124.5% | 0.1147% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.16 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **758**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
