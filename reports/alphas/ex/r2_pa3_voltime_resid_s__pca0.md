# r2_pa3_voltime_resid_s__pca0

Control: the same frozen-PCA OU s-score on plain returns (no volume weighting).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.10 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.38 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.32 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.96 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 1.07% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 1.28 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.18 | 1.11 |
| residual Sharpe after momentum and reversal | 1.10 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 1.38 | 1.36 |
| rank IC x 100 | 0.11 | 0.11 |
| IC t-stat | 1.32 | 1.29 |
| P&L t-stat, gross, unsmoothed | 2.96 | 2.88 |
| Sharpe, gross, best-net half-life | 1.18 | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.47 |
| best-net half-life | 20 | 20 |
| style R² | 0.25 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.32 | **1.10** | -0.01 | 0.20 | 0.23 |
| unsmoothed (h0) | 1.18 | 0.89 | 0.01 | 0.27 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.31 | 0.01 | -0.09 | 0.04 | 0.17 | -0.11 | -0.37 | -0.01 | -0.22 | 0.08 | 0.16 | 0.12 | 0.04 | -0.05 | 0.25 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | 1.18 | -2.34% | 4.13% | 32.8% |
| 2 | -0.05 | 1.31 | -0.08% | 1.93% | 15.3% |
| 5 | 0.26 | 1.32 | 0.39% | 1.39% | 11.1% |
| 10 | 0.37 | 1.27 | 0.57% | 1.15% | 9.1% |
| 20 | 0.42 | 1.18 | 0.68% | 0.99% | 7.8% |
| 40 | 0.37 | 1.01 | 0.66% | 0.86% | 6.9% |
| 60 | 0.33 | 0.89 | 0.61% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.14 | 0.15 | 0.15 | 0.13 | 0.11 | 0.11 | 0.09 | 0.11 | 0.11 | 0.08 | 0.07 | 0.03 | 0.04 | 0.04 | 0.03 | -0.02 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 2.29 | 0.79 | 2.35 | -1.81 | 2.24 | 1.25 |
| 2013 | 0.24 | 0.44 | -1.31 | 1.15 | -3.46 | 0.38 | -0.89 |
| 2014 | 0.26 | 0.06 | -1.25 | 0.80 | -2.54 | -1.02 | -1.85 |
| 2015 | 0.03 | 0.42 | -0.97 | 1.25 | -2.49 | -0.88 | -1.82 |
| 2016 | -0.05 | 0.84 | -0.32 | 0.01 | -3.06 | 1.52 | 0.62 |
| 2017 | 0.32 | 2.01 | 0.47 | 1.05 | -3.15 | 3.00 | 1.89 |
| 2018 | 0.27 | 1.47 | 0.17 | 2.71 | -0.61 | 0.20 | -0.74 |
| 2019 | -0.41 | 0.37 | -1.02 | -0.67 | -4.43 | 1.57 | 0.63 |
| 2020 | 0.17 | 2.07 | 1.51 | 1.80 | 0.59 | 2.05 | 1.64 |
| 2021 | 0.07 | 2.69 | 1.79 | 1.76 | -0.38 | 2.49 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.32

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 2.07% against 2.04%).
- Against the market: long side 0.94% a year (Sharpe 1.12), short side 1.11% (Sharpe 1.34; positive = its names lagged the market); long share 46%. Raw: long 8.78%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.70% | 0.87 | 0.34 |
| mid | 39% | 0.80% | 1.03 | 0.33 |
| high | 26% | 0.54% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.044% | -2.2% | 2014 |
| INSM@2004-01-02 | INSM | 0.036% | 1.8% | 2055 |
| TGI@2004-01-02 | TGI | 0.031% | 1.5% | 2517 |
| SMTC@2004-01-02 | SMTC | 0.030% | 1.4% | 2499 |
| HRTX@2014-01-23 | HRTX | 0.028% | 1.4% | 1616 |
| VRX@2004-01-02 | BHC | -0.027% | -1.3% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.026% | 1.3% | 1449 |
| AG@2010-12-15 | AG | -0.025% | -1.2% | 2245 |
| IDIX@2004-07-22 | IDIX | -0.025% | -1.2% | 278 |
| SPWRA@2008-09-30 | SPWR | 0.025% | 1.2% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00105 | 281.1% | -0.2961% | -1.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00104 | 229.0% | -0.2379% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00108 | 193.5% | -0.2098% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1666% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1228% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00051 | 230.9% | -0.1187% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 130.4% | 0.1024% | 0.5% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00053 | 188.8% | 0.1003% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00034 | 295.4% | -0.1001% | -0.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00126 | 78.7% | -0.0992% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.18

- Top 1% of name-days: 63% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 2.10% against 2.04%).
- Against the market: long side 1.06% a year (Sharpe 1.15), short side 0.98% (Sharpe 1.08; positive = its names lagged the market); long share 52%. Raw: long 8.91%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.84% | 1.02 | 0.34 |
| mid | 25% | 0.51% | 0.59 | 0.33 |
| high | 34% | 0.69% | 0.82 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.043% | 2.1% | 2035 |
| NVAX@2004-01-02 | NVAX | 0.037% | 1.8% | 958 |
| SPWRA@2008-09-30 | SPWR | 0.036% | 1.8% | 2325 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.4% | 1695 |
| ICPT@2004-01-02 | ICPT | -0.029% | -1.4% | 2002 |
| TGI@2004-01-02 | TGI | 0.029% | 1.4% | 2484 |
| VECO@2004-01-02 | VECO | 0.028% | 1.4% | 2479 |
| SMTC@2004-01-02 | SMTC | 0.028% | 1.4% | 2415 |
| TLRY@2018-07-19 | TLRY | 0.027% | 1.3% | 584 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.3% | 1612 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00089 | 281.1% | -0.2505% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00071 | 229.0% | -0.1632% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00082 | 193.5% | -0.1586% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00090 | 170.8% | 0.1531% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1430% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00109 | 130.4% | 0.1416% | 0.7% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00072 | 188.8% | 0.1352% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1221% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00095 | 112.2% | -0.1061% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00061 | 171.6% | 0.1048% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.02 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **2,718**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
