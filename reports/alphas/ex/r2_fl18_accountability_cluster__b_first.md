# r2_fl18_accountability_cluster__b_first

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only pairs where the 5.02 came strictly before the warning (formed on the warning day); half-life 63 sessions, cut at 252.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -187% / 31% / -54% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -2.21 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0075 / -2.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 1.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.40 |
| residual Sharpe after momentum and reversal | 0.70 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.40 |
| rank IC x 100 | -0.41 | 0.13 |
| IC t-stat | -2.21 | 1.14 |
| P&L t-stat, gross, unsmoothed | 1.99 | 1.23 |
| Sharpe, gross, best-net half-life | 0.61 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.23 |
| best-net half-life | 2 | 0 |
| style R² | 0.06 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.70** | 0.03 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.63 | 0.70 | 0.03 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.10 | -0.13 | 0.11 | -0.06 | -0.13 | 0.02 | 0.12 | 0.00 | 0.15 | -0.04 | -0.02 | 0.03 | 0.03 | -0.00 | 0.06 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.35 | 0.63 | 0.87% | 0.43% | 3.4% |
| 2 | 0.36 | 0.61 | 0.88% | 0.37% | 2.9% |
| 5 | 0.32 | 0.56 | 0.76% | 0.35% | 2.8% |
| 10 | 0.26 | 0.51 | 0.62% | 0.34% | 2.7% |
| 20 | 0.20 | 0.45 | 0.47% | 0.33% | 2.6% |
| 40 | 0.14 | 0.40 | 0.32% | 0.31% | 2.5% |
| 60 | 0.11 | 0.37 | 0.25% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.40 | -0.39 | -0.41 | -0.41 | -0.40 | -0.40 | -0.39 | -0.38 | -0.37 | -0.37 | -0.38 | -0.39 | -0.39 | -0.41 | -0.42 | -0.40 | -0.41 | -0.39 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.75 | -1.30 | -1.72 | -1.30 | -1.72 | -1.41 | -1.78 |
| 2013 | -0.18 | 0.75 | 0.39 | 0.75 | 0.39 | 0.78 | 0.46 |
| 2014 | -0.38 | 1.31 | 0.98 | 1.31 | 0.98 | 1.33 | 1.03 |
| 2015 | -0.56 | 1.30 | 1.00 | 1.30 | 1.00 | 1.30 | 1.03 |
| 2016 | 0.40 | 1.31 | 1.01 | 1.31 | 1.01 | 1.35 | 1.07 |
| 2017 | -0.79 | -0.65 | -0.96 | -0.65 | -0.96 | -0.70 | -0.98 |
| 2018 | 0.09 | 1.75 | 1.47 | 1.75 | 1.47 | 1.79 | 1.53 |
| 2019 | -0.17 | -0.48 | -0.77 | -0.48 | -0.77 | -0.65 | -0.92 |
| 2020 | -0.29 | 1.09 | 0.88 | 1.09 | 0.88 | 1.09 | 0.89 |
| 2021 | -1.49 | 0.56 | 0.33 | 0.56 | 0.33 | 0.56 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: -187% of the gross P&L (31% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.38% against 1.54%).
- Against the market: long side 0.13% a year (Sharpe 0.07), short side 1.40% (Sharpe 0.43; positive = its names lagged the market); long share 8%. Raw: long 8.00%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.83% | 0.47 | 0.41 |
| mid | 32% | 0.49% | 0.31 | 0.33 |
| high | 14% | 0.22% | 0.16 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTC@2004-01-02 | PAR | -0.185% | -12.0% | 442 |
| MARA@2014-07-28 | MARA | -0.148% | -9.6% | 251 |
| NSTG@2013-06-26 | NSTG | -0.140% | -9.0% | 695 |
| NVAX@2004-01-02 | NVAX | -0.127% | -8.2% | 985 |
| ANF@2004-01-02 | ANF | -0.125% | -8.1% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.120% | 7.8% | 525 |
| DY@2004-01-02 | DY | -0.116% | -7.5% | 2517 |
| SOLR@2008-07-24 |  | 0.115% | 7.5% | 506 |
| PI@2016-07-21 | PI | -0.114% | -7.4% | 1113 |
| BRKS@2004-01-02 | AZTA | -0.107% | -6.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00443 | 170.8% | -0.7559% | -4.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00878 | -75.9% | 0.6665% | 4.3% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00846 | 76.2% | -0.6446% | -4.2% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00763 | 81.6% | -0.6228% | -4.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00810 | 64.9% | -0.5257% | -3.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00582 | 85.8% | -0.4999% | -3.2% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00731 | -64.1% | 0.4681% | 3.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00481 | -92.8% | 0.4460% | 2.9% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00492 | -85.4% | 0.4196% | 2.7% | yes |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.01046 | 39.7% | -0.4156% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.35 | -0.38 |

## Trials

Trials in this window, every evaluation counted: **13,022**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
