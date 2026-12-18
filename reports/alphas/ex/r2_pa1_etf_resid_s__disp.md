# r2_pa1_etf_resid_s__disp

PA1 traded only on sessions when residual dispersion (PA83, EWMA 5 over its 252-session median) is above its norm; flat otherwise.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.12** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.78 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.12 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 1.88 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.99% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.61% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 0.94 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.93 | 0.82 |
| residual Sharpe after momentum and reversal | 0.78 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.93 |
| rank IC x 100 | 0.31 | 0.35 |
| IC t-stat | 1.88 | 1.94 |
| P&L t-stat, gross, unsmoothed | 2.14 | 2.07 |
| Sharpe, gross, best-net half-life | 0.98 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.58 |
| best-net half-life | 40 | 40 |
| style R² | 0.21 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.12 | **0.78** | 0.01 | 0.35 | 0.44 |
| unsmoothed (h0) | 0.93 | 0.50 | 0.02 | 0.44 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.21 | 0.03 | -0.08 | 0.03 | 0.20 | -0.24 | -0.22 | 0.08 | -0.23 | 0.05 | 0.12 | 0.10 | 0.11 | 0.03 | 0.21 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.93 | -0.42% | 2.42% | 19.2% |
| 2 | 0.40 | 1.12 | 0.79% | 1.30% | 10.3% |
| 5 | 0.46 | 1.11 | 0.84% | 1.03% | 8.2% |
| 10 | 0.49 | 1.10 | 0.87% | 0.89% | 7.1% |
| 20 | 0.32 | 0.84 | 0.57% | 0.72% | 5.7% |
| 40 | 0.54 | 0.98 | 0.99% | 0.57% | 4.5% |
| 60 | 0.38 | 0.79 | 0.74% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.25 | 0.19 | 0.13 | 0.12 | 0.13 | 0.24 | 0.25 | 0.24 | 0.18 | 0.16 | 0.15 | 0.09 | 0.02 | 0.02 | 0.09 | 0.08 | 0.06 | 0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 1.33 | -0.27 | 0.92 | -1.70 | 1.77 | 1.25 |
| 2013 | -0.25 | -0.46 | -2.24 | -0.95 | -4.39 | -0.86 | -1.47 |
| 2014 | 0.71 | 1.10 | -0.11 | 0.94 | -1.14 | 0.62 | 0.06 |
| 2015 | 0.43 | 1.51 | 0.18 | 1.39 | -1.25 | 0.56 | 0.03 |
| 2016 | 0.67 | 1.45 | 0.57 | 1.52 | -0.00 | 2.44 | 1.93 |
| 2017 | -0.12 | 0.06 | -1.59 | -0.27 | -3.14 | 2.22 | 1.62 |
| 2018 | 0.17 | 1.07 | -0.52 | 1.60 | -1.08 | -0.73 | -1.26 |
| 2019 | -0.33 | 0.55 | -0.68 | -0.48 | -2.90 | 0.84 | 0.36 |
| 2020 | 0.76 | 2.09 | 1.73 | 1.97 | 1.42 | 1.82 | 1.50 |
| 2021 | 0.74 | 2.10 | 1.57 | 1.61 | 0.65 | 0.93 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.12

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.19% against 2.23%).
- Against the market: long side 1.11% a year (Sharpe 1.16), short side 1.12% (Sharpe 1.01; positive = its names lagged the market); long share 50%. Raw: long 6.10%, short -3.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.62% | 0.80 | 0.19 |
| mid | 38% | 0.86% | 1.07 | 0.19 |
| high | 34% | 0.76% | 0.77 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.026% | 1.2% | 1203 |
| PLCE@2004-01-02 | PLCE | -0.023% | -1.0% | 1439 |
| GKOS@2015-06-25 | GKOS | 0.023% | 1.0% | 791 |
| PTCT@2013-06-20 | PTCT | 0.021% | 1.0% | 1120 |
| SEDG@2015-03-26 | SEDG | 0.020% | 0.9% | 807 |
| FOSL@2004-01-02 | FOSL | -0.020% | -0.9% | 1181 |
| PETD@2004-01-02 | PDCE | 0.020% | 0.9% | 1439 |
| CLB@2004-01-02 | CLB | -0.019% | -0.9% | 1439 |
| TGI@2004-01-02 | TGI | 0.019% | 0.8% | 1439 |
| PBYI@2012-10-19 | PBYI | 0.018% | 0.8% | 1152 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00085 | 170.8% | 0.1444% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1340% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00107 | 112.2% | -0.1198% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00065 | 145.0% | -0.0942% | -0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00051 | 168.1% | -0.0862% | -0.4% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00129 | 62.9% | -0.0809% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00066 | 121.7% | 0.0807% | 0.4% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00143 | 55.7% | -0.0794% | -0.4% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00116 | -67.2% | -0.0782% | -0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00084 | 92.6% | -0.0781% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.93

- Top 1% of name-days: 53% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.10% against 2.12%).
- Against the market: long side 1.07% a year (Sharpe 0.99), short side 1.05% (Sharpe 0.84; positive = its names lagged the market); long share 50%. Raw: long 5.57%, short -3.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.66% | 0.80 | 0.16 |
| mid | 40% | 0.86% | 0.94 | 0.16 |
| high | 28% | 0.60% | 0.60 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSTM@2013-05-23 | CSTM | 0.024% | 1.1% | 920 |
| PLCE@2004-01-02 | PLCE | -0.024% | -1.1% | 1221 |
| LL@2007-11-09 | LL | 0.023% | 1.1% | 993 |
| WWE@2004-01-02 | WWE | -0.022% | -1.1% | 1215 |
| ACAD@2004-05-27 | ACAD | 0.020% | 1.0% | 1118 |
| AHC@2004-01-02 | HES | 0.020% | 0.9% | 1229 |
| TDSC@2004-01-02 | DDD | -0.019% | -0.9% | 1166 |
| SPWRA@2008-09-30 | SPWR | 0.019% | 0.9% | 1162 |
| PETD@2004-01-02 | PDCE | 0.019% | 0.9% | 1209 |
| TGI@2004-01-02 | TGI | 0.019% | 0.9% | 1222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1523% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00105 | 121.7% | 0.1277% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00102 | 112.2% | -0.1147% | -0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00098 | -87.3% | -0.0858% | -0.4% | yes |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00144 | 55.7% | -0.0802% | -0.4% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00119 | -67.2% | -0.0801% | -0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00084 | 92.6% | -0.0781% | -0.4% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00118 | 65.5% | -0.0775% | -0.4% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | -0.00131 | -58.1% | 0.0762% | 0.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00105 | 71.9% | -0.0756% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.15 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **7,100**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
