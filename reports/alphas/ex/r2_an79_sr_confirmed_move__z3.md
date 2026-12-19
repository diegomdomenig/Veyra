# r2_an79_sr_confirmed_move__z3

As main with the shock threshold |z[d]| >= 3.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.36 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.56 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 19% / -0% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.51 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / -0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.58 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | -0.10 |
| residual Sharpe after momentum and reversal | 0.36 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.61 |
| rank IC x 100 | 0.08 | 0.11 |
| IC t-stat | 1.51 | 1.87 |
| P&L t-stat, gross, unsmoothed | 0.12 | -0.33 |
| Sharpe, gross, best-net half-life | 0.53 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.56 | **0.36** | 0.17 | 0.06 | 0.16 |
| unsmoothed (h0) | 0.04 | -0.23 | 0.23 | 0.19 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.01 | 0.13 | -0.03 | -0.02 | 0.02 | 0.38 | -0.11 | 0.23 | 0.04 | -0.20 | -0.14 | -0.08 | -0.09 | 0.19 | 0.19 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 0.04 | -3.40% | 3.28% | 26.1% |
| 2 | -0.77 | -0.12 | -2.72% | 2.05% | 16.3% |
| 5 | -0.52 | 0.03 | -1.62% | 1.46% | 11.6% |
| 10 | -0.24 | 0.25 | -0.63% | 1.04% | 8.2% |
| 20 | 0.05 | 0.47 | 0.11% | 0.72% | 5.7% |
| 40 | 0.19 | 0.56 | 0.38% | 0.52% | 4.1% |
| 60 | 0.19 | 0.53 | 0.37% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.07 | 0.09 | 0.08 | 0.10 | 0.09 | 0.10 | 0.15 | 0.10 | 0.10 | 0.08 | 0.09 | 0.11 | 0.15 | 0.11 | 0.10 | 0.08 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.51 | 0.17 | -0.84 | -1.86 | 0.56 | 0.25 |
| 2013 | 0.07 | 1.13 | 0.63 | -0.10 | -1.19 | 1.01 | 0.56 |
| 2014 | -0.00 | 0.53 | 0.12 | -0.34 | -1.37 | 0.54 | 0.14 |
| 2015 | -0.20 | 0.39 | -0.05 | -0.79 | -1.90 | 0.26 | -0.15 |
| 2016 | 0.16 | 0.16 | -0.22 | 0.68 | -0.21 | 0.11 | -0.25 |
| 2017 | -0.07 | 0.78 | 0.31 | -0.16 | -1.32 | 0.97 | 0.51 |
| 2018 | 0.13 | 1.69 | 1.28 | -0.77 | -1.84 | 1.55 | 1.17 |
| 2019 | 0.13 | -0.61 | -0.93 | 0.10 | -0.89 | -0.71 | -1.01 |
| 2020 | 0.09 | 0.78 | 0.41 | 0.54 | -0.09 | 0.77 | 0.40 |
| 2021 | 0.55 | 0.68 | 0.41 | 1.10 | 0.34 | 0.74 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.56

- Top 1% of name-days: -15% of the gross P&L (19% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.12% against 1.15%).
- Against the market: long side 1.08% a year (Sharpe 0.54), short side 0.06% (Sharpe 0.04; positive = its names lagged the market); long share 94%. Raw: long 8.95%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.04 | 0.15 |
| mid | 44% | 0.51% | 0.43 | 0.33 |
| high | 53% | 0.62% | 0.41 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.129% | -11.2% | 2323 |
| SOLR@2008-07-24 |  | 0.105% | 9.1% | 436 |
| TSLA@2010-06-29 | TSLA | 0.079% | 6.8% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.059% | -5.1% | 1650 |
| CLVS@2011-11-16 | CLVS | -0.058% | -5.1% | 1861 |
| SGMS@2004-01-02 | SGMS | 0.056% | 4.8% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.055% | 4.8% | 2508 |
| CWH@2016-10-07 | CWH | 0.053% | 4.6% | 1027 |
| RHAT@2004-01-02 |  | -0.052% | -4.5% | 1907 |
| BE@2018-07-25 | BE | -0.051% | -4.4% | 536 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00545 | -92.8% | 0.5056% | 4.4% | yes |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00580 | -55.0% | 0.3188% | 2.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00411 | 74.1% | -0.3045% | -2.6% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00572 | -51.9% | 0.2968% | 2.6% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00567 | 51.2% | -0.2906% | -2.5% |  |
| 2016-11-03 | DPLO@2014-10-10 | DPLO | 0.00640 | -42.1% | -0.2698% | -2.3% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.00584 | 45.4% | -0.2652% | -2.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00353 | 74.6% | -0.2637% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00153 | 170.8% | 0.2607% | 2.3% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00516 | 50.0% | -0.2583% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -1049% of the gross P&L (15% of the absolute contributions); top 10 names: -398%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.07% against 0.14%).
- Against the market: long side 0.11% a year (Sharpe 0.03), short side 0.05% (Sharpe 0.01; positive = its names lagged the market); long share 70%. Raw: long 7.96%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -98% | -0.14% | -0.08 | 0.15 |
| mid | 160% | 0.22% | 0.09 | 0.33 |
| high | 38% | 0.05% | 0.02 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.238% | -173.3% | 523 |
| FTCH@2018-09-21 | FTCH | 0.191% | 138.7% | 84 |
| SOLR@2008-07-24 |  | 0.188% | 136.5% | 116 |
| SPLK@2012-04-19 | SPLK | -0.154% | -112.0% | 477 |
| PCG@2004-01-02 | PCG | -0.138% | -100.3% | 570 |
| ORCL@2004-01-02 | ORCL | -0.136% | -98.9% | 434 |
| LBIO@2015-02-26 | IOVA | -0.134% | -97.4% | 163 |
| VVUS@2004-01-02 | VVUS | -0.132% | -96.1% | 192 |
| OAS@2010-06-17 | OAS | 0.128% | 92.7% | 233 |
| SAM@2004-01-02 | SAM | -0.121% | -87.9% | 652 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01616 | -92.8% | 1.4993% | 109.1% | yes |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.02578 | -40.7% | 1.0483% | 76.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01374 | 74.6% | -1.0247% | -74.6% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.02655 | 35.7% | -0.9480% | -69.0% |  |
| 2018-07-24 | NVRO@2014-11-06 | NVRO | -0.03397 | -26.3% | 0.8934% | 65.0% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | 0.01647 | 51.9% | 0.8544% | 62.2% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.01888 | 44.9% | -0.8474% | -61.7% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.02193 | -38.1% | -0.8346% | -60.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00812 | 96.0% | 0.7795% | 56.7% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01659 | 45.6% | -0.7571% | -55.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.08 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **94,341**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
