# r2_ps11_voltime_rev__1530_z5

Benchmark at 15:30: -Z_5 over day t (to 15:30) and t-1 .. t-4, over sigma(t)*sqrt 5.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.18 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.31 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 17.9% |
| cost-model cost a year | 5.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.73% / 1.35% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.64 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.87 | 0.62 |
| residual Sharpe after momentum and reversal | 0.36 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.67 |
| rank IC x 100 | 0.36 | 0.47 |
| IC t-stat | 2.18 | 2.32 |
| P&L t-stat, gross, unsmoothed | 2.31 | 1.85 |
| Sharpe, gross, best-net half-life | 0.77 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.05 |
| best-net half-life | 10 | 20 |
| style R² | 0.64 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.36** | 0.01 | 0.90 | 0.78 |
| unsmoothed (h0) | 0.87 | 0.36 | 0.01 | 0.90 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.04 | -0.10 | 0.07 | 0.26 | -0.23 | -0.69 | -0.03 | -0.29 | 0.13 | 0.26 | 0.16 | 0.18 | -0.01 | 0.64 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.87 | -4.39% | 7.44% | 59.1% |
| 2 | -0.28 | 0.85 | -1.10% | 4.18% | 33.2% |
| 5 | -0.01 | 0.82 | -0.02% | 3.00% | 23.8% |
| 10 | 0.14 | 0.77 | 0.57% | 2.26% | 17.9% |
| 20 | 0.11 | 0.58 | 0.45% | 1.68% | 13.3% |
| 40 | -0.04 | 0.31 | -0.17% | 1.26% | 10.0% |
| 60 | -0.14 | 0.16 | -0.62% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.02 | 0.04 | -0.02 | -0.05 | -0.11 | -0.14 | -0.07 | -0.02 | 0.05 | 0.07 | 0.05 | 0.03 | -0.04 | -0.08 | -0.03 | 0.04 | -0.06 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.86 | -2.69 | 1.86 | -2.69 | 2.13 | 1.02 |
| 2013 | 0.48 | 1.77 | -3.60 | 1.77 | -3.60 | 0.40 | -0.95 |
| 2014 | 0.26 | 0.02 | -3.30 | 0.02 | -3.30 | -0.58 | -1.40 |
| 2015 | 0.51 | 1.01 | -1.93 | 1.01 | -1.93 | -0.69 | -1.43 |
| 2016 | 0.04 | 0.58 | -2.29 | 0.58 | -2.29 | 1.29 | 0.40 |
| 2017 | 0.57 | 0.59 | -3.33 | 0.59 | -3.33 | 1.10 | 0.00 |
| 2018 | 0.53 | 1.91 | -1.79 | 1.91 | -1.79 | 0.51 | -0.52 |
| 2019 | -0.33 | -0.69 | -3.85 | -0.69 | -3.85 | 1.80 | 0.82 |
| 2020 | 1.16 | 1.98 | 1.10 | 1.98 | 1.10 | 1.32 | 1.04 |
| 2021 | 0.12 | 0.34 | -1.23 | 0.34 | -1.23 | 1.10 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 36% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.33% against 3.30%).
- Against the market: long side 1.62% a year (Sharpe 0.79), short side 1.68% (Sharpe 0.90; positive = its names lagged the market); long share 49%. Raw: long 9.50%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.57% | 1.15 | 0.33 |
| mid | 33% | 1.10% | 0.71 | 0.34 |
| high | 19% | 0.63% | 0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | -1.7% | 2285 |
| GCO@2004-01-02 | GCO | 0.040% | 1.2% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.039% | -1.2% | 2013 |
| CWEI@2004-01-02 |  | -0.033% | -1.0% | 1336 |
| KOP@2006-02-01 | KOP | 0.030% | 0.9% | 2501 |
| IPOA@2017-09-29 | SPCE | -0.028% | -0.8% | 545 |
| STRP@2013-08-01 |  | -0.027% | -0.8% | 564 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.8% | 2390 |
| AVAN@2008-04-07 | CLDX | -0.025% | -0.8% | 921 |
| AMC@2013-12-18 | AMC | -0.025% | -0.7% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00077 | 281.1% | -0.2178% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00060 | 295.4% | 0.1780% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00131 | 134.8% | -0.1762% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00177 | 95.2% | -0.1687% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1351% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1271% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00065 | 193.5% | 0.1265% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00054 | 230.9% | -0.1238% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1189% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00093 | 124.5% | 0.1156% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.25 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **8,136**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
