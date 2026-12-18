# r2_pa5_two_level_resid__1530_l0

__1530 with lambda 0 (the specific leg, last 4 full sessions plus the partial day t to 15:30).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.13 / 1.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.35 / 1.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.28 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.18 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 13.3% |
| cost-model cost a year | 3.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.71% / 1.37% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.29 | 1.12 |
| residual Sharpe after momentum and reversal | 1.13 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 1.18 |
| rank IC x 100 | 0.30 | 0.30 |
| IC t-stat | 2.28 | 2.15 |
| P&L t-stat, gross, unsmoothed | 3.18 | 2.84 |
| Sharpe, gross, best-net half-life | 1.04 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.36 |
| best-net half-life | 20 | 20 |
| style R² | 0.64 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.29 | **1.13** | -0.00 | 0.62 | 0.67 |
| unsmoothed (h0) | 1.29 | 1.13 | -0.00 | 0.62 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | -0.01 | -0.10 | 0.07 | 0.26 | -0.42 | -0.56 | -0.09 | -0.32 | 0.19 | 0.31 | 0.20 | 0.21 | -0.06 | 0.64 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 1.29 | -4.06% | 7.46% | 59.2% |
| 2 | -0.29 | 1.25 | -0.83% | 4.18% | 33.2% |
| 5 | 0.16 | 1.27 | 0.46% | 3.00% | 23.8% |
| 10 | 0.39 | 1.25 | 1.16% | 2.26% | 18.0% |
| 20 | 0.39 | 1.04 | 1.17% | 1.67% | 13.3% |
| 40 | 0.26 | 0.75 | 0.82% | 1.26% | 10.0% |
| 60 | 0.18 | 0.60 | 0.58% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | -0.05 | -0.04 | 0.02 | -0.00 | -0.03 | -0.06 | 0.03 | 0.04 | 0.10 | 0.10 | 0.08 | 0.06 | 0.02 | -0.01 | -0.06 | -0.02 | -0.13 | -0.22 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 2.51 | -3.00 | 2.51 | -3.00 | 2.81 | 1.92 |
| 2013 | 0.24 | 1.55 | -5.17 | 1.55 | -5.17 | 0.51 | -0.58 |
| 2014 | 0.39 | 1.49 | -3.35 | 1.49 | -3.35 | 1.21 | 0.12 |
| 2015 | 0.40 | 1.52 | -3.20 | 1.52 | -3.20 | -0.68 | -1.46 |
| 2016 | -0.04 | 1.09 | -3.07 | 1.09 | -3.07 | 2.46 | 1.57 |
| 2017 | 0.69 | 2.19 | -4.30 | 2.19 | -4.30 | 0.63 | -0.46 |
| 2018 | 0.28 | 2.08 | -2.73 | 2.08 | -2.73 | -0.64 | -1.49 |
| 2019 | -0.15 | -0.19 | -4.97 | -0.19 | -4.97 | 1.42 | 0.55 |
| 2020 | 0.74 | 2.08 | 0.97 | 2.08 | 0.97 | 1.63 | 1.33 |
| 2021 | 0.06 | 1.19 | -1.21 | 1.19 | -1.21 | 1.47 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.29

- Top 1% of name-days: 43% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 3.64% against 3.65%).
- Against the market: long side 1.83% a year (Sharpe 1.19), short side 1.82% (Sharpe 1.28; positive = its names lagged the market); long share 50%. Raw: long 9.71%, short -6.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.50% | 1.34 | 0.32 |
| mid | 33% | 1.21% | 0.99 | 0.34 |
| high | 26% | 0.95% | 0.84 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOP@2006-02-01 | KOP | 0.040% | 1.1% | 2501 |
| CWEI@2004-01-02 |  | -0.034% | -0.9% | 1336 |
| GCO@2004-01-02 | GCO | 0.032% | 0.9% | 2452 |
| GLNG@2004-01-02 | GLNG | 0.030% | 0.8% | 2492 |
| BTE@2006-03-27 | BTE | -0.028% | -0.8% | 943 |
| CSTM@2013-05-23 | CSTM | 0.027% | 0.7% | 1487 |
| KRYS@2017-09-20 | KRYS | 0.024% | 0.7% | 412 |
| SPPI@2004-01-02 | SPPI | 0.022% | 0.6% | 1467 |
| CLVS@2011-11-16 | CLVS | -0.022% | -0.6% | 1658 |
| HOLI@2008-08-01 | HOLI | 0.022% | 0.6% | 2365 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00088 | 193.5% | 0.1701% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00048 | 295.4% | 0.1426% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00102 | 121.7% | 0.1237% | 0.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00071 | 170.8% | 0.1219% | 0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00099 | 119.6% | 0.1183% | 0.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00114 | 99.8% | 0.1142% | 0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1132% | 0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00123 | 89.7% | -0.1107% | -0.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00062 | 168.1% | 0.1037% | 0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00104 | 95.1% | -0.0989% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.21 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **10,894**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
