# r2_fl73_surprisal_warning_score__z_hard_plus

FL73 surprisal warning score: minus the sum over the firm's warning events (post hoc hard set: 8-K items 4.02, 4.01, 3.01; NT 10-K/10-Q; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; the hard set plus FL73's two additions; half-life 126 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -55% / 15% / -31% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 29% |
| event IC (scored names only), mean / t-stat | 0.0029 / 4.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.72 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.72% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.65 |
| residual Sharpe after momentum and reversal | 0.87 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.59 |
| rank IC x 100 | 0.10 | 0.24 |
| IC t-stat | 1.82 | 3.95 |
| P&L t-stat, gross, unsmoothed | 2.72 | 1.93 |
| Sharpe, gross, best-net half-life | 0.91 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.25 |
| best-net half-life | 0 | 0 |
| style R² | 0.14 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.87** | 0.07 | -0.01 | 0.07 |
| unsmoothed (h0) | 0.91 | 0.87 | 0.07 | -0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | 0.05 | 0.08 | -0.05 | -0.11 | 0.24 | 0.03 | 0.17 | 0.06 | -0.08 | -0.15 | -0.15 | -0.21 | 0.05 | 0.14 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 0.91 | 0.51% | 0.39% | 3.1% |
| 2 | 0.37 | 0.84 | 0.47% | 0.33% | 2.6% |
| 5 | 0.35 | 0.80 | 0.44% | 0.31% | 2.5% |
| 10 | 0.34 | 0.77 | 0.43% | 0.29% | 2.3% |
| 20 | 0.32 | 0.73 | 0.40% | 0.28% | 2.2% |
| 40 | 0.26 | 0.67 | 0.33% | 0.26% | 2.1% |
| 60 | 0.22 | 0.62 | 0.28% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 | 0.10 | 0.11 | 0.11 | 0.10 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.70 | 0.10 | 0.70 | 0.10 | 0.70 | 0.10 |
| 2013 | -0.07 | 0.75 | 0.15 | 0.75 | 0.15 | 0.75 | 0.15 |
| 2014 | -0.21 | 0.27 | -0.28 | 0.27 | -0.28 | 0.27 | -0.28 |
| 2015 | 0.24 | 1.08 | 0.59 | 1.08 | 0.59 | 1.08 | 0.59 |
| 2016 | -0.02 | 0.57 | 0.07 | 0.57 | 0.07 | 0.57 | 0.07 |
| 2017 | 0.20 | 2.51 | 1.97 | 2.51 | 1.97 | 2.51 | 1.97 |
| 2018 | 0.51 | 2.25 | 1.73 | 2.25 | 1.73 | 2.25 | 1.73 |
| 2019 | 0.14 | 0.78 | 0.28 | 0.78 | 0.28 | 0.78 | 0.28 |
| 2020 | 0.27 | 0.60 | 0.13 | 0.60 | 0.13 | 0.60 | 0.13 |
| 2021 | 0.01 | 0.13 | -0.30 | 0.13 | -0.30 | 0.13 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: -55% of the gross P&L (15% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 0.98% against 1.15%).
- Against the market: long side 0.32% a year (Sharpe 0.51), short side 0.72% (Sharpe 0.66; positive = its names lagged the market); long share 31%. Raw: long 8.20%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.98% | 1.19 | 0.36 |
| mid | 6% | 0.07% | 0.09 | 0.33 |
| high | 8% | 0.09% | 0.14 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.059% | -5.1% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.050% | -4.3% | 944 |
| HIBB@2004-01-02 | HIBB | -0.049% | -4.3% | 2517 |
| BE@2018-07-25 | BE | -0.043% | -3.7% | 547 |
| TERP@2014-07-18 |  | -0.041% | -3.6% | 1281 |
| CSC@2004-01-02 |  | -0.041% | -3.5% | 1340 |
| IRTC@2016-10-20 | IRTC | -0.040% | -3.5% | 1048 |
| NNBR@2004-02-06 | NNBR | 0.040% | 3.5% | 1153 |
| RCII@2004-01-02 | RCII | -0.040% | -3.5% | 2517 |
| CWEI@2004-01-02 |  | -0.039% | -3.4% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00235 | 72.5% | -0.1703% | -1.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00207 | 76.2% | -0.1575% | -1.4% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00205 | -73.9% | 0.1518% | 1.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00233 | 64.9% | -0.1511% | -1.3% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00254 | 58.3% | -0.1482% | -1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00051 | 281.1% | 0.1445% | 1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1438% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00062 | 230.9% | -0.1436% | -1.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00130 | 108.3% | -0.1404% | -1.2% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00165 | 83.9% | -0.1387% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | -0.08 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **64,031**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
