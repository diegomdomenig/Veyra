# r2_ps55_rev_gate_illiq_shock__gate_ar2

-Z_3 * 2 R(sh), sh from the mean-then-floor Abdi-Ranaldo estimator.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.52** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.54 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.47 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 18% / 21% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.73 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -1.88 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 13.3% |
| cost-model cost a year | 5.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 1.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.52 | 1.46 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.22 | 0.14 |
| residual Sharpe after momentum and reversal | 1.54 | 1.48 |
| Sharpe, gross, returns clipped at ±30% | 1.47 | 1.40 |
| rank IC x 100 | 0.05 | 0.03 |
| IC t-stat | 0.73 | 0.48 |
| P&L t-stat, gross, unsmoothed | 0.76 | 0.46 |
| Sharpe, gross, best-net half-life | 1.52 | 1.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.32 |
| best-net half-life | 40 | 40 |
| style R² | 0.11 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.52 | **1.54** | 0.11 | -0.03 | 0.10 |
| unsmoothed (h0) | 0.22 | 0.38 | 0.01 | -0.08 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | 0.03 | -0.01 | -0.01 | 0.02 | 0.26 | 0.07 | 0.08 | 0.18 | -0.13 | -0.10 | -0.11 | -0.09 | 0.07 | 0.11 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.13 | 0.22 | -12.56% | 12.62% | 100.1% |
| 2 | -4.12 | 0.76 | -5.90% | 6.74% | 53.5% |
| 5 | -2.38 | 0.85 | -3.50% | 4.51% | 35.8% |
| 10 | -1.48 | 0.96 | -2.14% | 3.29% | 26.1% |
| 20 | -0.88 | 0.97 | -1.28% | 2.45% | 19.5% |
| 40 | 0.30 | 1.52 | 0.48% | 1.68% | 13.3% |
| 60 | 0.18 | 1.10 | 0.32% | 1.32% | 10.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.16 | 0.12 | 0.11 | 0.05 | 0.09 | 0.10 | -0.01 | -0.13 | -0.07 | -0.10 | -0.02 | -0.01 | 0.00 | 0.04 | 0.02 | 0.11 | 0.04 | 0.14 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 2.39 | 1.08 | -0.30 | -11.20 | 2.39 | 1.08 |
| 2013 | 0.21 | -0.23 | -1.72 | 1.09 | -9.73 | -0.23 | -1.72 |
| 2014 | -0.03 | -0.11 | -1.67 | -0.33 | -11.01 | -0.11 | -1.67 |
| 2015 | -0.33 | 1.03 | -0.39 | -1.48 | -10.26 | 1.03 | -0.39 |
| 2016 | 0.25 | 2.44 | 1.08 | 1.15 | -8.52 | 2.44 | 1.08 |
| 2017 | 0.16 | 0.44 | -0.85 | 1.01 | -10.18 | 0.44 | -0.85 |
| 2018 | 0.31 | 1.62 | 0.11 | 1.44 | -8.92 | 1.62 | 0.11 |
| 2019 | 0.06 | 0.81 | -0.49 | 0.51 | -8.62 | 0.81 | -0.49 |
| 2020 | 0.02 | 2.22 | 1.42 | -0.37 | -7.27 | 2.22 | 1.42 |
| 2021 | -0.04 | 3.73 | 2.64 | 0.17 | -8.38 | 3.73 | 2.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.52

- Top 1% of name-days: 61% of the gross P&L (18% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 1.47 (return a year 2.19% against 2.41%).
- Against the market: long side 1.05% a year (Sharpe 0.90), short side 1.37% (Sharpe 1.37; positive = its names lagged the market); long share 43%. Raw: long 8.91%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.71% | 0.75 | 0.33 |
| mid | 30% | 0.73% | 0.68 | 0.34 |
| high | 40% | 0.96% | 1.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | 0.079% | 3.3% | 2058 |
| AVII@2004-01-02 | SRPT | 0.075% | 3.1% | 1892 |
| GME@2004-01-02 | GME | 0.066% | 2.7% | 2142 |
| INSM@2004-01-02 | INSM | 0.063% | 2.6% | 1955 |
| CLN@2004-01-02 | CLSN | -0.061% | -2.5% | 9 |
| ATRA@2014-10-16 | ATRA | 0.059% | 2.5% | 1364 |
| SPWRA@2008-09-30 | SPWR | 0.057% | 2.4% | 2097 |
| VRX@2004-01-02 | BHC | 0.055% | 2.3% | 2268 |
| MHO@2004-01-02 | MHO | 0.054% | 2.3% | 2181 |
| MARA@2014-07-28 | MARA | 0.054% | 2.2% | 201 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00382 | 199.7% | 0.7639% | 3.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00876 | -81.2% | -0.7108% | -3.0% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00545 | 119.6% | 0.6516% | 2.7% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00486 | 71.5% | 0.3475% | 1.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00579 | -55.0% | -0.3182% | -1.3% |  |
| 2016-03-07 | AVAN@2008-04-07 | CLDX | -0.00577 | -53.7% | 0.3100% | 1.3% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00675 | -41.2% | 0.2780% | 1.2% |  |
| 2013-06-04 | ET@2012-03-22 | ET | 0.00517 | 52.4% | 0.2713% | 1.1% |  |
| 2017-03-20 | NKTR@2004-01-02 | NKTR | 0.00601 | 42.6% | 0.2562% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00147 | 171.6% | -0.2523% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: 130% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.30% against 0.31%).
- Against the market: long side 0.37% a year (Sharpe 0.28), short side -0.06% (Sharpe -0.05; positive = its names lagged the market); long share 119%. Raw: long 8.25%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.05% | 0.06 | 0.36 |
| mid | 122% | 0.38% | 0.43 | 0.32 |
| high | -39% | -0.12% | -0.17 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.047% | 15.4% | 732 |
| PBYI@2012-10-19 | PBYI | 0.038% | 12.5% | 1017 |
| TDSC@2004-01-02 | DDD | -0.037% | -12.0% | 1046 |
| ECOM@2013-05-23 | ECOM | -0.035% | -11.4% | 457 |
| SWIR@2004-01-02 | SWIR | 0.033% | 10.8% | 865 |
| GDP@2004-01-02 | GDP | 0.033% | 10.8% | 473 |
| LCI@2004-01-02 | LCI | -0.033% | -10.8% | 642 |
| TMSTw@2014-06-19 | TMST | -0.033% | -10.8% | 715 |
| GBT@2015-08-12 | GBT | -0.033% | -10.7% | 741 |
| ARWR@2004-09-03 | ARWR | 0.031% | 10.2% | 631 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00153 | 199.7% | 0.3060% | 10.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00163 | 171.6% | -0.2790% | -9.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00178 | 145.0% | 0.2584% | 8.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00220 | 101.1% | 0.2222% | 7.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00175 | 121.7% | 0.2126% | 6.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00166 | 119.6% | 0.1986% | 6.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00241 | 81.1% | 0.1952% | 6.4% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00256 | -69.6% | 0.1781% | 5.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00148 | 120.1% | 0.1772% | 5.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00202 | 85.8% | 0.1734% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.09 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **59,040**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
