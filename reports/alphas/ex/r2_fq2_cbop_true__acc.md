# r2_fq2_cbop_true__acc

The working-capital correction alone: (-d receivables - d inventory + d payables + d deferred revenue) / assets a year earlier (low accruals).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.00 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 745% / 12% / 187% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.81 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.21 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.07 | 0.15 |
| residual Sharpe after momentum and reversal | 0.21 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | -0.00 | 0.11 |
| rank IC x 100 | -0.12 | -0.07 |
| IC t-stat | -1.81 | -0.86 |
| P&L t-stat, gross, unsmoothed | 0.21 | 0.43 |
| Sharpe, gross, best-net half-life | 0.07 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.26 |
| best-net half-life | 0 | 0 |
| style R² | 0.18 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.07 | **0.21** | -0.06 | -0.03 | 0.04 |
| unsmoothed (h0) | 0.07 | 0.21 | -0.06 | -0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.06 | -0.00 | -0.03 | -0.04 | -0.04 | -0.18 | 0.08 | -0.30 | -0.03 | 0.16 | 0.14 | -0.01 | 0.08 | -0.28 | 0.18 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.07 | -0.56% | 0.42% | 3.3% |
| 2 | -0.46 | -0.05 | -0.68% | 0.36% | 2.9% |
| 5 | -0.54 | -0.13 | -0.79% | 0.34% | 2.7% |
| 10 | -0.60 | -0.21 | -0.88% | 0.33% | 2.6% |
| 20 | -0.62 | -0.24 | -0.92% | 0.31% | 2.5% |
| 40 | -0.58 | -0.22 | -0.89% | 0.30% | 2.4% |
| 60 | -0.53 | -0.18 | -0.82% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.16 | -0.18 | -0.17 | -0.18 | -0.18 | -0.19 | -0.19 | -0.20 | -0.20 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.20 | -0.21 | -0.22 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 2.13 | 1.59 | 2.13 | 1.59 | 2.13 | 1.59 |
| 2013 | -0.10 | -0.11 | -0.66 | -0.11 | -0.66 | -0.11 | -0.66 |
| 2014 | 0.01 | 0.19 | -0.34 | 0.19 | -0.34 | 0.19 | -0.34 |
| 2015 | -0.08 | -0.01 | -0.47 | -0.01 | -0.47 | -0.01 | -0.47 |
| 2016 | 0.04 | 1.39 | 0.97 | 1.39 | 0.97 | 1.39 | 0.97 |
| 2017 | -0.14 | 0.04 | -0.47 | 0.04 | -0.47 | 0.04 | -0.47 |
| 2018 | 0.02 | -0.16 | -0.61 | -0.16 | -0.61 | -0.16 | -0.61 |
| 2019 | -0.68 | -0.69 | -1.19 | -0.69 | -1.19 | -0.69 | -1.19 |
| 2020 | -0.50 | -1.83 | -2.25 | -1.83 | -2.25 | -1.83 | -2.25 |
| 2021 | -0.04 | 0.37 | 0.01 | 0.37 | 0.01 | 0.37 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.07

- Top 1% of name-days: 745% of the gross P&L (12% of the absolute contributions); top 10 names: 187%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.01% against 0.10%).
- Against the market: long side 0.49% a year (Sharpe 0.32), short side -0.38% (Sharpe -0.23; positive = its names lagged the market); long share 444%. Raw: long 8.35%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -152% | -0.16% | -0.17 | 0.34 |
| mid | 338% | 0.35% | 0.40 | 0.34 |
| high | -85% | -0.09% | -0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.056% | 53.5% | 2456 |
| PBYI@2012-10-19 | PBYI | 0.052% | 49.9% | 1951 |
| TSRO@2012-06-28 |  | 0.051% | 48.5% | 1407 |
| CVNA@2017-04-28 | CVNA | -0.047% | -45.2% | 903 |
| W@2014-10-02 | W | 0.044% | 42.3% | 1574 |
| TTD@2016-09-21 | TTD | -0.042% | -39.7% | 1070 |
| ESI@2004-01-02 | ESI | 0.041% | 39.0% | 691 |
| TASR@2004-01-02 | AXON | 0.040% | 38.4% | 2266 |
| EXAS@2004-01-02 | EXAS | -0.038% | -35.8% | 2469 |
| NTLA@2016-05-06 | NTLA | 0.037% | 35.8% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00155 | 295.4% | 0.4582% | 43.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00149 | 199.7% | 0.2974% | 28.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00155 | 151.2% | 0.2342% | 22.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00115 | 145.0% | -0.1664% | -15.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00127 | 130.4% | -0.1660% | -15.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00166 | -92.8% | -0.1538% | -14.7% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00124 | 120.1% | 0.1491% | 14.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00157 | 87.7% | 0.1375% | 13.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00141 | 92.8% | 0.1310% | 12.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00076 | 170.8% | -0.1293% | -12.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | 0.03 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **4,734**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
