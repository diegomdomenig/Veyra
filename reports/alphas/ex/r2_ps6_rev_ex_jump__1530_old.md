# r2_ps6_rev_ex_jump__1530_old

__1530 with today's partial day always reverted (split only t-1 .. t-4): should a loud jump of today be followed, or does it revert like PS3's loud gaps?.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.41 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 18.8% |
| cost-model cost a year | 5.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.32% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.71 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.96 | 0.70 |
| residual Sharpe after momentum and reversal | 0.53 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.74 |
| rank IC x 100 | 0.33 | 0.46 |
| IC t-stat | 2.17 | 2.38 |
| P&L t-stat, gross, unsmoothed | 2.59 | 2.10 |
| Sharpe, gross, best-net half-life | 0.80 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.05 |
| best-net half-life | 10 | 20 |
| style R² | 0.61 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.53** | 0.02 | 0.78 | 0.72 |
| unsmoothed (h0) | 0.96 | 0.53 | 0.02 | 0.78 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.35 | 0.06 | -0.10 | 0.07 | 0.25 | -0.20 | -0.69 | -0.03 | -0.27 | 0.12 | 0.24 | 0.15 | 0.16 | -0.00 | 0.61 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | 0.96 | -4.84% | 7.88% | 62.5% |
| 2 | -0.38 | 0.94 | -1.36% | 4.43% | 35.1% |
| 5 | -0.08 | 0.87 | -0.29% | 3.15% | 25.0% |
| 10 | 0.07 | 0.80 | 0.25% | 2.36% | 18.8% |
| 20 | 0.06 | 0.60 | 0.22% | 1.75% | 13.9% |
| 40 | -0.05 | 0.36 | -0.19% | 1.31% | 10.4% |
| 60 | -0.12 | 0.22 | -0.49% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.01 | 0.04 | 0.00 | -0.01 | -0.10 | -0.12 | -0.08 | -0.02 | 0.09 | 0.09 | 0.08 | 0.04 | 0.00 | -0.06 | -0.08 | -0.05 | -0.15 | -0.15 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 1.83 | -3.44 | 1.83 | -3.44 | 1.75 | 0.42 |
| 2013 | 0.58 | 2.73 | -3.24 | 2.73 | -3.24 | 1.29 | -0.36 |
| 2014 | 0.33 | 0.55 | -3.41 | 0.55 | -3.41 | -0.58 | -1.55 |
| 2015 | 0.65 | 1.37 | -2.07 | 1.37 | -2.07 | -0.16 | -1.03 |
| 2016 | 0.06 | 0.52 | -2.71 | 0.52 | -2.71 | 1.03 | -0.01 |
| 2017 | 0.63 | 1.20 | -3.34 | 1.20 | -3.34 | 1.77 | 0.46 |
| 2018 | 0.22 | 0.93 | -3.34 | 0.93 | -3.34 | 0.40 | -0.81 |
| 2019 | -0.35 | -0.55 | -4.11 | -0.55 | -4.11 | 2.09 | 0.97 |
| 2020 | 1.09 | 2.15 | 1.13 | 2.15 | 1.13 | 1.18 | 0.86 |
| 2021 | 0.08 | 0.11 | -1.75 | 0.11 | -1.75 | 0.84 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 38% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 3.29% against 3.28%).
- Against the market: long side 1.64% a year (Sharpe 0.89), short side 1.65% (Sharpe 0.97; positive = its names lagged the market); long share 50%. Raw: long 9.52%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.44% | 1.12 | 0.33 |
| mid | 33% | 1.08% | 0.76 | 0.34 |
| high | 23% | 0.76% | 0.55 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.044% | -1.3% | 2013 |
| GME@2004-01-02 | GME | -0.043% | -1.3% | 2285 |
| GCO@2004-01-02 | GCO | 0.037% | 1.1% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.031% | -1.0% | 545 |
| ASPS@2009-08-10 | ASPS | -0.028% | -0.8% | 2185 |
| KOP@2006-02-01 | KOP | 0.027% | 0.8% | 2501 |
| HOLI@2008-08-01 | HOLI | 0.027% | 0.8% | 2390 |
| CAKE@2004-01-02 | CAKE | 0.027% | 0.8% | 2517 |
| STRP@2013-08-01 |  | -0.026% | -0.8% | 564 |
| MRNA@2018-12-07 | MRNA | -0.025% | -0.8% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2226% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00065 | 295.4% | 0.1923% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00148 | 121.7% | -0.1797% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1658% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00166 | 95.2% | -0.1583% | -0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00145 | 99.8% | -0.1452% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1369% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1292% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00064 | 193.5% | 0.1246% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1214% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.26 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **8,514**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
