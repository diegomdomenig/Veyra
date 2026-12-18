# r2_lc59_flow_twin_rev__w3_exj

As w3, NaN for 5 sessions after the stock's own volume-confirmed 3-sigma shock.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.17** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.20 / 1.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.43 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.82 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.08 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 16.7% |
| cost-model cost a year | 5.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 1.20% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 0.99 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.17 | 0.96 |
| residual Sharpe after momentum and reversal | 0.87 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 1.03 |
| rank IC x 100 | 0.05 | 0.05 |
| IC t-stat | 0.43 | 0.41 |
| P&L t-stat, gross, unsmoothed | 2.82 | 2.47 |
| Sharpe, gross, best-net half-life | 0.87 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.12 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.17 | **0.87** | 0.01 | 0.49 | 0.59 |
| unsmoothed (h0) | 1.17 | 0.87 | 0.01 | 0.49 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.33 | -0.01 | -0.09 | 0.08 | 0.24 | -0.40 | -0.48 | -0.06 | -0.34 | 0.17 | 0.26 | 0.16 | 0.19 | -0.05 | 0.54 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.08 | 1.17 | -7.36% | 9.89% | 78.5% |
| 2 | -1.24 | 1.08 | -3.20% | 5.75% | 45.6% |
| 5 | -0.44 | 1.09 | -1.17% | 3.83% | 30.4% |
| 10 | -0.13 | 1.05 | -0.35% | 2.85% | 22.6% |
| 20 | -0.01 | 0.87 | -0.04% | 2.11% | 16.7% |
| 40 | -0.04 | 0.61 | -0.12% | 1.58% | 12.6% |
| 60 | -0.10 | 0.45 | -0.30% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.05 | -0.11 | -0.09 | 0.03 | 0.09 | 0.04 | -0.09 | -0.00 | 0.05 | 0.15 | 0.04 | -0.01 | -0.02 | 0.02 | -0.02 | -0.14 | -0.19 | -0.23 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 4.14 | -3.34 | 4.14 | -3.34 | 2.92 | 1.65 |
| 2013 | 0.18 | 2.60 | -6.30 | 2.60 | -6.30 | 1.06 | -0.50 |
| 2014 | -0.19 | 0.85 | -6.38 | 0.85 | -6.38 | 0.55 | -0.82 |
| 2015 | 0.13 | 1.28 | -5.70 | 1.28 | -5.70 | -0.62 | -1.84 |
| 2016 | -0.38 | 0.12 | -6.61 | 0.12 | -6.61 | 1.06 | -0.16 |
| 2017 | 0.45 | 2.25 | -5.90 | 2.25 | -5.90 | 0.38 | -0.95 |
| 2018 | 0.24 | 1.82 | -5.25 | 1.82 | -5.25 | -0.09 | -1.18 |
| 2019 | -0.50 | -0.91 | -7.50 | -0.91 | -7.50 | 1.25 | 0.11 |
| 2020 | 0.01 | 1.49 | -0.23 | 1.49 | -0.23 | 1.17 | 0.75 |
| 2021 | -0.10 | 1.32 | -2.95 | 1.32 | -2.95 | 1.53 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.17

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 2.69% against 2.78%).
- Against the market: long side 1.50% a year (Sharpe 1.00), short side 1.29% (Sharpe 1.09; positive = its names lagged the market); long share 54%. Raw: long 9.37%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.81% | 0.77 | 0.34 |
| mid | 44% | 1.22% | 1.11 | 0.33 |
| high | 27% | 0.75% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.038% | 1.4% | 1090 |
| CONN@2004-01-02 | CONN | -0.031% | -1.1% | 1810 |
| SLCA@2012-02-01 | SLCA | 0.030% | 1.1% | 1566 |
| GCO@2004-01-02 | GCO | 0.029% | 1.0% | 2377 |
| CVNA@2017-04-28 | CVNA | 0.029% | 1.0% | 799 |
| CVI@2007-10-23 | CVI | -0.028% | -1.0% | 2421 |
| CSTM@2013-05-23 | CSTM | 0.028% | 1.0% | 1498 |
| AMG@2004-01-02 | AMG | 0.027% | 1.0% | 2428 |
| AVII@2004-01-02 | SRPT | -0.027% | -1.0% | 2050 |
| PVAC@2016-12-28 | PVAC | 0.026% | 1.0% | 302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00107 | 295.4% | 0.3162% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00103 | 168.1% | 0.1729% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00108 | 145.0% | 0.1569% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00100 | 146.0% | 0.1456% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00109 | 130.0% | -0.1419% | -0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00075 | 172.2% | 0.1283% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00106 | 112.4% | -0.1189% | -0.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00110 | 103.9% | -0.1144% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1137% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00118 | 95.1% | -0.1122% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.14 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **8,892**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
