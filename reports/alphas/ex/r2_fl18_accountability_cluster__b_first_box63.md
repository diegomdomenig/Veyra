# r2_fl18_accountability_cluster__b_first_box63

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only pairs where the 5.02 came strictly before the warning; held flat for 63 sessions.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.79 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.76 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 48% / -4% |
| rank IC (1 session ahead), mean | -0.0044 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -2.20 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0068 / -1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 2.51% |
| daily turnover | 5.4% |
| cost-model cost a year | 3.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / 3.64% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.62 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.73 | 0.58 |
| residual Sharpe after momentum and reversal | 0.79 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.64 |
| rank IC x 100 | -0.44 | 0.09 |
| IC t-stat | -2.20 | 0.62 |
| P&L t-stat, gross, unsmoothed | 2.43 | 1.86 |
| Sharpe, gross, best-net half-life | 0.76 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.48 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.76 | **0.79** | 0.06 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.73 | 0.76 | 0.05 | -0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.05 | -0.11 | 0.08 | -0.02 | -0.08 | 0.04 | 0.07 | 0.03 | 0.13 | -0.03 | -0.01 | 0.01 | 0.06 | 0.01 | 0.04 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.47 | 0.73 | 2.16% | 0.93% | 7.4% |
| 2 | 0.56 | 0.76 | 2.51% | 0.68% | 5.4% |
| 5 | 0.55 | 0.75 | 2.43% | 0.59% | 4.7% |
| 10 | 0.52 | 0.70 | 2.18% | 0.53% | 4.2% |
| 20 | 0.48 | 0.67 | 1.88% | 0.46% | 3.7% |
| 40 | 0.40 | 0.59 | 1.38% | 0.40% | 3.2% |
| 60 | 0.33 | 0.53 | 1.07% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.44 | -0.42 | -0.41 | -0.43 | -0.42 | -0.42 | -0.37 | -0.38 | -0.38 | -0.37 | -0.38 | -0.39 | -0.44 | -0.45 | -0.43 | -0.41 | -0.38 | -0.39 | -0.36 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.60 | -0.41 | -0.70 | -0.41 | -0.78 | -0.41 | -0.70 |
| 2013 | -0.79 | 1.04 | 0.73 | 0.97 | 0.58 | 1.04 | 0.73 |
| 2014 | -0.50 | 1.34 | 1.03 | 1.24 | 0.85 | 1.34 | 1.03 |
| 2015 | -0.19 | 1.71 | 1.46 | 1.56 | 1.24 | 1.71 | 1.46 |
| 2016 | 0.02 | 0.95 | 0.72 | 0.83 | 0.56 | 0.95 | 0.72 |
| 2017 | -0.60 | -0.47 | -0.68 | -0.39 | -0.65 | -0.47 | -0.68 |
| 2018 | 0.44 | 0.79 | 0.61 | 0.63 | 0.41 | 0.79 | 0.61 |
| 2019 | -0.14 | 1.64 | 1.42 | 1.69 | 1.41 | 1.64 | 1.42 |
| 2020 | -0.97 | 0.82 | 0.66 | 0.85 | 0.66 | 0.82 | 0.66 |
| 2021 | -1.06 | 0.71 | 0.55 | 0.72 | 0.53 | 0.71 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.76

- Top 1% of name-days: -52% of the gross P&L (48% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 3.29% against 3.44%).
- Against the market: long side -0.23% a year (Sharpe -0.11), short side 3.64% (Sharpe 0.71; positive = its names lagged the market); long share -7%. Raw: long 7.64%, short -4.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.93% | 0.62 | 0.40 |
| mid | 39% | 1.34% | 0.49 | 0.32 |
| high | 5% | 0.16% | 0.06 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.626% | -18.2% | 251 |
| MWK@2019-06-12 | ATER | 0.437% | 12.7% | 169 |
| NVAX@2004-01-02 | NVAX | -0.367% | -10.7% | 985 |
| PUMP@2017-03-17 | PUMP | 0.360% | 10.5% | 525 |
| APPY@2007-08-28 | RIOT | 0.313% | 9.1% | 439 |
| NTN@2004-01-02 | BTX | 0.255% | 7.4% | 127 |
| GVA@2004-01-02 | GVA | -0.243% | -7.1% | 2517 |
| PTC@2004-01-02 | PAR | -0.236% | -6.9% | 442 |
| FLR@2004-01-02 | FLR | -0.235% | -6.8% | 2517 |
| HI@2008-04-01 | HI | 0.219% | 6.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.02555 | 64.9% | -1.6574% | -4.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.02116 | 76.2% | -1.6116% | -4.7% |  |
| 2018-02-16 | APPY@2007-08-28 | RIOT | -0.04695 | -33.4% | 1.5669% | 4.6% |  |
| 2017-03-01 | IPXL@2004-01-02 | IPXL | -0.04316 | -34.7% | 1.4993% | 4.4% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.03454 | -41.2% | 1.4216% | 4.1% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.01795 | -75.9% | 1.3625% | 4.0% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.03007 | 45.2% | -1.3596% | -4.0% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.03077 | -41.8% | 1.2850% | 3.7% |  |
| 2018-02-02 | ACET@2004-01-02 | ACET | -0.04205 | -27.4% | 1.1525% | 3.4% |  |
| 2018-09-13 | PI@2016-07-21 | PI | -0.03417 | 33.2% | -1.1335% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: -55% of the gross P&L (49% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 3.18% against 3.34%).
- Against the market: long side -0.29% a year (Sharpe -0.13), short side 3.61% (Sharpe 0.69; positive = its names lagged the market); long share -9%. Raw: long 7.58%, short -4.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.93% | 0.61 | 0.40 |
| mid | 40% | 1.33% | 0.47 | 0.32 |
| high | 2% | 0.08% | 0.03 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.722% | -21.6% | 251 |
| MWK@2019-06-12 | ATER | 0.459% | 13.7% | 169 |
| NVAX@2004-01-02 | NVAX | -0.406% | -12.1% | 985 |
| PUMP@2017-03-17 | PUMP | 0.384% | 11.5% | 525 |
| GVA@2004-01-02 | GVA | -0.264% | -7.9% | 2517 |
| APPY@2007-08-28 | RIOT | 0.247% | 7.4% | 439 |
| PTC@2004-01-02 | PAR | -0.244% | -7.3% | 442 |
| NTN@2004-01-02 | BTX | 0.234% | 7.0% | 127 |
| HI@2008-04-01 | HI | 0.218% | 6.5% | 2517 |
| FLR@2004-01-02 | FLR | -0.210% | -6.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.02365 | -75.9% | 1.7947% | 5.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.02553 | 64.9% | -1.6563% | -5.0% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.02154 | 76.2% | -1.6406% | -4.9% |  |
| 2018-02-16 | APPY@2007-08-28 | RIOT | -0.04698 | -33.4% | 1.5677% | 4.7% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.03337 | -41.2% | 1.3733% | 4.1% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.03015 | 45.2% | -1.3632% | -4.1% |  |
| 2017-03-01 | IPXL@2004-01-02 | IPXL | -0.03913 | -34.7% | 1.3593% | 4.1% |  |
| 2018-02-02 | ACET@2004-01-02 | ACET | -0.04207 | -27.4% | 1.1530% | 3.5% |  |
| 2018-09-13 | PI@2016-07-21 | PI | -0.03424 | 33.2% | -1.1360% | -3.4% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.02714 | -41.8% | 1.1336% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.27 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **14,198**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
