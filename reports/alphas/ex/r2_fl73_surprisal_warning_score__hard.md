# r2_fl73_surprisal_warning_score__hard

FL73 surprisal warning score: minus the sum over the firm's warning events (post hoc hard set: 8-K items 4.02, 4.01, 3.01; NT 10-K/10-Q; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -90% / 15% / -41% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.30 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.71% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.74 |
| residual Sharpe after momentum and reversal | 0.89 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.70 |
| rank IC x 100 | -0.14 | 0.23 |
| IC t-stat | -1.30 | 2.90 |
| P&L t-stat, gross, unsmoothed | 2.71 | 2.17 |
| Sharpe, gross, best-net half-life | 0.92 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.37 |
| best-net half-life | 0 | 0 |
| style R² | 0.09 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.89** | 0.04 | -0.00 | 0.03 |
| unsmoothed (h0) | 0.92 | 0.89 | 0.04 | -0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | 0.05 | 0.04 | -0.03 | -0.09 | 0.15 | 0.03 | 0.12 | -0.03 | -0.07 | -0.14 | -0.17 | -0.17 | 0.03 | 0.09 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.46 | 0.92 | 0.54% | 0.30% | 2.3% |
| 2 | 0.42 | 0.87 | 0.50% | 0.27% | 2.2% |
| 5 | 0.39 | 0.83 | 0.46% | 0.26% | 2.1% |
| 10 | 0.36 | 0.79 | 0.42% | 0.26% | 2.0% |
| 20 | 0.30 | 0.73 | 0.35% | 0.25% | 2.0% |
| 40 | 0.21 | 0.63 | 0.25% | 0.24% | 1.9% |
| 60 | 0.16 | 0.57 | 0.18% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.14 | -0.15 | -0.15 | -0.15 | -0.15 | -0.14 | -0.13 | -0.13 | -0.13 | -0.14 | -0.14 | -0.15 | -0.15 | -0.14 | -0.12 | -0.13 | -0.14 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.38 | 0.33 | -0.23 | 0.33 | -0.23 | 0.33 | -0.23 |
| 2013 | 0.03 | 0.92 | 0.35 | 0.92 | 0.35 | 0.92 | 0.35 |
| 2014 | -0.66 | -0.25 | -0.73 | -0.25 | -0.73 | -0.25 | -0.73 |
| 2015 | -0.30 | 0.62 | 0.19 | 0.62 | 0.19 | 0.62 | 0.19 |
| 2016 | 0.70 | 1.93 | 1.49 | 1.93 | 1.49 | 1.93 | 1.49 |
| 2017 | -0.22 | 1.87 | 1.39 | 1.87 | 1.39 | 1.87 | 1.39 |
| 2018 | 0.28 | 2.99 | 2.51 | 2.99 | 2.51 | 2.99 | 2.51 |
| 2019 | -0.19 | 1.06 | 0.53 | 1.06 | 0.53 | 1.06 | 0.53 |
| 2020 | -0.03 | 0.93 | 0.50 | 0.93 | 0.50 | 0.93 | 0.50 |
| 2021 | -0.64 | -0.79 | -1.20 | -0.79 | -1.20 | -0.79 | -1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: -90% of the gross P&L (15% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 0.94% against 1.09%).
- Against the market: long side 0.26% a year (Sharpe 0.39), short side 0.71% (Sharpe 0.62; positive = its names lagged the market); long share 27%. Raw: long 8.14%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.67% | 0.82 | 0.39 |
| mid | 13% | 0.14% | 0.17 | 0.34 |
| high | 26% | 0.28% | 0.43 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BRKS@2004-01-02 | AZTA | -0.056% | -5.1% | 2517 |
| ITMN@2004-01-02 |  | -0.050% | -4.6% | 691 |
| UNFI@2004-01-02 | UNFI | -0.048% | -4.4% | 2517 |
| ERI@2014-09-22 | CZR | -0.044% | -4.1% | 1177 |
| CYTK@2004-04-29 | CYTK | -0.042% | -3.9% | 1155 |
| MPWR@2004-11-19 | MPWR | -0.042% | -3.9% | 2517 |
| PENN@2004-01-02 | PENN | -0.042% | -3.9% | 2517 |
| OMI@2004-01-02 | OMI | -0.042% | -3.8% | 2367 |
| DY@2004-01-02 | DY | -0.041% | -3.8% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.040% | -3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00166 | 170.8% | -0.2841% | -2.6% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00157 | 108.3% | -0.1698% | -1.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00157 | 99.8% | -0.1563% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00136 | 114.4% | -0.1551% | -1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00157 | 98.0% | -0.1542% | -1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00156 | 95.2% | -0.1488% | -1.4% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00196 | -73.9% | 0.1451% | 1.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00156 | -92.8% | 0.1449% | 1.3% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00166 | 81.6% | -0.1353% | -1.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00185 | 72.5% | -0.1340% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.20 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **63,863**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
