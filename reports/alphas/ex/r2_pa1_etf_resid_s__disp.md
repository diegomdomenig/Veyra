# r2_pa1_etf_resid_s__disp

PA1 traded only on sessions when residual dispersion (PA83, EWMA 5 over its 252-session median) is above its norm; flat otherwise.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.14** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.86 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.13 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 1.69 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 0.60% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.94 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.91 | 0.78 |
| residual Sharpe after momentum and reversal | 0.86 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.94 |
| rank IC x 100 | 0.28 | 0.32 |
| IC t-stat | 1.69 | 1.72 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.98 |
| Sharpe, gross, best-net half-life | 1.02 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.59 |
| best-net half-life | 40 | 40 |
| style R² | 0.21 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.14 | **0.86** | -0.00 | 0.28 | 0.33 |
| unsmoothed (h0) | 0.91 | 0.51 | 0.02 | 0.44 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.21 | 0.03 | -0.08 | 0.02 | 0.18 | -0.24 | -0.23 | 0.07 | -0.20 | 0.05 | 0.12 | 0.10 | 0.03 | 0.01 | 0.21 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.91 | -0.47% | 2.42% | 19.2% |
| 2 | 0.37 | 1.09 | 0.74% | 1.31% | 10.4% |
| 5 | 0.48 | 1.14 | 0.89% | 1.04% | 8.2% |
| 10 | 0.49 | 1.10 | 0.88% | 0.89% | 7.1% |
| 20 | 0.35 | 0.87 | 0.62% | 0.72% | 5.7% |
| 40 | 0.58 | 1.02 | 1.06% | 0.57% | 4.5% |
| 60 | 0.44 | 0.84 | 0.86% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.24 | 0.17 | 0.14 | 0.12 | 0.15 | 0.24 | 0.24 | 0.24 | 0.20 | 0.17 | 0.14 | 0.09 | 0.03 | 0.02 | 0.09 | 0.08 | 0.05 | 0.04 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 1.72 | 0.56 | 0.81 | -1.87 | 1.79 | 1.29 |
| 2013 | -0.19 | -0.67 | -2.12 | -0.97 | -4.33 | -0.68 | -1.28 |
| 2014 | 0.73 | 0.36 | -0.60 | 1.11 | -0.99 | 0.37 | -0.20 |
| 2015 | 0.40 | 1.14 | 0.11 | 1.34 | -1.25 | 0.85 | 0.31 |
| 2016 | 0.76 | 1.57 | 0.85 | 1.62 | 0.10 | 2.57 | 2.06 |
| 2017 | -0.12 | 0.15 | -1.22 | -0.31 | -3.22 | 2.14 | 1.54 |
| 2018 | 0.07 | 1.37 | 0.06 | 1.51 | -1.29 | -0.74 | -1.26 |
| 2019 | -0.34 | 0.73 | -0.21 | -0.49 | -2.92 | 0.84 | 0.37 |
| 2020 | 0.76 | 2.02 | 1.70 | 1.96 | 1.41 | 1.91 | 1.60 |
| 2021 | 0.49 | 2.39 | 1.93 | 1.37 | 0.44 | 0.93 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.14

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.05% against 2.09%).
- Against the market: long side 1.06% a year (Sharpe 1.16), short side 1.03% (Sharpe 1.02; positive = its names lagged the market); long share 51%. Raw: long 7.83%, short -5.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.62% | 0.82 | 0.22 |
| mid | 40% | 0.84% | 1.12 | 0.22 |
| high | 30% | 0.63% | 0.64 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.024% | 1.1% | 1391 |
| GKOS@2015-06-25 | GKOS | 0.024% | 1.1% | 911 |
| FOSL@2004-01-02 | FOSL | -0.023% | -1.1% | 1369 |
| PTCT@2013-06-20 | PTCT | 0.023% | 1.1% | 1263 |
| TGI@2004-01-02 | TGI | 0.023% | 1.1% | 1655 |
| WLL@2004-01-02 | WLL | -0.022% | -1.1% | 1329 |
| WWE@2004-01-02 | WWE | -0.022% | -1.0% | 1655 |
| VRX@2004-01-02 | BHC | -0.022% | -1.0% | 1655 |
| PETD@2004-01-02 | PDCE | 0.021% | 1.0% | 1655 |
| MRTX@2013-07-15 | MRTX | -0.021% | -1.0% | 743 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00069 | 229.0% | -0.1571% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00086 | 170.8% | 0.1468% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00111 | 130.4% | 0.1444% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00073 | 171.6% | 0.1248% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00107 | 112.2% | -0.1198% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00079 | 140.1% | 0.1111% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00076 | 145.0% | -0.1108% | -0.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00096 | 101.1% | 0.0968% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00073 | 130.0% | 0.0955% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00076 | 120.1% | -0.0912% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.91

- Top 1% of name-days: 58% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.04% against 2.08%).
- Against the market: long side 1.06% a year (Sharpe 0.98), short side 1.02% (Sharpe 0.81; positive = its names lagged the market); long share 51%. Raw: long 5.62%, short -3.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.71% | 0.84 | 0.16 |
| mid | 41% | 0.85% | 0.95 | 0.16 |
| high | 25% | 0.52% | 0.51 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSTM@2013-05-23 | CSTM | 0.025% | 1.2% | 912 |
| LL@2007-11-09 | LL | 0.023% | 1.1% | 996 |
| PLCE@2004-01-02 | PLCE | -0.023% | -1.1% | 1217 |
| WWE@2004-01-02 | WWE | -0.022% | -1.1% | 1211 |
| ACAD@2004-05-27 | ACAD | 0.021% | 1.0% | 1110 |
| AHC@2004-01-02 | HES | 0.019% | 0.9% | 1225 |
| GTLS@2006-07-26 | GTLS | -0.019% | -0.9% | 1217 |
| TDSC@2004-01-02 | DDD | -0.019% | -0.9% | 1162 |
| FOSL@2004-01-02 | FOSL | -0.019% | -0.9% | 980 |
| RDUS@2014-06-06 | RDUS | 0.018% | 0.9% | 836 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00094 | 170.8% | 0.1601% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00104 | 121.7% | 0.1270% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00102 | 112.2% | -0.1147% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00061 | 140.1% | 0.0857% | 0.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00097 | -87.3% | -0.0851% | -0.4% | yes |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00147 | 55.7% | -0.0817% | -0.4% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00119 | -67.2% | -0.0800% | -0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00085 | 92.6% | -0.0784% | -0.4% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | -0.00132 | -58.1% | 0.0766% | 0.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00106 | 71.9% | -0.0763% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.12 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **1,416**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
