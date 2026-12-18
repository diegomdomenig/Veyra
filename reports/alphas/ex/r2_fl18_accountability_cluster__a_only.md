# r2_fl18_accountability_cluster__a_only

FL18 control: minus the decayed sum of accounting warnings alone (4.02, NT 10-K/10-Q, 10-Q/A, 4.01), no 5.02 needed, weighted by distinct warning kinds in the 126 sessions to each; half-life 63 sessions, cut at 252.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -142% / 22% / -59% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -2.11 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0069 / -2.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.87% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.43 |
| residual Sharpe after momentum and reversal | 0.58 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.43 |
| rank IC x 100 | -0.35 | 0.13 |
| IC t-stat | -2.11 | 1.27 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.32 |
| Sharpe, gross, best-net half-life | 0.58 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.21 |
| best-net half-life | 0 | 0 |
| style R² | 0.08 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.58** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.58 | 0.58 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.19 | 0.05 | 0.02 | -0.19 | -0.06 | -0.04 | -0.09 | 0.13 | 0.03 | 0.07 | 0.11 | 0.10 | -0.08 | 0.08 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.58 | 0.41% | 0.39% | 3.1% |
| 2 | 0.22 | 0.55 | 0.40% | 0.34% | 2.7% |
| 5 | 0.19 | 0.51 | 0.33% | 0.33% | 2.6% |
| 10 | 0.14 | 0.46 | 0.25% | 0.31% | 2.5% |
| 20 | 0.08 | 0.40 | 0.14% | 0.31% | 2.4% |
| 40 | 0.04 | 0.36 | 0.07% | 0.30% | 2.3% |
| 60 | 0.02 | 0.34 | 0.03% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.34 | -0.35 | -0.37 | -0.37 | -0.37 | -0.37 | -0.36 | -0.37 | -0.37 | -0.38 | -0.38 | -0.38 | -0.38 | -0.39 | -0.38 | -0.38 | -0.37 | -0.37 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.62 | -0.75 | -1.24 | -0.75 | -1.24 | -0.75 | -1.24 |
| 2013 | 0.07 | 0.68 | 0.20 | 0.68 | 0.20 | 0.68 | 0.20 |
| 2014 | -0.80 | 1.88 | 1.41 | 1.88 | 1.41 | 1.88 | 1.41 |
| 2015 | -0.44 | 0.36 | -0.04 | 0.36 | -0.04 | 0.36 | -0.04 |
| 2016 | 0.35 | 1.20 | 0.86 | 1.20 | 0.86 | 1.20 | 0.86 |
| 2017 | -0.52 | -0.72 | -1.11 | -0.72 | -1.11 | -0.72 | -1.11 |
| 2018 | 0.28 | 2.45 | 2.08 | 2.45 | 2.08 | 2.45 | 2.08 |
| 2019 | -0.25 | 0.15 | -0.23 | 0.15 | -0.23 | 0.15 | -0.23 |
| 2020 | -0.04 | -0.28 | -0.60 | -0.28 | -0.60 | -0.28 | -0.60 |
| 2021 | -1.53 | 0.87 | 0.62 | 0.87 | 0.62 | 0.87 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: -142% of the gross P&L (22% of the absolute contributions); top 10 names: -59%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.89% against 1.05%).
- Against the market: long side 0.16% a year (Sharpe 0.12), short side 0.87% (Sharpe 0.38; positive = its names lagged the market); long share 16%. Raw: long 8.03%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 0.87% | 0.68 | 0.41 |
| mid | 12% | 0.13% | 0.11 | 0.34 |
| high | 5% | 0.05% | 0.06 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTC@2004-01-02 | PAR | -0.086% | -8.1% | 442 |
| BE@2018-07-25 | BE | -0.083% | -7.9% | 547 |
| ADPT@2014-06-25 | ADPT | 0.082% | 7.8% | 442 |
| CWEI@2004-01-02 |  | -0.082% | -7.8% | 1340 |
| MARA@2014-07-28 | MARA | -0.081% | -7.7% | 251 |
| HIBB@2004-01-02 | HIBB | -0.081% | -7.7% | 2517 |
| DY@2004-01-02 | DY | -0.076% | -7.3% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.074% | -7.0% | 2517 |
| SAVE@2011-05-26 | SAVE | -0.072% | -6.8% | 2412 |
| ERI@2014-09-22 | CZR | -0.069% | -6.5% | 1177 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00191 | 199.7% | -0.3811% | -3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00205 | 170.8% | -0.3503% | -3.3% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00449 | -75.9% | 0.3407% | 3.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00432 | 72.5% | -0.3135% | -3.0% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00355 | 81.6% | -0.2894% | -2.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00330 | 85.8% | -0.2835% | -2.7% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00432 | 64.9% | -0.2803% | -2.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00346 | 76.2% | -0.2633% | -2.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00268 | -92.8% | 0.2485% | 2.4% | yes |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00378 | 59.9% | -0.2265% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.33 | -0.39 |

## Trials

Trials in this window, every evaluation counted: **12,938**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
