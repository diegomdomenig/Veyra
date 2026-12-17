# r2_pa3_voltime_resid_s__v21

PA3 with Vbar over 21 sessions instead of 10.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.40** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.21 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.48 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.12 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 11.1% |
| cost-model cost a year | 3.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 1.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.40 | 1.25 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.22 | 1.07 |
| residual Sharpe after momentum and reversal | 1.21 | 1.15 |
| Sharpe, gross, returns clipped at ±30% | 1.48 | 1.30 |
| rank IC x 100 | 0.10 | 0.13 |
| IC t-stat | 1.33 | 1.48 |
| P&L t-stat, gross, unsmoothed | 3.12 | 3.17 |
| Sharpe, gross, best-net half-life | 1.29 | 1.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.34 |
| best-net half-life | 5 | 5 |
| style R² | 0.25 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.40 | **1.21** | -0.02 | 0.21 | 0.27 |
| unsmoothed (h0) | 1.22 | 0.97 | -0.00 | 0.23 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.26 | -0.02 | -0.07 | 0.03 | 0.13 | -0.08 | -0.42 | 0.02 | -0.15 | 0.04 | 0.13 | 0.12 | 0.04 | -0.00 | 0.25 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.56 | 1.22 | -2.59% | 4.37% | 34.7% |
| 2 | -0.04 | 1.40 | -0.06% | 1.98% | 15.7% |
| 5 | 0.19 | 1.29 | 0.29% | 1.40% | 11.1% |
| 10 | 0.17 | 1.07 | 0.27% | 1.15% | 9.1% |
| 20 | 0.08 | 0.82 | 0.13% | 0.98% | 7.8% |
| 40 | 0.03 | 0.64 | 0.06% | 0.86% | 6.8% |
| 60 | 0.03 | 0.57 | 0.06% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.13 | 0.19 | 0.18 | 0.16 | 0.13 | 0.13 | 0.13 | 0.12 | 0.15 | 0.14 | 0.07 | 0.06 | 0.01 | 0.04 | 0.04 | 0.02 | -0.03 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.86 | -1.08 | 0.86 | -3.25 | 1.27 | -0.13 |
| 2013 | 0.23 | 1.35 | -0.96 | 1.59 | -3.17 | 0.99 | -0.70 |
| 2014 | 0.37 | 1.17 | -0.66 | 1.12 | -2.61 | 0.71 | -0.61 |
| 2015 | 0.15 | 1.88 | -0.01 | 1.70 | -2.09 | 1.45 | 0.07 |
| 2016 | -0.24 | 0.44 | -1.22 | -0.16 | -3.53 | 0.95 | -0.30 |
| 2017 | 0.39 | 2.49 | 0.22 | 2.30 | -2.48 | 2.72 | 1.05 |
| 2018 | 0.30 | 1.89 | 0.18 | 2.66 | -0.89 | 1.27 | -0.01 |
| 2019 | -0.32 | 0.62 | -1.28 | 0.01 | -3.95 | 0.85 | -0.52 |
| 2020 | 0.15 | 1.44 | 0.71 | 1.28 | -0.04 | 1.16 | 0.58 |
| 2021 | 0.05 | 2.79 | 1.53 | 2.24 | -0.17 | 2.54 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.40

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.48 (return a year 2.20% against 2.17%).
- Against the market: long side 1.00% a year (Sharpe 1.21), short side 1.17% (Sharpe 1.40; positive = its names lagged the market); long share 46%. Raw: long 8.85%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.58% | 0.65 | 0.34 |
| mid | 48% | 1.03% | 1.28 | 0.33 |
| high | 25% | 0.55% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.038% | 1.7% | 1319 |
| PRTA@2012-12-21 | PRTA | -0.031% | -1.4% | 1932 |
| WRLD@2004-01-02 | WRLD | 0.030% | 1.4% | 2475 |
| INSM@2004-01-02 | INSM | 0.029% | 1.4% | 2050 |
| TLRY@2018-07-19 | TLRY | 0.029% | 1.3% | 575 |
| TGI@2004-01-02 | TGI | 0.026% | 1.2% | 2514 |
| BTE@2006-03-27 | BTE | -0.025% | -1.1% | 942 |
| OMER@2009-10-08 | OMER | -0.025% | -1.1% | 1742 |
| SPWRA@2008-09-30 | SPWR | 0.024% | 1.1% | 2326 |
| PBYI@2012-10-19 | PBYI | -0.023% | -1.1% | 1972 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00092 | 281.1% | -0.2587% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00051 | 295.4% | -0.1505% | -0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00064 | 229.0% | -0.1457% | -0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00093 | 151.2% | -0.1403% | -0.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00074 | 188.8% | 0.1396% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1396% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00108 | 119.6% | 0.1295% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00085 | 146.0% | 0.1240% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1177% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00068 | 168.1% | 0.1146% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.22

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 2.12% against 2.04%).
- Against the market: long side 0.94% a year (Sharpe 1.05), short side 1.09% (Sharpe 1.22; positive = its names lagged the market); long share 46%. Raw: long 8.80%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.62% | 0.69 | 0.34 |
| mid | 42% | 0.85% | 1.05 | 0.33 |
| high | 28% | 0.56% | 0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.040% | 2.0% | 1307 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 1.5% | 2311 |
| TLRY@2018-07-19 | TLRY | 0.029% | 1.4% | 559 |
| INSM@2004-01-02 | INSM | 0.027% | 1.3% | 2037 |
| CDIS@2004-01-02 | HLX | 0.025% | 1.2% | 1947 |
| GLNG@2004-01-02 | GLNG | 0.024% | 1.2% | 2500 |
| CSIQ@2006-11-09 | CSIQ | 0.024% | 1.2% | 2131 |
| OMER@2009-10-08 | OMER | -0.024% | -1.2% | 1735 |
| WRLD@2004-01-02 | WRLD | 0.023% | 1.1% | 2465 |
| BTE@2006-03-27 | BTE | -0.023% | -1.1% | 929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00092 | 281.1% | -0.2573% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1657% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1346% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1297% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00072 | 170.8% | 0.1237% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1215% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00072 | 168.1% | 0.1206% | 0.6% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00151 | 76.6% | 0.1160% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00086 | 130.0% | -0.1121% | -0.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00048 | 229.0% | -0.1105% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.09 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **2,760**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
