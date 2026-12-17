# r2_pm1_resid_mom_beta__vol

Main, risk-equalised sizing (scale=vol).

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.19 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -75% / 11% / 19% |
| rank IC (1 session ahead), mean | 0.0090 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 4.64 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0090 / 4.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.68% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.08 |
| residual Sharpe after momentum and reversal | 0.19 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.14 |
| rank IC x 100 | 0.90 | 1.01 |
| IC t-stat | 4.64 | 3.96 |
| P&L t-stat, gross, unsmoothed | 1.12 | 0.25 |
| Sharpe, gross, best-net half-life | 0.42 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.87 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.19** | 0.76 | 0.01 | 0.89 |
| unsmoothed (h0) | 0.34 | -0.14 | 0.84 | -0.01 | 0.96 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.16 | 0.02 | -0.04 | 0.01 | 0.90 | -0.01 | 0.48 | 0.12 | -0.31 | -0.39 | -0.30 | -0.19 | 0.35 | 0.87 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.34 | -0.21% | 1.27% | 10.1% |
| 2 | 0.11 | 0.33 | 0.41% | 0.64% | 5.1% |
| 5 | 0.14 | 0.33 | 0.54% | 0.49% | 3.9% |
| 10 | 0.15 | 0.33 | 0.58% | 0.42% | 3.3% |
| 20 | 0.17 | 0.33 | 0.63% | 0.37% | 3.0% |
| 40 | 0.21 | 0.38 | 0.78% | 0.35% | 2.8% |
| 60 | 0.26 | 0.42 | 0.95% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.90 | 0.89 | 0.89 | 0.88 | 0.89 | 0.89 | 0.88 | 0.89 | 0.87 | 0.86 | 0.87 | 0.86 | 0.84 | 0.83 | 0.83 | 0.84 | 0.84 | 0.83 | 0.82 | 0.81 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 0.70 | 0.47 | 0.43 | -0.14 | 0.70 | 0.47 |
| 2013 | 0.61 | 0.96 | 0.69 | 0.69 | 0.03 | 0.96 | 0.69 |
| 2014 | 0.68 | 0.55 | 0.27 | 0.59 | -0.05 | 0.55 | 0.27 |
| 2015 | 2.29 | 1.77 | 1.63 | 1.70 | 1.37 | 1.77 | 1.63 |
| 2016 | -0.10 | -1.64 | -1.81 | -1.47 | -1.95 | -1.64 | -1.81 |
| 2017 | 1.08 | 0.72 | 0.50 | 0.88 | 0.36 | 0.72 | 0.50 |
| 2018 | 1.15 | 0.75 | 0.56 | 0.98 | 0.55 | 0.75 | 0.56 |
| 2019 | 0.16 | -0.62 | -0.76 | -0.75 | -1.14 | -0.62 | -0.76 |
| 2020 | 1.22 | 0.61 | 0.50 | 0.03 | -0.19 | 0.61 | 0.50 |
| 2021 | 1.22 | 0.86 | 0.71 | 0.86 | 0.44 | 0.86 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: -75% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.58% against 1.54%).
- Against the market: long side 0.87% a year (Sharpe 0.38), short side 0.68% (Sharpe 0.36; positive = its names lagged the market); long share 56%. Raw: long 8.71%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.22% | 0.20 | 0.30 |
| mid | 50% | 0.77% | 0.53 | 0.33 |
| high | 36% | 0.56% | 0.33 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.034% | 2.2% | 2517 |
| ODFL@2004-01-02 | ODFL | 0.034% | 2.2% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.031% | 2.0% | 1407 |
| GNRC@2010-02-11 | GNRC | 0.030% | 2.0% | 2517 |
| ADS@2004-01-02 | ADS | 0.029% | 1.9% | 2517 |
| POOL@2004-01-02 | POOL | 0.029% | 1.9% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.027% | 1.8% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.025% | 1.6% | 1802 |
| RNG@2013-09-27 | RNG | 0.025% | 1.6% | 1616 |
| LSCC@2004-01-02 | LSCC | 0.025% | 1.6% | 1933 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00047 | 230.9% | -0.1084% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00069 | 145.0% | 0.0993% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00071 | 140.1% | 0.0993% | 0.6% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00136 | 69.2% | 0.0940% | 0.6% |  |
| 2018-03-12 | GNCMA@2004-01-02 | GLIBA | 0.00181 | 50.9% | 0.0922% | 0.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00094 | 98.0% | 0.0919% | 0.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00087 | 101.1% | 0.0878% | 0.6% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00109 | -75.5% | 0.0822% | 0.5% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00104 | -78.8% | -0.0817% | -0.5% |  |
| 2019-02-22 | KHC@2015-07-06 | KHC | -0.00289 | -27.5% | 0.0795% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -110% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.32% against 1.32%).
- Against the market: long side 0.84% a year (Sharpe 0.34), short side 0.47% (Sharpe 0.24; positive = its names lagged the market); long share 64%. Raw: long 8.67%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.05% | 0.04 | 0.30 |
| mid | 62% | 0.82% | 0.55 | 0.33 |
| high | 34% | 0.45% | 0.25 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.036% | 2.8% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.029% | 2.2% | 1407 |
| GNRC@2010-02-11 | GNRC | 0.027% | 2.1% | 2517 |
| ODFL@2004-01-02 | ODFL | 0.027% | 2.0% | 2517 |
| ADS@2004-01-02 | ADS | 0.025% | 1.9% | 2517 |
| TGTX@2013-05-30 | TGTX | 0.024% | 1.8% | 1558 |
| LL@2007-11-09 | LL | 0.024% | 1.8% | 2075 |
| SCST@2004-01-02 | SAIA | 0.024% | 1.8% | 2162 |
| MPWR@2004-11-19 | MPWR | 0.023% | 1.7% | 2517 |
| PKG@2004-01-02 | PKG | 0.022% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00105 | 130.0% | -0.1368% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1289% | -1.0% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00131 | 69.2% | 0.0904% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00060 | 145.0% | 0.0876% | 0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00088 | 98.0% | 0.0860% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00049 | 171.6% | -0.0844% | -0.6% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00181 | -44.4% | 0.0805% | 0.6% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00106 | -75.5% | 0.0800% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00083 | 95.1% | -0.0785% | -0.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00041 | 188.8% | -0.0765% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.96 | 1.14 |

## Trials

Trials in this window, every evaluation counted: **1,822**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
