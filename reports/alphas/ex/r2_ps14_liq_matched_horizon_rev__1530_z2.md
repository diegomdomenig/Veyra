# r2_ps14_liq_matched_horizon_rev__1530_z2

Control: fixed -Z_2 ending at 15:30 of t.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.55 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.96 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.54 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 2.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 21.1% |
| cost-model cost a year | 6.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.73% / 1.05% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.59 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.55 | 0.12 |
| residual Sharpe after momentum and reversal | 0.55 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.63 |
| rank IC x 100 | 0.41 | 0.42 |
| IC t-stat | 2.54 | 2.15 |
| P&L t-stat, gross, unsmoothed | 1.67 | 0.43 |
| Sharpe, gross, best-net half-life | 0.64 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.71 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.90 | **0.55** | -0.09 | 1.02 | 0.81 |
| unsmoothed (h0) | 0.55 | 0.09 | 0.04 | 0.54 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.38 | 0.04 | -0.10 | 0.07 | 0.24 | -0.39 | -0.66 | -0.10 | -0.32 | 0.19 | 0.30 | 0.19 | 0.20 | -0.06 | 0.71 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.93 | 0.55 | -10.24% | 11.89% | 94.4% |
| 2 | -0.94 | 0.89 | -3.82% | 7.19% | 57.0% |
| 5 | -0.32 | 0.90 | -1.36% | 4.97% | 39.4% |
| 10 | -0.07 | 0.85 | -0.28% | 3.65% | 29.0% |
| 20 | -0.03 | 0.64 | -0.13% | 2.66% | 21.1% |
| 40 | -0.14 | 0.36 | -0.61% | 1.96% | 15.6% |
| 60 | -0.22 | 0.19 | -1.02% | 1.67% | 13.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.02 | 0.12 | -0.01 | -0.19 | -0.07 | -0.02 | 0.01 | -0.18 | -0.23 | -0.02 | 0.12 | 0.18 | -0.03 | -0.20 | -0.07 | 0.01 | 0.05 | -0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 2.31 | -0.36 | 1.20 | -5.88 | 2.42 | 1.31 |
| 2013 | 0.16 | 1.31 | -1.76 | 0.32 | -7.56 | 0.52 | -0.86 |
| 2014 | 0.00 | -0.40 | -2.17 | -1.22 | -6.66 | -0.75 | -1.58 |
| 2015 | 0.74 | 0.33 | -1.37 | 0.83 | -4.03 | -0.74 | -1.49 |
| 2016 | 0.80 | 1.12 | -0.73 | 1.97 | -2.54 | 1.44 | 0.45 |
| 2017 | 0.66 | 1.27 | -1.14 | 1.13 | -5.13 | 0.70 | -0.45 |
| 2018 | 0.65 | 1.65 | -0.58 | 2.20 | -3.77 | 0.24 | -0.80 |
| 2019 | -0.18 | 0.42 | -1.54 | -1.13 | -6.35 | 1.76 | 0.74 |
| 2020 | 0.73 | 1.87 | 1.34 | 0.91 | -0.62 | 1.16 | 0.86 |
| 2021 | 0.21 | 0.41 | -0.55 | 0.11 | -2.59 | 0.54 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.90

- Top 1% of name-days: 69% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 3.95% against 3.86%).
- Against the market: long side 2.12% a year (Sharpe 0.91), short side 1.74% (Sharpe 0.84; positive = its names lagged the market); long share 55%. Raw: long 9.98%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.26% | 0.84 | 0.33 |
| mid | 36% | 1.41% | 0.87 | 0.34 |
| high | 31% | 1.19% | 0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -1.5% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.043% | -1.1% | 2014 |
| INSM@2004-01-02 | INSM | 0.033% | 0.9% | 2055 |
| OSTK@2004-01-02 | OSTK | -0.030% | -0.8% | 2181 |
| BZH@2004-01-02 | BZH | 0.030% | 0.8% | 2307 |
| GCO@2004-01-02 | GCO | 0.028% | 0.7% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.027% | -0.7% | 545 |
| HOLI@2008-08-01 | HOLI | 0.027% | 0.7% | 2390 |
| BTE@2006-03-27 | BTE | -0.026% | -0.7% | 984 |
| GLNG@2004-01-02 | GLNG | 0.026% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00136 | 281.1% | -0.3822% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00207 | 134.8% | -0.2785% | -0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00239 | 110.5% | 0.2642% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00255 | 95.2% | -0.2432% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00152 | 130.4% | 0.1981% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00141 | 140.1% | 0.1980% | 0.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00445 | -41.2% | 0.1834% | 0.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00265 | 67.9% | -0.1801% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00159 | 112.4% | -0.1790% | -0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00178 | 92.7% | -0.1649% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -3% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.97% against 1.91%).
- Against the market: long side 0.66% a year (Sharpe 0.35), short side 1.25% (Sharpe 0.72; positive = its names lagged the market); long share 35%. Raw: long 8.54%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 1.76% | 1.30 | 0.33 |
| mid | 14% | 0.27% | 0.18 | 0.34 |
| high | -6% | -0.12% | -0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.085% | -4.5% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.048% | -2.5% | 2013 |
| ASPS@2009-08-10 | ASPS | -0.035% | -1.8% | 2185 |
| WATT@2014-03-28 | WATT | 0.035% | 1.8% | 669 |
| ZAGG@2009-11-10 | ZAGG | 0.034% | 1.8% | 1087 |
| MBI@2004-01-02 | MBI | -0.032% | -1.7% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.030% | 1.6% | 1911 |
| HOLI@2008-08-01 | HOLI | 0.029% | 1.5% | 2390 |
| RAD@2004-01-02 | RAD | -0.028% | -1.5% | 1488 |
| OCN@2004-01-02 | OCN | -0.028% | -1.4% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00094 | 281.1% | -0.2647% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00114 | 230.9% | -0.2622% | -1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00142 | 134.8% | -0.1908% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00182 | 95.2% | -0.1733% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00084 | 193.5% | 0.1623% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00119 | 130.0% | -0.1549% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00092 | 168.1% | 0.1547% | 0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00146 | 103.9% | -0.1513% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00102 | 124.5% | 0.1264% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00084 | 145.0% | 0.1223% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.19 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **4,958**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
