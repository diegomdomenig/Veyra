# r2_ow38_cost_basis_overhang__new_ctrl

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; control: z(share of the ACT holdings bought in the last 4 quarters), not a gain.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.16 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.04 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -41% / 13% / 8% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.50 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / 0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.03 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.09 | 0.03 |
| residual Sharpe after momentum and reversal | -0.16 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.07 |
| rank IC x 100 | -0.04 | -0.41 |
| IC t-stat | -0.50 | -3.09 |
| P&L t-stat, gross, unsmoothed | 0.28 | 0.10 |
| Sharpe, gross, best-net half-life | 0.08 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.15 |
| best-net half-life | 10 | 5 |
| style R² | 0.55 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.09 | **-0.16** | 0.16 | 0.06 | 0.17 |
| unsmoothed (h0) | 0.09 | -0.15 | 0.16 | 0.05 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.00 | 0.37 | 0.06 | -0.15 | 0.55 | 0.41 | -0.17 | 0.24 | -0.10 | -0.22 | -0.17 | -0.24 | -0.18 | 0.28 | 0.55 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.09 | -0.58% | 0.49% | 3.9% |
| 2 | -0.25 | 0.09 | -0.45% | 0.37% | 2.9% |
| 5 | -0.23 | 0.09 | -0.42% | 0.34% | 2.7% |
| 10 | -0.23 | 0.08 | -0.42% | 0.31% | 2.5% |
| 20 | -0.26 | 0.05 | -0.46% | 0.30% | 2.4% |
| 40 | -0.30 | -0.00 | -0.55% | 0.29% | 2.3% |
| 60 | -0.34 | -0.04 | -0.62% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.04 | -0.04 | -0.04 | -0.05 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.05 | -0.05 | -0.06 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.24 | -0.21 | 0.19 | -0.36 | 0.32 | -0.09 |
| 2013 | -0.12 | 0.54 | 0.09 | 0.53 | -0.03 | 0.53 | 0.12 |
| 2014 | -0.05 | -0.49 | -0.88 | -0.41 | -0.88 | -0.45 | -0.80 |
| 2015 | -0.14 | -1.13 | -1.53 | -1.06 | -1.52 | -1.10 | -1.46 |
| 2016 | -0.06 | -0.78 | -1.19 | -0.88 | -1.36 | -0.74 | -1.11 |
| 2017 | 0.33 | 0.86 | 0.43 | 0.86 | 0.36 | 0.79 | 0.39 |
| 2018 | -0.30 | -1.37 | -1.80 | -1.33 | -1.83 | -1.50 | -1.89 |
| 2019 | -0.11 | 0.09 | -0.37 | -0.01 | -0.54 | 0.17 | -0.25 |
| 2020 | 0.53 | 1.83 | 1.59 | 1.78 | 1.51 | 1.80 | 1.58 |
| 2021 | -0.41 | -0.25 | -0.49 | -0.18 | -0.46 | -0.36 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.09

- Top 1% of name-days: -41% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.07% against 0.17%).
- Against the market: long side -0.09% a year (Sharpe -0.07), short side 0.32% (Sharpe 0.39; positive = its names lagged the market); long share -40%. Raw: long 7.73%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -602% | -1.01% | -0.57 | 0.37 |
| mid | 266% | 0.45% | 0.42 | 0.34 |
| high | 436% | 0.73% | 0.63 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.056% | 33.1% | 2014 |
| DDS@2004-01-02 | DDS | -0.051% | -30.2% | 2517 |
| AMD@2004-01-02 | AMD | 0.044% | 25.8% | 1532 |
| ENPH@2012-03-30 | ENPH | 0.038% | 22.4% | 989 |
| GPRO@2014-06-26 | GPRO | -0.037% | -21.8% | 1244 |
| QDEL@2004-01-02 | QDEL | -0.036% | -21.2% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.035% | 20.8% | 985 |
| OSTK@2004-01-02 | OSTK | -0.035% | -20.8% | 2181 |
| NTLA@2016-05-06 | NTLA | -0.035% | -20.7% | 1048 |
| CROX@2006-02-08 | CROX | 0.034% | 20.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00115 | 281.1% | 0.3243% | 19.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00122 | 145.0% | 0.1775% | 10.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00160 | 110.5% | 0.1765% | 10.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00140 | 112.2% | -0.1574% | -9.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00085 | 146.0% | -0.1247% | -7.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00106 | 108.0% | -0.1150% | -6.8% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00155 | -73.9% | 0.1149% | 6.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00094 | 121.7% | -0.1142% | -6.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00091 | 124.5% | 0.1139% | 6.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00135 | 83.4% | -0.1124% | -6.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -44% of the gross P&L (13% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.05% against 0.16%).
- Against the market: long side -0.10% a year (Sharpe -0.08), short side 0.32% (Sharpe 0.39; positive = its names lagged the market); long share -47%. Raw: long 7.72%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -647% | -1.01% | -0.57 | 0.37 |
| mid | 281% | 0.44% | 0.41 | 0.34 |
| high | 466% | 0.73% | 0.62 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.056% | 36.0% | 2014 |
| DDS@2004-01-02 | DDS | -0.049% | -31.5% | 2517 |
| AMD@2004-01-02 | AMD | 0.043% | 27.4% | 1532 |
| ENPH@2012-03-30 | ENPH | 0.038% | 24.3% | 989 |
| QDEL@2004-01-02 | QDEL | -0.036% | -22.8% | 2517 |
| GPRO@2014-06-26 | GPRO | -0.035% | -22.6% | 1244 |
| NTLA@2016-05-06 | NTLA | -0.035% | -22.6% | 1048 |
| OSTK@2004-01-02 | OSTK | -0.035% | -22.3% | 2181 |
| NVAX@2004-01-02 | NVAX | 0.034% | 21.6% | 985 |
| CROX@2006-02-08 | CROX | 0.034% | 21.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00116 | 281.1% | 0.3263% | 20.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00160 | 110.5% | 0.1770% | 11.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00121 | 145.0% | 0.1756% | 11.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00140 | 112.2% | -0.1575% | -10.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00087 | 146.0% | -0.1275% | -8.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00096 | 121.7% | -0.1171% | -7.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00106 | 108.0% | -0.1141% | -7.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00135 | 83.4% | -0.1126% | -7.2% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00152 | -73.9% | 0.1124% | 7.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00089 | 124.5% | 0.1110% | 7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.12 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **36,626**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
