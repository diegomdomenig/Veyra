# r2_pa5_two_level_resid__1530_l0_c8

__1530_l0 with clusters of about 8 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.34** |
| Sharpe, gross, unsmoothed | 1.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.22 / 1.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.39 / 1.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.43 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.26 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.44 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 18.2% |
| cost-model cost a year | 5.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.89% / 1.64% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.34 | 1.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.34 | 1.16 |
| residual Sharpe after momentum and reversal | 1.22 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 1.39 | 1.22 |
| rank IC x 100 | 0.32 | 0.32 |
| IC t-stat | 2.43 | 2.31 |
| P&L t-stat, gross, unsmoothed | 3.26 | 2.92 |
| Sharpe, gross, best-net half-life | 1.22 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.34 |
| best-net half-life | 10 | 20 |
| style R² | 0.65 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.34 | **1.22** | -0.01 | 0.61 | 0.67 |
| unsmoothed (h0) | 1.34 | 1.22 | -0.01 | 0.61 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.40 | 0.38 | 0.02 | -0.11 | 0.08 | 0.26 | -0.25 | -0.69 | -0.02 | -0.27 | 0.13 | 0.27 | 0.15 | 0.19 | -0.00 | 0.65 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | 1.34 | -4.00% | 7.48% | 59.4% |
| 2 | -0.31 | 1.27 | -0.87% | 4.19% | 33.3% |
| 5 | 0.12 | 1.26 | 0.35% | 3.02% | 24.0% |
| 10 | 0.34 | 1.22 | 0.98% | 2.29% | 18.2% |
| 20 | 0.34 | 0.99 | 0.99% | 1.64% | 13.0% |
| 40 | 0.19 | 0.68 | 0.56% | 1.24% | 9.8% |
| 60 | 0.13 | 0.54 | 0.40% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | -0.03 | -0.04 | -0.00 | -0.02 | -0.05 | -0.08 | 0.01 | 0.03 | 0.09 | 0.08 | 0.06 | 0.04 | 0.00 | -0.01 | -0.05 | -0.01 | -0.12 | -0.21 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.63 | -2.95 | 2.63 | -2.95 | 2.79 | 1.37 |
| 2013 | 0.28 | 1.58 | -5.09 | 1.58 | -5.09 | 0.81 | -0.88 |
| 2014 | 0.42 | 1.62 | -3.27 | 1.62 | -3.27 | 1.60 | 0.09 |
| 2015 | 0.41 | 1.56 | -3.22 | 1.56 | -3.22 | -0.26 | -1.47 |
| 2016 | -0.03 | 1.13 | -3.07 | 1.13 | -3.07 | 2.47 | 1.13 |
| 2017 | 0.72 | 2.33 | -4.28 | 2.33 | -4.28 | 0.88 | -0.85 |
| 2018 | 0.24 | 2.00 | -2.90 | 2.00 | -2.90 | -0.02 | -1.38 |
| 2019 | -0.18 | -0.27 | -5.08 | -0.27 | -5.08 | 1.30 | -0.01 |
| 2020 | 0.79 | 2.22 | 1.09 | 2.22 | 1.09 | 1.85 | 1.47 |
| 2021 | 0.07 | 1.17 | -1.37 | 1.17 | -1.37 | 1.86 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.34

- Top 1% of name-days: 42% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.39 (return a year 3.70% against 3.73%).
- Against the market: long side 1.88% a year (Sharpe 1.22), short side 1.85% (Sharpe 1.31; positive = its names lagged the market); long share 50%. Raw: long 9.76%, short -6.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.46% | 1.34 | 0.31 |
| mid | 34% | 1.28% | 1.04 | 0.34 |
| high | 27% | 0.99% | 0.89 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOP@2006-02-01 | KOP | 0.038% | 1.0% | 2317 |
| CWEI@2004-01-02 |  | -0.038% | -1.0% | 1286 |
| GCO@2004-01-02 | GCO | 0.034% | 0.9% | 2381 |
| GLNG@2004-01-02 | GLNG | 0.029% | 0.8% | 2343 |
| WNC@2004-01-02 | WNC | 0.027% | 0.7% | 2223 |
| CSTM@2013-05-23 | CSTM | 0.026% | 0.7% | 1412 |
| PTLA@2013-05-22 | PTLA | 0.024% | 0.6% | 884 |
| DB@2004-01-02 | DB | -0.023% | -0.6% | 2467 |
| CROX@2006-02-08 | CROX | 0.023% | 0.6% | 2457 |
| WYNw@2006-07-19 | TNL | 0.023% | 0.6% | 2446 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00090 | 193.5% | 0.1735% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1434% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00108 | 121.7% | 0.1312% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1215% | 0.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00120 | 99.8% | 0.1202% | 0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1182% | 0.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00070 | 168.1% | 0.1170% | 0.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00067 | 170.8% | 0.1147% | 0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00127 | 89.7% | -0.1139% | -0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00113 | 95.1% | -0.1072% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.24 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **13,344**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
