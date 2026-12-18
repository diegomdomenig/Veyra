# r2_fl18_accountability_cluster__skip5

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; half-life 63 sessions, cut at 252, entered 5 sessions after the cluster forms (is it all in the first days?).

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -409% / 26% / -94% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.57 |
| IC t-stat (Newey-West, 10 lags) | -1.91 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0077 / -2.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.00 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.17 |
| residual Sharpe after momentum and reversal | 0.31 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.17 |
| rank IC x 100 | -0.35 | 0.11 |
| IC t-stat | -1.91 | 0.95 |
| P&L t-stat, gross, unsmoothed | 0.95 | 0.51 |
| Sharpe, gross, best-net half-life | 0.31 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | -0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.08 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.31** | -0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.31 | 0.31 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | -0.21 | 0.11 | -0.01 | -0.16 | -0.06 | 0.01 | -0.06 | 0.15 | 0.01 | 0.06 | 0.12 | 0.09 | -0.06 | 0.08 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.00 | 0.31 | -0.01% | 0.41% | 3.2% |
| 2 | -0.02 | 0.26 | -0.05% | 0.35% | 2.8% |
| 5 | -0.05 | 0.23 | -0.11% | 0.34% | 2.7% |
| 10 | -0.08 | 0.20 | -0.16% | 0.32% | 2.6% |
| 20 | -0.10 | 0.18 | -0.20% | 0.31% | 2.5% |
| 40 | -0.12 | 0.16 | -0.24% | 0.31% | 2.4% |
| 60 | -0.12 | 0.16 | -0.23% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.34 | -0.33 | -0.34 | -0.33 | -0.34 | -0.32 | -0.31 | -0.32 | -0.30 | -0.32 | -0.32 | -0.32 | -0.30 | -0.30 | -0.30 | -0.31 | -0.30 | -0.31 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.62 | -1.14 | -1.56 | -1.14 | -1.56 | -1.14 | -1.56 |
| 2013 | 0.03 | 0.95 | 0.52 | 0.95 | 0.52 | 0.95 | 0.52 |
| 2014 | -0.63 | 1.06 | 0.63 | 1.06 | 0.63 | 1.06 | 0.63 |
| 2015 | -0.49 | 0.12 | -0.20 | 0.12 | -0.20 | 0.12 | -0.20 |
| 2016 | 0.22 | 0.86 | 0.54 | 0.86 | 0.54 | 0.86 | 0.54 |
| 2017 | -0.47 | -0.80 | -1.14 | -0.80 | -1.14 | -0.80 | -1.14 |
| 2018 | 0.48 | 2.26 | 1.93 | 2.26 | 1.93 | 2.26 | 1.93 |
| 2019 | -0.14 | -1.04 | -1.37 | -1.04 | -1.37 | -1.04 | -1.37 |
| 2020 | -0.25 | -0.24 | -0.52 | -0.24 | -0.52 | -0.24 | -0.52 |
| 2021 | -1.59 | 0.92 | 0.69 | 0.92 | 0.69 | 0.92 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: -409% of the gross P&L (26% of the absolute contributions); top 10 names: -94%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.49% against 0.65%).
- Against the market: long side 0.18% a year (Sharpe 0.11), short side 0.44% (Sharpe 0.16; positive = its names lagged the market); long share 29%. Raw: long 8.05%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.26% | 0.18 | 0.40 |
| mid | 38% | 0.25% | 0.18 | 0.33 |
| high | 23% | 0.15% | 0.12 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTC@2004-01-02 | PAR | -0.113% | -17.5% | 442 |
| BE@2018-07-25 | BE | -0.113% | -17.4% | 547 |
| ERI@2014-09-22 | CZR | -0.113% | -17.4% | 1177 |
| MARA@2014-07-28 | MARA | -0.105% | -16.2% | 251 |
| ADPT@2014-06-25 | ADPT | 0.104% | 16.0% | 442 |
| CWEI@2004-01-02 |  | -0.094% | -14.5% | 1340 |
| NVAX@2004-01-02 | NVAX | -0.089% | -13.8% | 985 |
| FD@2004-01-02 | M | -0.088% | -13.6% | 2496 |
| TEN@2004-01-02 | TEN | 0.086% | 13.3% | 2181 |
| BRKS@2004-01-02 | AZTA | -0.084% | -13.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00270 | 199.7% | -0.5388% | -8.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00296 | 170.8% | -0.5052% | -7.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00464 | 85.8% | -0.3986% | -6.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00614 | 64.9% | -0.3985% | -6.2% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00484 | 81.6% | -0.3951% | -6.1% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00475 | 76.2% | -0.3617% | -5.6% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00540 | 59.9% | -0.3235% | -5.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00346 | -92.8% | 0.3212% | 5.0% | yes |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00478 | -64.1% | 0.3063% | 4.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00398 | 74.6% | -0.2971% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.30 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **13,302**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
