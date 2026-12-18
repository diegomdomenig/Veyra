# r2_pa1_etf_resid_s__xpca

PA1 main minus its cross-sectional projection on the PCA s-score (bars to t-1): what the ETF residual adds to pca_s.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.46 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.86 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 9.0% |
| cost-model cost a year | 2.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.60% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.58 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.67 | 0.53 |
| residual Sharpe after momentum and reversal | 0.46 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.62 |
| rank IC x 100 | 0.25 | 0.29 |
| IC t-stat | 2.41 | 2.37 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.50 |
| Sharpe, gross, best-net half-life | 0.73 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.24 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.82 | **0.46** | 0.02 | 0.30 | 0.28 |
| unsmoothed (h0) | 0.67 | 0.11 | 0.06 | 0.48 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.24 | 0.06 | -0.09 | 0.03 | 0.22 | -0.00 | -0.39 | 0.13 | -0.13 | -0.03 | 0.12 | 0.07 | 0.08 | 0.07 | 0.24 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | 0.67 | -3.33% | 4.77% | 37.9% |
| 2 | -0.25 | 0.79 | -0.58% | 2.12% | 16.8% |
| 5 | 0.01 | 0.82 | 0.02% | 1.46% | 11.6% |
| 10 | 0.04 | 0.73 | 0.07% | 1.14% | 9.0% |
| 20 | -0.02 | 0.58 | -0.04% | 0.91% | 7.2% |
| 40 | -0.09 | 0.43 | -0.18% | 0.75% | 5.9% |
| 60 | -0.14 | 0.34 | -0.27% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.24 | 0.22 | 0.18 | 0.21 | 0.22 | 0.20 | 0.17 | 0.15 | 0.12 | 0.11 | 0.09 | 0.10 | 0.09 | 0.15 | 0.14 | 0.13 | 0.11 | 0.10 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.18 | -0.10 | 0.61 | -3.29 | 1.44 | 0.43 |
| 2013 | -0.11 | -1.48 | -3.05 | -1.05 | -5.99 | -1.17 | -2.41 |
| 2014 | 0.43 | 0.31 | -0.84 | -0.19 | -3.60 | -0.02 | -0.90 |
| 2015 | 0.24 | 0.15 | -0.88 | 0.98 | -2.15 | 0.05 | -0.76 |
| 2016 | 0.42 | 2.13 | 1.02 | 1.39 | -2.01 | 2.05 | 1.15 |
| 2017 | 0.13 | -0.28 | -1.68 | -0.24 | -4.36 | -0.52 | -1.63 |
| 2018 | 0.13 | 0.39 | -0.85 | 0.57 | -3.12 | 0.02 | -0.99 |
| 2019 | 0.12 | 2.10 | 1.10 | 0.15 | -2.78 | 2.24 | 1.43 |
| 2020 | 0.55 | 1.36 | 0.96 | 1.69 | 0.82 | 1.21 | 0.84 |
| 2021 | 0.51 | 1.25 | 0.54 | 0.89 | -0.97 | 1.01 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.82

- Top 1% of name-days: 36% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.79% against 1.72%).
- Against the market: long side 1.01% a year (Sharpe 0.93), short side 0.71% (Sharpe 0.62; positive = its names lagged the market); long share 59%. Raw: long 8.89%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.45% | 0.47 | 0.33 |
| mid | 34% | 0.59% | 0.62 | 0.33 |
| high | 40% | 0.68% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | -0.035% | -2.1% | 2027 |
| ARM@2004-01-02 | MTOR | 0.031% | 1.8% | 2288 |
| ITCI@2014-01-31 | ITCI | -0.030% | -1.7% | 1580 |
| ICPT@2012-10-11 | ICPT | -0.029% | -1.7% | 2005 |
| QEPw@2010-06-16 | QEP | 0.026% | 1.5% | 1907 |
| PETD@2004-01-02 | PDCE | 0.026% | 1.5% | 2517 |
| AMC@2013-12-18 | AMC | -0.026% | -1.5% | 1466 |
| PBYI@2012-10-19 | PBYI | 0.026% | 1.5% | 1864 |
| PTCT@2013-06-20 | PTCT | 0.025% | 1.5% | 1788 |
| AMD@2004-01-02 | AMD | -0.025% | -1.4% | 1521 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2119% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00098 | 170.8% | 0.1678% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1630% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00186 | 85.8% | -0.1595% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00102 | 151.2% | -0.1536% | -0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00137 | 109.7% | 0.1502% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00088 | 145.0% | -0.1275% | -0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00095 | 130.0% | 0.1230% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00082 | 140.1% | 0.1144% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00067 | 168.1% | -0.1132% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 23% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.79% against 1.69%).
- Against the market: long side 1.06% a year (Sharpe 0.86), short side 0.63% (Sharpe 0.46; positive = its names lagged the market); long share 63%. Raw: long 8.94%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.32% | 0.30 | 0.33 |
| mid | 44% | 0.74% | 0.70 | 0.33 |
| high | 37% | 0.63% | 0.55 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.036% | -2.1% | 1952 |
| QEPw@2010-06-16 | QEP | 0.027% | 1.6% | 1890 |
| ARM@2004-01-02 | MTOR | 0.024% | 1.4% | 2207 |
| GKOS@2015-06-25 | GKOS | 0.023% | 1.4% | 1311 |
| CUDA@2013-11-06 |  | 0.023% | 1.3% | 795 |
| ALEC@2019-02-07 | ALEC | 0.021% | 1.3% | 448 |
| ALKS@2004-01-02 | ALKS | -0.021% | -1.2% | 2470 |
| CSTM@2013-05-23 | CSTM | 0.021% | 1.2% | 1666 |
| CLB@2004-01-02 | CLB | -0.020% | -1.2% | 2469 |
| IST@2004-01-02 | MT | 0.020% | 1.2% | 2335 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00072 | 281.1% | -0.2029% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00101 | 168.1% | -0.1693% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00056 | 295.4% | -0.1646% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1568% | 0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00120 | 109.7% | 0.1318% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00077 | 170.8% | 0.1311% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00115 | 108.0% | -0.1239% | -0.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00127 | 85.8% | -0.1086% | -0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00086 | 121.7% | 0.1041% | 0.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00107 | 91.1% | -0.0973% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.21 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **8,444**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
