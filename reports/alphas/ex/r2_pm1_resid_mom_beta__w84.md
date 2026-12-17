# r2_pm1_resid_mom_beta__w84

T-stat of the residual over 4-1 months (t-84..t-22).

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.21 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.39 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 14% / 20% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 3.09 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0051 / 3.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 1.20% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.10 |
| residual Sharpe after momentum and reversal | 0.21 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.22 |
| rank IC x 100 | 0.51 | 0.66 |
| IC t-stat | 3.09 | 3.14 |
| P&L t-stat, gross, unsmoothed | 0.61 | 0.29 |
| Sharpe, gross, best-net half-life | 0.41 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.88 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.21** | 0.96 | -0.02 | 0.92 |
| unsmoothed (h0) | 0.20 | -0.10 | 0.62 | -0.06 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.15 | 0.00 | -0.02 | 0.01 | 0.91 | 0.01 | 0.36 | 0.22 | -0.30 | -0.36 | -0.30 | -0.15 | 0.29 | 0.88 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.20 | -1.77% | 2.22% | 17.6% |
| 2 | -0.15 | 0.21 | -0.52% | 1.01% | 8.0% |
| 5 | -0.04 | 0.23 | -0.14% | 0.72% | 5.7% |
| 10 | 0.04 | 0.27 | 0.17% | 0.58% | 4.6% |
| 20 | 0.13 | 0.32 | 0.52% | 0.49% | 3.9% |
| 40 | 0.21 | 0.37 | 0.92% | 0.42% | 3.4% |
| 60 | 0.27 | 0.41 | 1.20% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.48 | 0.50 | 0.51 | 0.51 | 0.51 | 0.50 | 0.52 | 0.53 | 0.53 | 0.52 | 0.50 | 0.48 | 0.49 | 0.51 | 0.54 | 0.54 | 0.55 | 0.55 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.00 | -0.19 | -1.06 | -2.02 | -0.00 | -0.19 |
| 2013 | 0.51 | 0.67 | 0.45 | 0.68 | -0.42 | 0.67 | 0.45 |
| 2014 | 0.43 | -0.36 | -0.58 | 0.26 | -0.56 | -0.36 | -0.58 |
| 2015 | 0.95 | 1.13 | 1.01 | 0.58 | -0.03 | 1.13 | 1.01 |
| 2016 | 0.14 | -1.20 | -1.37 | -0.38 | -1.26 | -1.20 | -1.37 |
| 2017 | 0.59 | 0.81 | 0.63 | 0.63 | -0.22 | 0.81 | 0.63 |
| 2018 | 0.84 | 1.18 | 1.02 | 0.87 | 0.01 | 1.18 | 1.02 |
| 2019 | -0.01 | -0.24 | -0.38 | -0.61 | -1.38 | -0.24 | -0.38 |
| 2020 | 0.77 | 0.57 | 0.48 | 0.24 | -0.21 | 0.57 | 0.48 |
| 2021 | 0.99 | 1.14 | 1.00 | 0.67 | 0.02 | 1.14 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -63% of the gross P&L (14% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.78% against 1.85%).
- Against the market: long side 1.15% a year (Sharpe 0.45), short side 0.71% (Sharpe 0.33; positive = its names lagged the market); long share 62%. Raw: long 8.98%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.16% | 0.11 | 0.32 |
| mid | 62% | 1.14% | 0.61 | 0.34 |
| high | 29% | 0.55% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.063% | 3.4% | 2285 |
| INHX@2004-06-04 |  | 0.050% | 2.7% | 40 |
| AVII@2004-01-02 | SRPT | 0.046% | 2.5% | 2328 |
| ENPH@2012-03-30 | ENPH | 0.046% | 2.5% | 989 |
| IMMU@2004-01-02 |  | 0.043% | 2.3% | 926 |
| PBYI@2012-10-19 | PBYI | -0.043% | -2.3% | 1972 |
| TNDM@2013-11-14 | TNDM | 0.042% | 2.3% | 903 |
| AXSM@2015-11-19 | AXSM | 0.042% | 2.3% | 695 |
| NVDA@2004-01-02 | NVDA | 0.041% | 2.2% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.039% | 2.1% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00341 | 140.1% | 0.4784% | 2.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00222 | 199.7% | 0.4426% | 2.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00229 | -81.2% | -0.1859% | -1.0% | yes |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00093 | 188.8% | -0.1762% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00129 | 130.0% | -0.1682% | -0.9% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00183 | -91.8% | -0.1678% | -0.9% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00119 | 134.8% | 0.1598% | 0.9% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00294 | 51.3% | 0.1505% | 0.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00243 | 61.9% | 0.1502% | 0.8% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00299 | 47.2% | 0.1409% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -170% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.67% against 0.70%).
- Against the market: long side 0.46% a year (Sharpe 0.25), short side 0.24% (Sharpe 0.14; positive = its names lagged the market); long share 66%. Raw: long 8.29%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.14% | -0.12 | 0.33 |
| mid | 84% | 0.59% | 0.40 | 0.34 |
| high | 36% | 0.25% | 0.16 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.030% | -4.3% | 1972 |
| GTN@2004-01-02 | GTN | -0.030% | -4.2% | 2014 |
| UNT@2004-01-02 | UNT | 0.029% | 4.1% | 1929 |
| GME@2004-01-02 | GME | 0.029% | 4.1% | 2285 |
| HIIQ@2013-02-08 |  | -0.028% | -4.0% | 754 |
| INHX@2004-06-04 |  | 0.028% | 4.0% | 40 |
| LL@2007-11-09 | LL | 0.027% | 3.9% | 2075 |
| CCXI@2012-02-08 | CCXI | 0.027% | 3.8% | 483 |
| ESI@2004-01-02 | ESI | 0.026% | 3.7% | 691 |
| TNDM@2013-11-14 | TNDM | 0.026% | 3.7% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00192 | 140.1% | 0.2687% | 3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00132 | 199.7% | 0.2635% | 3.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00070 | 295.4% | -0.2067% | -2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00103 | 171.6% | -0.1772% | -2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00097 | 146.0% | -0.1416% | -2.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00131 | 106.0% | -0.1391% | -2.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00107 | 124.5% | 0.1329% | 1.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00120 | 109.7% | -0.1318% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00080 | 151.2% | 0.1215% | 1.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00101 | 119.6% | -0.1210% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.58 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **1,794**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
