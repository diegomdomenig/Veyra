# r2_pa20_midspectrum_pc_flow__xspec

X2's form: the 2-session return explained by PCs 16-60 minus the stock's residual on all 60 PCs over the same days (catalogue: minus the own specific return).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.81 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.12 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 14% / 2% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.07 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.90 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -2.26 |
| annual return, net of 5 bps | -0.85% |
| daily turnover | 21.3% |
| cost-model cost a year | 8.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.85% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.91 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.62 | 0.50 |
| residual Sharpe after momentum and reversal | 0.81 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.97 |
| rank IC x 100 | -0.09 | -0.10 |
| IC t-stat | -1.07 | -1.10 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.30 |
| Sharpe, gross, best-net half-life | 0.76 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.18 |
| best-net half-life | 20 | 20 |
| style R² | 0.58 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.02 | **0.81** | -0.12 | 0.53 | 0.57 |
| unsmoothed (h0) | 0.62 | 0.17 | -0.03 | 0.38 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | -0.02 | -0.10 | 0.06 | 0.24 | -0.40 | -0.54 | -0.10 | -0.30 | 0.19 | 0.27 | 0.16 | 0.20 | -0.05 | 0.58 | -1.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.95 | 0.62 | -10.60% | 11.67% | 92.6% |
| 2 | -1.89 | 1.00 | -4.86% | 7.18% | 57.0% |
| 5 | -0.90 | 1.02 | -2.44% | 4.98% | 39.5% |
| 10 | -0.46 | 0.97 | -1.26% | 3.66% | 29.1% |
| 20 | -0.31 | 0.76 | -0.85% | 2.69% | 21.3% |
| 40 | -0.32 | 0.46 | -0.92% | 2.01% | 15.9% |
| 60 | -0.34 | 0.32 | -1.02% | 1.73% | 13.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.03 | 0.02 | -0.18 | -0.06 | 0.08 | 0.06 | -0.09 | -0.18 | -0.01 | 0.16 | 0.08 | -0.03 | -0.02 | 0.07 | 0.07 | -0.01 | -0.03 | -0.07 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 2.26 | -1.08 | 3.58 | -6.41 | 2.48 | 1.01 |
| 2013 | -0.29 | 1.10 | -3.18 | 0.24 | -10.68 | 0.85 | -1.10 |
| 2014 | 0.02 | 2.17 | -1.23 | 0.30 | -7.97 | 1.44 | -0.30 |
| 2015 | -0.00 | 0.65 | -2.34 | 0.86 | -7.94 | -0.78 | -2.13 |
| 2016 | -0.46 | -0.07 | -3.00 | -0.55 | -8.98 | 0.85 | -0.55 |
| 2017 | 0.26 | 1.49 | -2.10 | 1.73 | -8.58 | 0.88 | -0.84 |
| 2018 | 0.16 | 1.18 | -1.99 | 1.69 | -7.36 | -0.23 | -1.70 |
| 2019 | -0.46 | 0.54 | -2.59 | -0.45 | -8.59 | 1.15 | -0.27 |
| 2020 | -0.12 | 1.38 | 0.60 | 1.20 | -1.11 | 0.96 | 0.46 |
| 2021 | -0.52 | 1.58 | -0.37 | -0.91 | -6.41 | 0.96 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.02

- Top 1% of name-days: 85% of the gross P&L (14% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.89% against 2.79%).
- Against the market: long side 1.46% a year (Sharpe 0.84), short side 1.33% (Sharpe 0.95; positive = its names lagged the market); long share 52%. Raw: long 9.33%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.67% | 0.57 | 0.35 |
| mid | 47% | 1.32% | 1.11 | 0.34 |
| high | 29% | 0.80% | 0.70 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.055% | -2.0% | 563 |
| INSM@2004-01-02 | INSM | 0.046% | 1.6% | 2034 |
| CYTK@2004-04-29 | CYTK | 0.039% | 1.4% | 1152 |
| GLNG@2004-01-02 | GLNG | 0.038% | 1.4% | 2517 |
| AVII@2004-01-02 | SRPT | -0.038% | -1.4% | 2307 |
| SRNE@2013-10-25 | SRNE | -0.035% | -1.2% | 875 |
| GTHX@2017-05-17 | GTHX | -0.033% | -1.2% | 858 |
| AAVL@2014-07-31 | ADVM | 0.033% | 1.2% | 644 |
| SPPI@2004-01-02 | SPPI | 0.033% | 1.2% | 1590 |
| ECOM@2013-05-23 | ECOM | 0.032% | 1.2% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00153 | 151.2% | -0.2312% | -0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2133% | -0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00144 | 146.0% | 0.2105% | 0.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00208 | 95.9% | 0.1996% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00111 | 171.6% | 0.1911% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00145 | 130.4% | 0.1886% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00138 | 134.8% | -0.1858% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00109 | 168.1% | -0.1829% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00160 | 112.4% | -0.1794% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00104 | 170.8% | 0.1768% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: 95% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.34% against 1.32%).
- Against the market: long side 0.63% a year (Sharpe 0.42), short side 0.70% (Sharpe 0.58; positive = its names lagged the market); long share 47%. Raw: long 8.51%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.60% | 0.63 | 0.35 |
| mid | 32% | 0.42% | 0.39 | 0.34 |
| high | 22% | 0.29% | 0.33 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.053% | -4.0% | 2279 |
| ICPT@2012-10-11 | ICPT | -0.044% | -3.3% | 2008 |
| AVII@2004-01-02 | SRPT | -0.043% | -3.2% | 2302 |
| SGMS@2004-01-02 | SGMS | -0.036% | -2.7% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.035% | 2.6% | 1950 |
| RAD@2004-01-02 | RAD | -0.033% | -2.5% | 1442 |
| CRC@2014-12-01 | CRC | 0.031% | 2.4% | 941 |
| BZH@2004-01-02 | BZH | 0.031% | 2.4% | 2286 |
| AMHC@2004-01-02 | TVTY | -0.031% | -2.3% | 2517 |
| BAS@2005-12-09 | BAS | 0.031% | 2.3% | 1381 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00127 | 281.1% | -0.3571% | -2.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00114 | 295.4% | 0.3379% | 2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00108 | 193.5% | 0.2093% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00095 | 172.2% | -0.1642% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00109 | 145.0% | 0.1577% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1514% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00096 | 151.2% | -0.1457% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1373% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00099 | 134.8% | -0.1339% | -1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1271% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.05 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **36,878**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
