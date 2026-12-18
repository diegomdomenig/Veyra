# r2_fl18_accountability_cluster__a_only_box

FL18 control: minus the accounting warnings alone (4.02, NT 10-K/10-Q, 10-Q/A, 4.01), weighted by distinct warning kinds in the 126 sessions to each, held flat for 126 sessions.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.63 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.57 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -113% / 29% / -32% |
| rank IC (1 session ahead), mean | -0.0050 |
| IC information ratio, annualised | -0.85 |
| IC t-stat (Newey-West, 10 lags) | -2.77 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0095 / -3.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / 1.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.52 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.61 | 0.45 |
| residual Sharpe after momentum and reversal | 0.63 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.50 |
| rank IC x 100 | -0.50 | -0.02 |
| IC t-stat | -2.77 | -0.20 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.45 |
| Sharpe, gross, best-net half-life | 0.66 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.34 |
| best-net half-life | 10 | 10 |
| style R² | 0.06 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.66 | **0.63** | 0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.61 | 0.58 | 0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | -0.15 | 0.04 | -0.00 | -0.14 | 0.00 | -0.03 | -0.07 | 0.13 | 0.01 | 0.04 | 0.07 | 0.10 | -0.03 | 0.06 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.61 | 0.69% | 0.54% | 4.3% |
| 2 | 0.36 | 0.64 | 0.85% | 0.44% | 3.5% |
| 5 | 0.38 | 0.65 | 0.89% | 0.40% | 3.2% |
| 10 | 0.39 | 0.66 | 0.90% | 0.38% | 3.0% |
| 20 | 0.38 | 0.65 | 0.84% | 0.35% | 2.8% |
| 40 | 0.33 | 0.60 | 0.68% | 0.33% | 2.6% |
| 60 | 0.30 | 0.58 | 0.59% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.50 | -0.51 | -0.53 | -0.53 | -0.52 | -0.49 | -0.50 | -0.50 | -0.50 | -0.51 | -0.51 | -0.51 | -0.52 | -0.51 | -0.52 | -0.50 | -0.47 | -0.45 | -0.46 | -0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.82 | -1.59 | -1.99 | -1.50 | -1.99 | -1.59 | -1.99 |
| 2013 | -0.25 | 0.10 | -0.29 | 0.25 | -0.24 | 0.10 | -0.29 |
| 2014 | -1.01 | 2.49 | 2.16 | 2.13 | 1.72 | 2.49 | 2.16 |
| 2015 | -0.70 | 0.48 | 0.15 | 0.81 | 0.41 | 0.48 | 0.15 |
| 2016 | 0.27 | 0.49 | 0.23 | 0.25 | -0.06 | 0.49 | 0.23 |
| 2017 | -0.23 | -0.36 | -0.65 | 0.06 | -0.28 | -0.36 | -0.65 |
| 2018 | 0.17 | 1.94 | 1.65 | 1.42 | 1.07 | 1.94 | 1.65 |
| 2019 | -0.07 | 0.43 | 0.12 | 1.01 | 0.62 | 0.43 | 0.12 |
| 2020 | -0.27 | 1.02 | 0.78 | 0.58 | 0.30 | 1.02 | 0.78 |
| 2021 | -2.05 | 0.90 | 0.72 | 0.80 | 0.57 | 0.90 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.66

- Top 1% of name-days: -113% of the gross P&L (29% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.26% against 1.53%).
- Against the market: long side -0.11% a year (Sharpe -0.07), short side 1.61% (Sharpe 0.57; positive = its names lagged the market); long share -7%. Raw: long 7.76%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 1.26% | 0.75 | 0.41 |
| mid | 27% | 0.41% | 0.28 | 0.33 |
| high | -9% | -0.14% | -0.11 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.149% | -9.7% | 547 |
| MARA@2014-07-28 | MARA | -0.144% | -9.4% | 251 |
| APPY@2007-08-28 | RIOT | 0.127% | 8.3% | 439 |
| FLR@2004-01-02 | FLR | -0.121% | -7.9% | 2517 |
| CWEI@2004-01-02 |  | -0.106% | -6.9% | 1340 |
| PUMP@2017-03-17 | PUMP | 0.102% | 6.7% | 525 |
| PTC@2004-01-02 | PAR | -0.102% | -6.6% | 442 |
| CVM@2004-01-02 | CVM | -0.097% | -6.4% | 588 |
| SOLR@2008-07-24 |  | 0.094% | 6.2% | 506 |
| HIBB@2004-01-02 | HIBB | -0.093% | -6.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00827 | 72.5% | -0.5999% | -3.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00804 | 64.9% | -0.5217% | -3.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00476 | -92.8% | 0.4414% | 2.9% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00510 | 85.8% | -0.4378% | -2.9% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00671 | -64.1% | 0.4299% | 2.8% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.00986 | -41.8% | 0.4118% | 2.7% |  |
| 2020-03-09 | APYw@2018-04-27 | APY | -0.00928 | -44.2% | 0.4098% | 2.7% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.00913 | 39.7% | -0.3629% | -2.4% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00582 | -62.3% | 0.3626% | 2.4% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.00799 | 45.2% | -0.3611% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: -138% of the gross P&L (31% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.21% against 1.48%).
- Against the market: long side -0.19% a year (Sharpe -0.12), short side 1.63% (Sharpe 0.56; positive = its names lagged the market); long share -13%. Raw: long 7.68%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 1.21% | 0.70 | 0.41 |
| mid | 33% | 0.49% | 0.32 | 0.33 |
| high | -15% | -0.22% | -0.18 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.146% | -9.9% | 547 |
| MARA@2014-07-28 | MARA | -0.143% | -9.7% | 251 |
| APPY@2007-08-28 | RIOT | 0.140% | 9.5% | 439 |
| ADPT@2014-06-25 | ADPT | 0.114% | 7.7% | 442 |
| CVM@2004-01-02 | CVM | -0.112% | -7.6% | 588 |
| FLR@2004-01-02 | FLR | -0.108% | -7.3% | 2517 |
| CWEI@2004-01-02 |  | -0.101% | -6.8% | 1340 |
| PTC@2004-01-02 | PAR | -0.100% | -6.8% | 442 |
| PUMP@2017-03-17 | PUMP | 0.099% | 6.7% | 525 |
| SUPN@2012-05-01 | SUPN | -0.092% | -6.2% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00863 | 72.5% | -0.6263% | -4.2% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00737 | -75.9% | 0.5591% | 3.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00853 | 64.9% | -0.5534% | -3.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00613 | 76.2% | -0.4673% | -3.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00476 | -92.8% | 0.4412% | 3.0% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00497 | 85.8% | -0.4265% | -2.9% |  |
| 2021-02-24 | SPAQ@2018-10-02 | FSR | -0.01005 | 38.6% | -0.3881% | -2.6% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.00858 | 45.2% | -0.3881% | -2.6% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00604 | -64.1% | 0.3868% | 2.6% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00606 | -62.3% | 0.3775% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.44 | -0.56 |

## Trials

Trials in this window, every evaluation counted: **13,876**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
