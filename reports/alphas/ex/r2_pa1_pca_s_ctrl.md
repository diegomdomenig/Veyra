# r2_pa1_pca_s_ctrl

Control: the library's PCA s-score (pca_s) on bars to t-1, with the PA1 guards.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.02 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.26 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.70 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.81% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 1.23 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.04 | 1.00 |
| residual Sharpe after momentum and reversal | 1.02 | 1.12 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.29 |
| rank IC x 100 | 0.04 | 0.05 |
| IC t-stat | 0.54 | 0.58 |
| P&L t-stat, gross, unsmoothed | 2.70 | 2.59 |
| Sharpe, gross, best-net half-life | 1.02 | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.35 |
| best-net half-life | 20 | 20 |
| style R² | 0.20 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.21 | **1.02** | -0.02 | 0.14 | 0.15 |
| unsmoothed (h0) | 1.04 | 0.78 | -0.00 | 0.19 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.29 | 0.01 | -0.07 | 0.03 | 0.17 | -0.11 | -0.31 | -0.02 | -0.21 | 0.08 | 0.15 | 0.11 | 0.04 | -0.07 | 0.20 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | 1.04 | -2.91% | 4.16% | 33.1% |
| 2 | -0.35 | 1.17 | -0.51% | 1.93% | 15.3% |
| 5 | 0.06 | 1.21 | 0.08% | 1.39% | 11.0% |
| 10 | 0.18 | 1.15 | 0.25% | 1.15% | 9.1% |
| 20 | 0.20 | 1.02 | 0.30% | 0.99% | 7.8% |
| 40 | 0.16 | 0.83 | 0.26% | 0.87% | 6.9% |
| 60 | 0.10 | 0.69 | 0.17% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.07 | 0.09 | 0.11 | 0.12 | 0.11 | 0.07 | 0.08 | 0.08 | 0.08 | 0.07 | 0.06 | 0.07 | 0.05 | 0.04 | 0.04 | 0.03 | -0.01 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 2.55 | 1.03 | 2.34 | -2.10 | 2.43 | 1.44 |
| 2013 | 0.22 | 0.15 | -1.60 | 0.57 | -4.13 | 0.27 | -0.97 |
| 2014 | 0.16 | -0.57 | -1.98 | 0.44 | -3.24 | -1.62 | -2.51 |
| 2015 | 0.04 | 0.61 | -0.84 | 1.38 | -2.65 | -0.93 | -1.90 |
| 2016 | 0.04 | 1.04 | -0.17 | 0.21 | -2.96 | 1.53 | 0.58 |
| 2017 | 0.13 | 1.47 | -0.06 | 0.76 | -3.76 | 2.32 | 1.22 |
| 2018 | 0.14 | 1.11 | -0.21 | 2.20 | -1.30 | -0.11 | -1.04 |
| 2019 | -0.47 | 0.04 | -1.37 | -0.98 | -4.84 | 1.00 | 0.02 |
| 2020 | -0.04 | 2.24 | 1.58 | 1.77 | 0.05 | 2.22 | 1.74 |
| 2021 | -0.03 | 2.30 | 1.35 | 1.48 | -0.89 | 2.22 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.21

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 1.74% against 1.72%).
- Against the market: long side 0.80% a year (Sharpe 1.02), short side 0.92% (Sharpe 1.19; positive = its names lagged the market); long share 46%. Raw: long 8.64%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.58% | 0.75 | 0.34 |
| mid | 39% | 0.67% | 0.89 | 0.33 |
| high | 27% | 0.46% | 0.61 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.044% | -2.6% | 2013 |
| INSM@2004-01-02 | INSM | 0.036% | 2.1% | 2054 |
| HRTX@2014-01-23 | HRTX | 0.029% | 1.7% | 1615 |
| SMTC@2004-01-02 | SMTC | 0.028% | 1.7% | 2512 |
| AG@2010-12-15 | AG | -0.028% | -1.6% | 2242 |
| TGI@2004-01-02 | TGI | 0.028% | 1.6% | 2516 |
| SEDG@2015-03-26 | SEDG | 0.027% | 1.6% | 1448 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 1.5% | 2329 |
| OSTK@2004-01-02 | OSTK | -0.025% | -1.5% | 2179 |
| SSRI@2004-01-02 | SSRM | -0.025% | -1.4% | 2369 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00105 | 281.1% | -0.2938% | -1.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00093 | 229.0% | -0.2125% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00105 | 193.5% | -0.2031% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1770% | 1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00113 | 112.2% | -0.1262% | -0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00079 | 140.1% | 0.1111% | 0.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00057 | 188.8% | 0.1073% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 130.4% | 0.0992% | 0.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00109 | 86.9% | 0.0949% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00079 | 119.6% | 0.0948% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.04

- Top 1% of name-days: 63% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 1.56% against 1.51%).
- Against the market: long side 0.82% a year (Sharpe 1.04), short side 0.69% (Sharpe 0.88; positive = its names lagged the market); long share 54%. Raw: long 8.67%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.57% | 0.74 | 0.34 |
| mid | 28% | 0.42% | 0.54 | 0.33 |
| high | 34% | 0.52% | 0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.042% | 2.8% | 2031 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 2.1% | 2318 |
| NVAX@2004-01-02 | NVAX | 0.032% | 2.1% | 956 |
| TEX@2004-01-02 | TEX | 0.032% | 2.1% | 2470 |
| HA@2004-01-02 | HA | -0.030% | -2.0% | 2313 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.9% | 2494 |
| HRTX@2014-01-23 | HRTX | 0.028% | 1.9% | 1607 |
| TGI@2004-01-02 | TGI | 0.028% | 1.9% | 2479 |
| OSTK@2004-01-02 | OSTK | -0.028% | -1.9% | 2148 |
| TK@2004-01-02 | TK | -0.027% | -1.8% | 1690 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00089 | 281.1% | -0.2502% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1552% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00103 | 146.0% | -0.1508% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 130.4% | 0.1380% | 0.9% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00071 | 188.8% | 0.1341% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00072 | 170.8% | 0.1234% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1181% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00069 | 171.6% | 0.1176% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00081 | 145.0% | 0.1174% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1173% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.05 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **1,458**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
