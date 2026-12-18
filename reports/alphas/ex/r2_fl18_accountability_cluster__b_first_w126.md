# r2_fl18_accountability_cluster__b_first_w126

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 126 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only pairs where the 5.02 came strictly before the warning; half-life 42 sessions, cut at 168.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -91% / 32% / -25% |
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -2.17 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0091 / -2.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.85 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.43% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / 1.93% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.63 |
| residual Sharpe after momentum and reversal | 0.89 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.61 |
| rank IC x 100 | -0.39 | 0.15 |
| IC t-stat | -2.17 | 1.27 |
| P&L t-stat, gross, unsmoothed | 2.85 | 2.00 |
| Sharpe, gross, best-net half-life | 0.85 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.44 |
| best-net half-life | 2 | 0 |
| style R² | 0.04 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.89** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.88 | 0.89 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.15 | 0.07 | -0.03 | -0.10 | -0.02 | 0.04 | -0.06 | 0.15 | -0.01 | 0.02 | 0.04 | 0.07 | -0.03 | 0.04 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.58 | 0.88 | 1.43% | 0.49% | 3.9% |
| 2 | 0.58 | 0.85 | 1.43% | 0.41% | 3.2% |
| 5 | 0.56 | 0.82 | 1.36% | 0.38% | 3.0% |
| 10 | 0.54 | 0.80 | 1.29% | 0.36% | 2.9% |
| 20 | 0.50 | 0.75 | 1.15% | 0.34% | 2.7% |
| 40 | 0.39 | 0.65 | 0.87% | 0.32% | 2.6% |
| 60 | 0.33 | 0.60 | 0.70% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.39 | -0.39 | -0.41 | -0.41 | -0.40 | -0.40 | -0.39 | -0.38 | -0.38 | -0.38 | -0.38 | -0.39 | -0.40 | -0.41 | -0.40 | -0.38 | -0.37 | -0.35 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.79 | -1.20 | -1.56 | -1.20 | -1.56 | -1.21 | -1.53 |
| 2013 | -0.26 | -0.03 | -0.42 | -0.03 | -0.42 | -0.03 | -0.37 |
| 2014 | -0.70 | 2.22 | 1.85 | 2.22 | 1.85 | 2.10 | 1.77 |
| 2015 | -0.55 | 0.71 | 0.38 | 0.71 | 0.38 | 0.74 | 0.44 |
| 2016 | 0.24 | 1.42 | 1.11 | 1.42 | 1.11 | 1.35 | 1.08 |
| 2017 | -0.44 | -0.78 | -1.10 | -0.78 | -1.10 | -0.70 | -0.98 |
| 2018 | 0.49 | 2.38 | 2.10 | 2.38 | 2.10 | 2.48 | 2.23 |
| 2019 | -0.11 | 0.91 | 0.56 | 0.91 | 0.56 | 0.58 | 0.28 |
| 2020 | -0.12 | 1.55 | 1.29 | 1.55 | 1.29 | 1.41 | 1.17 |
| 2021 | -1.67 | 0.91 | 0.68 | 0.91 | 0.68 | 1.03 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: -91% of the gross P&L (32% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.88% against 2.17%).
- Against the market: long side 0.13% a year (Sharpe 0.08), short side 2.00% (Sharpe 0.66; positive = its names lagged the market); long share 6%. Raw: long 8.00%, short -5.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.43% | 0.83 | 0.41 |
| mid | 29% | 0.62% | 0.37 | 0.33 |
| high | 5% | 0.12% | 0.08 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.169% | -7.8% | 251 |
| PTC@2004-01-02 | PAR | -0.168% | -7.7% | 442 |
| APPY@2007-08-28 | RIOT | 0.140% | 6.4% | 439 |
| ERI@2014-09-22 | CZR | -0.129% | -5.9% | 1177 |
| FLR@2004-01-02 | FLR | -0.117% | -5.4% | 2517 |
| ANF@2004-01-02 | ANF | -0.113% | -5.2% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.113% | 5.2% | 525 |
| EOLS@2018-02-08 | EOLS | 0.111% | 5.1% | 274 |
| HIBB@2004-01-02 | HIBB | -0.107% | -4.9% | 2517 |
| NVCR@2015-10-02 | NVCR | -0.105% | -4.8% | 1113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00426 | 199.7% | -0.8508% | -3.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00977 | 64.9% | -0.6336% | -2.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00832 | -75.9% | 0.6311% | 2.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00743 | 76.2% | -0.5662% | -2.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00556 | 85.8% | -0.4771% | -2.2% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00702 | -64.1% | 0.4499% | 2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00480 | -92.8% | 0.4453% | 2.1% | yes |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.01002 | 42.4% | -0.4250% | -2.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00491 | -85.4% | 0.4188% | 1.9% | yes |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.00977 | -41.8% | 0.4080% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.30 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **14,268**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
