# r2_fl18_accountability_cluster__b_first_small

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only pairs where the 5.02 came strictly before the warning; half-life 42 sessions, cut at 168; the less liquid half only (63-session dollar-volume rank through t-1; names outside at 0).

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -65% / 33% / 1% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -2.07 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0028 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.87 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 2.21% |
| daily turnover | 5.4% |
| cost-model cost a year | 4.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 2.81% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.70 |
| residual Sharpe after momentum and reversal | 0.91 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.59 |
| rank IC x 100 | -0.34 | -0.18 |
| IC t-stat | -2.07 | -1.18 |
| P&L t-stat, gross, unsmoothed | 2.87 | 2.22 |
| Sharpe, gross, best-net half-life | 0.87 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.50 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.91** | -0.01 | -0.05 | 0.00 |
| unsmoothed (h0) | 0.87 | 0.91 | -0.01 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | -0.06 | 0.04 | -0.01 | -0.03 | -0.01 | 0.05 | -0.01 | 0.06 | 0.03 | -0.01 | 0.02 | -0.01 | 0.00 | 0.01 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.61 | 0.87 | 2.21% | 0.68% | 5.4% |
| 2 | 0.59 | 0.80 | 2.09% | 0.52% | 4.1% |
| 5 | 0.53 | 0.74 | 1.87% | 0.46% | 3.7% |
| 10 | 0.48 | 0.68 | 1.66% | 0.43% | 3.4% |
| 20 | 0.43 | 0.62 | 1.41% | 0.39% | 3.1% |
| 40 | 0.29 | 0.49 | 0.91% | 0.36% | 2.9% |
| 60 | 0.20 | 0.40 | 0.57% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.33 | -0.33 | -0.35 | -0.35 | -0.36 | -0.35 | -0.34 | -0.33 | -0.33 | -0.34 | -0.33 | -0.35 | -0.33 | -0.32 | -0.33 | -0.32 | -0.33 | -0.32 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.73 | -1.70 | -2.00 | -1.70 | -2.00 | -1.70 | -2.00 |
| 2013 | 0.14 | 2.99 | 2.67 | 2.99 | 2.67 | 2.99 | 2.67 |
| 2014 | -0.70 | 1.60 | 1.22 | 1.60 | 1.22 | 1.60 | 1.22 |
| 2015 | -0.17 | 1.42 | 1.16 | 1.42 | 1.16 | 1.42 | 1.16 |
| 2016 | 0.38 | 0.42 | 0.12 | 0.42 | 0.12 | 0.42 | 0.12 |
| 2017 | -0.76 | 0.05 | -0.21 | 0.05 | -0.21 | 0.05 | -0.21 |
| 2018 | 0.23 | 1.19 | 0.96 | 1.19 | 0.96 | 1.19 | 0.96 |
| 2019 | -0.36 | 0.85 | 0.57 | 0.85 | 0.57 | 0.85 | 0.57 |
| 2020 | -0.68 | 1.29 | 1.09 | 1.29 | 1.09 | 1.29 | 1.09 |
| 2021 | -0.72 | 0.91 | 0.68 | 0.91 | 0.68 | 0.91 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: -65% of the gross P&L (33% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.58% against 3.15%).
- Against the market: long side 0.32% a year (Sharpe 0.11), short side 2.81% (Sharpe 0.64; positive = its names lagged the market); long share 10%. Raw: long 8.19%, short -5.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 2.90% | 0.92 | 0.70 |
| mid | 8% | 0.24% | 0.11 | 0.30 |
| high | 0% | 0.00% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTC@2004-01-02 | PAR | -0.314% | -10.0% | 441 |
| EOLS@2018-02-08 | EOLS | 0.268% | 8.5% | 272 |
| PUMP@2017-03-17 | PUMP | 0.241% | 7.7% | 457 |
| VRA@2010-10-21 | VRA | 0.216% | 6.9% | 1840 |
| NSTG@2013-06-26 | NSTG | -0.203% | -6.4% | 635 |
| MTSC@2004-01-02 |  | 0.200% | 6.4% | 2348 |
| SUPN@2012-05-01 | SUPN | -0.197% | -6.3% | 1482 |
| ACET@2004-01-02 | ACET | 0.172% | 5.5% | 584 |
| RRGB@2004-01-02 | RRGB | -0.169% | -5.4% | 2513 |
| DY@2004-01-02 | DY | -0.169% | -5.4% | 1648 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.01609 | -75.9% | 1.2212% | 3.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.01254 | -85.4% | 1.0704% | 3.4% | yes |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.01592 | -64.1% | 1.0197% | 3.2% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.02081 | -41.8% | 0.8692% | 2.8% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.02086 | 39.7% | -0.8288% | -2.6% |  |
| 2018-02-02 | ACET@2004-01-02 | ACET | -0.02900 | -27.4% | 0.7948% | 2.5% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01640 | 45.2% | -0.7414% | -2.4% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.01562 | 47.2% | -0.7375% | -2.3% |  |
| 2017-12-06 | OSIS@2004-01-02 | OSIS | -0.02476 | -29.2% | 0.7231% | 2.3% |  |
| 2020-03-16 | PUMP@2017-03-17 | PUMP | -0.02113 | -33.5% | 0.7080% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.15 | 1.36 |

## Trials

Trials in this window, every evaluation counted: **14,338**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
