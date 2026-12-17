# r2_lc59_flow_twin_rev__w3_exj

As w3, NaN for 5 sessions after the stock's own volume-confirmed 3-sigma shock.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.25 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.69 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.96 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.05 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 16.8% |
| cost-model cost a year | 5.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 1.19% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 1.01 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.22 | 1.00 |
| residual Sharpe after momentum and reversal | 1.01 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 1.05 |
| rank IC x 100 | 0.07 | 0.07 |
| IC t-stat | 0.69 | 0.61 |
| P&L t-stat, gross, unsmoothed | 2.96 | 2.58 |
| Sharpe, gross, best-net half-life | 0.87 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.13 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.22 | **1.01** | 0.00 | 0.49 | 0.59 |
| unsmoothed (h0) | 1.22 | 1.01 | 0.00 | 0.49 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | -0.02 | -0.09 | 0.07 | 0.22 | -0.42 | -0.48 | -0.08 | -0.31 | 0.16 | 0.26 | 0.16 | 0.09 | -0.06 | 0.54 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.05 | 1.22 | -7.24% | 9.89% | 78.5% |
| 2 | -1.22 | 1.10 | -3.15% | 5.75% | 45.7% |
| 5 | -0.42 | 1.12 | -1.11% | 3.83% | 30.4% |
| 10 | -0.10 | 1.07 | -0.28% | 2.86% | 22.7% |
| 20 | -0.01 | 0.87 | -0.03% | 2.11% | 16.8% |
| 40 | -0.08 | 0.57 | -0.22% | 1.59% | 12.6% |
| 60 | -0.13 | 0.42 | -0.37% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.04 | -0.10 | -0.09 | 0.04 | 0.08 | 0.03 | -0.07 | 0.01 | 0.06 | 0.15 | 0.04 | -0.01 | -0.02 | 0.03 | -0.01 | -0.14 | -0.18 | -0.24 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.69 | 4.14 | -3.19 | 4.14 | -3.19 | 2.99 | 1.71 |
| 2013 | 0.25 | 2.81 | -6.07 | 2.81 | -6.07 | 1.15 | -0.43 |
| 2014 | -0.19 | 1.18 | -6.01 | 1.18 | -6.01 | 0.40 | -0.95 |
| 2015 | 0.21 | 1.50 | -5.64 | 1.50 | -5.64 | -0.67 | -1.88 |
| 2016 | -0.30 | 0.25 | -6.39 | 0.25 | -6.39 | 0.93 | -0.29 |
| 2017 | 0.48 | 2.05 | -6.09 | 2.05 | -6.09 | 0.12 | -1.26 |
| 2018 | 0.20 | 1.81 | -5.30 | 1.81 | -5.30 | 0.01 | -1.08 |
| 2019 | -0.48 | -0.82 | -7.57 | -0.82 | -7.57 | 1.25 | 0.11 |
| 2020 | -0.01 | 1.47 | -0.27 | 1.47 | -0.27 | 1.19 | 0.78 |
| 2021 | -0.10 | 1.42 | -2.78 | 1.42 | -2.78 | 1.70 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.22

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 2.80% against 2.91%).
- Against the market: long side 1.56% a year (Sharpe 1.05), short side 1.36% (Sharpe 1.16; positive = its names lagged the market); long share 53%. Raw: long 9.40%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.91% | 0.87 | 0.34 |
| mid | 44% | 1.27% | 1.16 | 0.33 |
| high | 25% | 0.73% | 0.79 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.041% | 1.4% | 1081 |
| SLCA@2012-02-01 | SLCA | 0.030% | 1.0% | 1566 |
| CONN@2004-01-02 | CONN | -0.030% | -1.0% | 1810 |
| LCI@2004-01-02 | LCI | 0.029% | 1.0% | 1394 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.0% | 1498 |
| CVNA@2017-04-28 | CVNA | 0.029% | 1.0% | 799 |
| AVII@2004-01-02 | SRPT | -0.029% | -1.0% | 2071 |
| CARA@2014-01-31 | CARA | -0.029% | -1.0% | 1013 |
| GCO@2004-01-02 | GCO | 0.029% | 1.0% | 2377 |
| CVI@2007-10-23 | CVI | -0.028% | -1.0% | 2421 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00108 | 295.4% | 0.3179% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00105 | 168.1% | 0.1764% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1592% | 0.5% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00081 | 188.8% | 0.1531% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00109 | 130.0% | -0.1416% | -0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00097 | 146.0% | 0.1414% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00108 | 112.4% | -0.1219% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1165% | 0.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00097 | 114.4% | -0.1109% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00117 | 95.1% | -0.1108% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.13 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **478**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
