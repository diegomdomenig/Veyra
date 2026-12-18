# r2_fl18_accountability_cluster__am5

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; the catalogue's +-5-session annual-meeting window, so each 5.02 is used 5 sessions after it is known; half-life 63 sessions, cut at 252.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -491% / 27% / -118% |
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.62 |
| IC t-stat (Newey-West, 10 lags) | -2.10 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0068 / -2.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.15 |
| residual Sharpe after momentum and reversal | 0.31 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.14 |
| rank IC x 100 | -0.39 | 0.10 |
| IC t-stat | -2.10 | 0.86 |
| P&L t-stat, gross, unsmoothed | 0.82 | 0.45 |
| Sharpe, gross, best-net half-life | 0.25 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.03 |
| best-net half-life | 2 | 2 |
| style R² | 0.08 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.31** | -0.03 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.26 | 0.31 | -0.03 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | -0.22 | 0.13 | -0.04 | -0.16 | -0.09 | 0.04 | -0.06 | 0.14 | 0.02 | 0.05 | 0.11 | 0.08 | -0.07 | 0.08 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.26 | -0.09% | 0.41% | 3.2% |
| 2 | -0.03 | 0.25 | -0.06% | 0.35% | 2.8% |
| 5 | -0.05 | 0.22 | -0.11% | 0.34% | 2.7% |
| 10 | -0.08 | 0.19 | -0.18% | 0.33% | 2.6% |
| 20 | -0.12 | 0.15 | -0.25% | 0.31% | 2.5% |
| 40 | -0.15 | 0.12 | -0.31% | 0.31% | 2.4% |
| 60 | -0.15 | 0.12 | -0.31% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.37 | -0.36 | -0.37 | -0.37 | -0.38 | -0.36 | -0.35 | -0.34 | -0.32 | -0.34 | -0.34 | -0.34 | -0.34 | -0.35 | -0.34 | -0.33 | -0.34 | -0.33 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.69 | -1.15 | -1.56 | -1.15 | -1.56 | -1.20 | -1.58 |
| 2013 | 0.06 | 0.80 | 0.39 | 0.80 | 0.39 | 0.64 | 0.26 |
| 2014 | -0.62 | 1.39 | 0.97 | 1.39 | 0.97 | 1.39 | 1.01 |
| 2015 | -0.47 | 0.11 | -0.22 | 0.11 | -0.22 | 0.08 | -0.22 |
| 2016 | 0.13 | 0.64 | 0.31 | 0.64 | 0.31 | 0.68 | 0.38 |
| 2017 | -0.59 | -1.04 | -1.39 | -1.04 | -1.39 | -0.91 | -1.23 |
| 2018 | 0.44 | 2.61 | 2.29 | 2.61 | 2.29 | 2.57 | 2.27 |
| 2019 | -0.08 | -0.83 | -1.15 | -0.83 | -1.15 | -0.91 | -1.20 |
| 2020 | -0.43 | -0.57 | -0.84 | -0.57 | -0.84 | -0.57 | -0.83 |
| 2021 | -1.61 | 0.78 | 0.55 | 0.78 | 0.55 | 0.80 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: -491% of the gross P&L (27% of the absolute contributions); top 10 names: -118%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.38% against 0.57%).
- Against the market: long side 0.12% a year (Sharpe 0.07), short side 0.43% (Sharpe 0.15; positive = its names lagged the market); long share 22%. Raw: long 7.99%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.42% | 0.29 | 0.40 |
| mid | 24% | 0.14% | 0.10 | 0.34 |
| high | 2% | 0.01% | 0.01 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTC@2004-01-02 | PAR | -0.122% | -21.7% | 442 |
| BE@2018-07-25 | BE | -0.120% | -21.2% | 547 |
| HIBB@2004-01-02 | HIBB | -0.114% | -20.1% | 2517 |
| ERI@2014-09-22 | CZR | -0.111% | -19.5% | 1177 |
| ADPT@2014-06-25 | ADPT | 0.110% | 19.4% | 442 |
| MARA@2014-07-28 | MARA | -0.108% | -19.2% | 251 |
| NVAX@2004-01-02 | NVAX | -0.102% | -18.1% | 985 |
| CWEI@2004-01-02 |  | -0.096% | -17.0% | 1340 |
| ANF@2004-01-02 | ANF | -0.093% | -16.4% | 2517 |
| TEN@2004-01-02 | TEN | 0.091% | 16.1% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00274 | 199.7% | -0.5477% | -9.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00305 | 170.8% | -0.5202% | -9.2% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00619 | -75.9% | 0.4701% | 8.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00626 | 64.9% | -0.4064% | -7.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00465 | 85.8% | -0.3987% | -7.1% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00478 | 81.6% | -0.3900% | -6.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00482 | 76.2% | -0.3672% | -6.5% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00542 | 59.9% | -0.3248% | -5.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00348 | -92.8% | 0.3228% | 5.7% | yes |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00404 | 74.6% | -0.3015% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.33 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **12,994**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
