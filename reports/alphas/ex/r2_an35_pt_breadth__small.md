# r2_an35_pt_breadth__small

As main, ranks 1,001-2,000 only.

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 15% / -15% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 55% |
| event IC (scored names only), mean / t-stat | 0.0088 / 3.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 1.22% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / 0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.55 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.49 |
| residual Sharpe after momentum and reversal | 0.41 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.55 |
| rank IC x 100 | 0.13 | 0.21 |
| IC t-stat | 1.97 | 2.52 |
| P&L t-stat, gross, unsmoothed | 1.68 | 1.56 |
| Sharpe, gross, best-net half-life | 0.50 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.41** | 0.45 | -0.04 | 0.26 |
| unsmoothed (h0) | 0.51 | 0.41 | 0.45 | -0.04 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.11 | -0.01 | 0.02 | -0.06 | 0.71 | -0.05 | 0.24 | 0.21 | -0.26 | -0.25 | -0.18 | -0.19 | 0.18 | 0.56 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.51 | 0.05% | 1.75% | 13.9% |
| 2 | 0.02 | 0.37 | 0.07% | 1.15% | 9.1% |
| 5 | 0.00 | 0.30 | 0.02% | 0.92% | 7.3% |
| 10 | 0.01 | 0.27 | 0.02% | 0.76% | 6.1% |
| 20 | 0.10 | 0.32 | 0.37% | 0.62% | 4.9% |
| 40 | 0.23 | 0.43 | 0.90% | 0.51% | 4.1% |
| 60 | 0.31 | 0.50 | 1.22% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.17 | 0.18 | 0.15 | 0.15 | 0.15 | 0.14 | 0.15 | 0.12 | 0.14 | 0.15 | 0.15 | 0.11 | 0.13 | 0.12 | 0.10 | 0.14 | 0.14 | 0.10 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | -0.00 | -0.61 | -0.00 | -0.61 | 0.13 | -0.07 |
| 2013 | 0.37 | 2.48 | 1.72 | 2.48 | 1.72 | 2.45 | 2.17 |
| 2014 | 0.17 | 0.69 | 0.07 | 0.69 | 0.07 | 1.16 | 0.88 |
| 2015 | 0.19 | 0.92 | 0.37 | 0.92 | 0.37 | -0.28 | -0.52 |
| 2016 | -0.37 | -0.44 | -0.96 | -0.44 | -0.96 | -0.68 | -0.91 |
| 2017 | -0.01 | 0.78 | 0.38 | 0.78 | 0.38 | 0.23 | 0.05 |
| 2018 | -0.12 | 0.96 | 0.40 | 0.96 | 0.40 | 0.93 | 0.75 |
| 2019 | 0.02 | -0.52 | -0.98 | -0.52 | -0.98 | -1.13 | -1.32 |
| 2020 | 0.33 | -0.14 | -0.53 | -0.14 | -0.53 | 0.40 | 0.27 |
| 2021 | 0.60 | 1.45 | 0.96 | 1.45 | 0.96 | 2.44 | 2.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 7% of the gross P&L (15% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.88% against 2.05%).
- Against the market: long side 2.24% a year (Sharpe 0.65), short side -0.19% (Sharpe -0.05; positive = its names lagged the market); long share 109%. Raw: long 10.12%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 1.37% | 0.63 | 0.43 |
| mid | 17% | 0.35% | 0.13 | 0.48 |
| high | 17% | 0.34% | 0.20 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | -0.254% | -12.4% | 481 |
| MNK@2013-07-01 | MNK | 0.195% | 9.5% | 405 |
| BCRX@2004-01-02 | BCRX | -0.157% | -7.7% | 700 |
| AXON@2015-06-11 | AXON | 0.157% | 7.6% | 145 |
| WLL@2004-01-02 | WLL | 0.143% | 7.0% | 829 |
| RH@2012-11-02 | RH | 0.138% | 6.7% | 1030 |
| CWEI@2004-01-02 | CWEI | -0.134% | -6.5% | 844 |
| HTI@2004-11-01 | HALO | -0.134% | -6.5% | 1170 |
| NLNK@2011-11-11 | NLNK | -0.131% | -6.4% | 429 |
| TDSC@2004-01-02 | DDD | -0.130% | -6.3% | 1332 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.03495 | 52.5% | -1.8352% | -8.9% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.04677 | -35.5% | 1.6605% | 8.1% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.03714 | -34.1% | -1.2656% | -6.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00873 | 140.1% | 1.2227% | 6.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01366 | 73.9% | 1.0092% | 4.9% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.03966 | 22.9% | -0.9066% | -4.4% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.03776 | 20.8% | 0.7850% | 3.8% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.01335 | -57.4% | 0.7666% | 3.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00796 | -92.8% | 0.7383% | 3.6% | yes |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.01035 | -68.8% | 0.7120% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.18 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **92,619**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
