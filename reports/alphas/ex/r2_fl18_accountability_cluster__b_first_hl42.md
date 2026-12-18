# r2_fl18_accountability_cluster__b_first_hl42

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only pairs where the 5.02 came strictly before the warning; half-life 42 sessions, cut at 168.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -100% / 37% / -25% |
| rank IC (1 session ahead), mean | -0.0040 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -2.17 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0093 / -2.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.98 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.86% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 2.56% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.67 |
| residual Sharpe after momentum and reversal | 0.95 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.63 |
| rank IC x 100 | -0.40 | 0.11 |
| IC t-stat | -2.17 | 0.96 |
| P&L t-stat, gross, unsmoothed | 2.98 | 2.10 |
| Sharpe, gross, best-net half-life | 0.90 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.50 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.95** | 0.06 | -0.07 | 0.02 |
| unsmoothed (h0) | 0.90 | 0.95 | 0.06 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | -0.13 | 0.09 | -0.04 | -0.09 | 0.05 | 0.10 | 0.00 | 0.17 | -0.03 | -0.02 | 0.02 | 0.04 | 0.01 | 0.05 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.64 | 0.90 | 1.86% | 0.52% | 4.1% |
| 2 | 0.62 | 0.86 | 1.80% | 0.43% | 3.4% |
| 5 | 0.56 | 0.79 | 1.59% | 0.39% | 3.1% |
| 10 | 0.50 | 0.73 | 1.40% | 0.37% | 3.0% |
| 20 | 0.44 | 0.66 | 1.18% | 0.35% | 2.8% |
| 40 | 0.33 | 0.56 | 0.83% | 0.33% | 2.6% |
| 60 | 0.27 | 0.51 | 0.66% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.40 | -0.38 | -0.39 | -0.41 | -0.40 | -0.39 | -0.38 | -0.38 | -0.37 | -0.37 | -0.37 | -0.37 | -0.38 | -0.38 | -0.39 | -0.40 | -0.38 | -0.37 | -0.34 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.53 | -1.29 | -1.66 | -1.29 | -1.66 | -1.29 | -1.66 |
| 2013 | -0.46 | 0.71 | 0.37 | 0.71 | 0.37 | 0.71 | 0.37 |
| 2014 | -0.58 | 1.55 | 1.21 | 1.55 | 1.21 | 1.55 | 1.21 |
| 2015 | -0.53 | 1.38 | 1.10 | 1.38 | 1.10 | 1.38 | 1.10 |
| 2016 | 0.22 | 0.88 | 0.60 | 0.88 | 0.60 | 0.88 | 0.60 |
| 2017 | -0.48 | -0.63 | -0.91 | -0.63 | -0.91 | -0.63 | -0.91 |
| 2018 | 0.43 | 1.70 | 1.44 | 1.70 | 1.44 | 1.70 | 1.44 |
| 2019 | -0.16 | 0.96 | 0.68 | 0.96 | 0.68 | 0.96 | 0.68 |
| 2020 | -0.23 | 1.80 | 1.59 | 1.80 | 1.59 | 1.80 | 1.59 |
| 2021 | -1.68 | 1.00 | 0.79 | 1.00 | 0.79 | 1.00 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: -100% of the gross P&L (37% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.28% against 2.63%).
- Against the market: long side 0.03% a year (Sharpe 0.02), short side 2.56% (Sharpe 0.71; positive = its names lagged the market); long share 1%. Raw: long 7.91%, short -5.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.59% | 0.79 | 0.40 |
| mid | 28% | 0.73% | 0.38 | 0.33 |
| high | 12% | 0.32% | 0.19 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.225% | -8.6% | 251 |
| PTC@2004-01-02 | PAR | -0.221% | -8.4% | 442 |
| APPY@2007-08-28 | RIOT | 0.206% | 7.8% | 439 |
| EOLS@2018-02-08 | EOLS | 0.174% | 6.6% | 274 |
| ANF@2004-01-02 | ANF | -0.158% | -6.0% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.158% | 6.0% | 525 |
| NVAX@2004-01-02 | NVAX | -0.154% | -5.9% | 985 |
| FLR@2004-01-02 | FLR | -0.152% | -5.8% | 2517 |
| DY@2004-01-02 | DY | -0.137% | -5.2% | 2517 |
| NSTG@2013-06-26 | NSTG | -0.137% | -5.2% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01282 | 64.9% | -0.8313% | -3.2% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.01093 | -75.9% | 0.8296% | 3.2% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.01049 | 76.2% | -0.7990% | -3.0% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.01047 | -64.1% | 0.6709% | 2.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00727 | -85.4% | 0.6207% | 2.4% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00709 | 85.8% | -0.6087% | -2.3% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.01358 | -41.8% | 0.5671% | 2.2% |  |
| 2018-02-16 | APPY@2007-08-28 | RIOT | -0.01658 | -33.4% | 0.5533% | 2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00597 | -92.8% | 0.5533% | 2.1% | yes |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.01298 | 42.4% | -0.5504% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.28 | -0.39 |

## Trials

Trials in this window, every evaluation counted: **13,596**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
