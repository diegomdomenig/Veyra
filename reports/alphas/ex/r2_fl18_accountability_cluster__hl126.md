# r2_fl18_accountability_cluster__hl126

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; half-life 126 sessions, cut at 504.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.18 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1205% / 19% / -322% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.90 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0049 / -2.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.31 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.04 |
| residual Sharpe after momentum and reversal | 0.18 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.08 |
| rank IC x 100 | -0.30 | 0.18 |
| IC t-stat | -1.90 | 1.80 |
| P&L t-stat, gross, unsmoothed | 0.31 | 0.11 |
| Sharpe, gross, best-net half-life | 0.11 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.16 |
| best-net half-life | 0 | 0 |
| style R² | 0.12 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **0.18** | -0.06 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.11 | 0.18 | -0.06 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.00 | -0.26 | 0.16 | -0.06 | -0.16 | -0.17 | 0.03 | -0.09 | 0.13 | 0.08 | 0.11 | 0.17 | 0.11 | -0.13 | 0.12 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.11 | -0.39% | 0.33% | 2.7% |
| 2 | -0.23 | 0.08 | -0.41% | 0.30% | 2.4% |
| 5 | -0.26 | 0.05 | -0.45% | 0.29% | 2.3% |
| 10 | -0.27 | 0.03 | -0.48% | 0.29% | 2.3% |
| 20 | -0.29 | 0.02 | -0.50% | 0.28% | 2.2% |
| 40 | -0.31 | 0.01 | -0.51% | 0.28% | 2.2% |
| 60 | -0.31 | 0.01 | -0.52% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.30 | -0.30 | -0.31 | -0.31 | -0.32 | -0.31 | -0.31 | -0.31 | -0.32 | -0.32 | -0.32 | -0.32 | -0.32 | -0.33 | -0.32 | -0.31 | -0.31 | -0.30 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.75 | -1.83 | -2.35 | -1.83 | -2.35 | -1.83 | -2.35 |
| 2013 | -0.14 | 0.52 | 0.03 | 0.52 | 0.03 | 0.52 | 0.03 |
| 2014 | -0.56 | -0.50 | -0.94 | -0.50 | -0.94 | -0.50 | -0.94 |
| 2015 | -0.51 | -0.14 | -0.51 | -0.14 | -0.51 | -0.14 | -0.51 |
| 2016 | 0.21 | 0.74 | 0.40 | 0.74 | 0.40 | 0.74 | 0.40 |
| 2017 | -0.27 | 0.06 | -0.31 | 0.06 | -0.31 | 0.06 | -0.31 |
| 2018 | 0.59 | 3.10 | 2.75 | 3.10 | 2.75 | 3.10 | 2.75 |
| 2019 | -0.12 | -0.14 | -0.49 | -0.14 | -0.49 | -0.14 | -0.49 |
| 2020 | -0.42 | -1.23 | -1.52 | -1.23 | -1.52 | -1.23 | -1.52 |
| 2021 | -1.01 | 0.33 | 0.10 | 0.33 | 0.10 | 0.33 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: -1205% of the gross P&L (19% of the absolute contributions); top 10 names: -322%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.17% against 0.19%).
- Against the market: long side 0.14% a year (Sharpe 0.11), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 81%. Raw: long 8.01%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.10% | 0.09 | 0.40 |
| mid | -54% | -0.10% | -0.09 | 0.34 |
| high | 101% | 0.19% | 0.19 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.114% | -60.2% | 2285 |
| NTRA@2015-07-02 | NTRA | -0.075% | -39.4% | 838 |
| BRKS@2004-01-02 | AZTA | -0.075% | -39.4% | 2517 |
| BE@2018-07-25 | BE | -0.071% | -37.2% | 547 |
| UCTT@2004-03-25 | UCTT | -0.070% | -37.0% | 1196 |
| OMI@2004-01-02 | OMI | -0.069% | -36.2% | 2367 |
| CWEI@2004-01-02 |  | -0.068% | -35.9% | 1340 |
| FATE@2013-10-01 | FATE | -0.068% | -35.7% | 775 |
| CYRX@2015-07-24 | CYRX | -0.065% | -34.1% | 588 |
| TEN@2004-01-02 | TEN | 0.063% | 32.9% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00161 | 281.1% | -0.4518% | -23.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00245 | 145.0% | -0.3546% | -18.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00167 | 199.7% | -0.3341% | -17.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00258 | 106.0% | -0.2739% | -14.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00189 | 134.8% | -0.2555% | -13.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00149 | 170.8% | -0.2547% | -13.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00301 | 81.4% | -0.2453% | -12.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00284 | 85.8% | -0.2436% | -12.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00254 | 95.2% | -0.2418% | -12.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00307 | -75.9% | 0.2328% | 12.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.33 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **13,106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
