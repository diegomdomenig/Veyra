# r2_pa1_etf_resid_s__sum5_1530

Minus the 4 last full-day ETF residuals plus the residual to 15:30 of t, over sd x sqrt 5.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.53 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.05 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 1.77 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 13.2% |
| cost-model cost a year | 4.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / 0.97% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.79 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.69 | 0.59 |
| residual Sharpe after momentum and reversal | 0.53 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.85 |
| rank IC x 100 | 0.24 | 0.25 |
| IC t-stat | 1.77 | 1.68 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.65 |
| Sharpe, gross, best-net half-life | 0.91 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.20 |
| best-net half-life | 40 | 60 |
| style R² | 0.51 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.99 | **0.53** | 0.10 | 0.59 | 0.64 |
| unsmoothed (h0) | 0.69 | 0.04 | 0.09 | 0.64 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.31 | 0.10 | -0.08 | 0.05 | 0.23 | 0.09 | -0.66 | 0.14 | -0.19 | -0.04 | 0.13 | 0.03 | 0.08 | 0.11 | 0.51 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.95 | 0.69 | -5.89% | 7.73% | 61.4% |
| 2 | -0.64 | 0.83 | -1.95% | 4.21% | 33.4% |
| 5 | -0.19 | 0.94 | -0.55% | 3.05% | 24.2% |
| 10 | 0.06 | 0.99 | 0.17% | 2.39% | 19.0% |
| 20 | 0.17 | 0.98 | 0.46% | 1.95% | 15.4% |
| 40 | 0.18 | 0.91 | 0.48% | 1.67% | 13.2% |
| 60 | 0.18 | 0.86 | 0.47% | 1.55% | 12.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | -0.00 | 0.04 | 0.09 | 0.09 | 0.08 | 0.07 | 0.12 | 0.11 | 0.15 | 0.12 | 0.13 | 0.12 | 0.12 | 0.07 | 0.09 | 0.16 | 0.05 | -0.06 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.24 | -0.68 | 0.23 | -5.69 | 2.29 | 1.21 |
| 2013 | 0.26 | 0.49 | -1.77 | 1.14 | -5.52 | -0.18 | -1.61 |
| 2014 | 0.10 | 0.79 | -0.56 | 0.63 | -3.82 | -0.12 | -0.98 |
| 2015 | 0.63 | 0.63 | -1.00 | 1.76 | -3.16 | -0.65 | -1.67 |
| 2016 | 0.06 | 1.04 | -0.36 | 0.78 | -3.53 | 1.33 | 0.33 |
| 2017 | 0.56 | 1.48 | -0.58 | 1.26 | -5.63 | 1.81 | 0.51 |
| 2018 | 0.54 | 1.44 | -0.28 | 2.22 | -2.52 | 0.28 | -0.89 |
| 2019 | -0.47 | 0.84 | -0.59 | -0.96 | -4.85 | 1.82 | 0.76 |
| 2020 | 0.65 | 1.48 | 1.08 | 1.38 | 0.28 | 1.33 | 0.99 |
| 2021 | 0.15 | 1.56 | 0.82 | 0.03 | -2.20 | 1.46 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.99

- Top 1% of name-days: 53% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.87% against 2.80%).
- Against the market: long side 1.54% a year (Sharpe 1.05), short side 1.27% (Sharpe 0.86; positive = its names lagged the market); long share 55%. Raw: long 9.41%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.58% | 0.54 | 0.32 |
| mid | 43% | 1.22% | 1.08 | 0.34 |
| high | 36% | 1.00% | 0.75 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.028% | -1.0% | 984 |
| OPK@2007-06-13 | OPK | -0.026% | -0.9% | 1321 |
| STRP@2013-08-01 |  | -0.026% | -0.9% | 565 |
| WDR@2004-01-02 | WDR | 0.026% | 0.9% | 2279 |
| DSW@2005-06-29 | DBI | 0.025% | 0.9% | 2075 |
| INHX@2004-06-04 |  | 0.025% | 0.9% | 37 |
| NVTA@2015-02-12 | NVTA | -0.024% | -0.9% | 819 |
| HP@2004-01-02 | HP | 0.024% | 0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.024% | 0.9% | 2055 |
| INGN@2014-02-14 | INGN | -0.024% | -0.9% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00180 | 140.1% | 0.2520% | 0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00244 | 85.8% | -0.2090% | -0.7% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00201 | -91.8% | 0.1847% | 0.7% | yes |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00146 | 110.5% | 0.1610% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00142 | 112.4% | -0.1598% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00075 | 193.5% | -0.1457% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00119 | 112.2% | -0.1329% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00078 | 168.1% | -0.1308% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00042 | 295.4% | -0.1246% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00071 | 171.6% | 0.1221% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 26% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.09% against 2.10%).
- Against the market: long side 1.00% a year (Sharpe 0.63), short side 1.10% (Sharpe 0.71; positive = its names lagged the market); long share 48%. Raw: long 8.88%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.22% | 1.02 | 0.32 |
| mid | 37% | 0.77% | 0.61 | 0.34 |
| high | 5% | 0.10% | 0.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.035% | -1.6% | 1336 |
| GCO@2004-01-02 | GCO | 0.030% | 1.5% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.027% | 1.3% | 2390 |
| RAD@2004-01-02 | RAD | -0.026% | -1.2% | 1488 |
| KOP@2006-02-01 | KOP | 0.026% | 1.2% | 2501 |
| SUPN@2012-05-01 | SUPN | 0.024% | 1.1% | 1638 |
| GME@2004-01-02 | GME | -0.023% | -1.1% | 2285 |
| ZAGG@2009-11-10 | ZAGG | 0.023% | 1.1% | 1087 |
| HZNP@2011-07-28 | HZNP | 0.023% | 1.1% | 1988 |
| MBI@2004-01-02 | MBI | -0.023% | -1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00077 | 193.5% | 0.1482% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00048 | 295.4% | 0.1406% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1353% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00105 | 121.7% | 0.1275% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00096 | 130.0% | -0.1248% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1243% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00100 | 119.6% | 0.1202% | 0.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00120 | 89.7% | -0.1077% | -0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00107 | 99.8% | 0.1070% | 0.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00118 | 85.8% | -0.1009% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.10 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **7,772**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
