# r2_ps6_rev_ex_jump__1530_all

Benchmark at the same timing as __1530: minus the sum of z over day t (to 15:30) and t-1 .. t-4 over sqrt 5, no split.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 18.0% |
| cost-model cost a year | 5.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.68% / 1.35% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.64 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.87 | 0.63 |
| residual Sharpe after momentum and reversal | 0.38 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.67 |
| rank IC x 100 | 0.37 | 0.48 |
| IC t-stat | 2.21 | 2.36 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.87 |
| Sharpe, gross, best-net half-life | 0.77 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.05 |
| best-net half-life | 10 | 20 |
| style R² | 0.64 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.38** | 0.02 | 0.89 | 0.78 |
| unsmoothed (h0) | 0.87 | 0.38 | 0.02 | 0.89 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.04 | -0.10 | 0.07 | 0.25 | -0.23 | -0.69 | -0.03 | -0.29 | 0.13 | 0.26 | 0.16 | 0.18 | -0.01 | 0.64 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.87 | -4.36% | 7.41% | 58.8% |
| 2 | -0.30 | 0.85 | -1.15% | 4.18% | 33.2% |
| 5 | -0.02 | 0.81 | -0.09% | 3.01% | 23.9% |
| 10 | 0.13 | 0.77 | 0.52% | 2.26% | 18.0% |
| 20 | 0.11 | 0.58 | 0.44% | 1.69% | 13.4% |
| 40 | -0.04 | 0.31 | -0.17% | 1.27% | 10.1% |
| 60 | -0.13 | 0.16 | -0.61% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.02 | 0.04 | -0.03 | -0.05 | -0.10 | -0.14 | -0.07 | -0.02 | 0.05 | 0.08 | 0.05 | 0.03 | -0.03 | -0.07 | -0.03 | 0.04 | -0.06 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.85 | -2.69 | 1.85 | -2.69 | 2.15 | 1.03 |
| 2013 | 0.49 | 1.78 | -3.60 | 1.78 | -3.60 | 0.39 | -0.97 |
| 2014 | 0.26 | -0.01 | -3.33 | -0.01 | -3.33 | -0.58 | -1.40 |
| 2015 | 0.52 | 1.03 | -1.92 | 1.03 | -1.92 | -0.72 | -1.47 |
| 2016 | 0.04 | 0.59 | -2.27 | 0.59 | -2.27 | 1.30 | 0.40 |
| 2017 | 0.58 | 0.61 | -3.30 | 0.61 | -3.30 | 1.11 | 0.00 |
| 2018 | 0.52 | 1.88 | -1.81 | 1.88 | -1.81 | 0.53 | -0.50 |
| 2019 | -0.33 | -0.71 | -3.86 | -0.71 | -3.86 | 1.82 | 0.84 |
| 2020 | 1.17 | 2.02 | 1.13 | 2.02 | 1.13 | 1.29 | 1.00 |
| 2021 | 0.13 | 0.36 | -1.21 | 0.36 | -1.21 | 1.11 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 37% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.33% against 3.30%).
- Against the market: long side 1.62% a year (Sharpe 0.80), short side 1.69% (Sharpe 0.92; positive = its names lagged the market); long share 49%. Raw: long 9.50%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.55% | 1.15 | 0.33 |
| mid | 33% | 1.10% | 0.71 | 0.34 |
| high | 20% | 0.65% | 0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | -1.7% | 2285 |
| GCO@2004-01-02 | GCO | 0.039% | 1.2% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.038% | -1.2% | 2013 |
| CWEI@2004-01-02 |  | -0.033% | -1.0% | 1336 |
| KOP@2006-02-01 | KOP | 0.030% | 0.9% | 2501 |
| IPOA@2017-09-29 | SPCE | -0.028% | -0.8% | 545 |
| STRP@2013-08-01 |  | -0.027% | -0.8% | 564 |
| AVAN@2008-04-07 | CLDX | -0.025% | -0.8% | 921 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.8% | 2390 |
| AMC@2013-12-18 | AMC | -0.024% | -0.7% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00077 | 281.1% | -0.2162% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00060 | 295.4% | 0.1768% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00131 | 134.8% | -0.1761% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00178 | 95.2% | -0.1694% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1356% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1276% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00066 | 193.5% | 0.1272% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1218% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1188% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00091 | 124.5% | 0.1127% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.25 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **8,150**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
