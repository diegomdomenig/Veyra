# r2_fl18_accountability_cluster__z

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; half-life 63 sessions, cut at 252; z-transformed, so the decay and the weights size the shorts.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -139% / 31% / -52% |
| rank IC (1 session ahead), mean | -0.0043 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.46 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0049 / 2.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.00% / 1.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.40 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.62 | 0.39 |
| residual Sharpe after momentum and reversal | 0.62 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.40 |
| rank IC x 100 | -0.43 | -0.00 |
| IC t-stat | -2.46 | -0.03 |
| P&L t-stat, gross, unsmoothed | 1.96 | 1.19 |
| Sharpe, gross, best-net half-life | 0.62 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.24 |
| best-net half-life | 2 | 2 |
| style R² | 0.07 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.62** | 0.04 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.62 | 0.62 | 0.04 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | -0.18 | 0.10 | -0.02 | -0.17 | 0.05 | 0.03 | -0.01 | 0.16 | -0.02 | 0.01 | 0.05 | 0.04 | -0.02 | 0.07 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.62 | 0.86% | 0.47% | 3.7% |
| 2 | 0.36 | 0.62 | 0.92% | 0.39% | 3.1% |
| 5 | 0.33 | 0.58 | 0.83% | 0.36% | 2.9% |
| 10 | 0.30 | 0.54 | 0.73% | 0.35% | 2.8% |
| 20 | 0.25 | 0.49 | 0.58% | 0.33% | 2.6% |
| 40 | 0.17 | 0.42 | 0.38% | 0.32% | 2.5% |
| 60 | 0.13 | 0.38 | 0.29% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.43 | -0.43 | -0.44 | -0.45 | -0.45 | -0.45 | -0.43 | -0.42 | -0.42 | -0.40 | -0.41 | -0.41 | -0.41 | -0.41 | -0.40 | -0.40 | -0.38 | -0.38 | -0.37 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.78 | -1.07 | -1.46 | -1.07 | -1.46 | -1.01 | -1.35 |
| 2013 | -0.22 | 1.38 | 1.00 | 1.38 | 1.00 | 1.33 | 1.00 |
| 2014 | -0.64 | 1.47 | 1.06 | 1.47 | 1.06 | 1.45 | 1.09 |
| 2015 | -0.47 | 1.01 | 0.68 | 1.01 | 0.68 | 1.05 | 0.75 |
| 2016 | -0.03 | 0.37 | 0.08 | 0.37 | 0.08 | 0.44 | 0.19 |
| 2017 | -0.53 | -0.82 | -1.12 | -0.82 | -1.12 | -0.85 | -1.12 |
| 2018 | 0.55 | 1.73 | 1.41 | 1.73 | 1.41 | 1.76 | 1.47 |
| 2019 | -0.22 | -0.11 | -0.43 | -0.11 | -0.43 | -0.25 | -0.54 |
| 2020 | -0.42 | 0.76 | 0.52 | 0.76 | 0.52 | 0.73 | 0.51 |
| 2021 | -1.57 | 1.25 | 1.05 | 1.25 | 1.05 | 1.27 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: -139% of the gross P&L (31% of the absolute contributions); top 10 names: -52%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.36% against 1.58%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 1.56% (Sharpe 0.49; positive = its names lagged the market); long share -0%. Raw: long 7.86%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.81% | 0.48 | 0.41 |
| mid | 49% | 0.77% | 0.47 | 0.33 |
| high | -1% | -0.01% | -0.01 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.196% | -12.5% | 251 |
| BE@2018-07-25 | BE | -0.159% | -10.1% | 547 |
| APPY@2007-08-28 | RIOT | 0.146% | 9.2% | 439 |
| NVAX@2004-01-02 | NVAX | -0.132% | -8.4% | 985 |
| ANF@2004-01-02 | ANF | -0.122% | -7.8% | 2517 |
| FD@2004-01-02 | M | -0.119% | -7.6% | 2496 |
| PTC@2004-01-02 | PAR | -0.117% | -7.4% | 442 |
| FLR@2004-01-02 | FLR | -0.114% | -7.2% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.111% | 7.0% | 525 |
| CSC@2004-01-02 |  | -0.110% | -7.0% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00355 | 199.7% | -0.7082% | -4.5% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01089 | 64.9% | -0.7063% | -4.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00884 | -75.9% | 0.6709% | 4.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00716 | 85.8% | -0.6148% | -3.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00733 | 76.2% | -0.5583% | -3.5% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.01118 | 42.4% | -0.4741% | -3.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00554 | -85.4% | 0.4728% | 3.0% | yes |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00792 | 58.3% | -0.4614% | -2.9% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.00984 | 45.2% | -0.4450% | -2.8% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.00953 | -41.2% | 0.3922% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.38 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **13,414**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
