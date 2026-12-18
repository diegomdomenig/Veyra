# r2_fl18_accountability_cluster__hl42

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; half-life 42 sessions, cut at 168.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -162% / 31% / -35% |
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -2.13 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0100 / -3.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 1.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.41 |
| residual Sharpe after momentum and reversal | 0.65 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.39 |
| rank IC x 100 | -0.39 | 0.06 |
| IC t-stat | -2.13 | 0.50 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.25 |
| Sharpe, gross, best-net half-life | 0.64 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.24 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.65** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.66 | 0.65 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.17 | 0.08 | -0.01 | -0.16 | 0.01 | 0.02 | -0.03 | 0.16 | 0.01 | 0.03 | 0.08 | 0.06 | -0.03 | 0.06 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.66 | 0.90% | 0.48% | 3.8% |
| 2 | 0.38 | 0.64 | 0.93% | 0.40% | 3.2% |
| 5 | 0.32 | 0.57 | 0.78% | 0.37% | 3.0% |
| 10 | 0.25 | 0.50 | 0.60% | 0.36% | 2.8% |
| 20 | 0.15 | 0.41 | 0.36% | 0.34% | 2.7% |
| 40 | 0.04 | 0.29 | 0.08% | 0.32% | 2.6% |
| 60 | -0.01 | 0.25 | -0.02% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.38 | -0.39 | -0.41 | -0.40 | -0.41 | -0.39 | -0.39 | -0.40 | -0.38 | -0.38 | -0.37 | -0.38 | -0.37 | -0.37 | -0.36 | -0.34 | -0.34 | -0.33 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.86 | -1.13 | -1.52 | -1.13 | -1.52 | -1.18 | -1.53 |
| 2013 | -0.39 | 0.51 | 0.11 | 0.51 | 0.11 | 0.50 | 0.13 |
| 2014 | -0.49 | 1.91 | 1.55 | 1.91 | 1.55 | 1.89 | 1.56 |
| 2015 | -0.50 | 0.35 | 0.02 | 0.35 | 0.02 | 0.37 | 0.08 |
| 2016 | -0.03 | 0.26 | -0.06 | 0.26 | -0.06 | 0.22 | -0.06 |
| 2017 | -0.38 | -0.23 | -0.53 | -0.23 | -0.53 | -0.27 | -0.54 |
| 2018 | 0.73 | 2.13 | 1.82 | 2.13 | 1.82 | 2.31 | 2.03 |
| 2019 | -0.18 | -0.27 | -0.62 | -0.27 | -0.62 | -0.41 | -0.70 |
| 2020 | -0.07 | 1.03 | 0.78 | 1.03 | 0.78 | 0.87 | 0.64 |
| 2021 | -1.71 | 1.35 | 1.13 | 1.35 | 1.13 | 1.42 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: -162% of the gross P&L (31% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.38% against 1.63%).
- Against the market: long side 0.14% a year (Sharpe 0.09), short side 1.46% (Sharpe 0.47; positive = its names lagged the market); long share 9%. Raw: long 8.01%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.07% | 0.64 | 0.40 |
| mid | 39% | 0.64% | 0.39 | 0.33 |
| high | -5% | -0.08% | -0.06 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.179% | -11.0% | 251 |
| BE@2018-07-25 | BE | -0.161% | -9.9% | 547 |
| ADPT@2014-06-25 | ADPT | 0.144% | 8.9% | 442 |
| APPY@2007-08-28 | RIOT | 0.144% | 8.9% | 439 |
| ANF@2004-01-02 | ANF | -0.138% | -8.5% | 2517 |
| PTC@2004-01-02 | PAR | -0.135% | -8.3% | 442 |
| CWEI@2004-01-02 |  | -0.133% | -8.2% | 1340 |
| IRTC@2016-10-20 | IRTC | 0.131% | 8.0% | 1048 |
| NVAX@2004-01-02 | NVAX | -0.130% | -8.0% | 985 |
| ERI@2014-09-22 | CZR | -0.114% | -7.0% | 1177 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00414 | 199.7% | -0.8276% | -5.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01013 | 64.9% | -0.6573% | -4.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00784 | -75.9% | 0.5948% | 3.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00652 | 76.2% | -0.4965% | -3.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00577 | 85.8% | -0.4949% | -3.0% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00815 | 59.9% | -0.4883% | -3.0% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | -0.00956 | 46.2% | -0.4414% | -2.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00457 | -92.8% | 0.4237% | 2.6% | yes |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00650 | -64.1% | 0.4167% | 2.6% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00968 | 42.4% | -0.4107% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.31 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **13,148**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
