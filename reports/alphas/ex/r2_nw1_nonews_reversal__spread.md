# r2_nw1_nonews_reversal__spread

Full spread (catalogue variant d): -z[t-1] x (1 - 2 NEWS[t-1]) for every name: reversal on no-news days, continuation on news days.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.72 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.06 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 14% / -4% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.51 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -1.83 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 19.3% |
| cost-model cost a year | 6.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.85% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.75 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.30 | 0.11 |
| residual Sharpe after momentum and reversal | 0.72 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.80 |
| rank IC x 100 | -0.06 | 0.01 |
| IC t-stat | -0.51 | 0.04 |
| P&L t-stat, gross, unsmoothed | 0.87 | 0.35 |
| Sharpe, gross, best-net half-life | 0.57 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.57 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.99 | **0.72** | -0.10 | 0.60 | 0.64 |
| unsmoothed (h0) | 0.30 | -0.21 | 0.04 | 0.37 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.28 | 0.00 | -0.09 | 0.07 | 0.21 | -0.47 | -0.49 | -0.19 | -0.26 | 0.23 | 0.32 | 0.25 | 0.23 | -0.08 | 0.57 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.35 | 0.30 | -17.60% | 18.08% | 143.5% |
| 2 | -2.60 | 0.91 | -7.32% | 9.63% | 76.5% |
| 5 | -1.30 | 0.99 | -3.74% | 6.36% | 50.4% |
| 10 | -0.69 | 0.99 | -1.98% | 4.58% | 36.3% |
| 20 | -0.41 | 0.82 | -1.17% | 3.31% | 26.2% |
| 40 | -0.33 | 0.57 | -0.99% | 2.44% | 19.3% |
| 60 | -0.36 | 0.40 | -1.10% | 2.08% | 16.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.01 | 0.16 | -0.17 | -0.11 | 0.03 | -0.01 | 0.06 | -0.21 | -0.05 | 0.10 | 0.10 | 0.18 | -0.11 | -0.05 | 0.08 | 0.11 | 0.05 | -0.03 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.54 | -1.19 | 1.91 | -10.29 | 1.72 | 0.47 |
| 2013 | -0.05 | 1.65 | -1.80 | 0.74 | -13.55 | 0.98 | -0.63 |
| 2014 | -0.44 | -0.39 | -2.38 | -1.76 | -13.03 | -0.39 | -1.43 |
| 2015 | 0.37 | 0.63 | -1.22 | 1.50 | -7.54 | -0.55 | -1.33 |
| 2016 | -0.36 | 0.38 | -1.84 | -0.21 | -9.26 | 0.77 | -0.46 |
| 2017 | -0.06 | 1.60 | -0.95 | 0.39 | -10.80 | 1.05 | -0.17 |
| 2018 | 0.46 | 0.96 | -1.53 | 2.33 | -8.25 | -0.16 | -1.28 |
| 2019 | -0.71 | 1.53 | -0.73 | -2.64 | -12.50 | 1.45 | 0.31 |
| 2020 | 0.12 | 1.35 | 0.55 | 0.61 | -3.20 | 0.63 | 0.16 |
| 2021 | -0.13 | 1.66 | 0.17 | 0.31 | -5.39 | 1.23 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.99

- Top 1% of name-days: 53% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.94% against 2.84%).
- Against the market: long side 1.44% a year (Sharpe 0.90), short side 1.42% (Sharpe 0.97; positive = its names lagged the market); long share 50%. Raw: long 9.29%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.71% | 0.51 | 0.33 |
| mid | 41% | 1.18% | 0.95 | 0.33 |
| high | 34% | 0.95% | 0.95 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.053% | -1.9% | 2014 |
| CLVS@2011-11-16 | CLVS | 0.048% | 1.7% | 1913 |
| INSM@2004-01-02 | INSM | 0.040% | 1.4% | 2055 |
| OSTK@2004-01-02 | OSTK | -0.036% | -1.3% | 2181 |
| AVII@2004-01-02 | SRPT | -0.033% | -1.2% | 2328 |
| GME@2004-01-02 | GME | 0.032% | 1.1% | 2285 |
| GPAC@2015-10-29 | PRPL | -0.031% | -1.1% | 442 |
| CLF@2004-01-02 | CLF | -0.030% | -1.0% | 2223 |
| X@2004-01-02 | X | -0.030% | -1.0% | 2517 |
| CCXI@2012-02-08 | CCXI | -0.030% | -1.0% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00148 | 281.1% | -0.4166% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00188 | 199.7% | -0.3756% | -1.3% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.01105 | -29.0% | 0.3200% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00199 | 134.8% | 0.2686% | 0.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00329 | -75.9% | 0.2496% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00167 | 146.0% | 0.2431% | 0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00249 | 85.8% | -0.2141% | -0.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00512 | -41.2% | -0.2108% | -0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00181 | 110.5% | 0.2004% | 0.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00266 | 67.9% | 0.1803% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 1% of the gross P&L (14% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.83% against 0.72%).
- Against the market: long side 0.21% a year (Sharpe 0.15), short side 0.52% (Sharpe 0.40; positive = its names lagged the market); long share 29%. Raw: long 8.09%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.01 | 0.33 |
| mid | 49% | 0.36% | 0.30 | 0.33 |
| high | 48% | 0.35% | 0.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | -0.032% | -4.4% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.030% | -4.1% | 2013 |
| CONN@2004-01-02 | CONN | 0.028% | 3.9% | 1970 |
| MGNX@2013-10-10 | MGNX | -0.028% | -3.9% | 1742 |
| LGND@2004-01-02 | LGND | -0.028% | -3.8% | 2120 |
| LVS@2004-12-15 | LVS | -0.028% | -3.8% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.027% | -3.7% | 2180 |
| WATT@2014-03-28 | WATT | 0.026% | 3.6% | 669 |
| FXCM@2010-12-02 | FXCM | -0.026% | -3.6% | 354 |
| BMRN@2004-01-02 | BMRN | 0.026% | 3.6% | 2515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00103 | 281.1% | -0.2887% | -4.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00157 | 168.1% | 0.2645% | 3.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00121 | 193.5% | 0.2346% | 3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 230.9% | -0.2012% | -2.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00223 | 77.5% | -0.1729% | -2.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00192 | -87.3% | -0.1679% | -2.3% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00168 | 92.7% | 0.1559% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00084 | 171.6% | -0.1436% | -2.0% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00188 | -72.0% | -0.1352% | -1.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00156 | 84.4% | 0.1318% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.02 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **15,080**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
